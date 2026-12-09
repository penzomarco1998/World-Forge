# restart.ps1: stop client+server, update worktree, rebuild server (fresh world) + client kubejs/config, boot, join.
$root = 'D:\claude-projects\World Forge'; $srv = "$root\quests-test-server"
Get-CimInstance Win32_Process -Filter "Name='javaw.exe'" | Where-Object { $_.CommandLine -match 'quests-client' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
Add-Content "$srv\console_in.txt" "stop`n"; Start-Sleep 15
Push-Location "$root\wt-quests"; git fetch -q origin claude/project-thread-rc3513 claude/project-thread-bx0ujl; git -c user.name=t -c user.email=t@t merge -q --no-edit origin/claude/project-thread-rc3513 origin/claude/project-thread-bx0ujl; git log --oneline -1; Pop-Location
python "$root\quests-test\setup.py"
(Get-Content "$srv\server.properties") -replace 'server-port=25567','server-port=25570' | Set-Content "$srv\server.properties"
Remove-Item "$srv\console_out.log" -ErrorAction SilentlyContinue
Start-Process -WindowStyle Hidden -WorkingDirectory $srv python run_server.py
$t = 0; while ($t -lt 300) { Start-Sleep 5; $t += 5; if ((Test-Path "$srv\console_out.log") -and (Select-String -Path "$srv\console_out.log" -Pattern 'Done \(|server exited' -Quiet)) { break } }
Select-String -Path "$srv\console_out.log" -Pattern 'Done \(|server exited|Loaded 1 chapter' | ForEach-Object Line
python "$root\quests-test\launch_mp.py" "$root\quests-client" localhost:25570
$t = 0; while ($t -lt 240) { Start-Sleep 5; $t += 5; if (Select-String -Path "$srv\console_out.log" -Pattern 'joined the game' -Quiet) { break } }
Select-String -Path "$srv\console_out.log" -Pattern 'joined the game' | ForEach-Object Line
