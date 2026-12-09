# Installing World Forge

## Mod list (the exact jars the headless tests ran on, 2026-12-09)
Minecraft 1.21.1, NeoForge 21.1.268.

| Jar | Role |
|---|---|
| `CustomMachinery-neoforge-1.21.1-0.10.79.jar` | |
| `CustomMachineryCreate-1.21.1-1.2.7.jar` | |
| `Jade-1.21.1-NeoForge-15.11.0.jar` | |
| `LibX-1.21.1-6.0.15.jar` | |
| `SkyblockBuilder-21.1.39.jar` | |
| `architectury-13.0.12-neoforge.jar` | |
| `create-1.21.1-6.0.10.jar` | |
| `ftb-library-neoforge-2101.1.41.jar` | |
| `ftb-quests-neoforge-2101.1.41.jar` | |
| `ftb-teams-neoforge-2101.1.12.jar` | |
| `ftb-xmod-compat-neoforge-21.1.15.jar` | |
| `kubejs-neoforge-2101.7.2-build.381.jar` | |
| `rhino-2101.2.7-build.85.jar` | |
| `sophisticatedcore-1.21.1-1.5.49.2524.jar` | |
| `sophisticatedstorage-1.21.1-1.6.27.2261.jar` | |
| `toms_storage-1.21-2.4.2.jar` | |
| JEI (newest NeoForge 1.21.1 release, client only) | recipe viewer: every custom recipe shows up in it |

Roles: Create = kinetics, logistics and processing; Custom Machinery (+ Create addon) = every World Forge machine; KubeJS + Rhino = items, fluids, recipes, world logic; FTB Library/Teams/Quests (+ XMod Compat) = the quest book; Skyblock Builder (+ LibX) = the void world and the starting station; Sophisticated Storage/Core + Tom's Simple Storage = early storage; Jade = machine status and error text at a glance; Architectury = library.

## Build a playable instance
`tools/build_instance.py <tested-server-folder> <out-folder>` (Python 3, needs internet to api.modrinth.com):
- `<out>/World-Forge-0.9.0.mrpack`: import it in **Prism Launcher** (Add Instance > Import) or the **Modrinth App**.
- `<out>/instance/`: a ready `.minecraft` folder (mods, config, kubejs) for any launcher with NeoForge 21.1.268.
- `<out>/server/`: config + kubejs overrides for a dedicated server.

## New world
Create a world with the world type **Skyblock** (Skyblock Builder). The station spawns with you; open the quest book (the
operator terminal, or the FTB Quests key) and start at "Operator, Wake Up". Give Minecraft at least 6 GB of memory.
