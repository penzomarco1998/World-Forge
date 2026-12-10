"""Builds the playable World Forge pack from pack/mods.lock.json.

Run on a machine that can reach the Modrinth CDN (stdlib only):
    python tools/build_instance.py <out-folder>
e.g. python tools/build_instance.py "D:/claude-projects/World Forge/dist"

Steps:
1. Downloads every jar in pack/mods.lock.json (tools/resolve_mods.py writes it; exact versions, hashes checked)
   into <out>/_mods/{client,server}; local jars (FTB, not on Modrinth) come from pack/local-mods.
   tools/check_mods.py then runs FML's launch-time dependency checks on both sets (incl. jar-in-jar and
   'incompatible' declarations, which Modrinth metadata does not show) and stops the build on any problem.
2. Writes <out>/World-Forge-<version>.mrpack: Modrinth jars as downloads with the right client/server env,
   local jars + config + kubejs as overrides. Import in Prism Launcher or the Modrinth App.
3. Writes <out>/World-Forge-<version>-curseforge.zip: a CurseForge app import (Create Custom Profile > Import),
   every jar in overrides/mods (no CurseForge project ids needed).
4. Writes <out>/instance/ (ready .minecraft folder: mods, config, kubejs) and <out>/server/ (server mods + overrides).
"""
import json, os, shutil, subprocess, sys, zipfile

PACK_VERSION = '0.13.0'
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OVERRIDES = os.path.join(REPO, 'slice-01', 'pack')
LOCK = os.path.join(REPO, 'pack', 'mods.lock.json')
LOCAL = os.path.join(REPO, 'pack', 'local-mods')
ENV = {'both': {'client': 'required', 'server': 'required'},
       'client': {'client': 'required', 'server': 'unsupported'},
       'server': {'client': 'unsupported', 'server': 'required'}}
SIDES = {'both': ('client', 'server'), 'client': ('client',), 'server': ('server',)}

def overrides(z, prefix):
    for sub in ('config', 'defaultconfigs', 'kubejs'):
        for root, _, names in os.walk(os.path.join(OVERRIDES, sub)):
            for n in names:
                p = os.path.join(root, n)
                z.write(p, prefix + os.path.relpath(p, OVERRIDES).replace(os.sep, '/'))

def main(out):
    lock = json.load(open(LOCK))
    os.makedirs(out, exist_ok=True)
    mods = os.path.join(out, '_mods')
    subprocess.check_call([sys.executable, os.path.join(REPO, 'tools', 'resolve_mods.py'), '--frozen', '--fetch', mods])
    mc, loader_v = lock['minecraft'], lock['loader_version']
    # what FML checks at launch (incompatible declarations inside jars, jar-in-jar versions): refuse to build a broken pack
    sys.path.insert(0, os.path.join(REPO, 'tools')); import check_mods
    for side in ('client', 'server'):
        _, errors, _ = check_mods.check(os.path.join(mods, side), side.upper(), loader_v, mc)
        if errors: sys.exit('%s mod set would not launch:\n  ' % side + '\n  '.join(errors))
    # ---- .mrpack
    files = [{'path': 'mods/' + e['file'], 'hashes': {'sha1': e['sha1'], 'sha512': e['sha512']},
              'env': ENV[e['side']], 'downloads': [e['url']], 'fileSize': e['size']} for e in lock['mods']]
    index = {'formatVersion': 1, 'game': 'minecraft', 'versionId': PACK_VERSION, 'name': 'World Forge',
             'summary': 'Build a world out of nothing.', 'files': files,
             'dependencies': {'minecraft': mc, 'neoforge': loader_v}}
    mr = os.path.join(out, 'World-Forge-%s.mrpack' % PACK_VERSION)
    with zipfile.ZipFile(mr, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('modrinth.index.json', json.dumps(index, indent=2))
        overrides(z, 'overrides/')
        for l in lock['local']:
            z.write(os.path.join(LOCAL, l['file']), 'overrides/mods/' + l['file'])
    # ---- CurseForge import zip (client jars inside)
    cf = os.path.join(out, 'World-Forge-%s-curseforge.zip' % PACK_VERSION)
    manifest = {'minecraft': {'version': mc, 'modLoaders': [{'id': 'neoforge-' + loader_v, 'primary': True}]},
                'manifestType': 'minecraftModpack', 'manifestVersion': 1, 'name': 'World Forge',
                'version': PACK_VERSION, 'author': 'World Forge', 'files': [], 'overrides': 'overrides'}
    with zipfile.ZipFile(cf, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('manifest.json', json.dumps(manifest, indent=2))
        overrides(z, 'overrides/')
        for n in sorted(os.listdir(os.path.join(mods, 'client'))):
            z.write(os.path.join(mods, 'client', n), 'overrides/mods/' + n)
    # ---- instance/ and server/
    for name, side in (('instance', 'client'), ('server', 'server')):
        d = os.path.join(out, name)
        shutil.rmtree(d, ignore_errors=True)
        shutil.copytree(os.path.join(mods, side), os.path.join(d, 'mods'))
        for sub in ('config', 'defaultconfigs', 'kubejs'):
            shutil.copytree(os.path.join(OVERRIDES, sub), os.path.join(d, sub))
    report = ['%-6s %-34s %s' % (e['side'], e['slug'], e['version']) for e in lock['mods']]
    report += ['local  %s' % l['file'] for l in lock['local']]
    open(os.path.join(out, 'build-report.txt'), 'w').write('\n'.join(report) + '\n')
    print('%d mods; wrote %s, %s, instance/, server/' % (len(report), mr, cf))

if __name__ == '__main__':
    main(sys.argv[1])
