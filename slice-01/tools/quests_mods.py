# World Forge — "Station Systems" chapter: the support mods (pack/mods.json), each introduced at the stage whose
# material unlocks it. Executed by build_quests.py after quests_late.py (shares its helpers).
# Same rules: every task is make / build / run, rewards are modest and never skip a step.
W = lambda x: 'worldforge:' + x

# ---------------------------------------------------------------- Stage 0-I
quest('sys', 0, 0, 'Station Systems', 'The tools around the lines',
      ['This chapter is the station\'s toolkit: storage, decoration, computers, flight, the ME network.',
       'None of it makes resources. Each tool opens when a line gives you the material it needs,',
       'so you meet it the moment it starts saving you time.'],
      [check()], deps=['power'], shape='rsquare', size=1.5)
quest('backpack', 2, -2, 'A Bag Woven From Nothing', 'Inventory sanity',
      ['A &6Backpack&r from string, Inert Matter and a chest. Leather comes later; your pockets can\'t wait.',
       'Upgrades follow the lines: the top tiers need a &bResonant Crystal&r (Stage IV).'],
      [item('sophisticatedbackpacks:backpack')], deps=['sys', 'inert'])
quest('drawers', 2, 0, 'Drawers', 'One block, one material',
      ['&6Drawers&r hold one item in bulk: Forged Stone, Lodes, Dross. A &6Storage Controller&r (a Flux Coil at its heart)',
       'joins them into one face your belts can feed.'],
      [item('functionalstorage:oak_1', 4), item('functionalstorage:storage_controller')], deps=['sys', 'coil'])
quest('pigments', 4, -2, 'Pigments', 'Biomass carries colour',
      ['Mix 1 Biomass with an additive in a Create mixer:',
       '&8Dross&r -> black, &fInert Matter&r -> white, sand -> brown, 2 Biomass + water -> green.',
       'Stage II adds &credstone&r -> red and &egold nugget&r -> yellow; lapis is blue. The rest mix as usual.'],
      [item('minecraft:black_dye', 4), item('minecraft:white_dye', 4)], deps=['sys', 'planter'])
quest('grains', 6, -2, 'Wood Grains', 'One tree, many woods',
      ['Oak is the only wood that grows here. Soak 2 oak logs with a dye and 100 mB water in a mixer:',
       'brown -> spruce, white -> birch, green -> jungle, orange -> acacia, black -> dark oak, red -> mangrove, pink -> cherry.',
       'Spore Acid instead of water gives crimson (red) and warped (cyan) stems.'],
      [item('minecraft:spruce_log', 4), item('minecraft:birch_log', 4)], deps=['pigments', 'slides'])
quest('strata', 4, 0, 'Strata', 'Stone with a trace of metal',
      ['Forged Stone plus a mineral trace in a mixer gives the old stones back, for building:',
       'iron nugget -> crimsite, copper nugget -> veridium, zinc -> asurine, gold -> ochrum; sand -> tuff; brine -> dripstone.',
       '2 Forged Stone + 1 Dross compact into cobbled deepslate. A stonecutter turns Forged Stone into stone or cobble.',
       'None of these crush back into anything. They are for making the station beautiful.'],
      [item('minecraft:cobbled_deepslate', 8), item('create:crimsite', 8)], deps=['sys', 'iron'])
quest('decor', 6, 0, 'A Station Worth Watching', 'Build for the ending',
      ['The end of this pack is sitting back and watching your factory run. Make it worth watching:',
       'Copycats, Design n\' Decor, Macaw\'s doors/windows/roofs/bridges/lights, Framed Blocks and the Chipped workbenches',
       'all take materials you already make. Glass windows come in Stage II.'],
      [check()], deps=['strata'])
quest('gravel', 8, -1, 'Gravel and Flint', 'Packed, not crushed',
      ['2 sand + 1 Dross compact into 2 gravel. 3 gravel knap into 1 flint.',
       'No hammer, no sieve: gravel is made, not broken out of stone.'],
      [item('minecraft:gravel', 8), item('minecraft:flint', 2)], deps=['strata', 'sand'])

# ---------------------------------------------------------------- Stage II
quest('computer', 10, 1, 'A Computer for the Forge', 'Count, don\'t guess',
      ['A &6Computer&r (CC: Tweaked) reads tanks and inventories over wired modems.',
       'Write a script that shows your Water, Magma and Lode rates on a &6Monitor&r: Forge stages are rates, not piles.'],
      [item('computercraft:computer_normal'), item('computercraft:monitor_normal', 4)], deps=['sys', 'gold'])
quest('amethyst', 10, -1, 'Amethyst', 'Quartz grown in Breath',
      ['2 quartz + 1 lapis + 100 mB Breath in a mixer: 2 amethyst shards (spyglass, pulse timer, sensors).'],
      [item('minecraft:amethyst_shard', 4)], deps=['gravel', 'vapor'])
quest('honey', 12, -1, 'Wax Without Bees', 'Sugar, heat, biomass',
      ['2 sugar + 1 Biomass + 250 mB water, heated: 1 honeycomb. Wax keeps your copper bright.'],
      [item('minecraft:honeycomb', 2)], deps=['grains', 'ember'])

# ---------------------------------------------------------------- Stage III
quest('pearl', 12, 2, 'Void Pearl', 'The void, bottled',
      ['4 Void Motes + 1 Storm Charge + 250 mB Breath, heated: one &5ender pearl&r.',
       'Pearls open everything wireless: ME and CC wireless terminals, Tom\'s wireless terminal, ender drawers, magnets.'],
      [item('minecraft:ender_pearl', 2)], deps=['storm', 'atmo'])
quest('alternator', 12, 4, 'Electricity, From Rotation Only', 'Crafts & Additions',
      ['The &6Alternator&r turns rotation into FE; the &6Electric Motor&r turns it back. Both need a Storm Charge.',
       'FE is never free here: every joule started as Void Flux in a turbine or a turned crank.',
       'You need it for the ME network and its Charger.'],
      [item('createaddition:alternator')], deps=['sys', 'storm'])
quest('jetpack', 14, 3, 'Wings of Breath', 'Flight over the void',
      ['A &6Jetpack&r runs on a backtank and needs two Condenser Fins. Flight is the Air line\'s gift: build outward, fall less.'],
      [item('create_jetpack:jetpack')], deps=['atmo', 'alternator'])
quest('levitite', 14, 5, 'Lighter Than Air', 'Create Aeronautics',
      ['Mill end stone (Forged Stone + 2 Void Motes + 50 mB Breath in a mixer) into &dend stone powder&r:',
       'the base of levitite, which lifts flying contraptions. An airship can carry supplies to an outpost platform.'],
      [item('minecraft:end_stone', 8), item('aeronautics:end_stone_powder', 8)], deps=['atmo'])
quest('certus', 14, 1, 'Certus Quartz', 'Crust and Air, crystallised again',
      ['2 quartz + 1 Storm Charge + 250 mB Cold Vapor in a mixer: 4 &bcertus quartz&r.',
       'No meteorites, no growing crystals: certus is made like everything else here.'],
      [item('ae2:certus_quartz_crystal', 8)], deps=['coolant', 'storm', 'sys'])
quest('inscriber', 16, 1, 'Presses and Processors', 'Applied Energistics',
      ['Each &6inscriber press&r is crafted once from 2 iron blocks, 2 Storm Charges and a core:',
       'certus (calculation), gold block (logic), quartz block (silicon). The engineering press needs a Resonant Crystal.',
       'Sky Stone: 4 Forged Stone + 4 Void Motes + 1 Storm Charge, compacted.'],
      [item('ae2:inscriber'), item('ae2:calculation_processor_press'), item('ae2:logic_processor_press'), item('ae2:silicon_press')],
      deps=['certus', 'alternator'])

# ---------------------------------------------------------------- Stage IV
quest('me', 18, 1, 'The ME Network', 'A Resonant heart',
      ['The &6ME Controller&r has a &bResonant Crystal&r at its core. From here, storage and autocrafting run themselves.',
       'There is no Matter Condenser and no singularity: storage is for running the web, not compressing it.'],
      [item('ae2:controller'), item('ae2:drive'), item('ae2:item_storage_cell_4k', 2)], deps=['inscriber', 'resonance'])
quest('autocraft', 20, 0, 'Autocrafting', 'Patterns, not hands',
      ['&6Pattern Providers&r and &6Molecular Assemblers&r craft Charges, molds and parts on demand.',
       'Genesis asks for every line at once: let the network make the small parts.'],
      [item('ae2:pattern_provider', 2), item('ae2:molecular_assembler', 2)], deps=['me'])
quest('dashboard', 20, 2, 'Watch It Run', 'The point of all this',
      ['An &6ME Bridge&r (Advanced Peripherals) lets a computer read the whole network.',
       'Put every Forge input on one wall of monitors. In Genesis you will want to see a stall before the Core does.'],
      [item('advancedperipherals:me_bridge')], deps=['me', 'computer'])
quest('wireless', 22, 1, 'Wireless Terminal', 'The station in your pocket',
      ['A &6wireless universal terminal&r reaches the network from anywhere on the station.'],
      [item('ae2wtlib:wireless_universal_terminal')], deps=['me', 'pearl'])

write_chapter('systems', 'station_systems', 'Station Systems', 'functionalstorage:oak_1', 5)
