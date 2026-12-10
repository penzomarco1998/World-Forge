# Starting-station check in a real client (Marco's PC). Usage, from the repo worktree:
#   powershell -File tools\station_test\run.ps1 -Client "D:\claude-projects\World Forge\station2-client" -Instance "<dist>\instance" -World "<server>\world"
# Syncs the built instance (mods, config, kubejs) and this checkout's kubejs into the client, copies a freshly generated
# server world (Skyblock Builder station) to saves\wftest, adds the two tour scripts and starts the client. It flies
# through 9 views (spawn, quarters, aerial, hull, Observation Deck, interior, Forge arch, pad A, night lights),
# saves screenshots\stour_0..8.png, then quits.
param([string]$Client, [string]$Instance, [string]$World, [string]$Launcher = "D:\claude-projects\World Forge\mods-100\launch_client.py")
$repo = (Resolve-Path "$PSScriptRoot\..\..").Path
foreach ($d in 'mods', 'config', 'kubejs', 'defaultconfigs', 'logs', 'crash-reports') { Remove-Item -Recurse -Force "$Client\$d" -ErrorAction SilentlyContinue }
foreach ($d in 'mods', 'config', 'kubejs') { robocopy "$Instance\$d" "$Client\$d" /E /NFL /NDL /NJH /NJS | Out-Null }
robocopy "$repo\slice-01\pack\kubejs" "$Client\kubejs" /E /NFL /NDL /NJH /NJS | Out-Null
robocopy "$repo\slice-01\pack\config" "$Client\config" /E /NFL /NDL /NJH /NJS | Out-Null
Copy-Item "$PSScriptRoot\zz_station_tour_server.js" "$Client\kubejs\server_scripts\"
Copy-Item "$PSScriptRoot\zz_station_tour_client.js" "$Client\kubejs\client_scripts\"
Remove-Item -Recurse -Force "$Client\saves\wftest" -ErrorAction SilentlyContinue; robocopy $World "$Client\saves\wftest" /E /NFL /NDL /NJH /NJS | Out-Null
# Custom dimensions make every World Forge world "experimental"; pre-confirm the one-time warning screen.
python -c "import nbtlib,sys; f=nbtlib.load(sys.argv[1]); f['Data']['confirmedExperimentalSettings']=nbtlib.Byte(1); f.save()" "$Client\saves\wftest\level.dat"
Remove-Item "$Client\screenshots\stour_*" -ErrorAction SilentlyContinue
(Get-Content "$Client\options.txt") -replace 'pauseOnLostFocus:true', 'pauseOnLostFocus:false' | Set-Content "$Client\options.txt"
$tmp = "$env:TEMP\wf_launch_client.py"; (Get-Content $Launcher) -replace "'-Xmx8G'", "'-Xmx5G'" | Set-Content $tmp
Push-Location $Client; python $tmp . wftest; Pop-Location
