// World Forge — Slice 01 world rules, placement bans and the Stage I rock ring.
// [SPIKE] KubeJS 7 event and method names; confirm on first load.

// ------------------------------------------------------------------ world setup (once per world)
ServerEvents.loaded(event => {
  const server = event.server
  server.runCommandSilent('scoreboard objectives add wf dummy')
  if (server.persistentData.getBoolean('wf_init')) return
  ;[
    'doDaylightCycle false',      // eternal dusk until Stage III
    'doWeatherCycle false',
    'doMobSpawning false',        // no mob farms: mob materials come from the Life line
    'doInsomnia false',
    'doTraderSpawning false',
    'doPatrolSpawning false',
    'waterSourceConversion false' // no infinite water: Flow line matters
  ].forEach(rule => server.runCommandSilent('gamerule ' + rule))
  server.runCommandSilent('time set 12800')
  server.runCommandSilent('weather clear')
  server.persistentData.putBoolean('wf_init', true)
})

// ------------------------------------------------------------------ placement bans
// Plants that would turn into free farms. Items can still exist (kelp from the Planter is dried and used).
const WF_UNPLACEABLE = ['minecraft:kelp', 'minecraft:sugar_cane', 'minecraft:bamboo', 'minecraft:cactus']
BlockEvents.placed(event => {
  const id = event.block.id
  if (WF_UNPLACEABLE.includes(id) || event.block.hasTag('minecraft:saplings')) {
    if (event.player) event.player.setStatusMessage(Text.of('The station has no soil for that yet.').color(0xAA88FF))
    event.cancel()
  }
})

// ------------------------------------------------------------------ Stage visuals: rock rings
// Rules from the design doc: only into air, below the build plane, outside the reserved radius,
// worthless blocks. Placed progressively so it reads as the world forming.
const WF_RINGS = {
  1: { inner: 36, outer: 52, top: -8, depth: 7, block: 'worldforge:barren_rock' }
}
const WF_PER_TICK = 400

function wfNoise(x, z, seed) {
  let h = (x * 374761393 + z * 668265263 + seed * 2147483647) | 0
  h = (h ^ (h >>> 13)) * 1274126177 | 0
  return ((h ^ (h >>> 16)) >>> 0) / 4294967295
}

function wfFindCore(server) {
  const level = server.getLevel('minecraft:overworld')
  for (const e of level.getEntities()) {
    if (e.type == 'minecraft:marker' && e.tags.contains('wf_core')) return { level: level, x: Math.floor(e.x), y: Math.floor(e.y), z: Math.floor(e.z) }
  }
  return null
}

function wfBuildRing(server, stage) {
  const ring = WF_RINGS[stage]
  const core = wfFindCore(server)
  if (!ring || !core) { server.tell(Text.red('[World Forge] Forge Core marker not found; ring skipped.')); return }
  const positions = []
  for (let dx = -ring.outer; dx <= ring.outer; dx++) {
    for (let dz = -ring.outer; dz <= ring.outer; dz++) {
      const r = Math.sqrt(dx * dx + dz * dz)
      if (r < ring.inner || r > ring.outer) continue
      const n = wfNoise(dx, dz, stage)
      // thicker in the middle of the band, ragged at the edges
      const mid = 1 - Math.abs((r - ring.inner) / (ring.outer - ring.inner) * 2 - 1)
      const thick = Math.max(1, Math.round(ring.depth * mid * (0.6 + 0.4 * n)))
      if (mid < 0.15 && n < 0.5) continue
      for (let dy = 0; dy < thick; dy++) positions.push([core.x + dx, core.y + ring.top - dy, core.z + dz, r])
    }
  }
  positions.sort((a, b) => a[3] - b[3]) // grow outward from the inner edge
  let i = 0
  const step = () => {
    const end = Math.min(i + WF_PER_TICK, positions.length)
    for (; i < end; i++) {
      const p = positions[i]
      const b = core.level.getBlock(p[0], p[1], p[2])
      if (b.id == 'minecraft:air') b.set(ring.block)
    }
    if (i < positions.length) server.scheduleInTicks(1, step)
    else server.tell(Text.gold('[Station log] A ring of rock now circles the station.'))
  }
  step()
}

ServerEvents.commandRegistry(event => {
  const { commands: Commands, arguments: Arguments } = event
  event.register(Commands.literal('worldforge')
    .requires(src => src.hasPermission(2))
    .then(Commands.literal('ring')
      .then(Commands.argument('stage', Arguments.INTEGER.create(event))
        .executes(ctx => {
          const server = ctx.source.server, stage = Arguments.INTEGER.getResult(ctx, 'stage')
          // Completed Forge stages: read by worldforge_logic.js (Collector cap, Forge diagnosis).
          if (stage > server.persistentData.getInt('wf_stage')) server.persistentData.putInt('wf_stage', stage)
          wfBuildRing(server, stage)
          return 1
        }))))
})
