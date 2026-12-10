"""Builds the World Forge FTB Quests book (FTB Quests 2101.1.x, MC 1.21.1) as SNBT.

Run: python3 build_quests.py <pack_dir> [--items items.txt] [--reachable reachable.txt]

Chapters live in quests_early.py (Wake, Crust), quests_late.py (Flow, Air, Life, Genesis) and
quests_mods.py (Station Systems). This file holds the helpers, the writer and the checks.

Output, all under <pack_dir>/config/ftbquests/quests/:
  data.snbt            book settings (flexible progression, title)
  chapters/*.snbt      quest structure only (ids, positions, deps, tasks, rewards)
  lang/en_us.snbt      every title, subtitle and description (the format FTB Quests 2101 saves itself,
                       so the book is never rewritten on first load)

Rules the checks enforce (they abort the build):
  * every dependency exists, no cycles, every quest reachable from the first quest of the book;
  * only task types FTB Quests 2101 knows (the stage task is "gamestage", NOT "stage": a wrong type
    loads as "Unknown type" and can never complete, which broke every Forge-stage quest before);
  * machine tasks match the custommachinery:machine component (otherwise ANY machine completes them);
  * no fluid tasks (FTB fluid tasks only fill through a Task Screen block): use bucket items instead;
  * with --items, every item id exists in the registry dump (/wfitems on the test server);
  * with --reachable, every task item can be crafted from the start (tools/headless reach_all.py).
IDs are stable hashes of the quest keys: keep a quest's key when you edit it, or players lose progress.
"""
import hashlib, os, re, sys

args = sys.argv[1:]
def opt(name):
    if name in args:
        i = args.index(name); v = args[i + 1]; del args[i:i + 2]; return v
    return None
ITEMS_FILE, REACH_FILE = opt('--items'), opt('--reachable')
PACK = args[0] if args else '../pack'
QDIR = os.path.join(PACK, 'config/ftbquests/quests')
HERE = os.path.dirname(os.path.abspath(__file__))

def qid(key):
    # FTB Quests parses ids with Long.parseLong(hex): anything from 8000000000000000 up overflows, is read as 0
    # and silently replaced by a random id on every load (titles, deps and progress then point at nothing).
    # Clearing the top bit keeps every id a positive long; ids that were already valid do not change.
    h = int(hashlib.sha1(('worldforge:' + key).encode()).hexdigest()[:16], 16) & 0x7FFFFFFFFFFFFFFF
    return '%016X' % max(h, 2)

# ---------------------------------------------------------------- tiny SNBT writer
class D(float): pass      # double
class L(int): pass        # long
def key(k):
    return k if re.fullmatch(r'[A-Za-z0-9_.+-]+', k) else snbt(k)
def snbt(v, ind=0):
    pad, pad1 = '\t' * ind, '\t' * (ind + 1)
    if isinstance(v, bool): return 'true' if v else 'false'
    if isinstance(v, D): return '%sd' % repr(float(v))
    if isinstance(v, L): return '%dL' % v
    if isinstance(v, int): return str(v)
    if isinstance(v, str): return '"%s"' % v.replace('\\', '\\\\').replace('"', '\\"')
    if isinstance(v, list):
        if not v: return '[ ]'
        return '[\n' + '\n'.join(pad1 + snbt(x, ind + 1) for x in v) + '\n' + pad + ']'
    if isinstance(v, dict):
        if not v: return '{ }'
        return '{\n' + '\n'.join('%s%s: %s' % (pad1, key(k), snbt(x, ind + 1)) for k, x in v.items()) + '\n' + pad + '}'
    raise TypeError(v)

# ---------------------------------------------------------------- task / reward helpers
W = lambda x: 'worldforge:' + x
def item(id, n=1):
    return {'type': 'item', 'item': {'count': 1, 'id': id}, 'count': L(n)}
def machine(mid, n=1):
    # fuzzy = the task's components must be on the stack; without it every CM machine item matches.
    return {'type': 'item', 'item': {'count': 1, 'id': 'custommachinery:custom_machine_item',
            'components': {'custommachinery:machine': 'worldforge:' + mid}}, 'count': L(n),
            'match_components': 'fuzzy'}
def check(): return {'type': 'checkmark'}
def observe(block):
    return {'type': 'observation', 'observe_type': 0, 'to_observe': block, 'timer': L(0)}
def stage(name): return {'type': 'gamestage', 'stage': name}
def dim(name): return {'type': 'dimension', 'dimension': name}
def bucket(fluid_id):
    """A fluid shown as a filled bucket: FTB fluid tasks can't be completed without a Task Screen."""
    return item(fluid_id + '_bucket') if ':' in fluid_id else item(W(fluid_id + '_bucket'))
def r_item(id, n=1): return {'type': 'item', 'item': {'count': 1, 'id': id}, 'count': n}
def r_xp(n): return {'type': 'xp', 'xp': n}
def r_cmd(cmd):
    # Runs on the server for the claiming player (@p = that player). Used for the station-log title cards only.
    return {'type': 'command', 'command': cmd, 'permission_level': 2, 'silent': True}
def r_title(title, sub, color='gold'):
    t = '{"text":"%s","color":"%s"}' % (title, color)
    st = '{"text":"%s","color":"gray"}' % sub
    return [r_cmd('/title @p subtitle ' + st), r_cmd('/title @p title ' + t),
            r_cmd('/playsound minecraft:ui.toast.challenge_complete master @p')]

TASK_TYPES = {'item', 'checkmark', 'observation', 'gamestage', 'dimension'}
REWARD_TYPES = {'item', 'xp', 'command'}

# Reward rules (docs/quests.md): rewards save time, never a production line. These may never be rewards:
# anything that counts toward a Forge stage, opens a stage, or is a resource producer.
FORBIDDEN_REWARDS = {W(x) for x in (
    'inert_matter', 'forged_stone', 'dross', 'ferrous_lode', 'cupric_lode', 'pale_lode', 'biomass', 'biofuel',
    'crust_charge', 'flow_charge', 'air_charge', 'life_charge', 'genesis_charge', 'storm_charge', 'cinder',
    'resonant_crystal', 'living_soil', 'grove_spore', 'dormant_seed', 'turbine_stator', 'collector_vane',
    'collector_tuner', 'collector_tuner_storm', 'collector_tuner_resonant', 'condenser_fin', 'tower_section',
    'rift_key_shelf', 'rift_key_field', 'rift_key_grove', 'charge_mold')} | {
    'custommachinery:custom_machine_item', 'functionalstorage:water_generator_upgrade',
    'sophisticatedbackpacks:infinity_upgrade', 'minecraft:water_bucket', 'minecraft:lava_bucket',
    'minecraft:iron_ingot', 'minecraft:copper_ingot', 'minecraft:gold_ingot', 'create:zinc_ingot', 'minecraft:diamond'}
MAX_REWARD_STACK = 32
# XP per quest by chapter (set before each chapter); milestone quests (gear shape) get 4x.
XP = [10]

# ---------------------------------------------------------------- book model
chapters = []          # (meta, quests)
quests = []            # current chapter
lang = {}              # translation key -> str or list
all_quests = {}        # key -> (chapter filename, quest dict)
order = [0]

def quest(key, x, y, title, subtitle, desc, tasks, deps=(), rewards=(), shape=None, size=None, optional=False, xp=None):
    if key in all_quests: raise SystemExit('duplicate quest key: ' + key)
    rewards = [r_xp(xp if xp is not None else XP[0] * (4 if shape == 'gear' else 1))] + [
        x for r in rewards for x in (r if isinstance(r, list) else [r])]
    q = {'id': qid(key), 'x': D(x), 'y': D(y), 'dependencies': [qid(d) for d in deps]}
    if shape: q['shape'] = shape
    if size: q['size'] = D(size)
    if optional: q['optional'] = True
    q['tasks'] = [dict({'id': qid('%s/t%d' % (key, i))}, **t) for i, t in enumerate(tasks)]
    q['rewards'] = [dict({'id': qid('%s/r%d' % (key, i))}, **r) for i, r in enumerate(rewards)]
    q['_key'], q['_deps'] = key, list(deps)
    q['_lore'] = shape in ('gear', 'heart') or tasks == [check()] or optional
    lang['quest.%s.title' % q['id']] = title
    if subtitle: lang['quest.%s.quest_subtitle' % q['id']] = subtitle
    if desc: lang['quest.%s.quest_desc' % q['id']] = list(desc)
    quests.append(q)
    all_quests[key] = q

def write_chapter(key, filename, title, icon, subtitle=None):
    global quests
    cid = qid('chapter/' + key)
    meta = {'id': cid, 'group': '', 'order_index': order[0], 'filename': filename,
            'icon': {'count': 1, 'id': icon}, 'default_quest_shape': '', 'default_hide_dependency_lines': False}
    order[0] += 1
    lang['chapter.%s.title' % cid] = title
    if subtitle: lang['chapter.%s.chapter_subtitle' % cid] = list(subtitle)
    chapters.append((meta, quests))
    quests = []

# ---------------------------------------------------------------- chapters
for part in ('quests_early.py', 'quests_late.py', 'quests_mods.py'):
    exec(open(os.path.join(HERE, part)).read())

# ---------------------------------------------------------------- icons
# Quests without an item task would show FTB's default icons (a game controller for stage tasks, a picture for
# observation). Give them a pack item instead.
ICONS = {
    'wake': 'minecraft:redstone_lamp', 'manual': 'minecraft:book', 'locker': 'minecraft:chest',
    'collector': W('flux_conduit'), 'power': 'minecraft:lantern', 'let_it_run': 'create:hand_crank',
    'crust': W('forged_stone'), 'forge_ready': W('crust_charge'), 'forge1': W('forged_stone'),
    'flow': 'minecraft:water_bucket', 'forge2_cycle': W('flow_charge'), 'forge2': 'minecraft:water_bucket',
    'air': 'minecraft:feather', 'coolant': W('cold_vapor_bucket'), 'forge3_cycle': W('air_charge'), 'forge3': 'minecraft:feather',
    'life': 'minecraft:moss_block', 'forge4_cycle': W('life_charge'), 'forge4': 'minecraft:moss_block',
    'genesis': 'minecraft:nether_star', 'forge5_cycle': W('genesis_charge'), 'forge5': 'minecraft:nether_star',
    'look': 'minecraft:spyglass', 'upkeep': 'minecraft:grass_block', 'sys': 'functionalstorage:oak_1',
    'decor': 'create:copycat_panel', 'shelf_go': W('rift_key_shelf'),
    'shelf_logs': W('operator_terminal'), 'field_logs': W('operator_terminal'), 'grove_logs': W('operator_terminal'),
    'routes3': W('forged_stone'), 'routes4': W('pale_lode'),
}
for k, q in all_quests.items():
    if k in ICONS: q['icon'] = {'count': 1, 'id': ICONS[k]}
    elif not any(t['type'] == 'item' for t in q['tasks']): print('WARN %s has no item task and no icon' % k)

# ---------------------------------------------------------------- checks
errors = []
def err(m): errors.append(m)
known = set(all_quests)
for k, q in all_quests.items():
    for d in q['_deps']:
        if d not in known: err('%s depends on unknown quest %s' % (k, d))
    if not q['tasks']: err('%s has no tasks' % k)
    for t in q['tasks']:
        if t['type'] not in TASK_TYPES: err('%s: task type %s' % (k, t['type']))
        if t['type'] == 'item' and t['item']['id'] == 'custommachinery:custom_machine_item' and t.get('match_components') != 'fuzzy':
            err('%s: machine task without component matching' % k)
    for r in q['rewards']:
        if r['type'] not in REWARD_TYPES: err('%s: reward type %s' % (k, r['type']))
        if r['type'] == 'item':
            rid = r['item']['id']
            if rid in FORBIDDEN_REWARDS or 'creative' in rid: err('%s: %s may not be a reward' % (k, rid))
            if r['count'] > MAX_REWARD_STACK: err('%s: reward of %d %s is too big' % (k, r['count'], rid))
    if not [r for r in q['rewards'] if r['type'] == 'item'] and not q.get('_lore'):
        err('%s gives no item reward (add one, or mark it lore=True)' % k)
ids = {}
for meta, qs in chapters:
    for o in [meta] + qs + [x for q in qs for x in q['tasks'] + q['rewards']]:
        i = o['id']
        if int(i, 16) >= 1 << 63 or int(i, 16) < 2: err('id %s does not fit a positive long' % i)
        if i in ids: err('duplicate id %s' % i)
        ids[i] = True
# cycles + reachability from the root (first quest with no deps in the first chapter)
roots = [q['_key'] for q in chapters[0][1] if not q['_deps']]
if len(roots) != 1: err('expected exactly one root quest, got %s' % roots)
children = {k: [] for k in known}
for k, q in all_quests.items():
    for d in q['_deps']:
        if d in children: children[d].append(k)
seen, stack = set(), list(roots)
while stack:
    k = stack.pop()
    if k in seen: continue
    seen.add(k); stack.extend(children[k])
for k in sorted(known - seen):
    if not all_quests[k]['_deps']: err('%s has no dependencies (only the first quest may be a root)' % k)
    else: err('%s is not reachable from %s' % (k, roots))
state = {}
def visit(k, path):
    if state.get(k) == 1: err('dependency cycle: ' + ' -> '.join(path + [k])); return
    if state.get(k) == 2: return
    state[k] = 1
    for d in all_quests[k]['_deps']:
        if d in all_quests: visit(d, path + [k])
    state[k] = 2
for k in known: visit(k, [])
# positions
for meta, qs in chapters:
    pos = {}
    for q in qs:
        p = (float(q['x']), float(q['y']))
        if p in pos: err('%s overlaps %s in %s' % (q['_key'], pos[p], meta['filename']))
        pos[p] = q['_key']
# item ids
task_items = set()
for q in all_quests.values():
    for t in q['tasks']:
        if t['type'] == 'item': task_items.add(t['item']['id'])
    for r in q['rewards']:
        if r['type'] == 'item': task_items.add(r['item']['id'])
icon_items = {m['icon']['id'] for m, _ in chapters} | set(ICONS.values())
# Parts added by the station rebuild (multiblock machines); not in older registry dumps.
PENDING = {W('machine_frame'), W('flux_conduit'), W('grow_lamp'), W('forge_pylon')}
# Craftable once PR 10 (levitite compacting recipe) merges.
PENDING |= {'aeronautics:levitite'}
# Expandable platform (PR 13), newer than the registry dumps.
PENDING |= {W('deck_layer'), W('station_plating'), W('void_grating')}
PENDING |= {W('operator_terminal')}   # 2026-12-10 fragment ruins (newer than the registry dump)
# Station add-ons (station thread, branch claude/project-thread-rhoyn4).
PENDING |= {'createdeco:industrial_iron_catwalk', 'createdeco:industrial_iron_catwalk_stairs',
            'createdeco:yellow_industrial_iron_lamp', 'escalated:metal_walkway_steps', 'create_hypertube:hypertube'}
def load(path): return {l.strip() for l in open(path, encoding='utf-8', errors='replace') if l.strip()}
if ITEMS_FILE:
    reg = load(ITEMS_FILE)
    for i in sorted((task_items | icon_items) - reg - PENDING): err('unknown item id: ' + i)
if REACH_FILE:
    reach = load(REACH_FILE)
    for i in sorted(task_items - reach - PENDING - {'custommachinery:custom_machine_item'}): err('item not craftable from the start: ' + i)
if errors:
    print('\n'.join('ERROR ' + e for e in errors)); raise SystemExit(1)

# ---------------------------------------------------------------- write
chap_dir = os.path.join(QDIR, 'chapters')
os.makedirs(chap_dir, exist_ok=True)
for f in os.listdir(chap_dir):
    if f.endswith('.snbt'): os.remove(os.path.join(chap_dir, f))
total = 0
for meta, qs in chapters:
    clean = [{k: v for k, v in q.items() if not k.startswith('_')} for q in qs]
    with open(os.path.join(chap_dir, meta['filename'] + '.snbt'), 'w') as f:
        f.write(snbt(dict(meta, quests=clean, quest_links=[])) + '\n')
    total += len(qs)
    print('chapter %-16s %3d quests' % (meta['filename'], len(qs)))
os.makedirs(os.path.join(QDIR, 'lang'), exist_ok=True)
lang['file.0000000000000001.title'] = 'World Forge'
with open(os.path.join(QDIR, 'lang/en_us.snbt'), 'w') as f:
    f.write(snbt(dict(sorted(lang.items()))) + '\n')
data = {'version': 13, 'default_reward_team': False, 'default_consume_items': False,
        'default_autoclaim_rewards': 'disabled', 'default_quest_shape': 'circle',
        'default_quest_disable_jei': False, 'emergency_items_cooldown': 300, 'drop_loot_crates': False,
        'disable_gui': False, 'grid_scale': D(0.5), 'pause_game': False,
        'lock_message': 'Finish the quests before this one first.',
        # flexible: a task counts even if you got there before the book did (items made early, a stage
        # already reached). Linear left quests looking stuck when the player was ahead of the book.
        'progression_mode': 'flexible', 'detection_delay': 20, 'show_lock_icons': True,
        'drop_book_on_death': False, 'hide_excluded_quests': False}
with open(os.path.join(QDIR, 'data.snbt'), 'w') as f:
    f.write(snbt(data) + '\n')
print('total %d quests in %d chapters, %d text entries' % (total, len(chapters), len(lang)))
