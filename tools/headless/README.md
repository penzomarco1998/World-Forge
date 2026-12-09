# Headless test kit (not part of the pack)

How Stages II–V were tested on 2026-12-09, on a dedicated NeoForge 21.1.268 server with the slice-01 mod set
(Create 6.0.10, Custom Machinery 0.10.79, CM Create 1.2.7, KubeJS 2101.7.2-build.381, FTB Quests 2101.1.41, ...).

- `start.sh` / `sync.sh`: start the server, copy the repo pack into it (`sync.sh fresh` also deletes the world). `rcon.py` sends commands (rcon enabled, password `wf`).
- `test_helpers.js` + `test_stages.js` go in the test server's `kubejs/server_scripts/` only. Never ship them.
- Commands (`/wt2 <name>`): `setup`, `tower`, `machines`, `air`, `turbine`, `vat`, `cobble`, `forge` (feeds the Core every cycle; use `/tick sprint 70000` to run Stage II to Genesis), `stage`, `core`, `frag`, `genesis`. Results are `[WT]` lines in `logs/latest.log`.
- Reachability audit: `/wtdump` writes every non-Custom-Machinery recipe to the log, then
  `python3 reachability.py logs/latest.log reach_sources.txt reach_targets.txt` lists every target item that no recipe chain reaches from the
  renewable sources (station machines + Custom Machinery outputs + crafted-mob drops). Starter-kit items are deliberately not sources.

## Results (2026-12-09)
| Check | Result |
|---|---|
| Pack loads | 0 KubeJS errors, 133 recipes added, 27 machines parsed, 5 chapters / 71 quests |
| Fractional Tower | 4 sections: 250/100/100/100 mB per 5 s; with Cold Vapor x1.5; no sections -> error text |
| Lode Smelter, Leaching Vat (gold route), Spore Culturer, Vapor Condenser, Charge Former (stamped Flow Charges) | outputs as specified |
| Atmospheric Condenser | 2 Fins = x2; roofed -> "Must see the sky" |
| Turbine | 0 stators 25 mB/s at 64 RPM; 3 stators 45 mB/s at 256 RPM |
| Resonance Chamber, Cultivation Vat | 1 crystal / 200 t at 128 RPM; 2 Living Soil per cycle |
| Specimen Vat | stage-gated template error; cow spawned with tags; second cycle waits ("still alive") |
| Forge | fed every cycle: Stage II (24) -> III (30) -> IV (30) -> Genesis (40) completed in order, each visual ran, upkeep grew the world 160 -> 192 |
| Genesis terrain | generator queue: <=15 ms per tick budget, MSPT stayed ~3 ms (P99 ~50 ms on chunk loads) |
| Fragment | Rift Anchor opened the Drowned Shelf, outpost site built; Deep Brine Well on a vent made Deep Brine |
| Rift Links | items + fluid sent from the Shelf arrived at the station; 50 mB Flux paid per transfer |
| No cobblegen | flowing lava meeting water -> Barren Rock (no drops) |
| Reachability | every target item reachable except the removed free-power blocks and the creative motor |

Not testable headless (needs a real client): GUIs and slot layout, quest book screens, Rift Anchor sneak-use travel (the lookup half is tested), lore messages, how the terrain looks, sounds/particles.
