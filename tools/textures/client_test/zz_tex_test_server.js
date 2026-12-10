// TEST ONLY (texture thread): builds every multiblock unformed + formed, item frames, block and controller rows.
const X0 = 500
const TT_BlockPos = Java.loadClass('net.minecraft.core.BlockPos')
const SMALL = ['void_collector', 'flux_condenser', 'flux_turbine', 'strata_press', 'cultivation_planter', 'hydroponic_bed_wheat', 'condensation_tap']
function texLog(m) { console.info('[TEXTEST] ' + m) }
// withController=false: plain parts only (no controller, so the structure check can't form it: the "before" row)
// Single-block machines (Flux Condenser/Turbine since PR 14) have no shape: just place the machine in both rows.
function isMb(mid) { return !!global.WF_MULTIBLOCKS[mid] }
function buildMb(server, level, x, y, z, mid, withController) {
  if (!isMb(mid)) withController = true
  else for (let c of global.WF_MULTIBLOCKS[mid].cells)
    level.getBlock(x + c[0], y + c[1], z + c[2]).set(global.WF_MB_PARTS[c[3]].block)
  if (withController) server.runCommandSilent(`setblock ${x} ${y} ${z} custommachinery:custom_machine_block{machineID:"worldforge:${mid}"}`)
}
const WFTexTest = {
  setup(server) {
    try {
      let level = server.overworld()
      server.runCommandSilent('gamemode spectator WFTest')
      server.runCommandSilent('time set 6000')
      server.runCommandSilent(`fill ${X0 - 4} 99 498 ${X0 + 80} 99 530 worldforge:station_plating`)
      for (let row of [[505, false], [520, true]]) {
        SMALL.forEach((mid, i) => {
          let x = X0 + i * 9
          buildMb(server, level, x, 101, row[0], mid, row[1])
          if (row[1] && isMb(mid)) global.WFFormed.form(level, new TT_BlockPos(x, 101, row[0]), i == 2 ? 'east' : 'north', 'worldforge:' + mid)
        })
        buildMb(server, level, X0 + 70, 101, row[0] + 2, 'forge_core', row[1])
        if (row[1]) global.WFFormed.form(level, new TT_BlockPos(X0 + 70, 101, row[0] + 2), 'north', 'worldforge:forge_core')
      }
      // report formed states
      SMALL.concat(['forge_core']).forEach((mid, i) => {
        if (!isMb(mid)) return
        let x = mid == 'forge_core' ? X0 + 70 : X0 + i * 9, z = mid == 'forge_core' ? 522 : 520
        let n = 0
        for (let c of global.WF_MULTIBLOCKS[mid].cells) if (String(level.getBlock(x + c[0], 101 + c[1], z + c[2]).id).startsWith('worldforge:formed_')) n++
        texLog(`${mid}: ${n}/${global.WF_MULTIBLOCKS[mid].cells.length} formed`)
      })
      // item frames
      for (let x = X0 - 1; x <= X0 + 9; x++) for (let y = 99; y <= 105; y++) level.getBlock(x, y, 540).set('worldforge:station_plating')
      let items = Ingredient.of('@worldforge').itemIds.filter(id => !String(id).includes('bucket'))
      texLog('items: ' + items.length)
      items.forEach((id, i) => {
        let x = X0 + (i % 9), y = 104 - Math.floor(i / 9)
        server.runCommandSilent(`execute in minecraft:overworld run summon minecraft:item_frame ${x} ${y} 539 {Facing:2b,Fixed:1b,Item:{id:"${id}",count:1}}`)
      })
      // blocks row
      let blocks = ['station_plating', 'station_trim', 'dais_plating', 'bay_frame', 'station_light_off', 'station_light_on', 'barren_rock',
        'collector_vane', 'forged_stone', 'tower_section', 'brine_vent', 'seed_vault', 'return_anchor', 'shelf_rock', 'ash_drift',
        'scorched_rock', 'petrified_wood', 'petrified_leaves', 'forged_sea', 'forged_soil', 'forged_moss', 'forged_stone_deco', 'forged_log',
        'forged_leaves', 'forged_sand', 'machine_frame', 'flux_conduit', 'grow_lamp', 'forge_pylon', 'station_railing']
      blocks.forEach((b, i) => level.getBlock(X0 + (i % 15), 100 + Math.floor(i / 15), 560).set('worldforge:' + b))
      // controllers row
      let ms = ['void_collector', 'flux_condenser', 'flux_turbine', 'strata_press', 'cultivation_planter', 'station_planter', 'hydroponic_bed_wheat',
        'hydroponic_bed_carrot', 'hydroponic_bed_potato', 'condensation_tap', 'forge_core', 'atmospheric_condenser', 'charge_collector', 'charge_former',
        'cultivation_vat', 'deep_brine_well', 'fractional_tower', 'leaching_vat', 'lode_smelter', 'resonance_chamber', 'rift_anchor', 'rift_link_send',
        'rift_link_receive', 'specimen_vat', 'spore_culturer', 'spore_harvester', 'vapor_condenser']
      ms.forEach((m, i) => server.runCommandSilent(`setblock ${X0 + (i % 14)} ${100 + Math.floor(i / 14)} 575 custommachinery:custom_machine_block{machineID:"worldforge:${m}"}`))
      texLog('setup done')
    } catch (e) { texLog('setup error ' + e) }
  },
  view(server, k) {
    let v = [
      [X0 + 30, 112, 488, 0, 30], [X0 + 13.5, 106, 512, 0, 30], [X0 + 45, 106, 512, 0, 30], [X0 + 70, 108, 512, 0, 30],
      [X0 + 70, 103, 516, 0, 12], [X0 + 4, 102, 533, 0, 0], [X0 + 7, 102, 549, 0, 8], [X0 + 6.5, 101.5, 566, 0, 5],
      [X0 + 13.5, 106, 512, 0, 30]][k]
    if (k == 8) {
      let level = server.overworld()
      if (isMb('flux_turbine')) global.WFFormed.unform(level, new TT_BlockPos(X0 + 18, 101, 520), 'flux_turbine', null)
      global.WFFormed.unform(level, new TT_BlockPos(X0, 101, 520), 'void_collector', null)
      texLog('unform done')
    }
    server.runCommandSilent('gamemode spectator WFTest')
    let r = server.runCommandSilent(`tp WFTest ${v[0] + 0.5} ${v[1]} ${v[2]} ${v[3]} ${v[4]}`)
    texLog('view ' + k + ' tp=' + r)
  },
}

let ttT = -1
PlayerEvents.loggedIn(e => { ttT = 0; texLog('login') })
ServerEvents.tick(e => {
  if (ttT < 0) return
  ttT++
  let t = ttT
  try {
    if (t == 160) WFTexTest.setup(e.server)
    if (t >= 260 && (t - 260) % 120 == 0 && (t - 260) / 120 < 9) WFTexTest.view(e.server, (t - 260) / 120)
  } catch (err) { texLog('tick error at ' + t + ': ' + err) }
})
