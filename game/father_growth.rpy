# Childhood experience changes available Chapter 1 routes; no extra stat grants.
default father_growth_work = ""
default father_growth_alarm = ""
default ch1_growth_patrol_outcome = None

image bg growth_refuge_courtyard = Transform("images/bg_growth_refuge_courtyard.png", size=(1280, 720), fit="cover")

label growth_father_works:
    if father_growth_work:
        return
    scene bg castle_exterior with fade
    $ play_music("audio/music/castle_calm.ogg", fadein=1.0)
    "秋日的寒风卷起尘土，父亲卡尔牵着你检查城门外修缮中的道路。"
    "前方岔路口出现两条路径，一边是正在清理的排水沟，另一边是通往城堡侧门的隐秘小径。"
    "父亲询问你想先去哪里查看工程进度，等待你的选择。"
    menu:
        "检查排水沟细节":
            $ father_growth_work = "drain"
            "你蹲在沟边看工人清淤，浑浊的水流终于通畅，你帮忙递上铁锹。"
            "父亲蹲下身，用粗糙的大手擦去你脸颊上的泥点，眼神温和。"
        "跟随父亲走侧门":
            $ father_growth_work = "gate"
            "你跟随父亲走过狭窄小路，门房向你展示侧门特殊的开启方式。"
            "你仔细记住路旁作为标记的石刻图案，确保下次能独自找到这里。"
    scene bg great_hall with dissolve
    "父亲侧耳听着你关于泥坑与石块的稚嫩描述，嘴角噙着笑意微微点头，而母亲则适时将一碗冒着热气的浓汤推到你面前，氤氲的雾气瞬间模糊了窗外渐暗的暮色。"
    return

label growth_father_alarm:
    if father_growth_alarm:
        return
    scene bg growth_refuge_courtyard with fade
    $ play_music("audio/music/battle_prepare.ogg", fadein=1.0)
    play sound "audio/sfx/bell_toll.ogg"
    "十一岁那年，你在庭院练习木剑，突然听到刺耳的警钟声响彻天空。"
    "父亲告知城外出现劫掠者，卫兵即将出发接应村民。"
    "你将木剑放回架上，父亲让你选择去门房传消息或照看进城的孩子。"
    menu:
        "去门房传递消息":
            $ father_growth_alarm = "messages"
            "门房神色慌张地委托你，告知父亲仍有村民滞留在进城路上。"
            "父亲听罢并未立刻下令关门，而是站在墙头等待。直到最后一名村民安全进内，他才示意守卫落下厚重的城门。"
        "照看避难的孩童":
            $ father_growth_alarm = "children"
            "你注意到角落里的孩子惊慌失措，引导他们远离进城马车，躲进院子深处。"
            "你安抚着哭泣的幼童，直到他们安静下来，确保没有人在混乱中受伤。"
    $ play_music("audio/music/castle_calm.ogg", fadein=1.0)
    scene bg great_hall with dissolve
    "父亲平安归来，先确认你是否安好，再听你汇报下午所承担的任务。"
    "守军已赶退劫掠者，父亲与你约定明日继续练剑，木剑仍静静挂在架上。"
    return

label growth_village_memory:
    if father_growth_work == "drain":
        $ hide_all_chars()
        "老妇人抱怨路面破损，你看着泥泞想起六岁时随父亲清理排水沟的往事。"
        "你决定安排修路时一并检查排水系统，从根源解决积水问题。"
        "两名卫兵点头记录你的指令，艾琳娜在一旁静静注视你的决断。"
    elif father_growth_work == "gate":
        $ hide_all_chars()
        "老妇人抱怨路面时，你脑海中浮现父亲带你走村庄通往城堡侧门小路的画面。"
    return

label growth_first_patrol:
    if ch1_growth_patrol_outcome is not None:
        return
    scene bg forest_path with dissolve
    $ play_music("audio/music/battle_prepare.ogg", fadein=1.0)
    "队伍由你、艾琳娜及两名卫兵组成，共四人前行，前方路口却有三名劫匪拦截。"
    "头目手持战斧居中而立，两名同伙分列两侧，而你们身后通往村庄的退路依然畅通。"
    label .choose:
    menu:
        "正面迎战劫匪":
            "你锁定持斧头目，准备正面应对，卫兵则分散牵制两侧同伙。"
            "艾琳娜迅速退至后方安全处，确保不会卷入近身肉搏。"
            call combat_with_preview("bandit", "road_bandits") from _call_growth_patrol_combat
            if combat_result not in ("victory", "defeat", "retreat"):
                jump .choose
            $ ch1_growth_patrol_outcome = combat_result
            $ hide_all_chars()
            if combat_result == "victory":
                "头目在交锋中败退，带领其余同伙仓皇撤离现场。"
                "卫兵收起地上遗落的钱币，确认威胁解除后整理装备。"
                "四人沿着原路返回城堡，沿途平静，只有风声相伴归途。"
            elif combat_result == "defeat":
                "你受创败退，卫兵及时救下你，并与艾琳娜一起撤回村庄。"
                "巡逻队随后抵达，护送你们返回城堡，途中未进行紧急医治。"
                "尽管带伤，你仍保持清醒，准备参加接下来的晚宴。"
            else:
                "卫兵组成防线掩护你撤回村庄，艾琳娜紧随其后保持队形。"
                "你们在接应下安全返回城堡，结束这次惊险的巡视。"
        "绕行侧门小路" if father_growth_work == "gate":
            $ ch1_growth_patrol_outcome = "gate"
            "鉴于匪徒已察觉你们的存在，强行通过已无可能，你们决定先沿来路退回，卫兵全程戒备。"
            "抵达岔口后，你们改走侧门小路，匪徒未再追击，队伍最终安全抵达城堡。"
        "退回村庄借掩护" if father_growth_alarm == "children":
            $ ch1_growth_patrol_outcome = "cover"
            "你想起儿时带领避难者远离马车的经验，指引同伴撤入村庄院落。"
            "村民迅速协助关闭大门，将劫匪隔绝在外，形成临时安全区。"
            "你们在墙内等待巡逻队接应，准备随后一同返回城堡。"
        "遣村民向城堡求援" if father_growth_alarm == "messages":
            $ ch1_growth_patrol_outcome = "signal"
            "你忆起童年传信，托村民向城堡求援。自己留守守护同伴，直至巡逻队抵达。护送途中，你紧握残存的勇气。"
        "退回村庄求援":
            $ ch1_growth_patrol_outcome = "wait"
            "四人选择退回村庄，暂时避开劫匪锋芒，等待正规巡逻队支援。"
            "时间在等待中流逝，直到天色完全黑透，才等到护送队伍到来。"
            "你们在村民的注视下，跟随巡逻队缓缓返回城堡大门。"
    scene bg castle_exterior_night with dissolve
    $ play_music("audio/music/castle_calm.ogg", fadein=1.0)
    # Treat combat bleeding on arrival, preserving persistent injury levels.
    if ch1_growth_patrol_outcome in ("victory", "defeat", "retreat") and combat_player_bleed_turns > 0:
        "回堡后，医师替你清理伤口，换上干净的布。血止住了，你仍得让伤处慢慢恢复。"
        $ combat_player_bleed_turns = 0
        $ combat_player_bleed_dmg = 0
    "回到城堡后，你吩咐卫兵将出事路段情况汇报给雷恩。"
    "你要求巡逻队此后重点留意该区域，以防类似事件重演。"
    "卫兵领命而去，脚步坚定地走向指挥室传达你的指令。"
    return

