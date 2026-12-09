// World Forge: new singleplayer worlds default to the Skyblock Builder preset (the station),
// instead of vanilla "Default". The player can still switch type on the World tab.
let WF_SKY_PRESET = 'skyblockbuilder:skyblock'
let wfLastWorldScreen = null

NativeEvents.onEvent(Java.loadClass('net.neoforged.neoforge.client.event.ScreenEvent$Init$Post'), e => {
  let screen = e.getScreen()
  if (!(screen instanceof Java.loadClass('net.minecraft.client.gui.screens.worldselection.CreateWorldScreen'))) return
  if (wfLastWorldScreen === screen) return   // Init fires again on resize; only set once per screen
  wfLastWorldScreen = screen
  try {
    let ui = screen.getUiState()
    let list = ui.getNormalPresetList()
    for (let i = 0; i < list.size(); i++) {
      let entry = list.get(i)
      let holder = entry.preset()
      if (holder == null) continue
      let key = holder.unwrapKey()
      if (key.isPresent() && String(key.get().location()) == WF_SKY_PRESET) {
        ui.setWorldType(entry)
        return
      }
    }
    console.warn('[World Forge] skyblock world preset not found in the world type list')
  } catch (err) {
    console.error('[World Forge] could not set the default world type: ' + err)
  }
})
