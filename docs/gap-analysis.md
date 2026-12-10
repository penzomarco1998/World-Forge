# World Forge: design vs. built (gap analysis, 2026-12-10)

Checked: the approved design doc (`docs/2026-12-09-world-forge-design.md`) and the decisions taken since (project notes),
against `main` at pack 0.14.0 (PR 17). Later decisions win over the doc: crank-only free power (4x, no hunger),
one Lode per metal, natural mob spawning off with crafted specimens, only producers + Forge Core are multiblocks,
expandable deck, starter chest is only a help, ~100 mods.

## Already built (matches the design)
| Design | Where |
|---|---|
| Void Flux from exposure, Collectors, Vanes, Tuners Mk II-IV, stage caps, spacing | `worldforge_logic.js`, `worldforge_stages.js` |
| Flux Turbine as the only real SU source (crank only otherwise), Stators in place | recipes + `config/create-server.toml` |
| Four lines with byproduct interlocks, every byproduct consumed (`docs/stages-2-5.md` s6) | `worldforge_recipes*.js` |
| Forge stages 0-V as sustained rates with decay (Stage I 10 min, Genesis 20 min), fresh Charges vs stockpiles | `worldforge_stages.js`, `forge/cycle_stage1.mcfunction` |
| Visible change per stage: rock ring, seas, sky opens (eternal dusk until III), moss + trees, Genesis | `worldforge_world*.js` |
| Terrain only into air, below the deck, outside the reserved radius, no drops, ignored by Collector exposure | `wfwPlace`, `deco()` blocks |
| Three fragments, Rift Anchor, Rift Links paying Flux, fragment-only harvests (Deep Brine, Storm rate, Spores) | `worldforge_world_late.js` |
| Genesis: music, title, rings growing outward, animals, upkeep forever, stall only dims, no reward item | `wfGenesis`, `wf_upkeep_end` |
| Strong starting station: module bays, dark Core, quarters, farms, tap, planter, labelled pads | `build_station.py` (v2) |
| Cheap early storage, Create logistics, QoL, 78 listed mods (~95 jars with libraries) | `pack/mods.json` |
| Questbook guiding every step (125 quests), GUIs, hand-drawn textures, formed multiblocks | earlier PRs |
| No cobblegen/sieve/crushing chain/singularity/creative/EMC/chemistry | removals + Barren Rock |

## Gaps found
| # | Design rule | What was missing | Fix in this PR |
|---|---|---|---|
| 1 | s10: every material has >= 2 routes from Stage II on, with trade-offs | Forged Stone, all three Lodes, Magma, Living Soil and Resonant Crystal had one route | Second routes (Stage III+), each pulling another line's byproduct or an outpost's harvest (table below) |
| 2 | s6.3: fragments tell their story through **environmental storytelling and the failed operator's notes** | A rock disc with the resource spots; lore was 5 chat lines on arrival; station numbers disagreed with the quest book (Forge 31/58/77 vs Station 7/9/11) | A ruin of the failed station in each fragment (what stalled is what you see), three **Operator Terminals** per fragment holding the logs, optional "read the logs" quests; numbers unified |
| 3 | s1, s8: the prize is **watching** the factory run | Machines only swapped to a lit front while running; nothing to see or hear per cycle | Every machine shows its cycle: themed particles (void wisps at Collectors, steam from the Tower top, sparks at the Charge Collector, spores, splashes...) and a few quiet sounds; Forge Core pulse each cycle |
| 4 | s8: the formed world should feel alive | One stamped tree shape; 12 animals once | Bushes, short and tall trees; more animals at Genesis and a few in every new growth ring |

### Second routes
| Material | Main route | Second route (trade-off) |
|---|---|---|
| Forged Stone | Strata Press, 4 Inert Matter -> 3 (+ Dross) | Press over Basin: 250 mB Magma + 100 mB Cold Vapor -> 2 (no Inert, no Dross; costs Flow + Air) |
| Ferrous Lode | Strata Press + 2 Inert + 100 Flux | 2 Forged Stone + 1 Cinder + 100 mB Residual Heat (Ashen Field outpost + Smelter heat) |
| Cupric Lode | Strata Press + 1 Inert + 250 Water | 2 Forged Stone + 100 mB Deep Brine (Drowned Shelf outpost) |
| Pale Lode | Strata Press + 1 Inert + 100 Brine | 2 Forged Stone + 1 Dross + 100 mB Spore Acid (Life acid) |
| Magma | Fractional Tower sections 4-5 | Superheated Basin: 2 Forged Stone + 1 Dross -> 250 mB (blaze cake = Storm Charge) |
| Living Soil | Cultivation Vat with a Grove Spore -> 2 | Without a Spore: 4 Biomass, double Breath + Acid -> 1 |
| Resonant Crystal | quartz + 2 redstone | quartz + 2 lapis (Deep Brine leach) |
| Water, Breath, Biomass, Storm Charge | already two routes each | - |

## Checked and not a gap: machines already grow in place
`tools/balance.py` reported Stage V needing ~14 Flux Condensers and ~9 Strata Presses, which looked like the machine
spam the design forbids (s5.3). It counted machines at their minimum RPM. Custom Machinery Create's `scaling: true`
(read from the CM Create 1.2.7 jar on 2026-12-10) sets recipe speed to network RPM / required RPM every tick, uncapped,
and Create stress grows with RPM, so the Turbines (Flux) pay for the speed. With the RPM a player has at each stage
(128 at Stage I-II, 256 with three Stators from Stage III), no machine type needs more than ~2-4 copies running.
`balance.py` now prints both and fails if any type needs more than 4. The Stage V Storm Charge supply is the Ashen Field
outpost (6 s per Charge), not 15 station Collectors.

## Left as is (checked, no change needed)
- Mod count 78 listed (about 95 jars with libraries) is inside the doc's 80-120 incl. libraries.
- Ponder scenes for custom machines (doc: nice to have): the quest book carries the how-to text and JEI shows each
  multiblock; not added.
- Genesis terrain stays below the deck and outside the reserved radius (doc rule), so no tall mountains.
