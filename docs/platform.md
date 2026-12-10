# Expandable station platform

Marco (2026-12-10): "make the platform expandable, use Opolis mod or something like that".

**Why no mod.** There is no "Opolis" mod for NeoForge 1.21.1: Opolis (Opolis Inc, Opolis Plus) is a family of
packs by benbenlaw, and its helper mods (opolis-compat, Opolis Utilities) are tied to those packs' own
resource systems (strainers, generators) that World Forge rules out. Generic builder mods (Building Gadgets 2,
Construction Wand) are not on NeoForge 1.21.1 or hand out blocks too freely. So the expansion is built in KubeJS.

## Pieces

| Thing | Recipe | Notes |
|---|---|---|
| Station Plating (existing block) | 4 Forged Stone (2x2) -> 4, or Mechanical Press: 1 Forged Stone -> 2 | the deck. Automating it doubles the yield |
| Void Grating | 4 Plating around 1 Flux Coil -> 4; 1 Grating -> 1 Plating | walkable, tagged `worldforge:void_transparent`, so Collector exposure and Vanes see open void |
| Deck Layer (tool) | Andesite Alloy, Forged Stone, Andesite Alloy / Flux Coil / stick | no durability: the cost is the deck itself |

## Deck Layer

- Right-click the **side** of a block at the deck edge: lays a pier 3 wide, up to 8 blocks out, at that block's
  height. Each lane stops at the first block in its way.
- **Sneak**: a 5x5 pad next to that face, filling only empty cells.
- Right-click the **top** of an edge block: same, in the direction the player looks.
- Takes Station Plating from the inventory, or Void Grating when Grating is in the off-hand. Lays what it can and
  says how many more were needed. Creative players place for free.
- Code: `slice-01/pack/kubejs/server_scripts/worldforge_platform.js`; items: `startup_scripts/worldforge_platform.js`.
- Quest flag `wf_q_deck` (first deck laid); quests "Room to Grow" (after Forged Stone) and "Walkways Over Nothing"
  (after Collector Vanes) in the Crust chapter.

## Balance

One plating = one Forged Stone by hand (about 270 mB of Flux), half that with a press. A 16x16 extension is
256 plating, about 34 B of Flux pressed: a few minutes of Stage I output, so growth is a real choice against the
Forge's demand but never a grind. Solid deck lowers Collector exposure, so the efficient layout is thin
Grating piers out to Collector pads, which is what the "Edge of Nothing" quest already teaches.
