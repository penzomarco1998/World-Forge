// TEST ONLY (station thread): screenshots/stour_<k>.png 3 s after each teleport made by zz_station_tour_server.js.
// Quits after the 9th.
const ST_Screenshot = Java.loadClass('net.minecraft.client.Screenshot')
let stLast = null, stWait = -1, stShots = 0, stTick = 0
ClientEvents.tick(e => {
  let mc = Client
  if (!mc.player) return
  stTick++
  if (stTick == 20) { mc.options.pauseOnLostFocus = false; mc.options.hideGui = true; try { mc.getWindow().setWindowed(1600, 900) } catch (err) { console.info('[STOUR] window ' + err) } }
  let p = mc.player.position()
  if (stLast && stTick > 150 && p.distanceTo(stLast) > 3) stWait = 60
  stLast = p
  if (stWait > 0 && --stWait == 0) {
    let k = stShots++
    ST_Screenshot.grab(mc.gameDirectory, 'stour_' + k + '.png', mc.getMainRenderTarget(), m => console.info('[STOUR] shot ' + k))
    if (k == 8) stWait = -2
  }
  if (stWait == -2 && stShots >= 9) stWait = -100
  if (stWait <= -100 && --stWait == -200) { console.info('[STOUR] all shots done'); mc.stop() }
})
