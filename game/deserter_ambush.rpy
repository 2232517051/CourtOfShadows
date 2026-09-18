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
    _deserter_choice["success"]["narration"] = "你挡住了面前的逃兵，赶来的随从将他按倒在地。灌木丛中的同伙也被挡回沟边，陆续丢下兵器。\n\n随从收拢俘虏，替受伤的人包扎。你留下人手看管他们，叫其余人把道路清出来。随从收起那把匕首，留给你作备用武器。"
    _deserter_choice["failure"] = {
        "narration": "你没能挡住他的进攻。随从赶来将你护在中间，边打边退，直到逃兵不再追赶。\n\n队伍停在一段开阔路面上。有人去找走散的马匹，其余人守住两头，等你处理伤口。",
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
    "你让随从留意灌木丛，走近查看。地上的人忽然撑起身，藏在身下的匕首朝你挥来。你退开一步，握住兵器；身后已经响起随从与其他逃兵交手的声音。"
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
