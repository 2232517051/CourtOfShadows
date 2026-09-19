## A temporary practice kit; real inventory and equipment are never exchanged.
default captain_training_outcome = None

init 30 python:
    ENEMY_DATABASE["captain_training"] = dict(ENEMY_DATABASE["cedric"],
        name="雷恩", desc="卫队长 · 木剑训练", difficulty="训练",
        hp=85, attack=24, defense=9, dodge=8, crit=4,
        has_shield=False, ai="balanced",
        loot_desc="雷恩收住木剑，结束了这一轮训练。",
        duel_result_text={
            "victory": "雷恩退开一步，放低木剑，承认这一轮你赢了。",
            "defeat": "雷恩收回木剑，示意你歇一歇。",
            "retreat": "你示意停手，雷恩随即收住木剑。",
        })

init python:
    def captain_training_active():
        return store.combat_visual_scene == "captain_training"

    def captain_training_stats():
        penalties = get_injury_penalties()
        p = max(0, store.power + penalties.get("power", 0))
        i = max(0, store.intrigue + penalties.get("intrigue", 0))
        practiced = store.prologue_study_focus == "sword"
        return dict(attack=max(1, int(p * .6 + i * .2) + 4 + (6 if practiced else 0)),
            defense=max(0, int(p * .3 + store.faith * .2)),
            dodge=max(0, min(80, int(i * .4 + store.reputation * .1) + penalties.get("dodge", 0))),
            crit=max(0, min(60, int(i * .3))), max_hp=max(50, int(100 + p * .5)),
            accuracy=8 if practiced else 0, armor_break=0, first_strike=False)

label captain_training_fight:
    $ renpy.dynamic("_training_music")
    $ _training_music = renpy.music.get_playing()
    $ captain_training_outcome = None
    $ hide_all_chars()
    label .retry:
    call combat_with_preview("captain_training", "captain_training") from _call_captain_training_combat
    if combat_result not in ("victory", "defeat", "retreat"):
        jump .retry
    $ captain_training_outcome = combat_result
    if _training_music:
        $ renpy.music.play(_training_music, fadein=1.0)
    else:
        stop music fadeout 1.0
    scene expression "images/battle/training-yard-v1.png" with dissolve
    return
