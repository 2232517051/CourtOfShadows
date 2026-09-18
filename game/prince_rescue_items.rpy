## Supplies carried into the capital can cover the rescued party's departure.
default ch4_rescue_smoke_used = False
default ch4_rescue_combat_outcome = None

init 30 python:
    ENEMY_DATABASE["palace_guard"] = dict(ENEMY_DATABASE["baron_soldier"],
        name="王宫守卫", desc="持剑与盾，挡住通往岔道的门口",
        loot_power=(5, 5), loot_wealth=(0, 0), loot_reputation=(0, 0),
        loot_desc="守卫退离门口，你们可以从岔道撤走。",
        defeat_stat_effects={})

init python:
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
    $ play_music("audio/music/dungeon_drip.ogg", fadein=1.0)
    $ hide_all_chars()
    if combat_result == "victory":
        "守卫踉跄着退到墙边。你让开门口，艾琳娜先扶王子过去，雷恩随后退入门内。你们一同推上门，插住横闩，没有留下来追击。"
    elif combat_result == "retreat":
        "你退回雷恩身边，把守卫引离门口。艾琳娜趁机扶王子穿过岔道，低声催你们跟上。雷恩挡开追来的剑，和你一起退到门后，合力顶住门，等艾琳娜插上横闩。"
    else:
        "你的手臂已经使不上力。雷恩挤到你和守卫之间，替你挡住剑锋；你扶着墙退过门口，艾琳娜安顿好王子，又折回来拉你。雷恩最后退进门，一肩顶住门板，让她插上横闩。"
    "门外响起撞击声。你们没有停留，沿着艾琳娜认得的路往外走。"
    $ log_decision("第四章", "救援撤离：" + {"victory": "击退门口守卫", "retreat": "引开守卫后撤出", "defeat": "由雷恩掩护撤出"}[ch4_rescue_combat_outcome])
    return
