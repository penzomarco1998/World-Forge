// World Forge — form / unform multiblocks (IE-style visuals). Blocks: startup_scripts/worldforge_multiblocks_formed.js.
// form(): called by the structure check in worldforge_logic.js when a machine's structure becomes complete.
//   Every part (not the controller) becomes worldforge:formed_<machine>[piece, facing] and shows its slice of the
//   machine's big model. Pieces keep the part tags, so the machine keeps running.
// unform(): breaking any piece, or the controller, puts the original part blocks back; the broken piece drops
//   its original part, so nothing is lost.
// Model frame (tools/textures/formed.py): front = north. Facing f rotates model offset u to world offset o.

const WF_Direction = Java.loadClass('net.minecraft.core.Direction')
const WF_Integer = Java.loadClass('java.lang.Integer')
const WF_BuiltIn = Java.loadClass('net.minecraft.core.registries.BuiltInRegistries')
const WF_RL = Java.loadClass('net.minecraft.resources.ResourceLocation')

// model -> world
function wfRot(f, x, z) {
  if (f == 'east') return [-z, x]
  if (f == 'south') return [-x, -z]
  if (f == 'west') return [z, -x]
  return [x, z]
}
// world -> model
function wfRotInv(f, x, z) {
  if (f == 'east') return [z, -x]
  if (f == 'south') return [-x, -z]
  if (f == 'west') return [-z, x]
  return [x, z]
}

function wfBlock(id) { return WF_BuiltIn.BLOCK.get(WF_RL.parse(id)) }

function wfFormedState(mid, piece, facing) {
  let block = wfBlock('worldforge:formed_' + mid)
  let st = block.defaultBlockState()
  let def = block.getStateDefinition()
  st = st.setValue(def.getProperty('piece'), WF_Integer.valueOf(piece))
  st = st.setValue(def.getProperty('facing'), WF_Direction.byName(facing))
  return st
}

function wfPieceIndex(cells, mx, my, mz) {
  for (let i = 0; i < cells.length; i++) if (cells[i][0] == mx && cells[i][1] == my && cells[i][2] == mz) return i
  return -1
}

global.WFFormed = {
  form(level, pos, facing, machineId) {
    let mid = String(machineId).replace('worldforge:', '')
    let mb = global.WF_MULTIBLOCKS[mid]
    if (!mb || !wfBlock('worldforge:formed_' + mid)) return
    facing = ['north', 'east', 'south', 'west'].indexOf(String(facing)) >= 0 ? String(facing) : 'north'
    let cells = global.wfFormedCells(mid)
    let parts = global.WF_MB_PARTS
    // Only form if every cell still holds its part (formed pieces of this machine count too).
    for (let c of mb.cells) {
      if (!level.getBlockState(pos.offset(c[0], c[1], c[2])).hasTag(parts[c[3]].tag)) return
    }
    for (let c of mb.cells) {
      let m = wfRotInv(facing, c[0], c[2])
      let i = wfPieceIndex(cells, m[0], c[1], m[1])
      if (i < 0) { console.warn(`[World Forge] formed ${mid}: no piece for ${c}`); continue }
      level.setBlock(pos.offset(c[0], c[1], c[2]), wfFormedState(mid, i, facing), 3)
    }
  },

  // Restore every formed piece of the machine whose controller is at ctrl. skip = a BlockPos left alone
  // (the piece being broken: the game removes it).
  unform(level, ctrl, mid, skip) {
    let mb = global.WF_MULTIBLOCKS[mid]
    if (!mb) return
    let formedId = 'worldforge:formed_' + mid
    for (let c of mb.cells) {
      let p = ctrl.offset(c[0], c[1], c[2])
      if (skip && p.equals(skip)) continue
      let st = level.getBlockState(p)
      if (String(st.getBlock().builtInRegistryHolder().key().location()) != formedId) continue
      level.setBlock(p, wfBlock(global.WF_MB_PARTS[c[3]].block).defaultBlockState(), 3)
    }
  },
}

function wfPieceInfo(state) {
  let def = state.getBlock().getStateDefinition()
  return { piece: Number(state.getValue(def.getProperty('piece'))), facing: String(state.getValue(def.getProperty('facing')).getSerializedName()) }
}

BlockEvents.broken(event => {
  let block = event.block
  let id = String(block.id)
  let level = block.level
  if (id.startsWith('worldforge:formed_')) {
    let mid = id.substring('worldforge:formed_'.length)
    let mb = global.WF_MULTIBLOCKS[mid]
    if (!mb) return
    let info = wfPieceInfo(block.blockState)
    let u = global.wfFormedCells(mid)[info.piece]
    if (!u) return
    let o = wfRot(info.facing, u[0], u[2])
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
