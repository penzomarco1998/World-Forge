# Texture/formed-model check in a real client (Marco's PC). Usage, from the repo worktree:
#   powershell -File tools\textures\client_test\run.ps1 -Client "D:\claude-projects\World Forge\textures-client"
# The client folder is a copy of a working test client (mods, config) with a world in saves\wftest.
# Syncs this checkout's kubejs, adds the two zz_tex_test scripts, starts the client; it builds every multiblock
# (plain + formed), item frames, block and controller rows far from spawn, saves screenshots\textest_0..8.png, then quits.
param([string]$Client, [string]$Launcher = "D:\claude-projects\World Forge\mods-100\launch_client.py",
      [string]$World = "D:\claude-projects\World Forge\client-test\saves\wftest")
$repo = (Resolve-Path "$PSScriptRoot\..\..\..").Path
foreach ($s in 'startup_scripts','server_scripts','client_scripts','data','assets') { Remove-Item -Recurse -Force "$Client\kubejs\$s" -ErrorAction SilentlyContinue }
robocopy "$repo\slice-01\pack\kubejs" "$Client\kubejs" /E /NFL /NDL /NJH /NJS | Out-Null
Copy-Item "$PSScriptRoot\zz_tex_test_server.js" "$Client\kubejs\server_scripts\"
Copy-Item "$PSScriptRoot\zz_tex_test_client.js" "$Client\kubejs\client_scripts\"
Remove-Item -Recurse -Force "$Client\saves\wftest" -ErrorAction SilentlyContinue; robocopy $World "$Client\saves\wftest" /E /NFL /NDL /NJH /NJS | Out-Null
Remove-Item "$Client\screenshots\textest_*" -ErrorAction SilentlyContinue
$tmp = "$env:TEMP\wf_launch_client.py"; (Get-Content $Launcher) -replace "'-Xmx8G'","'-Xmx5G'" | Set-Content $tmp
Push-Location $Client; python $tmp . wftest; Pop-Location
