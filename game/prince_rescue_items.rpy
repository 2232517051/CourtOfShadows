## Supplies carried into the capital can cover the rescued party's departure.
default ch4_rescue_smoke_used = False
default ch4_rescue_combat_outcome = None
default ch4_rescue_bleeding = False
default ch4_rescue_bandaged = False
default ch4_rescue_care_done = False

init 30 python:
    ENEMY_DATABASE["palace_guard"] = dict(ENEMY_DATABASE["baron_soldier"],
        name="王宫守卫", desc="持剑与盾，挡住通往岔道的门口",
        loot_power=(5, 5), loot_wealth=(0, 0), loot_reputation=(0, 0),
        loot_desc="守卫退离门口，你们可以从岔道撤走。",
        defeat_stat_effects={})

init python:
    def bandage_prince_rescue_wound():
        if store.combat_active or not store.ch4_rescue_bleeding or store.ch4_rescue_bandaged:
            return False
        if not remove_item("bandage", 1):
            return False
        store.ch4_rescue_bandaged = True
        store.ch4_rescue_bleeding = False
        store.combat_player_bleed_turns = 0
        store.combat_player_bleed_dmg = 0
        return True

    def use_prince_rescue_smoke():
        if store.combat_active or store.ch4_rescue_smoke_used:
            return False
        if not remove_item("smoke_bomb", 1):
            return False
        store.ch4_rescue_smoke_used = True
        return True

label ch4_rescue_personal_combat:
    if ch4_rescue_combat_outcome is not None:
        return
    $ hide_all_chars()
    "雷恩迎住前排的守卫，把他们挡在狭窄的过道里。艾琳娜扶着王子退向岔道，一个持盾的守卫抢先堵住了门口。你赶过去，拦住他伸向王子的手。"
    $ combat_result = None
    label .retry:
    call combat_with_preview("palace_guard", "prince_rescue") from _call_prince_rescue_personal_combat
    if combat_result not in ("victory", "defeat", "retreat"):
        jump .retry
    $ ch4_rescue_combat_outcome = combat_result
    $ ch4_rescue_bleeding = combat_player_bleed_turns > 0
    $ play_music("audio/music/dungeon_drip.ogg", fadein=1.0)
    $ hide_all_chars()
    if combat_result == "victory":
        "守卫踉跄着退到墙边，门口总算空了。你急忙让艾琳娜扶王子过去，自己等着雷恩退进来，几个人合力关门、插上横闩。直到他也到了门内，你才稍稍放下心。"
    elif combat_result == "retreat":
        "你退回雷恩身边，把守卫引离门口。艾琳娜趁机扶王子穿过岔道，低声催你们跟上。雷恩挡开追来的剑，和你一起退到门后，合力顶住门，等艾琳娜插上横闩。"
    else:
        "你的手臂已经使不上力。雷恩挤到你和守卫之间，替你挡住剑锋；你扶着墙退过门口，艾琳娜安顿好王子，又折回来拉你。雷恩最后退进门，一肩顶住门板，让她插上横闩。"
    "门外很快响起撞击声。你刚松下的一口气又提了起来，这道门未必撑得住。谁也没工夫歇息，只能沿着艾琳娜认得的路继续往外走。"
    $ log_decision("第四章", "救援撤离：" + {"victory": "击退门口守卫", "retreat": "引开守卫后撤出", "defeat": "由雷恩掩护撤出"}[ch4_rescue_combat_outcome])
    return

label ch4_rescue_aftercare:
    if ch4_rescue_care_done or not ch4_rescue_bleeding:
        return
    $ hide_all_chars()
    "离开王宫后，你们在避风处停下来辨认道路。你的伤口还在渗血，雷恩接过缰绳，让你先腾出手。"
    menu:
        "用绷带包扎（消耗一卷，止血；不消除重伤）" if has_item("bandage"):
            $ _rescue_bandaged = bandage_prince_rescue_wound()
            if _rescue_bandaged:
                "你从行囊里抽出绷带，压住伤口后缠紧。雷恩等你试着握稳缰绳，才把马牵过来。"
        "先压住伤口，找人处理":
            "你按住伤口，跟着队伍慢慢走。到了能歇脚的地方，艾琳娜找来干净的布，雷恩帮你压住伤处，等血止住才重新上路。"
            $ ch4_rescue_bleeding = False
            $ combat_player_bleed_turns = 0
            $ combat_player_bleed_dmg = 0
    if injury_head or injury_body or injury_limb:
        "血止住了，伤痛还在。你让雷恩把马牵近，扶着鞍子慢慢坐稳。"
    $ ch4_rescue_care_done = True
    return
