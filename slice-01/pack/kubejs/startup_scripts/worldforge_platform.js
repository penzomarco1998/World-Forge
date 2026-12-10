// World Forge — expandable station platform (Marco 2026-12-10: "make the platform expandable, Opolis-like").
// No Opolis mod exists for NeoForge 1.21.1 (Opolis is a pack family), so expansion is built here.
// Behaviour: server_scripts/worldforge_platform.js. Design: docs/platform.md.

StartupEvents.registry('item', event => {
  // Lays Station Plating / Void Grating from the inventory into the void: a 3-wide pier, or a 5x5 pad when sneaking.
  event.create('worldforge:deck_layer').displayName('Deck Layer').texture('worldforge:item/deck_layer')
    .maxStackSize(1)
})

StartupEvents.registry('block', event => {
  // Walkway that keeps void exposure: tagged void_transparent, so Collectors and Vanes see it as open void.
  event.create('worldforge:void_grating').displayName('Void Grating')
    .soundType('metal').hardness(2.0).resistance(6.0).requiresTool(true)
    .tagBlock('minecraft:mineable/pickaxe').tagBlock('worldforge:void_transparent').tagBlock('worldforge:deck')
    .texture('worldforge:block/void_grating').defaultCutout()
})
