## The commission occurs in the council; its existing result is reported later.
default ch1_mercenary_reported = False
default ch1_bandit_reported_plan = ""
default ch1_bandit_equipment_choice = None

label ch1_mercenary_campaign_report:
    if ch1_exp_bandit_plan != "mercenary" or ch1_mercenary_reported:
        return
    $ ch1_mercenary_reported = True
    $ hide_all_chars()
    "你翻到铁匠峡谷的剿匪回报。灰鸦接下委托后，三天内带回了十二颗人头，其中一颗是黑狼帮匪首的。"
    "艾登堡的卫队没有伤亡，佣金已从先前拨出的款项中结清。商路重新通行，沿途关卡又有税款入账。"
    return

label ch1_bandit_campaign_report:
    if ch1_bandit_reported_plan or ch1_exp_bandit_plan not in ("military", "negotiate", "ambush"):
        return
    $ hide_all_chars()
    if ch1_exp_bandit_plan == "military":
        "雷恩的回报附在巡防记录后面。卫队先封住峡谷，再沿侧面的山路设哨；匪徒试着运粮进洞时，被守在路口的人截住了。"
        "围困并没有像你在晨会上说的那样立刻奏效。雷恩继续守着出入口，直到洞里的人肯放下兵器出来。匪首被押回城堡，收缴的兵器则送进了军械库。"
    elif ch1_exp_bandit_plan == "negotiate":
        "招安的名册已经送回来。使者往返谈过条件，愿意离开黑狼帮的人先交出兵器，再到城堡登记；卫队没有按你当初的估算，把所有人直接编成士兵。"
        "雷恩逐一核查退伍者的经历，愿意耕作的人则由村长安排到荒地。免税期限写进了登记簿。匪首没有接受招安，带着仍愿跟随他的人离开了矿洞，北路的巡逻还不能撤。"
    else:
        "格雷伯爵的商队抵达前，雷恩先与管事核过行程，把真正的粮车留在驿站，用空车载着伏兵走原路。赶车的人也换成了卫队中熟悉牲口的老兵。"
        "黑狼帮离开峡谷来截车，撞上了藏在车里的士兵。雷恩带另一队从侧翼堵路，匪首被擒后，其余人丢下兵器逃进林中。商队随后通过，卫队仍留人在岔路搜索逃散的匪徒。"
    $ ch1_bandit_reported_plan = ch1_exp_bandit_plan
    return

label ch1_campaign_equipment:
    if ch1_bandit_reported_plan not in ("military", "negotiate", "ambush") or ch1_bandit_equipment_choice is not None:
        return
    $ hide_all_chars()
    "出发前，雷恩让人从军械库送来一柄铁锤和一支猎矛。它们都是处理黑狼帮时收缴的兵器，铁匠已检查过锤头和矛杆。"
    $ hide_all_chars("captain_img")
    show captain_img at left with dissolve
    captain "这两件还能用。您若缺一件备用兵器，就挑一件带上；余下的我分给卫兵。"
    hide captain_img with dissolve
    call screen campaign_equipment_choice
    $ ch1_bandit_equipment_choice = _return
    if ch1_bandit_equipment_choice in ("iron_mace", "hunting_spear"):
        $ _campaign_delivery = deliver_story_items("blackwolf_armory", "从军械库领用的缴获兵器", {ch1_bandit_equipment_choice: 1})
        if _campaign_delivery == "pending":
            "你选定了兵器，行囊却已装满。雷恩让人记在你的名下，等你整理好行装再取。"
        else:
            "雷恩让人把你选的兵器放在行囊旁，余下的送回军械库。是否换用它，你还可以再掂量。"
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
