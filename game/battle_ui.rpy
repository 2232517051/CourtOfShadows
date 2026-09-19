## Ink-blue presentation using the approved generated preview plate.
init python:
    BATTLE_UI_SKIN = "images/battle/ui_v1/skin.png"
    BATTLE_UI_TILE_X = (99, 288, 482, 670, 850, 1028, 1217, 1409)
    BATTLE_UI_SLOT_X = (76, 221, 369, 513, 651, 787, 932, 1079)

    def battle_ui_panel():
        return Solid("#0e1922f5")

    def battle_ui_tile(index, brightness=0.0):
        if captain_training_active() and index in (0, 1):
            return Transform("images/battle/training-sword-icon-v1.png", xysize=(126, 127), fit="contain", matrixcolor=BrightnessMatrix(brightness))
        if index in (0, 1):
            if store.equipped_weapon in ("blessed_mace", "iron_mace", "battle_axe", "dagger", "halberd", "assassin_blade", "royal_blade"):
                return Transform(get_item_art(store.equipped_weapon), xysize=(126, 127),
                                 fit="contain", matrixcolor=BrightnessMatrix(brightness))
            if store.equipped_weapon is None:
                return Transform(Crop((118, 128, 1016, 995), "images/battle/ui_v1/unarmed.png"),
                                 xysize=(126, 127), matrixcolor=BrightnessMatrix(brightness))
            index = 0 if store.equipped_weapon == "hunting_spear" else 1
        return Transform(Crop((BATTLE_UI_TILE_X[index] + 20, 675, 124, 108), BATTLE_UI_SKIN),
                         xysize=(126, 127), matrixcolor=BrightnessMatrix(brightness))

style battle_ui_button is button:
    background Solid("#1a2933ed")
    hover_background Solid("#3b4b55")
    selected_background Solid("#48545a")
    insensitive_background Solid("#111b23b0")
    padding (20, 12)

style battle_ui_button_text is button_text:
    font "msyh.ttf"
    size 21
    color "#dedbd1"
    hover_color "#fff1d0"
    selected_color "#ffdc88"
    insensitive_color "#8f826d"
    outlines []
    xalign 0.5
    yalign 0.5

screen battle_ui_command(index, caption, command, enabled=True, detail=""):
    button:
        style "battle_ui_button"
        pos (BATTLE_UI_SLOT_X[index], 523)
        xysize (126, 108)
        padding (0, 0)
        sensitive enabled
        action command
        add battle_ui_tile(index, 0.0 if enabled else -0.35) xysize (48, 48) xalign 0.5 ypos 5
        text caption:
            xalign 0.5
            ypos 58
            size 20
            color ("#e2dccf" if enabled else "#7f8789")
            outlines []
        if detail:
            text detail xalign 0.5 ypos 86 size 13 color "#a7afb0"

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

screen battle_ui_equipment(item, weapon, armor, compact=False):
    $ _equipped = get_equipped(items_database[item]["type"]) == item
    button:
        style "battle_ui_button"
        xysize (138 if compact else 209, 96)
        padding (8, 4)
        selected _equipped
        sensitive (has_item(item) or _equipped)
        action Function(battle_demo_equip, item)
        hbox:
            add battle_loadout_path(weapon, armor) xysize ((44, 80) if compact else (80, 80)) fit "contain"
            vbox:
                yalign 0.5
                spacing 7
                text items_database[item]["name"] size (18 if compact else 22) color "#ead5ad"
                if _equipped:
                    text "已装备" size 14 color "#d9b56a"
