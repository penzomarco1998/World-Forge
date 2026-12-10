"""Builds the World Forge starting station as a vanilla structure NBT for Skyblock Builder.

Run:  pip install nbtlib && python3 build_station.py ../pack/config/skyblockbuilder/templates/islands/world_forge_station.nbt
Edit the layout below and re-run; the .nbt is a build artefact. Multiblock shapes come from multiblocks.py.

Coordinates: x 0..45 (west -> east), y 0..8, z 0..40 (north -> south). Deck y = 0, machines y = 1.
Main deck x0..40, z0..40 (41 x 41), Forge Core at (20, 1, 20). Two Collector pads hang off the east
edge over open void (x43..45), reached by short gangways.

Zones (the four Forge lines, as in the design doc):
  centre  Forge dais + Forge Core multiblock (pre-built, formed)
  east    FLOW gallery: seed Collector pad (running) with the Flux Condenser against it (hand crank,
          fed by the Collector's auto-output), second Collector pad (foundation only), FLOW bay floor
          (empty: the player's first Flux Turbine goes here)
  west    LIFE support: 3 Hydroponic Beds, Station Planter, Condensation Tap (running);
          LIFE bay foundation for the Cultivation Planter
  south   CRUST bay foundation for the Strata Press; operator quarters + spawn
  north   AIR bay (offline until Stage III)
The NW/NE/SW quadrants are left empty as factory floor.

Station look (2026-12-10, Marco: "make the station better"; built from Create, Create Deco and the
World Forge shell blocks, no new block ids):
  hull     a stepped keel under the deck (6 layers, industrial iron hull, trim bands with station lights)
           so the station reads as a ship in the void from every side; keel lights at the bottom
  arch     metal girder arch over the Forge dais with station lights on the ring
  south    Operator Quarters: a cabin (windows, door, cage lamps, bed, toolbox, storage wall, locker)
           with an Observation Deck on its roof (catwalk stairs up the west side); spawn in front of it
  bins     Mote Bin next to the Condenser, a barrel against each Hydroponic Bed and the Station Planter,
           a Water Reserve tank on the Condensation Tap (all of them auto-output into those)
  pads     catwalk gangways, girder struts under the Collector pads
Template y: the deck sits at y = Y0 (hull below it); templates.json5 offsets the template by -Y0 so the
deck stays at the island height and every deck-relative coordinate (tests, Core marker) is unchanged.
"""
import sys
import nbtlib
from nbtlib import Compound, List, Int, String, Byte, Double
from multiblocks import MULTIBLOCKS, PARTS, cells

DATA_VERSION = 3955  # Minecraft 1.21.1
Y0 = 6                # hull depth: template y of the deck (all coordinates below are deck-relative)
SIZE = (46, Y0 + 10, 41)
CORE = (20, 1, 20)    # deck-relative
SPAWN = (20, 1, 31)   # deck-relative, facing north toward the Core (templates.json5 adds Y0)

blocks = {}      # (x,y,z) template coords -> (name, props, nbt)
def put(x, y, z, name, props=None, nbt=None):
    blocks[(x, y + Y0, z)] = (name, props or {}, nbt)
def at(x, y, z):
    return blocks.get((x, y + Y0, z), (None,))[0]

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
        put(x, 0, cz, 'createdeco:industrial_iron_catwalk', {'bottom': 'true'})   # gangway
    # struts under the pad: girder column from the pad centre down to a station light
    for y in (-1, -2, -3):
        put(44, y, cz, 'create:metal_girder', {'axis': 'y', 'top': 'true', 'bottom': 'true'})
    put(44, -4, cz, LIGHT)
    for x in (41, 42, 43):
        put(x, -1, cz, 'create:metal_girder', {'axis': 'x', 'top': 'true', 'bottom': 'true'})
    sign(N - 1, 1, cz - 2, label, 4)            # just inside the deck edge, text toward the deck
pad(13, ['COLLECTOR PAD A', 'Seed Collector', '- ONLINE -'])
multiblock(44, 1, 13, 'void_collector')         # frame under, conduit on top
pad(27, ['COLLECTOR PAD B', 'Foundation laid', 'Needs: Collector,', 'Flux Conduit'])
multiblock(44, 1, 27, 'void_collector', controller=False, only=(-1,))   # foundation frame only

# Flux Condenser (single block since 2026-12-10) against the seed Collector, hand crank on top: the
# Collector pushes Flux straight into it, so the first Motes need no pipe, pump or starter kit.
machine(44, 1, 12, 'flux_condenser')
put(44, 2, 12, 'create:hand_crank', {'facing': 'up'})
# Mote Bin: the Condenser pushes its Motes into it (deck side of the Condenser, inside the Collector's exposure
# box: costs 1 of ~134 open blocks, the 50 mB/s band needs 110).
put(43, 1, 12, 'minecraft:barrel', {'facing': 'up'}, {'CustomName': String('{"text":"Mote Bin"}')})
sign(N - 1, 1, 15, ['FLUX CONDENSER', 'on Pad A: turn', 'its crank for', 'Void Motes'], 4)
# FLOW bay: empty module floor where the first Flux Turbine goes (Stage 0 goal).
for x in range(29, 34):
    for z in range(18, 23):
        put(x, 0, z, BAY)
sign(28, 1, 20, ['FLOW MODULE BAY', 'Power offline', 'Build: Flux', 'Turbine'], 4)

# ---- west: LIFE support (pre-built, running) and the LIFE bay foundation
for i, crop in enumerate(['wheat', 'carrot', 'potato']):
    multiblock(5, 1, 12 + 4 * i, 'hydroponic_bed_' + crop)
multiblock(10, 1, 12, 'station_planter')
multiblock(10, 1, 16, 'condensation_tap')
sign(13, 1, 14, ['LIFE SUPPORT', '- ONLINE -', 'Beds, Planter,', 'Condensation Tap'], 12)
# Harvest bins: Beds and Planter push their output into the barrel against them; the Tap fills its tank.
for i, crop in enumerate(['Wheat', 'Carrot', 'Potato']):
    put(6, 1, 12 + 4 * i, 'minecraft:barrel', {'facing': 'east'}, {'CustomName': String('{"text":"%s Bin"}' % crop)})
put(11, 1, 12, 'minecraft:barrel', {'facing': 'east'}, {'CustomName': String('{"text":"Log Bin"}')})
put(11, 1, 16, 'create:fluid_tank', {'bottom': 'true', 'top': 'true', 'shape': 'WINDOW'})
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

# Operator Quarters: cabin x13..27, z33..39 (walls y1..4), Observation Deck on the roof (y5, walk at y6).
QX0, QX1, QZ0, QZ1 = 13, 27, 33, 39
SHEET = ('createdeco:industrial_iron_sheet_metal', {'axis': 'y'})
def pane(axis):
    ew = 'true' if axis == 'x' else 'false'
    ns = 'false' if axis == 'x' else 'true'
    return ('create:industrial_iron_window_pane', {'east': ew, 'west': ew, 'north': ns, 'south': ns})
for y in range(1, 5):
    for x in range(QX0, QX1 + 1):
        for z in (QZ0, QZ1):
            corner = x in (QX0, QX1)
            window = (z == QZ0 and y in (2, 3) and not corner and x != 20)
            put(x, y, z, *(('worldforge:station_trim', {}) if corner else pane('x') if window else SHEET))
    for z in range(QZ0 + 1, QZ1):
        for x in (QX0, QX1):
            window = y in (2, 3) and QZ0 + 2 <= z <= QZ1 - 2
            put(x, y, z, *(pane('z') if window else SHEET))
put(20, 1, QZ0, 'createdeco:industrial_iron_door', {'facing': 'south', 'half': 'lower', 'hinge': 'left', 'open': 'false', 'powered': 'false'})
put(20, 2, QZ0, 'createdeco:industrial_iron_door', {'facing': 'south', 'half': 'upper', 'hinge': 'left', 'open': 'false', 'powered': 'false'})
for x in range(QX0, QX1 + 1):          # roof = Observation Deck floor
    for z in range(QZ0, QZ1 + 1):
        edge = x in (QX0, QX1) or z in (QZ0, QZ1)
        put(x, 5, z, TRIM if edge else PLATE)
        if edge:
            corner = x in (QX0, QX1) and z in (QZ0, QZ1)
            put(x, 6, z, LIGHT if corner else RAIL)
put(QX0, 6, QZ1 - 1, 'minecraft:air')  # landing from the stairs
put(QX0, 6, QZ1, LIGHT)
# catwalk stairs up the west wall, climbing south (enter from z33), landing at the roof's z38
for i, z in enumerate(range(QZ0 + 1, QZ1)):
    put(QX0 - 1, 1 + i, z, 'createdeco:industrial_iron_catwalk_stairs',
        {'facing': 'south', 'railing_left': 'true', 'railing_right': 'true', 'waterlogged': 'false'})
sign(20, 6, QZ0 + 1, ['OBSERVATION DECK', 'Watch the world', 'form from here'], 0)
# cage lamps under the ceiling (lit without power: inverted)
for x in (16, 20, 24):
    put(x, 4, 36, 'createdeco:yellow_industrial_iron_lamp', {'facing': 'down', 'lit': 'true', 'inverted': 'true', 'waterlogged': 'false'})
# interior along the back wall: storage wall, terminal, workbench, locker (below), toolbox, bed
for x in range(14, 18):
    put(x, 1, 38, 'sophisticatedstorage:barrel', {'facing': 'north'})
    put(x, 2, 38, 'sophisticatedstorage:barrel', {'facing': 'north'})
put(19, 1, 38, 'minecraft:lectern', {'facing': 'north'})   # operator terminal (decorative)
put(20, 1, 38, 'minecraft:crafting_table')
put(22, 1, 38, 'create:brown_toolbox', {'facing': 'north', 'waterlogged': 'false'})
put(25, 1, 37, 'minecraft:gray_bed', {'facing': 'south', 'part': 'foot', 'occupied': 'false'})
put(25, 1, 38, 'minecraft:gray_bed', {'facing': 'south', 'part': 'head', 'occupied': 'false'})

# Starter kit: a help, not the early game (Marco 2026-12-10). Everything in it can be made from the
# station's own Motes, Inert Matter and logs in Stage 0; it saves roughly the first half hour.
KIT = [('create:wrench', 1), ('create:goggles', 1), ('minecraft:bread', 16),
       ('create:shaft', 16), ('create:cogwheel', 4), ('create:andesite_alloy', 8),
       ('create:fluid_pipe', 8), ('minecraft:copper_ingot', 4), ('minecraft:dried_kelp', 18)]
put(21, 1, 38, 'minecraft:chest', {'facing': 'north'}, {
    'CustomName': String('{"text":"Operator Locker"}'),
    'Items': List[Compound]([Compound({'Slot': Byte(i), 'id': String(k), 'count': Int(n)})
                             for i, (k, n) in enumerate(KIT)])})
sign(18, 1, QZ0 - 1, ['OPERATOR QUARTERS', 'Kit: Operator Locker', 'Deck on the roof:', 'stairs on the west'], 8)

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

# ---- hull: a stepped keel under the deck so the station reads as a ship from every side (and from the
# Observation Deck of a later fragment). Each layer is inset from the one above; only the visible shell is
# placed: the outer ring of each layer is station trim with a station light every 4, the step underside is
# industrial iron hull, the bottom layer has a 3x3 keel light. Every light switches on with Stage 0.
INSET = [1, 2, 4, 6, 9, 13]          # layer d = 1..Y0 below the deck
HULL = ('createdeco:industrial_iron_hull', {'facing': 'down'})
def inside(d, x, z):
    if d == 0:
        return 0 <= x <= N and 0 <= z <= N
    k = INSET[d - 1]
    return k <= x <= N - k and k <= z <= N - k
for d in range(1, Y0 + 1):
    k = INSET[d - 1]
    for x in range(k, N - k + 1):
        for z in range(k, N - k + 1):
            ring = x in (k, N - k) or z in (k, N - k)
            if d < Y0 and inside(d + 1, x, z) and not ring:
                continue                      # covered by the layer below
            if ring:
                along = (x - k) if z in (k, N - k) else (z - k)
                put(x, -d, z, LIGHT if along % 4 == 2 else TRIM)
            else:
                put(x, -d, z, *HULL)
for x in range(CORE[0] - 1, CORE[0] + 2):
    for z in range(CORE[2] - 1, CORE[2] + 2):
        put(x, -Y0, z, LIGHT)

# ---- arch over the Forge dais: girder posts at the dais corners, a girder ring at y7 with station lights
# at its corners and mid-points (open in the middle: nothing hangs over the Core).
A0, A1, AY = 16, 24, 7
for (x, z) in [(A0, A0), (A1, A0), (A0, A1), (A1, A1)]:
    for y in range(1, AY):
        put(x, y, z, 'create:metal_girder', {'axis': 'y', 'top': 'false', 'bottom': 'false', 'x': 'false', 'z': 'false', 'waterlogged': 'false'})
    put(x, AY, z, LIGHT)
for i in range(A0 + 1, A1):
    for z in (A0, A1):
        put(i, AY, z, *((LIGHT, {}) if i == CORE[0] else ('create:metal_girder', {'axis': 'x', 'top': 'false', 'bottom': 'false', 'x': 'false', 'z': 'false', 'waterlogged': 'false'})))
    for x in (A0, A1):
        put(x, AY, i, *((LIGHT, {}) if i == CORE[2] else ('create:metal_girder', {'axis': 'z', 'top': 'false', 'bottom': 'false', 'x': 'false', 'z': 'false', 'waterlogged': 'false'})))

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
    'pos': List[Double]([Double(CORE[0] + 0.5), Double(CORE[1] + Y0 + 1.5), Double(CORE[2] + 0.5)]),
    'blockPos': List[Int]([Int(CORE[0]), Int(CORE[1] + Y0 + 1), Int(CORE[2])]),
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
