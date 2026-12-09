cd /home/claude/srv; unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS
nohup java -Xmx6G @libraries/net/neoforged/neoforge/21.1.268/unix_args.txt nogui > console.log 2>&1 < /dev/null &
echo $! > pid
