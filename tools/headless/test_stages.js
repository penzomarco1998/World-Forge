// TEST ONLY: Stages II-V headless checks. Never ships.
const O = [1000, 100, 1000] // test origin (overworld, forceloaded)
function P(dx, dy, dz) { return [O[0] + dx, O[1] + dy, O[2] + dz] }
function tFill(server, p, tank, fluid, mb) { tM(server, p).addFluidToTank(tank, Fluid.of(fluid, mb), false) }
function tPut(server, p, slot, item, n) { tM(server, p).setItemStored(slot, Item.of(item, n)) }
function tMotor(server, p, rpm, facing) { tRun(server, `setblock ${p[0]} ${p[1]} ${p[2]} create:creative_motor[facing=${facing || 'up'}]{ScrollValue:${rpm}}`) }
function tS(server, name, p, slots, tanks) { tState(server, name, p, slots, tanks) }

ServerEvents.commandRegistry(event => {
  const { commands: Commands } = event
  const run = (name, fn) => Commands.literal(name).executes(c => { try { fn(c.source.server) } catch (e) { tLog(name + ' ERR ' + e + (e.stack ? ' ' + e.stack : '')) } return 1 })
  event.register(Commands.literal('wt2')
    .then(run('setup', server => {
      tRun(server, 'forceload add 960 960 1060 1060')
      tRun(server, `fill ${O[0] - 30} ${O[1] - 1} ${O[2] - 30} ${O[0] + 30} ${O[1] - 1} ${O[2] + 30} minecraft:smooth_stone`)
      tRun(server, `kill @e[type=minecraft:marker,tag=wf_core]`)
      tRun(server, `summon minecraft:marker ${O[0]} ${O[1]} ${O[2]} {Tags:["wf_core"]}`)
      tLog('setup done')
    }))
    .then(run('tower', server => {
      let T = P(5, 0, 0)
      tMachine(server, T, 'worldforge:fractional_tower'); tMotor(server, P(5, -1, 0), 64)
      for (let i = 1; i <= 4; i++) tRun(server, `setblock ${T[0]} ${T[1] + i} ${T[2]} worldforge:tower_section`)
      tSeq(server, [
        [5, () => { tS(server, 'tower-empty', T, [], ['flux', 'heat']); tFill(server, T, 'flux', 'worldforge:void_flux', 4000); tFill(server, T, 'heat', 'worldforge:residual_heat', 1000) }],
        [205, () => tS(server, 'tower-2cycles(expect W500 B200 V200 M200)', T, [], ['flux', 'heat', 'water', 'brine', 'vapor', 'magma'])],
        [1, () => tFill(server, T, 'coolant', 'worldforge:cold_vapor', 1000)],
        [200, () => tS(server, 'tower-cooled(+2 cycles x1.5: W+750 B+300 V+300 M+300)', T, [], ['flux', 'heat', 'coolant', 'water', 'brine', 'vapor', 'magma'])],
        [1, () => { tRun(server, `setblock ${T[0]} ${T[1] + 1} ${T[2]} air`) }],
        [120, () => tS(server, 'tower-no-sections', T, [], [])]
      ])
    }))
    .then(run('machines', server => {
      let S = P(-5, 0, 0), L = P(-5, 0, 4), C = P(-5, 0, 8), V = P(-5, 0, 12), F = P(-5, 0, -4)
      ;[[S, 'lode_smelter'], [L, 'leaching_vat'], [C, 'spore_culturer'], [V, 'vapor_condenser'], [F, 'charge_former']].forEach(x => {
        tMachine(server, x[0], 'worldforge:' + x[1]); tMotor(server, [x[0][0], x[0][1] - 1, x[0][2]], 64) })
      tSeq(server, [
        [5, () => {
          tPut(server, S, 'ore', 'create:crushed_raw_iron', 4); tPut(server, S, 'fuel', 'worldforge:biofuel', 4)
          tPut(server, L, 'in1', 'worldforge:ferrous_lode', 2); tFill(server, L, 'brine', 'worldforge:brine', 1000); tFill(server, L, 'acid', 'worldforge:spore_acid', 500)
          tPut(server, C, 'biomass', 'worldforge:biomass', 4); tFill(server, C, 'water', 'minecraft:water', 1000)
          tFill(server, V, 'vapor', 'worldforge:vapor', 400)
          tPut(server, F, 'mold', 'worldforge:charge_mold', 1); tPut(server, F, 'in1', 'worldforge:forged_stone', 2)
          tFill(server, F, 'f1', 'minecraft:water', 1000); tFill(server, F, 'f2', 'minecraft:lava', 1000)
        }],
        [260, () => {
          tS(server, 'smelter(expect 4 iron, 500 heat)', S, ['ore', 'fuel', 'out1'], ['heat'])
          tS(server, 'leach(expect gold route x2)', L, ['in1', 'out1', 'out2', 'out3'], ['brine', 'acid'])
          tS(server, 'culturer(expect 100 acid)', C, ['biomass'], ['water', 'acid'])
          tS(server, 'vapcond(expect B100+ W100+)', V, [], ['vapor', 'breath', 'water'])
          tS(server, 'former(expect 2 flow charges stamped)', F, ['mold', 'in1', 'out1'], ['f1', 'f2'])
        }]
      ])
    }))
    .then(run('air', server => {
      let A = P(10, 0, 5), Q = P(12, 0, 5), R = P(14, 0, 5), V = P(16, 0, 5)
      tMachine(server, A, 'worldforge:atmospheric_condenser'); tMotor(server, P(10, -1, 5), 64)
      tMachine(server, Q, 'worldforge:charge_collector')
      tMachine(server, R, 'worldforge:resonance_chamber'); tMotor(server, P(14, -1, 5), 128)
      tMachine(server, V, 'worldforge:cultivation_vat'); tMotor(server, P(16, -1, 5), 64)
      tSeq(server, [
        [5, () => {
          tFill(server, A, 'vapor', 'worldforge:vapor', 2000); tFill(server, A, 'flux', 'worldforge:void_flux', 2000); tPut(server, A, 'fins', 'worldforge:condenser_fin', 2)
          tPut(server, R, 'in1', 'minecraft:quartz', 2); tPut(server, R, 'in2', 'minecraft:redstone', 4); tPut(server, R, 'storm', 'worldforge:storm_charge', 2); tFill(server, R, 'cold', 'worldforge:cold_vapor', 500)
          tPut(server, V, 'in1', 'minecraft:dirt', 2); tPut(server, V, 'in2', 'worldforge:biomass', 4); tPut(server, V, 'in3', 'worldforge:grove_spore', 2)
          tFill(server, V, 'breath', 'worldforge:breath', 1000); tFill(server, V, 'acid', 'worldforge:spore_acid', 1000); tFill(server, V, 'water', 'minecraft:water', 2000)
        }],
        [215, () => {
          tS(server, 'atmo x2 fins (expect 2 cycles: breath 600 cold 200)', A, ['fins'], ['vapor', 'flux', 'breath', 'cold'])
          tS(server, 'charge-collector (station: 1 per 15 cycles)', Q, ['out'], [])
          tS(server, 'resonance (expect 1 crystal per 200t at 128rpm)', R, ['in1', 'in2', 'storm', 'out'], ['cold'])
          tS(server, 'cult-vat (soil x2 then grow)', V, ['in1', 'in2', 'in3', 'out1', 'out2'], ['water', 'breath', 'acid'])
        }],
        [1, () => tRun(server, `setblock ${A[0]} ${A[1] + 3} ${A[2]} minecraft:stone`)],
        [110, () => tS(server, 'atmo-roofed (expect sky error)', A, [], [])]
      ])
    }))
    .then(run('turbine', server => {
      let T = P(0, 0, -10)
      tMachine(server, T, 'worldforge:flux_turbine')
      tRun(server, `setblock ${T[0]} ${T[1] + 1} ${T[2]} create:shaft[axis=y]`)
      tSeq(server, [
        [5, () => { tFill(server, T, 'flux', 'worldforge:void_flux', 4000) }],
        [100, () => { tS(server, 'turbine 0 stators (100t: -125 mB)', T, ['stator'], ['flux']); tPut(server, T, 'stator', 'worldforge:turbine_stator', 3) }],
        [100, () => { tS(server, 'turbine 3 stators (100t: -225 mB)', T, ['stator'], ['flux'])
          let sh = tLv(server).getBlock(T[0], T[1] + 1, T[2]).entity; tLog('shaft speed=' + sh.getSpeed() + ' cap=' + sh.capacity) }]
      ])
    }))
    .then(run('vat', server => {
      let V = P(0, 0, 10); server.persistentData.putInt('wf_stage', 1)
      tMachine(server, V, 'worldforge:specimen_vat'); tMotor(server, P(-1, 0, 10), 64, 'east')
      tSeq(server, [
        [5, () => { tPut(server, V, 'template', 'worldforge:specimen_bovine', 1); tPut(server, V, 'biomass', 'worldforge:biomass', 16)
          tFill(server, V, 'acid', 'worldforge:spore_acid', 1000); tFill(server, V, 'flux', 'worldforge:void_flux', 1000) }],
        [620, () => { tS(server, 'vat after 1 cycle (expect cow above)', V, ['template', 'biomass'], ['acid', 'flux'])
          let n = 0; tLv(server).getEntities().forEach(e => { if (e.tags.contains('wf_specimen')) { n++; tLog('specimen ' + e.type + ' tags=' + e.tags) } }); tLog('specimens=' + n) }],
        [620, () => tS(server, 'vat 2nd cycle (expect still-alive error)', V, [], [])]
      ])
    }))
    .then(run('cobble', server => {
      let c = P(20, 0, -10)
      tRun(server, `fill ${c[0] - 1} ${c[1]} ${c[2] - 1} ${c[0] + 12} ${c[1] + 2} ${c[2] + 1} minecraft:glass`)
      tRun(server, `fill ${c[0]} ${c[1] + 1} ${c[2]} ${c[0] + 11} ${c[1] + 1} ${c[2]} air`)
      tRun(server, `setblock ${c[0]} ${c[1] + 1} ${c[2]} minecraft:lava`)
      tRun(server, `setblock ${c[0] + 11} ${c[1] + 1} ${c[2]} minecraft:water`)
      tSeq(server, [[200, () => {
        let found = {}
        for (let dx = 0; dx <= 11; dx++) { let id = String(tLv(server).getBlock(c[0] + dx, c[1] + 1, c[2]).id); found[id] = (found[id] || 0) + 1 }
        tLog('cobble channel: ' + JSON.stringify(found))
      }]])
    }))
    .then(run('forge', server => {
      // Stage II with fast refill: feeds the Core each cycle; /tick sprint to run it.
      server.persistentData.putInt('wf_stage', 1)
      let K = P(0, 0, 0)
      tMachine(server, K, 'worldforge:forge_core'); tMotor(server, P(0, -1, 0), 128)
      let feed = () => {
        let st = server.persistentData.getInt('wf_stage') + 1
        if (st > 5) st = 6
        let d = st <= 5 ? WF_FORGE[st] : { items: WF_UPKEEP.items, fluids: WF_UPKEEP.fluids, charge: null }
        let slotOf = { 'worldforge:forged_stone': 'a', 'worldforge:ferrous_lode': 'b', 'worldforge:cupric_lode': 'c', 'worldforge:pale_lode': 'd',
          'worldforge:storm_charge': 'e', 'worldforge:living_soil': 'f', 'worldforge:biomass': 'g', 'worldforge:resonant_crystal': 'h' }
        let m = tM(server, K)
        d.items.forEach(x => m.setItemStored(slotOf[x[0]], Item.of(x[0], x[1])))
        d.fluids.forEach(f => m.setFluidStored(f[0], Fluid.of(f[1], f[2])))
        if (d.charge) m.setItemStored('charge', wf2Stamp(tLv(server), d.charge))
      }
      server.persistentData.putInt('wf_t_feed', 1)
      let loop = () => { if (server.persistentData.getInt('wf_t_feed') != 1) return; try { feed() } catch (e) { tLog('feedERR ' + e) } server.scheduleInTicks(590, loop) }
      tSeq(server, [[5, () => { loop() }], [40, () => tS(server, 'core after feed', K, ['a', 'b', 'c', 'd', 'charge'], ['water', 'magma', 'breath'])]])
    }))
    .then(run('stopfeed', server => server.persistentData.putInt('wf_t_feed', 0)))
    .then(run('core', server => tS(server, 'core', P(0, 0, 0), ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'charge', 'dross_out'], ['water', 'magma', 'breath'])))
    .then(run('stage', server => tLog('wf_stage=' + server.persistentData.getInt('wf_stage') + ' p2=' + server.persistentData.getInt('wf_forge_2_p') +
      ' p3=' + server.persistentData.getInt('wf_forge_3_p') + ' p4=' + server.persistentData.getInt('wf_forge_4_p') + ' p5=' + server.persistentData.getInt('wf_forge_5_p') +
      ' upkeep=' + server.persistentData.getInt('wf_upkeep_streak') + ' r=' + server.persistentData.getInt('wf_world_r') + ' queue=' + wfwQueue.length)))
    .then(run('frag', server => {
      server.persistentData.putInt('wf_stage', 3); server.persistentData.putBoolean('wf_frag_shelf', false)
      tRun(server, 'execute in worldforge:drowned_shelf run forceload add -24 -24 24 24'); tRun(server, 'execute in worldforge:drowned_shelf run fill -20 50 -20 20 70 20 air')
      let A = P(-10, 0, -10)
      tMachine(server, A, 'worldforge:rift_anchor')
      tSeq(server, [
        [5, () => { tPut(server, A, 'key', 'worldforge:rift_key_shelf', 1); tPut(server, A, 'in1', 'worldforge:pale_lode', 8); tPut(server, A, 'in2', 'worldforge:forged_stone', 16)
          tFill(server, A, 'f1', 'minecraft:water', 4000); tFill(server, A, 'f2', 'minecraft:lava', 1000) }],
        [220, () => { tS(server, 'anchor after open', A, ['key', 'in1', 'in2'], ['f1', 'f2']); tLog('shelf open=' + server.persistentData.getBoolean('wf_frag_shelf')) }],
        [60, () => { let lv = server.getLevel('worldforge:drowned_shelf')
          tLog('shelf blocks: 0,61,0=' + lv.getBlock(0, 61, 0).id + ' 6,60,6=' + lv.getBlock(6, 60, 6).id + ' -6,60,-6=' + lv.getBlock(-6, 60, -6).id + ' 0,58,3=' + lv.getBlock(0, 58, 3).id)
          let W = [6, 61, 6]; tRun(server, `execute in worldforge:drowned_shelf run setblock 6 61 6 custommachinery:custom_machine_block{machineID:"worldforge:deep_brine_well"}`)
          let S = [6, 61, -6]; tRun(server, `execute in worldforge:drowned_shelf run setblock 6 61 -6 custommachinery:custom_machine_block{machineID:"worldforge:rift_link_send"}`)
          tRun(server, `execute in worldforge:drowned_shelf run setblock 5 61 -6 create:fluid_pipe`)
        }],
        [10, () => { let lv = server.getLevel('worldforge:drowned_shelf')
          let S = CustomMachine.of(lv.getBlock(6, 61, -6)); S.setItemStored('key', Item.of('worldforge:rift_key')); S.addFluidToTank('flux', Fluid.of('worldforge:void_flux', 1000), false)
          S.addFluidToTank('fluid', Fluid.of('worldforge:deep_brine', 2000), false); S.setItemStored('items', Item.of('minecraft:diamond', 20))
          let Rc = P(-12, 0, -10); tMachine(server, Rc, 'worldforge:rift_link_receive')
        }],
        [10, () => tPut(server, P(-12, 0, -10), 'key', 'worldforge:rift_key', 1)],
        [100, () => { let lv = server.getLevel('worldforge:drowned_shelf')
          tLog('well: ' + CustomMachine.of(lv.getBlock(6, 61, 6)).getFluidStored('brine').amount + ' mB (expect ~100 per 100t) status=' + CustomMachine.of(lv.getBlock(6, 61, 6)).status)
          let S = CustomMachine.of(lv.getBlock(6, 61, -6)); tLog('sender status=' + S.status + ' msg=' + S.blockEntity.message.string + ' flux=' + S.getFluidStored('flux').amount + ' fluid=' + S.getFluidStored('fluid').amount + ' items=' + S.getItemStored('items'))
          tS(server, 'receiver', P(-12, 0, -10), ['items'], ['fluid'])
        }]
      ])
    }))
    .then(run('genesis', server => {
      server.persistentData.putInt('wf_stage', 4); server.persistentData.putInt('wf_forge_5_p', 39)
      let t0 = Date.now(); wf2CompleteStage(server, 5); tLog('genesis call ms=' + (Date.now() - t0))
    }))
  )
})
ServerEvents.commandRegistry(event => {
  event.register(event.commands.literal('wtanchor').executes(c => {
    let server = c.source.server, b = tLv(server).getBlock(990, 100, 990)
    let m = CustomMachine.of(b)
    tLog('anchor id=' + m.getId() + ' key=' + m.getItemStored('key').id + ' frag=' + wfFragByKey(String(m.getItemStored('key').id)) + ' open=' + wfFragOpen(server, 'shelf'))
    let fake = { username: 'Nobody' }
    tLog('travel result=' + wfRiftTravel(server, fake, b) + ' anchorpos=' + server.persistentData.getString('wf_anchor_pos'))
    return 1
  }))
})
