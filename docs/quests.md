# Quest book

The FTB Quests book is generated, never hand-edited. Source: `slice-01/tools/`:

| File | Chapters |
|---|---|
| `build_quests.py` | helpers, writer, checks; run this |
| `quests_early.py` | Stage 0: Wake, Stage I: Crust |
| `quests_late.py` | Stage II: Flow, III: Air, IV: Life, V: Genesis |
| `quests_mods.py` | Station Systems (support mods, Create 6 logistics) |

```
cd slice-01/tools
python3 build_quests.py ../pack --items items.txt --reachable reachable.txt
```
`items.txt` is the `/wfitems` registry dump and `reachable.txt` the output of `mods-100/reach_all.py` (both optional).
Output: `pack/config/ftbquests/quests/{data.snbt, chapters/*.snbt, lang/en_us.snbt}`. All text lives in the lang file,
in the format FTB Quests 2101 writes itself.

## Writing and reward rules (rewrite 2026-12-10)
- Every description opens with **Goal:** (exactly what the tasks check), then **Why:** (what it unlocks or why the
  line needs it), then how. Stage intros carry an old operator's log line (lore of the earlier Forges).
- Tasks track the real step. Run-it steps use quest flags (below), not checkmarks. Checkmarks are only for
  stage intros, the manual and optional quests.
- Every quest pays XP (10 / 20 / 30 / 40 / 50 / 60 per quest by stage, 4x on stage intros, more on the
  Forge stages). Every non-lore quest also pays an item: parts or tools for the *next* step (shafts after the
  first Motes, pipes and a pump after the Turbine, gauges after the Stator, vaults after Forge I).
- Each Forge stage, Stage 0's Strata Press and the first Turbine show a station-log title card (command reward).
- Never a reward (the build aborts): anything a Forge cycle counts (Forged Stone, Lodes, Charges, Biomass, Soil,
  Crystals, ingots of the stage metals), stage gates (Tuners, Stators, Vanes, Fins, Sections, Rift gate keys,
  Charge Mold), any producer machine, infinite-source items, anything "creative"; and no stack over 32.

## Rules the generator enforces
- Quest ids are hashes of the quest key, with the top bit cleared. FTB Quests reads ids with `Long.parseLong(hex)`:
  an id of `8000000000000000` or more is read as 0 and replaced by a random id on every load. Keep a quest's key
  when you edit it, or players lose that quest's progress.
- Stage tasks are type `gamestage` (not `stage`, which loads as a dead "Unknown type" task).
- Machine tasks match the `custommachinery:machine` component (`match_components: fuzzy`), otherwise any machine counts.
- No fluid tasks: FTB fluid tasks only fill through a Task Screen block. A filled bucket stands in for the fluid.
- One root quest; every other quest reachable from it; no cycles; no overlapping positions; every item exists and is craftable.
- Book progression is `flexible`: a task counts even when the player got there before the book did.

## Quest flags (run-it quests)
Some quests wait for something to happen, not for an item. Scripts grant a station-wide stage the first time it happens
(`wfQuestFlag` in `worldforge_world.js`, persisted like the Forge stages):

| Stage | Granted when |
|---|---|
| `wf_turbine_online` | any Flux Turbine runs |
| `wf_q_hands_free` | a Flux Condenser finishes a cycle with no player within 12 blocks |
| `wf_q_vanes` | a Collector counts at least one Vane |
| `wf_q_forge_1` ... `wf_q_forge_5` | the first Forge cycle of that stage finishes |
| `wf_stage_1` ... `wf_stage_5`, `wf_genesis` | a Forge stage is sustained / Genesis |
| `wf_q_cooled` | a Fractional Tower runs with Cold Vapor coolant |
| `wf_q_rift` | a Rift Link receiver delivers something |
| `wf_q_specimen` | a Specimen Vat grows a creature |
| `wf_frag_shelf/field/grove` | a fragment is opened |
| `wf_q_grown` | the world grows a ring after Genesis (upkeep) |
| `wf_q_deck` | the Deck Layer lays deck |
| `wf_q_logs_shelf/field/grove` | a player has read all three Operator Terminals in that fragment's ruin |

Fragment entry quests use FTB's `dimension` task. "What Still Runs" observes `worldforge:formed_void_collector`
(any formed piece of a Collector).

## In-game test (2026-12-09)
`tools/headless/quests/`: a separate test server (port 25570) and client built from a worktree, `/wfq` prints every
quest's state, `q.py` sends console commands and prints what changed, `/wfqcycle <stage> <n>` runs the Forge cycle
bookkeeping. Walked with a real client: all 118 quests completed in order (items given, machines run for the
coolant, Specimen, Rift Link and first-cycle flags, fragments entered by teleport, stages sustained), wrong machines
do not complete machine tasks, the client received all 368 text entries.
