cd /home/claude/srv
python3 rcon.py stop >/dev/null 2>&1; sleep 6; pkill -f unix_args.txt; sleep 1
find kubejs -name 'worldforge_*' -delete; rm -rf kubejs/data/worldforge
cp -r /home/claude/world-forge/slice-01/pack/kubejs/. kubejs/
cp -r /home/claude/world-forge/slice-01/pack/config/. config/
[ "$1" = "fresh" ] && rm -rf world
rm -f logs/kubejs/*.log
./start.sh
for i in $(seq 1 80); do sleep 3; grep -qE 'Done \(|Failed to start|Crash' console.log && break; done
grep -E 'Done \(|Failed to start' console.log | tail -1
grep -hE 'ERROR|WARN' logs/kubejs/startup.log logs/kubejs/server.log 2>/dev/null | grep -v 'Unknown key' | head -40
grep -iE 'error|exception' logs/custommachinery.log | head -20
