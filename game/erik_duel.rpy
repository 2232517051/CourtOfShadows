## The travelling knight's challenge uses equipment and played outcomes.
default erik_duel_outcome = None

init 30 python:
    ENEMY_DATABASE["erik"] = dict(ENEMY_DATABASE["cedric"],
        name="埃里克·布雷格", desc="布雷格家的三子 · 点到为止",
        hp=95, attack=31, defense=13, dodge=12, crit=8,
        has_shield=False, ai="aggressive",
        loot_desc="埃里克收回长剑，承认落败。",
        duel_result_text={
            "victory": "埃里克退开两步，垂下长剑，向你行礼。",
            "defeat": "你示意停手，埃里克随即收住长剑。",
            "retreat": "你退出交锋，埃里克收起长剑。",
        })
    _erik_choices = _random_events["duel_challenge"]["choices"]
    for _index in (0, 2):
        _erik_choices[_index]["duel_label"] = "erik_duel_fight"
        _erik_choices[_index]["stat_req"] = None
    _erik_choices[0]["text"] = "接受决斗，亲自迎战"
    _erik_choices[2]["text"] = "提出赌注，再与他交锋"
    _erik_choices[0]["success"]["narration"] = "埃里克收住长剑，退开两步。你也停下了进攻。\n\n他喘匀了气，向你行礼：「好，名不虚传。日后若有需要，布雷格家愿为你效力。」\n\n随从牵来坐骑，你们各自收拾行装。"
    _erik_choices[0]["failure"]["narration"] = "你示意停手，埃里克把长剑垂在身侧。\n\n「今日就到这里吧。」他看了看你的随从，没有再说下去，转身去牵自己的马。"
    _erik_choices[2]["success"]["narration"] = "埃里克收回长剑，承认自己输了。你让随从记下开打前议定的条件：布雷格家与艾登堡签订贸易协定，三年内粮食半价供应。\n\n他接过记录，重新看了一遍，点头应下。你收好这份约定，让随从随后办理文书。"
    _erik_choices[2]["failure"]["narration"] = "你停下交锋，依照开打前的约定，让随从牵来那匹作为赌注的好马。\n\n埃里克接过缰绳，拍了拍马颈：「你肯认这笔账，我记着。」他向你告辞，带着马离开了。"

label erik_duel_fight:
    $ renpy.dynamic("_erik_previous_music")
    $ _erik_previous_music = renpy.music.get_playing()
    $ combat_result = None
    $ erik_duel_outcome = None
    $ hide_all_chars()
    if _re_choice_idx == 2:
        "你们先说定赌注：你胜，布雷格家便与艾登堡签订贸易协定，三年内粮食半价供应；你败，就交出随行的一匹好马。埃里克答应下来，叫随从把坐骑牵到路旁。"
    "你让随从留出空地，检查了一遍行装。双方约定点到为止，认输便停手，不用药剂或烟雾弹。"
    label .retry:
    call combat_with_preview("erik", "erik_duel") from _call_erik_playable_duel
    if combat_result not in ("victory", "defeat", "retreat"):
        jump .retry
    $ erik_duel_outcome = combat_result
    if _erik_previous_music:
        $ renpy.music.play(_erik_previous_music, fadein=1.0)
    else:
        stop music fadeout 1.0
    return
