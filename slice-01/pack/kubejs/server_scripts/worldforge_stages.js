// World Forge — Stages II to V machine logic, Forge stages, fragments, Rift Links, Genesis.
// Spec: docs/stages-2-5.md. Same rules as worldforge_logic.js: visible checks run in the START
// phase before item inputs; stage gates run in the CHECK phase (silent skip) so a locked recipe
// never holds a machine. Helpers wfNow / wfStore / wfStage come from worldforge_logic.js.

const WF2 = {
  CHARGE_FRESH: 1200, CHARGE_BUCKET: 200,
  CYCLE: 600, GAP_GRACE: 140, DECAY_PER_MISS: 2,
  TOWER_CAP: [1, 1, 2, 2, 2, 2],     // index = completed stages
  TOWER_MAX: 6,
  STORM_CAP_HOME: 2, STORM_CAP_FIELD: 4,
  STORM_HOME_CYCLES: 15, STORM_THUNDER_CYCLES: 5,   // x 6 s cycles: 90 s / 30 s
  DIM_SHELF: 'worldforge:drowned_shelf', DIM_FIELD: 'worldforge:ashen_field', DIM_GROVE: 'worldforge:hollow_grove',
  SPECIMEN_LIFE: 12000
}

// Forge stages II-V. Must match tools/balance.py (FORGE) and docs/stages-2-5.md.
const WF_FORGE = {
  2: { name: 'Flow', charge: 'worldforge:flow_charge', cycles: 24, rpm: 64,
       items: [['worldforge:forged_stone', 10], ['worldforge:ferrous_lode', 2], ['worldforge:cupric_lode', 1], ['worldforge:pale_lode', 1]],
       fluids: [['water', 'minecraft:water', 1000], ['magma', 'minecraft:lava', 200]] },
  3: { name: 'Air', charge: 'worldforge:air_charge', cycles: 30, rpm: 64,
       items: [['worldforge:forged_stone', 16], ['worldforge:ferrous_lode', 4], ['worldforge:cupric_lode', 3], ['worldforge:pale_lode', 2],
               ['worldforge:storm_charge', 1]],
       fluids: [['water', 'minecraft:water', 2000], ['magma', 'minecraft:lava', 400], ['breath', 'worldforge:breath', 600]] },
  4: { name: 'Life', charge: 'worldforge:life_charge', cycles: 30, rpm: 64,
       items: [['worldforge:forged_stone', 16], ['worldforge:ferrous_lode', 4], ['worldforge:cupric_lode', 3], ['worldforge:pale_lode', 2],
               ['worldforge:storm_charge', 1], ['worldforge:living_soil', 4], ['worldforge:biomass', 8], ['worldforge:resonant_crystal', 1]],
       fluids: [['water', 'minecraft:water', 2000], ['magma', 'minecraft:lava', 400], ['breath', 'worldforge:breath', 600]] },
  5: { name: 'Genesis', charge: 'worldforge:genesis_charge', cycles: 40, rpm: 128,
       items: [['worldforge:forged_stone', 24], ['worldforge:ferrous_lode', 5], ['worldforge:cupric_lode', 4], ['worldforge:pale_lode', 3],
               ['worldforge:storm_charge', 2], ['worldforge:living_soil', 4], ['worldforge:biomass', 12], ['worldforge:resonant_crystal', 2]],
       fluids: [['water', 'minecraft:water', 3000], ['magma', 'minecraft:lava', 600], ['breath', 'worldforge:breath', 1000]] }
}
// After Genesis: a quarter of a Genesis cycle every 30 s keeps the world growing.
const WF_UPKEEP = {
  items: [['worldforge:forged_stone', 6], ['worldforge:ferrous_lode', 1], ['worldforge:cupric_lode', 1], ['worldforge:pale_lode', 1],
          ['worldforge:living_soil', 1], ['worldforge:biomass', 3]],
  fluids: [['water', 'minecraft:water', 750], ['magma', 'minecraft:lava', 150], ['breath', 'worldforge:breath', 250]],
  GROW_EVERY: 10
}

const wf2Dim = ctx => String(ctx.block.dimension)
const wf2Err = (ctx, msg) => ctx.error(Text.of(msg))
const wf2Room = (m, tank) => m.getFluidCapacity(tank) - m.getFluidStored(tank).amount
const wf2Has = (m, tank, mb) => m.getFluidStored(tank).amount >= mb
const WF_NAMES = { 'minecraft:lava': 'Magma (lava)' }
const wf2Name = id => WF_NAMES[id] || String(id).split(':')[1].split('_').map(w => w.charAt(0).toUpperCase() + w.slice(1)).join(' ')

// ------------------------------------------------------------------ generic machine limit
// Same registry idea as the Collector: running machines refresh their entry; entries expire.
function wf2Limit(ctx, kind, cap, scopeDim) {
  let store = wfStore(ctx), now = wfNow(ctx.block.level)
  let dim = wf2Dim(ctx), self = `${dim}|${ctx.block.x}|${ctx.block.y}|${ctx.block.z}`
  let list = {}
  try { list = JSON.parse(store.getString('wf_reg_' + kind) || '{}') } catch (e) { list = {} }
  for (let k of Object.keys(list)) if (now - list[k][1] > 400) delete list[k]
  let older = 0, mine = list[self] ? list[self][0] : now
  for (let k of Object.keys(list)) {
    if (k == self) continue
    if (scopeDim && k.split('|')[0] != dim) continue
    if (list[self] ? (list[k][0] < mine || (list[k][0] == mine && k < self)) : true) older++
  }
  if (older >= cap) return false
  list[self] = [mine, now]
  store.putString('wf_reg_' + kind, JSON.stringify(list))
  return true
}

// ------------------------------------------------------------------ Collector extensions
// Tier by the Tuner in the tuner slot (Mk II/III/IV); Collectors only draw void in the overworld.
const WF_TUNERS = { 'worldforge:collector_tuner': 2, 'worldforge:collector_tuner_storm': 3, 'worldforge:collector_tuner_resonant': 4 }
function wfCollectorTier(ctx) {
  let t = ctx.machine.getItemStored('tuner')
  return t.isEmpty() ? 1 : (WF_TUNERS[String(t.id)] || 1)
}

// ------------------------------------------------------------------ Flux Turbine tiers (stators)
// Grows in place: 0-3 Turbine Stators in its slot. Check phase: the matching recipe runs, others skip.
for (let n = 0; n <= 3; n++) {
  let want = n
  CustomMachineryEvents.recipeFunction('wf_stators_' + n, ctx => {
    if (ctx.machine.getItemStored('stator').count != want) return ctx.error(Text.of('stators'))
  })
}

CustomMachineryEvents.recipeFunction('wf_turbine_diagnose', ctx => {
  let wfMbErr = wfStructureCheck(ctx, 'flux_turbine'); if (wfMbErr) return ctx.error(Text.of(wfMbErr)) // an errored recipe only re-runs this function

  let n = Math.min(3, ctx.machine.getItemStored('stator').count), need = [25, 30, 35, 45][n]
  if (ctx.machine.getFluidStored('flux').amount < need) return ctx.error(Text.of(`Needs ${need} mB Void Flux per second (${n} Stators)`))
})

// ------------------------------------------------------------------ Fractional Tower
function wfTowerSections(ctx) {
  let n = 0
  while (n < WF2.TOWER_MAX && ctx.block.offset(0, n + 1, 0).id == 'worldforge:tower_section') n++
  return n
}
const WF_TOWER_SHARES = [['water', 'minecraft:water', 250], ['brine', 'worldforge:brine', 100], ['vapor', 'worldforge:vapor', 100],
  ['magma', 'minecraft:lava', 100], ['magma', 'minecraft:lava', 100], ['brine', 'worldforge:brine', 100]]

CustomMachineryEvents.recipeFunction('wf_tower_start', ctx => {
  let m = ctx.machine
  if (!wf2Limit(ctx, 'tower', WF2.TOWER_CAP[Math.min(wfStage(ctx), 5)], false))
    return wf2Err(ctx, `Fractional Tower limit reached (${WF2.TOWER_CAP[Math.min(wfStage(ctx), 5)]} at this Forge stage): build higher, not more`)
  let n = wfTowerSections(ctx)
  m.data.putDouble('sections', n)
  if (n == 0) return wf2Err(ctx, 'Stack Fractional Tower Sections on top of the tower')
  if (!wf2Has(m, 'flux', 100 * n)) return wf2Err(ctx, `Needs ${100 * n} mB Void Flux per cycle (${n} sections)`)
  if (!wf2Has(m, 'heat', 25 * n)) return wf2Err(ctx, `Needs ${25 * n} mB Residual Heat per cycle (Lode Smelter)`)
  let cooled = wf2Has(m, 'coolant', 25 * n)
  let mult = cooled ? 1.5 : 1
  let out = { water: 0, brine: 0, vapor: 0, magma: 0 }
  for (let i = 0; i < n; i++) out[WF_TOWER_SHARES[i][0]] += Math.floor(WF_TOWER_SHARES[i][2] * mult)
  for (let k of Object.keys(out)) if (out[k] > 0 && wf2Room(m, k) < out[k])
    return wf2Err(ctx, `${k.charAt(0).toUpperCase() + k.slice(1)} tank full: something has to use it`)
  m.removeFluidFromTank('flux', 100 * n, false)
  m.removeFluidFromTank('heat', 25 * n, false)
  if (cooled) { m.removeFluidFromTank('coolant', 25 * n, false); wfQuestFlag(ctx.block.level.server, 'wf_q_cooled') }
  m.data.putString('out', JSON.stringify(out))
})
CustomMachineryEvents.recipeFunction('wf_tower_end', ctx => {
  let m = ctx.machine, out = {}
  try { out = JSON.parse(m.data.getString('out') || '{}') } catch (e) { out = {} }
  for (let s of WF_TOWER_SHARES) if (out[s[0]]) { m.addFluidToTank(s[0], Fluid.of(s[1], out[s[0]]), false); out[s[0]] = 0 }
  m.data.putString('out', '{}')
})

// ------------------------------------------------------------------ sky machines
function wf2Sky(ctx) { return ctx.block.level.canSeeSky(ctx.block.pos.above()) }

CustomMachineryEvents.recipeFunction('wf_atmo_start', ctx => {
  let m = ctx.machine
  if (!wf2Sky(ctx)) return wf2Err(ctx, 'Must see the sky (nothing above it)')
  let fins = Math.min(2, m.getItemStored('fins').count), mult = [1, 1.5, 2][fins]
  let vapor = 200 * mult, flux = 100 * mult, breath = 150 * mult, cold = 50 * mult
  if (!wf2Has(m, 'vapor', vapor)) return wf2Err(ctx, `Needs ${vapor} mB Vapor per cycle`)
  if (!wf2Has(m, 'flux', flux)) return wf2Err(ctx, `Needs ${flux} mB Void Flux per cycle`)
  if (wf2Room(m, 'breath') < breath) return wf2Err(ctx, 'Breath tank full')
  if (wf2Room(m, 'cold') < cold) return wf2Err(ctx, 'Cold Vapor tank full: the Fractional Tower can use it as coolant')
  m.removeFluidFromTank('vapor', vapor, false)
  m.removeFluidFromTank('flux', flux, false)
  m.data.putInt('breath', breath); m.data.putInt('cold', cold)
})
CustomMachineryEvents.recipeFunction('wf_atmo_end', ctx => {
  let m = ctx.machine
  if (m.data.getInt('breath') > 0) m.addFluidToTank('breath', Fluid.of('worldforge:breath', m.data.getInt('breath')), false)
  if (m.data.getInt('cold') > 0) m.addFluidToTank('cold', Fluid.of('worldforge:cold_vapor', m.data.getInt('cold')), false)
  m.data.putInt('breath', 0); m.data.putInt('cold', 0)
})

CustomMachineryEvents.recipeFunction('wf_storm_start', ctx => {
  let m = ctx.machine, field = wf2Dim(ctx) == WF2.DIM_FIELD
  if (!wf2Sky(ctx)) return wf2Err(ctx, 'Must see the sky (nothing above it)')
  let cap = field ? WF2.STORM_CAP_FIELD : WF2.STORM_CAP_HOME
  if (!wf2Limit(ctx, field ? 'storm_field' : 'storm_home', cap, true))
    return wf2Err(ctx, `Charge Collector limit reached (${cap} here)`)
  let out = m.getItemStored('out'), cin = m.getItemStored('cinder')
  if (out.count >= 64) return wf2Err(ctx, 'Storm Charge slot full')
  if (field && cin.count >= 64) return wf2Err(ctx, 'Cinder slot full')
})
CustomMachineryEvents.recipeFunction('wf_storm_end', ctx => {
  let m = ctx.machine, level = ctx.block.level
  if (wf2Dim(ctx) == WF2.DIM_FIELD) {
    m.addItemToSlot('out', Item.of('worldforge:storm_charge'), false)
    m.addItemToSlot('cinder', Item.of('worldforge:cinder'), false)
    return
  }
  let need = (wfStage(ctx) >= 3 && level.isThundering()) ? WF2.STORM_THUNDER_CYCLES : WF2.STORM_HOME_CYCLES
  let p = m.data.getInt('progress') + 1
  if (p >= need) { m.addItemToSlot('out', Item.of('worldforge:storm_charge'), false); p = 0 }
  m.data.putInt('progress', p)
})

// ------------------------------------------------------------------ fragment-only machines
CustomMachineryEvents.recipeFunction('wf_well_start', ctx => {
  if (wf2Dim(ctx) != WF2.DIM_SHELF) return wf2Err(ctx, 'Only works in the Drowned Shelf')
  if (ctx.block.offset(0, -1, 0).id != 'worldforge:brine_vent') return wf2Err(ctx, 'Must sit on a Brine Vent')
  if (wf2Room(ctx.machine, 'brine') < 20) return wf2Err(ctx, 'Deep Brine tank full')
})
CustomMachineryEvents.recipeFunction('wf_well_end', ctx => {
  ctx.machine.addFluidToTank('brine', Fluid.of('worldforge:deep_brine', 20), false)
})
CustomMachineryEvents.recipeFunction('wf_harvest_start', ctx => {
  if (wf2Dim(ctx) != WF2.DIM_GROVE) return wf2Err(ctx, 'Only works in the Hollow Grove')
  if (ctx.block.offset(0, -1, 0).id != 'worldforge:seed_vault') return wf2Err(ctx, 'Must sit on a Seed Vault')
  if (ctx.machine.getItemStored('out').count >= 64) return wf2Err(ctx, 'Grove Spore slot full')
})
CustomMachineryEvents.recipeFunction('wf_harvest_end', ctx => {
  let m = ctx.machine
  m.addItemToSlot('out', Item.of('worldforge:grove_spore'), false)
  let p = m.data.getInt('progress') + 1
  if (p >= 8) { m.addItemToSlot('seed', Item.of('worldforge:dormant_seed'), false); p = 0 }
  m.data.putInt('progress', p)
})

// ------------------------------------------------------------------ Forge Charges (Stage II+)
function wf2Stamp(level, id) {
  let t = Math.floor(wfNow(level) / WF2.CHARGE_BUCKET) * WF2.CHARGE_BUCKET
  return Item.of(`${id}[minecraft:custom_data={wf_t:${t}L}]`)
}
;['flow_charge', 'air_charge', 'life_charge', 'genesis_charge'].forEach(c => {
  let id = 'worldforge:' + c
  CustomMachineryEvents.recipeFunction('wf_former_start_' + c, ctx => {
    let out = ctx.machine.getItemStored('out1')
    if (!out.isEmpty() && (String(out.id) != id || out.count >= out.maxStackSize))
      return wf2Err(ctx, 'Output slot full: take the Charges out')
  })
  CustomMachineryEvents.recipeFunction('wf_former_end_' + c, ctx => {
    let left = ctx.machine.addItemToSlot('out1', wf2Stamp(ctx.block.level, id), false)
    if (!left.isEmpty()) return wf2Err(ctx, 'Output slot full: take the Charges out')
  })
})

// Forge Core charge check for a stage: wrong-stage or stale Charges become Dross (if there's room).
function wf2ChargeProblem(ctx, stage) {
  let m = ctx.machine, now = wfNow(ctx.block.level), want = WF_FORGE[stage].charge
  let stack = m.getItemStored('charge')
  if (stack.isEmpty()) return now - m.data.getLong('stale_t') <= 100
    ? `Last Charge went stale or was the wrong kind and turned to Dross` : `Needs a fresh ${wf2Name(want)}`
  let t = wfChargeTime(stack)
  if (String(stack.id) == want && t >= 0 && now - t <= WF2.CHARGE_FRESH) return null
  let dross = m.getItemStored('dross_out')
  let room = dross.isEmpty() ? 64 : (String(dross.id) == 'worldforge:dross' ? dross.maxStackSize - dross.count : 0)
  if (room <= 0) return 'A stale Charge is stuck and the Dross slot is full'
  let n = Math.min(room, stack.count)
  m.removeItemFromSlot('charge', n, false)
  m.addItemToSlot('dross_out', Item.of('worldforge:dross', n), false)
  m.data.putLong('stale_t', now)
  return String(stack.id) == want ? `${wf2Name(want)} went stale (older than 60 s) and turned to Dross`
    : `${wf2Name(String(stack.id))} is not this stage's Charge: turned to Dross`
}

// Gates (CHECK phase: silent). Stage I gate too, so finished stages stop eating supply.
for (let s = 1; s <= 6; s++) {
  let need = s - 1
  CustomMachineryEvents.recipeFunction('wf_forge_gate_' + s, ctx => {
    if (wfStage(ctx) != need) return ctx.error(Text.of('stage'))
  })
}
for (let s = 2; s <= 5; s++) {
  let st = s
  CustomMachineryEvents.recipeFunction('wf_forge_charge_' + st, ctx => {
  wfForgeGauge(ctx)
  let wfMbErr = wfStructureCheck(ctx, 'forge_core'); if (wfMbErr) return ctx.error(Text.of(wfMbErr)) // an errored recipe only re-runs this function

    let p = wf2ChargeProblem(ctx, st)
    if (p) return wf2Err(ctx, p)
  })
  CustomMachineryEvents.recipeFunction('wf_forge_cycle_' + st, ctx => { wf2ForgeCycle(ctx.block.level.server, st); wfForgeGauge(ctx) })
}

// Progress with decay: each missed 30 s window (beyond a 7 s grace) costs 2 cycles.
function wf2ForgeCycle(server, st) {
  let store = server.persistentData, now = wfNow(server.overworld())
  let key = 'wf_forge_' + st, prog = store.getInt(key + '_p'), last = store.getLong(key + '_t')
  let gap = now - last
  if (last > 0 && gap > WF2.CYCLE + WF2.GAP_GRACE) {
    let missed = Math.floor((gap - WF2.GAP_GRACE) / WF2.CYCLE)
    prog = Math.max(0, prog - WF2.DECAY_PER_MISS * missed)
  }
  prog++
  wfQuestFlag(server, 'wf_q_forge_' + st)
  store.putInt(key + '_p', prog); store.putLong(key + '_t', now)
  let total = WF_FORGE[st].cycles
  server.runCommandSilent(`title @a actionbar [{"text":"Forge Stage ${['', 'I', 'II', 'III', 'IV', 'V'][st]} (${WF_FORGE[st].name}): ","color":"gold"},{"text":"${prog} / ${total} cycles sustained"}]`)
  if (prog >= total && wfStoreServerStage(server) == st - 1) wf2CompleteStage(server, st)
}
const wfStoreServerStage = server => server.persistentData.getInt('wf_stage')

function wf2CompleteStage(server, st) {
  server.persistentData.putInt('wf_stage', st)
  server.runCommandSilent('worldforge stage wf_stage_' + st)
  let logs = {
    2: 'Flow stage sustained. Water finds the low places in the rock.',
    3: 'Air stage sustained. The dusk is lifting.',
    4: 'Life stage sustained. Something green is taking hold.',
    5: 'Genesis.'
  }
  server.tell(Text.gold('[Station log] ' + logs[st]))
  server.runCommandSilent('execute as @a at @s run playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 1 0.8')
  if (st == 2) wfVisualSeas(server)
  if (st == 3) wfVisualSky(server)
  if (st == 4) wfVisualLife(server)
  if (st == 5) wfGenesis(server)
}

// Diagnosis for Stage II+ (called by wf_forge_diagnose in worldforge_logic.js once Stage I is done).
function wfForgeDiagnoseLate(ctx) {
  let st = wfStage(ctx) + 1, m = ctx.machine
  if (st > 5) return wf2UpkeepDiagnose(ctx)
  let def = WF_FORGE[st], missing = []
  for (let need of def.items) {
    let total = 0
    for (let s of ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']) {
      let x = m.getItemStored(s)
      if (String(x.id) == need[0]) total += x.count
    }
    if (total < need[1]) missing.push(`${need[1] - total} ${wf2Name(need[0])}`)
  }
  for (let f of def.fluids) {
    let have = m.getFluidStored(f[0]).amount
    if (have < f[2]) missing.push(`${f[2] - have} mB ${f[0] == 'magma' ? 'Magma (lava)' : f[0].charAt(0).toUpperCase() + f[0].slice(1)}`)
  }
  let c = wf2ChargeProblem(ctx, st)
  if (c) missing.push(c.indexOf('Needs a fresh') == 0 ? '1 fresh ' + wf2Name(def.charge) : c)
  if (missing.length) return wf2Err(ctx, `Stage ${['', 'I', 'II', 'III', 'IV', 'V'][st]} waiting for: ` + missing.join(', '))
}

// ------------------------------------------------------------------ after Genesis: upkeep
CustomMachineryEvents.recipeFunction('wf_upkeep_end', ctx => {
  let server = ctx.block.level.server, store = server.persistentData, now = wfNow(ctx.block.level)
  let last = store.getLong('wf_upkeep_t'), streak = store.getInt('wf_upkeep_streak')
  streak = (last > 0 && now - last > WF2.CYCLE + WF2.GAP_GRACE) ? 1 : streak + 1
  store.putLong('wf_upkeep_t', now); store.putInt('wf_upkeep_streak', streak)
  if (streak % WF_UPKEEP.GROW_EVERY == 0) wfGrowRing(server)
})
function wf2UpkeepDiagnose(ctx) {
  let m = ctx.machine, missing = []
  for (let need of WF_UPKEEP.items) {
    let total = 0
    for (let s of ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']) { let x = m.getItemStored(s); if (String(x.id) == need[0]) total += x.count }
    if (total < need[1]) missing.push(`${need[1] - total} ${wf2Name(need[0])}`)
  }
  for (let f of WF_UPKEEP.fluids) if (m.getFluidStored(f[0]).amount < f[2]) missing.push(`${f[2] - m.getFluidStored(f[0]).amount} mB ${f[0]}`)
  if (missing.length) return wf2Err(ctx, 'The world rests. To keep it growing: ' + missing.join(', '))
}

// ------------------------------------------------------------------ Specimen Vat
const WF_SPECIMENS = {
  'worldforge:specimen_arachnid': ['minecraft:spider', 1, '{}'],
  'worldforge:specimen_bovine': ['minecraft:cow', 1, '{Age:0}'],
  'worldforge:specimen_gelatinous': ['minecraft:slime', 1, '{Size:0}'],
  'worldforge:specimen_osseous': ['minecraft:skeleton', 3, '{}'],
  'worldforge:specimen_volatile': ['minecraft:creeper', 3, '{}'],
  'worldforge:specimen_rotting': ['minecraft:zombie', 3, '{IsBaby:0b,CanBreakDoors:0b}']
}
function wf2VatTag(ctx) { return `wf_vat_${ctx.block.x}_${ctx.block.y}_${ctx.block.z}`.replace(/-/g, 'm') }
CustomMachineryEvents.recipeFunction('wf_vat_start', ctx => {
  let t = ctx.machine.getItemStored('template')
  if (t.isEmpty()) return wf2Err(ctx, 'Insert a Specimen Template')
  let spec = WF_SPECIMENS[String(t.id)]
  if (!spec) return wf2Err(ctx, 'Not a Specimen Template')
  if (wfStage(ctx) < spec[1]) return wf2Err(ctx, 'This template needs a later Forge stage')
  let tag = wf2VatTag(ctx), alive = false
  ctx.block.level.getEntities().forEach(e => { if (e.tags.contains(tag) && e.isAlive()) alive = true })
  if (alive) return wf2Err(ctx, 'Its last specimen is still alive')
  let above = ctx.block.offset(0, 1, 0), above2 = ctx.block.offset(0, 2, 0)
  if (!above.blockState.isAir() || !above2.blockState.isAir()) return wf2Err(ctx, 'Needs two blocks of air on top')
})
CustomMachineryEvents.recipeFunction('wf_vat_end', ctx => {
  let t = ctx.machine.getItemStored('template')
  let spec = WF_SPECIMENS[String(t.id)]
  if (!spec) return
  let b = ctx.block, tag = wf2VatTag(ctx)
  let nbt = spec[2].replace(/}$/, (spec[2] == '{}' ? '' : ',') + `Tags:["wf_specimen","${tag}"],PersistenceRequired:0b}`)
  b.level.server.runCommandSilent(`execute in ${b.dimension} run summon ${spec[0]} ${b.x + 0.5} ${b.y + 1} ${b.z + 0.5} ${nbt}`)
  wfQuestFlag(b.level.server, 'wf_q_specimen')
  t.setDamageValue(t.damageValue + 1)
  if (t.damageValue >= t.maxDamage) ctx.machine.removeItemFromSlot('template', 1, false)
})

// Specimens: no breeding, no milking abuse is fine, despawn after 10 min if not killed.
ItemEvents.entityInteracted(event => {
  if (event.target.tags.contains('wf_specimen') && String(event.item.id) != 'minecraft:bucket') event.cancel()
})
ServerEvents.tick(event => {
  let server = event.server, t = wfNow(server.overworld())
  if (t % 200 != 0) return
  server.allLevels.forEach(level => level.getEntities().forEach(e => {
    if (!e.tags.contains('wf_specimen')) return
    let born = e.persistentData.getLong('wf_born')
    if (born == 0) e.persistentData.putLong('wf_born', t)
    else if (t - born > WF2.SPECIMEN_LIFE) e.discard()
  }))
  if (t % 1200 == 0) wfFragmentWeather(server)
  wfCoreAmbience(server, t)
})

// ------------------------------------------------------------------ Forge Core GUI gauge
// Mirrors the active Forge stage's sustained-cycle progress into machine data 'forge_pct' (0-100), which the
// Forge Core GUI shows as its gold gauge. Projects decay the same way the cycle code applies it, so a stalled
// Forge visibly drains. Stage I's streak lives in the 'wf' scoreboard (forge/cycle_stage1.mcfunction).
const WF_SCORE_HOLDER = Java.loadClass('net.minecraft.world.scores.ScoreHolder')
function wfScore(server, name) {
  try {
    let sb = server.scoreboard, obj = sb.getObjective('wf')
    if (!obj) return 0
    let info = sb.getPlayerScoreInfo(WF_SCORE_HOLDER.forNameOnly(name), obj)
    return info ? info.value() : 0
  } catch (e) { return 0 }
}
function wfForgeGauge(ctx) {
  let level = ctx.block.level, server = level.server, st = wfStage(ctx) + 1, now = wfNow(level), pct = 100
  if (st == 1) {
    let streak = wfScore(server, '#s1_streak'), last = wfScore(server, '#s1_last')
    if (last > 0 && now - last > 941) streak = 0
    pct = Math.floor(100 * Math.min(streak, 15) / 15)
  } else if (WF_FORGE[st]) {
    let key = 'wf_forge_' + st, store = server.persistentData
    let prog = store.getInt(key + '_p'), last = store.getLong(key + '_t'), gap = now - last
    if (last > 0 && gap > WF2.CYCLE + WF2.GAP_GRACE)
      prog = Math.max(0, prog - WF2.DECAY_PER_MISS * Math.floor((gap - WF2.GAP_GRACE) / WF2.CYCLE))
    pct = Math.floor(100 * Math.min(prog, WF_FORGE[st].cycles) / WF_FORGE[st].cycles)
  }
  ctx.machine.data.putDouble('forge_pct', pct)
}
CustomMachineryEvents.recipeFunction('wf_forge_gauge', ctx => { wfForgeGauge(ctx) })
