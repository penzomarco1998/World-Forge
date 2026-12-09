# Machine GUI check in a real client (Marco's PC). Usage, from the repo worktree:
#   powershell -File tools\textures\client_test\gui_run.ps1 -Client "D:\claude-projects\World Forge\gui-client"
# Client folder = copy of a working test client (mods, config). Syncs this checkout's kubejs, adds the zz_gui_test
# scripts, starts a fresh copy of the wftest world; every machine GUI is opened and saved as screenshots\guitest_<k>.png.
param([string]$Client, [string]$Launcher = "D:\claude-projects\World Forge\mods-100\launch_client.py",
      [string]$World = "D:\claude-projects\World Forge\client-test\saves\wftest")
$repo = (Resolve-Path "$PSScriptRoot\..\..\..").Path
foreach ($s in 'startup_scripts','server_scripts','client_scripts','data','assets') { Remove-Item -Recurse -Force "$Client\kubejs\$s" -ErrorAction SilentlyContinue }
robocopy "$repo\slice-01\pack\kubejs" "$Client\kubejs" /E /NFL /NDL /NJH /NJS | Out-Null
Copy-Item "$PSScriptRoot\zz_gui_test_server.js" "$Client\kubejs\server_scripts\"
Copy-Item "$PSScriptRoot\zz_gui_test_client.js" "$Client\kubejs\client_scripts\"
Remove-Item -Recurse -Force "$Client\saves\wftest" -ErrorAction SilentlyContinue; robocopy $World "$Client\saves\wftest" /E /NFL /NDL /NJH /NJS | Out-Null
Remove-Item "$Client\screenshots\guitest_*" -ErrorAction SilentlyContinue
$tmp = "$env:TEMP\wf_launch_client_gui.py"; (Get-Content $Launcher) -replace "'-Xmx8G'","'-Xmx5G'" | Set-Content $tmp
Push-Location $Client; python $tmp . wftest; Pop-Location
