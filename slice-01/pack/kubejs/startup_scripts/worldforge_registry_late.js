// World Forge — Stages II to V registry (KubeJS 2101, MC 1.21.1 NeoForge).
// Spec: docs/stages-2-5.md. Art: kubejs/assets/worldforge/textures (tools/textures).

StartupEvents.registry('item', event => {
  const item = (id, name) => event.create('worldforge:' + id).displayName(name).texture('worldforge:item/' + id)
  const worn = (id, name, uses) => event.create('worldforge:' + id).displayName(name)
    .texture('worldforge:item/' + id).maxDamage(uses).unstackable()

  // ---------------------------------------------------------------- Stage II: Flow
  item('pale_lode', 'Pale Lode')
  item('flux_ember', 'Flux Ember')
  worn('culture_slide_ligneous', 'Culture Slide: Ligneous', 64)
  worn('culture_slide_saccharine', 'Culture Slide: Saccharine', 64)
  worn('culture_slide_hide', 'Culture Slide: Hide', 64)
  // Specimen Templates (Specimen Vat): reusable, wear out. Stage II kinds, then Stage IV kinds.
  worn('specimen_arachnid', 'Specimen Template: Arachnid', 16)
  worn('specimen_bovine', 'Specimen Template: Bovine', 16)
  worn('specimen_gelatinous', 'Specimen Template: Gelatinous', 16)
  worn('specimen_osseous', 'Specimen Template: Osseous', 16)
  worn('specimen_volatile', 'Specimen Template: Volatile', 16)
  worn('specimen_rotting', 'Specimen Template: Rotting', 16)
  // Rift keys: one attuned key per fragment (Rift Anchor), plain keys name a Rift Link channel.
  item('rift_key', 'Rift Key')
  item('rift_key_shelf', 'Attuned Rift Key: Drowned Shelf').maxStackSize(1)
  item('rift_key_field', 'Attuned Rift Key: Ashen Field').maxStackSize(1)
  item('rift_key_grove', 'Attuned Rift Key: Hollow Grove').maxStackSize(1)

  // ---------------------------------------------------------------- Stage III: Air
  item('storm_charge', 'Storm Charge')
  item('cinder', 'Cinder')
  item('condenser_fin', 'Condenser Fin').maxStackSize(2)

  // ---------------------------------------------------------------- Stage IV: Life
  item('grove_spore', 'Grove Spore')
  item('dormant_seed', 'Dormant Seed')
  item('living_soil', 'Living Soil')
  item('resonant_crystal', 'Resonant Crystal')

  // ---------------------------------------------------------------- Forge Charges (one per stage)
  // Fresh for 60 s after they are made (stamp written by worldforge_logic.js / worldforge_stages.js).
  item('flow_charge', 'Flow Charge')
  item('air_charge', 'Air Charge')
  item('life_charge', 'Life Charge')
  item('genesis_charge', 'Genesis Charge')
})

StartupEvents.registry('block', event => {
  const deco = (id, name, sound) => event.create('worldforge:' + id).displayName(name)
    .soundType(sound || 'stone').hardness(1.5).resistance(6.0).texture('worldforge:block/' + id).noDrops()
    .tagBlock('worldforge:void_transparent') // stage/genesis terrain never lowers Collector output

  // Fractional Tower section: stacked on the tower controller (1-6) = the tower's height.
  event.create('worldforge:tower_section').displayName('Fractional Tower Section')
    .soundType('metal').hardness(3.0).resistance(6.0).requiresTool(true)
    .tagBlock('minecraft:mineable/pickaxe').texture('worldforge:block/tower_section')

  // Fragment-only resource blocks: unbreakable so outposts can't carry them home.
  event.create('worldforge:brine_vent').displayName('Brine Vent').soundType('stone')
    .texture('worldforge:block/brine_vent')
    .hardness(-1).resistance(3600000).lightLevel(6)
  event.create('worldforge:seed_vault').displayName('Seed Vault').soundType('wood')
    .texture('worldforge:block/seed_vault')
    .hardness(-1).resistance(3600000).lightLevel(4)
  event.create('worldforge:return_anchor').displayName('Return Anchor').soundType('metal')
    .texture('worldforge:block/return_anchor')
    .hardness(-1).resistance(3600000).lightLevel(10)

  // Fragment set dressing (no drops).
  deco('shelf_rock', 'Drowned Shelf Rock')
  deco('ash_drift', 'Ash Drift')
  deco('scorched_rock', 'Scorched Rock')
  deco('petrified_wood', 'Petrified Wood', 'wood')
  deco('petrified_leaves', 'Petrified Canopy', 'grass')

  // Derelict Forges: the ruins of the failed stations in each fragment (no drops: a ruin is never a mine).
  deco('derelict_plating', 'Derelict Plating', 'metal')
  deco('derelict_casing', 'Derelict Casing', 'metal')
  deco('derelict_core', 'Dead Forge Core', 'metal')
  // Operator Terminal: holds one of the failed operator's logs (use it to read). Unbreakable like the vents.
  event.create('worldforge:operator_terminal').displayName('Operator Terminal').soundType('metal')
    .texture('worldforge:block/operator_terminal').hardness(-1).resistance(3600000).lightLevel(5)

  // Stage visuals and Genesis terrain (no drops, so the ending never feeds the web).
  deco('forged_sea', 'Forged Sea').lightLevel(2)
  deco('forged_soil', 'Forged Soil', 'gravel')
  deco('forged_moss', 'Forged Moss', 'moss')
  deco('forged_stone_deco', 'Weathered Stone')
  deco('forged_log', 'Grown Trunk', 'wood')
  deco('forged_leaves', 'Grown Canopy', 'grass').notSolid().renderType('cutout')
  deco('forged_sand', 'Forged Shore', 'sand')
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
  event.create('worldforge:collector_tuner_storm').displayName('Collector Tuner Mk III').texture('worldforge:item/collector_tuner_storm').maxStackSize(1)
  event.create('worldforge:collector_tuner_resonant').displayName('Collector Tuner Mk IV').texture('worldforge:item/collector_tuner_resonant').maxStackSize(1)
})
