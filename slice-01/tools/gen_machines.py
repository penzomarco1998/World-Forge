"""Generates Custom Machinery machine JSON for World Forge slice 01.
Run: python3 gen_machines.py <pack_dir>
[SPIKE] Component/GUI property names follow the CM 1.20/1.21 docs; verify on first load.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

OUT = os.path.join(sys.argv[1] if len(sys.argv) > 1 else '../pack', 'kubejs/data/worldforge/machine')
os.makedirs(OUT, exist_ok=True)

from gui_layout import layout  # auto GUI layout (inputs | progress | outputs), art from tools/textures/gui.py

# Auto-output (CM IOSideConfig): the component pushes into every adjacent block that takes it, so a
# Collector feeds a Condenser, Turbine or tank placed against it with no pipe or pump, and a Condenser
# drops Motes straight into a Basin or chest next to it (Marco 2026-12-10: early loop without the kit).
AUTO_OUT = {"front": "output", "back": "output", "left": "output", "right": "output", "top": "output",
            "bottom": "output", "output": True}

def slot(id, mode, x=None, y=None, capacity=None, whitelist=None, auto=False):
    c = {"type": "custommachinery:item", "id": id, "mode": mode}
    if auto: c["config"] = dict(AUTO_OUT)
    if capacity: c["capacity"] = capacity
    if whitelist: c["whitelist"] = whitelist  # CM Filter fields sit inline on the component (checked on CM 0.10.79)
    return (c, {"type": "custommachinery:slot", "id": id})

def bar(id, x=None, y=None, maximum=10, tooltip=None, fill='void', side='in'):
    # Bound to a number in the machine's data (ctx.machine.data), written by the KubeJS logic.
    g = {"type": "custommachinery:bar", "id": id, "min": 0, "max": maximum, "_fill": fill, "_side": side}
    if tooltip: g["tooltips"] = [tooltip]
    return (None, g)

def tank(id, mode, cap, x=None, y=None, only=None, auto=False):
    c = {"type": "custommachinery:fluid", "id": id, "mode": mode, "capacity": cap}
    if auto: c["config"] = dict(AUTO_OUT)
    if only: c["whitelist"] = only   # CM Filter fields inline, as for item slots
    return (c, {"type": "custommachinery:fluid", "id": id})

def fslot(id, mode, x, y, only, capacity=None):
    c = {"type": "custommachinery:item", "id": id, "mode": mode, "whitelist": only}
    if capacity: c["capacity"] = capacity
    return (c, {"type": "custommachinery:slot", "id": id})

def chunkload(r=1):
    return ({"type": "custommachinery:chunkload", "radius": r}, None)

def kinetic(sides=None, idle=0):
    c = {"type": "custommachinery:contraption", "stress_impact": idle}
    return (c, None)

def machine(id, name, block, tooltips, parts):
    comps, gui = [], []
    for c, g in parts:
        if c: comps.append(c)
        if g: gui.append(g)
    # GUI: Forgeworks panel per machine (inputs left, progress arrow, outputs right, status lamp top right;
    # its tooltip carries the idle reason). Art: tools/textures/gui.py -> textures/gui/machine/<id>.png.
    gui = layout(id, name, comps, gui)
    # Look: worldforge:machine/<id>(_on) models from tools/textures (the vanilla `block` arg is only a
    # fallback note now). Running swaps to the lit front.
    appearance = {"block": f"worldforge:machine/{id}", "running": {"block": f"worldforge:machine/{id}_on"}}
    data = {"name": name, "appearance": appearance, "tooltips": tooltips,
            "components": comps, "gui": gui}
    with open(os.path.join(OUT, id + '.json'), 'w') as f:
        json.dump(data, f, indent=2)

machine('void_collector', 'Void Collector', 'minecraft:respawn_anchor',
        ["Draws Void Flux from open void.", "More open air around and below = more Flux.",
         "Pushes its Flux into any machine, pipe or tank placed against it.",
         "Collector Vanes over open void within 3 blocks add more.",
         "Will not run within 4 blocks of another Collector."],
        [tank('flux', 'output', 8000, 120, 20, auto=True),
         slot('tuner', 'input', 30, 35, capacity=1, whitelist=['worldforge:collector_tuner', 'worldforge:collector_tuner_storm', 'worldforge:collector_tuner_resonant']),
         bar('vanes', maximum=10, tooltip='Collector Vanes counted (max 3 / 6 / 10 by Tuner tier)')])

machine('flux_condenser', 'Flux Condenser', 'minecraft:crafter',
        ["Condenses Void Flux into Void Motes.", "Needs rotation (32 RPM).",
         "Drops Motes into a Basin or chest placed against it."],
        [kinetic(), tank('flux', 'input', 4000, 30, 20), slot('out', 'output', 120, 35, auto=True)])

machine('flux_turbine', 'Flux Turbine', 'minecraft:blast_furnace',
        ["Burns Void Flux to make rotation.", "Every mB you burn is a mB you don't build with."],
        [kinetic(), tank('flux', 'input', 4000, 30, 20, ['worldforge:void_flux']),
         fslot('stator', 'input', 60, 35, ['worldforge:turbine_stator'], capacity=3)])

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

CHARGES = ['worldforge:crust_charge', 'worldforge:flow_charge', 'worldforge:air_charge',
           'worldforge:life_charge', 'worldforge:genesis_charge']
machine('forge_core', 'Forge Core', 'minecraft:beacon',
        ["The heart of the station.", "Feed it sustained supply to advance a Forge stage."],
        [kinetic(),
         # One item per slot, so hoppers and funnels can't flood the Core with one input (load test 2026-12-09).
         slot('a', 'input', 26, 18, whitelist=['worldforge:forged_stone']),
         slot('b', 'input', 44, 18, whitelist=['worldforge:ferrous_lode']),
         slot('c', 'input', 62, 18, whitelist=['worldforge:cupric_lode']),
         slot('d', 'input', 26, 36, whitelist=['worldforge:pale_lode']),
         slot('e', 'input', 44, 36, whitelist=['worldforge:storm_charge']),
         slot('f', 'input', 62, 36, whitelist=['worldforge:living_soil']),
         slot('g', 'input', 26, 54, whitelist=['worldforge:biomass']),
         slot('h', 'input', 44, 54, whitelist=['worldforge:resonant_crystal']),
         slot('charge', 'input', 62, 54, capacity=4, whitelist=CHARGES),
         tank('water', 'input', 8000, 100, 8, ['minecraft:water']),
         tank('magma', 'input', 8000, 118, 8, ['minecraft:lava']),
         tank('breath', 'input', 8000, 136, 8, ['worldforge:breath']),
         slot('dross_out', 'output', 154, 62), chunkload(1),
         bar('forge_pct', maximum=100, tooltip='Forge stage progress: cycles sustained (missed cycles decay it)', fill='genesis', side='out')])

for crop, name in [('wheat', 'Wheat'), ('carrot', 'Carrot'), ('potato', 'Potato')]:
    machine('hydroponic_bed_' + crop, 'Hydroponic Bed (%s)' % name, 'minecraft:moss_block',
            ["Station life support. Slow. Cannot be rebuilt.",
             "Pushes its harvest into a barrel, chest or funnel placed against it."],
            [slot('out', 'output', 120, 35, auto=True)])

machine('station_planter', 'Station Planter', 'minecraft:rooted_dirt',
        ["Grows a little wood for the operator. Slow. Cannot be rebuilt.",
         "Pushes its logs into a barrel, chest or funnel placed against it."],
        [slot('out', 'output', 120, 35, auto=True)])

machine('condensation_tap', 'Condensation Tap', 'minecraft:cauldron',
        ["Condenses station humidity. 600 mB per minute. Cannot be rebuilt.",
         "Pushes its water into any machine, pipe or tank placed against it."],
        [tank('water', 'output', 4000, 120, 20, auto=True)])


# ================================================================== Stages II-V (docs/stages-2-5.md)
F = lambda x: 'worldforge:' + x
machine('lode_smelter', 'Lode Smelter', 'minecraft:blast_furnace',
        ["Smelts crushed ore with Biofuel.", "Its waste heat is the Fractional Tower's fuel."],
        [kinetic(), slot('ore', 'input', 30, 26), fslot('fuel', 'input', 30, 50, [F('biofuel')]),
         slot('out1', 'output', 116, 26), tank('heat', 'output', 8000, 140, 20, [F('residual_heat')])])

machine('fractional_tower', 'Fractional Tower', 'minecraft:copper_bulb',
        ["Stack Tower Sections on top (1-6).", "Each section splits off one more fraction.",
         "Cold Vapor in its coolant tank: all output x1.5."],
        [kinetic(), tank('flux', 'input', 8000, 8, 20, [F('void_flux')]),
         tank('heat', 'input', 4000, 26, 20, [F('residual_heat')]),
         tank('coolant', 'input', 4000, 44, 20, [F('cold_vapor')]),
         tank('water', 'output', 8000, 98, 20, ['minecraft:water']),
         tank('brine', 'output', 8000, 116, 20, [F('brine')]),
         tank('vapor', 'output', 8000, 134, 20, [F('vapor')]),
         tank('magma', 'output', 8000, 152, 20, ['minecraft:lava']),
         bar('sections', maximum=6, tooltip='Tower Sections counted (1-6)', fill='air')])

machine('leaching_vat', 'Leaching Vat', 'minecraft:cauldron',
        ["Leaches Lodes with Brine for rarer minerals.", "Spore Acid frees gold."],
        [kinetic(), slot('in1', 'input', 30, 26), slot('in2', 'input', 48, 26),
         tank('brine', 'input', 8000, 8, 20, [F('brine'), F('deep_brine')]),
         tank('acid', 'input', 4000, 66, 20, [F('spore_acid')]),
         slot('out1', 'output', 116, 18), slot('out2', 'output', 134, 18), slot('out3', 'output', 116, 36),
         slot('out4', 'output', 134, 36)])

machine('spore_culturer', 'Spore Culturer', 'minecraft:mushroom_stem',
        ["Cultures Biomass into Spore Acid."],
        [kinetic(), slot('biomass', 'input', 30, 35), tank('water', 'input', 4000, 8, 20, ['minecraft:water']),
         tank('acid', 'output', 8000, 120, 20, [F('spore_acid')])])

machine('vapor_condenser', 'Vapor Condenser', 'minecraft:white_glazed_terracotta',
        ["Seed of the Air line.", "Condenses Vapor into Breath and Water."],
        [kinetic(), tank('vapor', 'input', 4000, 8, 20, [F('vapor')]),
         tank('breath', 'output', 4000, 116, 20, [F('breath')]), tank('water', 'output', 4000, 134, 20, ['minecraft:water'])])

machine('charge_former', 'Charge Former', 'minecraft:lodestone',
        ["Forms the Forge Charges of Stage II onward.", "Needs a Charge Mold. Charges stay fresh for 60 s."],
        [kinetic(), fslot('mold', 'input', 39, 50, [F('charge_mold')]), slot('in1', 'input', 30, 26),
         slot('in2', 'input', 48, 26), tank('f1', 'input', 4000, 8, 20), tank('f2', 'input', 4000, 66, 20),
         slot('out1', 'output', 120, 35)])

machine('atmospheric_condenser', 'Atmospheric Condenser', 'minecraft:beacon',
        ["Must see the sky.", "Vapor + Flux -> Breath + Cold Vapor.", "Condenser Fins (0-2) raise output in place."],
        [kinetic(), tank('vapor', 'input', 8000, 8, 20, [F('vapor')]), tank('flux', 'input', 8000, 26, 20, [F('void_flux')]),
         fslot('fins', 'input', 50, 35, [F('condenser_fin')], capacity=2),
         tank('breath', 'output', 8000, 116, 20, [F('breath')]), tank('cold', 'output', 8000, 134, 20, [F('cold_vapor')])])

machine('charge_collector', 'Charge Collector', 'minecraft:lightning_rod',
        ["Must see the sky. Catches Storm Charge.", "Slow at the station, fast in a storm."],
        [slot('out', 'output', 116, 35), slot('cinder', 'output', 134, 35)])

machine('resonance_chamber', 'Resonance Chamber', 'minecraft:amethyst_block',
        ["Grows Resonant Crystals from minerals, Storm Charge and Cold Vapor.", "Needs 128 RPM."],
        [kinetic(), slot('in1', 'input', 30, 26), slot('in2', 'input', 48, 26),
         fslot('storm', 'input', 39, 50, [F('storm_charge')]), tank('cold', 'input', 4000, 8, 20, [F('cold_vapor')]),
         slot('out', 'output', 120, 35)])

machine('cultivation_vat', 'Cultivation Vat', 'minecraft:moss_block',
        ["The Life line in full.", "Makes Living Soil, and grows on it."],
        [kinetic(), slot('in1', 'input', 26, 18), slot('in2', 'input', 44, 18), slot('in3', 'input', 62, 18),
         tank('water', 'input', 4000, 8, 40, ['minecraft:water']), tank('breath', 'input', 4000, 26, 40, [F('breath')]),
         tank('acid', 'input', 4000, 44, 40, [F('spore_acid')]),
         slot('out1', 'output', 116, 26), slot('out2', 'output', 134, 26)])

machine('specimen_vat', 'Specimen Vat', 'minecraft:sculk_catalyst',
        ["Grows one specimen from a Template.", "It appears on top of the Vat. One alive at a time."],
        [kinetic(), slot('template', 'input', 30, 26), slot('biomass', 'input', 48, 26),
         tank('acid', 'input', 4000, 8, 20, [F('spore_acid')]), tank('flux', 'input', 4000, 66, 20, [F('void_flux')])])

machine('rift_anchor', 'Rift Anchor', 'minecraft:respawn_anchor',
        ["Opens a World Fragment for its Attuned Rift Key.", "Sneak + use with an open fragment's key to step through."],
        [fslot('key', 'input', 30, 26, [F('rift_key_shelf'), F('rift_key_field'), F('rift_key_grove')], capacity=1),
         slot('in1', 'input', 48, 26), slot('in2', 'input', 66, 26),
         tank('f1', 'input', 8000, 98, 20), tank('f2', 'input', 8000, 116, 20)])

for kind, name in [('send', 'send'), ('receive', 'receive')]:
    machine('rift_link_' + kind, 'Rift Link (%s)' % name, 'minecraft:end_portal_frame',
            ["Pairs with every Rift Link holding a Rift Key of the same name, in any dimension.",
             "Moves items and fluids. The sender pays 50 mB Void Flux per transfer."],
            [fslot('key', 'input', 8, 50, [F('rift_key')], capacity=1),
             slot('items', 'input' if kind == 'send' else 'output', 48, 35),
             tank('fluid', 'input' if kind == 'send' else 'output', 8000, 98, 20),
             tank('flux', 'input', 4000, 134, 20, [F('void_flux')]), chunkload(1)])

machine('deep_brine_well', 'Deep Brine Well', 'minecraft:conduit',
        ["Place on a Brine Vent in the Drowned Shelf.", "The pressure down here drives it: no power needed."],
        [tank('brine', 'output', 8000, 120, 20, [F('deep_brine')]), chunkload(1)])

machine('spore_harvester', 'Spore Harvester', 'minecraft:sculk_shrieker',
        ["Place on a Seed Vault in the Hollow Grove.", "Harvests Grove Spores and, rarely, Dormant Seeds."],
        [slot('out', 'output', 116, 35), slot('seed', 'output', 134, 35), chunkload(1)])

print('wrote', len(os.listdir(OUT)), 'machines to', OUT)
