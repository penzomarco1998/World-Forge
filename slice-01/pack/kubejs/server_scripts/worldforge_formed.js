// World Forge — formed multiblocks: break handling. form/unform + blocks: startup_scripts/worldforge_multiblocks_formed.js.
// form(): called by the structure check in worldforge_logic.js when a machine's structure becomes complete.
//   Every part (not the controller) becomes worldforge:formed_<machine>[piece, facing] and shows its slice of the
//   machine's big model. Pieces keep the part tags, so the machine keeps running.
// unform(): breaking any piece, or the controller, puts the original part blocks back; the broken piece drops
//   its original part, so nothing is lost.

BlockEvents.broken(event => {
  let block = event.block
  let id = String(block.id)
  let level = block.level
  if (id.startsWith('worldforge:formed_')) {
    let mid = id.substring('worldforge:formed_'.length)
    let mb = global.WF_MULTIBLOCKS[mid]
    if (!mb) return
    let info = global.WFFormed.pieceInfo(block.blockState)
    let u = global.wfFormedCells(mid)[info.piece]
    if (!u) return
    let o = global.WFFormed.rot(info.facing, u[0], u[2])
    let ctrl = block.pos.offset(-o[0], -u[1], -o[1])
    global.WFFormed.unform(level, ctrl, mid, block.pos)
    // The broken piece gives back the part it replaced.
    if (!(event.player && event.player.isCreative())) block.popItem(Item.of(global.WF_MB_PARTS[u[3]].block))
    return
  }
  if (id == 'custommachinery:custom_machine_block') {
    try {
      let be = block.entity
      let mid = String(be.getMachine().getId()).replace('worldforge:', '')
      if (global.WF_MULTIBLOCKS[mid]) global.WFFormed.unform(level, block.pos, mid, null)
    } catch (e) { console.warn(`[World Forge] unform on controller break failed: ${e}`) }
  }
})
