"""setup.py : (re)builds quests-test-server (port 25567, fresh world) and quests-client from the wt-quests worktree.
Test-only scripts in quests-test/server_scripts are copied into the server's kubejs."""
import os, shutil
ROOT = r'D:\claude-projects\World Forge'
WT = os.path.join(ROOT, 'wt-quests', 'slice-01', 'pack')
SRC = os.path.join(ROOT, 'mods100-test-server')
SRV = os.path.join(ROOT, 'quests-test-server')
CLI = os.path.join(ROOT, 'quests-client')
HERE = os.path.join(ROOT, 'quests-test')
if not os.path.exists(SRV):
    os.makedirs(SRV)
    shutil.copytree(os.path.join(SRC, 'libraries'), os.path.join(SRV, 'libraries'))
    for n in ['run_server.py', 'user_jvm_args.txt', 'eula.txt', 'server.properties', 'ops.json']:
        if os.path.exists(os.path.join(SRC, n)): shutil.copy2(os.path.join(SRC, n), SRV)
    p = os.path.join(SRV, 'server.properties')
    t = open(p).read().replace('server-port=25566', 'server-port=25567').replace('motd=mods100-test', 'motd=quests-test')
    open(p, 'w').write(t)
for n in ['world', 'logs', 'crash-reports', 'config', 'kubejs', 'defaultconfigs', 'mods']:
    shutil.rmtree(os.path.join(SRV, n), ignore_errors=True)
shutil.copytree(os.path.join(ROOT, 'mods-100', 'server'), os.path.join(SRV, 'mods'))
for sub in ['config', 'kubejs']:
    shutil.copytree(os.path.join(WT, sub), os.path.join(SRV, sub), dirs_exist_ok=True)
for t in os.listdir(os.path.join(HERE, 'server_scripts')):
    shutil.copy2(os.path.join(HERE, 'server_scripts', t), os.path.join(SRV, 'kubejs', 'server_scripts'))
open(os.path.join(SRV, 'ops.json'), 'w').write('[{"uuid":"00000000-0000-0000-0000-000000000001","name":"WFTest","level":4,"bypassesPlayerLimit":false}]')
# client: copy of client-test (mods, options), pack kubejs/config on top, no saves
if not os.path.exists(CLI):
    shutil.copytree(os.path.join(ROOT, 'client-test'), CLI, ignore=shutil.ignore_patterns('saves', 'logs', 'crash-reports', 'launch_out.log'))
shutil.rmtree(os.path.join(CLI, 'kubejs'), ignore_errors=True)
shutil.copytree(os.path.join(WT, 'kubejs'), os.path.join(CLI, 'kubejs'))
shutil.copytree(os.path.join(WT, 'config'), os.path.join(CLI, 'config'), dirs_exist_ok=True)
print('ready', SRV, CLI)
