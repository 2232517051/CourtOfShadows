screen battle_items_picker():
    modal True
    zorder 310
    default selected_supply = None
    $ _items = get_combat_items()
    $ _ids = [item[0] for item in _items]
    $ _chosen = selected_supply if selected_supply in _ids else (_ids[0] if _ids else None)
    key "game_menu" action Hide("battle_items_picker")
    add Solid("#050a10b8")
    fixed:
        pos (120, 60)
        xysize (1040, 600)
        add "images/battle/supplies-panel-v2.png" xysize (1040, 600)
        text "战斗补给" pos (44, 25) size 30 color "#e2dccf"
        text ("生命 %d/%d   ·   体力 %d/%d" % (combat_player_hp, combat_player_max_hp, combat_player_stamina, combat_player_max_stamina)) pos (662, 38) size 15 color "#b6b9b6"
        text "选择物品，查看本次效果" pos (44, 103) size 16 color "#9fa9ab"
        if _items:
            vpgrid:
                pos (44, 138)
                xysize (548, 342)
                cols 3
                spacing 12
                mousewheel True
                draggable True
                for _id, _name, _desc, _type, _value in _items:
                    button:
                        xysize (170, 165)
                        padding (0, 0)
                        background Solid("#15212cad")
                        hover_background Solid("#34434dcc")
                        selected_background Solid("#4a5050c8")
                        selected _chosen == _id
                        action SetScreenVariable("selected_supply", _id)
                        if _chosen == _id:
                            add Solid("#bcaa84") xysize (170, 2)
                        fixed:
                            pos (29, 8)
                            xysize (112, 108)
                            add battle_supply_icon(_id, 112) align (0.5, 0.5)
                        text ("×%d" % get_item_qty(_id)) xpos 158 xanchor 1.0 ypos 12 size 15 color "#e2dccf"
                        text _name xcenter 85 ypos 116 size 19 color "#e2dccf"
                        if combat_item_reason(_id):
                            text "暂不可用" xcenter 85 ypos 143 size 12 color "#a3a6a4"
        else:
            text "没有可用的物品" pos (44, 160) size 20 color "#b6b9b6"
        if _chosen:
            $ _reason = combat_item_reason(_chosen)
            fixed:
                pos (724, 93)
                xysize (200, 194)
                add battle_supply_icon(_chosen, 194) align (0.5, 0.5)
            text items_database[_chosen]["name"] pos (662, 294) size 28 color "#e2dccf"
            text items_database[_chosen]["desc"] pos (662, 340) xmaximum 327 size 16 color "#b3bcbd"
            text battle_supply_effect(_chosen).replace(" · ", "\n") pos (662, 410) xmaximum 327 size 18 color ("#d0ba91" if not _reason else "#baaaa1")
            textbutton "使用":
                style "battle_preview_primary"
                pos (662, 535)
                xysize (327, 44)
                sensitive _reason is None
                insensitive_background Solid("#25313a")
                text_insensitive_color "#858d90"
                action [Hide("battle_items_picker"), Function(use_item_and_next, item_id=_chosen)]
        textbutton "返回" style "battle_preview_secondary" pos (44, 535) xysize (150, 44) action Hide("battle_items_picker")
