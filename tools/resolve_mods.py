"""Resolves pack/mods.json into pack/mods.lock.json and (optionally) downloads the jars.

Run on a machine that can reach api.modrinth.com (stdlib only):
    python tools/resolve_mods.py                       # resolve, write pack/mods.lock.json, print a report
    python tools/resolve_mods.py --update              # ignore the existing lock and take the newest releases
    python tools/resolve_mods.py --fetch <dir>         # also download every jar into <dir>/client and <dir>/server
    python tools/resolve_mods.py --frozen --fetch <dir># only download what the lock says (no API resolving)

Rules:
- For each slug, take the newest *release* for NeoForge + 1.21.1 (beta only when no release exists).
  An already locked version is kept unless --update is given, so builds are reproducible.
- Every required dependency is added (recursively) with the side of the mod that needed it, widened if
  two mods need it on different sides. Optional deps are ignored. Incompatible deps are reported as errors.
- "version" in a manifest entry pins that build (matched in the version number or file name).
- Exit code 1 if any slug is missing or a dependency can't be met: the report says which.
"""
import argparse, hashlib, json, os, shutil, sys, urllib.request, urllib.parse, urllib.error

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(REPO, 'pack', 'mods.json')
LOCK = os.path.join(REPO, 'pack', 'mods.lock.json')
API = 'https://api.modrinth.com/v2'
UA = {'User-Agent': 'world-forge-pack-builder/1.1'}
SIDES = {'client': {'client'}, 'server': {'server'}, 'both': {'client', 'server'}}

def get(url):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        if e.code == 404: return None
        raise

def side_name(s):
    return 'both' if s == {'client', 'server'} else next(iter(s))

def versions_for(pid, mc, loader):
    q = urllib.parse.urlencode({'loaders': json.dumps([loader]), 'game_versions': json.dumps([mc])})
    return get('%s/project/%s/version?%s' % (API, pid, q)) or []

def pick(vs):
    rel = [v for v in vs if v['version_type'] == 'release']
    return (rel or vs or [None])[0]

def search_hint(slug, mc, loader):
    q = urllib.parse.urlencode({'query': slug.replace('-', ' '), 'limit': 5,
                                'facets': json.dumps([['categories:' + loader], ['versions:' + mc]])})
    r = get('%s/search?%s' % (API, q)) or {}
    return ', '.join('%s (%s)' % (h['slug'], h['title']) for h in r.get('hits', []))

def resolve(manifest, old, update):
    mc, loader = manifest['minecraft'], manifest['loader']
    old_by_pid = {e['project_id']: e for e in (old or {}).get('mods', [])}
    entries, errors, by_pid = [], [], {}
    pins = {m['slug']: m['version'] for m in manifest['mods'] if m.get('version')}
    queue = [(m['slug'], set(SIDES[m['side']]), m.get('role', ''), m.get('stage', '-'), None) for m in manifest['mods']]
    while queue:
        ref, sides, role, stage, needed_by = queue.pop(0)
        proj = get('%s/project/%s' % (API, ref))
        if not proj:
            errors.append('MISSING slug %s%s. Search: %s' % (ref, ' (needed by %s)' % needed_by if needed_by else '',
                                                           search_hint(ref, mc, loader)))
            continue
        pid = proj['id']
        if pid in by_pid:  # already resolved: widen side if needed
            e = by_pid[pid]
            e['side'] = side_name(set(SIDES[e['side']]) | sides)
            if needed_by and needed_by not in e['needed_by']: e['needed_by'].append(needed_by)
            continue
        v = None
        pin = pins.get(ref) or pins.get(proj['slug'])
        if pin:  # pinned: the exact build the headless tests ran on (matched in version number or file name)
            allv = get('%s/project/%s/version' % (API, pid)) or []
            v = next((x for x in allv if pin in x['version_number'] or any(pin in f['filename'] for f in x['files'])), None)
            if not v: errors.append('PIN %s %s not found' % (proj['slug'], pin))
        if not v and not update and pid in old_by_pid:
            v = get('%s/version/%s' % (API, old_by_pid[pid]['version_id']))
        if not v:
            v = pick(versions_for(pid, mc, loader))
        if not v:
            errors.append('NO %s %s VERSION for %s%s' % (loader, mc, proj['slug'],
                                                       ' (needed by %s)' % needed_by if needed_by else ''))
            continue
        f = next((x for x in v['files'] if x['primary']), v['files'][0])
        e = {'slug': proj['slug'], 'title': proj['title'], 'project_id': pid, 'version_id': v['id'],
             'version': v['version_number'], 'version_type': v['version_type'], 'side': side_name(sides),
             'stage': stage, 'role': role or ('dependency' if needed_by else ''),
             'needed_by': [needed_by] if needed_by else [], 'file': f['filename'], 'url': f['url'],
             'sha1': f['hashes']['sha1'], 'sha512': f['hashes']['sha512'], 'size': f['size'],
             'client_side': proj.get('client_side'), 'server_side': proj.get('server_side')}
        by_pid[pid] = e; entries.append(e)
        for d in v.get('dependencies') or []:
            t = d.get('dependency_type')
            target = d.get('project_id')
            if not target and d.get('version_id'):
                dv = get('%s/version/%s' % (API, d['version_id'])); target = dv and dv['project_id']
            if not target: continue
            if t == 'required':
                queue.append((target, set(sides), '', '-', proj['slug']))
            elif t == 'incompatible':
                e.setdefault('incompatible', []).append(target)
    for e in entries:
        for bad in e.get('incompatible', []):
            if bad in by_pid:
                errors.append('INCOMPATIBLE %s declares %s incompatible' % (e['slug'], by_pid[bad]['slug']))
    # a mod Modrinth says is client-only must not go on the server: a dependency is moved to the client,
    # a listed mod is an error in the manifest
    for e in entries:
        if e['side'] != 'client' and e.get('server_side') == 'unsupported':
            if e['needed_by'] and e['role'] == 'dependency': e['side'] = 'client'
            else: errors.append('SIDE %s is client-only on Modrinth but listed for %s' % (e['slug'], e['side']))
    entries.sort(key=lambda e: e['slug'])
    return entries, errors

def sha1(path):
    h = hashlib.sha1()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()

def fetch(lock, out):
    cache = os.path.join(out, 'cache'); os.makedirs(cache, exist_ok=True)
    for side in ('client', 'server'):
        d = os.path.join(out, side); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    local_dir = os.path.join(REPO, 'pack', 'local-mods')
    for e in lock['mods']:
        p = os.path.join(cache, e['file'])
        if not (os.path.exists(p) and sha1(p) == e['sha1']):
            req = urllib.request.Request(e['url'], headers=UA)
            with urllib.request.urlopen(req, timeout=300) as r, open(p, 'wb') as f:
                shutil.copyfileobj(r, f)
            if sha1(p) != e['sha1']: sys.exit('hash mismatch for ' + e['file'])
        for side in SIDES[e['side']]:
            shutil.copy2(p, os.path.join(out, side))
    for l in lock.get('local', []):
        p = os.path.join(local_dir, l['file'])
        if not os.path.exists(p): print('WARNING local jar missing:', p); continue
        for side in SIDES[l['side']]:
            shutil.copy2(p, os.path.join(out, side))
    print('fetched into', out)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--update', action='store_true')
    ap.add_argument('--frozen', action='store_true')
    ap.add_argument('--fetch')
    a = ap.parse_args()
    manifest = json.load(open(MANIFEST))
    old = json.load(open(LOCK)) if os.path.exists(LOCK) else None
    if a.frozen:
        lock = old
    else:
        entries, errors = resolve(manifest, old, a.update)
        lock = {'minecraft': manifest['minecraft'], 'loader': manifest['loader'],
                'loader_version': manifest['loader_version'], 'mods': entries, 'local': manifest.get('local', [])}
        with open(LOCK, 'w') as f: json.dump(lock, f, indent=1); f.write('\n')
        n = len(entries) + len(lock['local'])
        print('%d mods (%d Modrinth + %d local), %d client-only' % (
            n, len(entries), len(lock['local']), sum(1 for e in entries if e['side'] == 'client')))
        for e in entries:
            print('  %-6s %-34s %-22s %s' % (e['side'], e['slug'], e['version'][:22],
                                           ('dep of ' + ','.join(e['needed_by'])) if not e['role'] or e['role'] == 'dependency' else ''))
        if errors:
            print('\nERRORS:'); print('\n'.join('  ' + x for x in errors))
            if not a.fetch: sys.exit(1)
    if a.fetch: fetch(lock, a.fetch)

if __name__ == '__main__':
    main()
