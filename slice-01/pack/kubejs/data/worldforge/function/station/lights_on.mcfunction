# Stage 0 visual: every unpowered station light around the Forge Core switches on.
# [SPIKE] relies on the wf_core marker entity saved in the station template.
execute as @e[type=minecraft:marker,tag=wf_core] at @s run fill ~-24 ~-2 ~-24 ~24 ~6 ~24 worldforge:station_light_on replace worldforge:station_light_off
execute as @e[type=minecraft:marker,tag=wf_core] at @s run playsound minecraft:block.beacon.activate block @a ~ ~ ~ 1 0.8
tellraw @a {"text":"[Station log] Station lights online.","color":"light_purple"}
