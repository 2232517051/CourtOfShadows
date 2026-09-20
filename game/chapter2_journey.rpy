## Second-chapter travel. All inventory and combat effects use the live game state.
default ch2_journey_outcome = None
default ch2_journey_bleeding = False
default ch2_journey_bandaged = False
default ch2_journey_done = False
default ch2_journey_arrived = False
default ch2_journey_care_completed = False
default ch2_return_prepared = False

init python:
    def journey_resolve(choice):
        if store.ch2_journey_outcome is not None:
            return False
        if choice == "pay":
            # Reject partial payments at the lower stat bound.
            required = -_difficulty_adjusted_stat_value(100, -8, persistent.difficulty) + 100
            if store.wealth < required:
                return False
            change_stat("wealth", -8)
        elif choice == "smoke":
            if not remove_item("smoke_bomb", 1):
                return False
        elif choice != "detour":
            return False
        store.ch2_journey_outcome = choice
        return True

    def journey_bandage():
        if not store.ch2_journey_bleeding or store.ch2_journey_bandaged:
            return False
        if not remove_item("bandage", 1):
            return False
        store.ch2_journey_bleeding = False
        store.ch2_journey_bandaged = True
        store.combat_player_bleed_turns = 0
        store.combat_player_bleed_dmg = 0
        return True

screen journey_action(title, detail, choice, enabled=True):
    button:
        style "battle_ui_button"
        xysize (565, 90)
        padding (20, 12)
        sensitive enabled
        action Return(choice)
        vbox:
            spacing 8
            text title size 23 color ("#e2dccf" if enabled else "#889194")
            text detail size 15 color ("#b9b5a7" if enabled else "#7a8488")

screen journey_choices():
    modal True
    add "images/battle/journey-encounter-v1.png" xysize (1280, 720)
    text "莱因河谷 · 第二日" pos (665, 72) size 16 color "#baa887"
    text "林间的倒木" pos (665, 108) size 36 color "#e8e0d2"
    text "卫队守住了车队。林中人数未明，\n雷恩等着你的决定。" pos (665, 169) size 19 color "#acb8bb"
    $ _cost = 100 - _difficulty_adjusted_stat_value(100, -8, persistent.difficulty)
    vbox:
        pos (665, 248)
        spacing 12
        use journey_action("让卫队掩护，寻找绕行的路", "从岔道绕行 · 不消耗物品", "detour")
        use journey_action("交出资财，让对方移开倒木", "财富 -%d · 当前 %d%s" % (_cost, wealth, " · 资财不足" if wealth < _cost else ""), "pay", wealth >= _cost)
        use journey_action("亲自迎战头目，卫队守住两翼", "进入战前准备 · 可检查装备与补给", "fight")
        use journey_action("用烟雾掩护车队撤离", "烟雾弹 ×1 · 持有 %d%s" % (get_item_qty("smoke_bomb"), " · 缺少物品" if not has_item("smoke_bomb") else ""), "smoke", has_item("smoke_bomb"))

label ch2_journey_preparation:
    call ch1_campaign_equipment from _call_ch1_campaign_equipment
    $ hide_all_chars()
    "楼下传来车夫招呼牲口的声音。你把文书收好，雷恩进来禀报，说车轴和绑货的绳索都检查过了。你的行囊还放在书房门边。"
    $ hide_all_chars("captain_img")
    show captain_img at left with dissolve
    captain "路上未必买得到东西。您看看兵器和伤药还缺什么，我让车夫等一会儿。"
    hide captain_img with dissolve
    call item_preparation("castle") from _call_journey_preparation_inventory
    return

label ch2_return_preparation:
    if ch2_return_prepared:
        return
    scene bg market with dissolve
    $ hide_all_chars()
    "送走几位领主后，你叫住了雷恩。明日一早就要动身，缺的东西得趁城里的货摊还没收摊备齐。"
    $ hide_all_chars("captain_img")
    show captain_img at left with dissolve
    captain "我让人把您的行囊取来。来时路上用掉的东西，也看看要不要补上，免得半路要用却找不到。"
    hide captain_img with dissolve
    if injury_head or injury_body or injury_limb:
        "你试着提起行囊，伤处仍然疼，便把它放回车上，解开绑带，逐件检查里面的东西。"
    call item_preparation("harrenburg_return") from _call_return_preparation_inventory
    $ ch2_return_prepared = True
    return

label ch2_journey_encounter:
    if ch2_journey_done:
        return
    scene expression "images/battle/road.png" with dissolve
    $ hide_all_chars()
    "前面的卫兵忽然勒住了马。路上横着一棵倒木，断口露出的木茬还是浅色的；树后有人探出头，看见卫队，又缩了回去。"
    "雷恩抬手止住队伍，让后面的车靠拢。二十名卫兵沿三辆车散开，没有人急着去跨过倒木。"
    $ hide_all_chars("captain_img")
    show captain_img at left with dissolve
    captain "能看见的有七八个。林子里还藏没藏人，说不准。车过不去，人倒是能过去。"
    hide captain_img with dissolve
    "一个秃头汉子从树后站起来，握着短柄柴刀，朝车上的包裹扬了扬下巴。"
    "「留下买路钱。我们搬树，你们赶路，谁也不必拼命。」"
    label .choose:
    call screen journey_choices
    $ _journey_choice = _return
    if _journey_choice == "fight":
        "你让雷恩看住两翼，走向倒木旁的空地。秃头汉子提着柴刀迎过来，他身后的人也想跟着上前，却被卫兵逼回了树旁。"
        if equipped_weapon == "hunting_spear":
            "你握稳猎矛，把矛尖朝向他的胸前。"
        elif equipped_weapon is None:
            "你手里没有兵器，只能盯着他的刀，等他靠近。"
        else:
            "你握稳随身的兵器，在倒木旁站定。"
        $ renpy.dynamic("_journey_music")
        $ _journey_music = renpy.music.get_playing()
        $ combat_result = None
        call combat_with_preview("bandit", visual_scene="road_bandits") from _call_journey_combat
        if _journey_music:
            $ renpy.music.play(_journey_music, fadein=1.0)
        else:
            stop music fadeout 1.0
        if combat_result not in ("victory", "defeat", "retreat"):
            jump .choose
        $ ch2_journey_outcome = combat_result
        $ ch2_journey_bleeding = combat_player_bleed_turns > 0
    else:
        $ _journey_ok = journey_resolve(_journey_choice)
        if not _journey_ok:
            jump .choose
    if ch2_journey_outcome == "detour":
        "你让车队先退回道路宽阔的地方。雷恩留下人盯着倒木，另派卫兵沿林缘探路；找到能让车轮通过的岔道后，才逐辆引着车绕过去。山贼没有离开他们藏身的树林。"
    elif ch2_journey_outcome == "pay":
        "你让随从拿出约定的财物，放在倒木前。对方数过之后招呼人搬树，雷恩一直等到最后一辆车过去，才收拢卫兵跟上。"
    elif ch2_journey_outcome == "smoke":
        "烟雾弹落在倒木前，冒出的浓烟隔开了双方。雷恩趁机让车夫掉头，卫兵守着车尾退回路口，再从岔道绕开这片林子。"
    elif ch2_journey_outcome == "victory":
        "头目倒下后，树旁的人拖着他退进了林子。你没有追。雷恩先让卫兵过去查看，再叫人合力搬开倒木。"
    elif ch2_journey_outcome == "retreat":
        "你退回卫兵身后。雷恩挡住了想要追来的山贼，让车队先撤，随后带人沿岔道绕行。"
    else:
        "雷恩带人上前，把你从头目的刀下接了回来。你靠着车辕喘气，听见他催车夫掉头；等你重新坐稳，车队已经退到了路口。"
    call ch2_journey_aftercare from _call_journey_aftercare
    $ ch2_journey_done = True
    $ last_event_result = "赴哈伦堡：" + {"detour": "绕行", "pay": "交资通行", "smoke": "烟雾撤离", "victory": "战斗胜利", "defeat": "战败撤离", "retreat": "撤退"}[ch2_journey_outcome]
    $ log_decision("第二章", last_event_result)
    return

label ch2_journey_aftercare:
    if ch2_journey_bleeding:
        "车队停稳时，你才发现血还在往外渗。行囊就在手边，雷恩让卫兵看着来路，给你留出了处理伤口的地方。"
        menu:
            "用绷带包扎（消耗一卷，止血；不消除重伤）" if has_item("bandage"):
                $ _journey_bandaged = journey_bandage()
                if _journey_bandaged:
                    "你取出绷带，压住伤处，重新缠紧。等血不再渗出来，才把剩下的东西收回行囊。"
            "先压住伤处，进城后求医":
                "你用手压着伤处，换了个能坐稳的位置，让车夫继续赶路。"
    if injury_head or injury_body or injury_limb:
        "车轮一颠，伤处又疼了起来。你扶住车沿，让车夫慢些走。"
    return

label ch2_journey_arrival:
    if not ch2_journey_done or ch2_journey_arrived:
        return
    $ hide_all_chars()
    if ch2_journey_bandaged:
        "入城前，你检查了一遍包扎好的伤口，绷带上没有再渗出血迹。艾琳娜等你把袖口理好，才把验过的文书收回袋里。"
    elif ch2_journey_bleeding:
        "艾琳娜看见你仍按着伤口，让随从先去住处找人问医师在哪里。你留在车上，等城门卫兵引路。"
    elif ch2_journey_outcome in ("detour", "smoke", "retreat"):
        "最后一辆辎重车跟上来，雷恩才报了平安。艾琳娜收起沿途用的路线图，从袋里取出了会议文书。"
    elif ch2_journey_outcome == "pay":
        "随从把路上支出的财物记进账里。你核对过数目，把账册交还给他，接过艾琳娜递来的会议文书。"
    else:
        "到了城门前，雷恩让卫兵收好兵器，重新排齐队伍。你接过会议文书，等城里的卫兵引路。"
    $ ch2_journey_arrived = True
    return


label ch2_journey_settle_care:
    if not ch2_journey_arrived or ch2_journey_care_completed:
        return
    $ hide_all_chars()
    if ch2_journey_bleeding:
        "出门前，随从请来的医师已经替你清理过伤口，重新包扎。血止住了，他却不肯让你就这么起身，直到看过你活动时的反应，才收拾东西离开。"
        if injury_head or injury_body or injury_limb:
            "伤处仍痛。你记下他的叮嘱，接下来的路慢慢走，不再催护卫赶上人群。"
        $ ch2_journey_bleeding = False
        $ combat_player_bleed_turns = 0
        $ combat_player_bleed_dmg = 0
    elif ch2_journey_bandaged:
        "出门前，你查看过包扎的伤处。绷带还绑得牢靠，不必拆下来重新包扎；行囊里用剩的伤药也已放回原处。"
    $ ch2_journey_care_completed = True
    return
