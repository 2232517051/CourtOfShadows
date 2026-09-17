## Safe-location access to the existing inventory, market and workshop.
init python:
    ITEM_SUPPLY_STOCK = ["iron_sword", "hunting_spear", "leather_armor", "health_potion", "bandage", "stamina_potion", "war_paint", "smoke_bomb", "linen_cloth", "medicinal_herbs", "iron_ore", "leather_scraps", "waterskin", "holy_water"]

screen item_preparation_screen(place="castle"):
    modal True
    zorder 140
    add Solid("#0a0812dd")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 680
        padding (30, 24)
        background Solid("#171322")
        vbox:
            spacing 18
            text ("离开集市前" if place == "market" else "出发前整备") size 28 color "#d4a942"
            text "检查随身装备，按需要购买补给或制作用品。整理完毕后继续行程。" size 20
            text "开战前可换装；战斗中使用补给会占用一次行动。" size 18 color "#b9ab92"
            textbutton "检查背包与装备" action Show("inventory_screen")
            textbutton "购买与出售" action Return("shop")
            textbutton "制作用品" action Return("craft")
            textbutton "整备完毕，继续" action Return(None)
    key "game_menu" action Return(None)

label item_preparation(place="castle"):
    label .loop:
    call screen item_preparation_screen(place)
    if _return == "shop":
        call open_market("集市货摊" if place == "market" else "出行补给", ITEM_SUPPLY_STOCK) from _call_item_supply_shop
        jump item_preparation.loop
    elif _return == "craft":
        call open_crafting from _call_item_supply_craft
        jump item_preparation.loop
    return
