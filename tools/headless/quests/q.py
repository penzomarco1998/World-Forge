"""q.py [cmd ...] : send console commands, wait, run /wfq, print summary, newly-done since last call, titles check."""
import sys, time, os, json, re
S = os.path.expanduser('~/mnt/World Forge/quests-test-server')
def send(*c): open(S + '/console_in.txt', 'a', encoding='utf-8').write('\n'.join(c) + '\n')
cmds = [a for a in sys.argv[1:] if a != '--all']
if cmds: send(*cmds); time.sleep(4)
mark = 'probe%d' % int(time.time())
send('say ' + mark, 'wfq'); time.sleep(4)
L = open(S + '/logs/latest.log', encoding='utf-8', errors='replace').read().split('\n')
i = max(k for k, l in enumerate(L) if mark in l)
rows = [l.split('[QQ]', 1)[1] for l in L[i:] if '[QQ]' in l]
state = {}
for r in rows:
    if r.startswith('|'):
        _, st, ch, qid, title = r.split('|', 4); state[qid] = (st, title)
    elif r.startswith('summary') or r.startswith('ERR'): print(r)
prev = json.load(open('state.json')) if os.path.exists('state.json') else {}
json.dump(state, open('state.json', 'w'))
for q, (st, t) in state.items():
    if prev.get(q, [None])[0] != st: print('  %-4s -> %-4s %s' % (prev.get(q, ['?'])[0], st, t))
if '--all' in sys.argv:
    for q, (st, t) in sorted(state.items(), key=lambda x: x[1]): print(st, q, t)
