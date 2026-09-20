## Acknowledge both played-combat wounds and surviving crisis injuries.
label ch5_battlefield_care:
    $ hide_all_chars("elena_img")
    show elena_img at left with dissolve
    if injury_head or injury_body or injury_limb or crisis_injuries > 0:
        if elena_romance:
            elena "先让医官看看你。伤兵的名册我替你接着记。"
        else:
            elena "领主大人，医官就在后面。您去处理伤势，名册交给我。"
        $ hide_all_chars()
        if injury_head:
            "你把记着伤兵姓名的名册交给她。低头时，头上的伤处又疼起来，你扶住身旁的车沿，等医官过来。"
        elif injury_body:
            "你把名册交给她，慢慢坐到车旁。胸腹的伤处还在痛，医官让你别急着起身。"
        elif injury_limb:
            "你把名册交给她，让医官检查受伤的肢体。你试着活动了一下，仍然使不上力。医官让人把你的马牵到近处，免得你再来回走动。"
        else:
            "你把名册交给她，坐到医官身旁，让他检查尚未痊愈的伤处。"
        $ hide_all_chars("player_char_img")
        show player_char_img at left with dissolve
        player "还有人没找到。雷恩那边送来名字，先记下，别漏了。"
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "我知道。你坐稳，让他看完。"
        $ hide_all_chars()
        "她接着核对名册，遇到认不清的字，便念给你听。你一项项答复，等医官处理完，才叫人扶你起来。"
    else:
        if elena_romance:
            elena "你没受伤？"
            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "没有。"
            $ hide_all_chars()
            "她走近看了看你，确认你没有受伤，才握住你的手，接过名册。"
        else:
            elena "领主大人，需要叫医官过来吗？"
            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "我没受伤。让他先看伤兵。"
        $ hide_all_chars("elena_img")
        show elena_img at left with dissolve
        elena "雷恩还在清点人数。我去问下一批送回来的人叫什么。"
    hide elena_img with dissolve
    return
