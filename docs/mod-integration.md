# How the support mods fit World Forge

The pack grew from 17 to 95 mods (`docs/mods.md`). The rule for every mod: **it makes nothing from nothing**. Every item it
needs comes out of the World Forge lines, and it opens at the stage whose material it needs. Recipes:
`slice-01/pack/kubejs/server_scripts/wf_mods_recipes.js`; hidden items: `client_scripts/wf_mods_hidden.js`; quests:
the **Station Systems** chapter (`slice-01/tools/quests_mods.py`).

Stage materials used as gates: **I** Forged Stone, Inert Matter, iron, copper - **II** zinc, brass, gold, redstone,
quartz, Breath - **III** Storm Charge, Cold Vapor - **IV** Resonant Crystal, diamond, Living Soil.

## New base-material routes (the void had none of these)
All are one-step merges in Create mixers/compactors from web products. None crushes anything, none is renewable from a
block generator.

| Material | Route | Stage |
|---|---|---|
| Dyes | 1 Biomass + additive: Dross -> black, Inert Matter -> white, sand -> brown, (2 Biomass + water) -> green, redstone -> red, gold nugget -> yellow; lapis is blue | I-II |
| Other woods | 2 oak logs + dye + 100 mB water (spruce, birch, jungle, acacia, dark oak, mangrove, cherry); Spore Acid for crimson/warped; bamboo from sugar cane + green dye | I-II |
| Stone variants | Forged Stone + a mineral trace (iron/copper/zinc/gold nugget -> crimsite/veridium/asurine/ochrum, sand -> tuff, brine -> dripstone, bone meal -> calcite, lava -> scoria/netherrack, lava + Cold Vapor -> basalt, Void Motes + Breath -> end stone); 2 Forged Stone + Dross -> cobbled deepslate; stonecutter Forged Stone -> stone/cobble | I-III |
| Gravel, flint | 2 sand + 1 Dross compacted -> 2 gravel; 3 gravel -> 1 flint | II |
| Coal | 2 charcoal + 1 Dross compacted | I |
| Feathers, ink | 2 string + 1 Biomass -> 2 feathers; black dye + water -> ink sac | I |
| Honeycomb (wax) | 2 sugar + 1 Biomass + water, heated | II |
| Amethyst | 2 quartz + 1 lapis + 100 mB Breath | II |
| Ice, snow | water + Cold Vapor | III |
| Ender pearl ("Void Pearl") | 4 Void Motes + 1 Storm Charge + 250 mB Breath, heated | III |
| Blaze powder / rod | 2 Biofuel + 1 Storm Charge, heated; 4 powder -> 1 rod | III |

## Per mod
| Mod | Tailoring |
|---|---|
| Create | The kinetic backbone from minute one. Every core part (press, basin, casings, pipes, tank, whisk, propeller, drill, saw, chute, funnels) has a Stage 0 recipe from Void Motes, Inert Matter and logs; iron/copper recipes stay for later. Crushing wheels have a 3x3 recipe (Forged Stone). Stronger by config (`config/create-server.toml`): hand crank 32 SU/RPM and hunger-free, core machines draw half the stress. No water wheels, windmills or steam engines: the Flux Turbine (2048 SU) is the real source. See slice-01/DESIGN.md s8. |
| Applied Energistics 2 (+ Wireless Terminals, Advanced Peripherals) | Stage III-IV. Certus = 2 quartz + Storm Charge + 250 mB Cold Vapor (Air x Crust). Sky Stone = Forged Stone + Void Motes + Storm Charge. The four presses are crafted (iron blocks + Storm Charges + certus / gold block / quartz block / Resonant Crystal). ME Controller needs a Resonant Crystal (Stage IV). **Removed:** Matter Condenser, singularities, Quantum Ring/Link, quantum bridge card, budding certus + growth accelerator, meteorite compass, mysterious cubes. FE comes only from Crafts & Additions. |
| Create Crafts & Additions | The only FE source, converted from SU (so it competes with everything else for Flux). Alternator and Electric Motor rebuilt to need a Storm Charge (Stage III). Its Biomass/pellets removed (World Forge Biomass/Biofuel is the heat route). |
| Create Jetpack | Stage III: rebuilt around two Condenser Fins (flight is the Air line's gift); elytra not needed; netherite jetpack has no route. |
| Create Aeronautics / Simulated | Levitite needs end stone powder, so flying contraptions open at Stage III. Blend sets in the world as the mod intends (pour, light it), or in a heated press: 1000 mB blend gives 1 Levitite (superheated gives Pearlescent Levitite). Portable engines burn fuel (Biofuel), never free. |
| Sophisticated Backpacks / Storage | First backpack from string + Inert Matter (Stage I, leather is Stage II). Netherite/nether-star tiers use Resonant Crystal (Stage IV). |
| Functional Storage | Drawers Stage I; Storage Controller has a Flux Coil instead of a quartz block; config tool uses lapis. |
| Tom's Simple Storage | Unchanged Stage I network (already re-reciped); wireless terminal opens with Void Pearls (III). |
| CC: Tweaked / Advanced Peripherals | Computers at Stage II (redstone, glass) to monitor Forge rates; wireless with Void Pearls; ME Bridge at IV for dashboards. Chunk Controller removed (chunk loading stays with Rift Links). |
| Decoration (Copycats+, Design n' Decor, Macaw's x6, FramedBlocks, Chipped, Interiors, Bits 'n' Bobs, Encased) | No changes needed: they take wood, stone, dyes and metals, which now all come from the web. They exist for the ending: a factory worth watching. |
| Station add-ons (Create Deco, Escalated, Hypertubes, Prismatic Shine) | Added 2026-12-10 for the station rebuild. Create Deco is stage 0 decor (the station's hull, catwalks, cage lamps and quarters are built from it; andesite pieces need pressed alloy sheets). Escalated walkways are Stage I (chain + iron plates); Hypertubes are Stage II (brass plates, glass panes, precision mechanism for the accelerator). Prismatic Shine glass casings are Stage II glass + alloy/copper/brass; illumination casings take a Void Mote instead of prismarine. Create: Power Loader was left out: chunk loading stays with Rift Links. |
| Carry On | Can't pick up Custom Machinery blocks (tag `c:relocation_not_supported`, also stops contraptions moving them). |
| Create Connected, Factory Logistics | Kinetic/logistics helpers; inputs already come from the web. Creative vessel hidden. Crank wheels match the hand crank (32 SU/RPM, no hunger). |
| QoL / performance / client (JEI, Jade, AppleSkin, Mouse Tweaks, IPN, Sodium, Iris, Distant Horizons, Ambient Sounds...) | No recipes. Distant Horizons + Ambient Sounds + Particle Rain are for the ending and the Stage III sky. |

## Hidden in JEI
Removed off-limits items, creative/debug items (creative motor/crate/tank/cells/energy, debug tools, infinity upgrades,
creative vending, command computer, Custom Machinery creator tools).

## Verified (headless, 2026-12-09, all 95 mods)
- Server boots, 0 KubeJS errors. `tools/check_mods.py` (FML launch checks incl. jar-in-jar and "incompatible" declarations) passes on the client and server sets; Sodium family pinned to 0.8.13 because 0.8.14+ declares the Veil bundled in Create Aeronautics incompatible.
- Reachability audit (recipe dump from the running server): every quest item and every functional item of the
  gameplay mods is reachable from the station's renewable sources. What stays unreachable is decorative vanilla
  (nether wart, prismarine, shulker shells, netherite gear...), creative items and removed off-limits items.
- Regression: Stage II machines give their expected outputs; Forge Stage II -> III -> IV -> Genesis completes, upkeep grows the world (r=192).
