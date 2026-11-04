## Supported encounter presentation. Resolution remains in combat.rpy.
default battle_feedback_event = None
default battle_feedback_serial = 0

init python:
    def battle_stat_delta(stat, base_delta):
        current = getattr(store, stat)
        return _difficulty_adjusted_stat_value(current, base_delta, persistent.difficulty) - current

    def battle_present_action(title, detail, icon=0):
        if not battle_visual_enabled():
            return
        store.battle_feedback_serial += 1
        # Snapshot equipment so subsequent swaps cannot rewrite past actions.
        store.battle_feedback_event = (store.battle_feedback_serial, title, detail, icon, "training_wood" if captain_training_active() else store.equipped_weapon)

    def battle_feedback_icon(event):
        if event[3] == 0 and event[4] == "training_wood":
            return "images/battle/training-sword-icon-v1.png"
        if event[3] == "captain":
            return "images/ui/avatar/captain.png"
        if event[3] == 0:
            if event[4] in ("blessed_mace", "iron_mace", "battle_axe", "dagger", "halberd", "assassin_blade", "royal_blade"):
                return get_item_art(event[4])
            if event[4] is None:
                return Crop((118, 128, 1016, 995), "images/battle/ui_v1/unarmed.png")
            index = 0 if event[4] == "hunting_spear" else 1
        else:
            index = event[3]
        return Crop((BATTLE_UI_TILE_X[index], 659, 164, 166), BATTLE_UI_SKIN)

    def battle_feedback_clear(serial):
        if store.battle_feedback_event and store.battle_feedback_event[0] == serial:
            store.battle_feedback_event = None

    def battle_feedback_art(event):
        if event[3] != 0:
            return None
        paths = {"iron_sword": "sword", "hunting_spear": "spear", "iron_mace": "hammer"}
        key = paths.get(event[4])
        return "images/battle/action_v1/%s.png" % key if key else None

screen battle_action_feedback(event):
    if battle_feedback_art(event):
        add battle_feedback_art(event) pos (480, 116) xysize (320, 214)
    frame:
        pos (480, 330 if battle_feedback_art(event) else 116)
        xysize (320, 90)
        background battle_ui_panel()
        padding (15, 12)
        hbox:
            spacing 14
            yalign 0.5
            add battle_feedback_icon(event) xysize (48, 48) yalign 0.5
            vbox:
                spacing 5
                yalign 0.5
                text event[1] size 22 color "#f0d5a0"
                text event[2] xmaximum 226 size 16 color "#ded0b4"
    timer 0.85 id ("battle_feedback_%d" % event[0]) action Function(battle_feedback_clear, event[0])

screen combat_victory():
    tag combat_result
    zorder 310
    modal True
    if combat_is_sparring():
        use duel_result_panel("victory")
    elif battle_visual_enabled():
        use battle_result_panel("victory")
    else:
        use combat_victory_classic

screen combat_defeat():
    tag combat_result
    zorder 310
    modal True
    if combat_is_sparring():
        use duel_result_panel("defeat")
    elif battle_visual_enabled():
        use battle_result_panel("defeat")
    else:
        use combat_defeat_classic

screen combat_retreat():
    tag combat_result
    zorder 310
    modal True
    if combat_is_sparring():
        use duel_result_panel("retreat")
    elif battle_visual_enabled():
        use battle_result_panel("retreat")
    else:
        use combat_retreat_classic

screen battle_result_panel(outcome):
    add battle_background() xysize (1280, 720)
    add Solid("#0e0c09a8")
    fixed:
        pos (90, 117)
        xysize (500, 500)
        use battle_actor(preview=True, dimension=500)
    frame:
        pos (680, 78)
        xysize (534, 567)
        padding (38, 32)
        background battle_ui_panel()
        vbox:
            spacing 19
            text {"victory": "战斗胜利", "defeat": "战斗失败", "retreat": "成功撤退"}[outcome] size 34 color ("#d9a290" if outcome == "defeat" else "#edd4a0")
            text ("击败：" + combat_enemy_name if outcome == "victory" else ("你被 %s 击败了" % combat_enemy_name if outcome == "defeat" else "你见机行事，从战场上撤退了。")) size 19 color "#caba9c"
            add Solid("#9a7d4d80") xysize (456, 1)
            if outcome == "victory":
                text combat_reward_text size 17 color "#d8c8aa" xmaximum 450
                hbox:
                    spacing 20
                    if combat_reward_power > 0:
                        text ("权力 %+d" % battle_stat_delta("power", combat_reward_power)) size 18 color "#e3c183"
                    if combat_reward_wealth > 0:
                        text ("财富 %+d" % battle_stat_delta("wealth", combat_reward_wealth)) size 18 color "#e3c183"
                    if combat_reward_reputation > 0:
                        text ("声望 %+d" % battle_stat_delta("reputation", combat_reward_reputation)) size 18 color "#e3c183"
            elif outcome == "defeat":
                text combat_defeat_stat_text() size 20 color "#dda28b"
                text "可能留下持续伤势" size 18 color "#caba9c"
            else:
                text "虽然没有获得战利品，但保全了性命。" size 18 color "#caba9c" xmaximum 450
            frame:
                background battle_ui_panel()
                xfill True
                padding (24, 18)
                vbox:
                    spacing 13
                    text "剩余HP  [combat_player_hp]/[combat_player_max_hp]" size 18 color "#d8c8aa"
                    text "回合数  [combat_turn]" size 18 color "#d8c8aa"
            null height 4
            textbutton ("继续" if outcome == "defeat" else "继续"):
                style "battle_preview_primary"
                xfill True
                ysize 60
                action Return(outcome + "_done")
