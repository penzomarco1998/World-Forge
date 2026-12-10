# World Forge — Slice 01: Starting station + Stage 0–I

First playable slice (target: the first ~12 hours, Stage 0 Wake and Stage I Crust).
Everything marked **[GUESS]** is my call where the design doc is silent. Everything marked **[SPIKE]** depends on a mod behaving the way I expect and must be load-tested before more content is built on it.

## How to use these files
- `pack/` drops into the instance root: `config/skyblockbuilder/` (station template, `.nbt` in `templates/islands/`), `config/ftbquests/quests/chapters/` (the chapter), `kubejs/` (registry, recipes, world rules, Custom Machinery machines, functions, client tooltips).
- Mods this slice assumes: Create 6, Custom Machinery + Custom Machinery Create, KubeJS 7 (+ FTB XMod Compat for stage tasks), FTB Quests/Library/Teams, Skyblock Builder, Sophisticated Storage, Tom's Simple Storage.
- Load-tested together (headless server, 2026-12-09) with: FTB Library 2101.1.41, FTB Teams 2101.1.12, FTB Quests 2101.1.41, FTB XMod Compat 21.1.15, Architectury 13.0.12, Skyblock Builder 21.1.39 + LibX 1.21.1-6.0.15, Sophisticated Core 1.21.1-1.5.49.2524 + Storage 1.21.1-1.6.27.2261, Tom's Simple Storage 1.21-2.4.2, Jade 15.11.0.
- `tools/` regenerates the outputs (`pip install nbtlib`):
  - `build_station.py` → station `.nbt`; `preview_station.py` prints its top-down map.
  - `build_quests.py` → the quest book (chapters + lang file); chapter text lives in `quests_early.py`, `quests_late.py`, `quests_mods.py`. See `docs/quests.md`.
  - `gen_machines.py` → Custom Machinery machine JSON.
- Versions the prototype thread ran its headless test on (2026-12-09): NeoForge 21.1.268, Create 6.0.10, Custom Machinery 0.10.79, CM Create 1.2.7, KubeJS 2101.7.2-build.381. Pin these.
- Loaded on a headless server on 2026-12-09: clean boot (0 KubeJS errors, 0 Custom Machinery warnings), station spawns, mechanics checked (see 6b). Not yet opened in a game client.

---

## 1. Pillar decisions this slice takes

| Risk from the review | What this slice does | Status |
|---|---|---|
| Free Create power | Water wheel, large water wheel, windmill bearing, steam engine recipes removed. Hand crank kept (it can't run unattended), now 32 SU/RPM (1024 SU held) and hunger-free. Flux Turbine is the only real SU source, 2048 SU at tier 0. See section 8. | **Decided by Marco 2026-12-09, strengthened 2026-12-10** |
| Mob farms under dusk | Natural spawning off (`doMobSpawning false`, decided by Marco 2026-12-09). Mobs exist only when the factory makes them: a **Specimen Vat** turns Life-line inputs into a mob and spawns it next to the machine, where the player's own killing setup (Create crushing wheels, deployers) harvests the drops. See section 7. | **Decided** |
| Infinite water | `waterSourceConversion false` (plus doInsomnia, doTraderSpawning, doPatrolSpawning false). Placing kelp, sugar cane, bamboo, cactus and saplings is blocked. No pre-placed water source blocks. Water only from the Condensation Tap or the Flux Dew route. | **[GUESS]** |
| Automatable tree | No real tree. The Station Planter is a pre-placed machine that makes logs slowly and has no crafting recipe, so it can't be copied. No saplings exist. | **[GUESS]** |
| Collector spam | Collectors stop if another Collector is within 4 blocks (9×5×9 box), and only 2/4/6 run by Forge stage (Stage 0–I / II / III+). Output = exposure band + **Collector Vanes** over open void (+10 mB/s each, 3/6/10 per Collector by tier). Growth is in place: Vanes and Collector Tuners, not copies. | **Decided by Marco 2026-12-09**, spike passed |
| Forge stockpiling | Each stage cycle needs one **Forge Charge** that is fresh for 60 s after it is made (Stage I: Crust Charge). Stale Charges turn into Dross in the Core. A chest stockpile can't pass a stage. | **Decided by Marco 2026-12-09**, spike passed |
| Silent idle machines | Checks run at recipe start, so a stopped machine shows the reason as an error (GUI status tooltip, Jade). The Forge Core has a diagnosis recipe that names what it waits for. | **Decided by Marco 2026-12-09**, spike passed |
| Create crushing/washing chains | Cobble→gravel→sand, gravel/sand washing, and milling of stone removed. Create crushing is used once: Lode → crushed metal. | done in script |
| Starting food | Hydroponic Beds are pre-placed machines, slow, no recipe. Food only, not a production source. | **[GUESS]** |

## 2. The starting station

41 × 41 deck plus two 3 × 3 Collector pads hanging over the void off the east edge (structure 46 × 9 × 41), floating at the Skyblock Builder island height (rebuilt 2026-12-09, Marco: bigger station, multiblock machines). The world around it is pure void: Skyblock Builder's generator makes empty chunks, and Distant Horizons ships with its distant generator off (`config/DistantHorizons.toml`: `generatorPlan = "DISABLED"`, `chunkGeneratorMode = "PRE_EXISTING_ONLY"`), because its own surface generator drew fake overworld terrain in the distance. DH still renders LODs of chunks that exist, so the forming world shows from afar.

Shell blocks are custom decorative blocks (drop only themselves, used by no recipe). **Resource producers and the Forge Core are multiblocks** (Marco 2026-12-10); the Flux Condenser, Flux Turbine and every Stage II+ machine are single blocks driven by Create. Multiblocks: shapes in `tools/multiblocks.py` (generates `startup_scripts/worldforge_multiblocks.js`, `global.WF_MULTIBLOCKS`), checked by tag, all rotation-symmetric (facing never matters). Every recipe of a multiblock carries a start function that names missing parts ("Structure incomplete: needs 3 Machine Frame") and a Custom Machinery structure requirement so JEI shows the shape.

Top-down map, generated from the structure file by `tools/preview_station.py` (north is up, the void is east):

```
* = = = = = = = = = = = = = = = = = = = * = = = = = = = = = = = = = = = = = = = * . . . . .
=                                       #                                       = . . . . .
=                                       #                                       = . . . . .
=                                       #                                       = . . . . .
=                                 b b b b b b b                                 = . . . . .
=                                 b b b b b b b                                 = . . . . .
=                                 b b b b b b b                                 = . . . . .
=                                 b b b b b b b                                 = . . . . .
=                                 b b b b b b b                                 = . . . . .
=                                       !                                       = . . . . .
=                                       #                                       = . . . . .
=       l f l     f f f                 #                                     ! = . . . . .
=       f H f     f l f                 *                   o f o               = . . # # #
=       l f l     f f f                 #               !   f x f               # # # # o #
=                         !             #                   o f o               = . . # # #
=       l f l     o f o                 #                                       = . . . . .
=       f H f     f o f         * d d d d d d d *                               = . . . . .
=       l f l     o f o         d d d d d d d d d                               = . . . . .
=                               d d o o o o o d d                               = . . . . .
=       l f l                   d d o d d d o d d           o f o               = . . . . .
* # # # f H f # * f f f * # # # d d o d O d o d d # # # ! # f f f # # # * # # # * . . . . .
=       l f l     f f f   !     d d o d d d o d d           o f o               = . . . . .
=                 f f f         d d o o o o o d d                               = . . . . .
=                               d d d d d d d d d                               = . . . . .
=                               * d d d d d d d *                               = . . . . .
=                                       #                                     ! = . . . . .
=                                       #                                       = . . # # #
=                                       #                                       # # # # f #
=                                       *                                       = . . # # #
=                                       #                 f f f                 = . . . . .
=                                       #             !   f f f                 = . . . . .
=                                       #                 f f f                 = . . . . .
=                                       *                                       = . . . . .
=                                     ! #                                       = . . . . .
=                                       #                                       = . . . . .
=                                       @                                       = . . . . .
=                                       *                                       = . . . . .
=                                       #                                       = . . . . .
=                             s s s s T w c                                     = . . . . .
=                                       #                                       = . . . . .
* = = = = = = = = = = = = = = = = = = = * = = = = = = = = = = = = = = = = = = = * . . . . .
```
Legend: `#` trim (edge + walkways), blank = plating, `=` railing, `*` station light (unlit), `d` Forge dais, `O` Forge Core, `p` pylon / `o` Flux Conduit / `f` Machine Frame / `l` Grow Lamp (multiblock parts, topmost shown), `b` AIR bay (offline), `!` signs, `C` seed Collector (pad A), `x` hand crank on the Flux Condenser, `H` Hydroponic Beds, `P` Station Planter, `W` Condensation Tap, `s` barrels, `T` lectern, `w` crafting table, `c` Operator Locker, `@` spawn (facing north, toward the Core; moved to z 31 in front of the Operator Quarters on 2026-12-10, map above is older). Corner and mid-edge pylons are 5 high with a light on top.

| Multiblock | Shape (around the controller) | Parts | At start |
|---|---|---|---|
| Forge Core | 5×5 dais floor, 4 pylon posts 2 high at the corners, 5×5 conduit halo on top | 25 Dais, 8 Pylon, 16 Conduit | built, formed |
| Void Collector | frame under, conduit on top | 1 Frame, 1 Conduit | pad A built; pad B has the frame |
| Strata Press | 3×3 frame base, 4 frame corners, 3×3 roof (8 frames + conduit centre) | 21 Frame, 1 Conduit | 3×3 foundation in the CRUST bay; the player makes the other 12 Frames + Conduit |
| Cultivation Planter | 3×3 frame base, 4 frame corners, Grow Lamp on top | 13 Frame, 1 Lamp | 3×3 foundation in the LIFE bay |
| Hydroponic Bed ×3, Station Planter, Condensation Tap | 3×3 frame base + lamps / frames / conduits | see multiblocks.py | built, running (no controller recipe) |

Part recipes (Stage 0-makeable): Machine Frame ×4 = 4 Inert Matter + 1 Andesite Alloy; Flux Conduit ×4 = 4 Inert Matter + 1 Flux Coil; Grow Lamp = 4 Void Motes + 1 Forged Stone; Forge Pylon = Forged Stone / Flux Conduit / Forged Stone.

**Station look and comfort (2026-12-10, Marco: "make the station better").** Built from Create, Create Deco and the shell blocks, no new block ids (`tools/build_station.py`):
- **Hull**: a stepped keel of 6 layers under the deck (Create Deco industrial iron hull, station-trim bands with a station light every 4, a 3x3 keel light). The template's deck is at template y 6 and `templates.json5` offsets it by -6, so the deck stays at the island height and all deck-relative coordinates are unchanged. Terrain never reaches it (reserved radius 36).
- **Forge arch**: metal girder posts at the dais corners and a trim ring at y 7 with station lights; nothing hangs over the Core.
- **Operator Quarters** (x13-27, z33-39): industrial iron cabin with windows, door and lit cage lamps; inside a storage wall (8 barrels), lectern, crafting table, Operator Locker, a Create toolbox and a bed. The **Observation Deck** on its roof (catwalk stairs on the west side) is where the ending is watched from. Spawn moved to (20, 1, 31), in front of the cabin, facing the Core.
- **Bins**: Mote Bin against the Condenser; Wheat/Carrot/Potato Bins against the Beds and a Log Bin against the Station Planter, which now auto-output like the Collector; a Water Reserve tank on the Condensation Tap. No more emptying machine GUIs by hand.
- Collector pads: catwalk gangways, girder struts down to a light. Pad A still has ~133 open blocks (50 mB/s band needs 110).
- `function worldforge:station/lights_on` switches every light (deck, arch, roof, hull, keel) in two fills.

**Working at start**
- **Seed Collector** on pad A, two blocks off the deck: open void on every side (~134 open blocks in its band, 50 mB/s).
- **Flux Condenser** (single block) against the seed Collector on pad A, **hand crank** on top. The Collector's Flux tank auto-outputs into any neighbour, so it needs no pipe or pump; the Condenser auto-outputs Motes into a neighbouring Basin or chest.
- **Condensation Tap**: 10 mB/s water (auto-outputs to neighbours). **3 Hydroponic Beds**: one wheat/carrot/potato every 60 s each. **Station Planter**: 1 oak log every 30 s (was 45 s; logs feed casings, cogs and cranks now that the kit is small).
- 4 barrels, a crafting table, the **Operator Locker** (kit, below). **Station lights** (unlit) switch on when Stage 0 completes.

**Visible goals**
- **Forge Core** in the middle, dark. **FLOW bay**: empty module floor where the first Flux Turbine goes (Stage 0's goal). **CRUST bay** and **LIFE bay**: laid foundations with signs naming what to build. **Pad B**: a foundation frame for the second Collector. **AIR bay**: offline floor until Stage III.
- The NW, NE and SW quadrants are empty factory floor.

**Operator Locker (starter kit)**: a help, not the early game (Marco 2026-12-10). Wrench, goggles, 16 bread, 16 shafts, 4 cogwheels, 8 andesite alloy, 8 fluid pipes, 4 copper ingots, 18 dried kelp. Everything in it is makeable from the station's own Motes, Inert Matter and logs; it saves about the first half hour. The press, basin, casings, iron, frames and conduits of the old kit are gone.

## 3. Stage 0–I resource graph and numbers

All rates assume 64 RPM unless noted; Custom Machinery recipes use `scaling: true`, so 128 RPM runs twice as fast.

```
Void (exposure) ─► Collector ─► Void Flux ─┬─► Flux Condenser ─► Void Mote ─► compacting ─► Inert Matter
                                           ├─► Flux Turbine ─► SU (everything kinetic)
                                           └─► mixing w/ Inert Matter ─► Water (expensive "Flux Dew")
Inert Matter ─► Strata Press ─┬─► Forged Stone + Dross
                              ├─► Andesite            (Create andesite alloy)
                              ├─► Ferrous Lode  (+ Flux) ─► crushing ─► crushed iron (+ Dross) ─► iron
                              └─► Cupric Lode   (+ Water)─► crushing ─► crushed copper (+ Dross) ─► copper
Dross + Water ─► Cultivation Planter (seed Life) ─► Biomass ─► kelp / string / slime (with Culture Slides)
                                                        └─► compacting ─► Biofuel (furnace + campfire heat)
```

| Machine | Recipe | Time | Power | Notes |
|---|---|---|---|---|
| Void Collector | → 15 / 30 / 50 mB Flux per second + 10 mB/s per Vane | 1 s | none | band by open blocks (air or `worldforge:void_transparent`) in a 7×3×7 box (floor layer to one above the machine, 147 blocks): <100, ≥100, ≥110. Solid floor ≈97 → 15; overhang/thin walkway → 50; the station's own Collector ≈121 → 50. **Vanes**: `worldforge:collector_vane` blocks within 3 blocks with 8 open blocks below; a shared Vane counts for the nearer Collector; max 3 / 6 / 10 by tier (1 + Collector Tuners in the tuner slot, 0–2). Errors: another Collector within 4 blocks, stage cap (2/4/6, oldest Collectors keep running), Flux tank full. Scan cached 100 ticks. Logic: `worldforge_logic.js`. **[GUESS] thresholds** |
| Collector Vane (craft) | 1 iron + 3 Forged Stone + 1 Flux Coil → 1 Vane | | | Mk II/III Tuner recipes come with Stages II/III (Flow product, Storm Charge). **[GUESS]** |
| Flux Condenser | 100 mB Flux → 1 Void Mote | 2 s | 32 RPM, 4 SU/RPM | hand crank can run it |
| Create compacting | 2 Void Mote → 1 Inert Matter | Create default | press | |
| Flux Turbine | 25 mB/s Flux → 64 RPM, 32 SU/RPM (2048 SU) | 1 s | outputs | single block; 0-3 Turbine Stators: 2048 / 3072 / 4096 / 6144 SU for 25 / 30 / 35 / 45 mB/s |
| Strata Press | 4 Inert Matter → 3 Forged Stone + 1 Dross | 5 s | 64 RPM, 8 SU/RPM | |
| Strata Press | 2 Forged Stone + 1 Inert Matter → 2 Andesite | 5 s | same | |
| Strata Press | 2 Forged Stone + 2 Inert Matter + 100 mB Flux → 1 Ferrous Lode | 10 s | same | |
| Strata Press | 2 Forged Stone + 1 Inert Matter + 250 mB Water → 1 Cupric Lode | 10 s | same | water is the Stage I squeeze |
| Create crushing | Ferrous Lode → 2 crushed raw iron + 50% Dross | | | the only crushing step |
| Create crushing | Cupric Lode → 2 crushed raw copper + 50% Dross | | | |
| Strata Press | Charge Mold (1 durability) + 2 Forged Stone + 100 mB Flux → 1 **Crust Charge** | 5 s | same | priority 4, only with a mold in the mold slot. Charge stamped with game time (rounded to 10 s) in `minecraft:custom_data` `wf_t`; fresh for 60 s. Press errors "Output slot full" instead of losing a Charge. Mold: 4 Forged Stone + 4 Dross, 256 uses. **[GUESS]** |
| Create mixing | 1000 mB Flux + 1 Inert Matter → 250 mB Water | | | 2nd water route, expensive by design **[GUESS]** |
| Cultivation Planter | 1 Dross + 250 mB Water → 2 Biomass | 10 s | 32 RPM | runs when no slide/biomass match |
| Cultivation Planter | 1 Dross + 1 Biomass + 250 mB Water + slide (1 durability) → 2 kelp / 1 string / 1 slimeball | 10 s | 32 RPM | Culture Slides wear out (64 uses) **[GUESS]** |
| Create compacting | 4 Biomass → 1 Biofuel | | | Biofuel burns 1600 ticks (8 items) |

**Stage I Forge requirement** **[GUESS]**: every 40 s cycle the Core takes 6 Forged Stone + 1 Ferrous Lode + 1 Cupric Lode + **1 fresh Crust Charge** and needs 32 RPM. 15 back-to-back cycles (10 minutes) complete the stage. (Was 30 s x 20; `tools/balance.py` showed that needed ~100% of the 160 mB/s Stage I supply, against the ~75% rule, so the cycle was stretched, 2026-12-09.) A gap of more than 7 s between cycles resets the streak. The Charge is checked first: a stale one becomes Dross in the Core's Dross slot (only if there's room) and the cycle doesn't start. A lowest-priority diagnosis recipe shows "Waiting for: …" while inputs are missing and steps aside once the cycle can start.
Sustained demand: 14 Forged Stone, 2 Ferrous, 2 Cupric, 2 Charges per minute → about 35 Inert Matter/min → about 7.5 B/min of Flux (≈125 mB/s, ~78% of 2 Collectors with 3 Vanes each at 80 mB/s, per Marco's Forge tuning rule), plus ~1.5 B/min for the Turbine (≈150 mB/s total of 160). That forces the player to build Vane platforms out into the void, and the presses need ~128 RPM to keep up (first Turbine Stator). Tight: if playtests show it's too tight, raise Vanes to +12 mB/s before raising the cap. Water: 500 mB/min for Cupric, the Tap gives 600, and the Planter wants some too. Tight on purpose: Flux Dew covers the gap at a cost, and it foreshadows Flow.

## 4. Quest chapter: "Wake & Crust" (26 quests)

No fetch quests: every task is "make it", "build it" or "run it". Rewards are small and never skip a step. Lore voice: the station's log, addressed to "Operator".

**Stage 0 — Wake (1–2 h, rewritten 2026-12-10, text in `tools/quests_early.py`)**: wake, reading the station, Operator Locker (optional), what still runs, turn the crank, matter from nothing (Inert Matter by hand), andesite alloy, press and basin, Flux Coil, Flux Turbine, station power restored, let it run, machine frames, Flux Conduit, edge of nothing (second Collector), Strata Press.

**Stage I — Crust (3–12 h)**
11. **Forged Stone** — 32 Forged Stone. Dross appears.
12. **Andesite from strata** — 16 Andesite Alloy.
13. **Ferrous Lode** — 4 Ferrous Lode.
14. **The one crusher** — 2 crushing wheels (only Lodes are crushable, said in text).
15. **First iron** — 16 iron ingots. Reward: 2 Sophisticated Storage barrels.
15b. **Sorted Storage** — Tom's Simple Storage terminal + connector, re-reciped with Stage I items only (agreed with the resource audit). Reward: 16 cables.
16. **Cupric Lode** — 4 Cupric Lode (water squeeze introduced).
17. **Flux Dew** — 1 B of Water from mixing (shows the expensive route).
18. **Dross has a use** — place a Cultivation Planter.
19. **Biomass and Biofuel** — 4 Biofuel.
20. **Culture Slides** — one of each slide.
21. **Belts at last** — 8 belt connectors (kelp from Life seed).
22. **Turbine Stator** — install one (anti-spam: grow in place).
22b. **Collector Vanes** — 3 Vanes (after First Iron).
22c. **Crust Charge** — 1 Crust Charge; teaches the 60 s freshness.
23. **Forge Stage I: Crust** — stage task `wf_stage_1`, now also needs Vanes and Charge. Reward: the rock ring forms (command).

## 5. Open questions for Marco
1. ~~Mob spawning~~: decided (natural off, crafted mobs via Specimen Vat).
2. ~~Starter kit~~: generous, confirmed.
3. ~~Stage I Forge~~: 10 minutes sustained, confirmed.

## 6. Spike list (must test in game before building on it)
1. ~~CM block requirement~~ and ~~machineID key~~ and ~~command source~~: confirmed against CM 1.21 source by the prototype thread (not yet in game). The command runs at the machine's block with no entity, which the Forge function already handles.
2. CM `command` requirement: what position/source it runs as (the Forge streak function needs the Core's position; I use a marker entity as fallback).
3. CM machine item in KubeJS crafting output (`custommachinery:custom_machine_item` + machine component id).
4. CM upgrades (Turbine Stator) on 1.21.1.
5. KubeJS 7 builder method names (fluid builder, light level, sound type).
6. Create 6 JSON fluid ingredient format for mixing.
7. FTB Quests 1.21 SNBT import (text may migrate to lang files on first load; open and re-save in the editor).
8. Skyblock Builder places structure entities (the core marker) and block entities (locker contents, signs).

## 6b. Proven on 2026-12-09 (headless spike, `worldforge-spike2-server/RESULTS.md` on Marco's PC)
- Start-phase function requirements show their text as an error (GUI status, Jade); check-phase (`requireFunctionToStart`) only shows idle. Checks go **before** item inputs (else one item is held during the error).
- A diagnosis recipe must succeed whenever another recipe could start, or it blocks them. Don't use `resetOnError` with it (hides the message).
- Charge stamps survive hoppers, funnels and belts and stack per 200-tick window. **Still to confirm in a normal game:** a belt delivering stamped Charges into a chest.
- Vane counting, shared Vanes and tier-by-item-count work; 10 Collectors ≈ 0.5 ms/tick. Errored machines retry every tick, hence the 100-tick scan cache.
- **Slice-01 files load-tested headless (2026-12-09, `slice01-test-server/RESULTS.md` on Marco's PC):** station spawns with all machines and the core marker; all 19 machine recipes, 16 crafting and 7 Create recipes register; seed Collector 50 mB/s, +10 per Vane (3 counted at tier 1), spacing, the 2-cap and Flux-tank-full errors show; the Strata Press stamps Charges (`stack.customData` reads them, the string fallback also works); the Forge Core diagnosis, cycle, stale-to-Dross and full-Dross-slot cases work; a shortened Stage I sets `wf_stage=1`, the stage tasks, the rock ring and lifts the Collector cap to 4.
- Still open: belt to chest (a belt end drops the Charge on top of a chest; a belt end into an andesite funnel stalls headless), the placement bans, quest item tasks and tooltips, and whether players play on the spawn station or get a team station (Skyblock Builder `mainSpawnIsland`). These need a game client.
- After Stage I the Forge Core shows plain "running": its diagnosis recipe succeeds every tick once the stage is done. Harmless; give it a "Core rests" text when Stage II is built.

## 7. Crafted mobs: the Specimen Vat (decided 2026-12-09, after this slice)

Marco's rule: natural mob spawning is off, but the player can **make mobs in the factory and spawn them to kill**.
Proposal for when the Life line becomes the focus (first version Stage II, full in Stage IV):
- **Specimen Template** (item, reusable, wears out like Culture Slides): one per mob kind, crafted from Life-line products. The Hollow Grove fragment later unlocks richer templates.
- **Specimen Vat** (Custom Machinery): Biomass + Living-line fluid + Flux + template durability → after the grow time, a `custommachinery:command` requirement runs `summon <mob> ~ ~1 ~` at the machine (confirmed: the command runs at the machine's block). The mob gets a tag (`wf_specimen`) and no AI-driven wandering beyond a small pen.
- The **player builds the kill floor** (crushing wheels, deployers with swords, fans). That's an automation puzzle, not a free farm, because every mob costs inputs.
- It's a **second route** for mob materials (bone, gunpowder, leather, ender pearls later), next to the Planter route. Each route has its own trade-off: specimens give several drops at once but cost Flux and need a kill floor.
- Cap: one mob alive per Vat at a time (block/entity check before spawning), so lag stays low and spam isn't worth it.
- Specimen roster (from the resource audit): spider (string), cow (leather), slime in Stage II; skeleton, creeper, zombie (bone, gunpowder) in Stages III–IV.
- Anti-free-source rules for crafted mobs (from the resource audit, to script with the Vat): no breeding, no chicken eggs, no wool regrowth after shearing, no slime splitting, no zombie conversion, despawn after ~10 minutes if not killed.
Not in slice-01 files yet; Stage 0–I needs no mob drops.

## 8. Early game around Create (Marco 2026-12-10)

Marco: Create easier to craft from early resources, the starter chest only a help, cranking without hunger, only resource producers and the Forge Core as multiblocks, Create stronger with more SU early.

**Stage 0 from the station's own production.** The station makes Void Flux (seed Collector), Motes (Condenser + crank), logs (Station Planter, 1 per 30 s), water and food. Every core Create part has a route from those (`server_scripts/worldforge_recipes.js`, "Create, early"); Inert Matter stands in for iron plate/ingot/block and copper sheet:

| Item | Early recipe | Create's own (kept) |
|---|---|---|
| Inert Matter | 4 Motes by hand (2x2) | 2 Motes compacting |
| Andesite Alloy | 2 Inert Matter + 2 Motes (2x2, crossed) | andesite + iron/zinc nugget |
| Andesite casing | alloy + any log (shapeless) | item application on stripped log |
| Mechanical Press | shaft, casing, 3 Inert Matter | shaft, casing, iron block |
| Whisk / Propeller | alloy + Inert Matter | alloy + iron sheets |
| Fluid pipe x4 | Inert Matter, Mote, Inert Matter | copper sheet + ingot |
| Fluid tank | Inert Matter, barrel, Inert Matter | copper sheets + barrel |
| Drill / Saw | alloy, Inert Matter, casing | iron |
| Chute x4 | Inert Matter, alloy, Inert Matter | iron |
| Funnel x2 / Tunnel x2 | alloy + Mote | alloy + dried kelp |
| Crushing wheel x2 | 3x3: alloy, Forged Stone, planks (Stage I) | 5x5 mechanical crafting (needs brass crafters, was unreachable in Stage I) |
| Flux Coil | 4 Motes + 1 Inert Matter (1) | 4 Motes + copper (now 2) |
| Flux Turbine | 4 Coils, 2 Inert Matter, 2 shafts, casing | |
| Flux Condenser (new recipe) | Inert Matter, Mote, 2 Coils, casing, basin | |
| Void Collector / Strata Press / Cultivation Planter | casing instead of copper casing / iron block | |

Path without the kit: crank → Motes → Inert Matter by hand → alloy → press + basin (compacting doubles yield) → coils → Turbine (lights) → frames + conduit → second Collector → Strata Press. About 75 Inert Matter in all, roughly 15 B of Flux: Stage 0 is 1-2 hours now, mostly building, not grinding.

**Power (pillar: free power stays hand-crank only).** `config/create-server.toml` (copied into every new world): `crankHungerMultiplier = 0`; hand crank and valve handle capacity 8 → 32 SU/RPM (1024 SU while held); Create Connected crank wheels likewise (`create_connected-server.toml`). Stress impact halved for press, crushing wheel, mixer, millstone, fan, pump, drill, saw, deployer, crafter, arm, ejector, turntable, hose pulley. The Flux Turbine doubles (2048 SU at tier 0). Picked because it keeps the decided rule (no unattended free source) while one Turbine now carries a whole Stage I line.

**Multiblocks.** Kept: Void Collector, Strata Press, Cultivation Planter, Hydroponic Beds, Station Planter, Condensation Tap (resource producers) and the Forge Core. The Flux Condenser and Flux Turbine became single blocks (removed from `tools/multiblocks.py` and `tools/textures/formed.py`). Stage II+ machines were already single blocks.

**Auto-output.** The Collector's Flux tank, the Tap's water tank and the Condenser's Mote slot push into neighbours (CM `config.output`), so a Turbine or Condenser placed against a Collector runs with no plumbing.

**Balance.** `tools/balance.py` Turbine upkeep roughly halved (25/40/65/75/100 mB/s); Forge Stages III and IV take 20 and 22 Forged Stone per cycle (were 16) to stay inside 65-85% of supply.
