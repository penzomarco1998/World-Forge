# World Forge quests, Stage 0 (Wake) and Stage I (Crust). Executed by build_quests.py (shares its helpers).
# Writing rules (docs/quests.md): every description opens with the goal (&eGoal&r), then why it matters (&bWhy&r),
# then how. Tasks track the real step (make / build / run), never "bring back a block". Every non-lore quest pays
# an item reward that saves time on the next step and never skips a production line (checked by build_quests.py).
# Keep quest keys stable (they are the quest ids). Station layout: startup_scripts/worldforge_multiblocks.js.

GOAL, WHY = '&eGoal:&r ', '&bWhy:&r '

# ================================================================= STAGE 0 — WAKE
XP[0] = 10
quest('wake', 0, 0, 'Operator, Wake Up', 'Station log, entry 1',
      ['&dOperator. You are awake. Most systems are not.',
       '',
       'This is a &6World Forge&r station, sent into the void to build a world out of nothing.',
       'Eleven Forges went out before this one. None of them finished.',
       '',
       'The &6Forge Core&r in the centre is dark. Its four bays, &7CRUST&r, &3FLOW&r, &bAIR&r and &aLIFE&r, are offline.',
       'The beds, the planter and the water tap keep you alive: they fill the bins and the Water Reserve on their own.',
       'Everything else, you make.',
       '',
       'This book follows the restart. Each quest says what to do, why it matters and how. Its rewards are parts',
       'that save you crafting time on the next step. Check this off to begin.'],
      [check()], shape='gear', size=2.0, xp=10,
      rewards=[r_title('WORLD FORGE', 'Station 12. Restart sequence begins.', 'light_purple')])

quest('manual', -2, -2, 'Reading the Station', 'Tools you already have',
      [GOAL + 'learn the four habits that answer most questions, then check this off.',
       '',
       '&eRecipes&r: hover an item, press &eR&r (how to make it) or &eU&r (what uses it). Machine recipes and',
       'multiblock layouts are in there too.',
       '&ePonder&r: hold &eW&r over a Create part to watch it work.',
       '&eJade&r: look at a block to see what it is doing. A World Forge machine that stops always says why.',
       '&eGoggles&r: Engineer\'s Goggles show speed and stress on every Create part.',
       '',
       WHY + 'nothing in this pack hides behind a wiki. A stopped machine\'s message is the first place to look.'],
      [check()], deps=['wake'], shape='square', rewards=[r_item('create:clipboard')])

quest('locker', -2, 2, 'Operator Locker', 'A head start, not a crutch',
      [GOAL + 'open the &6Operator Locker&r in the Operator Quarters and take the kit.',
       '',
       'Wrench, goggles, food, a few shafts and cogwheels, some alloy and pipes, a little copper and dried kelp.',
       WHY + 'everything in it can be made from what the station produces. It saves you the first half hour, no more.',
       'Put the goggles on.'],
      [check()], deps=['wake'], optional=True)

quest('collector', 2, 0, 'What Still Runs', 'The void is not empty',
      [GOAL + 'look at the &5Void Collector&r on the east pad (its frame and conduit, not the controller).',
       '',
       WHY + 'every resource on this station starts as &5Void Flux&r, and only Collectors make it.',
       '',
       'A Collector is a small multiblock: a &7Machine Frame&r below the controller, a &5Flux Conduit&r on top.',
       'The more open void around and under it, the more it draws: &e15, 30 or 50 mB/s&r. Jade shows its exposure.',
       'It pushes Flux into whatever touches it, so it needs no pump to start.',
       'Two Collectors closer than 4 blocks interfere and both stop: you grow by building out, not packing in.'],
      [observe(W('formed_void_collector'))], deps=['wake'], rewards=[r_item('minecraft:bread', 4)])

quest('crank', 4, 0, 'Turn the Crank', 'Hands before machines',
      [GOAL + 'make &e8 Void Motes&r with the Flux Condenser.',
       '',
       WHY + 'Motes are the first solid thing the void gives you. Everything else is built from them.',
       '',
       'The &5Flux Condenser&r against the Collector turns 100 mB of Flux into one Mote. It needs rotation, and for now',
       'the only rotation on the station is you: hold right-click on its hand crank (&e1024 SU&r, no hunger).',
       'The Condenser fills the &6Mote Bin&r barrel beside it by itself: collect your Motes there.'],
      [item(W('void_mote'), 8)], deps=['collector'], rewards=[r_item('create:shaft', 8)])

quest('inert', 6, -1, 'Matter From Nothing', 'Four Motes, one grain of matter',
      [GOAL + 'craft &e4 Inert Matter&r.',
       '',
       WHY + 'Inert Matter is the feedstock of the whole station: stone, frames, coils, Create parts.',
       '',
       'Four Motes in a 2x2 grid make one. That is wasteful: a Mechanical Press over a Basin needs only two,',
       'so building one is the next real goal. Wood comes from the &2Station Planter&r (west side), one log every 30 s.'],
      [item(W('inert_matter'), 4)], deps=['crank'], rewards=[r_item('create:cogwheel', 4)])

quest('alloy', 8, -2, 'Andesite Alloy', 'Create, from nothing',
      [GOAL + 'craft &e8 Andesite Alloy&r.',
       '',
       WHY + 'alloy is the gate to Create: shafts, cogwheels, casings and the press itself.',
       '',
       '2 Inert Matter and 2 Motes, crossed in a 2x2 grid, make one. Casing = alloy + any log.',
       'Every core Create machine here has a recipe made from Inert Matter where it used to want iron or copper.',
       'Press &eR&r on a Mechanical Press, a pipe or a fan to see it. Iron recipes stay, and get cheaper in Stage I.'],
      [item('create:andesite_alloy', 8)], deps=['inert'], rewards=[r_item('create:andesite_casing', 2)])

quest('press', 10, -2, 'Press and Basin', 'Twice the matter',
      [GOAL + 'build a &6Mechanical Press&r and a &6Basin&r.',
       '',
       WHY + 'pressed, two Motes make one Inert Matter instead of four. That doubles everything you make after this.',
       '',
       'Press: a shaft, an andesite casing and 3 Inert Matter. Basin: 5 andesite alloy.',
       'Put the Basin against the Condenser so Motes fall in, the Press two blocks above it, and drive the Press from',
       'the crank with shafts. Hold &eW&r over the Press to see the layout.'],
      [item('create:mechanical_press'), item('create:basin')], deps=['alloy'], rewards=[r_item('create:gearbox', 2)])

quest('coil', 8, 1, 'Flux Coil', 'Matter that remembers',
      [GOAL + 'craft &e4 Flux Coils&r.',
       '',
       WHY + 'almost every World Forge machine starts with a few, the Turbine first of all.',
       '',
       'Four Motes around one Inert Matter. A copper ingot in the middle instead makes two (copper comes in Stage I).'],
      [item(W('flux_coil'), 4)], deps=['inert'], rewards=[r_item(W('void_mote'), 8)])

quest('turbine', 12, 0, 'Flux Turbine', 'Burn some, build some',
      [GOAL + 'craft a &5Flux Turbine&r.',
       '',
       WHY + 'it is the only engine on this station. No water wheels, no windmills, no steam.',
       '',
       '4 Flux Coils, 2 Inert Matter, 2 shafts and an andesite casing. It burns &e25 mB Flux/s&r for &e64 RPM (2048 SU)&r.',
       'Every mB it burns is a mB you do not build with. That trade-off follows you for the whole pack.',
       'Place it against a Collector or pipe Flux to it. A Collector fills its neighbours in turn, so a Condenser on',
       'the same Collector drinks first until its tank is full.'],
      [machine('flux_turbine')], deps=['press', 'coil'],
      rewards=[r_item('create:fluid_pipe', 8), r_item('create:mechanical_pump')])

quest('power', 14, 0, 'Station Power Restored', 'Lights',
      [GOAL + 'get any Flux Turbine running.',
       '',
       WHY + 'the first time a Turbine spins, the station lights come back on. You are no longer the engine.',
       '',
       'If it does not start, Jade says why: usually its tank holds less than 25 mB. Pipes need a &6Mechanical Pump&r;',
       'a Turbine touching a Collector needs none.'],
      [stage('wf_turbine_online')], deps=['turbine'], shape='hexagon', size=1.5, xp=30,
      rewards=[r_item('minecraft:lantern', 6)] + r_title('POWER RESTORED', 'Station log, entry 2: the lights hold.'))

quest('let_it_run', 16, -1, 'Let It Run', 'Your hands are free',
      [GOAL + 'walk more than 12 blocks away from a running Flux Condenser and let it finish a cycle without you.',
       '',
       WHY + 'a line that needs you standing at it is not a line. Every Forge test in this pack is passed by machines',
       'running while you do something else.',
       '',
       'Join the Turbine to the Condenser and the Press with shafts, cogwheels and gearboxes. Goggles show the stress:',
       '2048 SU runs a Condenser (128 SU), a Press (128 SU) and much more.'],
      [stage('wf_q_hands_free')], deps=['power'], rewards=[r_item('minecraft:chest', 2), r_item('create:depot')])

quest('frames', 12, -3, 'Machine Frames', 'Producers are structures',
      [GOAL + 'craft &e12 Machine Frames&r.',
       '',
       WHY + 'the machines that make resources from nothing (Collectors, Strata Press, Planters) are multiblocks built',
       'from frames. The Strata Press alone needs 12. Every other machine is a single block.',
       '',
       '4 Inert Matter around 1 Andesite Alloy make 4 frames. Press &eR&r on a producer to see its layout. An unfinished',
       'structure says how many parts it still needs, and forms by itself once it is complete.'],
      [item(W('machine_frame'), 12)], deps=['alloy'], rewards=[r_item(W('machine_frame'), 4)])

quest('conduit', 12, 2, 'Flux Conduit', 'Where the Flux runs',
      [GOAL + 'craft &e4 Flux Conduits&r.',
       '',
       WHY + 'conduits carry Flux through a structure. Each Collector needs one on top, the Strata Press one in its roof.',
       '',
       '4 Inert Matter around 1 Flux Coil make 4.'],
      [item(W('flux_conduit'), 4)], deps=['coil'], rewards=[r_item('create:andesite_alloy', 4)])

quest('edge', 16, 1, 'Edge of Nothing', 'Build outward',
      [GOAL + 'craft a second &5Void Collector&r and build it out on the second pad.',
       '',
       WHY + 'one Collector cannot feed a Turbine, a Condenser and a Strata Press at once. Flux is your income: double it.',
       '',
       '&eExposure&r: open void in a 7x3x7 box around it, from its floor up. Thin walkways beat solid floor.',
       '&eSpacing&r: at least 4 blocks from any other Collector.',
       '&eLimit&r: 2 Collectors until Crust is done, 4 in Flow, 6 after, 8 for Genesis.',
       'Past the limit, Collectors grow with Vanes and Tuners.'],
      [machine('void_collector')], deps=['power', 'conduit'], rewards=[r_item(W('station_plating'), 8)])

quest('strata_press', 18, 0, 'Strata Press', 'Stage 0 complete',
      [GOAL + 'build the &6Strata Press&r in the &7CRUST&r bay.',
       '',
       WHY + 'Inert Matter pressed in layers becomes stone, and stone carries metal. This is where the world starts.',
       '',
       'A 3x3 frame base, a frame in each corner, a frame roof with a Flux Conduit in the middle; the controller shows',
       'the layout. It needs &e64 RPM&r and runs faster if you spin it faster.',
       '',
       '&aStage 0 complete.&r Open the &7Crust&r chapter. Reward: an Extendo Grip, for building out over the void.'],
      [machine('strata_press')], deps=['let_it_run', 'edge', 'frames'], shape='hexagon', size=1.5, xp=60,
      rewards=[r_item('create:extendo_grip')] + r_title('STAGE 0 COMPLETE', 'Station log, entry 3: we can make ground.'))

write_chapter('wake', '00_wake', 'Stage 0: Wake', 'minecraft:redstone_lamp',
              ['Restore power to the station from its own production. About 1 to 2 hours.'])

# ================================================================= STAGE I — CRUST
XP[0] = 20
quest('crust', 0, 0, 'Crust', 'Station log: the ground',
      ['&dOperator. Power holds. Now the Forge needs something to build with.',
       '',
       'Stage I is the &7Crust&r line: stone, then metal. Its goal, the first &6Forge stage&r, tests rate, not storage.',
       'Every 40 seconds for 10 minutes the Core wants &76 Forged Stone, 1 Ferrous Lode, 1 Cupric Lode&r and a',
       '&6Crust Charge&r made less than a minute earlier. Everything in this chapter builds toward that line.',
       '',
       '&7Old log, Station 3: "We filled the vaults for a year and lit the Core. It ate the stores in an hour,',
       'then stalled. Stored matter is dead matter."'],
      [check()], deps=['strata_press'], shape='gear', size=2.0, xp=20)

quest('forged_stone', 2, 0, 'Forged Stone', 'The first ground',
      [GOAL + 'press &e32 Forged Stone&r.',
       '',
       WHY + 'Forged Stone is this pack\'s stone. Tools, furnaces, pistons, every recipe that wanted cobblestone take it,',
       'and the Forge eats it every cycle.',
       '',
       'Feed Inert Matter to the Strata Press: 4 make 3 Forged Stone and 1 &8Dross&r. Keep the Dross: it feeds Life.'],
      [item(W('forged_stone'), 32)], deps=['crust'], rewards=[r_item(W('station_plating'), 8)])

quest('stone_age', 4, -3, 'Stone Age, Skipped', 'Tools without a quarry',
      [GOAL + 'craft a &6furnace&r from Forged Stone.',
       '',
       WHY + 'every metal in Stage I ends in a furnace. There is no cobblestone here and there never will be.',
       'It burns the station\'s logs, or Biofuel once Life gets going.'],
      [item('minecraft:furnace')], deps=['forged_stone'], rewards=[r_item('minecraft:furnace', 2), r_item('minecraft:torch', 8)])

quest('andesite', 4, -1.5, 'Andesite From Strata', 'Alloy, automatic',
      [GOAL + 'press &e8 andesite&r.',
       '',
       WHY + 'andesite and an iron nugget mixed in a Basin make Andesite Alloy without any Motes. That is how alloy',
       'becomes automatic.',
       '',
       'The Strata Press picks its recipe from what you feed it: 2 Forged Stone + 1 Inert Matter make 2 andesite,',
       'Inert Matter alone makes Forged Stone.'],
      [item('minecraft:andesite', 8)], deps=['forged_stone'], rewards=[r_item('create:andesite_casing', 4)])

quest('ferrous', 4, 0, 'Ferrous Lode', 'Iron, compressed',
      [GOAL + 'press &e4 Ferrous Lodes&r.',
       '',
       WHY + 'iron is in almost every second Create part, and every Forge cycle eats a Ferrous Lode.',
       '',
       '2 Forged Stone + 2 Inert Matter + 100 mB Void Flux in the Strata Press. Branch a pipe from your Flux line into it.'],
      [item(W('ferrous_lode'), 4)], deps=['forged_stone'], rewards=[r_item('create:fluid_pipe', 8)])

quest('cupric', 4, 1.5, 'Cupric Lode', 'Water is short',
      [GOAL + 'press &e4 Cupric Lodes&r.',
       '',
       WHY + 'copper is the scarce metal of Stage I: coils, sheets, casings, and one Cupric Lode every Forge cycle.',
       '',
       '2 Forged Stone + 1 Inert Matter + 250 mB Water. The Condensation Tap gives 600 mB a minute, and Life wants',
       'water too. Plan for it: a Mechanical Mixer can make more from Flux (Flux Dew), and Stage II brings real water.'],
      [item(W('cupric_lode'), 4)], deps=['forged_stone'], rewards=[r_item('create:fluid_tank')])

quest('crusher', 6, -0.75, 'The One Crusher', 'Exactly one crushing step',
      [GOAL + 'build a pair of &6Crushing Wheels&r.',
       '',
       WHY + 'a Lode only becomes metal once it is broken open. This is the only crushing step in the pack:',
       'no gravel, no sand, no dust chains.',
       '',
       'Andesite alloy, Forged Stone and planks. The wheels must spin toward each other; hold &eW&r over them.',
       'Each Lode gives 2 crushed ore and sometimes a Dross.'],
      [item('create:crushing_wheel', 2)], deps=['andesite', 'ferrous'], rewards=[r_item('create:large_cogwheel', 2)])

quest('iron', 8, -1.5, 'First Iron', 'Metal, at last',
      [GOAL + 'smelt &e16 iron ingots&r.',
       '',
       WHY + 'iron opens sheets, mixers, storage, Stators and Vanes: the rest of this chapter.',
       '',
       'Crush Ferrous Lodes and smelt the crushed iron. One crushed ore is one ingot.'],
      [item('minecraft:iron_ingot', 16)], deps=['crusher'], rewards=[r_item('sophisticatedstorage:barrel', 2)])

quest('copper', 8, 0, 'Crushed Copper', 'The scarce metal',
      [GOAL + 'crush &e4 copper ore&r and smelt &e8 copper ingots&r.',
       '',
       WHY + 'a copper core doubles a Flux Coil, and Stators and the Mixer need copper.',
       '',
       'Crush Cupric Lodes the same way as Ferrous ones.'],
      [item('create:crushed_raw_copper', 4), item('minecraft:copper_ingot', 8)], deps=['crusher', 'cupric'],
      rewards=[r_item('create:copper_valve_handle')])

quest('dew', 10, -3, 'Mechanical Mixer', 'Flux Dew',
      [GOAL + 'press &e4 iron sheets&r and build a &6Mechanical Mixer&r.',
       '',
       WHY + 'the Mixer is the second half of Create: alloy, Flux Dew, pigments, strata and most of Stage II.',
       '',
       'Mixing 1000 mB Flux with 1 Inert Matter gives 250 mB Water: &eFlux Dew&r. It works and it is expensive.',
       'Use it to bridge your water until Stage II.'],
      [item('create:iron_sheet', 4), item('create:mechanical_mixer')], deps=['iron'], rewards=[r_item('create:basin')])

quest('fan', 12, -4, 'Bulk Processing', 'Optional: fans',
      [GOAL + 'build an &6Encased Fan&r.',
       '',
       WHY + 'a fan blowing through water washes crushed ore into 9 nuggets; through a lit campfire it smelts.',
       'Handy for long belts of ore. Fans need no fuel, only rotation.'],
      [item('create:encased_fan')], deps=['dew'], optional=True, rewards=[r_item('minecraft:campfire', 2)])

quest('storage', 10, -1.5, 'Sorted Storage', 'One screen for everything',
      [GOAL + 'build a &6Storage Terminal&r and an &6Inventory Connector&r.',
       '',
       WHY + 'chests everywhere is how stations die. One terminal finds anything in seconds.',
       '',
       'Tom\'s Simple Storage: the Connector joins barrels and chests through cables, the Terminal shows them all.',
       'Planks, chests, iron, copper and strata. No rare parts.'],
      [item('toms_storage:storage_terminal'), item('toms_storage:inventory_connector')],
      deps=['iron'], rewards=[r_item('toms_storage:inventory_cable', 16), r_item('sophisticatedstorage:barrel', 2)])

quest('stator', 10, 0, 'Turbine Stator', 'Grow in place',
      [GOAL + 'craft a &5Turbine Stator&r and put it in a Turbine.',
       '',
       WHY + 'one Turbine at 64 RPM cannot run a Crust line. A Stator lifts it to 128 RPM (3072 SU) for 30 mB/s,',
       'far cheaper than a second Turbine. Up to three fit.'],
      [item(W('turbine_stator'))], deps=['iron', 'copper'],
      rewards=[r_item('create:speedometer'), r_item('create:stressometer')])

quest('vane', 12, -0.75, 'Collector Vanes', 'Reach into the void',
      [GOAL + 'craft &e3 Collector Vanes&r and place one so a Collector counts it.',
       '',
       WHY + 'the Collector limit caps how many you build, not how much they draw. Two Collectors with 3 Vanes each',
       'make about 160 mB/s: enough for the Crust stage.',
       '',
       'A Vane within 3 blocks of a Collector adds &e10 mB/s&r if it has 8 blocks of open void under it.',
       'A Mk I Collector counts up to 3. Watch its Vane bar fill.'],
      [item(W('collector_vane'), 3), stage('wf_q_vanes')], deps=['iron', 'edge'],
      rewards=[r_item(W('station_plating'), 16)])

quest('deck', 4, 3, 'Room to Grow', 'The station is only the start',
      [GOAL + 'craft the &eDeck Layer&r and lay some deck with it.',
       '',
       WHY + 'more Collectors, more Presses and the Forge line all need floor space. The station can grow as far as you',
       'have stone for it, but every deck block is stone the Forge did not get, so grow on purpose.',
       '',
       '&7Station Plating&r: 4 Forged Stone make 4 by hand, a &6Mechanical Press&r makes 2 from each.',
       'Deck Layer: click the side of an edge block for a 3-wide pier up to 8 out; sneak for a 5x5 pad;',
       'click the top of an edge block to lay the way you are looking.'],
      [item(W('deck_layer')), stage('wf_q_deck')], deps=['forged_stone'], rewards=[r_item(W('station_plating'), 16)])

quest('grating', 14, -2, 'Walkways Over Nothing', 'Floor the void can see through',
      [GOAL + 'craft &e16 Void Grating&r.',
       '',
       WHY + 'solid deck under a Collector steals its exposure. Grating does not: Collectors and Vanes see straight through it.',
       '',
       '4 Station Plating around a Flux Coil make 4. With Grating in your off-hand, the Deck Layer lays Grating instead.'],
      [item(W('void_grating'), 16)], deps=['vane', 'deck'], rewards=[r_item('create:andesite_ladder', 16)])

quest('planter', 6, 3, 'Dross Has a Use', 'The seed of the Life line',
      [GOAL + 'make a &eGrow Lamp&r and build the &2Cultivation Planter&r in the &aLIFE&r bay.',
       '',
       WHY + 'it turns your Dross into Biomass, and Biomass becomes fuel, string, slime and kelp for belts.',
       '',
       'Structure: a 3x3 frame base, a frame in each corner, the Grow Lamp (4 Motes + 1 Forged Stone) above the',
       'controller. Feed it Dross and water at 32 RPM.'],
      [item(W('grow_lamp')), machine('cultivation_planter')], deps=['forged_stone', 'cupric'],
      rewards=[r_item('create:fluid_pipe', 8)])

quest('biofuel', 8, 3, 'Biomass and Biofuel', 'Heat from life',
      [GOAL + 'compact &e4 Biofuel&r.',
       '',
       WHY + 'your furnaces need fuel that the station makes by itself. Biofuel burns twice as long as coal.',
       '',
       '4 Biomass compacted in a Basin under the Press make 1. 1 Biofuel + 1 stick make 4 torches.'],
      [item(W('biofuel'), 4)], deps=['planter'], rewards=[r_item('minecraft:torch', 16)])

quest('slides', 10, 3, 'Culture Slides', 'Grow something specific',
      [GOAL + 'craft the &3Aquatic&r, &fFibrous&r and &aGelatinous&r Culture Slides.',
       '',
       WHY + 'kelp means belts, string means backpacks, slime means sticky pistons. None of them exist out here otherwise.',
       '',
       'A Slide in the Planter\'s slide slot turns Dross + Biomass + water into kelp, string or slime.',
       'Slides wear out after 64 uses. Without one, the Planter makes Biomass.'],
      [item(W('culture_slide_aquatic')), item(W('culture_slide_fibrous')), item(W('culture_slide_gelatinous'))],
      deps=['biofuel'], rewards=[r_item(W('culture_slide_aquatic'))])

quest('belts', 12, 3, 'Belts at Last', 'Stop carrying things',
      [GOAL + 'make &e8 belts&r.',
       '',
       WHY + 'the Forge test runs for 10 minutes. You cannot carry Charges by hand that long. Belts carry them for you.',
       '',
       'Dry the kelp in a furnace (or a fan over a campfire). A belt from the Strata Press to the Forge Core is the',
       'start of the line the Forge test needs.'],
      [item('create:belt_connector', 8)], deps=['slides'], rewards=[r_item('create:andesite_funnel', 2)])

quest('charge', 12, 1.5, 'Crust Charge', 'Still warm from the void',
      [GOAL + 'craft a &6Charge Mold&r and press a &6Crust Charge&r.',
       '',
       WHY + 'the Forge only takes matter that was just made. A Charge stays fresh for &e60 seconds&r; the Core turns',
       'stale ones into Dross. This is what makes every Forge stage a test of your line, not of your chests.',
       '',
       'The Mold (Forged Stone and Dross) goes into a Strata Press: 2 Forged Stone + 100 mB Flux make a Charge.',
       'Give one Press the Mold and feed its Charges straight into the Core.'],
      [item(W('charge_mold')), item(W('crust_charge'))], deps=['forged_stone', 'cupric'],
      rewards=[r_item('create:chute', 4)])

quest('forge_ready', 14, 0.5, 'First Forge Cycle', 'Feed the Core once',
      [GOAL + 'run one full Forge Core cycle.',
       '',
       WHY + 'one cycle by hand shows you exactly what the line has to deliver, and how often.',
       '',
       'At &e32 RPM&r: 6 Forged Stone, 1 Ferrous Lode, 1 Cupric Lode and 1 fresh Crust Charge (in its own slot).',
       'If nothing happens, look at the Core with Jade: it names what it is waiting for.'],
      [stage('wf_q_forge_1')], deps=['charge', 'stator', 'storage'], rewards=[r_item('create:stockpile_switch', 2)])

quest('forge1', 16, 0.5, 'Forge Stage I: Crust', 'Sustain it',
      [GOAL + 'keep the Core fed for &e15 cycles in a row&r, one every 40 seconds (10 minutes).',
       '',
       WHY + 'this is the first real test of your factory. If a cycle starts more than 7 seconds late, the count starts over.',
       'Charges go stale in a minute, so it has to be automatic: Collectors, Turbine, Presses, Crusher and furnaces',
       'all moving on their own. Build it, then step back and watch it run.',
       '',
       'When it holds, the Forge shapes the first ground around the station.',
       '&7The ground the Forge makes never touches your build: it only fills empty air below the deck and more',
       'than 36 blocks from the Core, it drops nothing and it never lowers a Collector\'s output.',
       'Build freely at deck height and above, as far out as you like.&r',
       'Reward: 4 Item Vaults, for the buffers Stage II will need.'],
      [stage('wf_stage_1')], deps=['forge_ready', 'vane', 'belts', 'dew'], shape='gear', size=2.5, xp=120,
      rewards=[r_item('create:item_vault', 4)] + r_title('FORGE STAGE I HOLDS', 'Station log, entry 4: there is ground below us.'))

write_chapter('crust', '01_crust', 'Stage I: Crust', 'worldforge:forged_stone',
              ['Stone, metal, storage and the first Forge test. About 9 hours.'])
