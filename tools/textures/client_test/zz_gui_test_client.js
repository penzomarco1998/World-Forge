// TEST ONLY (GUI thread): when the player is moved (zz_gui_test_server.js), right-clicks the machine in the crosshair,
// screenshots the open GUI as screenshots/guitest_<k>.png, closes it. Quits after the last machine. Never ship this.
const GT_Screenshot = Java.loadClass('net.minecraft.client.Screenshot')
const GT_Hand = Java.loadClass('net.minecraft.world.InteractionHand')
const GT_N = 27
let gtLast = null, gtStep = -1, gtShots = 0, gtTick = 0, gtSkips = 0
ClientEvents.tick(e => {
  let mc = Client
  if (!mc.player) return
  gtTick++
  if (gtTick == 20) { mc.options.pauseOnLostFocus = false; try { mc.getWindow().setWindowed(1600, 900) } catch (err) { console.info('[GUITEST] window ' + err) } }
  let p = mc.player.position()
  if (gtLast && gtTick > 200 && p.distanceTo(gtLast) > 1) gtStep = 0
  gtLast = p
  if (gtStep < 0) return
  gtStep++
  try {
    if (gtStep == 25) {
      let hit = mc.hitResult
      console.info('[GUITEST] hit ' + (hit ? hit.getType() : 'none'))
      if (hit && String(hit.getType()) == 'BLOCK') mc.gameMode.useItemOn(mc.player, GT_Hand.MAIN_HAND, hit)
    }
    if (gtStep == 70) {
      if (!mc.screen) { console.info('[GUITEST] no screen, skipped'); gtSkips++; gtStep = -1; return }
      let k = gtShots++
      console.info('[GUITEST] screen ' + k + ' = ' + mc.screen.getTitle().getString())
      GT_Screenshot.grab(mc.gameDirectory, 'guitest_' + k + '.png', mc.getMainRenderTarget(), m => console.info('[GUITEST] shot ' + k))
    }
    if (gtStep == 85) { if (mc.screen) mc.screen.onClose(); gtStep = -1; if (gtShots >= GT_N) gtStep = -1000 }
  } catch (err) { console.info('[GUITEST] error ' + err); gtStep = -1 }
  if (gtShots >= 0 && gtShots + gtSkips >= GT_N && !mc.screen) { gtShots = -999; console.info('[GUITEST] all shots done'); mc.stop() }
})
