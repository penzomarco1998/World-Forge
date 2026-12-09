// TEST ONLY (GUI thread): places every World Forge controller in a row and walks the player past them.
// Paired with zz_gui_test_client.js, which opens each GUI and screenshots it. Never ship this file.
const GX = 600, GY = 100, GZ = 600, GS = 5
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
      server.runCommandSilent(`forceload add ${GX - 4} ${GZ - 8} ${GX + GT_MS.length * GS + 4} ${GZ + 4}`)
      server.runCommandSilent('gamemode creative @a')
      server.runCommandSilent(`tp @a ${GX} ${GY + 3} ${GZ - 4}`)
      server.runCommandSilent('effect give @a minecraft:slow_falling 600 1 true')
    }
    if (t == 100) {
      server.runCommandSilent('gamemode creative @a')
      server.runCommandSilent('time set 6000')
      // floor only where the player stands, so Collectors see open void
      server.runCommandSilent(`fill ${GX - 2} ${GY - 1} ${GZ - 6} ${GX + GT_MS.length * GS + 2} ${GY - 1} ${GZ - 3} worldforge:station_plating`)
      let level = server.overworld()
      GT_MS.forEach((m, i) => {
        let mb = global.WF_MULTIBLOCKS[m]  // build the multiblock, so the machine can run and form
        if (mb) for (let c of mb.cells) level.getBlock(GX + i * GS + c[0], GY + c[1], GZ + c[2]).set(global.WF_MB_PARTS[c[3]].block)
        server.runCommandSilent(`setblock ${GX + i * GS} ${GY} ${GZ} custommachinery:custom_machine_block{machineID:"worldforge:${m}"}`)
      })
      server.runCommandSilent('clear @a')
      gtLog('setup done, first controller: ' + server.overworld().getBlock(GX, GY, GZ).id)
    }
    // one machine every 160 ticks: tp in front, looking at it; the client opens + shoots when it sees the move
    if (t >= 320 && (t - 320) % 160 == 0) {
      let i = (t - 320) / 160
      if (i < GT_MS.length) {
        server.runCommandSilent(`tp @a ${GX + i * GS + 0.5} ${GY} ${GZ - 2.5} 0 22`)
        gtLog('view ' + i + ' ' + GT_MS[i])
      }
    }
  } catch (err) { gtLog('tick error at ' + t + ': ' + err) }
})
