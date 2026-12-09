"""check_mods.py <mods-dir> [CLIENT|SERVER] : the dependency checks NeoForge's FML runs at launch, done offline.

Reads META-INF/neoforge.mods.toml of every jar AND every jar-in-jar (META-INF/jarjar, e.g. Veil inside Sable), keeps the
highest version of each mod id (FML's jar-in-jar selection), then checks every [[dependencies]] entry:
- required: present and in range;  optional: in range when present;
- incompatible: NOT in range (this is what Modrinth metadata misses: Sodium 0.8.14+ vs the Veil bundled in Sable);
- discouraged: printed as a warning.
Version ranges on "minecraft" are only warnings: several working 1.21.1 jars (JEI, Iris) declare [1.21,1.21.1) and FML
still loads them. Exit code 1 on any blocking problem; build_instance.py runs this on the client and server sets."""
import io, os, re, sys, tomllib, zipfile

def ver_key(v):
    out = []
    for p in re.split(r'[.\-+_]', v):
        m = re.match(r'(\d+)(.*)', p)
        out.append((1, int(m.group(1)), m.group(2)) if m else (0, 0, p))
    return out

def in_range(v, rng):
    rng = (rng or '').strip()
    if not rng or rng == '*': return True
    if rng[0] not in '[(': return ver_key(v) >= ver_key(rng)
    for part in re.findall(r'[\[\(][^\]\)]*[\]\)]', rng):
        lo_inc, hi_inc, body = part[0] == '[', part[-1] == ']', part[1:-1]
        if ',' not in body:
            if ver_key(v) == ver_key(body.strip()): return True
            continue
        lo, hi = [x.strip() for x in body.split(',', 1)]
        ok = True
        if lo: ok &= ver_key(v) >= ver_key(lo) if lo_inc else ver_key(v) > ver_key(lo)
        if hi: ok &= ver_key(v) <= ver_key(hi) if hi_inc else ver_key(v) < ver_key(hi)
        if ok: return True
    return False

def scan(data, outer, mods, deps):
    try: z = zipfile.ZipFile(io.BytesIO(data))
    except zipfile.BadZipFile: return
    names = z.namelist()
    impl = None
    if 'META-INF/MANIFEST.MF' in names:
        m = re.search(r'Implementation-Version:\s*(\S+)', z.read('META-INF/MANIFEST.MF').decode('utf-8', 'replace'))
        impl = m and m.group(1)
    for tn in ('META-INF/neoforge.mods.toml', 'META-INF/mods.toml'):
        if tn not in names: continue
        t = tomllib.loads(z.read(tn).decode('utf-8', 'replace'))
        for m in t.get('mods', []):
            mid, v = m.get('modId'), str(m.get('version', '?'))
            if v == '${file.jarVersion}': v = impl or '0'
            if mid not in mods or ver_key(v) > ver_key(mods[mid][0]): mods[mid] = (v, outer)
        for owner, lst in (t.get('dependencies') or {}).items():
            for d in lst:
                typ = (d.get('type') or ('required' if d.get('mandatory', True) else 'optional')).lower()
                deps.append((owner, d.get('modId'), typ, d.get('versionRange', ''), d.get('reason', ''), d.get('side', 'BOTH').upper(), outer))
        break
    for n in names:
        if n.startswith('META-INF/jarjar/') and n.endswith('.jar'): scan(z.read(n), outer, mods, deps)

def check(folder, side='CLIENT', loader='21.1.268', mc='1.21.1'):
    mods, deps = {}, []
    for j in sorted(os.listdir(folder)):
        if j.endswith('.jar'): scan(open(os.path.join(folder, j), 'rb').read(), j, mods, deps)
    builtin = {'minecraft': mc, 'neoforge': loader, 'java': '21'}
    errors, warnings = [], []
    for owner, mid, typ, rng, reason, dside, outer in deps:
        if dside not in ('BOTH', side) or (owner not in mods and owner not in builtin): continue
        have = builtin.get(mid) or (mods[mid][0] if mid in mods else None)
        src = mods.get(mid, ('', 'built in'))[1]
        if typ == 'required' and have is None:
            errors.append('MISSING      %s needs %s %s (%s)' % (owner, mid, rng, outer))
        elif typ in ('required', 'optional') and have and not in_range(have, rng):
            (warnings if mid == 'minecraft' else errors).append('OUT OF RANGE %s needs %s %s, have %s (%s)' % (owner, mid, rng, have, src))
        elif typ in ('incompatible', 'discouraged') and have and in_range(have, rng):
            (errors if typ == 'incompatible' else warnings).append('%-12s %s vs %s %s, have %s (%s): %s' % (typ.upper(), owner, mid, rng, have, src, reason[:100]))
    return mods, errors, warnings

if __name__ == '__main__':
    side = sys.argv[2].upper() if len(sys.argv) > 2 else 'CLIENT'
    mods, errors, warnings = check(sys.argv[1], side)
    for w in warnings: print('warning:', w)
    for e in errors: print('ERROR:  ', e)
    print('%s: %d mod ids (incl. jar-in-jar), %d blocking problems' % (side, len(mods), len(errors)))
    sys.exit(1 if errors else 0)
