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
            "你把伤兵名册交给她，低头时，头上的伤又疼了起来。你只好扶住车沿等医官，心里却还惦记着那些尚未找到的人，不知下一批送回来的人里有没有他们。"
        elif injury_body:
            "你把名册交给她，慢慢坐到车旁。胸腹一阵疼痛，你还想撑着起来看看伤兵，却被医官拦住，只好先坐稳。那些没核实的名字仍挂在心上。"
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
        "她接着核对名册，遇到认不清的字，便念给你听。你一项项答复，总算不用坐在这里干着急。等医官处理完伤处，你便叫人扶自己起来，想再看看刚送回来的伤兵。"
    else:
        if elena_romance:
            elena "你没受伤？"
            $ hide_all_chars("player_char_img")
            show player_char_img at left with dissolve
            player "没有。"
            $ hide_all_chars()
            "她仍不放心，走近把你仔细看了一遍，才握住你的手。你回握了一下，原想让她安心，她却没有立刻松开。过了一会儿，她才接过名册。"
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
