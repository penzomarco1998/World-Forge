// TEST ONLY (platform thread): when the server puts the player on one of the click spots (zz_deck_test_server.js),
// right-clicks the block in the crosshair with the Deck Layer (sneaking on spot 1), screenshots decktest_<k>.png;
// spot 5 is the overview, after which the client quits. Never ship this file.
const DT_Screenshot = Java.loadClass('net.minecraft.client.Screenshot')
const DT_Hand = Java.loadClass('net.minecraft.world.InteractionHand')
const DX = 700, DY = 100, DZ = 700
const DT_SPOTS = [[DX + 2.5, DY + 1, DZ + 1.5], [DX + 1.5, DY + 1, DZ + 0.5], [DX + 0.5, DY + 1, DZ + 1.5],
  [DX + 0.5, DY + 1, DZ + 1.2], [DX + 20.5, DY + 1, DZ + 0.5], [DX + 4.5, DY + 14, DZ + 12.5]]
let dtK = -1, dtStep = -1, dtDone = {}, dtTick = 0
ClientEvents.tick(e => {
  let mc = Client
  if (!mc.player) return
  dtTick++
  if (dtTick == 20) { mc.options.pauseOnLostFocus = false; try { mc.getWindow().setWindowed(1600, 900) } catch (err) { console.info('[DECKTEST] window ' + err) } }
  let p = mc.player
  if (dtStep < 0) DT_SPOTS.forEach((s, k) => {
    if (!dtDone[k] && Math.abs(p.x - s[0]) < 0.05 && Math.abs(p.z - s[2]) < 0.05 && Math.abs(p.y - s[1]) < 0.6) { dtK = k; dtStep = 0; dtDone[k] = true }
  })
  if (dtStep < 0) return
  dtStep++
  let k = dtK
  try {
    if (k == 1 && dtStep == 5) mc.options.keyShift.setDown(true)
    if (dtStep == 25 && k < 5) {
      let hit = mc.hitResult
      console.info('[DECKTEST] click ' + k + ' hit ' + (hit ? hit.getType() + ' ' + hit.getBlockPos() + ' ' + hit.getDirection() : 'none'))
      if (hit && String(hit.getType()) == 'BLOCK') mc.gameMode.useItemOn(mc.player, DT_Hand.MAIN_HAND, hit)
    }
    if (dtStep == 45) mc.options.keyShift.setDown(false)
    if (dtStep == 60) DT_Screenshot.grab(mc.gameDirectory, 'decktest_' + k + '.png', mc.getMainRenderTarget(), m => console.info('[DECKTEST] shot ' + k))
    if (dtStep == 70) { dtStep = -1; if (k == 5) { console.info('[DECKTEST] client done'); mc.stop() } }
  } catch (err) { console.info('[DECKTEST] error ' + err); dtStep = -1 }
})
