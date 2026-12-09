// TEST ONLY (GUI thread): places every World Forge controller in a row and walks the player past them.
// Paired with zz_gui_test_client.js, which opens each GUI and screenshots it. Never ship this file.
const GX = 600, GY = 100, GZ = 600
const GT_MS = ['void_collector', 'flux_condenser', 'flux_turbine', 'strata_press', 'cultivation_planter', 'station_planter',
  'hydroponic_bed_wheat', 'hydroponic_bed_carrot', 'hydroponic_bed_potato', 'condensation_tap', 'forge_core',
  'atmospheric_condenser', 'charge_collector', 'charge_former', 'cultivation_vat', 'deep_brine_well', 'fractional_tower',
  'leaching_vat', 'lode_smelter', 'resonance_chamber', 'rift_anchor', 'rift_link_send', 'rift_link_receive', 'specimen_vat',
  'spore_culturer', 'spore_harvester', 'vapor_condenser']
function gtLog(m) { console.info('[GUITEST] ' + m) }
let gtT = -1
PlayerEvents.loggedIn(e => { gtT = 0; gtLog('login') })
ServerEvents.tick(e => {
  if (gtT < 0) return
  let t = ++gtT, server = e.server
  try {
    if (t == 40) { // far chunks must be loaded or fill/setblock silently do nothing
      server.runCommandSilent(`forceload add ${GX - 4} ${GZ - 6} ${GX + GT_MS.length * 3 + 4} ${GZ + 4}`)
      server.runCommandSilent('gamemode creative @a')
      server.runCommandSilent(`tp @a ${GX} ${GY + 3} ${GZ - 2}`)
      server.runCommandSilent('effect give @a minecraft:slow_falling 600 1 true')
    }
    if (t == 100) {
      server.runCommandSilent('gamemode creative @a')
      server.runCommandSilent('time set 6000')
      server.runCommandSilent(`fill ${GX - 2} ${GY - 1} ${GZ - 4} ${GX + GT_MS.length * 3 + 2} ${GY - 1} ${GZ + 2} worldforge:station_plating`)
      GT_MS.forEach((m, i) => server.runCommandSilent(`setblock ${GX + i * 3} ${GY} ${GZ} custommachinery:custom_machine_block{machineID:"worldforge:${m}"}`))
      server.runCommandSilent('clear @a')
      gtLog('setup done, first controller: ' + server.overworld().getBlock(GX, GY, GZ).id)
    }
    // one machine every 160 ticks: tp in front, looking at it; the client opens + shoots when it sees the move
    if (t >= 320 && (t - 320) % 160 == 0) {
      let i = (t - 320) / 160
      if (i < GT_MS.length) {
        server.runCommandSilent(`tp @a ${GX + i * 3 + 0.5} ${GY} ${GZ - 1.6} 0 40`)
        gtLog('view ' + i + ' ' + GT_MS[i])
      }
    }
  } catch (err) { gtLog('tick error at ' + t + ': ' + err) }
})
