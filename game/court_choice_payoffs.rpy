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
    "离开王宫前，你按侍从指的路去了库房。王后的拨款文书已经送到，书记员要你核对金币和军械，再在收据上签名。"
    if court_aid_choice == "reputation":
        "一千五百枚金币，三百五十套军械。你把多出的五十套也逐一核了数，安排车队先行送回艾登堡。刚才在大厅里说出口的保证，如今总算有了些底气。"
    else:
        "一千枚金币，三百套军械。你安排车队先行送回艾登堡，把收据的副本留下。这些东西足够让雷恩忙上一阵，也让你有些盼着早日回家。"
    if court_tax_months:
        "减免贡款的文书也在其中，期限是[court_tax_months]个月。你特意核过起止日期，才把它和拨款收据放在一起。"
    if court_aid_choice == "garrison":
        "库房没有那五百人的调令。侍从替你问过，回来说文书会送给蒙塔古伯爵，驻地和行军由他安排。你记下了经手人的名字，准备回去后继续催问。"
        $ court_garrison_status = "ordered"
    $ court_aid_received = True
    return

label court_pact_followup:
    if not court_aid_received or court_pact_reviewed:
        return
    $ hide_all_chars()
    "奥尔德里克在大厅门外等你。他带着王都的拨款收据，还有一份等你签署的北方军情。"
    "送回来的款项和军械已经入账，雷恩也核过了清单。你在王宫里费心谈下的援助，总算没有只留在纸上。"
    if court_tax_months:
        "减免贡款的期限写着[court_tax_months]个月。账房已按这份文书留出了钱，先付军饷和修缮的开支。"
    if court_break_known:
        "只是你营救王子的事已经传开。奥尔德里克把原本准备送往王都的军情抽了出来，没有交给信使。"
        if court_tax_months:
            "他也不敢再把免税文书当成保证。已经留在艾登堡的钱可以使用，往后的账却得另算；王后不会因为曾经盖过印，就继续优待一个救走囚犯的领主。"
        $ court_report_choice = "broken"
        if court_aid_choice == "garrison":
            $ court_garrison_status = "hostile"
            "那五百人的驻军承诺也不能再当作援助。蒙塔古如今带着王后军北上，雷恩已把南面的道路重新列入警戒范围。"
        "你让他把未寄出的报告留下。已经交来的军械不会替王后打仗，但你知道，她迟早会来追究这些东西的去向。"
    else:
        if court_aid_choice == "garrison":
            $ court_garrison_status = "royal_command"
            "蒙塔古的回信说，那五百人已经编入他北上的军队，不再单独驻防。你盼来的支援成了眼前这支大军的一部分，却仍不归你指挥。"
            "你让雷恩另派人去确认他们的位置。伯爵是否接应艾登堡，要等他明确答复，不能先把这五百人写进自己的兵力表。"
        "报告里列着北方军队的动向。你已经收了援助，这封信理应送出去；可如今两军正向艾登堡逼近，你又不愿让王后拿着自己的消息，替你决定该站在哪一边。"
        menu:
            "履行约定，送出已经核实的北方军情":
                $ court_report_choice = "sent"
                $ change_rel("rel_queen", 3)
                "你删去尚未证实的传闻，签下名字，让信使把报告交给王后的联络人。既然答应过，你愿意先把自己的这一份做到。"
            "暂缓递交，先等两军说明来意":
                $ court_report_choice = "withheld"
                $ change_rel("rel_queen", -3)
                "你让信使只带一封解释延期的短信。奥尔德里克问过什么时候补送，你没有定下日子——两支军队已经到了家门口，你得先弄清他们准备怎样对待艾登堡。"
    $ court_pact_reviewed = True
    $ hide_all_chars()
    return

label court_report_reply:
    if court_report_reply_seen or court_report_choice not in ("sent", "withheld"):
        return
    $ hide_all_chars()
    if court_report_choice == "sent":
        "军议开始前，奥尔德里克交来王室联络人送回的收条。北方军情已经送到，收条上盖着王室的印章。至于艾登堡接下来会得到怎样的待遇，这张纸没有保证。"
    else:
        "军议开始前，奥尔德里克交来王室联络人的催信。对方收到延期的解释，仍坚持要你补送军情，信里还提到了已经交付的援助。"
        "你让奥尔德里克把信留下，也让他知道，这次拖延是你自己的决定。今天军议上，大家得先谈清楚如何应对城外的军队。"
    $ court_report_reply_seen = True
    return

label ch5_preparation_followup:
    if not ch5_preparation_priority or ch5_preparation_reviewed:
        return
    $ hide_all_chars()
    if ch5_preparation_priority == "scouts":
        "你让雷恩先报斥候的消息。前几天派出去的人已经核清了北面几条进路，也指出了骑兵能够绕到侧面的地方。"
        "城墙上的人手还没有补齐，你看着地图，心里仍不踏实。至少下一次部署伏兵时，不必再猜敌人会从哪条路过来。"
    elif ch5_preparation_priority == "walls":
        "雷恩报过修缮的进度：损坏的箭垛已经补上，箭束和滚石也按各段城墙分好了。你花出去的钱，终于能在城头上看见了。"
        "他建议正面接敌时让弓手轮换射击，受伤的人能从墙后撤下。你让他把轮换的人手列出来，别等箭射上城头才临时找人。"
    elif ch5_preparation_priority == "evacuation":
        "奥尔德里克先报安置的进度。走得慢的老人也陆续接进了城，村民带来的粮食和牲畜各自登记，免得人一多就分不清归属。"
        if built_granary:
            "粮仓还能周转，困难在于住处。你让他先安顿老人和孩子，再把能够帮忙的人分去运粮、送水。那些进城时还满脸惊慌的人，如今也开始主动问能做些什么。"
        else:
            "存粮仍然紧张。你让他把每天发出的口粮记清楚，先照顾老人和孩子。安排很费工夫，但至少这一次，你不用等到敌军烧到村口，才问还有谁没撤出来。"
        "雷恩把留在城外寻找散户的巡逻兵收了回来。村民已经集中安置，这些人终于可以回到各自的岗位。"
        $ ch5_exp_defender_bonus += 3
    $ ch5_preparation_reviewed = True
    return
