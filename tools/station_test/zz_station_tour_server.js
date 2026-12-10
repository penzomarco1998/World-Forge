// TEST ONLY (station thread, never ship): flies the spectator WFTest through 9 views of the starting station.
// zz_station_tour_client.js takes a screenshot after each teleport. View 8 is at night with the station lights on.
// World coords come from the wf_core marker (2 above the deck at template (20, 1, 20)).
function stLog(m) { console.info('[STOUR] ' + m) }
function stO(server) {
  for (const e of server.overworld().getEntities()) if (e.type == 'minecraft:marker' && e.tags.contains('wf_core'))
    return [Math.floor(e.x) - 20, Math.floor(e.y) - 2, Math.floor(e.z) - 20]
  return [0, 64, 0]
}
// [x, y, z (deck-relative), yaw, pitch, label]
const ST_VIEWS = [
  [20.5, 2, 25.5, 180, 0, 'walkway toward the Core (spawn is z 31, logged at login)'],
  [20.5, 1, 26.5, 0, -5, 'Operator Quarters from the walkway'],
  [62, 28, 62, 135, 28, 'aerial from the south-east'],
  [-28, -8, 20.5, -90, -6, 'hull from the west, below the deck'],
  [20.5, 6, 37.5, 180, 12, 'Observation Deck'],
  [20.5, 1, 34.6, 0, 12, 'inside the quarters'],
  [20.5, 3, 30, 180, -10, 'Forge arch'],
  [36.5, 2, 13.5, -90, 12, 'Collector pad A gangway, Mote Bin'],
  [-30, -14, -30, -45, -18, 'night, lights on, from below'],
]
let stT = -1
PlayerEvents.loggedIn(e => {
  stT = 0
  let O = stO(e.server), p = e.player
  stLog('login at ' + Math.floor(p.x) + ',' + Math.floor(p.y) + ',' + Math.floor(p.z) + ' deck-relative ' + (Math.floor(p.x) - O[0]) + ',' + (Math.floor(p.y) - O[1]) + ',' + (Math.floor(p.z) - O[2]) + ' (expected 20,1,31)')
})
ServerEvents.tick(e => {
  if (stT < 0) return
  let t = ++stT, server = e.server
  try {
    if (t == 80) {
      let O = stO(server), p = server.getPlayerList().getPlayers()[0]
      if (p) stLog('spawned at ' + Math.floor(p.x) + ',' + Math.floor(p.y) + ',' + Math.floor(p.z) + ' deck-relative ' + (Math.floor(p.x) - O[0]) + ',' + (Math.floor(p.y) - O[1]) + ',' + (Math.floor(p.z) - O[2]) + ' (expected 20,1,31)')
    }
    if (t == 100) { server.runCommandSilent('gamemode spectator WFTest'); server.runCommandSilent('time set 6000'); server.runCommandSilent('gamerule doDaylightCycle false') }
    if (t >= 400 && (t - 400) % 140 == 0) {
      let k = (t - 400) / 140
      if (k >= ST_VIEWS.length) return
      if (k == 8) { server.runCommandSilent('time set 18000'); server.runCommandSilent('function worldforge:station/lights_on') }
      let v = ST_VIEWS[k], O = stO(server)
      let r = server.runCommandSilent(`tp WFTest ${O[0] + v[0]} ${O[1] + v[1]} ${O[2] + v[2]} ${v[3]} ${v[4]}`)
      stLog('view ' + k + ' ' + v[5] + ' tp=' + r)
    }
  } catch (err) { stLog('tick error at ' + t + ': ' + err) }
})
