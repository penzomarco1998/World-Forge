// TEST ONLY (platform thread): drives the Deck Layer test in a real client, paired with zz_deck_test_client.js.
// Builds a small deck far from the station, moves the survival player through 5 click spots, checks blocks and
// inventory after each click and logs [DECKTEST] PASS/FAIL lines. Never ship this file.
const DX = 700, DY = 100, DZ = 700
function dtLog(m) { console.info('[DECKTEST] ' + m) }
let dtT = -1, dtFails = 0
PlayerEvents.loggedIn(e => { dtT = 0; dtLog('login') })

function dtCount(level, id, x0, x1, z0, z1) {
  let n = 0
  for (let x = x0; x <= x1; x++) for (let z = z0; z <= z1; z++) if (level.getBlock(x, DY, z).id == id) n++
  return n
}
function dtInv(p, id) {
  let n = 0, inv = p.inventory
  for (let i = 0; i < inv.getContainerSize(); i++) { let s = inv.getItem(i); if (String(s.id) == id) n += s.count }
  return n
}
function dtCheck(name, got, want) {
  if (got == want) dtLog('PASS ' + name + ' = ' + got)
  else { dtFails++; dtLog('FAIL ' + name + ' = ' + got + ', expected ' + want) }
}
const PL = 'worldforge:station_plating', GR = 'worldforge:void_grating'
// [tp command args, setup commands, checks(level, player)]
const DT_STEPS = [
  [`${DX + 2.5} ${DY + 1} ${DZ + 1.5} -90 90`, ['clear @a', 'give @a worldforge:deck_layer', `give @a ${PL} 40`],
   (l, p) => { dtCheck('pier east (top face, look direction)', dtCount(l, PL, DX + 3, DX + 10, DZ, DZ + 2), 24); dtCheck('plating left', dtInv(p, PL), 16) }],
  [`${DX + 1.5} ${DY + 1} ${DZ + 0.5} 180 90`, [],
   (l, p) => { dtCheck('sneak pad north (16 of 25)', dtCount(l, PL, DX - 1, DX + 3, DZ - 5, DZ - 1), 16); dtCheck('plating left', dtInv(p, PL), 0) }],
  [`${DX + 0.5} ${DY + 1} ${DZ + 1.5} 90 90`, [`item replace entity @a weapon.offhand with ${GR} 8`],
   (l, p) => { dtCheck('grating pier west (8 of 24)', dtCount(l, GR, DX - 8, DX - 1, DZ, DZ + 2), 8); dtCheck('grating left', dtInv(p, GR), 0) }],
  [`${DX + 0.5} ${DY + 1} ${DZ + 1.2} 90 90`, [],
   (l, p) => { dtCheck('no material: nothing new', dtCount(l, GR, DX - 8, DX - 1, DZ, DZ + 2) + dtCount(l, PL, DX - 8, DX - 1, DZ, DZ + 2), 8) }],
  [`${DX + 20.5} ${DY + 1} ${DZ + 0.5} -90 54.7`, [`give @a ${PL} 20`],
   (l, p) => { dtCheck('side face pier west, lane stops at block', dtCount(l, PL, DX + 14, DX + 21, DZ - 1, DZ + 1), 18); dtCheck('plating left', dtInv(p, PL), 3) }],
]

ServerEvents.tick(e => {
  if (dtT < 0) return
  let t = ++dtT, server = e.server, level = server.overworld()
  try {
    if (t == 40) {
      server.runCommandSilent(`forceload add ${DX - 16} ${DZ - 16} ${DX + 32} ${DZ + 16}`)
      server.runCommandSilent('gamerule doImmediateRespawn true')
      server.runCommandSilent(`tp @a ${DX + 1.5} ${DY + 1} ${DZ + 1.5}`)
      server.runCommandSilent('effect give @a minecraft:slow_falling 900 1 true')
    }
    if (t == 100) {
      server.runCommandSilent('time set 6000')
      server.runCommandSilent(`fill ${DX} ${DY} ${DZ} ${DX + 2} ${DY} ${DZ + 2} ${PL}`)
      server.runCommandSilent(`setblock ${DX + 20} ${DY} ${DZ} ${PL}`) // stand block for the side-face click
      server.runCommandSilent(`setblock ${DX + 22} ${DY} ${DZ} ${PL}`) // clicked block (west face)
      server.runCommandSilent('gamemode survival @a')
      let rm = server.getRecipeManager(), RL = Java.loadClass('net.minecraft.resources.ResourceLocation')
      ;['station_plating_hand', 'station_plating_pressing', 'void_grating', 'void_grating_back', 'deck_layer'].forEach(r =>
        dtCheck('recipe worldforge:' + r, rm.byKey(RL.parse('worldforge:' + r)).isPresent(), true))
      dtLog('setup done')
    }
    // one click spot every 160 ticks; the client clicks when it sees the move (step 1 sneaks)
    if (t >= 200 && (t - 200) % 160 == 0) {
      let i = (t - 200) / 160
      if (i < DT_STEPS.length) {
        DT_STEPS[i][1].forEach(c => server.runCommandSilent(c))
        server.runCommandSilent('tp @a ' + DT_STEPS[i][0])
        dtLog('step ' + i)
      } else if (i == DT_STEPS.length) {
        server.runCommandSilent(`tp @a ${DX + 4.5} ${DY + 14} ${DZ + 12.5} 180 50`)
        dtLog('overview')
      }
    }
    if (t >= 200 && (t - 200) % 160 == 130) {
      let i = (t - 200 - 130) / 160
      if (i < DT_STEPS.length) DT_STEPS[i][2](level, server.players[0])
      if (i == DT_STEPS.length - 1) {
        let p = server.players[0]
        dtCheck('deck laid total', server.persistentData.getInt('wf_deck_laid'), 65)
        dtCheck('quest stage wf_q_deck', p.stages.has('wf_q_deck'), true)
        dtLog('DONE fails=' + dtFails)
      }
    }
  } catch (err) { dtLog('tick error at ' + t + ': ' + err) }
})
