// TEST ONLY (texture thread): screenshots into screenshots/textest_<k>.png on a schedule matching zz_tex_test_server.js, then quits.
const TT_Screenshot = Java.loadClass('net.minecraft.client.Screenshot')
let ttTick = 0
ClientEvents.tick(e => {
  let mc = Client
  if (!mc.player) return
  ttTick++
  if (ttTick == 200) mc.options.hideGui = true
  if (ttTick >= 360 && (ttTick - 360) % 120 == 0 && (ttTick - 360) / 120 < 9) ttShot(mc, (ttTick - 360) / 120)
  if (ttTick == 1500) { console.info('[TEXTEST] all shots done'); mc.stop() }
})
function ttShot(mc, k) { TT_Screenshot.grab(mc.gameDirectory, 'textest_' + k + '.png', mc.getMainRenderTarget(), m => console.info('[TEXTEST] shot ' + k)) }
