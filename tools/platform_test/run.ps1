# Deck Layer check in a real client (Marco's PC). Usage, from the repo worktree:
#   powershell -File tools\platform_test\run.ps1 -Client "D:\claude-projects\World Forge\deck-client"
# Client folder = copy of a working test client (mods, config). Syncs this checkout's kubejs, adds the zz_deck_test
# scripts, starts a fresh copy of the wftest world; the Deck Layer is used at 5 spots, screenshots\decktest_<k>.png, [DECKTEST] lines in logs\latest.log.
param([string]$Client, [string]$Launcher = "D:\claude-projects\World Forge\mods-100\launch_client.py",
      [string]$World = "D:\claude-projects\World Forge\client-test\saves\wftest")
$repo = (Resolve-Path "$PSScriptRoot\..\..").Path
foreach ($s in 'startup_scripts','server_scripts','client_scripts','data','assets') { Remove-Item -Recurse -Force "$Client\kubejs\$s" -ErrorAction SilentlyContinue }
robocopy "$repo\slice-01\pack\kubejs" "$Client\kubejs" /E /NFL /NDL /NJH /NJS | Out-Null
Copy-Item "$PSScriptRoot\zz_deck_test_server.js" "$Client\kubejs\server_scripts\"
Copy-Item "$PSScriptRoot\zz_deck_test_client.js" "$Client\kubejs\client_scripts\"
Remove-Item -Recurse -Force "$Client\saves\wftest" -ErrorAction SilentlyContinue; robocopy $World "$Client\saves\wftest" /E /NFL /NDL /NJH /NJS | Out-Null
Remove-Item "$Client\screenshots\decktest_*" -ErrorAction SilentlyContinue
$tmp = "$env:TEMP\wf_launch_client_deck.py"; (Get-Content $Launcher) -replace "'-Xmx8G'","'-Xmx5G'" | Set-Content $tmp
Push-Location $Client; python $tmp . wftest; Pop-Location
