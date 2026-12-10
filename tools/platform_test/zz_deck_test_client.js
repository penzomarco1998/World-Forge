// TEST ONLY (platform thread): when the server moves the player (zz_deck_test_server.js), right-clicks the block in
// the crosshair with the Deck Layer (sneaking on the 2nd spot), screenshots decktest_<k>.png, quits after the overview.
const DT_Screenshot = Java.loadClass('net.minecraft.client.Screenshot')
const DT_Hand = Java.loadClass('net.minecraft.world.InteractionHand')
const DT_N = 5
let dtLast = null, dtStep = -1, dtMoves = 0, dtTick = 0
ClientEvents.tick(e => {
  let mc = Client
  if (!mc.player) return
  dtTick++
  if (dtTick == 20) { mc.options.pauseOnLostFocus = false; try { mc.getWindow().setWindowed(1600, 900) } catch (err) { console.info('[DECKTEST] window ' + err) } }
  let p = mc.player.position()
  if (dtLast && dtTick > 120 && p.distanceTo(dtLast) > 0.3) { dtStep = 0; dtMoves++ }
  // spot 3 and 4 share a position: the 4th click is timed from the 3rd
  if (dtMoves == 3 && dtStep == 100) { dtStep = 0; dtMoves = 4 }
  dtLast = p
  if (dtStep < 0) return
  dtStep++
  let k = dtMoves - 1
  try {
    if (k == 1 && dtStep == 5) mc.options.keyShift.setDown(true)
    if (dtStep == 25 && k < DT_N) {
      let hit = mc.hitResult
      console.info('[DECKTEST] click ' + k + ' hit ' + (hit ? hit.getType() + ' ' + hit.getBlockPos() + ' ' + hit.getDirection() : 'none'))
      if (hit && String(hit.getType()) == 'BLOCK') mc.gameMode.useItemOn(mc.player, DT_Hand.MAIN_HAND, hit)
    }
    if (dtStep == 45) mc.options.keyShift.setDown(false)
    if (dtStep == 60) DT_Screenshot.grab(mc.gameDirectory, 'decktest_' + k + '.png', mc.getMainRenderTarget(), m => console.info('[DECKTEST] shot ' + k))
    if (k >= DT_N && dtStep == 90) { console.info('[DECKTEST] client done'); mc.stop() }
  } catch (err) { console.info('[DECKTEST] error ' + err); dtStep = -1 }
})
