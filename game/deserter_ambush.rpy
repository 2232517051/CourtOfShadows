## Approaching the apparent casualty now leads to an actual personal fight.
default deserter_ambush_outcome = None

init 30 python:
    ENEMY_DATABASE["deserter"] = dict(ENEMY_DATABASE["bandit"],
        name="持匕首的逃兵", desc="伏在路旁、假装受伤的士兵",
        difficulty="普通", hp=85, attack=22, defense=8, dodge=12,
        crit=8, stamina=90, has_shield=False,
        loot_power=(0, 0), loot_wealth=(0, 0), loot_reputation=(0, 0),
        loot_desc="你逼退了持匕首的逃兵，随从正赶来接应。")
    _deserter_choice = _random_events["deserter_ambush"]["choices"][1]
    _deserter_choice["battle_label"] = "deserter_ambush_fight"
    _deserter_choice["aftercare_label"] = "deserter_ambush_aftercare"
    _deserter_choice["success"]["narration"] = "你挡住了面前的逃兵，赶来的随从将他按倒在地。灌木丛中的同伙也被挡回沟边，陆续丢下兵器。\n\n眼前这个人方才还装伤求救，此刻却真成了俘虏，你看着仍觉得恼火。随从替伤者包扎，你留下人手看管俘虏，叫其余人清出道路。随从收起那把匕首，留给你作备用武器。"
    _deserter_choice["failure"] = {
        "narration": "你没能挡住他的进攻。随从赶来将你护在中间，边打边退，直到逃兵不再追赶。\n\n队伍停在开阔的路面上，你才敢回头看。原想救人，结果险些把自己赔进去，实在令人懊恼。有人去找走散的马匹，其余人守住两头，等你处理伤口。",
        "effects": [],
    }
    _deserter_choice["retreat"] = {
        "narration": "你退回随从身边，示意他们一同撤开。逃兵还占着路旁的沟壑，你们没有再靠近，收拢队伍后另寻道路。",
        "effects": [],
    }

label deserter_ambush_fight:
    $ renpy.dynamic("_deserter_previous_music")
    $ _deserter_previous_music = renpy.music.get_playing()
    $ deserter_ambush_outcome = None
    $ combat_result = None
    $ hide_all_chars()
    "你让随从留意灌木丛，走近想看看他伤在哪里。地上的人却猛地撑起身，藏在身下的匕首直朝你挥来。你惊怒之下往后退去，哪还看不出自己上了当。"
    if equipped_weapon is None:
        "你侧身退开，手里没有兵器可以挡住刀刃，只能盯住他的匕首。身后已经响起随从与其他逃兵交手的声音。"
    else:
        "你退开一步，握住兵器。身后已经响起随从与其他逃兵交手的声音。"
    label .retry:
    call combat_with_preview("deserter", "deserter_ambush") from _call_deserter_personal_combat
    if combat_result not in ("victory", "defeat", "retreat"):
        jump .retry
    $ deserter_ambush_outcome = combat_result
    if combat_result == "victory":
        $ deliver_story_items("deserter_dagger", "逃兵被俘后收缴的匕首", {"dagger": 1})
    if _deserter_previous_music:
        $ renpy.music.play(_deserter_previous_music, fadein=1.0)
    else:
        stop music fadeout 1.0
    return

init python:
    def bandage_deserter_wound():
        if store.combat_active or store.combat_player_bleed_turns <= 0:
            return False
        if not remove_item("bandage", 1):
            return False
        store.combat_player_bleed_turns = 0
        store.combat_player_bleed_dmg = 0
        return True

label deserter_ambush_aftercare:
    jump roadside_battle_aftercare

label roadside_battle_aftercare:
    if combat_active or combat_player_bleed_turns <= 0:
        return
    $ hide_all_chars()
    "队伍停稳后，你松开按着伤口的手，衣料上又渗出血来。随从替你卸下行囊，让你坐到路边。"
    menu:
        "用绷带止血（消耗一卷，不消除重伤）" if has_item("bandage"):
            $ _deserter_bandaged = bandage_deserter_wound()
            if _deserter_bandaged:
                "你取出绷带压住伤口，让随从帮你缠紧。等血不再渗出，你才试着站起来。"
        "请随从帮忙处理":
            "随从找来干净的布，帮你按住伤处。队伍在路边等了一阵，待血止住，才扶你重新上马。"
            $ combat_player_bleed_turns = 0
            $ combat_player_bleed_dmg = 0
    return
