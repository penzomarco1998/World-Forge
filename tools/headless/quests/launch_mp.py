"""launch_client.py <game-dir> [world-name] : starts the NeoForge 21.1.268 client offline from CurseForge's Install folder,
with --quickPlaySingleplayer <world> if given. Output goes to <game-dir>/launch_out.log. Prints the PID."""
import json, os, subprocess, sys
INSTALL = r'C:\Users\marco\curseforge\minecraft\Install'
LIB = os.path.join(INSTALL, 'libraries')
def load(v): return json.load(open(os.path.join(INSTALL, 'versions', v, v + '.json')))
neo = load('neoforge-21.1.268'); van = load(neo['inheritsFrom'])
def allowed(rules):
    if not rules: return True
    ok = False
    for r in rules:
        osn = (r.get('os') or {}).get('name')
        if r.get('features'): continue
        if osn in (None, 'windows'): ok = r['action'] == 'allow'
    return ok
cp, seen = [], set()
for lib in neo['libraries'] + van['libraries']:
    if not allowed(lib.get('rules')): continue
    a = (lib.get('downloads') or {}).get('artifact')
    if not a: continue
    p = os.path.join(LIB, a['path'].replace('/', os.sep))
    key = ':'.join(lib['name'].split(':')[:2] + lib['name'].split(':')[3:])
    if key in seen or not os.path.exists(p): continue
    seen.add(key); cp.append(p)
game = os.path.abspath(sys.argv[1])
subs = {'${library_directory}': LIB, '${classpath_separator}': ';', '${version_name}': 'neoforge-21.1.268',
        '${natives_directory}': os.path.join(game, 'natives'), '${launcher_name}': 'wf-test', '${launcher_version}': '1',
        '${classpath}': ';'.join(cp), '${auth_player_name}': 'WFTest', '${version_type}': 'release',
        '${game_directory}': game, '${assets_root}': os.path.join(INSTALL, 'assets'), '${assets_index_name}': van['assetIndex']['id'],
        '${auth_uuid}': '00000000000000000000000000000001', '${auth_access_token}': '0', '${clientid}': '0', '${auth_xuid}': '0',
        '${user_type}': 'legacy', '${user_properties}': '{}'}
def expand(args):
    out = []
    for a in args:
        if isinstance(a, dict):
            if not allowed(a.get('rules')): continue
            a = a['value']
        for x in (a if isinstance(a, list) else [a]):
            for k, v in subs.items(): x = x.replace(k, v)
            out.append(x)
    return out
jvm = ['-Xmx8G'] + expand(van['arguments']['jvm']) + expand(neo['arguments']['jvm'])
gm = expand(van['arguments']['game']) + expand(neo['arguments']['game'])
if len(sys.argv) > 2: gm += ['--quickPlayMultiplayer', sys.argv[2]]
java = os.path.join(INSTALL, 'runtime', 'java-runtime-delta', 'windows-x64', 'java-runtime-delta', 'bin', 'javaw.exe')
if not os.path.exists(java): java = 'java'
cmd = [java] + jvm + [neo['mainClass'] if 'mainClass' in neo else van['mainClass']] + gm
log = open(os.path.join(game, 'launch_out.log'), 'w')
p = subprocess.Popen(cmd, cwd=game, stdout=log, stderr=subprocess.STDOUT)
print('pid', p.pid, 'java', java, 'cp', len(cp))
