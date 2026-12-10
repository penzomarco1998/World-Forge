# World Forge quests, Stage 0 (Wake) and Stage I (Crust). Executed by build_quests.py (shares its helpers).
# Rules: every quest teaches a mechanic or unlocks the next step; tasks are make / build / run, never "bring
# back a block"; rewards are small and never skip a step. Keep quest keys stable (they are the quest ids).
# Station layout and multiblock parts: startup_scripts/worldforge_multiblocks.js (station rebuild).

# ================================================================= STAGE 0 — WAKE
quest('wake', 0, 0, 'Operator, Wake Up', 'Station log, entry 1',
      ['&dOperator. Systems are mostly dark.',
       '',
       'This is a &6World Forge&r station, sent into the void with one job: build a world out of nothing.',
       'The &6Forge Core&r at the centre is dark. The four bays around it, &7CRUST&r, &3FLOW&r, &bAIR&r and &aLIFE&r, are offline.',
       '',
       'The hydroponic beds, the station planter and the condensation tap keep you fed and give a trickle of wood and water.',
       'They keep you alive, not productive. Everything else, you make.',
       '',
       'This book follows the station\'s restart, step by step. Each quest says what to build and why.'],
      [check()], shape='gear', size=2.0)

quest('manual', -2, -2, 'Reading the Station', 'Tools you already have',
      ['Four habits that save hours:',
       '',
       '&eRecipes&r: hover any item and press &eR&r (how to make it) or &eU&r (what it is used for). Machine recipes and',
       'multiblock layouts are in there too.',
       '&ePonder&r: hold &eW&r over a Create item to watch how it works.',
       '&eJade&r: look at a block to see what it is doing. A World Forge machine that stops always says why,',
       'in Jade and in the status light at the top right of its screen.',
       '&eGoggles&r: Engineer\'s Goggles (in the Operator Locker) show speed and stress on every Create part.',
       '',
       'Nothing is hidden behind a wiki. If you are stuck, a machine\'s error message is the first place to look.'],
      [check()], deps=['wake'], shape='square')

quest('locker', -2, 2, 'Operator Locker', 'A head start, not a crutch',
      ['The &6Operator Locker&r next to the lectern holds a small kit: a wrench, goggles, food, some shafts, cogwheels,',
       'andesite alloy, pipes, a little copper and dried kelp.',
       '',
       'Everything in it can be made from what the station produces. It only saves you the first half hour.',
       'Wear the goggles: they show speed and stress on every Create part.'],
      [check()], deps=['wake'], optional=True)

quest('collector', 2, 0, 'What Still Runs', 'The void is not empty',
      ['The &5Void Collector&r on the east pad draws &5Void Flux&r out of open void.',
       '',
       'A Collector is a small multiblock: a &7Machine Frame&r under the controller and a &5Flux Conduit&r on top.',
       'The more open air around and below it, the more Flux it pulls: &e15, 30 or 50 mB/s&r.',
       'It pushes its Flux into any machine, tank or pipe placed against it, so it needs no pump to start.',
       'Two Collectors closer than 4 blocks interfere and both stop. Growing means building out, not packing in.',
       '',
       'Look at the Collector (Jade shows its exposure and output).'],
      [observe('custommachinery:custom_machine_block')], deps=['wake'])

quest('crank', 4, 0, 'Turn the Crank', 'Hands before machines',
      ['The &5Flux Condenser&r sits against the Collector on Pad A and turns 100 mB of Flux into one &5Void Mote&r.',
       'It needs rotation, and for now the only rotation on the station is you: hold right-click on its hand crank.',
       'Cranking costs no hunger, and a crank gives a solid &e1024 SU&r while you hold it.',
       '',
       'The Condenser drops its Motes into a Basin or chest placed against it, or keeps them in its own slot.'],
      [item(W('void_mote'), 8)], deps=['collector'], rewards=[r_item('minecraft:bread', 8)])

quest('inert', 6, -1, 'Matter From Nothing', 'Four Motes, one grain of matter',
      ['Four Motes in a 2x2 grid make one &7Inert Matter&r: the feedstock of everything on this station.',
       'By hand it is wasteful. A Mechanical Press over a Basin does it with two Motes, so build one soon.',
       '',
       'Wood comes from the &2Station Planter&r on the west side: one log every 30 seconds.'],
      [item(W('inert_matter'), 4)], deps=['crank'])

quest('alloy', 8, -2, 'Andesite Alloy', 'Create, from nothing',
      ['2 Inert Matter and 2 Motes, crossed in a 2x2 grid, make &7Andesite Alloy&r. With it: shafts, cogwheels',
       '(shaft + plank), casings (alloy + any log) and a hand crank.',
       '',
       'Every core Create machine on this station has a recipe made from Inert Matter where it used to want iron or',
       'copper. Press &eR&r on a Mechanical Press, a pipe or a fan to see it. Iron and copper recipes stay, and get',
       'cheaper once Stage I gives you metal.'],
      [item('create:andesite_alloy', 8)], deps=['inert'])

quest('press', 10, -2, 'Press and Basin', 'Compacting',
      ['&6Mechanical Press&r: a shaft, an andesite casing and 3 Inert Matter. &6Basin&r: 5 andesite alloy.',
       '',
       'Place the Basin against the Condenser so the Motes fall in, put the Press above it with one block of air between,',
       'and drive the Press from the crank with shafts. Two Motes press into one Inert Matter: twice the hand yield.',
       'Hold &eW&r over the Press to see it work.'],
      [item('create:mechanical_press'), item('create:basin')], deps=['alloy'])

quest('coil', 8, 1, 'Flux Coil', 'Matter that remembers',
      ['Four Motes around one Inert Matter hold a charge: a &5Flux Coil&r. Almost every World Forge machine starts with a few.',
       '',
       'A copper ingot in the middle makes two instead. Copper comes from Cupric Lodes in Stage I.'],
      [item(W('flux_coil'), 4)], deps=['inert'])

quest('turbine', 12, 0, 'Flux Turbine', 'Burn some, build some',
      ['The &5Flux Turbine&r is a single block: 4 Flux Coils, 2 Inert Matter, 2 shafts and an andesite casing.',
       'Put it in the &3FLOW&r bay and pipe Flux to it, or simply place it against a Collector. A Collector fills its',
       'neighbours one after another, so a Condenser on the same Collector drinks first until its tank is full.',
       '',
       'It burns &e25 mB of Flux per second&r to make &e64 RPM (2048 SU)&r.',
       'Every mB you burn is a mB you do not build with. That trade-off follows you for the whole pack.',
       'There are no water wheels, windmills or steam engines on this station.'],
      [machine('flux_turbine')], deps=['press', 'coil'], rewards=[r_item('create:fluid_pipe', 8)])

quest('power', 14, 0, 'Station Power Restored', 'Lights',
      ['Feed the Turbine Flux and let it spin. The first time any Turbine runs, the station lights come back on.',
       '',
       'If it does not start, Jade says why: usually its Flux tank has less than 25 mB.',
       'Pipes need a &6Mechanical Pump&r (cogwheel + pipe) to move Flux; a Turbine against a Collector needs none.'],
      [stage('wf_turbine_online')], deps=['turbine'], shape='hexagon', size=1.5)

quest('let_it_run', 16, -1, 'Let It Run', 'Your hands are free',
      ['Connect the Turbine to the Condenser and the Press with shafts, cogwheels and gearboxes, and stop cranking.',
       '',
       'Goggles show the stress: 2048 SU runs a Condenser (128 SU at 32 RPM), a Press (128 SU) and a lot more.',
       'If you are still clicking, something is not connected.'],
      [item(W('void_mote'), 64)], deps=['power'])

quest('frames', 12, -3, 'Machine Frames', 'Producers are structures',
      ['The machines that make resources out of nothing, the Collectors, the Strata Press and the Planters, are',
       'multiblocks: a controller block inside a frame you build by hand. Everything else is a single block.',
       '&7Machine Frame&r: 4 Inert Matter around 1 Andesite Alloy, makes 4.',
       '',
       'Press &eR&r on a producer to see its full layout. A structure that is not finished says so, and says how many',
       'parts it still needs. There is no wrench step: it forms as soon as it is complete.',
       'The Strata Press needs 12 more frames on top of its laid foundation.'],
      [item(W('machine_frame'), 12)], deps=['alloy'])

quest('conduit', 12, 2, 'Flux Conduit', 'Where the Flux runs',
      ['&5Flux Conduit&r: 4 Inert Matter around 1 Flux Coil, makes 4. Conduits carry Flux through a structure:',
       'every Collector has one on top, the Strata Press one in its roof.'],
      [item(W('flux_conduit'), 4)], deps=['coil'])

quest('edge', 16, 1, 'Edge of Nothing', 'Build outward',
      ['One Collector will not feed a Forge. The second pad, out over the void, is waiting for a second &5Void Collector&r.',
       'Craft one and build its structure: a Machine Frame under the controller, a Flux Conduit on top.',
       '',
       '&eExposure&r: open air in a 7x3x7 box around it, from its floor layer up. Overhangs and thin walkways beat solid floor.',
       '&eSpacing&r: at least 4 blocks from any other Collector.',
       '&eLimit&r: 2 Collectors until the Crust stage is done, 4 in Flow, 6 after, 8 for Genesis.',
       'Past the limit you grow Collectors with Vanes and Tuners, not with more Collectors.'],
      [machine('void_collector')], deps=['power', 'conduit'])

quest('strata_press', 18, 0, 'Strata Press', 'Stage 0 complete',
      ['Inert Matter pressed in layers becomes stone, and stone carries metal.',
       '',
       'Build the &6Strata Press&r in the &7CRUST&r bay: a 3x3 frame base, a frame in each corner, a frame roof with a',
       'Flux Conduit in the middle. The controller shows the layout. It needs &e64 RPM&r and runs faster if you spin it faster.',
       '',
       '&aStage 0 complete.&r Open the &7Crust&r chapter.'],
      [machine('strata_press')], deps=['let_it_run', 'edge', 'frames'], shape='hexagon', size=1.5)

write_chapter('wake', '00_wake', 'Stage 0: Wake', 'minecraft:redstone_lamp',
              ['Restore power to the station from its own production. About 1 to 2 hours.'])

# ================================================================= STAGE I — CRUST
quest('crust', 0, 0, 'Crust', 'Station log: the ground',
      ['&dOperator. Power holds. Now the Forge needs something to build with.',
       '',
       'Stage I is the &7Crust&r line: stone, then metal. Its goal, the first &6Forge stage&r, is a test of rate, not of storage.',
       'Every 40 seconds for 10 minutes the Core wants &76 Forged Stone, 1 Ferrous Lode, 1 Cupric Lode&r and a',
       '&6Crust Charge&r made less than a minute earlier. Everything in this chapter builds toward that line.'],
      [check()], deps=['strata_press'], shape='gear', size=2.0)

quest('forged_stone', 2, 0, 'Forged Stone', 'The first ground',
      ['Put Inert Matter into the Strata Press. 4 Inert Matter press into 3 &7Forged Stone&r and 1 &8Dross&r.',
       '',
       'Forged Stone is this pack\'s stone: tools, furnaces, levers, pistons and every recipe that wanted cobblestone take it.',
       'Keep the Dross. Nothing the Forge makes is waste: Dross feeds the Life line.'],
      [item(W('forged_stone'), 32)], deps=['crust'])

quest('stone_age', 4, -3, 'Stone Age, Skipped', 'Tools without a quarry',
      ['There is no cobblestone here and there never will be. Forged Stone works in its place.',
       'A furnace burns the station\'s logs or, soon, Biofuel.'],
      [item('minecraft:furnace')], deps=['forged_stone'], rewards=[r_item('minecraft:torch', 8)])

quest('andesite', 4, -1.5, 'Andesite From Strata', 'Create, properly',
      ['2 Forged Stone + 1 Inert Matter in the Strata Press give 2 andesite.',
       'The press picks its recipe from what you feed it: Forged Stone and Inert Matter together make andesite,',
       'Inert Matter alone makes Forged Stone.',
       '',
       'Andesite + an iron nugget mixed in a Basin make Andesite Alloy: cheaper than the hand recipe, and automatic.'],
      [item('minecraft:andesite', 8)], deps=['forged_stone'])

quest('ferrous', 4, 0, 'Ferrous Lode', 'Iron, compressed',
      ['2 Forged Stone + 2 Inert Matter + 100 mB Void Flux press into a &7Ferrous Lode&r: iron, packed into strata.',
       'Flux goes into the Press as a fluid. Branch a pipe from your Flux line into it.'],
      [item(W('ferrous_lode'), 4)], deps=['forged_stone'])

quest('cupric', 4, 1.5, 'Cupric Lode', 'Water is short',
      ['2 Forged Stone + 1 Inert Matter + 250 mB Water press into a &6Cupric Lode&r: copper.',
       '',
       'The Condensation Tap gives 600 mB a minute. That is not much, and the Life line wants water too.',
       'A Mechanical Mixer can make more from Flux (see Flux Dew). A real water line comes with Stage II.'],
      [item(W('cupric_lode'), 4)], deps=['forged_stone'])

quest('crusher', 6, -0.75, 'The One Crusher', 'Exactly one crushing step',
      ['A pair of &6Crushing Wheels&r (andesite alloy, Forged Stone and planks) breaks a Lode into 2 crushed ore and sometimes a Dross.',
       'Lodes are the only thing worth crushing here: no gravel, no sand, no dust chains.',
       'The wheels must spin toward each other. Hold &eW&r over them.'],
      [item('create:crushing_wheel', 2)], deps=['andesite', 'ferrous'])

quest('iron', 8, -1.5, 'First Iron', 'Smelt, or wash for nuggets',
      ['Smelt crushed iron in a furnace. Each crushed ore is one ingot.'],
      [item('minecraft:iron_ingot', 16)], deps=['crusher'], rewards=[r_item('sophisticatedstorage:barrel', 2)])

quest('copper', 8, 0, 'Crushed Copper', 'The scarce metal',
      ['Crush Cupric Lodes the same way. Smelt the crushed copper: a copper core doubles a Flux Coil, and copper',
       'sheets and casings open the rest of Create.'],
      [item('create:crushed_raw_copper', 4), item('minecraft:copper_ingot', 8)], deps=['crusher', 'cupric'])

quest('dew', 10, -3, 'Mechanical Mixer', 'Flux Dew',
      ['Press iron ingots into &6iron sheets&r, then build a &6Mechanical Mixer&r over a Basin.',
       '',
       'Mixing 1000 mB Flux with 1 Inert Matter gives 250 mB Water: &eFlux Dew&r. It works. It is expensive.',
       'Use it to bridge the gap until Stage II, and later for pigments, strata and a lot more.'],
      [item('create:iron_sheet', 4), item('create:mechanical_mixer')], deps=['iron'])

quest('fan', 12, -4, 'Bulk Processing', 'Optional: fans',
      ['An &6Encased Fan&r blowing through water washes crushed ore into 9 nuggets. Through a lit campfire it smelts.',
       'Handy for long belts of ore; furnaces work too. Fans need no fuel, only rotation.'],
      [item('create:encased_fan')], deps=['dew'], optional=True)

quest('storage', 10, -1.5, 'Sorted Storage', 'One screen for everything',
      ['Chests everywhere is how stations die. Tom\'s Simple Storage: an &eInventory Connector&r ties barrels and',
       'chests together through cables, a &eStorage Terminal&r shows and sorts them all.',
       'Both are made from planks, chests, iron, copper and strata. No rare parts.'],
      [item('toms_storage:storage_terminal'), item('toms_storage:inventory_connector')],
      deps=['iron'], rewards=[r_item('toms_storage:inventory_cable', 16)])

quest('stator', 10, 0, 'Turbine Stator', 'Grow in place',
      ['One Turbine at 64 RPM cannot run a whole Crust line. Do not build five.',
       'A &5Turbine Stator&r in the Turbine\'s stator slot raises it to 128 RPM (3072 SU) for 30 mB/s of Flux.',
       'Up to three fit, each burning a little more.'],
      [item(W('turbine_stator'))], deps=['iron', 'copper'])

quest('vane', 12, -0.75, 'Collector Vanes', 'Reach into the void',
      ['A &5Collector Vane&r within 3 blocks of a Collector adds &e10 mB/s&r, if it has 8 blocks of open void under it.',
       'A Mk I Collector counts up to 3 Vanes. A Vane between two Collectors counts for the nearer one only.',
       '',
       'Two Collectors with 3 Vanes each make about 160 mB/s: enough for the Crust stage.',
       'Place them and watch the Collector\'s Vane bar fill.'],
      [item(W('collector_vane'), 3), stage('wf_q_vanes')], deps=['iron', 'edge'])

quest('deck', 4, 3, 'Room to Grow', 'The station is only the start',
      ['The station deck ends where the builders stopped. Past the railing there is only void, and you can build on it.',
       '',
       '&7Station Plating&r is pressed from Forged Stone: 4 Forged Stone in a square make 4 by hand,',
       'a &6Mechanical Press&r makes 2 from each one. Every deck block is stone the Forge did not get, so grow on purpose.',
       '',
       'The &eDeck Layer&r lays it for you. Right-click the side of an edge block: a 3-wide pier, up to 8 blocks out.',
       'Sneak for a 5x5 pad. Click the top of an edge block to lay the way you are looking.'],
      [item(W('deck_layer')), stage('wf_q_deck')], deps=['forged_stone'], rewards=[r_item(W('station_plating'), 16)])

quest('grating', 14, -2, 'Walkways Over Nothing', 'Floor the void can see through',
      ['Solid deck under a Collector steals its exposure. &7Void Grating&r does not: Collectors and Vanes treat it as open void.',
       '4 Station Plating around a Flux Coil make 4 Grating. Hold Grating in your off-hand and the Deck Layer lays it instead.',
       '',
       'Piers of Grating out to Collector pads keep every pad at full exposure.'],
      [item(W('void_grating'), 16)], deps=['vane', 'deck'])

quest('planter', 6, 3, 'Dross Has a Use', 'The seed of the Life line',
      ['The &2Cultivation Planter&r in the &aLIFE&r bay feeds on Dross and water and grows &2Biomass&r.',
       'Structure: a 3x3 frame base, a frame in each corner, and a &eGrow Lamp&r (4 Motes + 1 Forged Stone) above the controller.',
       'It needs 32 RPM.'],
      [item(W('grow_lamp')), machine('cultivation_planter')], deps=['forged_stone', 'cupric'])

quest('biofuel', 8, 3, 'Biomass and Biofuel', 'Heat from life',
      ['Compact 4 Biomass into 1 &2Biofuel&r in a Basin under the Press. It burns twice as long as coal,',
       'and 1 Biofuel + 1 stick make 4 torches.'],
      [item(W('biofuel'), 4)], deps=['planter'])

quest('slides', 10, 3, 'Culture Slides', 'Grow something specific',
      ['A &2Culture Slide&r in the Planter\'s slide slot turns Dross + Biomass + water into one thing:',
       '&3Aquatic&r: kelp. &fFibrous&r: string. &aGelatinous&r: slime.',
       'Slides wear out after 64 uses. Without one, the Planter makes Biomass.'],
      [item(W('culture_slide_aquatic')), item(W('culture_slide_fibrous')), item(W('culture_slide_gelatinous'))],
      deps=['biofuel'])

quest('belts', 12, 3, 'Belts at Last', 'Kelp from the Planter',
      ['Dry the kelp in a furnace (or a fan over a campfire). Make belts. Stop carrying things.',
       'A belt from the Strata Press to the Forge Core is the start of the line the Forge test needs.'],
      [item('create:belt_connector', 8)], deps=['slides'])

quest('charge', 12, 1.5, 'Crust Charge', 'Still warm from the void',
      ['The Forge only takes matter that was just made. A &6Charge Mold&r (Forged Stone and Dross) in a Strata Press',
       'turns 2 Forged Stone + 100 mB Flux into a &6Crust Charge&r.',
       '',
       'A Charge stays fresh for &e60 seconds&r. The Core turns stale ones into Dross. Make them while the Forge runs, not before:',
       'give one Strata Press the mold and feed its Charges straight into the Core.'],
      [item(W('charge_mold')), item(W('crust_charge'))], deps=['forged_stone', 'cupric'])

quest('forge_ready', 14, 0.5, 'First Forge Cycle', 'Feed the Core once',
      ['Feed the &6Forge Core&r one full cycle at &e32 RPM&r: 6 Forged Stone, 1 Ferrous Lode, 1 Cupric Lode and 1 fresh Crust Charge',
       '(the Charge goes into its own slot). Watch the action bar: it counts sustained cycles.',
       '',
       'If nothing happens, look at the Core with Jade: it names what it is waiting for.'],
      [stage('wf_q_forge_1')], deps=['charge', 'stator', 'storage'])

quest('forge1', 16, 0.5, 'Forge Stage I: Crust', 'Sustain it',
      ['Now keep it fed: &e15 cycles in a row&r, one every 40 seconds (10 minutes). If a cycle starts more than 7 seconds late,',
       'the count starts over.',
       '',
       'You cannot stockpile your way through this: Charges go stale in a minute. The line has to be automatic:',
       'Collectors, Turbine, Strata Presses, Crusher and furnaces, all moving on their own. Build it, then watch it run.',
       '',
       'When it holds, the Forge shapes the first ground around the station.'],
      [stage('wf_stage_1')], deps=['forge_ready', 'vane', 'belts', 'dew'], shape='gear', size=2.5)

write_chapter('crust', '01_crust', 'Stage I: Crust', 'worldforge:forged_stone',
              ['Stone, metal, storage and the first Forge test. About 9 hours.'])
