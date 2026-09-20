## Story medicines retain their provenance; an old unlabelled bottle is not retyped.
default vera_antidote_learned = False
default shadowleaf_antidote_learned = False
default medical_item_grants = set()
default vera_practice_reserved = False
default vera_practice_pending = False
default vera_recovery_diagnosed = False
default vera_recovery_status = ""
default vera_recovery_completed = False

init 5 python:
    items_database.update({
        "lily_antidote": {"name": "暗百合解药", "type": "consumable", "stats": {"cure_poison": True}, "price": 0, "rarity": "rare", "quest_item": True,
            "desc": "薇拉针对暗百合迷药配制的药。救治前须核对病情。剧情药剂另行保管，不占普通背包格位，不可出售。"},
        "shadowleaf_antidote": {"name": "影月草解毒剂", "type": "consumable", "stats": {"cure_poison": True}, "price": 0, "rarity": "rare", "quest_item": True,
            "desc": "艾琳娜制成的解毒剂，瓶签注明影月草。不能挽回父亲已经遭受的损伤。剧情药剂另行保管，不占普通背包格位，不可出售。"},
    })

    def grant_medical_item(source, item_id):
        if source in store.medical_item_grants or not items_database.get(item_id, {}).get("quest_item"):
            return False
        if not add_item(item_id):
            return False
        store.medical_item_grants = store.medical_item_grants | {source}
        return True

    def reserve_vera_practice_materials():
        if store.vera_practice_reserved:
            return False
        store.vera_practice_reserved = True
        store.vera_practice_pending = True
        return claim_vera_practice_materials()

    def claim_vera_practice_materials():
        if not store.vera_practice_pending:
            return False
        if not inventory_exchange(give={"medicinal_herbs": 3, "dark_lily_extract": 1}):
            return False
        store.vera_practice_pending = False
        return True

    def arrange_vera_recovery(method):
        if (store.vera_recovery_status or not store.vera_recovery_diagnosed
                or not store.ch3_herbalist_met or store.ch3_cult_leader_fate != "captured"):
            return False
        if method == "supplied":
            if not remove_item("lily_antidote"):
                return False
        elif method != "commissioned":
            return False
        store.vera_recovery_status = method
        return True

    def complete_vera_recovery():
        if store.vera_recovery_completed or store.vera_recovery_status not in ("supplied", "commissioned"):
            return False
        store.vera_recovery_completed = True
        health_gain = 2 if store.vera_recovery_status == "supplied" else 1
        change_health(health_gain)
        log_decision("第三章", "将暗百合解药交给薇拉救治失踪者" if store.vera_recovery_status == "supplied" else "请薇拉重新配药救治失踪者")
        renpy.notify("救治完成：民生健康 +%d" % health_gain)
        return True

screen vera_medicine_screen():
    modal True
    zorder 140
    add Solid("#050a10b8")
    fixed:
        pos (120, 60)
        xysize (1040, 600)
        add "images/battle/supplies-panel-v2.png" xysize (1040, 600)
        text "薇拉的药桌" pos (44, 25) size 30 color "#e2dccf"
        hbox:
            pos (44, 136)
            spacing 20
            for medicine in ("lily_antidote", "shadowleaf_antidote"):
                fixed:
                    xysize (245, 300)
                    use item_art(medicine, 220)
                    text items_database[medicine]["name"] xcenter 110 ypos 238 size 24 color "#e2dccf"
                    text ("×%d" % get_item_qty(medicine)) xcenter 110 ypos 277 size 22 color "#d0ba91"
        text "两种解药用途不同，请按瓶签选用。没有标签的旧药不能代替。" pos (662, 111) xmaximum 327 size 18 color "#b6b9b6"
        vbox:
            pos (662, 222)
            spacing 18
            textbutton "核对随身物品" style "battle_preview_secondary" xysize (327, 44) action Show("inventory_screen")
            if vera_antidote_learned:
                textbutton "按薇拉的方子配药" style "battle_preview_secondary" xysize (327, 44) action Return("craft")
            else:
                text "尚未学会薇拉的配方。" size 18 color "#b9ab92"
            if vera_practice_pending:
                textbutton "领取薇拉留存的练习材料" style "battle_preview_secondary" xysize (327, 44) text_size 18 action Return("claim")
        textbutton "离开药桌" style "battle_preview_primary" pos (662, 535) xysize (327, 44) action Return(None)
    key "game_menu" action Return(None)

label vera_medicine_workbench:
    if not ch3_herbalist_met:
        return
    label .loop:
    call screen vera_medicine_screen
    if _return == "craft":
        call open_crafting(["antidote"]) from _call_vera_craft
        jump vera_medicine_workbench.loop
    elif _return == "claim":
        if claim_vera_practice_materials():
            $ renpy.notify("已领取药草三份、暗百合精华一份。")
        else:
            $ renpy.notify("普通背包空间不足，材料仍由薇拉保管。")
        jump vera_medicine_workbench.loop
    return

label vera_captive_recovery:
    if not ch3_herbalist_met or ch3_cult_leader_fate != "captured" or vera_recovery_completed:
        return
    $ _vera_previous_music = renpy.music.get_playing()
    scene bg healer_house with dissolve
    $ play_music("audio/music/castle_calm.ogg", fadein=1.0)
    "卫队核对据点里的人，竟找到了失踪名单上的几个人。可你问起家人，有人连自己住在哪里都答不出；另一些人却能清楚地说出如何加入暗百合。找到了人，事情仍没法让人放心。你让卫队先送他们去见薇拉，审问的事等看过病再说。"
    "薇拉请那些能清楚回答问题的人先到屋外等候，留下神志仍然恍惚的人。你交给她的布片、据点搜出的药瓶，都摊在桌上。"
    $ hide_all_chars("herbalist_vera_img")
    show herbalist_vera_img at left with dissolve
    herbalist_vera "他们是中了暗百合的迷药。你们搜来的药瓶里，装的也是这种药。有几个人服过不止一次，得用我配的解药。即使醒过来了，也先让他们在这里住下。我还要看一看恢复得怎么样，你们别急着审问。"
    $ vera_recovery_diagnosed = True
    $ hide_all_chars()
    label .choose:
    if not vera_recovery_status:
        menu:
            "交出一瓶暗百合解药，立即救治（消耗一瓶；完成后民生健康 +2）" if has_item("lily_antidote"):
                $ _vera_arranged = arrange_vera_recovery("supplied")
                if not _vera_arranged:
                    jump vera_captive_recovery.choose
            "借药桌整理材料、配制解药" if vera_antidote_learned:
                call vera_medicine_workbench from _call_vera_recovery_craft
                jump vera_captive_recovery.choose
            "请薇拉重新配药，留人照料（三天；完成后民生健康 +1）":
                $ _vera_arranged = arrange_vera_recovery("commissioned")
    if vera_recovery_status == "supplied":
        "你取出那瓶碧绿色的药，交到薇拉手里。她核对过瓶签，才拆掉封蜡，逐一给病人用药。"
        "入夜时，病人陆续认出了守在床边的家人。你听见他们终于能叫出亲人的名字，这才觉得人确实救回来了。薇拉却仍不许他们离开，你便让卫队缓一缓问话，另派人留下照料，别惊扰他们休息。"
    else:
        $ hide_all_chars("herbalist_vera_img")
        show herbalist_vera_img at left with dissolve
        herbalist_vera "我这里还有药材。先把他们安顿下来，你的人留下帮忙，别让病人独自出门。"
        $ hide_all_chars()
        "你照她的安排留了人，却始终放心不下，直到三天后新药送到病人床边，又传来他们逐渐清醒的消息，才稍稍安心。薇拉还要留下他们观察，你没有催着让他们回家，先让家属知道人已经好转。"
    "薇拉把病情逐一记在名册上，另外列出可以回家和仍需照料的人。你让人照着名单通知家属，别只报一个好消息，却让他们白跑一趟，到了门口才知道还接不了人。"
    $ complete_vera_recovery()
    if _vera_previous_music:
        $ play_music(_vera_previous_music, fadein=1.0)
    else:
        stop music fadeout 1.0
    return
