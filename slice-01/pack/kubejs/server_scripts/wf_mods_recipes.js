// World Forge — integration of the expanded mod list (pack/mods.json) into the web.
// Rules: every item a mod needs comes out of the World Forge lines, at the stage where the mod's role starts;
// off-limits content (singularities, crystal growth, free power, creative items) is removed.
// Material gates: Stage I = Forged Stone / Inert Matter / iron / copper; Stage II = zinc, brass, gold, redstone,
// quartz, Breath; Stage III = Storm Charge, Cold Vapor; Stage IV = Resonant Crystal, diamond, Living Soil.

ServerEvents.recipes(event => {
  const WF = id => 'worldforge:' + id
  const F = (fluid, amount) => ({ type: 'neoforge:single', fluid: fluid, amount: amount })
  const I = (id, count) => count && count > 1 ? Array(count).fill({ item: id }) : [{ item: id }]
  const mix = (ings, results, heat) => event.custom(Object.assign({ type: 'create:mixing', ingredients: ings, results: results },
    heat ? { heat_requirement: heat } : {}))
  const compact = (ings, results) => event.custom({ type: 'create:compacting', ingredients: ings, results: results })
  const out = (id, count) => ({ id: id, count: count || 1 })
  const flat = a => [].concat.apply([], a)

  // ================================================================ off-limits removals
  // Singularities and everything built on them (AE2 Matter Condenser, Quantum Bridge, AE2WT quantum card).
  ;['ae2:condenser', 'ae2:singularity', 'ae2:quantum_entangled_singularity', 'ae2:quantum_ring', 'ae2:quantum_link',
    'ae2wtlib:quantum_bridge_card'].forEach(id => event.remove({ output: id }))
  // Crystal growth (budding certus) and meteorite hunting: certus comes from the Air x Crust merge below.
  ;['ae2:damaged_budding_quartz', 'ae2:chipped_budding_quartz', 'ae2:flawed_budding_quartz', 'ae2:flawless_budding_quartz',
    'ae2:growth_accelerator', 'ae2:meteorite_compass', 'ae2:not_so_mysterious_cube', 'ae2:mysterious_cube']
    .forEach(id => event.remove({ output: id }))
  // Presses only come from meteorites in AE2; inscriber press copying stays, the first press is crafted below.
  // Netherite jetpack upgrade (netherite does not exist) — Resonant jetpack route below instead.
  event.remove({ id: 'create_jetpack:netherite_jetpack_upgrade' })
  event.remove({ id: 'create_jetpack:netherite_jetpack_upgrade_from_netherite' })
  // Create Connected: kinetic battery charged from nothing is fine (it stores SU), but its creative vessel has no recipe anyway.
  // Crafts & Additions biomass/pellets: duplicate of the World Forge Biomass -> Biofuel heat route, removed to keep one name.
  ;['createaddition:biomass', 'createaddition:biomass_pellet', 'createaddition:biomass_pellet_block'].forEach(id => event.remove({ output: id }))

  // ================================================================ netherite / nether star tiers -> Resonant Crystal
  // Top storage tiers are Stage IV: Resonant Crystal is the pack's single advanced material (no per-mod crystals).
  ;['sophisticatedstorage', 'sophisticatedbackpacks', 'functionalstorage', 'create_jetpack', 'advancedperipherals', 'computercraft'].forEach(mod => {
    event.replaceInput({ mod: mod }, 'minecraft:netherite_ingot', WF('resonant_crystal'))
    event.replaceInput({ mod: mod }, 'minecraft:netherite_block', WF('resonant_crystal'))
    event.replaceInput({ mod: mod }, 'minecraft:nether_star', WF('resonant_crystal'))
  })

  // ================================================================ base materials the void lacks
  // --- Pigments (Life x Crust): Biomass carries colour; the additive decides which. Stage I: black/white/green/brown,
  //     Stage II: red/yellow (redstone, gold). Blue is lapis (Stage II leaching). Others mix as in vanilla.
  mix(flat([I(WF('biomass')), I(WF('dross'))]), [out('minecraft:black_dye', 2)])
  mix(flat([I(WF('biomass')), I(WF('inert_matter'))]), [out('minecraft:white_dye', 2)])
  mix(flat([I(WF('biomass'), 2), [F('minecraft:water', 100)]]), [out('minecraft:green_dye', 1)])
  mix(flat([I(WF('biomass')), I('minecraft:sand')]), [out('minecraft:brown_dye', 2)])
  mix(flat([I(WF('biomass')), I('minecraft:redstone')]), [out('minecraft:red_dye', 2)])
  mix(flat([I(WF('biomass')), I('minecraft:gold_nugget')]), [out('minecraft:yellow_dye', 2)])
  mix(flat([I('minecraft:black_dye'), [F('minecraft:water', 250)]]), [out('minecraft:ink_sac', 1)])

  // --- Wood grains (Stage I-II): oak is the only grown wood; a tint soaked into the log gives the others.
  ;[['spruce_log', 'brown_dye'], ['birch_log', 'white_dye'], ['jungle_log', 'green_dye'], ['acacia_log', 'orange_dye'],
    ['dark_oak_log', 'black_dye'], ['mangrove_log', 'red_dye'], ['cherry_log', 'pink_dye']].forEach(([log, dye]) => {
    mix(flat([I('minecraft:oak_log', 2), I('minecraft:' + dye), [F('minecraft:water', 100)]]), [out('minecraft:' + log, 2)])
  })
  mix(flat([I('minecraft:oak_log', 2), I('minecraft:red_dye'), [F(WF('spore_acid'), 100)]]), [out('minecraft:crimson_stem', 2)])
  mix(flat([I('minecraft:oak_log', 2), I('minecraft:cyan_dye'), [F(WF('spore_acid'), 100)]]), [out('minecraft:warped_stem', 2)])
  mix(flat([I('minecraft:sugar_cane', 2), I('minecraft:green_dye')]), [out('minecraft:bamboo', 2)])

  // --- Stone strata (decorative variety, Stage I-III). Never from cobble or crushing: Forged Stone plus a mineral trace.
  compact(flat([I(WF('forged_stone'), 2), I(WF('dross'))]), [out('minecraft:cobbled_deepslate', 2)])
  mix(flat([I(WF('forged_stone')), I('minecraft:sand')]), [out('minecraft:tuff', 1)])
  mix(flat([I(WF('forged_stone')), I('minecraft:bone_meal')]), [out('minecraft:calcite', 1)])
  mix(flat([I(WF('forged_stone')), [F(WF('brine'), 100)]]), [out('minecraft:dripstone_block', 1)])
  mix(flat([I(WF('forged_stone')), I('create:zinc_nugget')]), [out('create:asurine', 1)])
  mix(flat([I(WF('forged_stone')), I('minecraft:iron_nugget')]), [out('create:crimsite', 1)])
  mix(flat([I(WF('forged_stone')), I('minecraft:gold_nugget')]), [out('create:ochrum', 1)])
  mix(flat([I(WF('forged_stone')), I('create:copper_nugget')]), [out('create:veridium', 1)])
  mix(flat([I(WF('forged_stone')), I('minecraft:sand'), [F('minecraft:water', 100)]]), [out('create:limestone', 1)])
  mix(flat([I(WF('forged_stone')), [F('minecraft:lava', 50)]]), [out('create:scoria', 1)], 'heated')
  mix(flat([I(WF('forged_stone')), [F('minecraft:lava', 100)]]), [out('minecraft:netherrack', 1)], 'heated')
  mix(flat([I(WF('forged_stone')), I(WF('biomass')), [F('minecraft:water', 100)]]), [out('minecraft:mossy_cobblestone', 1)])
  mix(flat([I('minecraft:dirt'), I(WF('biomass'), 2), [F('minecraft:water', 100)]]), [out('minecraft:moss_block', 1)])
  mix(flat([I(WF('forged_stone')), I(WF('void_mote'), 2), [F(WF('breath'), 50)]]), [out('minecraft:end_stone', 1)])
  // Levitite (Create Aeronautics). The mod only sets it in the world: pour Levitite Blend, light it, and the pool
  // crystallises in place (the block drops nothing when mined). That stays. For a factory, a heated press sets one
  // bucket of blend into one block, the same cost as the in-world pool: 8 end stone powder + 4 zinc nuggets per block.
  // Superheated (Stage III blaze cake) gives the pearlescent kind, which in the world needs soul fire.
  event.custom({ type: 'create:compacting', heat_requirement: 'heated',
    ingredients: [F('aeronautics:levitite_blend', 1000)], results: [out('aeronautics:levitite', 1)] }).id('worldforge:levitite_setting')
  event.custom({ type: 'create:compacting', heat_requirement: 'superheated',
    ingredients: [F('aeronautics:levitite_blend', 1000)], results: [out('aeronautics:pearlescent_levitite', 1)] }).id('worldforge:pearlescent_levitite_setting')
  event.stonecutting('minecraft:cobblestone', WF('forged_stone'))
  event.stonecutting('minecraft:stone', WF('forged_stone'))
  // Gravel and flint without a crushing chain: sand packed with Dross; flint knapped from gravel.
  compact(flat([I('minecraft:sand', 2), I(WF('dross'))]), [out('minecraft:gravel', 2)])
  event.shapeless('minecraft:flint', ['minecraft:gravel', 'minecraft:gravel', 'minecraft:gravel'])
  // Coal: charcoal pressed with Dross (blast furnaces, torches, steel-like recipes of addons).
  compact(flat([I('minecraft:charcoal', 2), I(WF('dross'))]), [out('minecraft:coal', 2)])

  // --- Life odds and ends (Stage I-II)
  compact(flat([I('minecraft:string', 2), I(WF('biomass'))]), [out('minecraft:feather', 2)])
  mix(flat([I('minecraft:sugar', 2), I(WF('biomass')), [F('minecraft:water', 250)]]), [out('minecraft:honeycomb', 1)], 'heated')
  // --- Amethyst (Stage II-III): quartz grown in Breath around a lapis seed (spyglass, pulse timer, sensors, tinted glass).
  mix(flat([I('minecraft:quartz', 2), I('minecraft:lapis_lazuli'), [F(WF('breath'), 100)]]), [out('minecraft:amethyst_shard', 2)])
  // --- Basalt (decorative): Forged Stone quenched in lava by Cold Vapor (no in-world basalt generator: no soul soil).
  mix(flat([I(WF('forged_stone')), [F('minecraft:lava', 50)], [F(WF('cold_vapor'), 50)]]), [out('minecraft:basalt', 1)])
  // --- Air (Stage III): ice and snow from Cold Vapor
  mix(flat([[F('minecraft:water', 250)], [F(WF('cold_vapor'), 100)]]), [out('minecraft:ice', 1)])
  mix(flat([[F('minecraft:water', 100)], [F(WF('cold_vapor'), 50)]]), [out('minecraft:snowball', 4)])
  // --- Void pearls (Stage III): Void Motes bound by a Storm Charge in Breath. Unlocks wireless (AE2, CC, Tom's), ender drawers, magnets.
  mix(flat([I(WF('void_mote'), 4), I(WF('storm_charge')), [F(WF('breath'), 250)]]), [out('minecraft:ender_pearl', 1)], 'heated')
  // --- Blaze powder (Stage III): Biofuel struck by a Storm Charge (eyes of ender, brewing-free uses).
  mix(flat([I(WF('biofuel'), 2), I(WF('storm_charge'))]), [out('minecraft:blaze_powder', 4)], 'heated')
  compact(I('minecraft:blaze_powder', 4), [out('minecraft:blaze_rod', 1)])

  // ================================================================ Applied Energistics 2 (Stage III-IV)
  // Certus Quartz is the Air x Crust merge: quartz charged by a Storm Charge and set in Cold Vapor.
  mix(flat([I('minecraft:quartz', 2), I(WF('storm_charge')), [F(WF('cold_vapor'), 250)]]), [out('ae2:certus_quartz_crystal', 4)])
  // Sky Stone: Forged Stone pressed with Void Motes (the void is where meteorites come from).
  compact(flat([I(WF('forged_stone'), 4), I(WF('void_mote'), 4), I(WF('storm_charge'))]), [out('ae2:sky_stone_block', 4)])
  // The four inscriber presses: crafted once each (then copied in the Inscriber as usual).
  const press = (id, core) => event.shaped('ae2:' + id, [' S ', 'BCB', ' S '], { S: WF('storm_charge'), B: 'minecraft:iron_block', C: core })
  press('calculation_processor_press', 'ae2:certus_quartz_crystal')
  press('logic_processor_press', 'minecraft:gold_block')
  press('engineering_processor_press', WF('resonant_crystal'))
  press('silicon_press', 'minecraft:quartz_block')
  // The ME Controller is a Stage IV piece: one Resonant Crystal at its heart.
  event.replaceInput({ output: 'ae2:controller' }, 'ae2:engineering_processor', WF('resonant_crystal'))

  // ================================================================ Crafts & Additions (Stage III power: FE only from SU)
  // FE is a Stage III tool (for AE2 and the charger): the alternator and electric motor need a Storm Charge.
  event.remove({ id: 'createaddition:mechanical_crafting/alternator' })
  event.remove({ id: 'createaddition:mechanical_crafting/electric_motor' })
  event.shaped('createaddition:alternator', ['SCS', 'RQR', 'SCS'], {
    S: 'create:iron_sheet', C: 'createaddition:copper_spool', R: 'createaddition:iron_rod', Q: WF('storm_charge') })
  event.shaped('createaddition:electric_motor', ['SCS', 'RQR', 'SKS'], {
    S: 'create:brass_sheet', C: 'createaddition:copper_spool', R: 'createaddition:iron_rod', Q: WF('storm_charge'), K: 'createaddition:capacitor' })

  // ================================================================ Create Jetpack (Stage III: flight is an Air-line reward)
  // (mechanical crafting ignores replaceInput, so the recipes are rebuilt; the netherite jetpack has no route)
  event.remove({ id: 'create_jetpack:jetpack' })
  event.remove({ id: 'create_jetpack:netherite_jetpack' })
  event.shaped('create_jetpack:jetpack', ['BPB', 'FTF', 'C C'], {
    B: 'create:brass_sheet', P: 'create:precision_mechanism', F: WF('condenser_fin'), T: 'create:copper_backtank', C: 'create:chute' })

  // ================================================================ Sophisticated Backpacks (Stage I inventory sanity)
  // Leather is Stage II (Hide slide); the first backpack is woven from string and Inert Matter.
  event.shaped('sophisticatedbackpacks:backpack', ['SIS', 'SCS', 'III'], { S: 'minecraft:string', I: WF('inert_matter'), C: 'minecraft:chest' })

  // ================================================================ Functional Storage (Stage I drawers, Stage II controller)
  event.replaceInput({ output: 'functionalstorage:storage_controller' }, 'minecraft:quartz_block', WF('flux_coil'))
  event.replaceInput({ output: 'functionalstorage:configuration_tool' }, 'minecraft:emerald', 'minecraft:lapis_lazuli')

  // ================================================================ Station add-ons (2026-12-10: the station rebuild)
  // Create Deco (hull, catwalks, cage lamps, sheet metal, windows, doors), Create: Escalated (walkway steps, iron =
  // Stage I) and Create: Hypertubes (brass + glass panes, precision mechanism = Stage II) keep their own recipes:
  // every input already comes out of the web. Prismatic Shine glass casings are glass + alloy/copper/brass (Stage II
  // glass). Its illumination casings wanted prismarine (no route in the void): the glow is void violet, so they take
  // a Void Mote instead.
  ;['andesite', 'copper', 'brass', 'train'].forEach(m => {
    event.remove({ id: 'createprism:item_application/' + m + '_illumination_casing' })
    event.custom({ type: 'create:item_application',
      ingredients: [{ item: 'createprism:' + m + '_clear_glass_casing' }, { item: WF('void_mote') }],
      results: [{ id: 'createprism:' + m + '_illumination_casing' }] })
  })

  // ================================================================ Advanced Peripherals: no chunk loading outside Rift Links
  event.remove({ output: 'advancedperipherals:chunk_controller' })
})

// Carry On and Create contraptions must not move World Forge machines (their state lives in the block entity and the
// Forge/Collector logic keys on position); Carry On honours this tag.
ServerEvents.tags('block', event => {
  event.add('c:relocation_not_supported', /^custommachinery:.*/)
})
