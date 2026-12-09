"""Generates Custom Machinery machine JSON for World Forge slice 01.
Run: python3 gen_machines.py <pack_dir>
[SPIKE] Component/GUI property names follow the CM 1.20/1.21 docs; verify on first load.
"""
import json, os, sys

OUT = os.path.join(sys.argv[1] if len(sys.argv) > 1 else '../pack', 'kubejs/data/worldforge/machine')
os.makedirs(OUT, exist_ok=True)

def slot(id, mode, x, y, capacity=None, whitelist=None):
    c = {"type": "custommachinery:item", "id": id, "mode": mode}
    if capacity: c["capacity"] = capacity
    if whitelist: c["whitelist"] = whitelist  # CM Filter fields sit inline on the component (checked on CM 0.10.79)
    return (c, {"type": "custommachinery:slot", "id": id, "x": x, "y": y})

def bar(id, x, y, maximum, tooltip):
    # Bound to a number in the machine's data (ctx.machine.data), written by worldforge_logic.js.
    return (None, {"type": "custommachinery:bar", "id": id, "x": x, "y": y, "width": 10, "height": 52,
                   "min": 0, "max": maximum, "tooltips": [tooltip]})

def tank(id, mode, cap, x, y):
    return ({"type": "custommachinery:fluid", "id": id, "mode": mode, "capacity": cap},
            {"type": "custommachinery:fluid", "id": id, "x": x, "y": y})

def kinetic(sides=None, idle=0):
    c = {"type": "custommachinery:contraption", "stress_impact": idle}
    return (c, None)

def machine(id, name, block, tooltips, parts):
    # The status element's tooltip shows the error reason (CM sets it when a start-phase
    # function requirement fails; confirmed in the 2026-12-09 spike).
    comps, gui = [], [{"type": "custommachinery:progress", "x": 80, "y": 35},
                      {"type": "custommachinery:player_inventory", "x": 8, "y": 84},
                      {"type": "custommachinery:status", "x": 156, "y": 6}]
    for c, g in parts:
        if c: comps.append(c)
        if g: gui.append(g)
    data = {"name": name, "appearance": {"block": block}, "tooltips": tooltips,
            "components": comps, "gui": gui}
    with open(os.path.join(OUT, id + '.json'), 'w') as f:
        json.dump(data, f, indent=2)

machine('void_collector', 'Void Collector', 'minecraft:respawn_anchor',
        ["Draws Void Flux from open void.", "More open air around and below = more Flux.",
         "Collector Vanes over open void within 3 blocks add more.",
         "Will not run within 4 blocks of another Collector."],
        [tank('flux', 'output', 8000, 120, 20),
         slot('tuner', 'input', 30, 35, capacity=2, whitelist=['worldforge:collector_tuner']),
         bar('vanes', 60, 20, 10, 'Vanes counted (max 3 / 6 / 10 by tier)')])

machine('flux_condenser', 'Flux Condenser', 'minecraft:crafter',
        ["Condenses Void Flux into Void Motes.", "Needs rotation (32 RPM)."],
        [kinetic(), tank('flux', 'input', 4000, 30, 20), slot('out', 'output', 120, 35)])

machine('flux_turbine', 'Flux Turbine', 'minecraft:blast_furnace',
        ["Burns Void Flux to make rotation.", "Every mB you burn is a mB you don't build with."],
        [kinetic(), tank('flux', 'input', 4000, 30, 20)])

machine('strata_press', 'Strata Press', 'minecraft:lodestone',
        ["Presses Inert Matter into strata.", "Needs rotation (64 RPM). Faster with more."],
        [kinetic(), slot('in1', 'input', 30, 26), slot('in2', 'input', 48, 26),
         tank('fluid', 'input', 4000, 8, 20), slot('mold', 'input', 39, 50),
         slot('out1', 'output', 116, 26), slot('out2', 'output', 134, 26)])

machine('cultivation_planter', 'Cultivation Planter', 'minecraft:composter',
        ["Seed of the Life line. Feeds on Dross.", "Insert a Culture Slide to grow something specific."],
        [kinetic(), slot('dross', 'input', 30, 26), slot('biomass_in', 'input', 48, 26),
         slot('slide', 'input', 39, 50), tank('water', 'input', 4000, 8, 20),
         slot('out1', 'output', 116, 26), slot('out2', 'output', 134, 26)])

machine('forge_core', 'Forge Core', 'minecraft:beacon',
        ["The heart of the station. Dark.", "Feed it sustained supply to advance a Forge stage."],
        [kinetic(),
         # One item per slot, so hoppers and funnels can't put a Charge (or junk) into a/b/c (load test 2026-12-09).
         slot('a', 'input', 30, 26, whitelist=['worldforge:forged_stone']),
         slot('b', 'input', 48, 26, whitelist=['worldforge:ferrous_lode']),
         slot('c', 'input', 66, 26, whitelist=['worldforge:cupric_lode']),
         slot('charge', 'input', 48, 50, capacity=4, whitelist=['worldforge:crust_charge']),
         slot('dross_out', 'output', 134, 26)])

for crop, name in [('wheat', 'Wheat'), ('carrot', 'Carrot'), ('potato', 'Potato')]:
    machine('hydroponic_bed_' + crop, 'Hydroponic Bed (%s)' % name, 'minecraft:moss_block',
            ["Station life support. Slow. Cannot be rebuilt."],
            [slot('out', 'output', 120, 35)])

machine('station_planter', 'Station Planter', 'minecraft:rooted_dirt',
        ["Grows a little wood for the operator. Slow. Cannot be rebuilt."],
        [slot('out', 'output', 120, 35)])

machine('condensation_tap', 'Condensation Tap', 'minecraft:cauldron',
        ["Condenses station humidity. 1 bucket per minute. Cannot be rebuilt."],
        [tank('water', 'output', 4000, 120, 20)])

print('wrote', len(os.listdir(OUT)), 'machines to', OUT)
