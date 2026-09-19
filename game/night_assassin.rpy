## A rest-event attack uses live equipment and played outcomes.
default night_assassin_outcome = None

init 30 python:
    ENEMY_DATABASE["study_assassin"] = dict(ENEMY_DATABASE["dark_lily_assassin"],
        name="蒙面刺客", desc="闯入书房的黑衣人",
        loot_power=(0, 0), loot_wealth=(0, 0), loot_reputation=(0, 0),
        loot_desc="刺客退到窗边，侍卫正在赶来。",
        defeat_stat_effects={"power": -3})
    _night_choice = _random_events["night_assassin"]["choices"][0]
    _night_choice["stat_req"] = None
    _night_choice["battle_label"] = "night_assassin_fight"
    _night_choice["aftercare_label"] = "night_assassin_aftercare"
    _night_choice["success"]["narration"] = "你逼退了刺客。门外传来侍卫的喊声，他退到窗边，翻了出去。\n\n侍卫守住门窗后，你让人取下嵌在书架上的匕首。刀柄上刻着一朵黑色的百合花；你没有碰刀刃，让人包好留存。"
    _night_choice["failure"]["narration"] = "你被逼得退不开身，侍卫这才冲进书房。刺客甩开他们，翻窗逃走。\n\n医师赶来处理伤口，检查了留在书架上的毒刃，守着你熬过这一夜。天亮后，管家送来伤药与诊治的账目。"
    _night_choice["failure"]["effects"] = [("stat", "wealth", -5), ("flag", "assassination_survived", True)]
    _night_choice["retreat"] = {
        "narration": "你退到门外，喊来侍卫守住走廊。等他们重新进入书房，窗户已经敞开，刺客没了踪影。你留在侍卫身边，让人搜查附近的房间。",
        "effects": [("flag", "assassination_survived", True)],
    }

label night_assassin_fight:
    $ renpy.dynamic("_night_previous_music")
    $ _night_previous_music = renpy.music.get_playing()
    $ night_assassin_outcome = None
    $ combat_result = None
    $ hide_all_chars()
    "你绕到书桌旁的空处，朝门外喊了一声。刺客又抽出一把匕首，抢上来堵住去路。"
    label .retry:
    call combat_with_preview("study_assassin", "night_assassin") from _call_study_assassin_combat
    if combat_result not in ("victory", "defeat", "retreat"):
        jump .retry
    $ night_assassin_outcome = combat_result
    if _night_previous_music:
        $ renpy.music.play(_night_previous_music, fadein=1.0)
    else:
        stop music fadeout 1.0
    return

init python:
    def bandage_night_assassin_wound():
        if store.combat_active or store.combat_player_bleed_turns <= 0:
            return False
        if not remove_item("bandage", 1):
            return False
        store.combat_player_bleed_turns = 0
        store.combat_player_bleed_dmg = 0
        return True

label night_assassin_aftercare:
    if combat_active or night_assassin_outcome not in ("victory", "defeat", "retreat"):
        return
    if night_assassin_outcome == "defeat":
        # The result page already described the physician's care and its bill.
        $ combat_player_bleed_turns = 0
        $ combat_player_bleed_dmg = 0
        return
    if combat_player_bleed_turns <= 0:
        return
    $ hide_all_chars()
    "侍卫守住了走廊。你低头查看伤处，衣料上还在渗血，便叫人把灯拿近些。"
    menu:
        "用绷带止血（消耗一卷，不消除重伤）" if has_item("bandage"):
            $ _night_bandaged = bandage_night_assassin_wound()
            if _night_bandaged:
                "你取出绷带压在伤口上，让侍卫帮忙缠紧。血止住后，你靠着椅背坐下，等他们搜查完房间。"
        "让侍卫去请医师":
            "一名侍卫跑去叫人，其余人留在门外。你按住伤口等了一阵，医师提着药箱赶来，替你清理伤处，包扎止血。"
            $ combat_player_bleed_turns = 0
            $ combat_player_bleed_dmg = 0
    return
