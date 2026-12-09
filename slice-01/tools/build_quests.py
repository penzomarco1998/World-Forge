"""Builds the FTB Quests chapter "Wake & Crust" (Stage 0-I) as SNBT.

Run: python3 build_quests.py <pack_dir>
Text lives here so it can be edited and diffed; IDs are stable hashes of the quest keys.
[SPIKE] FTB Quests 2101.x may migrate titles/descriptions into lang/en_us.snbt on first load;
open the book once in edit mode and save so the files are rewritten in the current format.
[SPIKE] Machine-item tasks match on the custommachinery:machine data component.
"""
import hashlib, os, re, sys

PACK = sys.argv[1] if len(sys.argv) > 1 else '../pack'
OUT = os.path.join(PACK, 'config/ftbquests/quests/chapters/wake_and_crust.snbt')

def qid(key):
    return hashlib.sha1(('worldforge:' + key).encode()).hexdigest()[:16].upper()

# ---------------------------------------------------------------- tiny SNBT writer
class D(float): pass      # double
class L(int): pass        # long
def key(k):
    # Bare keys only for plain names; component ids like custommachinery:machine must be quoted.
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
def item(id, n=1):
    return {'type': 'item', 'item': {'count': 1, 'id': id}, 'count': L(n)}
def machine(mid, n=1):
    return {'type': 'item', 'item': {'count': 1, 'id': 'custommachinery:custom_machine_item',
            'components': {'custommachinery:machine': 'worldforge:' + mid}}, 'count': L(n)}
def check(): return {'type': 'checkmark'}
def observe(block, desc_ticks=0):
    return {'type': 'observation', 'observe_type': 0, 'to_observe': block, 'timer': L(desc_ticks)}
def stage(name): return {'type': 'stage', 'stage': name}
def fluid(id, mb): return {'type': 'fluid', 'fluid': id, 'amount': L(mb)}
def r_item(id, n=1): return {'type': 'item', 'item': {'count': n, 'id': id}}
def r_cmd(cmd): return {'type': 'command', 'command': cmd, 'elevate_perms': True, 'silent': True}

quests = []
def quest(key, x, y, title, subtitle, desc, tasks, deps=(), rewards=(), shape=None, size=None):
    q = {'id': qid(key), 'x': D(x), 'y': D(y), 'title': title, 'subtitle': subtitle,
         'description': desc, 'dependencies': [qid(d) for d in deps]}
    if shape: q['shape'] = shape
    if size: q['size'] = D(size)
    q['tasks'] = [dict({'id': qid('%s/t%d' % (key, i))}, **t) for i, t in enumerate(tasks)]
    q['rewards'] = [dict({'id': qid('%s/r%d' % (key, i))}, **r) for i, r in enumerate(rewards)]
    quests.append(q)

# ================================================================= STAGE 0 — WAKE
quest('wake', 0, 0, 'Operator, Wake Up', 'Station log, entry 1',
      ['&dOperator. Systems are mostly dark.',
       '',
       'This is a &6World Forge&r station. It was sent into the void with one job: build a world out of nothing.',
       'Nothing here is free for long. The farm, the planter and the tap keep you alive, not productive.',
       '',
       'The &6Forge Core&r in the middle is dark. The four bays around it are offline. Light them, one line at a time.'],
      [check()], shape='gear', size=2.0)

quest('collector', 2, 0, 'What Still Runs', 'The void is not empty',
      ['The &5Void Collector&r on the east overhang draws &5Void Flux&r out of open void.',
       '',
       'The more open air around and below a Collector, the more Flux it pulls: 15, 30 or 50 mB per second.',
       'Two Collectors closer than 4 blocks interfere and stop. Growth means building out, not packing in.',
       'If a machine stops, its status light (top right of its screen, or Jade) says why.',
       '',
       'Look at the Collector.'],
      [observe('custommachinery:custom_machine_block')], deps=['wake'])

quest('crank', 4, 0, 'Turn the Crank', 'Hands before machines',
      ['The &5Flux Condenser&r next to the Collector turns Flux into &5Void Motes&r.',
       'It needs rotation. For now, that means you: hold right-click on the hand crank.',
       '',
       'Pipe Flux from the Collector into the Condenser first (pipes and a pump are in the Operator Locker).'],
      [item('worldforge:void_mote', 8)], deps=['collector'], rewards=[r_item('minecraft:bread', 8)])

quest('inert', 6, -1, 'Matter From Nothing', 'Compacting',
      ['Two Motes pressed together in a basin become &7Inert Matter&r: the feedstock of everything.',
       'Mechanical Press over a Basin. The crank can drive it, slowly.'],
      [item('worldforge:inert_matter', 4)], deps=['crank'])

quest('coil', 6, 1, 'Flux Coil', 'Copper that remembers',
      ['Motes wrapped around copper hold a charge. Every World Forge machine starts with a few.',
       'You have 16 copper in the Locker. Spend it wisely: more copper comes in Stage I.'],
      [item('worldforge:flux_coil', 4)], deps=['crank'])

quest('turbine', 8, 0, 'Flux Turbine', 'Burn some, build some',
      ['The &5Flux Turbine&r burns 25 mB of Flux per second to make 64 RPM (1024 SU).',
       '',
       'Every mB you burn is a mB you do not build with. That trade-off follows you for the whole pack.',
       'There are no water wheels or windmills on this station.'],
      [machine('flux_turbine')], deps=['inert', 'coil'], rewards=[r_item('create:fluid_pipe', 8)])

quest('power', 10, 0, 'Station Power Restored', 'Lights',
      ['Feed the Turbine and let it spin.',
       '',
       'The first time any Turbine runs, the station lights come back on.'],
      [stage('wf_turbine_online')], deps=['turbine'], shape='hexagon', size=1.5)

quest('let_it_run', 12, -1, 'Let It Run', 'Your hands are free',
      ['Put the Turbine on the Condenser and the Press, and stop cranking.',
       'If you are still clicking, something is not connected.'],
      [item('worldforge:void_mote', 64)], deps=['power'])

quest('edge', 12, 1, 'Edge of Nothing', 'Build outward',
      ['One Collector will not feed a Forge. Build a platform out into the void and place a second Collector there.',
       '',
       '&eExposure&r: open air in a 7x3x7 box around it, from the floor layer up. Overhangs and thin walkways beat solid floor.',
       '&eSpacing&r: at least 4 blocks from any other Collector.',
       '&eLimit&r: 2 Collectors until the Crust stage is done (4 in Flow, 6 after). Grow them with Vanes instead.'],
      [machine('void_collector')], deps=['power'])

quest('strata_press', 14, 0, 'Strata Press', 'Stage 0 complete',
      ['Inert Matter pressed in layers becomes stone, and stone carries metal.',
       '',
       'The &6Strata Press&r needs 64 RPM. It runs faster the faster you spin it.',
       '',
       '&aStage 0 complete.&r The Crust bay is next.'],
      [machine('strata_press')], deps=['let_it_run', 'edge'], shape='hexagon', size=1.5)

# ================================================================= STAGE I — CRUST
quest('forged_stone', 16, 0, 'Forged Stone', 'The first ground',
      ['4 Inert Matter press into 3 &7Forged Stone&r and 1 &8Dross&r.',
       'Forged Stone works like stone for tools and furnaces.',
       'Keep the Dross. Nothing the Forge makes is waste.'],
      [item('worldforge:forged_stone', 32)], deps=['strata_press'])

quest('andesite', 18, -2, 'Andesite From Strata', 'Create, properly',
      ['2 Forged Stone + 1 Inert Matter in the Press give 2 Andesite.',
       'Andesite + iron nuggets give Andesite Alloy, and Create opens up.'],
      [item('create:andesite_alloy', 16)], deps=['forged_stone'])

quest('ferrous', 18, 0, 'Ferrous Lode', 'Iron, compressed',
      ['2 Forged Stone + 2 Inert Matter + 100 mB Flux press into a &7Ferrous Lode&r.',
       'Flux goes in as a fluid: pipe it into the Press.'],
      [item('worldforge:ferrous_lode', 4)], deps=['forged_stone'])

quest('crusher', 20, -1, 'The One Crusher', 'Exactly one crushing step',
      ['Crushing Wheels break a Lode into 2 crushed ore and sometimes Dross.',
       'Lodes are the only thing worth crushing here. There is no gravel, no sand, no dust chain.'],
      [item('create:crushing_wheel', 2)], deps=['andesite', 'ferrous'])

quest('iron', 22, -1, 'First Iron', 'Smelt, or wash for nuggets',
      ['Smelt crushed iron in a furnace (Biofuel burns well), or blow it through a fan and a campfire.'],
      [item('minecraft:iron_ingot', 16)], deps=['crusher'],
      rewards=[r_item('sophisticatedstorage:barrel', 2)])

quest('storage', 24, -2, 'Sorted Storage', 'One screen for everything',
      ['Chests everywhere is how stations die. Tom\'s Simple Storage: an &eInventory Connector&r ties your barrels and chests together, a &eStorage Terminal&r shows them all.',
       'Both are made from planks, chests, iron, copper and strata. No rare parts.'],
      [item('toms_storage:storage_terminal'), item('toms_storage:inventory_connector')],
      deps=['iron'], rewards=[r_item('toms_storage:inventory_cable', 16)])

quest('cupric', 20, 1, 'Cupric Lode', 'Water is short',
      ['2 Forged Stone + 1 Inert Matter + 250 mB Water press into a &6Cupric Lode&r.',
       '',
       'The Condensation Tap gives 600 mB a minute. That is not much.'],
      [item('worldforge:cupric_lode', 4)], deps=['ferrous'])

quest('dew', 22, 2, 'Flux Dew', 'Water, at a price',
      ['Mix 1000 mB Flux with 1 Inert Matter to get 250 mB Water.',
       'It works. It is expensive. A real water line comes with the Flow stage.'],
      [fluid('minecraft:water', 1000)], deps=['cupric'])

quest('planter', 18, 3, 'Dross Has a Use', 'The seed of the Life line',
      ['The &2Cultivation Planter&r feeds on Dross and water and grows &2Biomass&r.',
       'It needs 32 RPM.'],
      [machine('cultivation_planter')], deps=['forged_stone', 'cupric'])

quest('biofuel', 20, 4, 'Biomass and Biofuel', 'Heat from life',
      ['Compact 4 Biomass into 1 Biofuel. It burns twice as long as coal.'],
      [item('worldforge:biofuel', 4)], deps=['planter'])

quest('slides', 22, 4, 'Culture Slides', 'Grow something specific',
      ['A Culture Slide in the Planter turns Dross + Biomass + water into something useful:',
       '&3Aquatic&r: kelp. &fFibrous&r: string. &aGelatinous&r: slime.',
       'Slides wear out after 64 uses.'],
      [item('worldforge:culture_slide_aquatic'), item('worldforge:culture_slide_fibrous'),
       item('worldforge:culture_slide_gelatinous')], deps=['biofuel'])

quest('belts', 24, 4, 'Belts at Last', 'Kelp from the Planter',
      ['Dry the kelp. Make belts. Stop carrying things.'],
      [item('create:belt_connector', 8)], deps=['slides'])

quest('stator', 24, 0, 'Turbine Stator', 'Grow in place',
      ['One Strata Press at 64 RPM cannot keep up with the Forge. Do not build five.',
       'A &5Turbine Stator&r in a Turbine raises its speed by half. Two fit.'],
      [item('worldforge:turbine_stator')], deps=['iron', 'cupric'])

quest('vane', 26, -1, 'Collector Vanes', 'Reach into the void',
      ['A &5Collector Vane&r within 3 blocks of a Collector adds &e10 mB/s&r, if there are 8 blocks of open void under it.',
       'A Mk I Collector uses up to 3 Vanes. A Vane between two Collectors counts for the nearer one only.',
       '',
       'Two Collectors with 3 Vanes each make 160 mB/s: enough for the Crust stage. Later Tuners raise the limit to 6 and 10.'],
      [item('worldforge:collector_vane', 3)], deps=['iron'])

quest('charge', 26, 3, 'Crust Charge', 'Still warm from the void',
      ['The Forge only takes matter that was just made. A &6Charge Mold&r in a Strata Press turns 2 Forged Stone + 100 mB Flux into a &6Crust Charge&r.',
       '',
       'A Charge stays fresh for &e60 seconds&r. The Core turns stale ones into Dross. Make them while the Forge runs, not before.'],
      [item('worldforge:crust_charge', 1)], deps=['forged_stone', 'cupric'])

quest('forge1', 28, 1, 'Forge Stage I: Crust', 'Sustain it',
      ['Feed the &6Forge Core&r every 40 seconds: &76 Forged Stone&r, &71 Ferrous Lode&r, &61 Cupric Lode&r and &61 fresh Crust Charge&r, at 32 RPM.',
       '',
       'It needs &e15 cycles in a row&r (10 minutes). If a cycle starts more than 7 seconds late, the count starts over.',
       'You cannot stockpile your way through this: Charges go stale in a minute. Build the line, then watch it run.',
       '',
       'When it holds, the Forge will shape the first ground around the station.'],
      [stage('wf_stage_1')], deps=['stator', 'belts', 'dew', 'vane', 'charge'], shape='gear', size=2.5)

def write_chapter(key, filename, title, icon, order):
    global quests
    chapter = {
        'id': qid('chapter/' + key),
        'group': '',
        'order_index': order,
        'filename': filename,
        'title': title,
        'icon': {'count': 1, 'id': icon},
        'default_quest_shape': '',
        'default_hide_dependency_lines': False,
        'quests': quests,
        'quest_links': [],
    }
    out = os.path.join(PACK, 'config/ftbquests/quests/chapters/%s.snbt' % filename)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w') as f:
        f.write(snbt(chapter) + '\n')
    print('wrote %s: %d quests' % (out, len(quests)))
    quests = []

write_chapter('wake_and_crust', 'wake_and_crust', 'Wake & Crust', 'worldforge:forged_stone', 0)

# Stages II-V: docs/stages-2-5.md
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'quests_late.py')).read())

# Support mods: pack/mods.json
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'quests_mods.py')).read())
