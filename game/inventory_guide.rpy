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

screen inventory_guide():
    modal True
    zorder 350
    add Solid("#00000080")
    frame:
        pos (680, 355)
        xysize (550, 300)
        padding (26, 22)
        background Solid("#101c25fa")
        vbox:
            spacing 16
            text "物品与换装" size 26 color "#ead5ad" outlines []
            text "随身装备和补给都在背包里。\n入口在剧情底部，就在“状态”旁边。" size 20 color "#dedbd1" outlines []
            text "选中武器或护甲，再点“装备”，左侧人物和属性会同步变化。战斗前记得检查行装。" size 18 color "#bac4c8" outlines []
            hbox:
                spacing 14
                textbutton "打开背包":
                    id "inventory_guide_open"
                    style "battle_preview_primary"
                    xysize (235, 45)
                    action Function(inventory_guide_finish, True)
                textbutton "知道了":
                    id "inventory_guide_dismiss"
                    style "battle_preview_secondary"
                    xysize (235, 45)
                    action Function(inventory_guide_finish)
    key "game_menu" action Function(inventory_guide_finish)
