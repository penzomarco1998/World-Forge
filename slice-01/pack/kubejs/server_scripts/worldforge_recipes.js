// World Forge — Slice 01 recipes (KubeJS 7, Create 6, Custom Machinery 1.21.1)
// Create and Custom Machinery recipes are written as raw JSON via event.custom so they don't
// depend on addon helper names. [SPIKE] items are marked where a format is unverified.

const WF = id => 'worldforge:' + id
// [SPIKE] CM machine item as a crafting output; the data component id may differ.
const machineItem = id => Item.of(`custommachinery:custom_machine_item[custommachinery:machine="worldforge:${id}"]`)

ServerEvents.tags('item', event => {
  event.add('minecraft:stone_tool_materials', WF('forged_stone'))
  event.add('minecraft:stone_crafting_materials', WF('forged_stone'))
  event.add('c:stones', WF('forged_stone'))
})

ServerEvents.recipes(event => {
  // ---------------------------------------------------------------- removals
  // Free power: hand crank only (decided by Marco 2026-12-09).
  ;['create:water_wheel', 'create:large_water_wheel', 'create:windmill_bearing', 'create:steam_engine']
    .forEach(id => event.remove({ output: id }))

  // Banned crushing / washing chains. Lodes are the only crushable input.
  ;['minecraft:cobblestone', 'minecraft:gravel', 'minecraft:sand', 'minecraft:red_sand',
    'minecraft:stone', 'minecraft:andesite', 'minecraft:diorite', 'minecraft:granite',
    'minecraft:tuff', 'minecraft:deepslate', 'minecraft:cobbled_deepslate', 'minecraft:netherrack',
    'minecraft:basalt', 'minecraft:calcite', 'minecraft:dripstone_block'].forEach(input => {
    event.remove({ type: 'create:crushing', input: input })
    event.remove({ type: 'create:milling', input: input })
  })
  ;['minecraft:gravel', 'minecraft:sand', 'minecraft:red_sand', 'minecraft:soul_sand']
    .forEach(input => event.remove({ type: 'create:splashing', input: input }))
  // Crushed-ore washing leaks free redstone, quartz, gunpowder and clay: drop all of it,
  // then rebuild iron/copper as plain nuggets. (Mirrors the Stage 0-II resource audit.)
  event.remove({ type: 'create:splashing', input: /create:crushed_raw_.*/ })
  // Create's dough + lime dye -> slime ball: slime only comes from the Life line.
  event.remove({ output: 'minecraft:slime_ball', mod: 'create' })
  ;['iron', 'copper'].forEach(m => {
    event.custom({ type: 'create:splashing',
      ingredients: [{ item: `create:crushed_raw_${m}` }],
      results: [{ id: `minecraft:${m}_nugget`, count: 9 }] })
  })

  // ---------------------------------------------------------------- crafting
  event.shaped(WF('flux_coil'), [' M ', 'MCM', ' M '], { M: WF('void_mote'), C: 'minecraft:copper_ingot' })

  event.shaped(machineItem('flux_turbine'), ['CPC', 'SKS', 'CAC'], {
    C: WF('flux_coil'), P: 'create:fluid_pipe', S: 'create:shaft',
    K: 'create:copper_casing', A: 'create:andesite_casing' })
  // Copper casing needs a stripped log; Stage 0 has none yet, so allow a crude one-off route.
  // [GUESS] Remove this if the kit should include a copper casing instead.
  event.shapeless('create:copper_casing', ['minecraft:copper_ingot', 'minecraft:copper_ingot', '#minecraft:logs'])

  event.shaped(machineItem('void_collector'), ['IMI', 'CKC', 'IMI'], {
    I: WF('inert_matter'), M: WF('void_mote'), C: WF('flux_coil'), K: 'create:copper_casing' })

  event.shaped(machineItem('strata_press'), ['CIC', 'MAM', 'MBM'], {
    C: WF('flux_coil'), I: 'create:shaft', M: WF('inert_matter'),
    A: 'create:andesite_casing', B: 'minecraft:iron_block' })

  event.shaped(machineItem('cultivation_planter'), ['FDF', 'FKF', 'FCF'], {
    F: WF('forged_stone'), D: WF('dross'), K: 'create:copper_casing', C: WF('flux_coil') })

  event.shaped(WF('culture_slide_aquatic'), ['MPM', ' D '], { M: WF('void_mote'), P: '#minecraft:planks', D: WF('biomass') })
  event.shaped(WF('culture_slide_fibrous'), ['MPM', 'WWW'], { M: WF('void_mote'), P: '#minecraft:planks', W: 'minecraft:wheat' })
  event.shaped(WF('culture_slide_gelatinous'), ['MPM', 'BTB'], { M: WF('void_mote'), P: '#minecraft:planks', B: WF('biomass'), T: 'minecraft:potato' })

  event.shaped(WF('turbine_stator'), ['ICI', 'CSC', 'ICI'], {
    I: 'minecraft:iron_ingot', C: WF('flux_coil'), S: 'create:shaft' })

  // Tom's Simple Storage as the Stage I network, Stage I items only (no redstone/glass/diamond).
  // Agreed with the resource audit thread. [SPIKE] confirm item ids for the mod version shipped.
  event.remove({ output: 'toms_storage:ts.storage_terminal' })
  event.remove({ output: 'toms_storage:ts.inventory_connector' })
  event.remove({ output: 'toms_storage:ts.inventory_cable_connector' })
  event.remove({ output: 'toms_storage:ts.inventory_interface' })
  event.shaped('toms_storage:ts.storage_terminal', ['PCP', 'KXK', 'PFP'], {
    P: '#minecraft:planks', X: 'minecraft:chest', K: 'minecraft:copper_ingot', F: WF('forged_stone'), C: WF('forged_stone') })
  event.shaped('toms_storage:ts.inventory_connector', ['PIP', 'MXM', 'PIP'], {
    P: '#minecraft:planks', X: 'minecraft:chest', I: 'minecraft:iron_ingot', M: WF('inert_matter') })
  event.shaped('toms_storage:ts.inventory_cable_connector', [' C ', 'IMI'], {
    C: 'toms_storage:ts.inventory_cable', I: 'minecraft:iron_ingot', M: WF('inert_matter') })
  event.shaped('toms_storage:ts.inventory_interface', ['PIP', 'MXM', 'PPP'], {
    P: '#minecraft:planks', X: 'minecraft:chest', I: 'minecraft:iron_ingot', M: WF('inert_matter') })

  // ---------------------------------------------------------------- Create processing
  event.custom({ type: 'create:compacting',
    ingredients: [{ item: WF('void_mote') }, { item: WF('void_mote') }],
    results: [{ id: WF('inert_matter') }] })
  event.custom({ type: 'create:compacting',
    ingredients: [{ item: WF('biomass') }, { item: WF('biomass') }, { item: WF('biomass') }, { item: WF('biomass') }],
    results: [{ id: WF('biofuel') }] })
  ;[['ferrous_lode', 'iron'], ['cupric_lode', 'copper']].forEach(([lode, m]) => {
    event.custom({ type: 'create:crushing', processing_time: 200,
      ingredients: [{ item: WF(lode) }],
      results: [{ id: `create:crushed_raw_${m}`, count: 2 }, { id: WF('dross'), chance: 0.5 }] })
  })
  // Flux Dew: the expensive second water route. [SPIKE] Create 6 fluid ingredient JSON shape.
  event.custom({ type: 'create:mixing',
    ingredients: [{ type: 'neoforge:single', fluid: WF('void_flux'), amount: 1000 }, { item: WF('inert_matter') }],
    results: [{ id: 'minecraft:water', amount: 250 }] })

  // ---------------------------------------------------------------- Custom Machinery
  const cm = (machine, time, requirements, extra) => event.custom(Object.assign(
    { type: 'custommachinery:custom_machine', machine: WF(machine), time: time, requirements: requirements }, extra || {}))
  const itemIn = (id, n, slots) => ({ type: 'custommachinery:item', mode: 'input', ingredient: { item: id, count: n || 1 }, slots: slots })
  const itemOut = (id, n, slots, chance) => ({ type: 'custommachinery:item', mode: 'output', ingredient: { item: id, count: n || 1 }, slots: slots, chance: chance === undefined ? 1 : chance })
  const fluidIn = (id, mb, tanks) => ({ type: 'custommachinery:fluid', mode: 'input', ingredient: { fluid: id, amount: mb }, tanks: tanks })
  const fluidOut = (id, mb, tanks) => ({ type: 'custommachinery:fluid', mode: 'output', ingredient: { fluid: id, amount: mb }, tanks: tanks })
  const suIn = (rpm, stress) => ({ type: 'custommachinery:contraption', mode: 'input', speed: rpm, stress: stress, scaling: true })
  const suOut = (rpm, stress) => ({ type: 'custommachinery:contraption', mode: 'output', speed: rpm, stress: stress })
  const command = cmd => ({ type: 'custommachinery:command', command: cmd, permissionlevel: 2 })

  // Void Collector: exposure bands + spacing rule. [SPIKE] block requirement counting air / machines.
  // Spacing: CM block filters match block-entity NBT partially, so this counts only Collectors
  // (itself included, hence "== 1"). Confirmed against CM 1.21 source by the prototype thread.
  const spacing = { type: 'custommachinery:block', mode: 'input', action: 'check',
    pos: [-4, -2, -4, 4, 2, 4], filter: ['custommachinery:custom_machine_block{machineID:"worldforge:void_collector"}'],
    whitelist: true, amount: 1, comparator: '==' }
  // Exposure: air in a 7x3x7 box from the floor layer up to one above the machine (147 blocks).
  // Not counting below the floor, so a Collector on a solid floor (~97 air) rates low and
  // one on an overhang or thin walkway (110+) rates high. [GUESS] thresholds.
  const airBelow = n => ({ type: 'custommachinery:block', mode: 'input', action: 'check',
    pos: [-3, -1, -3, 3, 1, 3], filter: ['minecraft:air'], whitelist: true, amount: n, comparator: '>=' })
  cm('void_collector', 20, [spacing, airBelow(110), fluidOut(WF('void_flux'), 50, 'flux')], { priority: 3 })
  cm('void_collector', 20, [spacing, airBelow(100), fluidOut(WF('void_flux'), 30, 'flux')], { priority: 2 })
  cm('void_collector', 20, [spacing, fluidOut(WF('void_flux'), 15, 'flux')], { priority: 1 })

  cm('flux_condenser', 40, [suIn(32, 4), fluidIn(WF('void_flux'), 100, 'flux'), itemOut(WF('void_mote'), 1, 'out')])

  // Turbine: 25 mB/s -> 64 RPM @ 16 SU/RPM. First run anywhere flips the Stage 0 flag.
  cm('flux_turbine', 20, [fluidIn(WF('void_flux'), 25, 'flux'), suOut(64, 16),
    command('/function worldforge:station/turbine_online')])

  cm('strata_press', 100, [suIn(64, 8), itemIn(WF('inert_matter'), 4),
    itemOut(WF('forged_stone'), 3, 'out1'), itemOut(WF('dross'), 1, 'out2')], { priority: 1 })
  cm('strata_press', 100, [suIn(64, 8), itemIn(WF('forged_stone'), 2), itemIn(WF('inert_matter'), 1),
    itemOut('minecraft:andesite', 2, 'out1')], { priority: 2 })
  cm('strata_press', 200, [suIn(64, 8), itemIn(WF('forged_stone'), 2), itemIn(WF('inert_matter'), 2),
    fluidIn(WF('void_flux'), 100, 'fluid'), itemOut(WF('ferrous_lode'), 1, 'out1')], { priority: 3 })
  cm('strata_press', 200, [suIn(64, 8), itemIn(WF('forged_stone'), 2), itemIn(WF('inert_matter'), 1),
    fluidIn('minecraft:water', 250, 'fluid'), itemOut(WF('cupric_lode'), 1, 'out1')], { priority: 3 })
  // [GUESS] Priority means a press fed with Forged Stone + Inert Matter makes andesite, not more
  // Forged Stone. Players steer it by what they pipe in. Revisit if this feels fiddly.

  // Cultivation Planter (seed Life). [SPIKE] durability requirement JSON.
  const slideUse = id => ({ type: 'custommachinery:durability', mode: 'input',
    ingredient: { item: WF(id) }, amount: 1, slots: 'slide' })
  const grow = (slideId, outId, n) => cm('cultivation_planter', 200, [suIn(32, 4),
    itemIn(WF('dross'), 1, 'dross'), itemIn(WF('biomass'), 1, 'biomass_in'),
    fluidIn('minecraft:water', 250, 'water'), slideUse(slideId), itemOut(outId, n, 'out1')], { priority: 2 })
  grow('culture_slide_aquatic', 'minecraft:kelp', 2)
  grow('culture_slide_fibrous', 'minecraft:string', 1)
  grow('culture_slide_gelatinous', 'minecraft:slime_ball', 1)
  cm('cultivation_planter', 200, [suIn(32, 4), itemIn(WF('dross'), 1, 'dross'),
    fluidIn('minecraft:water', 250, 'water'), itemOut(WF('biomass'), 2, 'out2')], { priority: 1 })

  // Station life support (pre-placed only; no craft recipe exists for these machines).
  ;['wheat', 'carrot', 'potato'].forEach(crop =>
    cm('hydroponic_bed_' + crop, 1200, [itemOut('minecraft:' + crop, 1, 'out')]))
  cm('station_planter', 900, [itemOut('minecraft:oak_log', 1, 'out')])
  cm('condensation_tap', 20, [fluidOut('minecraft:water', 10, 'water')]) // 10 mB/s, aligned with the resource audit

  // Forge Core, Stage I cycle (tuned to ~75% of 3 Collectors' Flux): 30 s, 6 Forged Stone + 1 Ferrous + 1 Cupric, 32 RPM.
  // The streak logic lives in data/worldforge/function/forge/cycle.mcfunction.
  cm('forge_core', 600, [Object.assign(suIn(32, 8), { scaling: false }), itemIn(WF('forged_stone'), 6), itemIn(WF('ferrous_lode'), 1),
    itemIn(WF('cupric_lode'), 1), command('/function worldforge:forge/cycle_stage1')])
})
