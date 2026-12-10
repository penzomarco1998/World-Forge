// World Forge — the factory you can watch (design doc s1, s8): every machine shows its cycle with a small,
// themed effect at the end of each cycle (particles, a few quiet sounds). Hooked into every working recipe by
// wfWithStructure() in worldforge_logic.js (function 'wf_fx_<machine>'). Purely visual, never gameplay.
//
// Effect: [particle, dx, dy, dz, spread, speed, count, sound?, volume, pitch]. dy is above the controller.
const WF_FX = {
  void_collector:        ['minecraft:portal', 0.5, 1.4, 0.5, 0.8, 0.6, 14],
  flux_condenser:        ['minecraft:reverse_portal', 0.5, 1.1, 0.5, 0.3, 0.02, 4],
  flux_turbine:          ['minecraft:soul_fire_flame', 0.5, 1.1, 0.5, 0.25, 0.01, 2],
  strata_press:          ['minecraft:poof', 0.5, 1.2, 0.5, 0.4, 0.02, 6, 'minecraft:block.deepslate.place', 0.35, 0.6],
  cultivation_planter:   ['minecraft:happy_villager', 0.5, 1.2, 0.5, 0.6, 0, 4],
  hydroponic_bed_wheat:  ['minecraft:happy_villager', 0.5, 1.2, 0.5, 0.8, 0, 3],
  hydroponic_bed_carrot: ['minecraft:happy_villager', 0.5, 1.2, 0.5, 0.8, 0, 3],
  hydroponic_bed_potato: ['minecraft:happy_villager', 0.5, 1.2, 0.5, 0.8, 0, 3],
  station_planter:       ['minecraft:happy_villager', 0.5, 1.5, 0.5, 1.0, 0, 4],
  condensation_tap:      ['minecraft:dripping_water', 0.5, 0.9, 0.5, 0.3, 0, 1],
  lode_smelter:          ['minecraft:flame', 0.5, 1.1, 0.5, 0.2, 0.01, 4, 'minecraft:block.blastfurnace.fire_crackle', 0.4, 1],
  leaching_vat:          ['minecraft:splash', 0.5, 1.1, 0.5, 0.3, 0, 10],
  spore_culturer:        ['minecraft:spore_blossom_air', 0.5, 1.2, 0.5, 0.6, 0, 8],
  vapor_condenser:       ['minecraft:cloud', 0.5, 1.2, 0.5, 0.3, 0.01, 3],
  atmospheric_condenser: ['minecraft:cloud', 0.5, 1.4, 0.5, 0.5, 0.03, 8],
  charge_former:         ['minecraft:electric_spark', 0.5, 1.1, 0.5, 0.4, 0.2, 10, 'minecraft:block.respawn_anchor.charge', 0.3, 1.4],
  charge_collector:      ['minecraft:electric_spark', 0.5, 1.6, 0.5, 0.3, 0.4, 16],
  resonance_chamber:     ['minecraft:end_rod', 0.5, 1.2, 0.5, 0.3, 0.02, 6, 'minecraft:block.amethyst_block.chime', 0.6, 1],
  cultivation_vat:       ['minecraft:happy_villager', 0.5, 1.2, 0.5, 0.6, 0, 6],
  specimen_vat:          ['minecraft:sculk_soul', 0.5, 1.3, 0.5, 0.3, 0.02, 6],
  rift_anchor:           ['minecraft:reverse_portal', 0.5, 1.2, 0.5, 0.6, 0.1, 40, 'minecraft:block.portal.trigger', 0.4, 1.4],
  rift_link_send:        ['minecraft:reverse_portal', 0.5, 1.1, 0.5, 0.3, 0.05, 6],
  rift_link_receive:     ['minecraft:portal', 0.5, 1.1, 0.5, 0.3, 0.5, 6],
  deep_brine_well:       ['minecraft:splash', 0.5, 1.1, 0.5, 0.2, 0, 4],
  spore_harvester:       ['minecraft:spore_blossom_air', 0.5, 1.2, 0.5, 0.4, 0, 4],
  forge_core:            ['minecraft:end_rod', 0.5, 1.6, 0.5, 0.6, 0.06, 30, 'minecraft:block.beacon.power_select', 0.7, 0.8]
}

function wfFx(ctx, id) {
  let fx = WF_FX[id]
  if (!fx) return
  let b = ctx.block, server = b.level.server, dim = String(b.dimension)
  let x = b.x + fx[1], y = b.y + fx[2], z = b.z + fx[3]
  let at = `execute in ${dim} positioned ${x} ${y} ${z} run `
  server.runCommandSilent(at + `particle ${fx[0]} ~ ~ ~ ${fx[4]} ${fx[4]} ${fx[4]} ${fx[5]} ${fx[6]}`)
  if (fx[7]) server.runCommandSilent(at + `playsound ${fx[7]} block @a[distance=..24] ~ ~ ~ ${fx[8]} ${fx[9]}`)
}
Object.keys(WF_FX).forEach(id => {
  let mid = id
  CustomMachineryEvents.recipeFunction('wf_fx_' + mid, ctx => { try { wfFx(ctx, mid) } catch (e) { } })
})
// Fractional Tower: steam out of the top of its stack, more with more sections; Cold Vapor makes it frost.
CustomMachineryEvents.recipeFunction('wf_fx_fractional_tower', ctx => {
  try {
    let b = ctx.block, n = Math.max(1, ctx.machine.data.getDouble('sections'))
    let at = `execute in ${b.dimension} positioned ${b.x + 0.5} ${b.y + n + 1.2} ${b.z + 0.5} run `
    b.level.server.runCommandSilent(at + `particle minecraft:campfire_cosy_smoke ~ ~ ~ 0.2 0.1 0.2 0.01 ${2 + n}`)
    b.level.server.runCommandSilent(at + `particle minecraft:cloud ~ ~ ~ 0.3 0.2 0.3 0.02 ${n}`)
  } catch (e) { }
})
