# Called at the end of each 40 s Stage I Forge cycle (800 ticks).
# A gap of more than 140 ticks (7 s) between cycle ends resets the streak.
execute store result score #now wf run time query gametime
scoreboard players operation #gap wf = #now wf
scoreboard players operation #gap wf -= #s1_last wf
execute if score #gap wf matches 941.. run scoreboard players set #s1_streak wf 0
scoreboard players add #s1_streak wf 1
execute unless score #s1_q wf matches 1 run worldforge stage wf_q_forge_1
scoreboard players set #s1_q wf 1
scoreboard players operation #s1_last wf = #now wf
execute unless score #s1_done wf matches 1 run title @a actionbar [{"text":"Forge Stage I: ","color":"gold"},{"score":{"name":"#s1_streak","objective":"wf"}},{"text":" / 15 cycles sustained"}]
execute if score #s1_streak wf matches 15.. unless score #s1_done wf matches 1 run function worldforge:forge/stage1_complete
