# World Forge — Design Document

*Working title. Minecraft tech skyblock modpack. Design date: 2026-12-09.*

---

## 1. Intent and the why

Players should finish this pack and say: **"this wasn't the same boring skyblock progression — the grind was worth the prize, and it was fun."**

The pack replaces the classic skyblock loop (AFK cobblestone → sieve → crush cobble/gravel/sand/dust → ores → spam machines → singularities → creative item) with its own progression, where **how you make resources is itself the novelty**.

The prize is **the factory itself**: when the questbook is done, the player's factory runs fully autonomously and they can sit and watch it. The feeling is *finishing a jigsaw puzzle made of IQ-test puzzles and hanging it on the wall*. Each production chain is one puzzle piece; the pieces **interlock** (one line's byproduct is another's input; some products only exist when lines merge), so full automation means understanding the whole web.

### Premise

The player is the operator of a **World Forge station**, a high-tech base sent into the void with one purpose: **build a world out of nothing.** The station starts with basic farms for survival and enough equipment to start production. Everything else the player makes. When the final Forge stage is sustained by the automated web, **a world forms around the station**.

Lore layer: the pocket dimensions the player visits are **fragments of earlier, failed Forge attempts**. Each one failed because one part of its production web stalled. This foreshadows the finale (the Forge needs *sustained*, simultaneous supply, not a stockpile).

---

## 2. Goals, non-goals, anti-goals

### Goals (the user's pillars)
- **Unique progression** — designed order and logic of unlocks, not a mod pile.
- **Original resource making** — new, themed ways to turn nothing into materials.
- **Interlocking production** — chains merge; byproducts are combination points, not waste.
- **Incremental production and demand** — each stage needs more of what you make plus something new.
- **Not too much grind, well balanced** — effort always unlocks something meaningful.
- **Strong starting scenario** — the opening station is memorable on its own.
- **Meaningful, non-gameplay ending** — a visible world forming around a fully automated factory.
- **Exploration that changes production** — not "go there, get block, reward".
- **Early inventory sanity** — storage/sorting is cheap and early.

### Non-goals
- Magic progression, combat/RPG focus, boss fights.
- Multiplayer-specific balancing (should work with friends, tuned for solo).
- Kitchen-sink mod variety.

### Anti-goals (failure even if it "works")
- AFK-clicking a cobblestone generator, sieving, or cobble→gravel→sand→dust crushing chains.
- Long manual crafting loops (e.g. 2,000 crucibles from compost-made bone meal). Manual steps are a short tutorial at most, then each gets automated or replaced.
- Fetch quests: "go there, get that block, here's your reward."
- Spamming copies of the same machine (generators, smelters) because production is slow.
- **Singularities** or any compress-everything endgame.
- **Creative items** (creative generator etc.) or any reward that invalidates the balancing the player did.
- Expensive or unreachable inventory management.
- Resembling **Antimatter Chemistry** (stranded in a hostile dimension, Alchemistry, real periodic-table elements, break-into-atoms-and-recombine) or **Mechanical Mastery** (ProjectE/EMC buying resource chunks, processing into ingots, one "mechanical crystal" tier per mod, a tour of existing tech mods). Concretely: **no EMC/ProjectE, no Alchemistry/ChemLib, no real chemical elements, no per-mod crystal tiers, no buying resources.**

---

## 3. Constraints

- **Minecraft 1.21.1, NeoForge.**
- **Playtime: 40–60 hours solo**, completion of the questbook.
- **Built by AI** (the user is a software developer using AI-assisted development). The design must be precise enough for an AI to implement; all custom content via data/scripts, no custom Java mod.
- **Option B content level**: existing mods + custom items, fluids, blocks and machines/multiblocks via KubeJS and a custom-machine mod.
- Performance: skyblock-light; keep mod count modest (target ~80–120 mods incl. libraries).

---

## 4. Approaches considered

| Approach | Trade-off | Decision |
|---|---|---|
| **A. Create as backbone + custom machines** | Visual, satisfying to watch running (fits the ending). Create is common, so custom parts must carry originality. | **Picked, leaning toward C** |
| B. Classic powered-machine mods (Mekanism/Thermal style) | Precise, compact. Looks like every tech pack; encourages machine spam. Works against the pillars. | Rejected |
| C. Mostly custom machines, existing mods for utilities only | Most original; most work and balancing risk, every machine needs assets. | Merged into A |

**Chosen:** Create provides the visible, moving layer — kinetic power (SU), item/fluid logistics, mechanical processing (pressing, mixing, crushing, deploying), storage/logistics, and the look of the running factory. **All resource-making that defines the pack runs on custom World Forge machines and multiblocks**, consuming Create rotation where it makes sense. Existing-mod recipes are re-routed so their inputs come from the World Forge web.

---

## 5. Decided parts of the how

### 5.1 Core tech stack (to verify exact versions during planning)
- **NeoForge 1.21.1**
- **Create 6.x** — backbone (kinetics, logistics incl. Create 6 packaging/stock logistics, processing, visuals).
- **Custom Machinery** + **Custom Machinery Create** addon — custom single-block and structure-based machines, driven by SU, with recipe JSON/KubeJS, upgrades, and structure requirements. Primary choice.
- **Modular Machinery Reborn** (+ its Create addon) — fallback for large multiblocks only if Custom Machinery structures prove insufficient. Do not ship both unless needed.
- **KubeJS** (+ KubeJS Create) — custom items, fluids, blocks, recipes, world events, the ending sequence.
- **FTB Quests / FTB Library / FTB Teams** — questbook.
- **Skyblock Builder** — void world type and the custom starting station as the spawn structure.
- Early storage: **Sophisticated Storage** (+ Backpacks) and a cheap simple storage network (e.g. Tom's Simple Storage); later Create 6 logistics.
- QoL: EMI or JEI, Jade, and similar lightweight utilities.

### 5.2 Energy model
- **Primary energy is Create rotation (SU)** plus **heat** (Create blaze burner tiers / custom heat sources).
- Early power comes from a **Flux Turbine** (custom) that consumes Void Flux. Energy therefore **competes with materials** for the same input — a deliberate trade-off, not a free generator.
- No separate FE/RF power mod unless a specific need appears. If one is added, it must be produced from the web, never free.

### 5.3 Anti-spam rule
Custom machines grow by **upgrades and tiers in place** (Custom Machinery upgrades / recipe modifiers), not by building 30 copies. Bottlenecks deliberately rotate between stages (input supply, heat, byproduct disposal, logistics throughput, space at the void edge).

---

## 6. The resource system

### 6.1 Origin: Void Flux
The void is not empty — it holds raw potential. **Collectors** (custom machines) draw **Void Flux** (fluid) from the open void. Collector output scales with **exposure**: how many faces/blocks of open void surround it (station edge, overhangs, platforms built out into the void). This makes **factory layout a puzzle** from minute one and gives a reason to expand the station outward.

Flux is condensed into **Motes** (item) and **Inert Matter**, the base feedstock of everything.

**There is no cobblestone generator, no sieve, no hammer chain.** Vanilla materials (stone, metals, sand, clay, wood, etc.) all come out of the web below.

### 6.2 The four world lines
The Forge must build the four layers of a world. Each layer is a production line. Each line has a **main product** and **byproducts that are required inputs to other lines**. The materials are **fictional Forge substances**, not real chemistry.

| Line | Purpose | Key machines (custom unless noted) | Main products | Byproducts → where they go |
|---|---|---|---|---|
| **Crust** (solids) | ground, stone, minerals, metals | Strata Press, Lode Crusher (Create crushing), Smelting via Create/heat | Forged Stone, **Lodes** → vanilla metals and minerals | **Dross** → Life (substrate); **Residual Heat** → Flow (distillation) |
| **Flow** (fluids) | water, seas, magma | Fractional Tower (multiblock, scales with height), Pressure Vessel | Water, Magma (→ lava, obsidian) | **Brine** → Crust (flux for richer Lodes); **Vapor** → Air |
| **Air** (atmosphere) | sky, weather, breathable air | Atmospheric Condenser, Charge Collector | **Breath** (air essence) | **Cold Vapor** → Flow (coolant, required for tower efficiency); **Storm Charge** → advanced machines and Forge |
| **Life** (organics) | soil, plants, creatures | Cultivation Vat, Spore Culturer | Living Soil, plant life, Biomass, mob-equivalent materials (string, slime, bone, kelp, leather etc.) | **Biofuel** → heat for all lines; **Spore Acid** → Crust (leaching rare minerals from Lodes) |

**Merge products** (only possible by combining lines, examples for the builder to expand):
- *Fertile Strata* = Dross (Crust) + Water (Flow) + Breath (Air) → base of Living Soil.
- *Rich Lode leaching* = Lode (Crust) + Brine (Flow) + Spore Acid (Life) → gold, redstone, lapis, diamond-tier minerals.
- *Resonant Crystal* = Crust minerals + Storm Charge (Air) + Cold Vapor → advanced components and Forge parts.

Design rule: **every line from Stage II on needs at least one input from another line**, and **every byproduct has at least one consumer**. Byproducts that pile up unused are a design bug.

**Early seed versions (designer's call).** Every line exists from Stage 0–I in a **small, simple "seed" form** (hand-fed, single-block, low rate) that later stages **upgrade in place** into the full line. This way:
- each byproduct has a consumer from the moment it's produced (e.g. Dross feeds a seed-tier Cultivation Planter from Stage I; Vapor feeds a seed-tier Condenser in Stage II);
- early Life-type needs (kelp for belts, string, slime, leather, bone meal) and early heat (Biofuel) come from seed-Life, not from mob farms or free sources;
- the stage table in §7 marks when a line becomes **the stage's focus** (full machines, Forge demand), not when it first appears.
The starting farm and tree are **training sources**: they keep the player fed and provide a little wood, but their output is too slow for production, and the web replaces them as the real source by Stage I–II.

### 6.3 Exploration: World Fragments
Pocket dimensions (static datapack dimensions with pre-built structures), opened by a **Rift Anchor** machine that costs web resources to open.

Exploration must **change production**, never be a fetch quest. Each fragment:
1. contains a **resource or condition that can only be harvested continuously there**, so the player **builds an outpost** inside the fragment and automates it;
2. links back to the station via a **Rift Link** pair (custom machines moving items/fluids between dimensions; throughput is upgradeable and costs Flux per transfer, so it's a real trade-off);
3. tells part of the lore through environmental storytelling and the notes of the failed operator (which line stalled and why).

| Fragment | Unlocks around | Environment | What the outpost harvests | Lore: why this world failed |
|---|---|---|---|---|
| **The Drowned Shelf** | Stage II | sunken, high pressure | **Deep Brine** / pressure processing for heavy Flow fractions | its Flow line overflowed: no Air line to vent vapor |
| **The Ashen Field** | Stage III | endless electrical storms | **Storm Charge** at high rates (lightning rods / Charge Collectors) | it had energy but no Life: nothing to anchor it |
| **The Hollow Grove** | Stage IV | petrified forest, dormant seed vault | **Spore cultures** and Life templates | it built life on a weak Crust and collapsed |

Fragments are compact, hand-built, and lag-light.

---

## 7. Progression: Forge stages

The **Forge Core** sits dark at the center of the station. Each stage has a Forge requirement expressed **as a rate sustained for a period** (e.g. N items/min of A and M mB/min of B for X minutes), not as a one-time stockpile. Each stage needs **more of earlier products plus something new**. Completing a stage triggers a **visible change** to the world around the station (no gameplay-power reward).

| Stage | Hours (cumulative, approx.) | Focus | Forge requirement (shape) | Visible change on completion |
|---|---|---|---|---|
| **0 — Wake** | 0–3 | restore station power, hand-cranked Collector (short tutorial), first Create kit | none (tutorial) | station lights come on |
| **I — Crust** | 3–12 | Collectors automated, Strata Press, metals, early storage network | sustained Forged Stone + Lodes | a ring of bare rock forms in the void around the station |
| **II — Flow** | 12–22 | Fractional Tower, water/magma, first fragment (Drowned Shelf) | Crust products at higher rate + Water + Magma | seas fill the rock basins |
| **III — Air** | 22–32 | Atmospheric Condenser, Air↔Flow coupling, second fragment (Ashen Field) | all prior + Breath + Storm Charge | the sky opens: eternal dusk ends, day/night cycle and weather begin |
| **IV — Life** | 32–45 | Cultivation, leaching, Resonant Crystals, third fragment (Hollow Grove) | all prior + Living Soil + Biomass | grass, moss and trees spread over the rock |
| **V — Genesis** | 45–60 | scale everything, integrate fragment outposts | **every line simultaneously at high rate for a sustained run** | **the world forms around the station** (see 8) |

Starting atmosphere: **eternal dusk** (daylight cycle frozen, no weather) until Stage III — a strong, cheap visual hook that progression literally changes.

Visual changes add **building space and beauty, not resources**: generated rock/terrain is decorative (custom blocks with no useful drops, or drops that are worthless), so rewards never shortcut the web.

**Terrain vs. the player's factory (designer's call):**
- Stage terrain and Genesis terrain are placed **only into empty air**, never replacing player blocks, and **below the station's build plane** (a lower Y band), starting beyond a **reserved build radius** around the station.
- Generated terrain blocks are tagged and **do not count against Collector exposure**, so finishing a stage never reduces Flux output.
- The reserved radius and the Y band are fixed, documented in the questbook, so the player knows where they can build freely.

**Multiplayer (designer's call):** friends play together on **one shared station** (one FTB team, one Forge). World-wide state (sky, daylight, weather, fragments) is shared, which is correct for a single station. Multiple competing islands on one server are not supported.

### 7.1 Pain point → answer map
| Pain point | Answer in this design |
|---|---|
| chests become a mess, inventory tools expensive | cheap sorted storage + simple network in Stage 0–I; Create logistics later |
| AFK cobblegen, sieving, crushing chains | do not exist; Void Flux → Motes → Inert Matter instead |
| 2,000 manual crucible crafts | manual steps are ≤1–2 h tutorial, then automated; per-recipe quantities stay small, demand comes as *rates* |
| too little exploration / fetch quests | fragments with outposts that feed the web and lore that explains the finale |
| spamming machines | upgrades in place, rotating bottlenecks, multiple routes per material with trade-offs |
| singularities / creative rewards | none; the ending is a sustained-throughput test and a visible world |

---

## 8. The ending: Genesis

- **Requirement:** the Forge Core receives every line's products **at once, at fixed rates, for a sustained run** (target ≈ 20 real minutes of uninterrupted supply). If any input stalls, progress decays. You can't stockpile your way through it: only a genuinely autonomous factory finishes.
- **Implementation intent:** a persistent world-state flag (Genesis reached, current growth ring), plus a Custom Machinery recipe (or KubeJS-driven state machine) with per-tick inputs and long duration, where errors/pauses roll progress back.
- **Sequence on completion:** music cue, the Core ignites, then terrain is placed **progressively outward** in rings around the station over a minute or so (pre-built structure templates placed over ticks via KubeJS), sky and lighting shift, ambient life appears. Final quest: *"Look around."*
- **After the end — upkeep and growth (user's choice):**
  - The Forge Core becomes a **permanent consumer**: it keeps drawing every line at a steady **upkeep rate**, so the factory keeps running and moving forever. Nothing backs up.
  - **Surplus beyond upkeep makes the world keep growing** outward in new rings, slowly. This gives expansion a quiet, purely visual purpose.
  - **If supply stalls, nothing reverts or is lost.** The Core dims and ambient effects (particles, ambient life, growth) pause until supply resumes. No punishment.
  - The player keeps playing, expanding and upgrading if they want. Nothing pushes them.
- **No reward item.**

---

## 9. Starting station

- **Compact, high-tech, mostly powered down.** Sleek but small; clear room to expand outward into the void.
- **Working at start:** a hydroponic farm (wheat, carrots, potatoes), a planter with a tree (wood source), a slow condensation tap (water), a crafting area, a few sorted storage units, the operator terminal (questbook), and one slow **Collector** already producing Flux at the station edge.
- **Visible future goals:** empty, unpowered **module bays** labeled for each line (Crust, Flow, Air, Life) and the dark **Forge Core** in the center, so the player sees from minute one what they're building toward.
- **Opening hours:** hand-crank → Create kinetics → automated Collectors → first Strata Press within ~3 hours.

---

## 10. Balance principles

- Recipes use **small integer ratios** (e.g. 3:2, 4:1) so production planning is a puzzle, not a spreadsheet of primes.
- **Per-craft quantities stay small**; scale is demanded through **Forge rates** and machine inputs, not huge one-time crafts.
- **Every material has ≥2 production routes** from Stage II on, with different trade-offs (speed vs. byproducts vs. Flux cost).
- Each stage introduces **one new core mechanic** and **one new interlock** with earlier lines.
- Every quest reward is useful but modest; no reward skips a production step.
- Target pacing: one meaningful unlock roughly every 30–60 minutes of play.

---

## 11. What's left to the builder

- Exact numbers: ratios, rates, durations, Forge stage targets, upgrade multipliers — tuned to 40–60 h solo.
- Full item/fluid/machine list and names beyond those listed; textures and models (KubeJS assets).
- **Source audit:** every item required by included mods (Create belts need kelp, slime for sticky pistons, etc.) must have a route through the web. No vanilla resource may be missing or come from a generator.
- Final mod list and versions; confirm Custom Machinery covers multiblock needs before considering MMR.
- Questbook structure and text; lore notes for fragments.
- Station and fragment builds; terrain templates for stage visuals and Genesis.
- Ponder scenes or guidebook entries for custom machines (nice to have).
