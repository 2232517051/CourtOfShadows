## 只记录玩家实际作出的选择。旧档没有记录时保留空值，不猜测旧路线。
default court_aid_choice = ""
default court_tax_months = 0
default court_aid_received = False
default court_pact_reviewed = False
default court_report_choice = ""
default court_report_reply_seen = False
default court_garrison_status = ""
default court_break_known = False
default ch5_preparation_priority = ""
default ch5_preparation_reviewed = False

label court_aid_receipt:
    if not court_aid_choice or court_aid_received:
        return
    $ hide_all_chars()
    "离开王宫前，你按照侍从的指引去了库房。王后的拨款文书已经送到了，书记员便请你先清点金币和军械，确认无误后再在收据上签名。"
    if court_aid_choice == "reputation":
        "一千五百枚金币，三百五十套军械，数目与王后答应的一样。你清点完毕，便安排车队先行送回艾登堡。想到卫队能用上这批军械，你很想早些回去，和雷恩商量该如何加强城防。"
    else:
        "一千枚金币，三百套军械。你留下收据的副本，安排车队先行送回艾登堡。有了这批军械，雷恩就能为卫队补充装备。你盼着早日回去，亲眼看看士兵们换上新装备的样子。"
    if court_tax_months:
        "减免贡款的文书也在其中，期限是[court_tax_months]个月。你仔细核对了减免的起止日期，才把它和拨款收据放在一起。"
    if court_aid_choice == "garrison":
        "不过，你没有在库房拿到那五百名士兵的调令，便请侍从帮忙询问。这才得知，调令会直接送给蒙塔古伯爵，何时出兵、在哪里驻扎，都由他安排。既然还没有确切的消息，你便记下经手人的名字，准备回去后继续询问派兵的进展。"
        $ court_garrison_status = "ordered"
    $ court_aid_received = True
    return

label court_pact_followup:
    if not court_aid_received or court_pact_reviewed:
        return
    $ hide_all_chars()
    "奥尔德里克带着王都的拨款收据在大厅门外等你，还有一份北方军情报告，需要你过目签字。"
    "送回来的款项和军械已经登记入账，雷恩也核对过了清单，数目没有差错。得知这批军械已经运到，你想尽快和雷恩商量分配的办法，让守军早些用上。"
    if court_tax_months:
        "减免贡款的期限写着[court_tax_months]个月。账房已将减免的贡款留作军饷和修缮城堡的费用。"
    if court_break_known:
        "不过，你营救王子的事已经传开，奥尔德里克因此扣下了原本准备送往王都的军情报告，没有交给信使。"
        if court_tax_months:
            "奥尔德里克担心王后会撤销减免贡款的决定。省下的钱虽然还在，但筹划以后的开支时，已经不能指望她继续免税了。"
        $ court_report_choice = "broken"
        if court_aid_choice == "garrison":
            $ court_garrison_status = "hostile"
            "至于王后答应派来的五百名士兵，如今也不能指望他们接应了。蒙塔古正带着王后军北上，雷恩因此把南面的道路重新列入了警戒范围。"
        "你让他留下这份报告。王后原本指望你用这批军械替她牵制男爵，如今你却救走了王子。你知道她不会就此罢休，可你也不打算把军械还给她。"
    else:
        if court_aid_choice == "garrison":
            $ court_garrison_status = "royal_command"
            "蒙塔古的回信说，那五百人已经编入他北上的军队，不再单独驻防。你原本指望这五百人在附近接应，如今他们却随大军一同北上，仍然只听蒙塔古的命令。"
            "你让雷恩另派人去确认他们的位置。可伯爵是否愿意派兵相助，还没有个准信。你得先做好他们不会来支援的准备。"
        "报告里列着北方军队的动向。你收了王后的援助，也答应过按月送去军情，本该履行约定。可如今两军正向艾登堡逼近，她会不会利用这份情报对付艾登堡？你还不知道她的打算，不敢轻易把报告交出去。"
        menu:
            "履行约定，送出已经核实的北方军情":
                $ court_report_choice = "sent"
                $ change_rel("rel_queen", 3)
                "你删去尚未证实的传闻，签下名字，让信使把报告交给王后的联络人。你还不能确定王后会如何对待艾登堡，但至少这一次，你决定履行按月送去军情的约定。"
            "暂缓递交，先等两军说明来意":
                $ court_report_choice = "withheld"
                $ change_rel("rel_queen", -3)
                "你只让信使带去一封简短的信，说明军情报告将延后送达。奥尔德里克问你准备什么时候补送，你却没有定下日期。毕竟两支军队已经到了家门口，你得先弄清他们准备怎样对待艾登堡，才能决定何时递交报告。"
    $ court_pact_reviewed = True
    $ hide_all_chars()
    return

label court_report_reply:
    if court_report_reply_seen or court_report_choice not in ("sent", "withheld"):
        return
    $ hide_all_chars()
    if court_report_choice == "sent":
        "军议开始前，奥尔德里克把王室联络人寄回的收条交给你。收条上盖着王室的印章，确认军情报告已经送达。可你仍不知道王后准备如何对待艾登堡，心里的担忧也就没有消除。"
    else:
        "军议开始前，奥尔德里克交给你一封王室联络人的来信。对方已经收到你的解释，却仍催促你补送军情报告，还特意提起王室此前交付的援助。"
        "你让奥尔德里克留下信件，并告诉他，延期是你的决定，不必替你承担责任。眼下还是要先和大家商议，如何应对城外的军队。"
    $ court_report_reply_seen = True
    return

label ch5_preparation_followup:
    if not ch5_preparation_priority or ch5_preparation_reviewed:
        return
    $ hide_all_chars()
    if ch5_preparation_priority == "scouts":
        "你让雷恩先说说斥候带回的消息。前几天派出去的人已经查清北面几条道路的情况，也标出了敌军骑兵可能绕到侧翼的位置。"
        "城墙上的守军还没有补齐，你仍担心人手不够。不过，有了斥候查明的路线，安排伏兵时就能避开敌军骑兵可能经过的地方，撤退也能少些危险。"
    elif ch5_preparation_priority == "walls":
        "雷恩告诉你，损坏的箭垛已经修好，箭束和滚石也已分送到各段城墙。想到守军不必再冒着敌人的箭矢穿过缺口，你稍稍安心了一些。"
        "雷恩建议让弓手轮换上阵，并安排人接替受伤的守军。你让他事先拟好轮换名单，免得交战时才匆忙调派人手。"
    elif ch5_preparation_priority == "evacuation":
        "奥尔德里克先向你说明村民的安置情况。行动不便的老人也陆续接进了城，村民带来的粮食和牲畜都登记在各户名下，免得日后认领时发生争执。"
        if built_granary:
            "粮仓里的存粮暂时够用，城里却没有那么多住处。你让他先安顿老人和孩子，再安排有余力的村民帮忙运粮、送水。那些进城时还满脸惊慌的人，如今也开始主动问能做些什么。"
        else:
            "存粮仍然紧张。你让他把每天发出的口粮记清楚，先照顾老人和孩子。安置这么多村民并不容易，但你还是庆幸自己及早派人接应，没有让他们留在村里等敌军到来。"
        "既然村民已经集中安置，雷恩便召回了先前在城外寻找零散住户的巡逻兵，让他们回到各自的岗位。"
        $ ch5_exp_defender_bonus += 3
    $ ch5_preparation_reviewed = True
    return
