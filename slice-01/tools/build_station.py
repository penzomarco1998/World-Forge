"""Builds the World Forge starting station as a vanilla structure NBT for Skyblock Builder.

Run:  pip install nbtlib && python3 build_station.py ../pack/config/skyblockbuilder/templates/islands/world_forge_station.nbt
Edit the layout below and re-run; the .nbt is a build artefact.

Coordinates: x 0..21 (west -> east), y 0..6, z 0..18 (north -> south).
Main deck x1..17, z1..17. Collector overhang x18..20, z4..6 (east, open void).
[SPIKE] custommachinery block entity NBT key ("machineID") and Skyblock Builder placing entities.
"""
import sys
import nbtlib
from nbtlib import Compound, List, Int, String, Byte, Double

DATA_VERSION = 3955  # Minecraft 1.21.1
SIZE = (22, 7, 19)

blocks = {}      # (x,y,z) -> (name, props, nbt)
def put(x, y, z, name, props=None, nbt=None):
    blocks[(x, y, z)] = (name, props or {}, nbt)

def machine(x, y, z, machine_id):
    put(x, y, z, 'custommachinery:custom_machine_block', None,
        {'machineID': String('worldforge:' + machine_id)})

def sign(x, y, z, lines, facing_rot=8):
    msgs = List[String]([String('{"text":"%s"}' % l) for l in (lines + ['', '', '', ''])[:4]])
    empty = List[String]([String('{"text":""}')] * 4)
    put(x, y, z, 'minecraft:oak_sign', {'rotation': str(facing_rot)}, {
        'front_text': Compound({'messages': msgs, 'color': String('light_blue'), 'has_glowing_text': Byte(1)}),
        'back_text': Compound({'messages': empty}),
        'is_waxed': Byte(1)})

PLATE, TRIM, DAIS, BAY = ('worldforge:station_plating', 'worldforge:station_trim',
                          'worldforge:dais_plating', 'worldforge:bay_frame')
RAIL, LIGHT = 'worldforge:station_railing', 'worldforge:station_light_off'

# ---- deck (y = 0)
for x in range(1, 18):
    for z in range(1, 18):
        edge = x in (1, 17) or z in (1, 17)
        put(x, 0, z, TRIM if edge else PLATE)
# collector overhang
for x in range(18, 21):
    for z in range(4, 7):
        put(x, 0, z, TRIM)
# floor lights along the trim, every 4 blocks
for i in range(1, 18, 4):
    for (x, z) in [(i, 1), (i, 17), (1, i), (17, i)]:
        put(x, 0, z, LIGHT)

# ---- Forge dais + Core
for x in range(7, 12):
    for z in range(7, 12):
        put(x, 0, z, DAIS)
for (x, z) in [(7, 7), (11, 7), (7, 11), (11, 11)]:
    put(x, 0, z, LIGHT)
machine(9, 1, 9, 'forge_core')

# ---- module bays (offline floor frames + sign)
bays = {
    'AIR':   (range(7, 12), range(2, 5), (9, 1, 5), 0),     # north, sign faces south
    'LIFE':  (range(2, 5),  range(7, 12), (5, 1, 9), 12),   # west, sign faces east
    'FLOW':  (range(13, 17), range(8, 12), (12, 1, 9), 4),  # east, sign faces west
    'CRUST': (range(12, 17), range(13, 17), (11, 1, 14), 4),  # next to spawn, faces west
}
for name, (xs, zs, s, rot) in bays.items():
    for x in xs:
        for z in zs:
            put(x, 0, z, BAY)
    sign(*s, ['%s MODULE' % name, 'BAY', '- OFFLINE -'], rot)

# ---- railings (north, west, south edges; east edge left open toward the void)
for i in range(1, 18):
    for (x, z) in [(i, 1), (1, i), (i, 17)]:
        put(x, 1, z, RAIL)
# corner pylons with lights on top
for (x, z) in [(1, 1), (1, 17), (17, 1), (17, 17)]:
    for y in range(1, 5):
        put(x, y, z, TRIM)
    put(x, 5, z, LIGHT)

# ---- working systems
machine(19, 1, 5, 'void_collector')                 # seed Collector on the overhang
machine(16, 1, 5, 'flux_condenser')                 # condenser, crank on top
put(16, 2, 5, 'create:hand_crank', {'facing': 'up'})
for i, crop in enumerate(['wheat', 'carrot', 'potato']):
    machine(2 + i, 1, 13, 'hydroponic_bed_' + crop)
machine(2, 1, 15, 'station_planter')
machine(4, 1, 15, 'condensation_tap')
for x in range(5, 9):
    put(x, 1, 16, 'sophisticatedstorage:barrel', {'facing': 'north'})
put(10, 1, 16, 'minecraft:crafting_table')
put(9, 1, 16, 'minecraft:lectern', {'facing': 'north'})   # operator terminal (decorative)

KIT = [('create:shaft', 24), ('create:cogwheel', 8), ('create:large_cogwheel', 4),
       ('create:gearbox', 2), ('create:mechanical_press', 1), ('create:basin', 1),
       ('create:fluid_pipe', 16), ('create:mechanical_pump', 1), ('create:fluid_tank', 1),
       ('create:andesite_casing', 2), ('create:andesite_alloy', 16),
       ('minecraft:copper_ingot', 16), ('minecraft:iron_ingot', 8), ('minecraft:iron_block', 1),
       ('minecraft:dried_kelp', 18), ('create:wrench', 1), ('create:goggles', 1), ('minecraft:bread', 16)]
put(11, 1, 16, 'minecraft:chest', {'facing': 'north'}, {
    'CustomName': String('{"text":"Operator Locker"}'),
    'Items': List[Compound]([Compound({'Slot': Byte(i), 'id': String(k), 'count': Int(n)})
                             for i, (k, n) in enumerate(KIT)])})

# ---- encode
palette, index = [], {}
out_blocks = []
for (x, y, z), (name, props, nbt) in sorted(blocks.items()):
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

entities = List[Compound]([Compound({
    'pos': List[Double]([Double(9.5), Double(2.5), Double(9.5)]),
    'blockPos': List[Int]([Int(9), Int(2), Int(9)]),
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
