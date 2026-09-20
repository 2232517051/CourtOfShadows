## The commission occurs in the council; its existing result is reported later.
default ch1_mercenary_reported = False
default ch1_bandit_reported_plan = ""
default ch1_bandit_equipment_choice = None

label ch1_mercenary_campaign_report:
    if ch1_exp_bandit_plan != "mercenary" or ch1_mercenary_reported:
        return
    $ ch1_mercenary_reported = True
    $ hide_all_chars()
    "你翻到铁匠峡谷的剿匪回报。灰鸦接下委托后，三天内就带回了十二颗人头，其中竟有一颗是黑狼帮匪首的。"
    "佣金已经从先前拨出的款项中结清。数目摆在那里，你仍有些心疼，可自己的卫队没有折损一人，黑狼帮也确实被清除了。商路重新通行，沿途关卡又有税款入账；这笔钱花得值。"
    return

label ch1_bandit_campaign_report:
    if ch1_bandit_reported_plan or ch1_exp_bandit_plan not in ("military", "negotiate", "ambush"):
        return
    $ hide_all_chars()
    if ch1_exp_bandit_plan == "military":
        "雷恩的回报附在巡防记录后面。卫队先封住峡谷，再沿侧面的山路设哨；匪徒试着运粮进洞时，被守在路口的人截住了。"
        "雷恩守住洞口，硬是等到匪徒放下兵器出来投降。看见匪首已被押回城堡，你才松了口气：这些人盘踞峡谷多时，总算让他们交出了兵器。收缴的兵器已经送进军械库，你让人继续清点。"
    elif ch1_exp_bandit_plan == "negotiate":
        "使者带回了招安的名册。愿意归降的人已经交出兵器，到城堡报了名。其中的退伍兵由雷恩逐一核查来历，愿意种地的交给村长安置，开垦荒地，前三年免税。"
        "可惜，匪首没有接受招安，带着其余的人离开了矿洞。你并不指望给出几亩荒地，就能让所有人安分下来；名册上的人得好好安置，北路也不能就此放松巡查。雷恩仍在那里留了人。"
    else:
        "格雷伯爵的商队抵达前，雷恩事先和商队的管事核对过行程，把真正的粮车留在驿站，用空车载着伏兵走原路。赶车的人也换成了卫队中熟悉牲口的老兵。"
        "黑狼帮离开峡谷来截车，撞上了藏在车里的士兵。雷恩带着另一队士兵从侧翼堵住去路，匪首被擒后，其余人丢下兵器逃进林中。商队随后通过，卫队仍留人在岔路搜索逃散的匪徒。"
    $ ch1_bandit_reported_plan = ch1_exp_bandit_plan
    return

label ch1_campaign_equipment:
    if ch1_bandit_reported_plan not in ("military", "negotiate", "ambush") or ch1_bandit_equipment_choice is not None:
        return
    $ hide_all_chars()
    "出发前，雷恩让人从军械库送来一柄铁锤和一支猎矛。这两件兵器都是从黑狼帮手里收缴的，铁匠已经检查过锤头和矛杆。"
    $ hide_all_chars("captain_img")
    show captain_img at left with dissolve
    captain "这两件还能用。您若缺一件备用兵器，就挑一件带上；余下的我分给卫兵。"
    hide captain_img with dissolve
    call screen campaign_equipment_choice
    $ ch1_bandit_equipment_choice = _return
    if ch1_bandit_equipment_choice in ("iron_mace", "hunting_spear"):
        $ _campaign_delivery = deliver_story_items("blackwolf_armory", "从军械库领用的缴获兵器", {ch1_bandit_equipment_choice: 1})
        if _campaign_delivery == "pending":
            "你已经挑好了兵器，行囊却偏偏塞不下。雷恩让人先记在你的名下，免得清点时又分给别人，等你整理好行装再来取。"
        else:
            "雷恩让人把你选的兵器放在行囊旁，另一件送回军械库。你可以出发前再决定是否换上。"
    else:
        "你让雷恩把两件兵器都交给卫队，自己仍用原来的装备。"
    return

screen campaign_equipment_choice():
    modal True
    zorder 140
    add Solid("#050a10c8")
    fixed:
        pos (120, 60)
        xysize (1040, 600)
        add "images/battle/supplies-panel-v2.png" xysize (1040, 600)
        text "军械库领用" pos (44, 25) size 30 color "#e2dccf"
        text "收缴兵器已检修，可选一件随行。" pos (44, 100) size 20 color "#b6b9b6"
        for _index, _weapon in enumerate(("iron_mace", "hunting_spear")):
            fixed:
                pos (44 + 280 * _index, 146)
                xysize (260, 340)
                add Solid("#14212a9c")
                add get_item_art(_weapon) xysize (160, 160) fit "contain" xalign 0.5 ypos 12
                text items_database[_weapon]["name"] xalign 0.5 ypos 181 size 26 color "#e2dccf"
                text ("伤害 +8\n破甲 +15" if _weapon == "iron_mace" else "伤害 +6 · 命中 +12\n首回合先手") xalign 0.5 ypos 228 size 18 color "#d0ba91" text_align 0.5
        text "备用兵器" pos (662, 106) size 23 color "#e2dccf"
        text "领取后在背包中自行装备。\n未选的兵器交由卫队分配。" pos (662, 165) size 19 color "#b6b9b6"
        textbutton "领用铁锤" style "battle_preview_primary" pos (662, 294) xysize (327, 50) action Return("iron_mace")
        textbutton "领用猎矛" style "battle_preview_primary" pos (662, 364) xysize (327, 50) action Return("hunting_spear")
        textbutton "留给卫队" style "battle_preview_secondary" pos (662, 535) xysize (327, 44) action Return("garrison")
