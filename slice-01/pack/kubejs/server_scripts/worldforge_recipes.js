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
      results: [{ id: m === 'copper' ? 'create:copper_nugget' : `minecraft:${m}_nugget`, count: 9 }] })
  })

  // ---------------------------------------------------------------- crafting
  event.shaped(WF('flux_coil'), [' M ', 'MCM', ' M '], { M: WF('void_mote'), C: 'minecraft:copper_ingot' })

  // Multiblock parts (shapes: tools/multiblocks.py). Stage 0-makeable, so the Turbine and Strata Press
  // can be built from the Flux line alone; the kit also carries 12 Frames and 4 Conduits.
  event.shaped(Item.of(WF('machine_frame'), 4), [' M ', 'MAM', ' M '], { M: WF('inert_matter'), A: 'create:andesite_alloy' })
  event.shaped(Item.of(WF('flux_conduit'), 4), [' M ', 'MCM', ' M '], { M: WF('inert_matter'), C: WF('flux_coil') })
  event.shaped(WF('grow_lamp'), [' M ', 'MFM', ' M '], { M: WF('void_mote'), F: WF('forged_stone') })
  event.shaped(WF('forge_pylon'), ['F', 'C', 'F'], { F: WF('forged_stone'), C: WF('flux_conduit') })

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

  // Collector Vane (Stage I cost; Mk II/III Tuners add other lines' products later). [GUESS] numbers.
  event.shaped(WF('collector_vane'), [' I ', 'FCF', ' F '], {
    I: 'minecraft:iron_ingot', F: WF('forged_stone'), C: WF('flux_coil') })
  event.shaped(WF('charge_mold'), ['FDF', 'D D', 'FDF'], { F: WF('forged_stone'), D: WF('dross') })

  event.shaped(WF('turbine_stator'), ['ICI', 'CSC', 'ICI'], {
    I: 'minecraft:iron_ingot', C: WF('flux_coil'), S: 'create:shaft' })

  // Tom's Simple Storage as the Stage I network, Stage I items only (no redstone/glass/diamond).
  // Agreed with the resource audit thread. Ids checked against Tom's Simple Storage 1.21-2.4.2 (no 'ts.' prefix).
  event.remove({ output: 'toms_storage:storage_terminal' })
  event.remove({ output: 'toms_storage:inventory_connector' })
  event.remove({ output: 'toms_storage:inventory_cable_connector' })
  event.remove({ output: 'toms_storage:inventory_interface' })
  event.shaped('toms_storage:storage_terminal', ['PCP', 'KXK', 'PFP'], {
    P: '#minecraft:planks', X: 'minecraft:chest', K: 'minecraft:copper_ingot', F: WF('forged_stone'), C: WF('forged_stone') })
  event.shaped('toms_storage:inventory_connector', ['PIP', 'MXM', 'PIP'], {
    P: '#minecraft:planks', X: 'minecraft:chest', I: 'minecraft:iron_ingot', M: WF('inert_matter') })
  event.shaped('toms_storage:inventory_cable_connector', [' C ', 'IMI'], {
    C: 'toms_storage:inventory_cable', I: 'minecraft:iron_ingot', M: WF('inert_matter') })
  event.shaped('toms_storage:inventory_interface', ['PIP', 'MXM', 'PPP'], {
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
  // CM 1.21 reads slots/tanks as lists ("Couldn't parse List<String>" for a bare string).
  const wfList = v => v === undefined ? [] : (Array.isArray(v) ? v : [v])
  const cm = (machine, time, requirements, extra) => event.custom(Object.assign(
    { type: 'custommachinery:custom_machine', machine: WF(machine), time: time,
      requirements: wfWithStructure(machine, requirements, (extra || {}).diagnosis) }, wfRecipeExtra(extra)))
  const itemIn = (id, n, slots) => ({ type: 'custommachinery:item', mode: 'input', ingredient: { item: id, count: n || 1 }, slots: wfList(slots) })
  const itemOut = (id, n, slots, chance) => ({ type: 'custommachinery:item', mode: 'output', ingredient: { item: id, count: n || 1 }, slots: wfList(slots), chance: chance === undefined ? 1 : chance })
  const fluidIn = (id, mb, tanks) => ({ type: 'custommachinery:fluid', mode: 'input', ingredient: { fluid: id, amount: mb }, tanks: wfList(tanks) })
  const fluidOut = (id, mb, tanks) => ({ type: 'custommachinery:fluid', mode: 'output', ingredient: { fluid: id, amount: mb }, tanks: wfList(tanks) })
  const suIn = (rpm, stress) => ({ type: 'custommachinery:contraption', mode: 'input', speed: rpm, stress: stress, scaling: true })
  const suOut = (rpm, stress) => ({ type: 'custommachinery:contraption', mode: 'output', speed: rpm, stress: stress })
  const command = cmd => ({ type: 'custommachinery:command', command: cmd, permissionlevel: 2 })

  // Function requirements (logic in worldforge_logic.js). Phase "start" so a failed check shows
  // its reason as an error in the GUI and Jade; always listed BEFORE item inputs, so nothing is
  // taken while the machine is errored (spike 2, 2026-12-09).
  const fn = (phase, id) => ({ type: 'custommachinery:function', phase: phase, id: id })

  // Void Collector: exposure band (15/30/50 mB/s) + 10 mB/s per Collector Vane over open void,
  // Vane slots 3/6/10 by tier (Collector Tuners), 4-block spacing and the 2/4/6 stage cap.
  // One recipe; the amount is worked out at start and added at the end of each 1 s cycle.
  cm('void_collector', 20, [fn('start', 'wf_collector_start'), fn('end', 'wf_collector_end')])

  cm('flux_condenser', 40, [suIn(32, 4), fluidIn(WF('void_flux'), 100, 'flux'), itemOut(WF('void_mote'), 1, 'out')])

  // Turbine: 25 mB/s -> 64 RPM @ 16 SU/RPM. First run anywhere flips the Stage 0 flag.
  // Grows in place with 0-3 Turbine Stators in its stator slot (check phase picks the matching tier):
  // 25 mB/s -> 1024 SU, 30 -> 1536, 35 -> 2048, 45 -> 3072 (docs/stages-2-5.md).
  ;[[25, 64, 16], [30, 128, 12], [35, 128, 16], [45, 256, 12]].forEach(([mb, rpm, su], n) =>
    cm('flux_turbine', 20, [fn('check', 'wf_stators_' + n), fluidIn(WF('void_flux'), mb, 'flux'), suOut(rpm, su),
      command('/function worldforge:station/turbine_online')], { priority: n }))
  // Diagnosis (lowest priority): names the missing Flux instead of a plain idle (Marco: real errors).
  cm('flux_turbine', 1, [fn('start', 'wf_turbine_diagnose')], { priority: -1, diagnosis: true })

  cm('strata_press', 100, [suIn(64, 8), itemIn(WF('inert_matter'), 4),
    itemOut(WF('forged_stone'), 3, 'out1'), itemOut(WF('dross'), 1, 'out2')], { priority: 1 })
  cm('strata_press', 100, [suIn(64, 8), itemIn(WF('forged_stone'), 2), itemIn(WF('inert_matter'), 1),
    itemOut('minecraft:andesite', 2, 'out1')], { priority: 2 })
  cm('strata_press', 200, [suIn(64, 8), itemIn(WF('forged_stone'), 2), itemIn(WF('inert_matter'), 2),
    fluidIn(WF('void_flux'), 100, 'fluid'), itemOut(WF('ferrous_lode'), 1, 'out1')], { priority: 3 })
  cm('strata_press', 200, [suIn(64, 8), itemIn(WF('forged_stone'), 2), itemIn(WF('inert_matter'), 1),
    fluidIn('minecraft:water', 250, 'fluid'), itemOut(WF('cupric_lode'), 1, 'out1')], { priority: 3 })
  // Crust Charge (Forge-only, fresh for 60 s): needs a Charge Mold in the mold slot, so a press
  // only makes Charges when the player dedicates it. The stamped Charge is added by wf_charge_end.
  cm('strata_press', 100, [fn('start', 'wf_charge_start'), suIn(64, 8),
    { type: 'custommachinery:durability', mode: 'input', ingredient: { item: WF('charge_mold') }, amount: 1, slots: ['mold'] },
    itemIn(WF('forged_stone'), 2), fluidIn(WF('void_flux'), 100, 'fluid'), fn('end', 'wf_charge_end')], { priority: 4 })
  // [GUESS] Priority means a press fed with Forged Stone + Inert Matter makes andesite, not more
  // Forged Stone. Players steer it by what they pipe in. Revisit if this feels fiddly.

  // Cultivation Planter (seed Life). [SPIKE] durability requirement JSON.
  const slideUse = id => ({ type: 'custommachinery:durability', mode: 'input',
    ingredient: { item: WF(id) }, amount: 1, slots: ['slide'] })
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

  // Multiblock diagnosis (lowest priority, no inputs): names missing structure parts instead of a plain
  // idle. Turbine and Forge Core carry the structure check in their own diagnosis recipes above/below.
  ;['void_collector', 'flux_condenser', 'strata_press', 'cultivation_planter', 'hydroponic_bed_wheat',
    'hydroponic_bed_carrot', 'hydroponic_bed_potato', 'station_planter', 'condensation_tap']
    .forEach(id => cm(id, 10, [], { priority: -10, diagnosis: 'structure' }))

  // Forge Core, Stage I cycle (tuned to ~80% of supply by tools/balance.py): 40 s x 15 cycles = 10 min, 6 Forged Stone + 1 Ferrous + 1 Cupric
  // + 1 fresh Crust Charge, 32 RPM. The Charge check runs first: a stale Charge becomes Dross and
  // the cycle doesn't start, so a chest stockpile can't pass the stage (decided 2026-12-09).
  // The streak logic lives in data/worldforge/function/forge/cycle_stage1.mcfunction.
  cm('forge_core', 800, [fn('check', 'wf_forge_gate_1'), fn('start', 'wf_forge_start'), Object.assign(suIn(32, 8), { scaling: false }),
    itemIn(WF('crust_charge'), 1, 'charge'), itemIn(WF('forged_stone'), 6), itemIn(WF('ferrous_lode'), 1),
    itemIn(WF('cupric_lode'), 1), command('/function worldforge:forge/cycle_stage1'), fn('end', 'wf_forge_gauge')], { priority: 1 })
  // Diagnosis: names what the Core is waiting for; steps aside as soon as the cycle could start.
  cm('forge_core', 1, [fn('start', 'wf_forge_diagnose')], { priority: 0, diagnosis: true })
})
