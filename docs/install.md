# Installing World Forge

## Mod list
95 mods for Minecraft 1.21.1, NeoForge 21.1.268: see **[docs/mods.md](mods.md)** (each mod's version, side, the stage
where it comes in, and its role in the design). The list lives in `pack/mods.json`; exact versions and hashes in
`pack/mods.lock.json`. The four FTB jars are not on Modrinth: put them in `pack/local-mods/` before building
(they are not committed).

How the added mods are tailored to the design: [docs/mod-integration.md](mod-integration.md).

## Change the mod list
1. Edit `pack/mods.json` (slug, side, stage, role; `"version"` pins a tested build).
2. `python tools/resolve_mods.py` (needs api.modrinth.com): resolves the newest NeoForge 1.21.1 release of each mod
   plus every required dependency into `pack/mods.lock.json`. It exits with an error list if a slug is missing, a
   dependency can't be met, two mods are incompatible or a client-only mod is listed for the server.
3. `python tools/mods_table.py` regenerates `docs/mods.md`.

## Build a playable pack
`python tools/build_instance.py <out-folder>` (needs the Modrinth CDN):
- `<out>/World-Forge-0.11.0.mrpack`: import in **Prism Launcher** (Add Instance > Import) or the **Modrinth App**.
- `<out>/World-Forge-0.11.0-curseforge.zip`: **CurseForge app** > Create Custom Profile > Import (all jars inside).
- `<out>/instance/`: a ready `.minecraft` folder (mods, config, kubejs) for any launcher with NeoForge 21.1.268.
- `<out>/server/`: server mods + config + kubejs for a dedicated server.

## New world
Create a world with the world type **Skyblock** (Skyblock Builder). The station spawns with you; open the quest book (the
operator terminal, or the FTB Quests key) and start at "Operator, Wake Up". Give Minecraft at least 8 GB of memory
(6 GB minimum) with the full mod list.
