// World Forge — hide items that the pack removed (off-limits) or that only exist for creative/debug use, so JEI
// never suggests a route that does not exist.
RecipeViewerEvents.removeEntries('item', event => {
  ;[
    // singularities and crystal growth
    'ae2:condenser', 'ae2:singularity', 'ae2:quantum_entangled_singularity', 'ae2:quantum_ring', 'ae2:quantum_link',
    'ae2:damaged_budding_quartz', 'ae2:chipped_budding_quartz', 'ae2:flawed_budding_quartz', 'ae2:flawless_budding_quartz',
    'ae2:small_quartz_bud', 'ae2:medium_quartz_bud', 'ae2:large_quartz_bud', 'ae2:quartz_cluster',
    'ae2:growth_accelerator', 'ae2:meteorite_compass', 'ae2:mysterious_cube', 'ae2:not_so_mysterious_cube', 'ae2:matter_ball',
    'ae2wtlib:quantum_bridge_card',
    // creative / debug
    'ae2:creative_energy_cell', 'ae2:creative_storage_cell', 'ae2:debug_card',
    'createaddition:creative_energy', 'create_connected:creative_fluid_vessel', 'create:creative_motor', 'create:creative_crate',
    'create:creative_fluid_tank', 'create:creative_blaze_cake', 'titanium:creative_fe_generator',
    'functionalstorage:creative_vending_upgrade', 'sophisticatedstorage:debug_tool',
    'sophisticatedbackpacks:infinity_upgrade', 'sophisticatedbackpacks:survival_infinity_upgrade',
    'sophisticatedstorage:infinity_upgrade', 'sophisticatedstorage:survival_infinity_upgrade',
    'computercraft:computer_command',
    'custommachinery:machine_creator', 'custommachinery:box_creator', 'custommachinery:structure_creator',
    // removed duplicates and chunk loading outside Rift Links
    'createaddition:biomass', 'createaddition:biomass_pellet', 'createaddition:biomass_pellet_block',
    'advancedperipherals:chunk_controller'
  ].forEach(id => {
    // One unknown id must not abort the whole list (an id that a mod update renames throws here).
    try { event.remove(id) } catch (err) { console.warn("[World Forge] could not hide " + id + ": " + err) }
  })
  // Create Encased's creative-casing variants need creative casing, which has no survival recipe.
  try { event.remove(/^createcasing:(vertical_)?creative_/) } catch (err) { console.warn("[World Forge] could not hide createcasing creative items: " + err) }
})
