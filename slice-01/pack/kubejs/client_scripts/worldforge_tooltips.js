// World Forge — Slice 01 tooltips (client side, KubeJS 7).
ItemEvents.modifyTooltips(event => {
  event.add('worldforge:crust_charge', Text.gray('Fresh for 60 s after it is made. The Forge Core only takes fresh Charges.'))
})
ItemEvents.modifyTooltips(event => {
  event.add('worldforge:deck_layer', [
    Text.gray('Right-click the side of a deck edge: lays a 3-wide pier, up to 8 blocks out.'),
    Text.gray('Sneak: a 5x5 pad. Uses Station Plating from your inventory, or Void Grating in your off-hand.')])
  event.add('worldforge:void_grating', Text.gray('Walkable, but Collectors and Vanes see it as open void.'))
})
