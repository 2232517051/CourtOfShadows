## Image-generated brass/leather skin. All labels, values and hit targets are live.
init python:
    BATTLE_UI_SKIN = "images/battle/ui_v1/skin.png"
    BATTLE_UI_TILE_X = (99, 288, 482, 670, 850, 1028, 1217, 1409)
    BATTLE_UI_SLOT_X = (76, 221, 369, 513, 651, 787, 932, 1079)

    def battle_ui_panel():
        return Frame(Transform(Crop((26, 30, 1204, 1192), "images/battle/ui_v1/panel.png"), xysize=(360, 360)), 24, 24)

    def battle_ui_tile(index, brightness=0.0):
        if index in (0, 1):
            if store.equipped_weapon is None:
                return Transform(Crop((118, 128, 1016, 995), "images/battle/ui_v1/unarmed.png"),
                                 xysize=(126, 127), matrixcolor=BrightnessMatrix(brightness))
            index = 0 if store.equipped_weapon == "hunting_spear" else 1
        return Transform(Crop((BATTLE_UI_TILE_X[index], 659, 164, 166), BATTLE_UI_SKIN),
                         xysize=(126, 127), matrixcolor=BrightnessMatrix(brightness))

style battle_ui_button is button:
    background battle_ui_panel()
    hover_background Transform(battle_ui_panel(), matrixcolor=BrightnessMatrix(0.12))
    selected_background Transform(battle_ui_panel(), matrixcolor=TintMatrix("#ddbd7e"))
    insensitive_background Transform(battle_ui_panel(), matrixcolor=BrightnessMatrix(-0.1))
    padding (20, 12)

style battle_ui_button_text is button_text:
    font "msyh.ttf"
    size 21
    color "#ddcaa4"
    hover_color "#fff1d0"
    selected_color "#ffdc88"
    insensitive_color "#8f826d"
    outlines [(1, "#090806", 0, 1)]
    xalign 0.5
    yalign 0.5

screen battle_ui_command(index, caption, command, enabled=True, detail=""):
    button:
        pos (BATTLE_UI_SLOT_X[index], 505)
        xysize (126, 127)
        padding (0, 0)
        background battle_ui_tile(index)
        hover_background battle_ui_tile(index, 0.15)
        insensitive_background battle_ui_tile(index, -0.3)
        sensitive enabled
        action command
        text caption:
            xalign 0.5
            ypos 82
            size 21
            color ("#ecdbb9" if enabled else "#93846c")
            outlines [(1, "#080604", 0, 1)]
        if detail:
            text detail xalign 0.5 ypos 107 size 13 color "#c5b18b"

screen battle_ui_meter(amount, maximum, tint, caption):
    hbox:
        spacing 8
        text caption size 12 color "#bda984" xsize 30
        frame:
            padding (1, 1)
            background Solid("#826b48")
            yalign 0.5
            bar value AnimatedValue(amount, max(1, maximum), 0.25) xysize (207, 8) left_bar Solid(tint) right_bar Solid("#181512")
        text ("%d/%d" % (amount, maximum)) size 13 color "#e2d3b5" xsize 75 text_align 1.0

screen battle_items_picker():
    modal True
    zorder 310
    add Solid("#090806b8")
    frame:
        align (0.5, 0.5)
        xsize 600
        padding (36, 30)
        background battle_ui_panel()
        vbox:
            spacing 16
            text "物品" size 28 color "#ead5a8"
            $ _items = get_combat_items()
            if not _items:
                text "没有可用的物品" size 18 color "#bba98b"
            viewport:
                ymaximum 380
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 8
                    for _id, _name, _desc, _type, _value in _items:
                        button:
                            style "battle_ui_button"
                            xfill True
                            action [Hide("battle_items_picker"), Function(use_item_and_next, item_id=_id)]
                            vbox:
                                text (_name + " ×%d" % get_item_qty(_id)) size 21 color "#e7d4ad"
                                text _desc size 15 color "#bba98b"
            textbutton "返回" style "battle_ui_button" xfill True action Hide("battle_items_picker")

screen battle_ui_equipment(item, weapon, armor):
    $ _equipped = get_equipped(items_database[item]["type"]) == item
    button:
        style "battle_ui_button"
        xysize (209, 96)
        padding (8, 4)
        selected _equipped
        sensitive (has_item(item) or _equipped)
        action Function(battle_demo_equip, item)
        hbox:
            add battle_loadout_path(weapon, armor) xysize (80, 80)
            vbox:
                yalign 0.5
                spacing 7
                text items_database[item]["name"] size 22 color "#ead5ad"
                if _equipped:
                    text "已装备" size 14 color "#d9b56a"
