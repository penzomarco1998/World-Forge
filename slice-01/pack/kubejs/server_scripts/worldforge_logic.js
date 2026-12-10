// World Forge — Slice 01 machine logic: Collector Vanes, Fresh Forge Charges, idle reasons.
// Decided by Marco 2026-12-09; mechanics proven on the headless spike server the same day
// (worldforge-spike2-server/RESULTS.md on Marco's PC). Recipes that use these functions are
// in worldforge_recipes.js.
//
// Idle reasons: every check here runs at recipe START (custommachinery:function, phase "start"),
// placed before any item input. A failing start check puts the machine in ERRORED with the
// returned text, which the GUI status element and Jade show. A failing "to start" (check-phase)
// function only shows plain "idle", so none are used.
// Rule for fallback recipes (spike 3): a diagnosis recipe must succeed whenever another recipe
// could start, otherwise its error holds the machine. resetOnError is not used: it hides the text.

const WF_LOGIC = {
  // Collector
  SPACING_XZ: 4, SPACING_Y: 2,          // same box as the old 9x5x9 block check
  CAP_BY_STAGE: [2, 4, 6, 6, 8],       // index = completed Forge stages: Stage 0-I 2, II 4, III-IV 6 (decided 2026-12-09), Genesis 8 (docs/stages-2-5.md)
  REGISTRY_TTL: 400,                    // ticks a Collector stays registered without running
  SCAN_TTL: 100,                        // cached exposure/Vane scan, ticks (an errored machine retries every tick)
  BAND: [[110, 50], [100, 30], [0, 15]],// air blocks in the 7x3x7 box -> mB/s (slice-01 numbers)
  VANE_RANGE: 3, VANE_DEPTH: 8, VANE_MB: 10,
  VANE_SLOTS: [3, 6, 10, 14],           // by tier: no Tuner / Tuner Mk II / Mk III / Mk IV in the 'tuner' slot (wfCollectorTier)
  // Forge Charges
  CHARGE_BUCKET: 200,                   // stamp rounded down to 10 s so Charges made close together stack
  CHARGE_FRESH: 1200,                   // 60 s
  STALE_NOTE: 100                       // ticks the Core keeps showing why it threw a Charge away
}

const wfNow = level => Number(level.levelData.gameTime) // level.gameTime is undefined in KubeJS 2101
const wfStore = ctx => ctx.block.level.server.persistentData
const wfStage = ctx => wfStore(ctx).getInt('wf_stage') // set by wfBuildRing (worldforge_world.js)

function wfOpen(block) {
  // Open void: air, or blocks tagged void_transparent (stage terrain). Vanes are tagged too, so
  // they never lower the exposure band, but a Vane never counts as open space under another Vane.
  return block.id == 'minecraft:air' || block.blockState.hasTag('worldforge:void_transparent')
}

// ------------------------------------------------------------------ Collector registry
// Server-wide list of running Collectors: {key: [firstSeen, lastSeen]}. Used for spacing,
// the stage cap and deciding which Collector a shared Vane belongs to. Only Collectors that
// pass spacing and the cap are written (wfCollectorRegister), so a blocked Collector never
// takes a slot; broken ones drop out after REGISTRY_TTL.
function wfCollectors(ctx) {
  let store = wfStore(ctx), now = wfNow(ctx.block.level)
  let dim = String(ctx.block.dimension)
  let self = `${dim}|${ctx.block.x}|${ctx.block.y}|${ctx.block.z}`
  let list = {}
  try { list = JSON.parse(store.getString('wf_collectors') || '{}') } catch (e) { list = {} }
  for (let k of Object.keys(list)) if (now - list[k][1] > WF_LOGIC.REGISTRY_TTL) delete list[k]
  let others = []
  for (let k of Object.keys(list)) {
    if (k == self) continue
    let p = k.split('|')
    if (p[0] != dim) continue
    others.push({ key: k, first: list[k][0], x: Number(p[1]), y: Number(p[2]), z: Number(p[3]) })
  }
  return { self: self, list: list, others: others, now: now }
}

function wfCollectorRegister(ctx, reg) {
  reg.list[reg.self] = [reg.list[reg.self] ? reg.list[reg.self][0] : reg.now, reg.now]
  wfStore(ctx).putString('wf_collectors', JSON.stringify(reg.list))
}

function wfVaneOwnedByMe(reg, x, y, z, myD2) {
  for (let o of reg.others) {
    let d2 = (o.x - x) * (o.x - x) + (o.y - y) * (o.y - y) + (o.z - z) * (o.z - z)
    if (d2 < myD2 || (d2 == myD2 && o.key < reg.self)) return false
  }
  return true
}

function wfCollectorScan(ctx, reg) {
  let b = ctx.block, R = WF_LOGIC.VANE_RANGE
  // Exposure band: air (or void-transparent) in the 7x3x7 box from the floor layer up.
  let air = 0
  for (let dx = -3; dx <= 3; dx++) for (let dy = -1; dy <= 1; dy++) for (let dz = -3; dz <= 3; dz++)
    if (wfOpen(b.offset(dx, dy, dz))) air++
  let base = 0
  for (let band of WF_LOGIC.BAND) if (base == 0 && air >= band[0]) base = band[1]
  // Vanes within 3 blocks with VANE_DEPTH open (non-Vane) blocks below them.
  let vanes = 0
  for (let dx = -R; dx <= R; dx++) for (let dy = -R; dy <= R; dy++) for (let dz = -R; dz <= R; dz++) {
    let v = b.offset(dx, dy, dz)
    if (!v.blockState.hasTag('worldforge:collector_vane')) continue
    let open = true
    for (let d = 1; d <= WF_LOGIC.VANE_DEPTH && open; d++) {
      let below = v.offset(0, -d, 0)
      open = wfOpen(below) && !below.blockState.hasTag('worldforge:collector_vane')
    }
    if (open && wfVaneOwnedByMe(reg, v.x, v.y, v.z, dx * dx + dy * dy + dz * dz)) vanes++
  }
  return { air: air, base: base, vanes: vanes }
}

// START: register, check spacing and cap, (re)scan if the cache is old, check tank room.
CustomMachineryEvents.recipeFunction('wf_collector_start', ctx => {
  let wfMbErr = wfStructureCheck(ctx, 'void_collector'); if (wfMbErr) return ctx.error(Text.of(wfMbErr)) // an errored recipe only re-runs this function

  let data = ctx.machine.data, now = wfNow(ctx.block.level)
  if (String(ctx.block.dimension) != 'minecraft:overworld') return ctx.error(Text.of('No void to draw from here: Collectors only work at the station'))
  let reg = wfCollectors(ctx)

  for (let o of reg.others) {
    if (Math.abs(o.x - ctx.block.x) <= WF_LOGIC.SPACING_XZ && Math.abs(o.z - ctx.block.z) <= WF_LOGIC.SPACING_XZ &&
        Math.abs(o.y - ctx.block.y) <= WF_LOGIC.SPACING_Y)
      return ctx.error(Text.of('Another Collector is within 4 blocks'))
  }
  let stage = wfStage(ctx)
  let cap = WF_LOGIC.CAP_BY_STAGE[Math.min(stage, WF_LOGIC.CAP_BY_STAGE.length - 1)]
  // Already-registered Collectors keep their slot; a new one only starts if a slot is free.
  if (!reg.list[reg.self]) {
    if (reg.others.length >= cap) return ctx.error(Text.of(`Collector limit reached (${cap} at this Forge stage)`))
  } else {
    let older = 0, mine = reg.list[reg.self][0]
    for (let o of reg.others) if (o.first < mine || (o.first == mine && o.key < reg.self)) older++
    if (older >= cap) return ctx.error(Text.of(`Collector limit reached (${cap} at this Forge stage)`))
  }
  wfCollectorRegister(ctx, reg)

  if (now - data.getLong('scan_t') > WF_LOGIC.SCAN_TTL) {
    let scan = wfCollectorScan(ctx, reg)
    let tier = wfCollectorTier(ctx) // worldforge_stages.js
    let counted = Math.min(scan.vanes, WF_LOGIC.VANE_SLOTS[tier - 1])
    data.putLong('scan_t', now)
    data.putInt('tier', tier)
    data.putDouble('vanes', counted) // GUI bar
    data.putInt('vanes_found', scan.vanes)
    if (counted > 0) wfQuestFlag(ctx.block.level.server, 'wf_q_vanes')
    data.putInt('cycle_mb', scan.base + WF_LOGIC.VANE_MB * counted)
  }
  let mb = data.getInt('cycle_mb')
  let room = ctx.machine.getFluidCapacity('flux') - ctx.machine.getFluidStored('flux').amount
  if (room < mb) return ctx.error(Text.of('Flux tank full'))
})

// END: deliver the Flux worked out at the start of this 1 s cycle.
// Flux Condenser END: quest "Let It Run" (slice-01/tools/quests_early.py) waits for a cycle that finished with
// no player within 12 blocks, i.e. the Condenser runs on Turbine power while the player is elsewhere.
CustomMachineryEvents.recipeFunction('wf_condenser_end', ctx => {
  let b = ctx.block, near = false
  b.level.players.forEach(p => { if (p.distanceToSqr(b.x + 0.5, b.y + 0.5, b.z + 0.5) < 144) near = true })
  if (!near) wfQuestFlag(b.level.server, 'wf_q_hands_free')
})

CustomMachineryEvents.recipeFunction('wf_collector_end', ctx => {
  let mb = ctx.machine.data.getInt('cycle_mb')
  if (mb > 0) ctx.machine.addFluidToTank('flux', Fluid.of('worldforge:void_flux', mb), false)
})

// ------------------------------------------------------------------ Fresh Forge Charges
function wfChargeTime(stack) {
  // Stamp lives in minecraft:custom_data {wf_t: <game time>}.
  try {
    let tag = stack.customData
    if (tag && tag.contains('wf_t')) return Number(tag.getLong('wf_t'))
  } catch (e) { /* fall through to the string form */ }
  let m = String(stack.toItemString()).match(/wf_t:(-?\d+)/)
  return m ? Number(m[1]) : -1
}

// Strata Press, START: the Charge is added by the END function, so check room first.
CustomMachineryEvents.recipeFunction('wf_charge_start', ctx => {
  let wfMbErr = wfStructureCheck(ctx, 'strata_press'); if (wfMbErr) return ctx.error(Text.of(wfMbErr)) // an errored recipe only re-runs this function

  let out = ctx.machine.getItemStored('out1')
  if (!out.isEmpty() && (out.id != 'worldforge:crust_charge' || out.count >= out.maxStackSize))
    return ctx.error(Text.of('Output slot full: take the Charges out'))
})

CustomMachineryEvents.recipeFunction('wf_charge_end', ctx => {
  let t = Math.floor(wfNow(ctx.block.level) / WF_LOGIC.CHARGE_BUCKET) * WF_LOGIC.CHARGE_BUCKET
  let charge = Item.of(`worldforge:crust_charge[minecraft:custom_data={wf_t:${t}L}]`)
  let left = ctx.machine.addItemToSlot('out1', charge, false)
  // A different stamp can't stack onto the slot: hold the press until it is emptied.
  if (!left.isEmpty()) return ctx.error(Text.of('Output slot full: take the Charges out'))
})

// Forge Core: inspect the Charge slot. Stale Charges become Dross in the Core's own Dross
// slot, only when there is room (spike 1: Dross was lost when the output was full).
// Returns null when a fresh Charge is ready, else the reason text.
function wfForgeChargeProblem(ctx) {
  let m = ctx.machine, now = wfNow(ctx.block.level)
  let stack = m.getItemStored('charge')
  // After a conversion the slot is empty on the next tick; keep naming the reason for 5 s
  // (load test 2026-12-09: the stale text otherwise showed for a single tick).
  if (stack.isEmpty()) return m.data.contains('stale_t') && now - m.data.getLong('stale_t') <= WF_LOGIC.STALE_NOTE
    ? `Last Crust Charge went stale (older than ${WF_LOGIC.CHARGE_FRESH / 20} s) and turned to Dross`
    : 'Needs a fresh Crust Charge'
  let t = wfChargeTime(stack)
  if (t >= 0 && now - t <= WF_LOGIC.CHARGE_FRESH) return null
  let dross = m.getItemStored('dross_out')
  let room = dross.isEmpty() ? 64 : (dross.id == 'worldforge:dross' ? dross.maxStackSize - dross.count : 0)
  if (room <= 0) return 'Crust Charge went stale and the Dross slot is full'
  let n = Math.min(room, stack.count)
  m.removeItemFromSlot('charge', n, false)
  m.addItemToSlot('dross_out', Item.of('worldforge:dross', n), false)
  m.data.putLong('stale_t', now)
  return `Crust Charge went stale (older than ${WF_LOGIC.CHARGE_FRESH / 20} s) and turned to Dross`
}

// Main Stage I cycle, START, before any item input: fresh Charge or no cycle.
CustomMachineryEvents.recipeFunction('wf_forge_start', ctx => {
  wfForgeGauge(ctx)
  let wfMbErr = wfStructureCheck(ctx, 'forge_core'); if (wfMbErr) return ctx.error(Text.of(wfMbErr)) // an errored recipe only re-runs this function

  let problem = wfForgeChargeProblem(ctx)
  if (problem) return ctx.error(Text.of(problem))
})

// Diagnosis recipe (lowest priority, 1 tick, no inputs). Steps aside whenever the cycle could
// start; otherwise names what is missing. Rotation can't be read here: with every input present
// it succeeds and the machine shows plain idle, and Create's goggles show the missing rotation.
const WF_FORGE_NEEDS = [['a', 'worldforge:forged_stone', 6, 'Forged Stone'],
  ['b', 'worldforge:ferrous_lode', 1, 'Ferrous Lode'], ['c', 'worldforge:cupric_lode', 1, 'Cupric Lode']]
CustomMachineryEvents.recipeFunction('wf_forge_diagnose', ctx => {
  wfForgeGauge(ctx) // GUI gold gauge (worldforge_stages.js)
  let wfMbErr = wfStructureCheck(ctx, 'forge_core'); if (wfMbErr) return ctx.error(Text.of(wfMbErr)) // an errored recipe only re-runs this function

  if (wfStage(ctx) >= 1) return wfForgeDiagnoseLate(ctx) // Stage II+ and upkeep: worldforge_stages.js
  let missing = []
  for (let need of WF_FORGE_NEEDS) {
    let total = 0
    for (let s of ['a', 'b', 'c']) {
      let st = ctx.machine.getItemStored(s)
      if (st.id == need[1]) total += st.count
    }
    if (total < need[2]) missing.push(`${need[2] - total} ${need[3]}`)
  }
  let charge = wfForgeChargeProblem(ctx)
  if (charge) missing.push(charge == 'Needs a fresh Crust Charge' ? '1 fresh Crust Charge' : charge)
  if (missing.length) return ctx.error(Text.of('Waiting for: ' + missing.join(', ')))
})

// ------------------------------------------------------------------ Multiblock structures
// Shapes come from global.WF_MULTIBLOCKS (startup_scripts/worldforge_multiblocks.js, generated by
// tools/multiblocks.py). Every recipe of a multiblock machine carries:
//   1. fn('start', 'wf_mb_<id>'): names the missing parts as a GUI/Jade error, and
//   2. a Custom Machinery structure requirement (check), so JEI shows the shape on the recipe.
// A failing CM structure check only gives plain "idle", so each multiblock also has a lowest-priority
// diagnosis recipe that runs only the wf_mb function (wfWithStructure(..., true)).
// Shapes are rotation-symmetric, so the check ignores facing.
const WF_MB_CACHE = 20 // ticks a structure result is reused

function wfStructureMissing(block, id) {
  let mb = global.WF_MULTIBLOCKS[id], parts = global.WF_MB_PARTS
  let need = {}
  for (let c of mb.cells) {
    let b = block.offset(c[0], c[1], c[2])
    if (!b.blockState.hasTag(parts[c[3]].tag)) need[c[3]] = (need[c[3]] || 0) + 1
  }
  let list = Object.keys(need).map(ch => `${need[ch]} ${parts[ch].name}`)
  return list.length ? list : null
}

function wfStructureCheck(ctx, id) {
  let data = ctx.machine.data, now = wfNow(ctx.block.level)
  if (data.contains('mb_t') && now - data.getLong('mb_t') < WF_MB_CACHE) {
    let msg = data.getString('mb_msg')
    return msg == '' ? null : msg
  }
  let missing = wfStructureMissing(ctx.block, id)
  let msg = missing ? 'Structure incomplete: needs ' + missing.join(', ') + ' (JEI shows the shape)' : ''
  let wasOk = data.getBoolean('mb_ok')
  data.putLong('mb_t', now)
  data.putString('mb_msg', msg)
  data.putBoolean('mb_ok', msg == '')
  // Formed visuals (texture thread): called once each time the structure becomes complete.
  if (msg == '' && !wasOk && global.WFFormed && global.WFFormed.form) {
    let facing = 'north'
    try { facing = String(ctx.block.properties.get('facing') || 'north') } catch (e) { /* no facing property */ }
    try { global.WFFormed.form(ctx.block.level, ctx.block.pos, facing, 'worldforge:' + id) } catch (e) { console.warn(`[World Forge] WFFormed.form failed for ${id}: ${e}`) }
  }
  return msg == '' ? null : msg
}

function wfRegisterStructureFn(id) {
  CustomMachineryEvents.recipeFunction('wf_mb_' + id, ctx => {
    let msg = wfStructureCheck(ctx, id)
    if (msg) return ctx.error(Text.of(msg))
  })
  // Check-phase gate for the diagnosis recipe: it only runs while the structure is incomplete, so a
  // complete machine with nothing to do shows plain idle instead of cycling a no-op recipe.
  CustomMachineryEvents.recipeFunction('wf_mbx_' + id, ctx => {
    if (!wfStructureCheck(ctx, id)) return ctx.error(Text.of('structure complete'))
  })
}
for (let mbId of Object.keys(global.WF_MULTIBLOCKS)) wfRegisterStructureFn(mbId)

// Adds the structure function (first, so nothing is consumed while incomplete) and, unless this is a
// diagnosis recipe, the CM structure requirement for the JEI preview. No-op for single-block machines.
function wfWithStructure(machine, requirements, diagnosis) {
  // Every working recipe ends with the machine's cycle effect (worldforge_fx.js): the factory you watch at the end.
  if (!diagnosis) requirements = requirements.concat([{ type: 'custommachinery:function', phase: 'end', id: 'wf_fx_' + machine }])
  let mb = global.WF_MULTIBLOCKS[machine]
  if (!mb) return requirements
  let head = [{ type: 'custommachinery:function', phase: 'start', id: 'wf_mb_' + machine }]
  if (diagnosis == 'structure') head.unshift({ type: 'custommachinery:function', phase: 'check', id: 'wf_mbx_' + machine })
  if (!diagnosis) head.push({ type: 'custommachinery:structure', pattern: mb.layers, keys: mb.key, action: 'check' })
  return head.concat(requirements)
}

// Recipe JSON extras (priority...) minus our own 'diagnosis' flag.
function wfRecipeExtra(extra) {
  let out = {}
  if (extra) for (let k of Object.keys(extra)) if (k != 'diagnosis') out[k] = extra[k]
  return out
}
