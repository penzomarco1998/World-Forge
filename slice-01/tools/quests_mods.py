# World Forge — "Station Systems" chapter: the support mods (pack/mods.json), each introduced at the stage whose
# material unlocks it. Executed by build_quests.py after quests_late.py (shares its helpers).
# Same rules as quests_early.py: goal first, then why; every task is make / build / run; rewards save time and
# never skip a step.
XP[0] = 20

# ---------------------------------------------------------------- Stage 0-I
quest('sys', 0, 0, 'Station Systems', 'The tools around the lines',
      ['This chapter is the station\'s toolkit: storage, decoration, computers, flight, the ME network.',
       'None of it makes resources. Each tool opens when a line gives you the material it needs,',
       'so you meet it the moment it starts saving you time.'],
      [check()], deps=['power'], shape='rsquare', size=1.5)
quest('backpack', 2, -2, 'A Bag Woven From Nothing', 'Inventory sanity',
      [GOAL + 'craft a &6Backpack&r.',
       '',
       'A &6Backpack&r from string, Inert Matter and a chest. Leather comes later; your pockets can\'t wait.',
       'Upgrades follow the lines: the top tiers need a &bResonant Crystal&r (Stage IV).'],
      [item('sophisticatedbackpacks:backpack')], deps=['sys', 'inert'], rewards=[r_item('sophisticatedbackpacks:upgrade_base', 2)])
quest('drawers', 2, 0, 'Drawers', 'One block, one material',
      [GOAL + 'build 4 &6Drawers&r and a &6Storage Controller&r.',
       '',
       '&6Drawers&r hold one item in bulk: Forged Stone, Lodes, Dross. A &6Storage Controller&r (a Flux Coil at its heart)',
       'joins them into one face your belts can feed.'],
      [item('functionalstorage:oak_1', 4), item('functionalstorage:storage_controller')], deps=['sys', 'coil'], rewards=[r_item('functionalstorage:oak_1', 4)])
quest('pigments', 4, -2, 'Pigments', 'Biomass carries colour',
      [GOAL + 'mix 4 black and 4 white dye.',
       '',
       'Mix 1 Biomass with an additive in a Create mixer:',
       '&8Dross&r -> black, &fInert Matter&r -> white, sand -> brown, 2 Biomass + water -> green.',
       'Stage II adds &credstone&r -> red and &egold nugget&r -> yellow; lapis is blue. The rest mix as usual.'],
      [item('minecraft:black_dye', 4), item('minecraft:white_dye', 4)], deps=['sys', 'planter'], rewards=[r_item('minecraft:item_frame', 4)])
quest('grains', 6, -2, 'Wood Grains', 'One tree, many woods',
      [GOAL + 'soak 4 spruce and 4 birch logs.',
       '',
       'Oak is the only wood that grows here. Soak 2 oak logs with a dye and 100 mB water in a mixer:',
       'brown -> spruce, white -> birch, green -> jungle, orange -> acacia, black -> dark oak, red -> mangrove, pink -> cherry.',
       'Spore Acid instead of water gives crimson (red) and warped (cyan) stems.'],
      [item('minecraft:spruce_log', 4), item('minecraft:birch_log', 4)], deps=['pigments', 'slides'], rewards=[r_item('minecraft:oak_planks', 16)])
quest('strata', 4, 0, 'Strata', 'Stone with a trace of metal',
      [GOAL + 'make 8 cobbled deepslate and 8 crimsite.',
       '',
       'Forged Stone plus a mineral trace in a mixer gives the old stones back, for building:',
       'iron nugget -> crimsite, copper nugget -> veridium, zinc -> asurine, gold -> ochrum; sand -> tuff; brine -> dripstone.',
       '2 Forged Stone + 1 Dross compact into cobbled deepslate. A stonecutter turns Forged Stone into stone or cobble.',
       'None of these crush back into anything. They are for making the station beautiful.'],
      [item('minecraft:cobbled_deepslate', 8), item('create:crimsite', 8)], deps=['sys', 'iron'], rewards=[r_item('minecraft:stonecutter')])
quest('decor', 6, 0, 'A Station Worth Watching', 'Build for the ending',
      [GOAL + 'build something on the station worth looking at, then check this off.',
       '',
       'The end of this pack is sitting back and watching your factory run. Make it worth watching:',
       'Copycats, Design n\' Decor, Macaw\'s doors/windows/roofs/bridges/lights, Framed Blocks and the Chipped workbenches',
       'all take materials you already make. Glass windows come in Stage II.'],
      [check()], deps=['strata'], optional=True, rewards=[r_item('create:copycat_panel', 8)])
quest('gravel', 8, -1, 'Gravel and Flint', 'Packed, not crushed',
      [GOAL + 'compact 8 gravel and knap 2 flint.',
       '',
       '2 sand + 1 Dross compact into 2 gravel. 3 gravel knap into 1 flint.',
       'No hammer, no sieve: gravel is made, not broken out of stone.'],
      [item('minecraft:gravel', 8), item('minecraft:flint', 2)], deps=['strata', 'sand'], rewards=[r_item('create:andesite_ladder', 8)])

quest('catwalks', 8, 1, 'Catwalks', 'Create Deco',
      [GOAL + 'build &e8 industrial iron catwalks&r.',
       '',
       WHY + 'the station grows out over open void. Catwalks, railings and cage lamps make that safe and readable:',
       'you see where the paths are, and so does anyone watching your factory at the end.',
       '',
       'Create Deco adds catwalks, hulls, sheet metal, lamps, windows, doors and shipping containers in andesite, iron,',
       'copper, zinc and brass. Andesite pieces need andesite sheets (pressed alloy).'],
      [item('createdeco:industrial_iron_catwalk', 8)], deps=['strata'],
      rewards=[r_item('createdeco:yellow_industrial_iron_lamp', 4), r_item('createdeco:industrial_iron_catwalk_stairs', 4)])
quest('walkway', 6, 2, 'Moving Walkways', 'Create: Escalated',
      [GOAL + 'make &e4 metal walkway steps&r.',
       '',
       WHY + 'the deck gets long. A walkway or escalator on a shaft carries you between bays while the Turbine does the walking.',
       '',
       'Steps are chain and iron plates; they run on rotation like any Create part.'],
      [item('escalated:metal_walkway_steps', 4)], deps=['catwalks', 'stator'], rewards=[r_item('create:shaft', 16)])

# ---------------------------------------------------------------- Stage II
quest('computer', 10, 1, 'A Computer for the Forge', 'Count, don\'t guess',
      [GOAL + 'build a &6Computer&r and a 2x2 &6Monitor&r.',
       '',
       'A &6Computer&r (CC: Tweaked) reads tanks and inventories over wired modems.',
       'Write a script that shows your Water, Magma and Lode rates on a &6Monitor&r: Forge stages are rates, not piles.'],
      [item('computercraft:computer_normal'), item('computercraft:monitor_normal', 4)], deps=['sys', 'gold'], rewards=[r_item('computercraft:wired_modem', 4), r_item('computercraft:cable', 16)])
quest('amethyst', 10, -1, 'Amethyst', 'Quartz grown in Breath',
      [GOAL + 'grow 4 amethyst shards.',
       '',
       '2 quartz + 1 lapis + 100 mB Breath in a mixer: 2 amethyst shards (spyglass, pulse timer, sensors).'],
      [item('minecraft:amethyst_shard', 4)], deps=['gravel', 'vapor'], rewards=[r_item('minecraft:spyglass')])
quest('honey', 12, -1, 'Wax Without Bees', 'Sugar, heat, biomass',
      [GOAL + 'make 2 honeycomb.',
       '',
       '2 sugar + 1 Biomass + 250 mB water, heated: 1 honeycomb. Wax keeps your copper bright.'],
      [item('minecraft:honeycomb', 2)], deps=['grains', 'ember'], rewards=[r_item('minecraft:candle', 4)])

# ---------------------------------------------------------------- Stage III
quest('pearl', 12, 2, 'Void Pearl', 'The void, bottled',
      [GOAL + 'make 2 &5ender pearls&r.',
       '',
       '4 Void Motes + 1 Storm Charge + 250 mB Breath, heated: one &5ender pearl&r.',
       'Pearls open everything wireless: ME and CC wireless terminals, Tom\'s wireless terminal, ender drawers, magnets.'],
      [item('minecraft:ender_pearl', 2)], deps=['storm', 'atmo'], rewards=[r_item('sophisticatedbackpacks:magnet_upgrade')])
quest('alternator', 12, 4, 'Electricity, From Rotation Only', 'Crafts & Additions',
      [GOAL + 'build an &6Alternator&r.',
       '',
       'The &6Alternator&r turns rotation into FE; the &6Electric Motor&r turns it back. Both need a Storm Charge.',
       'FE is never free here: every joule started as Void Flux in a turbine or a turned crank.',
       'You need it for the ME network and its Charger.'],
      [item('createaddition:alternator')], deps=['sys', 'storm'], rewards=[r_item('createaddition:copper_wire', 16)])
quest('jetpack', 14, 3, 'Wings of Breath', 'Flight over the void',
      [GOAL + 'build a &6Jetpack&r.',
       '',
       'A &6Jetpack&r runs on a backtank and needs two Condenser Fins. Flight is the Air line\'s gift: build outward, fall less.'],
      [item('create_jetpack:jetpack')], deps=['atmo', 'alternator'], rewards=[r_item('create:copper_diving_boots')])
quest('levitite', 14, 5, 'Lighter Than Air', 'Create Aeronautics',
      [GOAL + 'make end stone, end stone powder and 4 levitite.',
       '',
       'Mill end stone (Forged Stone + 2 Void Motes + 50 mB Breath in a mixer) into &dend stone powder&r:',
       'the base of levitite blend (powder + zinc nuggets + water, heated). Compact 1000 mB of blend under heat into',
       '&dlevitite&r, which lifts flying contraptions. An airship can carry supplies to an outpost platform.'],
      [item('minecraft:end_stone', 8), item('aeronautics:end_stone_powder', 8), item('aeronautics:levitite', 4)], deps=['atmo'], rewards=[r_item('create:super_glue')])
quest('certus', 14, 1, 'Certus Quartz', 'Crust and Air, crystallised again',
      [GOAL + 'make 8 &bcertus quartz&r.',
       '',
       '2 quartz + 1 Storm Charge + 250 mB Cold Vapor in a mixer: 4 &bcertus quartz&r.',
       'No meteorites, no growing crystals: certus is made like everything else here.'],
      [item('ae2:certus_quartz_crystal', 8)], deps=['coolant', 'storm', 'sys'], rewards=[r_item('ae2:fluix_crystal', 4)])
quest('inscriber', 16, 1, 'Presses and Processors', 'Applied Energistics',
      [GOAL + 'build an &6Inscriber&r and the three processor presses.',
       '',
       'Each &6inscriber press&r is crafted once from 2 iron blocks, 2 Storm Charges and a core:',
       'certus (calculation), gold block (logic), quartz block (silicon). The engineering press needs a Resonant Crystal.',
       'Sky Stone: 4 Forged Stone + 4 Void Motes + 1 Storm Charge, compacted.'],
      [item('ae2:inscriber'), item('ae2:calculation_processor_press'), item('ae2:logic_processor_press'), item('ae2:silicon_press')],
      deps=['certus', 'alternator'], rewards=[r_item('ae2:fluix_glass_cable', 16)])

# ---------------------------------------------------------------- Stage IV
quest('me', 18, 1, 'The ME Network', 'A Resonant heart',
      [GOAL + 'build an &6ME Controller&r, a Drive and two 4k cells.',
       '',
       'The &6ME Controller&r has a &bResonant Crystal&r at its core. From here, storage and autocrafting run themselves.',
       'There is no Matter Condenser and no singularity: storage is for running the web, not compressing it.'],
      [item('ae2:controller'), item('ae2:drive'), item('ae2:item_storage_cell_4k', 2)], deps=['inscriber', 'resonance'], rewards=[r_item('ae2:fluix_glass_cable', 32)])
quest('autocraft', 20, 0, 'Autocrafting', 'Patterns, not hands',
      [GOAL + 'build 2 Pattern Providers and 2 Molecular Assemblers.',
       '',
       '&6Pattern Providers&r and &6Molecular Assemblers&r craft Charges, molds and parts on demand.',
       'Genesis asks for every line at once: let the network make the small parts.'],
      [item('ae2:pattern_provider', 2), item('ae2:molecular_assembler', 2)], deps=['me'], rewards=[r_item('ae2:blank_pattern', 16)])
quest('dashboard', 20, 2, 'Watch It Run', 'The point of all this',
      [GOAL + 'build an &6ME Bridge&r.',
       '',
       'An &6ME Bridge&r (Advanced Peripherals) lets a computer read the whole network.',
       'Put every Forge input on one wall of monitors. In Genesis you will want to see a stall before the Core does.'],
      [item('advancedperipherals:me_bridge')], deps=['me', 'computer'], rewards=[r_item('computercraft:monitor_advanced', 8)])
quest('wireless', 22, 1, 'Wireless Terminal', 'The station in your pocket',
      [GOAL + 'build a &6wireless universal terminal&r.',
       '',
       'A &6wireless universal terminal&r reaches the network from anywhere on the station.'],
      [item('ae2wtlib:wireless_universal_terminal')], deps=['me', 'pearl'], rewards=[r_item('ae2:item_storage_cell_4k')])

# ---------------------------------------------------------------- Logistics (Create 6), a row under the rest
quest('hypertube', 14, 9, 'Hypertubes', 'Create: Hypertubes',
      [GOAL + 'make &e16 hypertube&r segments.',
       '',
       WHY + 'outlying Collector pads and the outpost platforms are a long walk over nothing. A hypertube shoots you there.',
       '',
       'Tubes are brass plates and glass panes. Entrances and accelerators need a smart chute and a precision mechanism.'],
      [item('create_hypertube:hypertube', 16)], deps=['brass_log', 'sand'], rewards=[r_item('create:precision_mechanism')])
quest('barrels', 2, 7, 'Barrels That Grow', 'Sophisticated Storage',
      [GOAL + 'make an iron Sophisticated Barrel and a Stack Upgrade.',
       '',
       'A &6Sophisticated Barrel&r upgrades in place: iron, gold, diamond tiers, and &6Stack Upgrades&r that multiply',
       'what each slot holds. One barrel of Forged Stone instead of a wall of chests.'],
      [item('sophisticatedstorage:iron_barrel'), item('sophisticatedstorage:stack_upgrade_tier_1')], deps=['sys', 'iron'], rewards=[r_item('sophisticatedstorage:barrel', 4)])
quest('funnels', 4, 7, 'Funnels and Chutes', 'Belts that sort themselves',
      [GOAL + 'make 4 &6Andesite Funnels&r.',
       '',
       'An &6Andesite Funnel&r pulls items off a belt into a machine or pushes them out of one. With a filter (right-click',
       'with an item) it only takes that item. This is how one belt feeds the Forge Core four different inputs.'],
      [item('create:andesite_funnel', 4)], deps=['sys', 'belts'], rewards=[r_item('create:filter', 4)])
quest('spout', 6, 8, 'Spout and Drain', 'Fluids into items and back',
      [GOAL + 'build a &6Spout&r and an &6Item Drain&r.',
       '',
       'A &6Spout&r over a Depot or belt fills buckets and bottles; an &6Item Drain&r empties them into pipes.',
       'Recipes that take a bucket (Specimen Vat, Tuners, Rift Keys) are made this way without touching a tank.'],
      [item('create:spout'), item('create:item_drain')], deps=['funnels', 'smelter'], rewards=[r_item('minecraft:bucket', 4)])
quest('brass_log', 8, 7, 'Brass Logistics', 'Smarter routing',
      [GOAL + 'make 2 Brass Funnels, a Smart Chute and a Mechanical Arm.',
       '',
       'Brass opens the precise parts: &6Brass Funnels&r and &6Smart Chutes&r with stack-size filters, and the',
       '&6Mechanical Arm&r, which moves items between up to dozens of inputs and outputs on its own.'],
      [item('create:brass_funnel', 2), item('create:smart_chute'), item('create:mechanical_arm')], deps=['funnels', 'ember'], rewards=[r_item('create:brass_funnel', 4)])
quest('display', 10, 8, 'Readouts', 'Know before it stalls',
      [GOAL + 'build a &6Display Link&r and 4 Display Boards.',
       '',
       'A &6Display Link&r reads a tank, a vault or a stockpile and writes it on a &6Display Board&r.',
       'Point one at every Forge input. A rate you can see is a stall you can prevent.'],
      [item('create:display_link'), item('create:display_board', 4)], deps=['brass_log'], rewards=[r_item('create:display_board', 8)])
quest('packages', 10, 6, 'Packages', 'Create 6 logistics',
      [GOAL + 'build 2 Packagers, a Stock Link and a Stock Ticker.',
       '',
       'A &6Packager&r boxes items from an inventory; a &6Stock Link&r puts it on a logistics network;',
       'a &6Stock Ticker&r shows everything on that network and orders it out as packages.',
       'Packages ride belts, chains and Frogports anywhere on the station.'],
      [item('create:packager', 2), item('create:stock_link'), item('create:stock_ticker')], deps=['brass_log'], rewards=[r_item('create:cardboard', 32)])
quest('gauges', 12, 6, 'Factory Gauges', 'Production that asks for itself',
      [GOAL + 'make 4 &6Factory Gauges&r.',
       '',
       'A &6Factory Gauge&r watches a stock level and requests the ingredients to keep it topped up.',
       'Chain gauges from Charges back to raw Inert Matter and the line restocks the Core by itself:',
       'exactly what the Genesis test asks for.'],
      [item('create:factory_gauge', 4)], deps=['packages'], rewards=[r_item('create:package_filter', 4)])
quest('frogport', 12, 8, 'Frogports', 'Packages across the station',
      [GOAL + 'make 2 &6Package Frogports&r.',
       '',
       'A &6Package Frogport&r catches packages off a chain conveyor and drops them where they belong.',
       'Run a chain between the bays and stop belting everything through the middle of the deck.'],
      [item('create:package_frogport', 2)], deps=['packages'], optional=True, rewards=[r_item('create:chain_conveyor', 4)])
quest('schematics', 14, 7, 'Schematics', 'Build it twice, place it once',
      [GOAL + 'build a Schematic Table and a Schematicannon.',
       '',
       'A &6Schematic Table&r and a &6Schematicannon&r copy a structure you built and print it again from materials.',
       'Useful for repeating a Collector pad with its Vanes, or a whole Fractional Tower.'],
      [item('create:schematic_table'), item('create:schematicannon')], deps=['brass_log'], optional=True, rewards=[r_item('create:empty_schematic', 8)])

write_chapter('systems', '06_station_systems', 'Station Systems', 'functionalstorage:oak_1',
              ['Storage, decoration, computers, flight and the ME network. Open alongside the stages.'])
