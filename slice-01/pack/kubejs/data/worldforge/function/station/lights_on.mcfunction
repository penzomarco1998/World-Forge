# Stage 0 visual: every unpowered station light (deck, Forge arch, quarters roof, hull, keel) switches on.
# [SPIKE] relies on the wf_core marker entity saved in the station template (2 above the deck).
# Two fills: one fill may touch at most 32768 blocks.
execute as @e[type=minecraft:marker,tag=wf_core] at @s run fill ~-26 ~-9 ~-26 ~26 ~-2 ~26 worldforge:station_light_on replace worldforge:station_light_off
execute as @e[type=minecraft:marker,tag=wf_core] at @s run fill ~-26 ~-1 ~-26 ~26 ~6 ~26 worldforge:station_light_on replace worldforge:station_light_off
execute as @e[type=minecraft:marker,tag=wf_core] at @s run playsound minecraft:block.beacon.activate block @a ~ ~ ~ 1 0.8
tellraw @a {"text":"[Station log] Station lights online.","color":"light_purple"}
