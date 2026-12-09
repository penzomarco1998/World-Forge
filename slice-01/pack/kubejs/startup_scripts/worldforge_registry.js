// World Forge — Slice 01 registry (KubeJS 7, MC 1.21.1 NeoForge)
// [SPIKE] Builder method names follow the KubeJS 6/7 API; confirm on first load and fix any that error.
// Placeholder art: vanilla textures + tint, so the slice runs with no asset work.

StartupEvents.registry('item', event => {
  const item = (id, name, tex, tint) => {
    const b = event.create('worldforge:' + id).displayName(name).texture(tex)
    if (tint) b.color(0, tint)
    return b
  }

  // Flux line
  item('void_mote', 'Void Mote', 'minecraft:item/glowstone_dust', 0x8A5CFF)
  item('inert_matter', 'Inert Matter', 'minecraft:item/clay_ball', 0x6B6B78)
  item('flux_coil', 'Flux Coil', 'minecraft:item/copper_ingot', 0xB07CFF)

  // Crust seed
  item('dross', 'Dross', 'minecraft:item/gunpowder', 0x5A4A3A)
  item('ferrous_lode', 'Ferrous Lode', 'minecraft:item/raw_iron', 0x9A9AA8)
  item('cupric_lode', 'Cupric Lode', 'minecraft:item/raw_copper', 0xC9774A)

  // Life seed
  item('biomass', 'Biomass', 'minecraft:item/slime_ball', 0x5E8C3A)
  item('biofuel', 'Biofuel', 'minecraft:item/coal', 0x7A9A2A).burnTime(1600)
  const slide = (id, name, tint) =>
    event.create('worldforge:' + id).displayName(name).texture('minecraft:item/paper')
      .color(0, tint).maxDamage(64).unstackable()
  slide('culture_slide_aquatic', 'Culture Slide: Aquatic', 0x3A8C8C)
  slide('culture_slide_fibrous', 'Culture Slide: Fibrous', 0xE8E0C8)
  slide('culture_slide_gelatinous', 'Culture Slide: Gelatinous', 0x7AD24A)

  // Upgrades
  item('turbine_stator', 'Turbine Stator', 'minecraft:item/iron_ingot', 0xB07CFF).maxStackSize(2)
})

StartupEvents.registry('block', event => {
  // Station shell: decorative, drops itself, used by no recipe.
  const shell = (id, name, tex) => event.create('worldforge:' + id)
    .displayName(name).soundType('metal').hardness(3.0).resistance(6.0)
    .requiresTool(true).tagBlock('minecraft:mineable/pickaxe').textureAll(tex)

  shell('station_plating', 'Station Plating', 'minecraft:block/polished_deepslate')
  shell('station_trim', 'Station Trim', 'minecraft:block/deepslate_tiles')
  shell('dais_plating', 'Forge Dais', 'minecraft:block/polished_blackstone')
  shell('bay_frame', 'Module Bay Frame (Offline)', 'minecraft:block/gray_glazed_terracotta')
  event.create('worldforge:station_railing', 'wall').displayName('Station Railing')
    .soundType('metal').hardness(3.0).tagBlock('minecraft:mineable/pickaxe')
    .textureAll('minecraft:block/polished_deepslate')

  // Lights: swapped off -> on when Stage 0 completes (see data/worldforge/function/station/lights_on).
  shell('station_light_off', 'Station Light (Unpowered)', 'minecraft:block/redstone_lamp')
  shell('station_light_on', 'Station Light', 'minecraft:block/sea_lantern').lightLevel(15)

  // Stage terrain: decorative, drops nothing, so visuals never shortcut the web.
  event.create('worldforge:barren_rock').displayName('Barren Rock')
    .soundType('stone').hardness(1.5).tagBlock('minecraft:mineable/pickaxe')
    .textureAll('minecraft:block/tuff').noDrops()

  // Forged Stone is placeable and acts as the pack's "stone" for tools and furnaces (tags in server script).
  event.create('worldforge:forged_stone').displayName('Forged Stone')
    .soundType('stone').hardness(1.5).resistance(6.0).requiresTool(true)
    .tagBlock('minecraft:mineable/pickaxe').textureAll('minecraft:block/smooth_basalt')
})

StartupEvents.registry('fluid', event => {
  // [SPIKE] KubeJS 7 fluid builder: thinTexture/bucketColor existed in 6; adjust if renamed.
  event.create('worldforge:void_flux').displayName('Void Flux')
    .thinTexture(0x5A2FBF).bucketColor(0x5A2FBF)
})
