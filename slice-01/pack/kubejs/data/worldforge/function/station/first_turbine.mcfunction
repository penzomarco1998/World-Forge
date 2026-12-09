scoreboard players set #turbine wf 1
kubejs stages add @a wf_turbine_online
tellraw @a {"text":"[Station log] Rotation detected. Primary systems can be restored, Operator.","color":"light_purple"}
function worldforge:station/lights_on
