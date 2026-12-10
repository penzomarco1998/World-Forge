# World Forge quests, Stages II-V and the ending. Executed by build_quests.py (shares its helpers).
# Spec: docs/stages-2-5.md. Numbers must match server_scripts/worldforge_stages.js and worldforge_recipes_late.js.
# Fluids are shown as filled buckets (FTB fluid tasks only fill through a Task Screen block). Bottling a fluid
# also teaches the Spout / tank-bucket step that several recipes need (Specimen Vat, Tuners, Rift Keys).

# ================================================================= STAGE II — FLOW
quest('flow', 0, 0, 'Flow', 'Station log: the rock holds',
      ['&dOperator. The rock ring holds. Now it needs water, and the water needs heat.',
       '',
       'Stage II brings the &3Flow&r line: a &3Fractional Tower&r splits Void Flux into Water, Brine, Vapor and Magma.',
       'Every fraction has a job somewhere else. A tank nobody drains stops the whole tower.',
       '',
       'The goal: &eForge Stage II&r, every 30 s for 12 minutes: 10 Forged Stone, 2 Ferrous, 1 Cupric, 1 Pale Lode,',
       '1 B Water, 200 mB Magma and a fresh Flow Charge. You may now run &e4 Collectors&r.'],
      [check()], deps=['forge1'], shape='gear', size=2.0)
quest('smelter', 2, -1, 'Lode Smelter', 'Heat is a byproduct',
      ['The &6Lode Smelter&r smelts 2 crushed ore with 1 Biofuel into 2 ingots at 64 RPM, and keeps the waste heat as',
       '&cResidual Heat&r (250 mB a cycle). With nothing to smelt, 1 Dross + 1 Biofuel give 400 mB heat on their own.',
       '',
       'Crust makes the heat. Flow runs on it. Bottle some to prove it flows: pipe the heat into a Create Fluid Tank and',
       'right-click the tank with an empty bucket (a Spout over a Depot fills buckets automatically).'],
      [machine('lode_smelter'), bucket('residual_heat')], deps=['flow'])
quest('tower', 4, 0, 'Fractional Tower', 'Taller, not more',
      ['Build a &3Fractional Tower&r and stack &3Tower Sections&r straight on top of it (1 to 6).',
       'Every 5 s each section burns 100 mB Flux + 25 mB Residual Heat and splits off one more fraction:',
       '&71&r Water, &72&r Brine, &73&r Vapor, &74-5&r Magma, &76&r more Brine.',
       '',
       'You may run &e1 tower&r in this stage. Grow it upward.'],
      [machine('fractional_tower'), item(W('tower_section'), 4)], deps=['smelter'])
quest('fractions', 6, 0, 'Four Fractions', 'Water, Brine, Vapor, Magma',
      ['Run the tower until every fraction flows, and bottle one bucket of each.',
       'Magma is lava. Water is real water. Neither comes back for free: there are no infinite sources here,',
       'and lava meeting water makes only &8Barren Rock&r.'],
      [item('minecraft:water_bucket'), bucket('brine'), bucket('vapor'), item('minecraft:lava_bucket')],
      deps=['tower'], rewards=[r_item('create:fluid_tank', 2)])
quest('vapor', 8, -2, 'Vapor Condenser', 'The seed of Air',
      ['The tower\'s Vapor has to go somewhere. A &bVapor Condenser&r turns 100 mB Vapor into 50 mB &bBreath&r and 50 mB Water.',
       '',
       'Breath is the first product of the Air line. You will need far more of it later.'],
      [machine('vapor_condenser'), bucket('breath')], deps=['fractions'])
quest('dirt', 10, -2, 'Fertile Strata', 'Ground that can hold life',
      ['Mix 1 Dross + 250 mB Water + 100 mB Breath in a Mechanical Mixer: one block of &6dirt&r.',
       'Crust, Flow and Air in one block. Remember it: Life will need a lot of it.'],
      [item('minecraft:dirt', 8)], deps=['vapor'])
quest('culturer', 8, 2, 'Spore Culturer', 'Life feeds Crust',
      ['A &aSpore Culturer&r turns 2 Biomass + 250 mB Water into 100 mB &aSpore Acid&r.',
       'Acid frees gold from a Lode. Later it feeds soil and specimens. The Specimen Vat recipe takes a bucket of it.'],
      [machine('spore_culturer'), bucket('spore_acid')], deps=['fractions'])
quest('leach', 10, 0, 'Leaching Vat', 'Brine finds what crushing can\'t',
      ['A &6Leaching Vat&r soaks a Lode in 250 mB Brine:',
       'Ferrous: 2 crushed iron + 2 redstone. Cupric: 2 crushed copper + 1 quartz. Pale: 2 crushed zinc.',
       'Add 100 mB Spore Acid to a Ferrous Lode and gold comes out with the iron.',
       'Brine also erodes 2 Forged Stone into 2 sand.'],
      [machine('leaching_vat'), item('minecraft:redstone', 8), item('minecraft:quartz', 4)], deps=['fractions', 'culturer'])
quest('gold', 12, 1, 'Gold', 'Three lines, one ingot',
      ['Gold needs Crust (the Lode), Flow (Brine) and Life (Spore Acid). Smelt the crushed gold.'],
      [item('minecraft:gold_ingot', 8)], deps=['leach'])
quest('pale', 12, -1, 'Pale Lode', 'Zinc',
      ['The Strata Press makes a &7Pale Lode&r from 2 Forged Stone + 1 Inert Matter + 100 mB Brine.',
       'Leach it, smelt it: zinc.'],
      [item(W('pale_lode'), 4), item('create:zinc_ingot', 8)], deps=['leach'])
quest('sand', 12, -3, 'Sand and Glass', 'Brine erosion',
      ['2 Forged Stone + 100 mB Brine in the Leaching Vat give 2 sand. Smelt it. Sand + Dross + water in a mixer make clay.'],
      [item('minecraft:glass', 16)], deps=['leach'])
quest('ember', 14, 0, 'Flux Ember', 'A burner with no blaze',
      ['There are no blazes in the void. A &dFlux Ember&r (lava bucket + 4 Biofuel + Flux Coil) lights an empty Blaze Burner',
       '(iron sheets around Forged Stone). It burns Biofuel.',
       'Heated mixing is open: copper and zinc make &6brass&r.'],
      [item('create:blaze_burner'), item('create:brass_ingot', 16)], deps=['pale', 'gold'])
quest('slides2', 6, 3, 'More Slides', 'Wood, sugar, hide',
      ['New Culture Slides for the Planter: &6Ligneous&r (2 logs), &aSaccharine&r (2 sugar cane), &6Hide&r (1 leather).'],
      [item(W('culture_slide_hide'))], deps=['flow'])
quest('specimen', 10, 3, 'Specimen Vat', 'Life you make',
      ['Nothing spawns out here. A &aSpecimen Vat&r grows one creature from a &aSpecimen Template&r,',
       '4 Biomass, 100 mB Spore Acid and 200 mB Flux, every 30 s, on top of the Vat. One alive at a time.',
       '',
       'Templates now: Arachnid (spider), Bovine (cow), Gelatinous (slime). Build the kill floor yourself.',
       'Specimens can\'t breed and fade after 10 minutes. Grow one.'],
      [machine('specimen_vat'), item(W('specimen_bovine')), stage('wf_q_specimen')], deps=['culturer', 'slides2'])
quest('anchor', 16, 0, 'Rift Anchor', 'Somewhere else, once',
      ['The &5Rift Anchor&r opens a &5World Fragment&r: a piece of an earlier Forge that failed.',
       'Put an &5Attuned Rift Key&r inside and feed it the opening cost once:',
       '&3Drowned Shelf&r: 8 Pale Lode, 16 Forged Stone, 4 B Water, 1 B Magma.'],
      [machine('rift_anchor'), item(W('rift_key_shelf')), stage('wf_frag_shelf')], deps=['ember'])
quest('shelf_go', 18, 0, 'Step Through', 'The Drowned Shelf',
      ['Sneak and use the Anchor (key inside, fragment open) to step through. The &5Return Anchor&r on the other side brings',
       'you home. Read the old operator\'s notes: they say which line failed here, and why.'],
      [dim('worldforge:drowned_shelf')], deps=['anchor'])
quest('shelf', 20, -1, 'Brine Vent Outpost', 'Its Flow line overflowed',
      ['Brine Vents are the only thing still running down there. A &3Deep Brine Well&r on a vent pumps 20 mB/s &3Deep Brine&r',
       'with no power. Collectors do not work in fragments: there is no void to draw from.'],
      [machine('deep_brine_well'), bucket('deep_brine')], deps=['shelf_go'])
quest('links', 20, 1, 'Rift Links', 'An outpost that ships home',
      ['A &5Rift Link&r (send) and a Rift Link (receive) holding Rift Keys with the &esame name&r move items and fluids between',
       'any two places. The sender pays &e50 mB Flux per transfer&r, so the outpost needs Flux shipped in.',
       'Name keys on an anvil to run several channels. Ship something home.'],
      [machine('rift_link_send'), machine('rift_link_receive'), stage('wf_q_rift')], deps=['shelf_go'],
      rewards=[r_item(W('rift_key'), 2)])
quest('tuner2', 22, 0, 'Collector Tuner Mk II', 'Six Vanes',
      ['Deep Brine makes the &dCollector Tuner Mk II&r: a Collector with it in its tuner slot counts up to &e6 Vanes&r.',
       'Deep Brine also gives a richer leach: more gold, quartz and lapis per Lode.'],
      [item(W('collector_tuner'))], deps=['shelf', 'links'])
quest('former', 16, 3, 'Charge Former', 'A Charge for every stage',
      ['From now on each Forge stage takes its own fresh Charge. The &6Charge Former&r makes them with a Charge Mold:',
       '&3Flow Charge&r = 1 Forged Stone + 250 mB Water + 100 mB Magma, 64 RPM. Fresh for 60 s.'],
      [machine('charge_former'), item(W('flow_charge'))], deps=['fractions'])
quest('forge2_cycle', 22, 2.5, 'First Flow Cycle', 'Fluids into the Core',
      ['The Core now has &3Water&r and &3Magma&r tanks. Pipe both in, add the items and a fresh Flow Charge, give it 64 RPM,',
       'and run one cycle.'],
      [stage('wf_q_forge_2')], deps=['former', 'pale'])
quest('forge2', 24, 1, 'Forge Stage II: Flow', 'Sustain it',
      ['Every 30 s the Core takes &710 Forged Stone, 2 Ferrous, 1 Cupric, 1 Pale Lode&r, &31 B Water, 200 mB Magma&r and',
       '&31 fresh Flow Charge&r, at 64 RPM. It needs &e24 cycles&r (12 minutes).',
       'A missed cycle costs 2 cycles of progress instead of a full reset.',
       '',
       'When it holds, water fills the low places in the rock.'],
      [stage('wf_stage_2')], deps=['tuner2', 'forge2_cycle', 'dirt', 'specimen', 'sand'], shape='gear', size=2.5)
write_chapter('flow', '02_flow', 'Stage II: Flow', 'minecraft:water_bucket',
              ['Water, heat, zinc, gold and the first World Fragment. About 10 hours.'])

# ================================================================= STAGE III — AIR
quest('air', 0, 0, 'Air', 'Station log: seas below',
      ['&dOperator. There is water below the deck now. Above it there is still nothing: no sky, no weather.',
       '',
       'Stage III is the &bAir&r line: machines that must &esee the sky&r. Build up, not in.',
       'The goal: &eForge Stage III&r adds Breath and Storm Charges to everything before, for 15 minutes.',
       'You may now run &e6 Collectors&r and &e2 Fractional Towers&r.'],
      [check()], deps=['forge2'], shape='gear', size=2.0)
quest('atmo', 2, 0, 'Atmospheric Condenser', 'Breath at scale',
      ['An &bAtmospheric Condenser&r with open sky above it turns 200 mB Vapor + 100 mB Flux into 150 mB Breath',
       '+ 50 mB &bCold Vapor&r, at 64 RPM. Grow it in place with up to 2 &bCondenser Fins&r: x1.5, x2.'],
      [machine('atmospheric_condenser'), bucket('cold_vapor')], deps=['air'])
quest('fins', 4, -2, 'Condenser Fins', 'Grow it in place',
      ['A &bCondenser Fin&r (iron sheets, a bucket of Breath, a Flux Coil) in the Condenser\'s fin slot: two fins double its output.'],
      [item(W('condenser_fin'), 2)], deps=['atmo'])
quest('coolant', 6, -2, 'Cold Tower', 'Air feeds Flow',
      ['Pipe Cold Vapor into a Fractional Tower\'s coolant tank: 25 mB per section per cycle, and &eevery fraction x1.5&r.',
       'This is the interlock of the stage. Skip it and the numbers don\'t work.'],
      [stage('wf_q_cooled')], deps=['atmo'])
quest('storm', 4, 2, 'Charge Collector', 'Catch the storm',
      ['A &eCharge Collector&r under open sky catches a &eStorm Charge&r every 90 s here. That is far too slow,',
       'but it is enough to open the &eAshen Field&r. Up to 2 here.'],
      [machine('charge_collector'), item(W('storm_charge'), 4)], deps=['air'])
quest('field', 6, 2, 'The Ashen Field', 'It had energy but no Life',
      ['Attune a key and open the &eAshen Field&r: 16 glass, 4 Storm Charge, 4 B Breath, 2 B Vapor. Then step through.',
       'Its storm never stops. Charge Collectors there catch a Storm Charge &eevery 6 s&r, and Cinder with it. Up to 4 there.'],
      [item(W('rift_key_field')), stage('wf_frag_field'), dim('worldforge:ashen_field')], deps=['storm'])
quest('field_out', 8, 2, 'Storm Outpost', 'Ship the lightning home',
      ['Run Charge Collectors in the Field and ship the Charges home over a Rift Link.',
       'Cinder + Dross = 2 gunpowder.'],
      [item(W('storm_charge'), 32), item('minecraft:gunpowder', 8)], deps=['field'])
quest('cake', 10, 3, 'Blaze Cake', 'Superheat',
      ['Storm Charge + 2 Biofuel + sugar = a blaze cake. Feed it to a Blaze Burner: superheated mixing is open.'],
      [item('create:blaze_cake')], deps=['field_out'])
quest('tuner3', 10, 1, 'Collector Tuner Mk III', 'Ten Vanes',
      ['Storm Charges and Breath upgrade a Mk II Tuner into &dMk III&r: &e10 Vanes&r per Collector.'],
      [item(W('collector_tuner_storm'))], deps=['field_out'])
quest('stators', 8, -2, 'Full Stators', 'More power, same turbine',
      ['A Flux Turbine grows in place: 0-3 Turbine Stators give 2048 / 3072 / 4096 / 6144 SU for 25 / 30 / 35 / 45 mB/s Flux.'],
      [item(W('turbine_stator'), 3)], deps=['atmo'])
quest('air_charge', 8, 0, 'Air Charge', 'Glass, Breath, lightning',
      ['&bAir Charge&r = 1 glass + 1 Storm Charge + 200 mB Breath in the Charge Former. Fresh for 60 s.'],
      [item(W('air_charge'))], deps=['atmo', 'field_out'])
quest('forge3_cycle', 10, -1, 'First Air Cycle', 'Breath into the Core',
      ['The Core\'s third tank takes &bBreath&r. Run one Stage III cycle.'],
      [stage('wf_q_forge_3')], deps=['air_charge'])
quest('forge3', 12, 0, 'Forge Stage III: Air', 'Sustain it',
      ['Every 30 s: &720 Forged Stone, 4 Ferrous, 3 Cupric, 2 Pale, 1 Storm Charge&r, &32 B Water, 400 mB Magma, 600 mB Breath&r',
       'and &b1 fresh Air Charge&r, 64 RPM. &e30 cycles&r (15 minutes). When it holds, the sky opens.'],
      [stage('wf_stage_3')], deps=['forge3_cycle', 'tuner3', 'coolant', 'stators', 'cake', 'fins'], shape='gear', size=2.5)
write_chapter('air', '03_air', 'Stage III: Air', 'minecraft:feather',
              ['Breath, lightning and the Ashen Field. About 10 hours.'])

# ================================================================= STAGE IV — LIFE
quest('life', 0, 0, 'Life', 'Station log: morning',
      ['&dOperator. The sky is open. You have rock, water and air. Nothing grows on them yet.',
       '',
       'Stage IV is the &aLife&r line. It needs every other line at once.',
       'The goal: &eForge Stage IV&r adds Living Soil, Biomass and a Resonant Crystal to Stage III, for 15 minutes.'],
      [check()], deps=['forge3'], shape='gear', size=2.0)
quest('resonance', 2, -1, 'Resonance Chamber', 'Crust and Air, crystallised',
      ['1 quartz + 2 redstone + 1 Storm Charge + 100 mB Cold Vapor at &e128 RPM&r: one &3Resonant Crystal&r.',
       'One crystal, many uses. There is no crystal tier per machine here.'],
      [machine('resonance_chamber'), item(W('resonant_crystal'), 4)], deps=['life'])
quest('grove', 4, -1, 'The Hollow Grove', 'It built life on weak Crust',
      ['Open the &aHollow Grove&r: 4 Resonant Crystals, 16 dirt, 4 B Spore Acid, 2 B Breath. Then step through.'],
      [item(W('rift_key_grove')), stage('wf_frag_grove'), dim('worldforge:hollow_grove')], deps=['resonance'])
quest('harvester', 6, -2, 'Seed Vault Outpost', 'Spores that still wake',
      ['The Grove\'s Seed Vaults still work. A &aSpore Harvester&r on a vault gives a &aGrove Spore&r every 15 s and,',
       'now and then, a &aDormant Seed&r. Ship them home.'],
      [machine('spore_harvester'), item(W('grove_spore'), 16)], deps=['grove'])
quest('soil', 8, 0, 'Living Soil', 'All four lines in one block',
      ['A &aCultivation Vat&r makes 2 &aLiving Soil&r from 1 dirt, 2 Biomass, 1 Grove Spore, 100 mB Breath and 100 mB Spore Acid.',
       'Then it grows on its own soil: 250 mB Water + 50 mB Breath give 6 Biomass + 2 logs, wearing the soil down slowly.'],
      [machine('cultivation_vat'), item(W('living_soil'), 8)], deps=['harvester'])
quest('specimen2', 8, 2, 'New Templates', 'Bone, powder, flesh',
      ['A Dormant Seed is the core of the Stage IV templates: &7Osseous&r (skeleton), &7Volatile&r (creeper), &7Rotting&r (zombie).',
       'Mob griefing is off, so a creeper only hurts you.'],
      [item(W('dormant_seed')), item(W('specimen_osseous'))], deps=['harvester'])
quest('diamond', 10, -2, 'Rich Leaching', 'Deep Brine, acid and a crystal',
      ['Ferrous Lode + 250 mB Deep Brine + 100 mB Spore Acid + 1 Resonant Crystal in the Leaching Vat: one &bdiamond&r.'],
      [item('minecraft:diamond', 2)], deps=['soil'])
quest('tuner4', 10, -1, 'Collector Tuner Mk IV', 'Fourteen Vanes',
      ['Resonant Crystals and Living Soil turn a Mk III Tuner into &dMk IV&r: &e14 Vanes&r per Collector.'],
      [item(W('collector_tuner_resonant'))], deps=['soil'])
quest('life_charge', 10, 1, 'Life Charge', 'Soil, acid, biomass',
      ['&aLife Charge&r = 1 Living Soil + 2 Biomass + 200 mB Spore Acid in the Charge Former. Fresh for 60 s.'],
      [item(W('life_charge'))], deps=['soil'])
quest('forge4_cycle', 12, 1.5, 'First Life Cycle', 'Everything at once, once',
      ['Run one Stage IV cycle. If the Core waits, Jade names the missing input.'],
      [stage('wf_q_forge_4')], deps=['life_charge'])
quest('forge4', 14, 0, 'Forge Stage IV: Life', 'Sustain it',
      ['Every 30 s: &722 Forged Stone, 4 Ferrous, 3 Cupric, 2 Pale, 1 Storm Charge, 4 Living Soil, 8 Biomass, 1 Resonant Crystal&r,',
       '&32 B Water, 400 mB Magma, 600 mB Breath&r and &a1 fresh Life Charge&r, 64 RPM. &e30 cycles&r (15 minutes).',
       'When it holds, green spreads over the rock.'],
      [stage('wf_stage_4')], deps=['forge4_cycle', 'tuner4', 'diamond', 'specimen2'], shape='gear', size=2.5)
write_chapter('life', '04_life', 'Stage IV: Life', 'minecraft:moss_block',
              ['Resonant Crystals, Living Soil and the Hollow Grove. About 13 hours.'])

# ================================================================= STAGE V — GENESIS
quest('genesis', 0, 0, 'Genesis', 'Station log: the last entry',
      ['&dOperator. Every earlier Forge failed the same way: one line stalled, and the rest followed it down.',
       '',
       'Genesis asks for everything at once, at full rate, for twenty minutes. Nothing you stored will help.',
       'You may now run &e8 Collectors&r.'],
      [check()], deps=['forge4'], shape='gear', size=2.0)
quest('watch', 2, -1.5, 'See the Stall Coming', 'A wall of numbers',
      ['Genesis fails on the input you were not watching. Put every Core input where you can see it: Create stockpile',
       'displays, a CC: Tweaked monitor wall (Station Systems), or just tanks with windows. Then scale the slowest line first.',
       '',
       'Check this when every line runs at its Genesis rate for a few minutes without you.'],
      [check()], deps=['genesis'], shape='square')
quest('genesis_charge', 2, 0, 'Genesis Charge', 'The last mold',
      ['&6Genesis Charge&r = 1 Resonant Crystal + 1 Living Soil + 100 mB Magma + 100 mB Breath. Fresh for 60 s.'],
      [item(W('genesis_charge'))], deps=['genesis'])
quest('forge5_cycle', 4, -1, 'First Genesis Cycle', '128 RPM',
      ['Genesis needs &e128 RPM&r at the Core. Run one cycle.'],
      [stage('wf_q_forge_5')], deps=['genesis_charge'])
quest('forge5', 6, 0, 'Forge Stage V: Genesis', 'Hold it',
      ['Every 30 s: &724 Forged Stone, 5 Ferrous, 4 Cupric, 3 Pale, 2 Storm Charge, 4 Living Soil, 12 Biomass, 2 Resonant Crystal&r,',
       '&33 B Water, 600 mB Magma, 1 B Breath&r and &61 fresh Genesis Charge&r, at &e128 RPM&r.',
       '&e40 cycles&r (20 minutes). Every missed cycle costs 2.'],
      [stage('wf_stage_5')], deps=['forge5_cycle', 'watch'], shape='gear', size=3.0)
quest('look', 8, 0, 'Look Around', '',
      ['Look around.'],
      [stage('wf_genesis')], deps=['forge5'], shape='heart', size=2.0)
quest('upkeep', 10, 0, 'It Keeps Growing', 'After the end',
      ['The Core keeps drawing a quarter of a Genesis cycle every 30 s. Every 10 cycles in a row the world grows another ring.',
       'If supply stops, nothing is lost: the Core dims and waits. There is nothing left to win. Build what you like.'],
      [check()], deps=['look'])
write_chapter('genesis', '05_genesis', 'Stage V: Genesis', 'minecraft:nether_star',
              ['Everything at once, for twenty minutes. About 15 hours.'])
