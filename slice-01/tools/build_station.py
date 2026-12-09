"""Builds the World Forge starting station as a vanilla structure NBT for Skyblock Builder.

Run:  pip install nbtlib && python3 build_station.py ../pack/config/skyblockbuilder/templates/islands/world_forge_station.nbt
Edit the layout below and re-run; the .nbt is a build artefact. Multiblock shapes come from multiblocks.py.

Coordinates: x 0..45 (west -> east), y 0..8, z 0..40 (north -> south). Deck y = 0, machines y = 1.
Main deck x0..40, z0..40 (41 x 41), Forge Core at (20, 1, 20). Two Collector pads hang off the east
edge over open void (x43..45), reached by short gangways.

Zones (the four Forge lines, as in the design doc):
  centre  Forge dais + Forge Core multiblock (pre-built, formed)
  east    FLOW gallery: seed Collector pad (running), second Collector pad (foundation only),
          Flux Condenser (running, hand crank), Flux Turbine casing (FLOW bay: no controller yet)
  west    LIFE support: 3 Hydroponic Beds, Station Planter, Condensation Tap (running);
          LIFE bay foundation for the Cultivation Planter
  south   CRUST bay foundation for the Strata Press; operator quarters + spawn
  north   AIR bay (offline until Stage III)
The NW/NE/SW quadrants are left empty as factory floor.
"""
import sys
import nbtlib
from nbtlib import Compound, List, Int, String, Byte, Double
from multiblocks import MULTIBLOCKS, PARTS, cells

DATA_VERSION = 3955  # Minecraft 1.21.1
SIZE = (46, 9, 41)
CORE = (20, 1, 20)

blocks = {}      # (x,y,z) -> (name, props, nbt)
def put(x, y, z, name, props=None, nbt=None):
    blocks[(x, y, z)] = (name, props or {}, nbt)

def machine(x, y, z, machine_id):
    put(x, y, z, 'custommachinery:custom_machine_block', None,
        {'machineID': String('worldforge:' + machine_id)})

def multiblock(x, y, z, machine_id, controller=True, only=None):
    """Places every part of a multiblock around the controller position (and the controller)."""
    for dx, dy, dz, ch in cells(machine_id):
        if only is None or dy in only:
            put(x + dx, y + dy, z + dz, PARTS[ch][0])
    if controller:
        machine(x, y, z, machine_id)

def sign(x, y, z, lines, facing_rot=8):
    msgs = List[String]([String('{"text":"%s"}' % l) for l in (lines + ['', '', '', ''])[:4]])
    empty = List[String]([String('{"text":""}')] * 4)
    put(x, y, z, 'minecraft:oak_sign', {'rotation': str(facing_rot)}, {
        'front_text': Compound({'messages': msgs, 'color': String('light_blue'), 'has_glowing_text': Byte(1)}),
        'back_text': Compound({'messages': empty}),
        'is_waxed': Byte(1)})
# sign rotation: 0 = text faces south, 4 = west, 8 = north, 12 = east

PLATE, TRIM, DAIS, BAY = ('worldforge:station_plating', 'worldforge:station_trim',
                          'worldforge:dais_plating', 'worldforge:bay_frame')
RAIL, LIGHT = 'worldforge:station_railing', 'worldforge:station_light_off'
N = 40  # deck edge index

# ---- deck (y = 0): trim edge, plating, trim walkways on the two axes through the Core
for x in range(0, N + 1):
    for z in range(0, N + 1):
        edge = x in (0, N) or z in (0, N)
        walk = x == CORE[0] or z == CORE[2]
        put(x, 0, z, TRIM if (edge or walk) else PLATE)
# floor lights: every 4 along the edges and the walkways
for i in range(0, N + 1, 4):
    for (x, z) in [(i, 0), (i, N), (0, i), (N, i), (i, CORE[2]), (CORE[0], i)]:
        put(x, 0, z, LIGHT)

# ---- Forge dais (9x9) + Forge Core multiblock (5x5: dais floor, pylons, conduit halo)
for x in range(16, 25):
    for z in range(16, 25):
        put(x, 0, z, DAIS)
for (x, z) in [(16, 16), (24, 16), (16, 24), (24, 24)]:
    put(x, 0, z, LIGHT)
multiblock(*CORE, 'forge_core')

# ---- east: Collector pads over the void (3x3, two blocks off the deck: open void on all sides)
def pad(cz, label):
    for x in range(43, 46):
        for z in range(cz - 1, cz + 2):
            put(x, 0, z, TRIM)
    for x in (41, 42):
        put(x, 0, cz, TRIM)                     # gangway
    sign(N - 1, 1, cz - 2, label, 4)            # just inside the deck edge, text toward the deck
pad(13, ['COLLECTOR PAD A', 'Seed Collector', '- ONLINE -'])
multiblock(44, 1, 13, 'void_collector')         # frame under, conduit on top
pad(27, ['COLLECTOR PAD B', 'Foundation laid', 'Needs: Collector,', 'Flux Conduit'])
multiblock(44, 1, 27, 'void_collector', controller=False, only=(-1,))   # foundation frame only

# FLOW gallery: Flux Condenser (running, hand crank on top) and the Turbine casing (FLOW bay)
multiblock(31, 1, 13, 'flux_condenser')
put(31, 2, 13, 'create:hand_crank', {'facing': 'up'})
sign(28, 1, 13, ['FLUX CONDENSER', 'Turn the crank', 'to condense Flux'], 4)
multiblock(31, 1, 20, 'flux_turbine', controller=False)               # casing only: centre left empty
sign(28, 1, 20, ['FLOW MODULE BAY', 'Turbine casing', 'ready. Install', 'controller inside'], 4)

# ---- west: LIFE support (pre-built, running) and the LIFE bay foundation
for i, crop in enumerate(['wheat', 'carrot', 'potato']):
    multiblock(5, 1, 12 + 4 * i, 'hydroponic_bed_' + crop)
multiblock(10, 1, 12, 'station_planter')
multiblock(10, 1, 16, 'condensation_tap')
sign(13, 1, 14, ['LIFE SUPPORT', '- ONLINE -', 'Beds, Planter,', 'Condensation Tap'], 12)
multiblock(10, 1, 21, 'cultivation_planter', controller=False, only=(-1,))  # 3x3 foundation
sign(13, 1, 21, ['LIFE MODULE BAY', 'Foundation laid', 'Build: Cultivation', 'Planter'], 12)

# ---- north: AIR bay (offline until Stage III)
for x in range(17, 24):
    for z in range(4, 9):
        put(x, 0, z, BAY)
sign(20, 1, 9, ['AIR MODULE BAY', '- OFFLINE -'], 0)

# ---- south: CRUST bay foundation (Strata Press) + operator quarters
multiblock(30, 1, 30, 'strata_press', controller=False, only=(-1,))      # 3x3 foundation
sign(27, 1, 30, ['CRUST MODULE BAY', 'Foundation laid', 'Build: Strata', 'Press'], 4)
for x in range(15, 19):
    put(x, 1, 38, 'sophisticatedstorage:barrel', {'facing': 'north'})
put(19, 1, 38, 'minecraft:lectern', {'facing': 'north'})   # operator terminal (decorative)
put(20, 1, 38, 'minecraft:crafting_table')

KIT = [('create:shaft', 24), ('create:cogwheel', 8), ('create:large_cogwheel', 4),
       ('create:gearbox', 2), ('create:mechanical_press', 1), ('create:basin', 1),
       ('create:fluid_pipe', 16), ('create:mechanical_pump', 1), ('create:fluid_tank', 1),
       ('create:andesite_casing', 2), ('create:andesite_alloy', 16),
       ('minecraft:copper_ingot', 16), ('minecraft:iron_ingot', 8), ('minecraft:iron_block', 1),
       ('minecraft:dried_kelp', 18), ('create:wrench', 1), ('create:goggles', 1), ('minecraft:bread', 16),
       # Multiblock parts: with the CRUST bay foundation, exactly one Strata Press (21 Frames, 1 Conduit),
       # plus Conduits for the second Collector and spares.
       ('worldforge:machine_frame', 12), ('worldforge:flux_conduit', 4)]
put(21, 1, 38, 'minecraft:chest', {'facing': 'north'}, {
    'CustomName': String('{"text":"Operator Locker"}'),
    'Items': List[Compound]([Compound({'Slot': Byte(i), 'id': String(k), 'count': Int(n)})
                             for i, (k, n) in enumerate(KIT)])})
sign(19, 1, 33, ['OPERATOR QUARTERS', 'Kit: Operator Locker', 'behind you'], 0)

# ---- railings (deck edge, gaps for the gangways) and pylons with lights
for i in range(0, N + 1):
    for (x, z) in [(i, 0), (0, i), (i, N), (N, i)]:
        if x == N and z in (13, 27):
            continue
        put(x, 1, z, RAIL)
for (x, z) in [(0, 0), (0, N), (N, 0), (N, N), (CORE[0], 0), (0, CORE[2]), (N, CORE[2]), (CORE[0], N)]:
    for y in range(1, 6):
        put(x, y, z, TRIM)
    put(x, 6, z, LIGHT)

# ---- encode
palette, index = [], {}
out_blocks = []
for (x, y, z), (name, props, nbt) in sorted(blocks.items()):
    assert 0 <= x < SIZE[0] and 0 <= y < SIZE[1] and 0 <= z < SIZE[2], (x, y, z, name)
    key = (name, tuple(sorted(props.items())))
    if key not in index:
        index[key] = len(palette)
        entry = Compound({'Name': String(name)})
        if props:
            entry['Properties'] = Compound({k: String(v) for k, v in props.items()})
        palette.append(entry)
    b = Compound({'pos': List[Int]([Int(x), Int(y), Int(z)]), 'state': Int(index[key])})
    if nbt is not None:
        b['nbt'] = Compound(nbt)
    out_blocks.append(b)

# Core marker one block above the Core: rings, lights and particles centre on it.
entities = List[Compound]([Compound({
    'pos': List[Double]([Double(CORE[0] + 0.5), Double(CORE[1] + 1.5), Double(CORE[2] + 0.5)]),
    'blockPos': List[Int]([Int(CORE[0]), Int(CORE[1] + 1), Int(CORE[2])]),
    'nbt': Compound({'id': String('minecraft:marker'), 'Tags': List[String]([String('wf_core')])})})])

root = Compound({
    'DataVersion': Int(DATA_VERSION),
    'size': List[Int]([Int(s) for s in SIZE]),
    'palette': List[Compound](palette),
    'blocks': List[Compound](out_blocks),
    'entities': entities,
})
out = sys.argv[1] if len(sys.argv) > 1 else 'world_forge_station.nbt'
nbtlib.File(root).save(out, gzipped=True)
print('wrote %s: %d blocks, %d palette entries' % (out, len(out_blocks), len(palette)))
