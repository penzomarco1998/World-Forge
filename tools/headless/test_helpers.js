// TEST ONLY (slice01 load test, 2026-12-09). Lives only in slice01-test-server, never in the repo.
const T_CompoundTag = Java.loadClass('net.minecraft.nbt.CompoundTag')
function tLog(m) { console.info('[WT] ' + m) }
function tLv(server) { return server.getLevel('minecraft:overworld') }
function tGt(server) { return Number(tLv(server).levelData.gameTime) }
function tM(server, p) { return CustomMachine.of(tLv(server).getBlock(p[0], p[1], p[2])) }
function tStamp(st) { try { let d = st.customData; return d && d.contains('wf_t') ? Number(d.getLong('wf_t')) : null } catch (e) { return 'ERR ' + e } }
function tStack(st) {
  if (!st || st.isEmpty()) return 'empty'
  let s = tStamp(st)
  return String(st.id) + ' x' + st.count + (s === null ? '' : ' wf_t=' + s)
}
function tCharge(gt, n) {
  let st = Item.of('worldforge:crust_charge', n || 1)
  let tag = new T_CompoundTag(); tag.putLong('wf_t', gt); st.customData = tag
  return st
}
function tState(server, name, p, slots, tanks) {
  try {
    let m = tM(server, p), be = m.blockEntity
    let s = `${name} @${p} status=${m.status} msg="${be.message.string}"`
    for (let slot of (slots || [])) s += ` ${slot}=${tStack(m.getItemStored(slot))}`
    for (let t of (tanks || [])) { let f = m.getFluidStored(t); s += ` ${t}=${f.amount}mB` }
    s += ` data=${m.data}`
    tLog(s)
  } catch (e) { tLog(name + ' stateERR ' + e) }
}
function tSeq(server, steps) {
  let t = 0
  steps.forEach(s => { t += s[0]; let fn = s[1]; server.scheduleInTicks(Math.max(1, t), () => { try { fn() } catch (e) { tLog('stepERR ' + e) } }) })
}
function tRun(server, cmd) { server.runCommandSilent(cmd) }
function tMachine(server, p, id) { tRun(server, `setblock ${p[0]} ${p[1]} ${p[2]} custommachinery:custom_machine_block{machineID:"${id}"} replace`) }
