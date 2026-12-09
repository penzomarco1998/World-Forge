# Quest book test kit (not part of the pack)
Run on Marco's PC. `setup.py` builds `quests-test-server` (port 25570) and `quests-client` from the `wt-quests`
worktree; `restart.ps1` updates the worktree, rebuilds, boots and joins. `zz_*.js` go into the test server's
`kubejs/server_scripts` only. `q.py "<cmd>" ...` sends console commands, runs `/wfq` and prints quest state changes.
See docs/quests.md.
