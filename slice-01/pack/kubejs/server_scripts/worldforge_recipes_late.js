// World Forge — Stages II to V recipes. Spec: docs/stages-2-5.md, numbers checked by tools/balance.py.

ServerEvents.recipes(event => {
  const WF = id => 'worldforge:' + id
  const M = id => Item.of(`custommachinery:custom_machine_item[custommachinery:machine="worldforge:${id}"]`)
  const wfList = v => v === undefined ? [] : (Array.isArray(v) ? v : [v])
  const cm = (machine, time, requirements, extra) => event.custom(Object.assign(
    { type: 'custommachinery:custom_machine', machine: WF(machine), time: time,
      requirements: wfWithStructure(machine, requirements, (extra || {}).diagnosis) }, wfRecipeExtra(extra)))
  const itemIn = (id, n, slots, chance) => Object.assign({ type: 'custommachinery:item', mode: 'input', ingredient: { item: id, count: n || 1 }, slots: wfList(slots) }, chance === undefined ? {} : { chance: chance })
  const itemOut = (id, n, slots, chance) => ({ type: 'custommachinery:item', mode: 'output', ingredient: { item: id, count: n || 1 }, slots: wfList(slots), chance: chance === undefined ? 1 : chance })
  const fluidIn = (id, mb, tanks) => ({ type: 'custommachinery:fluid', mode: 'input', ingredient: { fluid: id, amount: mb }, tanks: wfList(tanks) })
  const fluidOut = (id, mb, tanks) => ({ type: 'custommachinery:fluid', mode: 'output', ingredient: { fluid: id, amount: mb }, tanks: wfList(tanks) })
  const suIn = (rpm, stress) => ({ type: 'custommachinery:contraption', mode: 'input', speed: rpm, stress: stress, scaling: true })
  const fn = (phase, id) => ({ type: 'custommachinery:function', phase: phase, id: id })
  const mold = () => ({ type: 'custommachinery:durability', mode: 'input', ingredient: { item: WF('charge_mold') }, amount: 1, slots: ['mold'] })

  // ---------------------------------------------------------------- removals (pillars)
  // Blaze burners need a blaze and netherrack, which don't exist: rebuilt from web parts below.
  ;['create:empty_blaze_burner', 'create:blaze_cake', 'create:blaze_cake_base'].forEach(id => event.remove({ output: id }))
  event.remove({ type: 'create:filling', output: 'create:blaze_cake' })

  // Forged Stone is the pack's stone: recipes that ask for cobblestone or stone by item id take it instead
  // (levers, pistons, observers, repeaters, Sophisticated Storage barrels...). Found by the reachability audit.
  event.replaceInput({ input: 'minecraft:cobblestone' }, 'minecraft:cobblestone', WF('forged_stone'))
  event.replaceInput({ input: 'minecraft:stone' }, 'minecraft:stone', WF('forged_stone'))

  // ---------------------------------------------------------------- machines (crafting)
  event.shaped(M('lode_smelter'), ['FFF', 'FKF', 'CBC'], { F: WF('forged_stone'), K: 'minecraft:furnace', C: WF('flux_coil'), B: 'minecraft:iron_block' })
  event.shaped(M('fractional_tower'), ['CPC', 'KTK', 'CPC'], { C: WF('flux_coil'), P: 'create:fluid_pipe', K: 'create:copper_casing', T: 'create:fluid_tank' })
  event.shaped(WF('tower_section'), ['SPS', 'P P', 'SPS'], { S: 'create:copper_sheet', P: 'create:fluid_pipe' })
  event.shaped(M('leaching_vat'), ['F F', 'FBF', 'KCK'], { F: WF('forged_stone'), B: 'create:basin', K: 'create:copper_casing', C: WF('flux_coil') })
  event.shaped(M('spore_culturer'), ['BWB', 'PKP', 'BCB'], { B: WF('biomass'), W: 'create:whisk', P: 'create:fluid_pipe', K: 'create:copper_casing', C: WF('flux_coil') })
  event.shaped(M('vapor_condenser'), ['ITI', 'PKP', 'ICI'], { I: 'minecraft:iron_ingot', T: 'create:fluid_tank', P: 'create:fluid_pipe', K: 'create:copper_casing', C: WF('flux_coil') })
  event.shaped(M('charge_former'), ['FMF', 'CKC', 'FBF'], { F: WF('forged_stone'), M: WF('charge_mold'), C: WF('flux_coil'), K: 'create:andesite_casing', B: 'minecraft:iron_block' })
  event.shaped(M('specimen_vat'), ['BAB', 'GKG', 'BCB'], { B: WF('biomass'), A: WF('spore_acid_bucket'), G: 'minecraft:glass', K: 'create:copper_casing', C: WF('flux_coil') })
  event.shaped(M('rift_anchor'), ['OPO', 'CKC', 'OIO'], { O: 'minecraft:obsidian', P: WF('pale_lode'), C: WF('flux_coil'), K: 'create:brass_casing', I: 'minecraft:iron_block' })
  event.shaped(M('rift_link_send'), ['ECE', 'OKO', 'ECE'], { E: 'create:electron_tube', C: WF('flux_coil'), O: 'minecraft:obsidian', K: 'create:brass_casing' })
  event.shapeless(M('rift_link_receive'), [M('rift_link_send')])
  event.shapeless(M('rift_link_send'), [M('rift_link_receive')])
  event.shaped(M('deep_brine_well'), ['PUP', 'PKP', 'PBP'], { P: 'create:fluid_pipe', U: 'create:mechanical_pump', K: 'create:copper_casing', B: WF('brine_bucket') })
  // Stage III
  event.shaped(M('atmospheric_condenser'), ['GBG', 'PKP', 'CTC'], { G: 'minecraft:glass', B: WF('breath_bucket'), P: 'create:propeller', K: 'create:brass_casing', C: WF('flux_coil'), T: 'create:fluid_tank' })
  event.shaped(M('charge_collector'), ['RRR', 'EKE', 'SSS'], { R: 'minecraft:lightning_rod', E: 'create:electron_tube', K: 'create:brass_casing', S: 'create:copper_sheet' })
  // Stage IV
  event.shaped(M('resonance_chamber'), ['GQG', 'EKE', 'GPG'], { G: 'minecraft:glass', Q: WF('storm_charge'), E: 'create:electron_tube', K: 'create:brass_casing', P: 'create:precision_mechanism' })
  event.shaped(M('cultivation_vat'), ['DAD', 'BKB', 'DTD'], { D: 'minecraft:dirt', A: WF('spore_acid_bucket'), B: WF('biomass'), K: 'create:brass_casing', T: 'create:fluid_tank' })
  event.shaped(M('spore_harvester'), ['SBS', 'EKE', 'SCS'], { S: 'create:iron_sheet', B: WF('biomass'), E: 'create:electron_tube', K: 'create:brass_casing', C: WF('flux_coil') })

  // ---------------------------------------------------------------- items (crafting)
  event.shapeless(WF('flux_ember'), ['minecraft:lava_bucket', WF('biofuel'), WF('biofuel'), WF('biofuel'), WF('biofuel'), WF('flux_coil')])
  event.shaped('create:empty_blaze_burner', ['S S', 'SFS', ' S '], { S: 'create:iron_sheet', F: WF('forged_stone') })
  event.shapeless('create:blaze_burner', ['create:empty_blaze_burner', WF('flux_ember')])
  event.shapeless('create:blaze_cake', [WF('storm_charge'), WF('biofuel'), WF('biofuel'), 'minecraft:sugar'])
  event.shaped(WF('culture_slide_ligneous'), ['MPM', 'LBL'], { M: WF('void_mote'), P: '#minecraft:planks', L: '#minecraft:logs', B: WF('biomass') })
  event.shaped(WF('culture_slide_saccharine'), ['MPM', 'CBC'], { M: WF('void_mote'), P: '#minecraft:planks', C: 'minecraft:carrot', B: WF('biomass') })
  event.shaped(WF('culture_slide_hide'), ['MPM', 'SBS'], { M: WF('void_mote'), P: '#minecraft:planks', S: 'minecraft:string', B: WF('biomass') })
  event.shaped(WF('condenser_fin'), ['SSS', 'BCB', 'SSS'], { S: 'create:iron_sheet', B: WF('breath_bucket'), C: WF('flux_coil') })
  const template = (id, x, core) => event.shaped(WF(id), ['XBX', 'BGB', 'XBX'], { X: x, B: WF('biomass'), G: core })
  template('specimen_arachnid', 'minecraft:string', 'minecraft:glass')
  template('specimen_bovine', 'minecraft:leather', 'minecraft:glass')
  template('specimen_gelatinous', 'minecraft:slime_ball', 'minecraft:glass')
  template('specimen_osseous', 'minecraft:bone_meal', WF('dormant_seed'))
  template('specimen_volatile', WF('cinder'), WF('dormant_seed'))
  template('specimen_rotting', WF('living_soil'), WF('dormant_seed'))
  // Collector Tuners: Mk II (Stage II, needs the Drowned Shelf), Mk III (Storm Charge), Mk IV (Resonant Crystal)
  event.shaped(WF('collector_tuner'), ['CDC', 'BEB', 'CDC'], { C: WF('flux_coil'), D: WF('deep_brine_bucket'), B: 'create:brass_ingot', E: 'create:electron_tube' })
  event.shaped(WF('collector_tuner_storm'), ['SBS', 'BTB', 'SBS'], { S: WF('storm_charge'), B: WF('breath_bucket'), T: WF('collector_tuner') })
  event.shaped(WF('collector_tuner_resonant'), ['RLR', 'LTL', 'RLR'], { R: WF('resonant_crystal'), L: WF('living_soil'), T: WF('collector_tuner_storm') })
  // Rift keys
  event.shaped(WF('rift_key'), ['MC', 'CI'], { M: WF('void_mote'), C: WF('flux_coil'), I: 'minecraft:iron_ingot' })
  event.shaped(WF('rift_key_shelf'), ['OPO', 'BKB', 'OPO'], { O: 'minecraft:obsidian', P: WF('pale_lode'), B: WF('brine_bucket'), K: WF('rift_key') })
  event.shaped(WF('rift_key_field'), ['GSG', 'BKB', 'GSG'], { G: 'minecraft:glass', S: WF('storm_charge'), B: WF('breath_bucket'), K: WF('rift_key') })
  event.shaped(WF('rift_key_grove'), ['RAR', 'DKD', 'RAR'], { R: WF('resonant_crystal'), A: WF('spore_acid_bucket'), D: 'minecraft:dirt', K: WF('rift_key') })
  // small conversions
  event.shapeless('2x minecraft:gunpowder', [WF('cinder'), WF('dross')])
  event.shapeless('4x minecraft:torch', [WF('biofuel'), 'minecraft:stick'])
  event.shapeless('3x minecraft:bone_meal', [WF('biomass'), WF('biomass')])

  // ---------------------------------------------------------------- Create processing
  event.custom({ type: 'create:mixing', ingredients: [{ item: WF('dross') },
    { type: 'neoforge:single', fluid: 'minecraft:water', amount: 250 }, { type: 'neoforge:single', fluid: WF('breath'), amount: 100 }],
    results: [{ id: 'minecraft:dirt' }] }) // Fertile Strata (decided by Marco 2026-12-09)
  event.custom({ type: 'create:mixing', ingredients: [{ item: 'minecraft:sand' }, { item: WF('dross') },
    { type: 'neoforge:single', fluid: 'minecraft:water', amount: 250 }], results: [{ id: 'minecraft:clay_ball', count: 2 }] })
  ;['zinc', 'gold'].forEach(m => event.custom({ type: 'create:splashing', ingredients: [{ item: `create:crushed_raw_${m}` }],
    results: [{ id: m == 'zinc' ? 'create:zinc_nugget' : 'minecraft:gold_nugget', count: 9 }] }))

  // ---------------------------------------------------------------- Custom Machinery: Stage II
  // Lode Smelter: ores -> ingots + Residual Heat; slag burn: Dross + Biofuel -> heat only.
  ;[['iron', 'minecraft:iron_ingot'], ['copper', 'minecraft:copper_ingot'], ['zinc', 'create:zinc_ingot'], ['gold', 'minecraft:gold_ingot']].forEach(([m, ingot]) =>
    cm('lode_smelter', 120, [suIn(64, 8), itemIn(`create:crushed_raw_${m}`, 2, 'ore'), itemIn(WF('biofuel'), 1, 'fuel'),
      itemOut(ingot, 2, 'out1'), fluidOut(WF('residual_heat'), 250, 'heat')], { priority: 2 }))
  cm('lode_smelter', 120, [suIn(64, 8), itemIn(WF('dross'), 1, 'ore'), itemIn(WF('biofuel'), 1, 'fuel'),
    fluidOut(WF('residual_heat'), 400, 'heat')], { priority: 1 })

  cm('fractional_tower', 100, [fn('start', 'wf_tower_start'), suIn(64, 16), fn('end', 'wf_tower_end')])

  const leach = (prio, time, ins, brine, acid, outs) => cm('leaching_vat', time, [suIn(32, 8)]
    .concat(ins.map((x, i) => itemIn(x[0], x[1], 'in' + (i + 1))))
    .concat([fluidIn(brine[0], brine[1], 'brine')]).concat(acid ? [fluidIn(WF('spore_acid'), acid, 'acid')] : [])
    .concat(outs.map((o, i) => itemOut(o[0], o[1], 'out' + (i + 1)))), { priority: prio })
  leach(5, 400, [[WF('ferrous_lode'), 1], [WF('resonant_crystal'), 1]], [WF('deep_brine'), 250], 100, [['minecraft:diamond', 1]])
  leach(4, 200, [[WF('ferrous_lode'), 1]], [WF('deep_brine'), 250], 50, [['create:crushed_raw_gold', 2], ['minecraft:redstone', 2]])
  leach(4, 200, [[WF('cupric_lode'), 1]], [WF('deep_brine'), 250], 0, [['create:crushed_raw_copper', 2], ['minecraft:quartz', 2], ['minecraft:lapis_lazuli', 1]])
  leach(3, 200, [[WF('ferrous_lode'), 1]], [WF('brine'), 250], 100, [['create:crushed_raw_iron', 1], ['create:crushed_raw_gold', 1], ['minecraft:redstone', 1]])
  leach(2, 200, [[WF('ferrous_lode'), 1]], [WF('brine'), 250], 0, [['create:crushed_raw_iron', 2], ['minecraft:redstone', 2]])
  leach(2, 200, [[WF('cupric_lode'), 1]], [WF('brine'), 250], 0, [['create:crushed_raw_copper', 2], ['minecraft:quartz', 1]])
  leach(2, 200, [[WF('pale_lode'), 1]], [WF('brine'), 250], 0, [['create:crushed_raw_zinc', 2]])
  leach(1, 100, [[WF('forged_stone'), 2]], [WF('brine'), 100], 0, [['minecraft:sand', 2]])

  // Pale Lode (zinc) in the Strata Press: Brine is the Flow input of the Crust line.
  cm('strata_press', 200, [suIn(64, 8), itemIn(WF('forged_stone'), 2), itemIn(WF('inert_matter'), 1),
    fluidIn(WF('brine'), 100, 'fluid'), itemOut(WF('pale_lode'), 1, 'out1')], { priority: 3 })

  cm('spore_culturer', 200, [suIn(32, 4), itemIn(WF('biomass'), 2, 'biomass'), fluidIn('minecraft:water', 250, 'water'),
    fluidOut(WF('spore_acid'), 100, 'acid')])
  cm('vapor_condenser', 100, [suIn(32, 4), fluidIn(WF('vapor'), 100, 'vapor'),
    fluidOut(WF('breath'), 50, 'breath'), fluidOut('minecraft:water', 50, 'water')])

  // Cultivation Planter: Stage I-II slides (wood from Stage I keeps early building sane).
  const slideUse = id => ({ type: 'custommachinery:durability', mode: 'input', ingredient: { item: WF(id) }, amount: 1, slots: ['slide'] })
  ;[['culture_slide_ligneous', 'minecraft:oak_log', 2], ['culture_slide_saccharine', 'minecraft:sugar_cane', 2], ['culture_slide_hide', 'minecraft:leather', 1]]
    .forEach(([slide, out, n]) => cm('cultivation_planter', 200, [suIn(32, 4), itemIn(WF('dross'), 1, 'dross'), itemIn(WF('biomass'), 1, 'biomass_in'),
      fluidIn('minecraft:water', 250, 'water'), slideUse(slide), itemOut(out, n, 'out1')], { priority: 2 }))

  // Charge Former: one Charge per stage, fresh 60 s (stamp in worldforge_stages.js).
  const former = (charge, items, fluids) => cm('charge_former', 100, [fn('start', 'wf_former_start_' + charge), suIn(64, 8), mold()]
    .concat(items.map((x, i) => itemIn(x[0], x[1], 'in' + (i + 1))))
    .concat(fluids.map((f, i) => fluidIn(f[0], f[1], 'f' + (i + 1)))).concat([fn('end', 'wf_former_end_' + charge)]))
  former('flow_charge', [[WF('forged_stone'), 1]], [['minecraft:water', 250], ['minecraft:lava', 100]])
  former('air_charge', [['minecraft:glass', 1], [WF('storm_charge'), 1]], [[WF('breath'), 200]])
  former('life_charge', [[WF('living_soil'), 1], [WF('biomass'), 2]], [[WF('spore_acid'), 200]])
  former('genesis_charge', [[WF('resonant_crystal'), 1], [WF('living_soil'), 1]], [['minecraft:lava', 100], [WF('breath'), 100]])

  // Fragment machines, Rift Links, Specimen Vat
  cm('deep_brine_well', 20, [fn('start', 'wf_well_start'), fn('end', 'wf_well_end')])
  cm('spore_harvester', 300, [fn('start', 'wf_harvest_start'), fn('end', 'wf_harvest_end')])
  cm('rift_link_send', 20, [fn('start', 'wf_rift_send_start'), fn('end', 'wf_rift_send_end')])
  cm('rift_link_receive', 20, [fn('start', 'wf_rift_recv_start'), fn('end', 'wf_rift_recv_end')])
  cm('specimen_vat', 600, [fn('start', 'wf_vat_start'), suIn(32, 8), itemIn(WF('biomass'), 4, 'biomass'),
    fluidIn(WF('spore_acid'), 100, 'acid'), fluidIn(WF('void_flux'), 200, 'flux'), fn('end', 'wf_vat_end')])
  const anchor = (k, items, fluids) => cm('rift_anchor', 200, [fn('check', 'wf_anchor_key_' + k), fn('start', 'wf_anchor_start_' + k)]
    .concat(items.map((x, i) => itemIn(x[0], x[1], 'in' + (i + 1))))
    .concat(fluids.map((f, i) => fluidIn(f[0], f[1], 'f' + (i + 1)))).concat([fn('end', 'wf_anchor_end_' + k)]))
  anchor('shelf', [[WF('pale_lode'), 8], [WF('forged_stone'), 16]], [['minecraft:water', 4000], ['minecraft:lava', 1000]])
  anchor('field', [['minecraft:glass', 16], [WF('storm_charge'), 4]], [[WF('breath'), 4000], [WF('vapor'), 2000]])
  anchor('grove', [[WF('resonant_crystal'), 4], ['minecraft:dirt', 16]], [[WF('spore_acid'), 4000], [WF('breath'), 2000]])

  // ---------------------------------------------------------------- Stage III / IV machines
  cm('atmospheric_condenser', 100, [fn('start', 'wf_atmo_start'), suIn(64, 16), fn('end', 'wf_atmo_end')])
  cm('charge_collector', 120, [fn('start', 'wf_storm_start'), fn('end', 'wf_storm_end')])
  cm('resonance_chamber', 200, [suIn(128, 16), itemIn('minecraft:quartz', 1), itemIn('minecraft:redstone', 2),
    itemIn(WF('storm_charge'), 1, 'storm'), fluidIn(WF('cold_vapor'), 100, 'cold'), itemOut(WF('resonant_crystal'), 1, 'out')])
  cm('cultivation_vat', 200, [suIn(64, 16), itemIn('minecraft:dirt', 1), itemIn(WF('biomass'), 2), itemIn(WF('grove_spore'), 1),
    fluidIn(WF('breath'), 100, 'breath'), fluidIn(WF('spore_acid'), 100, 'acid'), itemOut(WF('living_soil'), 2, 'out1')], { priority: 2 })
  cm('cultivation_vat', 200, [suIn(64, 16), itemIn(WF('living_soil'), 1, [], 0.25), fluidIn('minecraft:water', 250, 'water'),
    fluidIn(WF('breath'), 50, 'breath'), itemOut(WF('biomass'), 6, 'out1'), itemOut('minecraft:oak_log', 2, 'out2')], { priority: 1 })

  // ---------------------------------------------------------------- second routes (design doc s10, 2026-12-10)
  // Every Forge material gets a second route once its inputs exist (Stage III+), each with its own trade-off:
  // it skips the Flux-heavy main route but pulls a byproduct of another line or an outpost.
  // Forged Stone, "quenched": Magma set by Cold Vapor in a Mechanical Press over a Basin. No Dross comes back,
  // and it eats the Tower's magma and the Condenser's Cold Vapor instead of Inert Matter.
  event.custom({ type: 'create:compacting', ingredients: [{ type: 'neoforge:single', fluid: 'minecraft:lava', amount: 250 },
    { type: 'neoforge:single', fluid: WF('cold_vapor'), amount: 100 }], results: [{ id: WF('forged_stone'), count: 2 }] })
  // Lodes without Inert Matter (Strata Press; priority above the main routes so a press fed these uses them):
  // Ferrous from the Ashen Field's Cinder + Smelter heat; Cupric from the Shelf's Deep Brine; Pale etched by Spore Acid.
  cm('strata_press', 200, [suIn(64, 8), itemIn(WF('forged_stone'), 2), itemIn(WF('cinder'), 1),
    fluidIn(WF('residual_heat'), 100, 'fluid'), itemOut(WF('ferrous_lode'), 1, 'out1')], { priority: 5 })
  cm('strata_press', 200, [suIn(64, 8), itemIn(WF('forged_stone'), 2),
    fluidIn(WF('deep_brine'), 100, 'fluid'), itemOut(WF('cupric_lode'), 1, 'out1')], { priority: 5 })
  cm('strata_press', 200, [suIn(64, 8), itemIn(WF('forged_stone'), 2), itemIn(WF('dross'), 1),
    fluidIn(WF('spore_acid'), 100, 'fluid'), itemOut(WF('pale_lode'), 1, 'out1')], { priority: 5 })
  // Magma without the Tower: Forged Stone and Dross melted in a superheated Basin (blaze cake = Storm Charge).
  event.custom({ type: 'create:mixing', heat_requirement: 'superheated', ingredients: [{ item: WF('forged_stone') }, { item: WF('forged_stone') },
    { item: WF('dross') }], results: [{ id: 'minecraft:lava', amount: 250 }] })
  // Living Soil without a Grove Spore: half the yield, double the Breath and Acid (the station-only route).
  cm('cultivation_vat', 200, [suIn(64, 16), itemIn('minecraft:dirt', 1), itemIn(WF('biomass'), 4),
    fluidIn(WF('breath'), 200, 'breath'), fluidIn(WF('spore_acid'), 200, 'acid'), itemOut(WF('living_soil'), 1, 'out1')], { priority: 0 })
  // Resonant Crystal from the Shelf's lapis instead of redstone.
  cm('resonance_chamber', 200, [suIn(128, 16), itemIn('minecraft:quartz', 1), itemIn('minecraft:lapis_lazuli', 2),
    itemIn(WF('storm_charge'), 1, 'storm'), fluidIn(WF('cold_vapor'), 100, 'cold'), itemOut(WF('resonant_crystal'), 1, 'out')])

  // ---------------------------------------------------------------- Forge Core: Stages II-V and upkeep
  for (let s = 2; s <= 5; s++) {
    let d = WF_FORGE[s]
    cm('forge_core', 600, [fn('check', 'wf_forge_gate_' + s), fn('start', 'wf_forge_charge_' + s),
      Object.assign(suIn(d.rpm, 16), { scaling: false }), itemIn(d.charge, 1, 'charge')]
      .concat(d.items.map(x => itemIn(x[0], x[1])))
      .concat(d.fluids.map(f => fluidIn(f[1], f[2], f[0])))
      .concat([fn('end', 'wf_forge_cycle_' + s)]), { priority: s + 1 })
  }
  cm('forge_core', 600, [fn('check', 'wf_forge_gate_6'), Object.assign(suIn(64, 16), { scaling: false })]
    .concat(WF_UPKEEP.items.map(x => itemIn(x[0], x[1])))
    .concat(WF_UPKEEP.fluids.map(f => fluidIn(f[1], f[2], f[0])))
    .concat([fn('end', 'wf_upkeep_end')]), { priority: 7 })
})
