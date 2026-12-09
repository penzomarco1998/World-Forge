"""Builds a playable World Forge instance and a .mrpack from the tested mod jars.

Run on a machine that can reach api.modrinth.com:
    python build_instance.py <tested-server-folder> <out-folder>
e.g. python tools/build_instance.py "D:/claude-projects/World Forge/slice01-test-server" "D:/claude-projects/World Forge/dist"

What it does (stdlib only):
1. Takes every jar in <server>/mods (the exact versions the headless tests ran on) and looks each one up on
   Modrinth by SHA-1. Found jars go into the .mrpack as downloads; jars Modrinth doesn't know go into overrides/mods.
2. Adds the client-only mods in CLIENT_MODS (recipe viewer), newest release for NeoForge 1.21.1,
   plus their required Modrinth dependencies (JEI needs mezz_config).
3. Copies the pack overrides (slice-01/pack/config + kubejs) next to them.
4. Writes <out>/World-Forge-<version>.mrpack (import in Prism Launcher or the Modrinth App) and
   <out>/instance/ (a ready .minecraft folder: mods/, config/, kubejs/) and <out>/server/ (server overrides).
"""
import hashlib, json, os, shutil, sys, urllib.request, urllib.parse, zipfile

PACK_VERSION = '0.9.0'
MC, LOADER, LOADER_VERSION = '1.21.1', 'neoforge', '21.1.268'
CLIENT_MODS = ['jei']          # Modrinth slugs, client side only; required deps are added too
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OVERRIDES = os.path.join(REPO, 'slice-01', 'pack')
API = 'https://api.modrinth.com/v2'
UA = {'User-Agent': 'world-forge-pack-builder/1.0'}

def get(url):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        if e.code == 404: return None
        raise

def download(url, path):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=300) as r, open(path, 'wb') as f:
        shutil.copyfileobj(r, f)

def hashes(path):
    data = open(path, 'rb').read()
    return hashlib.sha1(data).hexdigest(), hashlib.sha512(data).hexdigest(), len(data)

def main(server, out):
    os.makedirs(out, exist_ok=True)
    inst = os.path.join(out, 'instance'); mods_dir = os.path.join(inst, 'mods')
    shutil.rmtree(inst, ignore_errors=True); os.makedirs(mods_dir)
    files, local_only, report = [], [], []
    for name in sorted(os.listdir(os.path.join(server, 'mods'))):
        if not name.endswith('.jar'): continue
        src = os.path.join(server, 'mods', name)
        shutil.copy2(src, mods_dir)
        sha1, sha512, size = hashes(src)
        v = get('%s/version_file/%s?algorithm=sha1' % (API, sha1))
        f = None
        if v:
            f = next((x for x in v['files'] if x['hashes'].get('sha1') == sha1), None)
        if f:
            files.append({'path': 'mods/' + name, 'hashes': {'sha1': sha1, 'sha512': sha512},
                          'env': {'client': 'required', 'server': 'required'}, 'downloads': [f['url']], 'fileSize': size})
            report.append('modrinth  ' + name)
        else:
            local_only.append(name); report.append('LOCAL     ' + name + ' (not on Modrinth: shipped in overrides)')
    # client mods plus their required dependencies (e.g. JEI 19.2x+ needs mezz_config)
    have = {f['path'] for f in files}
    queue, seen = [('slug', s) for s in CLIENT_MODS], set()
    while queue:
        kind, ref = queue.pop(0)
        if ref in seen: continue
        seen.add(ref)
        if kind == 'version':
            v = get('%s/version/%s' % (API, ref))
        else:
            q = urllib.parse.urlencode({'loaders': json.dumps([LOADER]), 'game_versions': json.dumps([MC])})
            vs = get('%s/project/%s/version?%s' % (API, ref, q)) or []
            vs = [x for x in vs if x['version_type'] == 'release'] or vs
            v = vs[0] if vs else None
        if not v: report.append('MISSING   ' + ref); continue
        for d in v.get('dependencies') or []:
            if d.get('dependency_type') != 'required': continue
            if d.get('version_id'): queue.append(('version', d['version_id']))
            elif d.get('project_id'): queue.append(('slug', d['project_id']))
        f = next((x for x in v['files'] if x['primary']), v['files'][0])
        if 'mods/' + f['filename'] in have: continue
        have.add('mods/' + f['filename'])
        path = os.path.join(mods_dir, f['filename'])
        download(f['url'], path)
        sha1, sha512, size = hashes(path)
        files.append({'path': 'mods/' + f['filename'], 'hashes': {'sha1': sha1, 'sha512': sha512},
                      'env': {'client': 'required', 'server': 'unsupported'}, 'downloads': [f['url']], 'fileSize': size})
        report.append('client    ' + f['filename'])
    # overrides: config + kubejs (no test-only scripts exist in the repo pack)
    for sub in ('config', 'kubejs'):
        shutil.copytree(os.path.join(OVERRIDES, sub), os.path.join(inst, sub), dirs_exist_ok=True)
    index = {'formatVersion': 1, 'game': 'minecraft', 'versionId': PACK_VERSION, 'name': 'World Forge',
             'summary': 'Build a world out of nothing.', 'files': files,
             'dependencies': {'minecraft': MC, 'neoforge': LOADER_VERSION}}
    mr = os.path.join(out, 'World-Forge-%s.mrpack' % PACK_VERSION)
    with zipfile.ZipFile(mr, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('modrinth.index.json', json.dumps(index, indent=2))
        for sub in ('config', 'kubejs'):
            for root, _, names in os.walk(os.path.join(OVERRIDES, sub)):
                for n in names:
                    p = os.path.join(root, n)
                    z.write(p, 'overrides/' + os.path.relpath(p, OVERRIDES).replace(os.sep, '/'))
        for name in local_only:
            z.write(os.path.join(server, 'mods', name), 'overrides/mods/' + name)
    srv = os.path.join(out, 'server'); shutil.rmtree(srv, ignore_errors=True)
    for sub in ('config', 'kubejs'):
        shutil.copytree(os.path.join(OVERRIDES, sub), os.path.join(srv, sub))
    open(os.path.join(out, 'build-report.txt'), 'w').write('\n'.join(report) + '\n')
    print('\n'.join(report)); print('wrote', mr)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
