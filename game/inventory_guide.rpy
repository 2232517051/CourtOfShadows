## Introduce the actual player inventory once, after usable items exist.
default persistent.inventory_guide_seen = False

init python:
    def inventory_guide_needed():
        return (not persistent.inventory_guide_seen
                and not store.main_menu and not renpy.context()._menu
                and not store.combat_active
                and bool(store.inventory_items or store.equipped_weapon or store.equipped_armor)
                and not any(renpy.get_screen(name) for name in (
                    "inventory_screen", "inventory_guide", "stats_screen",
                    "shop_screen", "crafting_screen", "companions_screen",
                    "name_input_screen", "input", "tutorial_overlay",
                    "event_item_delivery_problem")))

    def inventory_guide_show():
        if inventory_guide_needed():
            renpy.show_screen("inventory_guide")
            renpy.restart_interaction()

    def inventory_guide_finish(open_bag=False):
        persistent.inventory_guide_seen = True
        renpy.save_persistent()
        renpy.hide_screen("inventory_guide")
        if open_bag:
            renpy.show_screen("inventory_screen")
        renpy.restart_interaction()

    def inventory_guide_items():
        result = []
        for item in [store.equipped_weapon, store.equipped_armor] + [row[0] for row in store.inventory_items]:
            if item and item not in result:
                result.append(item)
        return result[:3]

screen inventory_guide():
    modal True
    zorder 350
    add Solid("#050a10b0")
    fixed:
        pos (140, 95)
        xysize (1000, 510)
        add "images/battle/supplies-panel-v2.png" xysize (1000, 510)
        text "整理你的行装" pos (38, 22) size 30 color "#ead5ad" outlines []
        text "背包使用指南" pos (640, 30) size 17 color "#b6b9b6" outlines []

        text "随身物品" pos (38, 95) size 18 color "#b6b9b6" outlines []
        $ _guide_items = inventory_guide_items()
        hbox:
            xcenter 295
            ypos 154
            spacing 24
            for _guide_item in _guide_items:
                fixed:
                    xysize (152, 235)
                    if get_item_art(_guide_item):
                        add get_item_art(_guide_item) xysize (146, 164) fit "contain" xalign 0.5
                    add Solid("#a98f5b66") pos (40, 181) xysize (72, 1)
                    text items_database[_guide_item]["name"] xcenter 76 ypos 197 size 19 color "#dedbd1" outlines []

        vbox:
            pos (640, 107)
            spacing 22
            text "从背包开始换装" size 25 color "#ead5ad" outlines []
            text "选中武器或护甲，点击装备。" size 19 color "#dedbd1" outlines []
            text "人物外观和战斗属性\n会随装备一起变化。" size 19 color "#b6b9b6" outlines []
        textbutton "打开背包":
            id "inventory_guide_open"
            style "battle_preview_primary"
            pos (640, 334)
            xysize (308, 52)
            action Function(inventory_guide_finish, True)

        text "剧情底部：状态旁的背包" pos (38, 460) size 18 color "#d0ba91" outlines []
        textbutton "知道了":
            id "inventory_guide_dismiss"
            style "battle_preview_secondary"
            pos (640, 448)
            xysize (308, 40)
            action Function(inventory_guide_finish)
    key "game_menu" action Function(inventory_guide_finish)
