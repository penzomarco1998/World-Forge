// World Forge — Stages II-V world side: stage visuals, Genesis and growth, World Fragments,
// Rift Anchor travel, Rift Links. Spec: docs/stages-2-5.md. Uses wfFindCore/wfNoise from worldforge_world.js.
//
// Terrain rules (design doc s7): only into air or onto our own decorative blocks, below the station
// build plane, outside the reserved radius, blocks drop nothing.

const WFW = { PER_TICK: 1500, RESERVED: 36, GENESIS_INNER: 52, GENESIS_OUTER: 160, GROW_STEP: 16, GROW_MAX: 400 }

ServerEvents.loaded(event => {
  const server = event.server
  if (server.persistentData.getBoolean('wf_init2')) return
  server.runCommandSilent('gamerule mobGriefing false') // crafted creepers must not eat the factory
  server.persistentData.putBoolean('wf_init2', true)
})

// ------------------------------------------------------------------ placement queue
// One shared queue so several visuals can run without stacking huge per-tick work.
let wfwQueue = [], wfwRunning = false
// list: array of [x, y, z, block, onlyReplace] or a generator function returning the next array (null = done).
function wfwPlace(server, level, list, doneMsg) {
  let gen = typeof list == 'function' ? list : null
  wfwQueue.push({ level: level, list: gen ? [] : list, gen: gen, i: 0, msg: doneMsg })
  if (!wfwRunning) { wfwRunning = true; server.scheduleInTicks(1, () => wfwStep(server)) }
}
function wfwStep(server) {
  let budget = WFW.PER_TICK, t0 = Date.now()
  while (budget > 0 && wfwQueue.length && Date.now() - t0 < 15) {
    let job = wfwQueue[0]
    if (job.i >= job.list.length && job.gen) {
      let next = job.gen()
      if (next) { job.list = next; job.i = 0; continue }
      job.gen = null
    }
    let end = Math.min(job.i + budget, job.list.length)
    budget -= end - job.i
    for (; job.i < end; job.i++) {
      let p = job.list[job.i]
      let b = job.level.getBlock(p[0], p[1], p[2])
      let id = String(b.id)
      if (id == 'minecraft:air' || (p[4] && p[4].indexOf(id) >= 0)) b.set(p[3])
    }
    if (job.i >= job.list.length && !job.gen) {
      wfwQueue.shift()
      if (job.msg) server.tell(Text.gold('[Station log] ' + job.msg))
    }
  }
  if (wfwQueue.length) server.scheduleInTicks(1, () => wfwStep(server))
  else wfwRunning = false
}

// Heightmap for the decorative world: gentle hills below the build plane.
function wfwHeight(dx, dz) {
  let a = Math.sin(dx * 0.045 + 1.3) * Math.cos(dz * 0.05 - 0.7)
  let b = Math.sin((dx + dz) * 0.021) * 0.8 + Math.cos((dx - dz) * 0.033) * 0.5
  return Math.round(4 * a + 3 * b) // about -9..+9
}
const WFW_DECO = ['worldforge:barren_rock', 'worldforge:forged_sea', 'worldforge:forged_soil', 'worldforge:forged_moss',
  'worldforge:forged_stone_deco', 'worldforge:forged_sand', 'worldforge:forged_log', 'worldforge:forged_leaves']

// Terrain in a ring band, produced one 1-block-wide annulus at a time (outward), so a big band never
// stalls the server: the generator hands the queue a few thousand blocks per call.
function wfwBand(core, inner, outer, opts) {
  let r = inner, top = core.y - 8
  return () => {
    if (r >= outer) return null
    let out = []
    for (let dx = -(r + 1); dx <= r + 1; dx++) {
      let lo2 = r * r - dx * dx, hi2 = (r + 1) * (r + 1) - dx * dx
      if (hi2 <= 0) continue
      let lo = lo2 > 0 ? Math.ceil(Math.sqrt(lo2)) : 0, hi = Math.sqrt(hi2)
      for (let az = lo; az < hi; az++) for (let sgn of (az == 0 ? [1] : [1, -1])) {
        let dz = az * sgn
        wfwColumn(out, core, dx, dz, Math.sqrt(dx * dx + dz * dz), inner, top, opts)
      }
    }
    r++
    return out
  }
}
function wfwColumn(out, core, dx, dz, r, inner, top, opts) {
  let h = Math.min(4, wfwHeight(dx, dz)) // hills stay at least 4 blocks below the deck
  let x = core.x + dx, z = core.z + dz
  let surface = top + h, sea = top - 2
  let edge = Math.min(1, (r - inner) / 6), n = wfNoise(dx, dz, 7)
  if (edge < 1 && n > edge) return // feather the inner edge
  let depth = opts.depth || 6
  for (let y = surface - depth; y <= surface; y++) {
    let blk = y == surface ? (surface <= sea + 1 ? 'worldforge:forged_sand' : opts.life ? 'worldforge:forged_moss' : 'worldforge:forged_stone_deco')
      : (y > surface - 3 && opts.life ? 'worldforge:forged_soil' : 'worldforge:forged_stone_deco')
    out.push([x, y, z, blk, WFW_DECO])
  }
  for (let y = surface + 1; y <= sea; y++) out.push([x, y, z, 'worldforge:forged_sea', null])
  if (opts.life && surface > sea + 1 && n < 0.012) wfwTree(out, x, surface + 1, z, r, core.y - 3)
}
// Trees vary: short broad ones, tall narrow ones and low bushes (picked by noise), so the grown world never
// reads as one stamped tree.
// maxY: the highest block a tree may use (one below the deck plane: terrain never rises into the build space).
function wfwTree(out, x, y, z, r, maxY) {
  let n = wfNoise(x, z, 77)
  if (maxY !== undefined && y + (n < 0.7 ? 5 : 8) > maxY) n = 0.2   // no room: a bush instead
  if (maxY !== undefined && y + 1 > maxY) return
  if (n < 0.25) { // bush
    for (let dx = -1; dx <= 1; dx++) for (let dz = -1; dz <= 1; dz++) if (Math.abs(dx) + Math.abs(dz) < 2 || n < 0.1)
      out.push([x + dx, y, z + dz, 'worldforge:forged_leaves', null, r])
    out.push([x, y + 1, z, 'worldforge:forged_leaves', null, r])
    return
  }
  let h = n < 0.7 ? 5 : 7, rad = n < 0.7 ? 2 : 1
  for (let i = 0; i < h; i++) out.push([x, y + i, z, 'worldforge:forged_log', null, r])
  for (let dx = -rad; dx <= rad; dx++) for (let dz = -rad; dz <= rad; dz++) for (let dy = h - 2; dy <= h; dy++) {
    if (Math.abs(dx) + Math.abs(dz) + Math.max(0, dy - (h - 1)) * 2 > rad + 1) continue
    if (dx == 0 && dz == 0 && dy < h) continue
    out.push([x + dx, y + dy, z + dz, 'worldforge:forged_leaves', null, r])
  }
  if (rad == 1) out.push([x, y + h + 1, z, 'worldforge:forged_leaves', null, r])
}

// A few harmless animals (no loot, persistent) on fresh ground between two radii.
function wfwAnimals(server, core, inner, outer, n, delay) {
  for (let i = 0; i < n; i++) {
    let a = (i + Math.random()) / n * Math.PI * 2, r = inner + Math.random() * (outer - inner)
    let x = Math.round(core.x + Math.cos(a) * r), z = Math.round(core.z + Math.sin(a) * r)
    let kind = ['minecraft:sheep', 'minecraft:cow', 'minecraft:rabbit', 'minecraft:fox', 'minecraft:chicken', 'minecraft:horse'][i % 6]
    let y = core.y - 8 + Math.min(4, wfwHeight(x - core.x, z - core.z)) + 2
    server.scheduleInTicks(delay + i * 20, () => server.runCommandSilent(
      `execute in minecraft:overworld run summon ${kind} ${x} ${y} ${z} {DeathLootTable:"minecraft:empty",PersistenceRequired:1b,Tags:["wf_genesis_life"]}`))
  }
}

// ------------------------------------------------------------------ stage visuals
function wfVisualSeas(server) {
  let core = wfFindCore(server); if (!core) return
  let list = [], top = core.y - 8
  for (let dx = -52; dx <= 52; dx++) for (let dz = -52; dz <= 52; dz++) {
    let r = Math.sqrt(dx * dx + dz * dz)
    if (r < WFW.RESERVED || r > 52) continue
    if (wfNoise(dx, dz, 21) < 0.55 && wfwHeight(dx, dz) < 1) {
      // carve a basin into the Stage I rock and fill it
      list.push([core.x + dx, top, core.z + dz, 'worldforge:forged_sea', ['worldforge:barren_rock'], r])
      list.push([core.x + dx, top - 1, core.z + dz, 'worldforge:forged_sea', ['worldforge:barren_rock'], r])
    }
  }
  list.sort((a, b) => a[5] - b[5])
  wfwPlace(server, core.level, list, 'Seas fill the basins in the rock.')
}

function wfVisualSky(server) {
  ;['doDaylightCycle true', 'doWeatherCycle true'].forEach(r => server.runCommandSilent('gamerule ' + r))
  server.runCommandSilent('time set 0')
  server.runCommandSilent('weather rain 2400')
  server.tell(Text.gold('[Station log] The sky opens. For the first time since launch: morning.'))
}

function wfVisualLife(server) {
  let core = wfFindCore(server); if (!core) return
  let list = [], top = core.y - 8
  for (let dx = -52; dx <= 52; dx++) for (let dz = -52; dz <= 52; dz++) {
    let r = Math.sqrt(dx * dx + dz * dz)
    if (r < WFW.RESERVED || r > 52) continue
    let x = core.x + dx, z = core.z + dz
    list.push([x, top, z, wfNoise(dx, dz, 31) < 0.7 ? 'worldforge:forged_moss' : 'worldforge:forged_soil', ['worldforge:barren_rock'], r])
    if (wfNoise(dx, dz, 41) < 0.01) wfwTree(list, x, top + 1, z, r, core.y - 3)
  }
  list.sort((a, b) => a[5] - b[5])
  wfwPlace(server, core.level, list, 'Moss and young trees spread over the rock.')
}

function wfGenesis(server) {
  let core = wfFindCore(server); if (!core) return
  server.runCommandSilent('execute as @a at @s run playsound minecraft:music.credits music @s ~ ~ ~ 1 1')
  server.runCommandSilent('title @a times 20 100 40')
  server.runCommandSilent('title @a title {"text":"Genesis","color":"gold"}')
  server.runCommandSilent('title @a subtitle {"text":"The Forge holds. A world forms.","color":"yellow"}')
  server.runCommandSilent(`execute in minecraft:overworld run summon lightning_bolt ${core.x} ${core.y + 2} ${core.z}`)
  server.runCommandSilent('time set 1000')
  server.runCommandSilent('weather clear 12000')
  server.persistentData.putInt('wf_world_r', WFW.GENESIS_OUTER)
  wfwPlace(server, core.level, wfwBand(core, WFW.GENESIS_INNER, WFW.GENESIS_OUTER, { life: true, depth: 8 }),
    'Look around.')
  server.runCommandSilent('worldforge stage wf_genesis')
  // a few harmless animals, with no loot, so the new world has life in it
  wfwAnimals(server, core, 60, 140, 18, 900)
}

function wfGrowRing(server) {
  let core = wfFindCore(server); if (!core) return
  let r = server.persistentData.getInt('wf_world_r') || WFW.GENESIS_OUTER
  if (r >= WFW.GROW_MAX) return
  let next = Math.min(WFW.GROW_MAX, r + WFW.GROW_STEP)
  server.persistentData.putInt('wf_world_r', next)
  wfwPlace(server, core.level, wfwBand(core, r, next, { life: true, depth: 8 }), `The world grows to ${next} blocks.`)
  wfwAnimals(server, core, r, next, 4, 600)
}

// Core ambience after Genesis: lit while upkeep runs, dim when supply stalls (nothing reverts).
function wfCoreAmbience(server, t) {
  if (server.persistentData.getInt('wf_stage') < 5) return
  let core = wfFindCore(server); if (!core) return
  let alive = t - server.persistentData.getLong('wf_upkeep_t') < 900
  if (alive) {
    server.runCommandSilent(`execute in minecraft:overworld run particle minecraft:end_rod ${core.x + 0.5} ${core.y + 1.5} ${core.z + 0.5} 0.6 1.5 0.6 0.02 40`)
    server.runCommandSilent(`execute in minecraft:overworld run particle minecraft:glow ${core.x + 0.5} ${core.y + 3} ${core.z + 0.5} 8 3 8 0 30`)
  } else {
    server.runCommandSilent(`execute in minecraft:overworld run particle minecraft:smoke ${core.x + 0.5} ${core.y + 1.2} ${core.z + 0.5} 0.3 0.3 0.3 0.01 6`)
  }
}

// ------------------------------------------------------------------ World Fragments
const WF_FRAGMENTS = {
  shelf: { dim: 'worldforge:drowned_shelf', key: 'worldforge:rift_key_shelf', name: 'the Drowned Shelf', stage: 1 },
  field: { dim: 'worldforge:ashen_field', key: 'worldforge:rift_key_field', name: 'the Ashen Field', stage: 2 },
  grove: { dim: 'worldforge:hollow_grove', key: 'worldforge:rift_key_grove', name: 'the Hollow Grove', stage: 3 }
}
const wfFragByKey = id => { for (let k of Object.keys(WF_FRAGMENTS)) if (WF_FRAGMENTS[k].key == id) return k; return null }
const wfFragOpen = (server, k) => server.persistentData.getBoolean('wf_frag_' + k)

// Lore: the failed operators' logs (design doc s6.3), one entry per Operator Terminal in each fragment's ruin.
// Station numbers match the quest book (the player runs Station 12).
const WF_LORE = {
  shelf: [
    ['Station 7, operator log. Day 9.', 'Tower is up. Six sections, all fractions flowing. Water, brine, vapor, magma.',
      'We drain the water and the magma. The rest goes to holding tanks for now. We will build the rest of the web later.'],
    ['Station 7, operator log. Day 140.', 'Holding tanks full. We vent vapor over the side. The void will not take it.',
      'It hangs around the deck like fog. The brine has started eating the plating.'],
    ['Station 7, operator log. Day 212.', 'Nothing takes the vapor. The pressure keeps rising and we have no Air line to vent it.',
      'I have opened every valve I have. The sea is coming up through the deck.',
      'If you are reading this: a line nobody drains is not a line. It is a flood.']],
  field: [
    ['Station 9, operator log. Day 31.', 'More charge than we could ever use. The storm never stops here.',
      'We put collectors on every surface. Forty of them. The Core hums all night.'],
    ['Station 9, operator log. Day 288.', 'We built Air first, then Air again. No soil, no spores, nothing living.',
      'The engineers say the charge needs something to hold it. Something that grows. We have rock and lightning.'],
    ['Station 9, operator log. Day 340.', 'The Core ignited for nine seconds and went dark. Energy with nothing to anchor it just burns.',
      'The ash is everything we built. Build something that lives before you build something that strikes.']],
  grove: [
    ['Station 11, operator log. Day 60.', 'The vault is full of seeds. We planted all of them at once.',
      'The trees took in a week. The Core loved it: Life at three times the rate we asked for.'],
    ['Station 11, operator log. Day 300.', 'Roots in every seam. The Crust line was never more than two presses.',
      'We kept feeding the forest and starving the rock. The deck has started to sink.'],
    ['Station 11, operator log. Day 515.', 'The forest grew faster than the ground could hold it. Now it is stone, standing.',
      'Every line has to keep up with every other line. That is the whole secret of the Forge.',
      'Station 12, if they send one: build them all together.']]
}
// Terminal positions in each ruin (index = log entry). Kept in sync with wfRuin().
const WF_TERMINALS = {
  shelf: [[-8, 61, -3], [3, 61, 12], [-11, 61, 3]],
  field: [[7, 61, -4], [14, 61, 5], [-9, 61, 12]],
  grove: [[-7, 60, 1], [5, 61, -10], [11, 61, 3]]
}

// On arrival: a short signal pointing at the ruin; the logs themselves are read at the terminals.
function wfTellLore(server, player, k) {
  if (player.persistentData.getBoolean('wf_lore_' + k)) return
  player.persistentData.putBoolean('wf_lore_' + k, true)
  server.scheduleInTicks(40, () => player.tell(Text.of(`[Signal] ${WF_FRAGMENTS[k].name}: a dead station. Three operator terminals still answer.`).color(0xAA88FF)))
}
function wfReadTerminal(server, player, k, i) {
  let log = WF_LORE[k][i]
  log.forEach((line, n) => server.scheduleInTicks(n * 40, () =>
    player.tell(Text.of(n == 0 ? '[Recovered log ' + (i + 1) + '/3] ' + line : '  ' + line).color(n == 0 ? 0xAA88FF : 0xC8C8D8))))
  server.runCommandSilent(`execute as ${player.username} at @s run playsound minecraft:block.beacon.activate block @s ~ ~ ~ 0.4 1.6`)
  let read = player.persistentData.getString('wf_logs_' + k) || ''
  if (read.indexOf(String(i)) < 0) read += String(i)
  player.persistentData.putString('wf_logs_' + k, read)
  if (read.length >= 3) wfQuestFlag(server, 'wf_q_logs_' + k)
}
BlockEvents.rightClicked('worldforge:operator_terminal', event => {
  let { block, player, server } = event
  if (!player || String(event.hand) != 'MAIN_HAND') return
  let dim = String(block.dimension), k = null
  for (let f of Object.keys(WF_FRAGMENTS)) if (WF_FRAGMENTS[f].dim == dim) k = f
  if (!k) return
  let i = WF_TERMINALS[k].findIndex(t => t[0] == block.x && t[1] == block.y && t[2] == block.z)
  if (i < 0) i = 0
  wfReadTerminal(server, player, k, i)
  event.cancel()
})

// The ruin of each failed Forge: what stalled is what you see (design doc s6.3, environmental storytelling).
// Blocks are no-drop set dressing, so a ruin is never a mine. set(x, y, z, block) overwrites the disc.
function wfRuin(k, set) {
  let deck = (x0, x1, z0, z1, y, holes, seed) => {
    for (let x = x0; x <= x1; x++) for (let z = z0; z <= z1; z++) {
      let n = wfNoise(x, z, seed)
      if (n < holes) continue
      set(x, y, z, n > 0.93 ? 'worldforge:derelict_casing' : 'worldforge:derelict_plating')
    }
  }
  let post = (x, y, z, h, top) => { for (let i = 0; i < h; i++) set(x, y + i, z, 'worldforge:derelict_casing'); if (top) set(x, y + h, z, top) }
  if (k == 'shelf') {
    // Station 7: a flooded deck, its Fractional Tower toppled across the shelf, sea welling through the plating.
    deck(-13, -6, -5, 5, 60, 0.12, 11)
    for (let x = -12; x <= -7; x++) for (let z = -4; z <= 4; z++) if (wfNoise(x, z, 12) < 0.3) set(x, 60, z, 'worldforge:forged_sea')
    set(-10, 61, 0, 'worldforge:derelict_core')
    post(-6, 61, 9, 3, null)                                     // the tower's stump
    for (let x = -5; x <= 5; x++) if (x != -1 && x != 3) set(x, 61, 10, 'worldforge:derelict_casing') // the fallen tower
    for (let x = -4; x <= 4; x += 4) set(x, 62, 10, 'worldforge:derelict_casing')
    set(6, 61, 9, 'worldforge:derelict_casing'); set(7, 61, 8, 'worldforge:derelict_plating')
    ;[[-12, -5], [-6, -5], [-13, 5]].forEach(c => post(c[0], 61, c[1], 2, null)) // holding tanks, burst
  } else if (k == 'field') {
    // Station 9: forty collectors and nothing living. A scorched deck, the Core ringed by dead conductor posts.
    deck(4, 16, -6, 6, 60, 0.1, 21)
    for (let x = 4; x <= 16; x++) for (let z = -6; z <= 6; z++) if (wfNoise(x, z, 22) < 0.18) set(x, 61, z, 'worldforge:ash_drift')
    set(10, 61, 0, 'worldforge:derelict_core')
    ;[[8, -2], [12, -2], [8, 2], [12, 2]].forEach(c => post(c[0], 61, c[1], 3, 'worldforge:scorched_rock'))
    for (let i = 0; i < 12; i++) { // the collector array, spread over the field
      let a = i / 12 * Math.PI * 2 + 0.3, x = Math.round(Math.cos(a) * 9 - 2), z = Math.round(Math.sin(a) * 11)
      if (x > 2 && Math.abs(z) < 8) continue
      post(x, 61, z, 1 + (i % 2), null)
    }
  } else {
    // Station 11: the deck sank under its own forest. Planters still hold stone trees; the Core is half buried.
    deck(-13, -6, -7, 3, 59, 0.15, 31)
    for (let x = -13; x <= -6; x++) for (let z = -7; z <= 3; z++) set(x, 60, z, 'minecraft:air')
    ;[[-12, -6], [-12, -2], [-8, -6]].forEach(c => { set(c[0], 60, c[1], 'worldforge:derelict_casing'); set(c[0], 61, c[1], 'worldforge:petrified_leaves') })
    set(-10, 60, -3, 'worldforge:derelict_core')
    for (let y = 60; y < 66; y++) set(-10, y, 1, 'worldforge:petrified_wood') // grown through the deck
    for (let dx = -2; dx <= 2; dx++) for (let dz = -2; dz <= 2; dz++) for (let dy = 64; dy <= 67; dy++)
      if (Math.abs(dx) + Math.abs(dz) <= 3 - (dy == 67 ? 1 : 0) && !(dx == 0 && dz == 0 && dy < 66)) set(-10 + dx, dy, 1 + dz, 'worldforge:petrified_leaves')
  }
  WF_TERMINALS[k].forEach(t => set(t[0], t[1], t[2], 'worldforge:operator_terminal'))
}

function wfBuildFragment(server, k) {
  let f = WF_FRAGMENTS[k], level = server.getLevel(f.dim)
  if (!level) { server.tell(Text.red('[World Forge] Fragment dimension missing: ' + f.dim)); return }
  let cells = {}, set = (x, y, z, b) => { cells[x + ',' + y + ',' + z] = [x, y, z, b, null] } // last write wins
  server.runCommandSilent(`execute in ${f.dim} run forceload add -24 -24 24 24`)
  let R = k == 'field' ? 20 : 15
  for (let x = -R; x <= R; x++) for (let z = -R; z <= R; z++) {
    let d = Math.sqrt(x * x + z * z)
    if (d > R + wfNoise(x, z, 3) * 2) continue
    let n = wfNoise(x, z, 5)
    let base = k == 'shelf' ? 'worldforge:shelf_rock' : k == 'field' ? (n < 0.35 ? 'worldforge:ash_drift' : 'worldforge:scorched_rock') : 'worldforge:petrified_wood'
    let depth = Math.round(3 + (1 - d / R) * 5)
    for (let y = 60 - depth; y <= 60; y++) set(x, y, z, base)
    if (k == 'shelf' && n < 0.18 && d > 4) set(x, 60, z, 'worldforge:forged_sea')
    if (k == 'grove' && n < 0.25) set(x, 60, z, 'worldforge:forged_moss')
  }
  wfRuin(k, set)
  // resource spots (after the ruin, so a ruin never covers one)
  let spots = { shelf: [[6, 6], [-6, 6], [6, -6], [-6, -6]], field: [], grove: [[5, 0], [-5, 0], [0, 5], [0, -5], [8, 8], [-8, -8]] }[k]
  spots.forEach(s => { set(s[0], 60, s[1], k == 'shelf' ? 'worldforge:brine_vent' : 'worldforge:seed_vault'); set(s[0], 61, s[1], 'minecraft:air') })
  if (k == 'grove') [[10, -3], [3, 10], [-3, -10], [11, 9]].forEach(t => {
    for (let y = 61; y < 67; y++) set(t[0], y, t[1], 'worldforge:petrified_wood')
    for (let dx = -2; dx <= 2; dx++) for (let dz = -2; dz <= 2; dz++) for (let dy = 65; dy <= 68; dy++)
      if (Math.abs(dx) + Math.abs(dz) <= 3 - (dy == 68 ? 1 : 0)) set(t[0] + dx, dy, t[1] + dz, 'worldforge:petrified_leaves')
  })
  if (k == 'field') for (let i = 0; i < 8; i++) {
    let a = i / 8 * Math.PI * 2, x = Math.round(Math.cos(a) * 14), z = Math.round(Math.sin(a) * 14)
    if (x > 2 && Math.abs(z) < 8) continue // the ruin deck
    for (let y = 61; y < 65 + (i % 3); y++) set(x, y, z, 'worldforge:scorched_rock')
  }
  set(0, 61, 0, 'worldforge:return_anchor')
  for (let y = 61; y <= 63; y++) for (let dx = -1; dx <= 1; dx++) for (let dz = 1; dz <= 3; dz++) if (y > 61 || dx || dz != 0) set(dx, y, dz, 'minecraft:air') // arrival spot clear
  wfwPlace(server, level, Object.keys(cells).map(c => cells[c]), null)
  // the outpost's own machines chunk-load themselves (chunkload component); the build area only while placing
  server.scheduleInTicks(400, () => server.runCommandSilent(`execute in ${f.dim} run forceload remove -24 -24 24 24`))
}

// Rift Anchor opening recipe (one per fragment, in worldforge_recipes_late.js).
for (let k of Object.keys(WF_FRAGMENTS)) {
  let kk = k
  CustomMachineryEvents.recipeFunction('wf_anchor_start_' + kk, ctx => {
    let f = WF_FRAGMENTS[kk], server = ctx.block.level.server
    if (String(ctx.machine.getItemStored('key').id) != f.key) return ctx.error(Text.of('key'))
    if (wfFragOpen(server, kk)) return ctx.error(Text.of(`${f.name} is open: sneak + use the Anchor with its key inside to step through`))
    if (wfStage(ctx) < f.stage) return ctx.error(Text.of(`The Forge can't hold ${f.name} yet (finish Forge Stage ${['I', 'II', 'III'][f.stage - 1]})`))
  })
  CustomMachineryEvents.recipeFunction('wf_anchor_end_' + kk, ctx => {
    let server = ctx.block.level.server
    server.persistentData.putBoolean('wf_frag_' + kk, true)
    server.persistentData.putString('wf_anchor_pos', `${ctx.block.x},${ctx.block.y},${ctx.block.z}`)
    wfBuildFragment(server, kk)
    server.runCommandSilent('worldforge stage wf_frag_' + kk)
    server.tell(Text.of(`[Station log] A rift to ${WF_FRAGMENTS[kk].name} holds open.`).color(0xAA88FF))
  })
}

// Travel: sneak + use the Rift Anchor (key inside, fragment open); use a Return Anchor to come home.
// wfRiftTravel returns the status text shown to the player (null = travelled).
function wfRiftTravel(server, player, block) {
  let id = String(block.id)
  if (id == 'worldforge:return_anchor') {
    let p = (server.persistentData.getString('wf_anchor_pos') || '').split(',')
    let pos
    if (p.length == 3) pos = `${Number(p[0]) + 0.5} ${Number(p[1]) + 1} ${Number(p[2]) + 0.5}`
    else { let s = server.overworld().sharedSpawnPos; pos = `${s.x} ${s.y} ${s.z}` }
    server.runCommandSilent(`execute in minecraft:overworld run tp ${player.username} ${pos}`)
    return null
  }
  let m = CustomMachine.of(block)
  if (!m || String(m.getId()) != 'worldforge:rift_anchor') return 'skip'
  let k = wfFragByKey(String(m.getItemStored('key').id))
  if (!k) return 'Put an Attuned Rift Key in the Anchor'
  if (!wfFragOpen(server, k)) return `${WF_FRAGMENTS[k].name} is not open yet`
  server.persistentData.putString('wf_anchor_pos', `${block.x},${block.y},${block.z}`)
  server.runCommandSilent(`execute in ${WF_FRAGMENTS[k].dim} run tp ${player.username} 0.5 61 2.5`)
  wfTellLore(server, player, k)
  return null
}
BlockEvents.rightClicked(event => {
  let { block, player, server } = event
  if (!player || String(event.hand) != 'MAIN_HAND') return
  let id = String(block.id)
  if (id != 'worldforge:return_anchor' && !(id == 'custommachinery:custom_machine_block' && player.isShiftKeyDown())) return
  let msg = wfRiftTravel(server, player, block)
  if (msg == 'skip') return
  if (msg) player.setStatusMessage(Text.of(msg).color(0xAA88FF))
  event.cancel()
})

// Ashen Field: an endless storm (fragments share the overworld's weather, so it is scripted).
function wfFragmentWeather(server) {
  if (!wfFragOpen(server, 'field')) return
  let level = server.getLevel(WF_FRAGMENTS.field.dim)
  if (!level || level.players.isEmpty()) return
  for (let i = 0; i < 3; i++) {
    let x = Math.round((Math.random() - 0.5) * 60), z = Math.round((Math.random() - 0.5) * 60)
    if (Math.abs(x) < 22 && Math.abs(z) < 22) continue // strikes stay off the platform
    server.scheduleInTicks(i * 137, () => server.runCommandSilent(`execute in ${WF_FRAGMENTS.field.dim} run summon lightning_bolt ${x} 58 ${z}`))
  }
}

// ------------------------------------------------------------------ Rift Links (items + fluids)
// Channel = the Rift Key's name (rename it on an anvil). Queues live in server.persistentData, so a
// link works across dimensions without the far end loaded. Sender pays 50 mB Flux per transfer.
const WF_RIFT = { BATCH: 8, FLUID: 1000, QUEUE_CAP: 512, FLUID_CAP: 16000, COST: 50 }
function wfRiftChannel(ctx) {
  let key = ctx.machine.getItemStored('key')
  return key.isEmpty() ? null : 'wf_rift|' + String(key.hoverName.string)
}
function wfRiftLoad(server, ch) {
  try { return JSON.parse(server.persistentData.getString(ch) || '{"items":[],"fluids":{}}') } catch (e) { return { items: [], fluids: {} } }
}
const wfRiftSave = (server, ch, q) => server.persistentData.putString(ch, JSON.stringify(q))
const wfFluidId = fs => String(fs.getFluid().builtInRegistryHolder().key().location())
const wfRiftCount = q => q.items.reduce((n, e) => n + e.count, 0)
const wfRiftFluid = q => Object.keys(q.fluids).reduce((n, k) => n + q.fluids[k], 0)

CustomMachineryEvents.recipeFunction('wf_rift_send_start', ctx => {
  let m = ctx.machine, ch = wfRiftChannel(ctx), server = ctx.block.level.server
  if (!ch) return ctx.error(Text.of('Insert a Rift Key (its name is the channel)'))
  if (m.getItemStored('items').isEmpty() && m.getFluidStored('fluid').amount == 0) return ctx.error(Text.of('Nothing to send'))
  if (m.getFluidStored('flux').amount < WF_RIFT.COST) return ctx.error(Text.of('Needs 50 mB Void Flux per transfer'))
  let q = wfRiftLoad(server, ch)
  if (wfRiftCount(q) >= WF_RIFT.QUEUE_CAP && wfRiftFluid(q) >= WF_RIFT.FLUID_CAP) return ctx.error(Text.of('Rift channel full: nothing is receiving'))
})
CustomMachineryEvents.recipeFunction('wf_rift_send_end', ctx => {
  let m = ctx.machine, ch = wfRiftChannel(ctx), server = ctx.block.level.server
  if (!ch) return
  let q = wfRiftLoad(server, ch), sent = false
  let room = WF_RIFT.QUEUE_CAP - wfRiftCount(q)
  if (room > 0 && !m.getItemStored('items').isEmpty()) {
    let taken = m.removeItemFromSlot('items', Math.min(WF_RIFT.BATCH, room), false)
    if (!taken.isEmpty()) { q.items.push({ item: String(taken.copyWithCount(1).toItemString()).replace(/^'|'$/g, ''), count: taken.count }); sent = true }
  }
  let fs = m.getFluidStored('fluid'), froom = WF_RIFT.FLUID_CAP - wfRiftFluid(q)
  if (fs.amount > 0 && froom > 0) {
    let amt = Math.min(fs.amount, WF_RIFT.FLUID, froom), fid = wfFluidId(fs)
    m.removeFluidFromTank('fluid', amt, false)
    q.fluids[fid] = (q.fluids[fid] || 0) + amt
    sent = true
  }
  if (sent) { m.removeFluidFromTank('flux', WF_RIFT.COST, false); wfRiftSave(server, ch, q) }
})
CustomMachineryEvents.recipeFunction('wf_rift_recv_start', ctx => {
  let ch = wfRiftChannel(ctx)
  if (!ch) return ctx.error(Text.of('Insert a Rift Key (its name is the channel)'))
  let q = wfRiftLoad(ctx.block.level.server, ch)
  if (!q.items.length && !Object.keys(q.fluids).length) return ctx.error(Text.of('Waiting for the other end'))
})
CustomMachineryEvents.recipeFunction('wf_rift_recv_end', ctx => {
  let m = ctx.machine, ch = wfRiftChannel(ctx), server = ctx.block.level.server
  if (!ch) return
  let q = wfRiftLoad(server, ch)
  if (q.items.length) {
    let head = q.items[0], want = Math.min(head.count, WF_RIFT.BATCH)
    let left = m.addItemToSlot('items', Item.of(head.item, want), false)
    head.count -= want - left.count
    if (head.count <= 0) q.items.shift()
  }
  for (let fid of Object.keys(q.fluids)) {
    let cur = m.getFluidStored('fluid')
    if (cur.amount > 0 && wfFluidId(cur) != fid) continue
    let amt = Math.min(q.fluids[fid], WF_RIFT.FLUID, m.getFluidCapacity('fluid') - cur.amount)
    if (amt <= 0) continue
    m.addFluidToTank('fluid', Fluid.of(fid, amt), false)
    q.fluids[fid] -= amt
    if (q.fluids[fid] <= 0) delete q.fluids[fid]
    break
  }
  wfRiftSave(server, ch, q)
  wfQuestFlag(server, 'wf_q_rift') // recv_start only lets a cycle run when something is waiting
})

// Rift Anchor key match (CHECK phase, silent): only the recipe for the key inside runs.
for (let k of Object.keys(WF_FRAGMENTS)) {
  let kk = k
  CustomMachineryEvents.recipeFunction('wf_anchor_key_' + kk, ctx => {
    if (String(ctx.machine.getItemStored('key').id) != WF_FRAGMENTS[kk].key) return ctx.error(Text.of('key'))
  })
}
