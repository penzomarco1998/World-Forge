"""Prints a top-down map of the station NBT (topmost interesting block per column). python3 preview_station.py <nbt>"""
import sys, nbtlib
f = nbtlib.load(sys.argv[1])
pal = [str(p['Name']) for p in f['palette']]
sx, sy, sz = [int(v) for v in f['size']]
grid = [['.'] * sx for _ in range(sz)]
CH = {'worldforge:station_plating': ' ', 'worldforge:station_trim': '#', 'worldforge:dais_plating': 'd',
      'worldforge:bay_frame': 'b', 'worldforge:station_light_off': '*', 'worldforge:station_railing': '=',
      'minecraft:oak_sign': '!', 'sophisticatedstorage:barrel': 's', 'minecraft:crafting_table': 'w',
      'minecraft:lectern': 'T', 'minecraft:chest': 'c', 'create:hand_crank': 'x',
      'worldforge:machine_frame': 'f', 'worldforge:flux_conduit': 'o', 'worldforge:grow_lamp': 'l', 'worldforge:forge_pylon': 'p'}
MACH = {'forge_core': 'O', 'void_collector': 'C', 'flux_condenser': 'X', 'hydroponic_bed_wheat': 'H',
        'hydroponic_bed_carrot': 'H', 'hydroponic_bed_potato': 'H', 'station_planter': 'P', 'condensation_tap': 'W', 'cultivation_planter': 'V', 'flux_turbine': 'U', 'strata_press': 'S'}
best = {}
for b in f['blocks']:
    x, y, z = [int(v) for v in b['pos']]
    name = pal[int(b['state'])]
    ch = CH.get(name, '?')
    if name == 'custommachinery:custom_machine_block':
        ch = MACH.get(str(b['nbt']['machineID']).split(':')[1], 'M')
    prio = 0 if ch in ' #d*b' else 1
    if (x, z) not in best or (prio, y) >= best[(x, z)][0]:
        best[(x, z)] = ((prio, y), ch)
for (x, z), (_, ch) in best.items():
    grid[z][x] = ch
grid[35][20] = '@'
print('\n'.join(' '.join(r) for r in grid))
