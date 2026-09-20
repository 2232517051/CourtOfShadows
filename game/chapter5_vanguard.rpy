## Resolve the lord's close fight separately from the army's scouting action.
default ch5_vanguard_outcome = None
default ch5_vanguard_bleeding = False
default ch5_vanguard_bandaged = False

init 30 python:
    ENEMY_DATABASE["royal_scout"] = dict(ENEMY_DATABASE["baron_soldier"],
        name="敌军斥候", desc="守着沟边的持剑斥候",
        difficulty="普通", hp=90, attack=19, defense=10, dodge=10,
        crit=7, stamina=100, has_shield=True,
        loot_power=(0, 0), loot_wealth=(0, 0), loot_reputation=(0, 0),
        loot_desc="你逼退了面前的斥候，可以回到队列。",
        defeat_stat_effects={})

init python:
    def ch5_bandage_vanguard():
        if store.combat_active or not store.ch5_vanguard_bleeding or store.ch5_vanguard_bandaged:
            return False
        if not remove_item("bandage", 1):
            return False
        store.ch5_vanguard_bandaged = True
        store.ch5_vanguard_bleeding = False
        store.combat_player_bleed_turns = 0
        store.combat_player_bleed_dmg = 0
        return True

label ch5_vanguard_fight:
    if ch5_vanguard_outcome is not None:
        return
    $ hide_all_chars()
    $ play_sound("audio/sfx/horse_gallop.ogg")
    "你带前锋赶到田边，斥候们退向排水沟。沟岸泡得松软，你勒住马，把缰绳交给身后的士兵，下马跟着步兵靠近。"
    "一名持剑斥候没有跟同伴退走。他贴着沟边举起小盾，挡住了你。雷恩正带人封住另一头，你得先应付眼前这个人。"
    label .retry:
    call combat_with_preview("royal_scout", "vanguard_skirmish") from _call_vanguard_personal_combat
    if combat_result not in ("victory", "defeat", "retreat"):
        jump .retry
    $ ch5_vanguard_outcome = combat_result
    $ ch5_vanguard_bleeding = combat_player_bleed_turns > 0
    $ change_rel("rel_captain", -12)
    $ hide_all_chars()
    if ch5_vanguard_outcome == "victory":
        $ change_stat("power", 5)
        $ change_stat("reputation", 3)
        "斥候退进沟里，转身追向撤走的同伴。你赢了这一场，还想再往前逼几步，回头却见己方队伍尚未聚拢，便叫身边的人停下。等雷恩收拢前锋，你们才一同返回。"
    elif ch5_vanguard_outcome == "retreat":
        "你退回步兵身后，让出沟边的位置。雷恩带人从侧面压过来，斥候不敢留下，跟着同伴撤走了。"
    else:
        "你已经挡不住他的剑，只能任由身后的士兵顶上来，扶自己退到田埂。刚才还想着亲手赶走这伙人，如今却得靠他们接应。你忍着难堪，看雷恩把前锋压过去，逼走沟边剩下的斥候。"
    $ hide_all_chars("captain_img")
    show captain_img at left with dissolve
    captain "大人，您追进那种地方，让后面的人怎么护住您？下次务必留在队列里。这话您嫌烦，我也得说。"
    $ hide_all_chars()
    call ch5_vanguard_aftercare
    $ log_decision("第五章", "前锋近战：" + {"victory": "击退斥候", "retreat": "退回队列", "defeat": "由士兵护回"}[ch5_vanguard_outcome])
    return

label ch5_vanguard_aftercare:
    if not ch5_vanguard_bleeding:
        return
    "回到马匹旁，你才发现伤口还在渗血。士兵替你牵着马，让你先处理伤口。"
    menu:
        "用绷带止血（消耗一卷，不消除重伤）" if has_item("bandage"):
            $ _vanguard_bandaged = ch5_bandage_vanguard()
            if _vanguard_bandaged:
                "你取出绷带，压住伤口缠紧，等渗出的血停住才重新握住缰绳。"
        "回后队找医师处理":
            "你按住伤口，让士兵陪你走回后队。医师清理伤处，换上干净的布；你等他包扎完，才让人把马牵来。"
            $ ch5_vanguard_bleeding = False
            $ combat_player_bleed_turns = 0
            $ combat_player_bleed_dmg = 0
    return
