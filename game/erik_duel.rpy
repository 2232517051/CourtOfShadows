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
    _erik_choices[0]["success"]["narration"] = "埃里克终于收住长剑，退开两步。你停下进攻，心里颇为痛快，等着这位主动挑战的骑士开口。\n\n他喘匀了气，向你行礼：「好，名不虚传。日后若有需要，布雷格家愿为你效力。」\n\n你谢过他的好意，记下布雷格家的名字。随从牵来坐骑时，你仍有些得意，觉得这场比试倒也值得。"
    _erik_choices[0]["failure"]["narration"] = "你只好示意停手。方才还想赢下这场比试，如今连气都没喘匀，脸上更有些挂不住。埃里克把长剑垂在身侧。\n\n「今日就到这里吧。」他看了看你的随从，没有再说下去，转身去牵自己的马。"
    _erik_choices[2]["success"]["narration"] = "埃里克收回长剑，承认自己输了。你让随从记下开打前议定的条件：布雷格家与艾登堡签订贸易协定，三年内粮食半价供应。\n\n他接过记录，重新看了一遍，点头应下。三年的半价粮食，你越想越觉得这场赢得值。眼下毕竟只是约定，你让随从收好记录，随后办理文书，别把好不容易赢来的条件耽搁了。"
    _erik_choices[2]["failure"]["narration"] = "你输了，只好叫随从牵来作赌注的那匹好马。看着它走到埃里克身边，你又有些后悔把话说得太满，可开打前议定的条件，总不能现在赖账。\n\n埃里克接过缰绳，拍了拍马颈：「你肯认这笔账，我记着。」他向你告辞，带着马离开了。"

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
