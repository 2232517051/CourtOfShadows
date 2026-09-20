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
    _night_choice["success"]["narration"] = "你逼退了刺客。门外传来侍卫的喊声，他退到窗边，翻了出去。\n\n人竟闯进了自己的书房，你越想越后怕。等侍卫守住门窗，你让人取下嵌在书架上的匕首，想查清是谁送来的。刀柄上刻着一朵黑色的百合花；你没有碰刀刃，让人包好留存。"
    _night_choice["failure"]["narration"] = "你被逼得退不开身，侍卫这才冲进书房。刺客甩开他们，翻窗逃走。\n\n医师赶来处理伤口，检查了留在书架上的毒刃，守着你熬过这一夜。直到天亮，你才有精神听管家报上伤药与诊治的账目。钱花了多少已顾不上心疼，你更想知道，那个刺客究竟是怎么进来的。"
    _night_choice["failure"]["effects"] = [("stat", "wealth", -5), ("flag", "assassination_survived", True)]
    _night_choice["retreat"] = {
        "narration": "你退到门外，喊来侍卫守住走廊。等他们重新进入书房，窗户已经敞开，刺客没了踪影。刺客究竟逃远了没有，你心里仍没底，便留在侍卫身边，让人搜查附近的房间。",
        "effects": [("flag", "assassination_survived", True)],
    }

label night_assassin_fight:
    $ renpy.dynamic("_night_previous_music")
    $ _night_previous_music = renpy.music.get_playing()
    $ night_assassin_outcome = None
    $ combat_result = None
    $ hide_all_chars()
    "你绕到书桌旁的空处，朝门外喊人。刺客又抽出一把匕首，抢上来堵住去路。侍卫怎么还没到？你不敢再分神看门，只能先应付近在眼前的刀。"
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
                "你让侍卫帮忙缠紧绷带，等血止住，才靠着椅背坐下。走廊里每响起一次脚步声，你便忍不住看向门口，想问搜查的结果，又不愿把守在身边的人也打发出去。"
        "让侍卫去请医师":
            "一名侍卫跑去叫人，其余人留在门外。你按住伤口等了一阵，医师提着药箱赶来，替你清理伤处，包扎止血。"
            $ combat_player_bleed_turns = 0
            $ combat_player_bleed_dmg = 0
    return
