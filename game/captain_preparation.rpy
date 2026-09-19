## A scene-local entrance, not a global recruitment menu for absent characters.
init python:
    def captain_return_journey_equipment():
        # The return journey is over; no later public companion menu exists.
        if store.combat_active or store.ch2_ambush_outcome is None:
            return False
        gear = store.companion_equipment.get("comp_captain", {})
        returned = {}
        for slot in ("weapon", "armor"):
            item = gear.get(slot)
            if item:
                returned[item] = returned.get(item, 0) + 1
        if not returned:
            return False
        source = "companion_return_%d" % store.companion_return_serial
        result = deliver_story_items(source, "队长雷恩归还的装备", returned)
        if result not in ("received", "pending"):
            return False
        store.companion_return_serial += 1
        gear = dict(gear)
        gear.update(weapon=None, armor=None)
        store.companion_equipment["comp_captain"] = gear
        return True

    def captain_preparation_available():
        return not store.combat_active and store.item_preparation_place == "harrenburg_return"

    def captain_assign_support(replace_slot=None):
        if not captain_preparation_available():
            return
        if replace_slot is not None and (type(replace_slot) is not int or replace_slot not in (0, 1)):
            return
        cid = "comp_captain"
        if cid in store.active_companions:
            for slot, active in enumerate(store.active_companions):
                if active == cid:
                    set_active_companion(None, slot)
            return
        if replace_slot is None and None not in store.active_companions:
            return
        if cid not in store.recruited_companions and not recruit_companion(cid):
            return
        slot = replace_slot if replace_slot is not None else store.active_companions.index(None)
        set_active_companion(cid, slot)

screen captain_preparation_screen():
    modal True
    zorder 410
    $ _captain_selected = "comp_captain" in active_companions
    $ _captain_recruited = "comp_captain" in recruited_companions
    $ _captain_can_assign = captain_preparation_available() and (_captain_selected or ((None in active_companions) and (_captain_recruited or is_companion_available("comp_captain"))))
    add Solid("#050a10b8")
    fixed:
        pos (120, 60)
        xysize (1040, 600)
        add "images/battle/supplies-panel-v2.png" xysize (1040, 600)
        text "返程协同" pos (44, 25) size 30 color "#e2dccf"
        text "队长雷恩" pos (662, 38) size 20 color "#d0ba91"
        add "images/ui/avatar/captain.png" pos (172, 118) xysize (240, 240) fit "contain"
        text "打击或掩护" pos (44, 390) size 24 color "#e2dccf"
        text "本场可请雷恩支援一次，占用一次行动：打击敌人，或以他一半的防御减少本回合伤害（最低1点）。须提前警戒，雷恩受伤时无法支援。" pos (44, 435) xmaximum 530 size 19 color "#b6b9b6"
        viewport:
            pos (662, 110)
            xysize (327, 392)
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                spacing 12
                if _captain_recruited:
                    text "交给雷恩的装备" size 21 color "#e2dccf"
                    use companion_equipment_slot("comp_captain", "weapon", "武器")
                    use companion_equipment_slot("comp_captain", "armor", "护甲")
                else:
                    text "约好协同后，可将行囊中的武器或护甲交给雷恩。交出的物品会从你的行囊移走。" size 19 color "#b6b9b6"
                if not _captain_recruited and not is_companion_available("comp_captain"):
                    text "需要雷恩好感达到30。" size 18 color "#d0ba91"
                elif not _captain_selected and None not in active_companions:
                    text "两个协同位置均已占用。" size 18 color "#d0ba91"
                    text "选一个位置交给雷恩。原同伴仍保留已交装备，不会被解散。" size 16 color "#b6b9b6"
                    for _slot in (0, 1):
                        $ _occupant = companion_data.get(active_companions[_slot], {}).get("name", "原同伴")
                        textbutton ("替换位置%d：%s" % (_slot + 1, _occupant)):
                            id ("captain_replace_%d" % _slot)
                            style "battle_preview_secondary"
                            xysize (305, 48)
                            text_size 16
                            sensitive captain_preparation_available()
                            action Function(captain_assign_support, _slot)
        textbutton ("取消协同" if _captain_selected else "约定协同"):
            id "captain_assign"
            style "battle_preview_primary"
            pos (662, 535)
            xysize (327, 44)
            sensitive _captain_can_assign
            action Function(captain_assign_support)
        textbutton "返回整备" style "battle_preview_secondary" pos (44, 535) xysize (548, 44) action Hide("captain_preparation_screen")
    key "game_menu" action Hide("captain_preparation_screen")
