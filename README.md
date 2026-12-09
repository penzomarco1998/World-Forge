# World Forge

Minecraft 1.21.1 NeoForge tech skyblock modpack (Create 6, Custom Machinery, KubeJS, FTB Quests, Skyblock Builder).
Build a world out of nothing: five Forge stages (Crust, Flow, Air, Life, Genesis), three World Fragments, and an ending
where the finished factory keeps running while a world grows around the station.

- `docs/2026-12-09-world-forge-design.md`: the design doc (pillars, lines, stages, ending).
- `slice-01/DESIGN.md`: the starting station, Stage 0 (Wake) and Stage I (Crust).
- `docs/stages-2-5.md`: Stages II to V, the fragments, Rift Links and the ending.
- `slice-01/pack/`: the instance overrides for the whole pack (`config/`, `kubejs/`). Despite the folder name it now holds every stage.
- `slice-01/tools/`: generators (machines JSON, quest chapters, station NBT). Edit these, not their outputs.
- `tools/balance.py`: Flux budget per Forge stage (each stage should need ~70-80% of the Flux supply).
- `tools/headless/`: the headless server test kit and its results, plus the recipe reachability audit.
- `docs/install.md`: how to build a playable instance. `docs/mods.md`: the 95-mod list. `docs/mod-integration.md`: how each mod is tailored to the design.
