// World Forge — expandable station platform. Design: docs/platform.md. Items: startup_scripts/worldforge_platform.js.
// Pillars: every deck block is made (Forged Stone, so it competes with the Forge for Flux), nothing is free;
// the Deck Layer only removes the grind of placing blocks one by one at the void's edge.

const WF_DECK = {
  MATERIALS: ['worldforge:station_plating', 'worldforge:void_grating'],
  PIER_LEN: 8,   // pier: 3 wide, up to 8 out; each lane stops at the first block in its way
  PAD: 5,        // sneak: 5x5 pad next to the clicked face, fills only empty cells
  COOLDOWN: 8    // ticks
}

ServerEvents.recipes(event => {
  const WF = id => 'worldforge:' + id
  // By hand: 1 Forged Stone = 1 plating. A Mechanical Press doubles it, so automating the deck pays.
  event.shaped(Item.of(WF('station_plating'), 4), ['FF', 'FF'], { F: WF('forged_stone') }).id('worldforge:station_plating_hand')
  event.custom({ type: 'create:pressing', ingredients: [{ item: WF('forged_stone') }],
    results: [{ id: WF('station_plating'), count: 2 }] }).id('worldforge:station_plating_pressing')
  // Grating: plating opened up around a Flux Coil, so the void still "sees through" it.
  event.shaped(Item.of(WF('void_grating'), 4), [' P ', 'PCP', ' P '], { P: WF('station_plating'), C: WF('flux_coil') })
    .id('worldforge:void_grating')
  event.shapeless(WF('station_plating'), [WF('void_grating')]).id('worldforge:void_grating_back')
  event.shaped(WF('deck_layer'), ['AFA', ' C ', ' S '], {
    A: 'create:andesite_alloy', F: WF('forged_stone'), C: WF('flux_coil'), S: 'minecraft:stick' }).id('worldforge:deck_layer')
})

function wfDeckPick(player) {
  // Off-hand material wins (lets the player choose grating), else plating, else grating.
  let off = player.offHandItem
  if (off && WF_DECK.MATERIALS.indexOf(String(off.id)) >= 0) return String(off.id)
  let inv = player.inventory
  for (let id of WF_DECK.MATERIALS)
    for (let i = 0; i < inv.getContainerSize(); i++) if (String(inv.getItem(i).id) == id) return id
  return null
}

function wfDeckCount(player, id) {
  let inv = player.inventory, n = 0
  for (let i = 0; i < inv.getContainerSize(); i++) { let s = inv.getItem(i); if (String(s.id) == id) n += s.count }
  return n
}

function wfDeckTake(player, id, n) {
  let inv = player.inventory
  for (let i = 0; i < inv.getContainerSize() && n > 0; i++) {
    let s = inv.getItem(i)
    if (String(s.id) != id) continue
    let k = Math.min(n, s.count); s.shrink(k); n -= k
  }
}

// Cells to fill, nearest first. dx/dz = outward direction, (px, pz) = perpendicular.
function wfDeckCells(level, o, dx, dz, pad) {
  let px = -dz, pz = dx, cells = []
  let free = (x, z) => level.getBlock(x, o.y, z).id == 'minecraft:air'
  if (pad) {
    let h = Math.floor(WF_DECK.PAD / 2)
    for (let i = 1; i <= WF_DECK.PAD; i++) for (let j = -h; j <= h; j++) {
      let x = o.x + dx * i + px * j, z = o.z + dz * i + pz * j
      if (free(x, z)) cells.push([x, z, i])
    }
  } else {
    for (let j = -1; j <= 1; j++) for (let i = 1; i <= WF_DECK.PIER_LEN; i++) {
      let x = o.x + dx * i + px * j, z = o.z + dz * i + pz * j
      if (!free(x, z)) break
      cells.push([x, z, i])
    }
  }
  cells.sort((a, b) => a[2] - b[2])
  return cells
}

BlockEvents.rightClicked(event => {
  if (String(event.item.id) != 'worldforge:deck_layer') return
  let player = event.player, level = event.level, b = event.block
  let face = String(event.facing).toLowerCase()
  let dir = face
  if (face == 'up' || face == 'down') { // top face: lay the way the player looks (yaw 0 = south, 90 = west)
    let yaw = Number(player.yaw != null ? player.yaw : player.getYRot())
    let q = Math.floor(((yaw % 360) + 360 + 45) / 90) % 4
    dir = ['south', 'west', 'north', 'east'][q]
  }
  let step = { north: [0, -1], south: [0, 1], west: [-1, 0], east: [1, 0] }[dir]
  let msg = null, laid = 0
  if (!step) msg = Text.red('Aim at the edge of the deck')
  else if (player.cooldowns.isOnCooldown(event.item.item)) msg = null
  else {
    let mat = wfDeckPick(player)
    let creative = player.isCreative()
    if (!mat && !creative) msg = Text.red('No Station Plating or Void Grating in your inventory')
    else {
      if (!mat) mat = WF_DECK.MATERIALS[0]
      let cells = wfDeckCells(level, { x: b.x, y: b.y, z: b.z }, step[0], step[1], player.isShiftKeyDown())
      let have = creative ? cells.length : wfDeckCount(player, mat)
      if (cells.length == 0) msg = Text.yellow('Nothing to lay here: the way out is blocked')
      else {
        laid = Math.min(have, cells.length)
        for (let k = 0; k < laid; k++) level.getBlock(cells[k][0], b.y, cells[k][1]).set(mat)
        if (!creative) wfDeckTake(player, mat, laid)
        let name = mat == WF_DECK.MATERIALS[0] ? 'Station Plating' : 'Void Grating'
        msg = laid < cells.length
          ? Text.yellow(`Laid ${laid} ${name}, ran out (${cells.length - laid} more needed)`)
          : Text.green(`Laid ${laid} ${name}`)
        player.cooldowns.addCooldown(event.item.item, WF_DECK.COOLDOWN)
        event.server.runCommandSilent(`playsound minecraft:block.metal.place block @a ${b.x} ${b.y} ${b.z} 1 0.8`)
      }
    }
  }
  if (laid > 0) {
    let pd = event.server.persistentData
    pd.putInt('wf_deck_laid', pd.getInt('wf_deck_laid') + laid)
    wfQuestFlag(event.server, 'wf_q_deck') // worldforge_world.js
  }
  if (msg) player.setStatusMessage(msg)
  event.cancel() // the Deck Layer never places or uses the clicked block itself (EventExit: keep outside try/catch)
})
