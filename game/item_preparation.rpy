## Safe-location access to the existing inventory, market and workshop.
default item_preparation_place = None
init python:
    ITEM_SUPPLY_STOCK = ["iron_sword", "hunting_spear", "iron_mace", "battle_axe", "dagger", "leather_armor", "gambeson", "health_potion", "bandage", "stamina_potion", "war_paint", "smoke_bomb", "linen_cloth", "medicinal_herbs", "iron_ore", "leather_scraps", "waterskin", "holy_water"]
    ITEM_PREPARATION_PLACES = {
        "castle": ("出发前整备", "赴哈伦堡 · 行装", "出行补给"),
        "market": ("离开集市前", "集市 · 行装", "集市货摊"),
        "harrenburg_return": ("返程前整备", "哈伦堡 · 归途行装", "哈伦堡货摊"),
        "forest_investigation": ("入林前整备", "失踪地点 · 行装", "城堡出行补给"),
        "capital_departure": ("赴王都前整备", "艾登堡 · 五日行程", "艾登堡出行补给"),
        "finale": ("战前整备", "艾登堡 · 随身装备与补给", "艾登堡城内货摊"),
    }

screen item_preparation_screen(place="castle"):
    modal True
    zorder 140
    if inventory_guide_needed():
        timer 0.2 action Function(inventory_guide_show)
    $ _preparation_title, _preparation_route, _preparation_shop = ITEM_PREPARATION_PLACES[place]
    $ _badge_offer = can_request_guardian_badge(place)
    $ _preparation_has_footer = place == "harrenburg_return" or _badge_offer
    add Solid("#050a10b8")
    fixed:
        pos (120, 60)
        xysize (1040, 600)
        add "images/battle/supplies-panel-v2.png" xysize (1040, 600)
        text _preparation_title pos (44, 25) size 30 color "#e2dccf"
        text _preparation_route pos (662, 38) size 16 color "#b6b9b6"
        if equipped_weapon in BATTLE_WEAPONS and equipped_armor in BATTLE_ARMORS:
            add battle_loadout_path(equipped_weapon, equipped_armor) pos (44, 96) xysize (510, 380 if _preparation_has_footer else 414) fit "contain"
        else:
            text "当前装备" pos (110, 200) size 27 color "#e2dccf"
            text (battle_gear_name("weapon") + "\n" + battle_gear_name("armor")) pos (110, 265) size 23 color "#b6b9b6"
        text (battle_gear_name("weapon") + " · " + battle_gear_name("armor")) xcenter 312 ypos (493 if _preparation_has_footer else 542) size 22 color "#d0ba91"
        if place == "harrenburg_return":
            textbutton "与雷恩安排协同" style "battle_preview_secondary" pos (44, 535) xysize (548, 44) action Show("captain_preparation_screen")
        elif _badge_offer:
            button:
                id "guardian_badge_request"
                style "battle_preview_secondary"
                pos (44, 535)
                xysize (548, 44)
                action Function(request_guardian_badge, place)
                hbox:
                    align (0.5, 0.5)
                    spacing 12
                    use item_art("guardian_badge", 32)
                    text "向奥尔德里克领取徽章" size 18 color "#d0ba91" yalign 0.5
        text "随身补给" pos (662, 106) size 23 color "#e2dccf"
        hbox:
            pos (662, 154)
            spacing 8
            for _supply in ("health_potion", "bandage", "smoke_bomb"):
                fixed:
                    xysize (103, 122)
                    add battle_supply_icon(_supply, 66) xcenter 51 ypos 0
                    text items_database[_supply]["name"] xcenter 51 ypos 76 size 16 color "#b6b9b6"
                    text ("×%d" % get_item_qty(_supply)) xcenter 51 ypos 100 size 16 color "#d0ba91"
        if story_delivery_pending:
            textbutton ("待领物品 %d" % len(story_delivery_pending)):
                id "preparation_pending_items"
                style "battle_preview_secondary"
                pos (662, 291)
                xysize (327, 40)
                action Function(open_story_delivery)
        else:
            text "检查行装，补齐需要的物品。" pos (662, 301) size 17 color "#b6b9b6"
        vbox:
            pos (662, 348)
            spacing 12
            textbutton "检查背包与装备" style "battle_preview_secondary" xysize (327, 44) action Show("inventory_screen")
            textbutton "购买与出售" style "battle_preview_secondary" xysize (327, 44) action Return("shop")
            textbutton "制作用品" style "battle_preview_secondary" xysize (327, 44) action Return("craft")
        textbutton "整备完毕，继续" style "battle_preview_primary" pos (662, 535) xysize (327, 44) action Return(None)
    key "game_menu" action Return(None)

label item_preparation(place="castle"):
    $ sync_guardian_badge()
    $ renpy.dynamic("item_preparation_place")
    $ item_preparation_place = place
    label .loop:
    call screen item_preparation_screen(place)
    if _return == "shop":
        call open_market(ITEM_PREPARATION_PLACES[place][2], ITEM_SUPPLY_STOCK) from _call_item_supply_shop
        jump item_preparation.loop
    elif _return == "craft":
        call open_crafting from _call_item_supply_craft
        jump item_preparation.loop
    return
