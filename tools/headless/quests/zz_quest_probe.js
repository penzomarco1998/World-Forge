// TEST ONLY: /wfq prints FTB Quests state for every online player: [QQ]|done|<chapter>|<key-less id>|<title>
// plus a summary of quests that are startable but not complete ("avail").
ServerEvents.commandRegistry(event => {
  const { commands: C } = event
  event.register(C.literal('wfq').requires(s => s.hasPermission(2)).executes(ctx => {
    try {
    let SQF = Java.loadClass('dev.ftb.mods.ftbquests.quest.ServerQuestFile')
    let file = SQF.INSTANCE
    ctx.source.server.players.forEach(p => {
      let data = file.getTeamData(p).orElse(null)
      if (!data) { console.info('[QQ]nodata ' + p.username); return }
      let done = 0, total = 0, avail = []
      file.getAllChapters().forEach(ch => ch.getQuests().forEach(q => {
        total++
        let c = data.isCompleted(q)
        if (c) done++
        else if (data.areDependenciesComplete(q)) avail.push(q.getQuestChapter().getCodeString() + ':' + q.getCodeString() + ':' + q.getTitle().getString())
        console.info('[QQ]|' + (c ? 'done' : (data.areDependenciesComplete(q) ? 'open' : 'lock')) + '|' + q.getQuestChapter().getCodeString() + '|' + q.getCodeString() + '|' + q.getTitle().getString())
      }))
      console.info('[QQ]summary ' + p.username + ' ' + done + '/' + total + ' avail=' + avail.length)
      avail.forEach(a => console.info('[QQ]avail ' + a))
    })
    } catch (e) { console.info('[QQ]ERR ' + e + ' ' + (e.stack || '')) }
    return 1
  }))
})
