// World Forge — Stages II to V registry (KubeJS 2101, MC 1.21.1 NeoForge).
// Spec: docs/stages-2-5.md. Placeholder art = tinted vanilla textures (no asset work needed to play).

StartupEvents.registry('item', event => {
  const item = (id, name, tex, tint) => {
    const b = event.create('worldforge:' + id).displayName(name).texture(tex)
    if (tint) b.color(0, tint)
    return b
  }
  const worn = (id, name, tex, tint, uses) => event.create('worldforge:' + id).displayName(name)
    .texture(tex).color(0, tint).maxDamage(uses).unstackable()

  // ---------------------------------------------------------------- Stage II: Flow
  item('pale_lode', 'Pale Lode', 'minecraft:item/raw_gold', 0xC8CCB8)
  item('flux_ember', 'Flux Ember', 'minecraft:item/blaze_powder', 0xB05CFF)
  worn('culture_slide_ligneous', 'Culture Slide: Ligneous', 'minecraft:item/paper', 0x8A6A3A, 64)
  worn('culture_slide_saccharine', 'Culture Slide: Saccharine', 'minecraft:item/paper', 0x9AD27A, 64)
  worn('culture_slide_hide', 'Culture Slide: Hide', 'minecraft:item/paper', 0xA0603A, 64)
  // Specimen Templates (Specimen Vat): reusable, wear out. Stage II kinds, then Stage IV kinds.
  worn('specimen_arachnid', 'Specimen Template: Arachnid', 'minecraft:item/spider_eye', 0xFFFFFF, 16)
  worn('specimen_bovine', 'Specimen Template: Bovine', 'minecraft:item/leather', 0xFFFFFF, 16)
  worn('specimen_gelatinous', 'Specimen Template: Gelatinous', 'minecraft:item/slime_ball', 0xFFFFFF, 16)
  worn('specimen_osseous', 'Specimen Template: Osseous', 'minecraft:item/bone', 0xFFFFFF, 16)
  worn('specimen_volatile', 'Specimen Template: Volatile', 'minecraft:item/gunpowder', 0xFFFFFF, 16)
  worn('specimen_rotting', 'Specimen Template: Rotting', 'minecraft:item/rotten_flesh', 0xFFFFFF, 16)
  // Rift keys: one attuned key per fragment (Rift Anchor), plain keys name a Rift Link channel.
  item('rift_key', 'Rift Key', 'minecraft:item/trial_key', 0x8A5CFF)
  item('rift_key_shelf', 'Attuned Rift Key: Drowned Shelf', 'minecraft:item/trial_key', 0x3A8CC8).maxStackSize(1)
  item('rift_key_field', 'Attuned Rift Key: Ashen Field', 'minecraft:item/trial_key', 0xC8A03A).maxStackSize(1)
  item('rift_key_grove', 'Attuned Rift Key: Hollow Grove', 'minecraft:item/trial_key', 0x5AC85A).maxStackSize(1)

  // ---------------------------------------------------------------- Stage III: Air
  item('storm_charge', 'Storm Charge', 'minecraft:item/prismarine_crystals', 0xE0E8FF)
  item('cinder', 'Cinder', 'minecraft:item/gunpowder', 0x3A3A3A)
  item('condenser_fin', 'Condenser Fin', 'minecraft:item/iron_ingot', 0xD8F0FF).maxStackSize(2)

  // ---------------------------------------------------------------- Stage IV: Life
  item('grove_spore', 'Grove Spore', 'minecraft:item/glow_berries', 0x9AE07A)
  item('dormant_seed', 'Dormant Seed', 'minecraft:item/pitcher_pod', 0xFFFFFF)
  item('living_soil', 'Living Soil', 'minecraft:item/clay_ball', 0x4A7A2A)
  item('resonant_crystal', 'Resonant Crystal', 'minecraft:item/amethyst_shard', 0x60E0D0)

  // ---------------------------------------------------------------- Forge Charges (one per stage)
  // Fresh for 60 s after they are made (stamp written by worldforge_logic.js / worldforge_stages.js).
  item('flow_charge', 'Flow Charge', 'minecraft:item/amethyst_shard', 0x3A8CC8)
  item('air_charge', 'Air Charge', 'minecraft:item/amethyst_shard', 0xD8F0FF)
  item('life_charge', 'Life Charge', 'minecraft:item/amethyst_shard', 0x5AC85A)
  item('genesis_charge', 'Genesis Charge', 'minecraft:item/nether_star', 0xFFE08A)
})

StartupEvents.registry('block', event => {
  const deco = (id, name, tex, sound) => event.create('worldforge:' + id).displayName(name)
    .soundType(sound || 'stone').hardness(1.5).resistance(6.0).texture(tex).noDrops()
    .tagBlock('worldforge:void_transparent') // stage/genesis terrain never lowers Collector output

  // Fractional Tower section: stacked on the tower controller (1-6) = the tower's height.
  event.create('worldforge:tower_section').displayName('Fractional Tower Section')
    .soundType('metal').hardness(3.0).resistance(6.0).requiresTool(true)
    .tagBlock('minecraft:mineable/pickaxe').texture('minecraft:block/copper_grate')

  // Fragment-only resource blocks: unbreakable so outposts can't carry them home.
  event.create('worldforge:brine_vent').displayName('Brine Vent').soundType('stone')
    .hardness(-1).resistance(3600000).texture('minecraft:block/prismarine_bricks').lightLevel(6)
  event.create('worldforge:seed_vault').displayName('Seed Vault').soundType('wood')
    .hardness(-1).resistance(3600000).texture('minecraft:block/chiseled_bookshelf_empty').lightLevel(4)
  event.create('worldforge:return_anchor').displayName('Return Anchor').soundType('metal')
    .hardness(-1).resistance(3600000).texture('minecraft:block/crying_obsidian').lightLevel(10)

  // Fragment set dressing (no drops).
  deco('shelf_rock', 'Drowned Shelf Rock', 'minecraft:block/dark_prismarine')
  deco('ash_drift', 'Ash Drift', 'minecraft:block/basalt_side')
  deco('scorched_rock', 'Scorched Rock', 'minecraft:block/blackstone')
  deco('petrified_wood', 'Petrified Wood', 'minecraft:block/stripped_spruce_log', 'wood')
  deco('petrified_leaves', 'Petrified Canopy', 'minecraft:block/dead_tube_coral_block', 'grass')

  // Stage visuals and Genesis terrain (no drops, so the ending never feeds the web).
  deco('forged_sea', 'Forged Sea', 'minecraft:block/water_still').lightLevel(2)
  deco('forged_soil', 'Forged Soil', 'minecraft:block/rooted_dirt', 'gravel')
  deco('forged_moss', 'Forged Moss', 'minecraft:block/moss_block', 'moss')
  deco('forged_stone_deco', 'Weathered Stone', 'minecraft:block/stone')
  deco('forged_log', 'Grown Trunk', 'minecraft:block/oak_log', 'wood')
  deco('forged_leaves', 'Grown Canopy', 'minecraft:block/azalea_leaves', 'grass').notSolid()
  deco('forged_sand', 'Forged Shore', 'minecraft:block/sand', 'sand')
})

StartupEvents.registry('fluid', event => {
  const fluid = (id, name, tint) => event.create('worldforge:' + id).displayName(name).tint(tint)
  fluid('residual_heat', 'Residual Heat', 0xE0642A)
  fluid('brine', 'Brine', 0x3AA0A0)
  fluid('deep_brine', 'Deep Brine', 0x1A4A8A)
  fluid('vapor', 'Vapor', 0xC8D8E8)
  fluid('breath', 'Breath', 0xE8FFF8)
  fluid('cold_vapor', 'Cold Vapor', 0x8AC8FF)
  fluid('spore_acid', 'Spore Acid', 0x9AD23A)
})

// No cobblestone generator (pillar): lava meeting water makes Barren Rock, which drops nothing.
// Obsidian (lava source + water) is kept: it consumes the lava, so it is a real cost.
NativeEvents.onEvent(Java.loadClass('net.neoforged.neoforge.event.level.BlockEvent$FluidPlaceBlockEvent'), e => {
  const id = String(e.getNewState().getBlock().builtInRegistryHolder().key().location())
  if (id == 'minecraft:cobblestone' || id == 'minecraft:stone' || id == 'minecraft:basalt')
    e.setNewState(Java.loadClass('net.minecraft.core.registries.BuiltInRegistries').BLOCK
      .get(Java.loadClass('net.minecraft.resources.ResourceLocation').parse('worldforge:barren_rock')).defaultBlockState())
})

// Collector Tuners Mk III / Mk IV (Mk II is worldforge:collector_tuner from slice-01). One Tuner sits in
// the Collector's tuner slot; each Mk is crafted from the one before, so tiers stack in place.
StartupEvents.registry('item', event => {
  event.create('worldforge:collector_tuner_storm').displayName('Collector Tuner Mk III').texture('minecraft:item/echo_shard').color(0, 0xE0E8FF).maxStackSize(1)
  event.create('worldforge:collector_tuner_resonant').displayName('Collector Tuner Mk IV').texture('minecraft:item/echo_shard').color(0, 0x60E0D0).maxStackSize(1)
})
