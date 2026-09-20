## The investigation check finds evidence; this encounter resolves escape after an ambush.
default ch3_field_combat_outcome = None
default ch3_field_bleeding = False
default ch3_field_bandaged = False

init 20 python:
    ENEMY_DATABASE["forest_attacker"] = dict(ENEMY_DATABASE["ambush_attacker"],
        name="林中袭击者", desc="绕过卫兵，挡住你退向马匹的路",
        loot_power=(0, 0), loot_wealth=(0, 0), loot_reputation=(0, 0),
        loot_desc="袭击者退开了，你可以与卫兵一起撤出树林。")

    def ch3_field_bandage():
        if store.combat_active or not store.ch3_field_bleeding or store.ch3_field_bandaged:
            return False
        if not remove_item("bandage", 1):
            return False
        store.ch3_field_bandaged = True
        store.ch3_field_bleeding = False
        store.combat_player_bleed_turns = 0
        store.combat_player_bleed_dmg = 0
        return True

label ch3_field_escape:
    if ch3_field_combat_outcome is not None:
        return
    "马匹就在身后的林道旁，偏偏来人的刀挡住了退路。你忍住回头找雷恩的冲动；他还被另外两人缠着，等不了他来帮忙了。"
    $ combat_result = None
    label .fight:
    call combat_with_preview("forest_attacker", "forest_investigation") from _call_ch3_forest_combat
    if combat_result not in ("victory", "retreat", "defeat"):
        jump .fight
    $ ch3_field_combat_outcome = combat_result
    $ ch3_field_bleeding = combat_player_bleed_turns > 0
    $ set_mood("mystery")
    $ hide_all_chars()
    if ch3_field_combat_outcome == "victory":
        "你终于把袭击者逼退到树后，露出了通往马匹的空隙。雷恩带着士兵靠过来，催你先上马，自己守住林道口。直到黑衣人借雾退走，没有再追，你才敢把注意力从身后移开。"
    elif ch3_field_combat_outcome == "retreat":
        "你退到马匹旁，一名士兵替你挡下追来的刀，守在马旁，掩护你上马。雷恩随后带着其余人退出来，众人沿林道撤走。"
    else:
        "你没能挡住来人的刀。士兵赶过来将他逼开，扶你上马；你伏在鞍上抓紧缰绳，等雷恩收拢人手，一起退出树林。"
    "在林外停下后，雷恩不肯再让人折回去。你望着刚出来的林道，实在不甘心：失踪者没找到，交手的地方又被踩得一片凌乱，连原先的踪迹都难辨了。可刚才那几个人还藏在里面，你也无法保证再进去就能查到什么。"
    if ch3_field_bleeding:
        "伤口还在往外渗血。你解开行囊，身旁的士兵替你牵住马，让你腾出手来处理伤口。"
        menu:
            "用绷带止血（消耗一卷，不消除重伤）" if has_item("bandage"):
                $ _field_bandage_used = ch3_field_bandage()
                if _field_bandage_used:
                    "你取出绷带压住伤口，缠紧后试着活动了一下。伤处仍痛，血没有再渗出来。"
            "压住伤口，回堡处理":
                "你压着伤口，让士兵先牵马慢慢走。"
    $ log_decision("第三章", "林中调查：" + {"victory": "击退拦路者，未获实证", "retreat": "撤离伏击，未获实证", "defeat": "被卫兵救出，未获实证"}[ch3_field_combat_outcome])
    if ch3_field_bleeding:
        $ clear_weather()
        scene bg bedroom with dissolve
        "回堡后，医师替你清理伤口，换上干净的布。血止住了，你仍得让伤处慢慢恢复。"
        $ ch3_field_bleeding = False
        $ combat_player_bleed_turns = 0
        $ combat_player_bleed_dmg = 0
    return
