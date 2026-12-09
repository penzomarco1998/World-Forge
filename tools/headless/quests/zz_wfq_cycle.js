// TEST ONLY: /wfqcycle <stage> <n> runs the Forge cycle bookkeeping n times (what each finished Core cycle calls).
ServerEvents.commandRegistry(event => {
  const { commands: C, arguments: A } = event
  event.register(C.literal('wfqcycle').requires(s => s.hasPermission(2))
    .then(C.argument('st', A.INTEGER.create(event)).then(C.argument('n', A.INTEGER.create(event)).executes(ctx => {
      let st = A.INTEGER.getResult(ctx, 'st'), n = A.INTEGER.getResult(ctx, 'n')
      try { for (let i = 0; i < n; i++) wf2ForgeCycle(ctx.source.server, st) } catch (e) { console.info('[QQ]ERR cycle ' + e) }
      console.info('[QQ]cycle ' + st + ' x' + n + ' wf_stage=' + ctx.source.server.persistentData.getInt('wf_stage'))
      return 1
    }))))
})
