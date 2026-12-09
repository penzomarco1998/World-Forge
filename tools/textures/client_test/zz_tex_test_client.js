// TEST ONLY (texture thread): takes screenshots/textest_<k>.png 3 s after each teleport made by zz_tex_test_server.js,
// so client and server never need the same clock. Quits after the 9th.
const TT_Screenshot = Java.loadClass('net.minecraft.client.Screenshot')
let ttLast = null, ttWait = -1, ttShots = 0, ttTick = 0
ClientEvents.tick(e => {
  let mc = Client
  if (!mc.player) return
  ttTick++
  if (ttTick == 20) { mc.options.pauseOnLostFocus = false; mc.options.hideGui = true; try { mc.getWindow().setWindowed(1600, 900) } catch (err) { console.info('[TEXTEST] window ' + err) } }
  let p = mc.player.position()
  if (ttLast && ttTick > 150 && p.distanceTo(ttLast) > 3) ttWait = 60
  ttLast = p
  if (ttWait > 0 && --ttWait == 0) {
    let k = ttShots++
    TT_Screenshot.grab(mc.gameDirectory, 'textest_' + k + '.png', mc.getMainRenderTarget(), m => console.info('[TEXTEST] shot ' + k))
    if (k == 8) ttWait = -2
  }
  if (ttWait == -2 && ttShots >= 9) { ttWait = -100 }
  if (ttWait <= -100 && --ttWait == -200) { console.info('[TEXTEST] all shots done'); mc.stop() }
})
