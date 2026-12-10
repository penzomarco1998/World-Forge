# World Forge — Stages II to V and the ending (build spec)

Companion to `slice-01/DESIGN.md` (Stage 0–I). Same rules: pillars and off-limits list from the project, numbers on the slice scale (64 RPM base, 30 s Forge cycles, Forge tuned to ~75% of supply).
**[GUESS]** = my call, to be tuned by playtest. Balance math: `tools/balance.py` (run it, it prints every stage's Flux budget).

## 0. Rules that hold for every stage
- **One new core mechanic and one new interlock per stage** (design doc s10).
- **Forge cycle = 30 s.** Each stage recipe is gated by the completed stage (silent check), needs that stage's own fresh **Forge Charge** (60 s, stale -> Dross), and decays instead of resetting from Stage II on: a cycle window missed (gap > 37 s) costs 2 cycles of progress. Stage I keeps its 20-cycle reset rule.
- **Anti-spam:** Collectors cap 2/4/6/6/6 by stage, grow by Vanes + Tuners (Mk II: Stage II, Deep Brine; Mk III: Stage III, Storm Charge; Mk IV: Stage IV, Resonant Crystal -> 14 Vanes). Fractional Towers cap 1 (Stage II) / 2 (Stage III+), grow by height. Collectors only work in the overworld (fragments have no void to draw from).
- **Every byproduct has a consumer** (table in s6). Every fluid is a real Forge substance (no chemistry).
- Machines show why they stop (start-phase checks, as in slice-01). Stage gates are check-phase (silent skip) so a not-yet-unlocked recipe never blocks a running one.

## 1. Stage II — Flow (12–22 h)
**Core mechanic:** the Fractional Tower, a multiblock that grows by height. **Interlock:** Crust heat drives Flow; Flow brine feeds Crust (leaching); Flow vapor seeds Air.

| Machine | Recipe | Time | Power |
|---|---|---|---|
| **Lode Smelter** (Crust) | 2 crushed ore (iron/copper/zinc/gold) + 1 Biofuel -> 2 ingots + 250 mB **Residual Heat** | 6 s | 64 RPM, 8 SU/RPM |
| | 1 Dross + 1 Biofuel -> 400 mB Residual Heat ("slag burn") | 6 s | same |
| **Fractional Tower** (Flow) | controller + 1–6 **Tower Sections** stacked on top. Every 5 s, per section: 100 mB Flux + 25 mB Residual Heat. Section *n* adds one fraction: 1 Water 250, 2 Brine 100, 3 Vapor 100, 4 Magma (lava) 100, 5 Magma 100, 6 Brine 100 (mB per 5 s). With 25 mB Cold Vapor per section (Stage III) all outputs x1.5. | 5 s | 64 RPM, 16 SU/RPM |
| **Leaching Vat** (Crust x Flow) | Ferrous Lode + 250 Brine -> 2 crushed iron + 2 redstone | 10 s | 32 RPM, 8 SU/RPM |
| | Cupric Lode + 250 Brine -> 2 crushed copper + 1 quartz | 10 s | |
| | Pale Lode + 250 Brine -> 2 crushed zinc | 10 s | |
| | Ferrous Lode + 250 Brine + 100 Spore Acid -> 1 crushed iron + 1 crushed gold + 1 redstone | 10 s | |
| | 2 Forged Stone + 100 Brine -> 2 sand ("brine erosion") | 5 s | |
| | 2nd route, Drowned Shelf: Ferrous Lode + 250 Deep Brine + 50 Spore Acid -> 2 crushed gold + 2 redstone; Cupric Lode + 250 Deep Brine -> 2 crushed copper + 2 quartz + 1 lapis | 10 s | |
| **Strata Press** (new) | 2 Forged Stone + 1 Inert Matter + 100 Brine -> 1 **Pale Lode** (zinc) | 10 s | |
| **Spore Culturer** (Life seed+) | 2 Biomass + 250 Water -> 100 mB **Spore Acid** | 10 s | 32 RPM, 4 SU/RPM |
| **Vapor Condenser** (Air seed) | 100 Vapor -> 50 **Breath** + 50 Water | 5 s | 32 RPM, 4 SU/RPM |
| **Create mixing** | 1 Dross + 250 Water + 100 Breath -> 1 dirt (**Fertile Strata**, decided) | | |
| **Charge Former** | Charge Mold + 1 Forged Stone + 250 Water + 100 Magma -> 1 **Flow Charge** (fresh 60 s) | 5 s | 64 RPM, 8 SU/RPM |
| **Cultivation Planter** (new slides) | Ligneous slide -> 2 oak logs; Saccharine slide -> 2 sugar cane; Hide slide -> 1 leather | 10 s | |
| Blaze Burner | crafted: empty burner + 1 **Flux Ember** (1 Magma bucket + 4 Biofuel + 1 Flux Coil). Burns Biofuel. Unlocks Create heated mixing (brass). | | |

**Fragment 1, the Drowned Shelf:** opened by the **Rift Anchor** (Stage II). The only place with **Brine Vents**; a **Deep Brine Well** placed on a vent makes 20 mB/s Deep Brine with no power. Deep Brine is the 2nd route for gold/redstone/quartz/lapis and the input of the **Collector Tuner (Mk II)**. Outpost ships Deep Brine home through a **Rift Link** pair (sender pays 50 mB Flux per transfer of up to 1000 mB / 8 items, so the outpost needs Flux shipped in: a two-way link puzzle).
**Lore:** its Flow line overflowed, with no Air line to vent vapor.

**Stage II Forge cycle (30 s, 24 cycles = 12 min):** 8 Forged Stone, 1 Ferrous Lode, 1 Cupric Lode, 1 Pale Lode, 1000 mB Water, 200 mB Magma, 1 fresh Flow Charge; 64 RPM.
**Visible change:** seas fill the rock ring's basins (decorative Forged Sea, not a water source).

## 2. Stage III — Air (22–32 h)
**Core mechanic:** sky exposure (machines that must see the sky) and weather. **Interlock:** Air's Cold Vapor cools the Flow tower (x1.5); Storm Charge drives the advanced parts of every line.

| Machine | Recipe | Time | Power |
|---|---|---|---|
| **Atmospheric Condenser** (Air) | must see the sky. 200 Vapor + 100 Flux -> 150 Breath + 50 **Cold Vapor**. Grows in place with **Condenser Fins** (0–2 in its fin slot: x1 / x1.5 / x2 per cycle). | 5 s | 64 RPM, 16 SU/RPM |
| **Charge Collector** (Air) | must see the sky. -> 1 **Storm Charge** every 90 s at the station (every 30 s during a thunderstorm after Stage III); every 6 s in the Ashen Field. | | none |
| **Blaze cake** | 1 Storm Charge + 2 Biofuel + 1 sugar -> 1 blaze cake (Create superheat) | | |
| **Collector Tuner Mk III** | 1 Tuner + 2 Storm Charge + 2 brass + 4 Breath bucket-equivalents | | |
| **Charge Former** | mold + 1 glass + 200 Breath + 1 Storm Charge -> 1 **Air Charge** | 5 s | |

**Fragment 2, the Ashen Field:** endless electrical storm (scripted lightning). The Charge Collector runs 15x faster there; Ash Drifts give **Cinder** (Charge Collector byproduct, 1 per Charge) -> gunpowder with Dross (2nd gunpowder route before creepers exist). **Lore:** it had energy but no Life to anchor it.

**Stage III Forge cycle (30 s, 30 cycles = 15 min):** 10 Forged Stone, 2 Ferrous, 1 Cupric, 1 Pale, 1500 Water, 300 Magma, 400 Breath, 1 Storm Charge, 1 fresh Air Charge; 64 RPM.
**Visible change:** the sky opens: dusk ends, day/night and weather start.

## 3. Stage IV — Life (32–45 h)
**Core mechanic:** living production (soil you make, mobs you make). **Interlock:** Life needs all three other lines (Fertile Strata = Crust+Flow+Air, Spore Acid back into Crust, Resonant Crystal = Crust+Air).

| Machine | Recipe | Time | Power |
|---|---|---|---|
| **Cultivation Vat** (Life) | 1 dirt + 2 Biomass + 100 Breath + 100 Spore Acid + 1 Grove Spore -> 2 **Living Soil** | 10 s | 64 RPM, 16 SU/RPM |
| | 1 Living Soil (consumed 25%) + 250 Water + 50 Breath -> 6 Biomass + 2 oak logs | 10 s | |
| **Resonance Chamber** | 1 quartz + 2 redstone + 1 Storm Charge + 100 Cold Vapor -> 1 **Resonant Crystal** | 10 s | 128 RPM, 16 SU/RPM |
| **Specimen Vat** (from Stage II) | Specimen Template (durability) + 4 Biomass + 100 Spore Acid + 200 Flux -> summons the mob above the Vat (one alive per Vat, despawns in 10 min, no breeding/eggs/regrowth/splitting) | 30 s | 32 RPM, 8 SU/RPM |
| | Stage II templates: Arachnid (spider), Bovine (cow), Gelatinous (slime). Stage IV templates need a **Dormant Seed** from the Hollow Grove: Osseous (skeleton), Volatile (creeper), Rotting (zombie). | | |
| **Collector Tuner Mk IV** | Tuner + 2 Resonant Crystal + 1 Living Soil: 14 Vanes | | |
| Rich leaching | Ferrous Lode + 250 Deep Brine + 100 Spore Acid + 1 Resonant Crystal -> 1 diamond | 20 s | |
| **Charge Former** | mold + 1 Living Soil + 200 Spore Acid + 2 Biomass -> 1 **Life Charge** | 5 s | |

**Fragment 3, the Hollow Grove:** petrified forest over a dormant seed vault. A **Spore Harvester** works only on the Grove's **Seed Vault** blocks: 1 **Grove Spore** per 15 s and a **Dormant Seed** per 2 min (no power; ship them home by Rift Link). **Lore:** it built life on a weak Crust and collapsed.

**Stage IV Forge cycle (30 s, 30 cycles = 15 min):** 10 Forged Stone, 2 Ferrous, 2 Cupric, 1 Pale, 1500 Water, 300 Magma, 400 Breath, 1 Storm Charge, 2 Living Soil, 4 Biomass, 1 fresh Life Charge; 64 RPM.
**Visible change:** moss, grass and trees spread over the rock ring.

## 4. Stage V — Genesis (45–60 h) and the ending
**Core mechanic:** everything at once. **Genesis cycle (30 s, 40 cycles = 20 min):** 12 Forged Stone, 2 Ferrous, 2 Cupric, 2 Pale, 2000 Water, 400 Magma, 600 Breath, 2 Storm Charge, 2 Living Soil, 6 Biomass, 1 Resonant Crystal, 1 fresh **Genesis Charge** (mold + 1 Resonant Crystal + 1 Living Soil + 100 Magma + 100 Breath); 128 RPM. Decay on stall (2 cycles per missed window).
**Sequence:** credits music, the Core ignites (light, beacon beam block), terrain grows ring by ring outward over ~90 s (hills of decorative stone, soil, grass, trees, seas), the sky and fog shift, a few harmless animals appear (no loot). Final quest: *"Look around."* No reward item.
**After the end:** the Core keeps an **upkeep recipe** (1/4 of a Genesis cycle every 30 s). Each 10 consecutive upkeep cycles grow one more outer ring (up to radius 400). A stall only dims the Core and pauses growth; nothing reverts.

## 5. Exploration: Rift Anchor and Rift Links
- **Rift Anchor** (Stage II): a machine at the station. Insert an **Attuned Rift Key** for a fragment; first opening costs resources (Shelf: 16 Pale Lode + 4 B Water + 1 B Magma; Field: 8 Storm-free... see recipes), after which the fragment stays open. Sneak-use the Anchor with the key's fragment open to step through; a **Return Anchor** in each fragment brings you back.
- Fragments are void dimensions with a hand-built outpost site (built by script on first open), lag-light, no mobs.
- **Rift Links** (send/receive, items and fluids) pair by Rift Key. Sender pays 50 mB Flux per transfer. Each link chunk-loads its own chunk.

## 5b. Fragment ruins and second routes (2026-12-10)
- **Ruins:** each fragment is built around the wreck of its failed station (Station 7 flooded deck and toppled tower,
  Station 9 scorched collector field and dead Core, Station 11 sunken deck with stone trees grown through it). Derelict
  blocks drop nothing. Three **Operator Terminals** per ruin (unbreakable) hold the operator's log; reading all three
  grants `wf_q_logs_<fragment>` (optional quests). Code: `wfRuin()` in `worldforge_world_late.js`.
- **Second routes** (design s10, see `docs/gap-analysis.md`): quenched Forged Stone (Magma + Cold Vapor, compacting),
  Ferrous from Cinder + Residual Heat, Cupric from Deep Brine, Pale from Dross + Spore Acid, Magma from a superheated
  Basin, Living Soil without a Spore, Resonant Crystal from lapis.
- **Machine effects:** every working recipe ends with a themed particle/sound effect (`worldforge_fx.js`).

## 6. Byproduct consumer table
| Byproduct | Made by | Consumed by |
|---|---|---|
| Dross | Strata Press, crushing | Planter, Lode Smelter (slag burn), Fertile Strata, Charge Mold, stale Charges return it |
| Residual Heat | Lode Smelter | Fractional Tower |
| Brine | Tower | Leaching Vat, Pale Lode, sand |
| Vapor | Tower | Vapor Condenser, Atmospheric Condenser |
| Magma | Tower | Forge, Flow/Genesis Charge, Flux Ember, obsidian (Rift Anchor) |
| Breath | Vapor/Atmospheric Condenser | Fertile Strata, Living Soil, Forge, Air/Genesis Charge, Tuner Mk III |
| Cold Vapor | Atmospheric Condenser | Tower coolant, Resonance Chamber |
| Storm Charge | Charge Collector | Forge, Air Charge, Resonant Crystal, Tuner Mk III, blaze cake |
| Cinder | Charge Collector (Ashen Field) | gunpowder |
| Spore Acid | Spore Culturer | Leaching (gold), Living Soil, Specimen Vat, Life Charge |
| Biomass | Planter, Vat | Biofuel, Spore Culturer, Living Soil, Specimen Vat, Forge |
| Biofuel | compacting | Smelter, furnaces, Blaze Burners, Flux Ember |

## 7. Pillar checks
- No cobblestone generator: lava meeting water makes **Barren Rock** (no drops) instead of cobble/stone/basalt (NeoForge fluid-place event).
- No sieving / crushing chains: Lodes stay the only crushable input; leaching is a one-step merge recipe.
- No singularities, creative items, EMC, real chemistry, per-mod crystal tiers: Resonant Crystal is one material used across lines.
- No fetch quests: every fragment needs a running outpost; quests ask to build/run, not to bring back a block.
