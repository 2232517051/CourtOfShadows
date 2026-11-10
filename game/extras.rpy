## ============================================================
## 权谋之庭 — 扩展系统
## extras.rpy
## 角色图鉴 / 决策日志 / 地图 / 收藏品 / 片尾字幕
## 章节统计 / New Game+ / 关键抉择倒计时 / 辅助功能
## ============================================================


################################################################################
## 1. 角色图鉴系统 (Character Codex)
################################################################################

init python:
    ## 角色百科数据: (id, 名称, 称号, 颜色, 简介, 详细背景)
    codex_characters = [
        ("aldric", "奥尔德里克", "艾登堡老管家", "#8b0000",
         "你父亲最信任的骑士，现在成为你的忠实守护者。",
         "奥尔德里克年轻时曾是王国最出色的骑士之一。三十年前，他救下了你的父亲，从此成为艾登堡最忠诚的仆从。\n\n他性格严肃但心地善良，对你既是管家也是长辈。他知道许多关于你父亲的秘密，但并非全部。\n\n「我曾发誓守护这座城堡，直到最后一刻。」"),

        ("elena", "艾琳娜", "王后密使", "#9370db",
         "伊莎贝拉王后派来的神秘侍女，身份成谜。",
         "艾琳娜表面上是王后派来协助新领主的侍女，但她的真实身份远不止于此。她精通礼仪、情报收集和宫廷政治。\n\n随着故事深入，她与你之间的关系可能超越主仆。她的忠诚到底属于王后还是你？\n\n「有些事情，只有亲眼看到才能相信。」"),

        ("bishop", "主教马修斯", "教区主教", "#ffd700",
         "掌管艾登堡教区的虔诚教士，拥有巨大的精神影响力。",
         "马修斯是一个真正的信徒，他相信信仰的力量可以解决一切问题。但他也是一个精明的政治家，深谙如何利用教会的权威。\n\n他与你的父亲关系密切，似乎知道一些关于暗百合的秘密。\n\n「上帝的旨意不可违背，但解读权在我们手中。」"),

        ("baron", "冯·哈根男爵", "邻境贵族", "#2f4f4f",
         "野心勃勃的邻境领主，觊觎你的铁矿和领地。",
         "冯·哈根男爵是一个典型的旧贵族——傲慢、贪婪、但并非愚蠢。他的领地比你的大三倍，军事力量也更强。\n\n他一直在等待机会吞并艾登堡，你父亲的死给了他这个机会。但如果你展现出足够的实力，他也可能成为盟友。\n\n「弱者没有谈判的资格。」"),

        ("captain", "队长雷恩", "卫队队长", "#4682b4",
         "忠诚的卫队长，你在军事上最可靠的依仗。",
         "雷恩是一个出身平民的军人，凭借出色的战斗技巧和忠诚晋升为卫队长。他对贵族政治不太感兴趣，但绝对忠于艾登堡。\n\n他训练有素、纪律严明，在士兵中有极高的威望。\n\n「剑比言辞更诚实。」"),

        ("queen", "伊莎贝拉王后", "一国之母", "#800080",
         "睿智而强势的王后，在国王体弱时实际掌控着王国。",
         "伊莎贝拉王后是一个真正的政治家。她聪明、果断、无情——但也公正。她推行的政策大多是为了王国的利益，尽管手段有时令人不寒而栗。\n\n她对你的态度取决于你是否有用。在她眼中，每个人都是棋子。\n\n「王冠的重量，不是每个人都承受得起。」"),

        ("prince", "弗雷德里克王子", "王国继承人", "#4169e1",
         "年轻的王子，与王后的关系微妙。",
         "弗雷德里克是国王唯一的儿子，但他与母亲伊莎贝拉的关系并不好。他认为王后的铁腕统治正在扼杀王国的活力。\n\n他年轻、理想主义，渴望改变。但他是否有足够的能力和智慧来实现他的抱负？\n\n「这个王国需要的不是更多的铁腕，而是更多的信任。」"),

        ("lily_master", "暗百合首领", "秘密组织领袖", "#2d1b4e",
         "遍布王国的地下组织首领，身份神秘莫测。",
         "暗百合是一个存在了数百年的秘密组织，他们的目标——或者说他们声称的目标——是守护王国的平衡。\n\n首领的真实身份鲜为人知，但他/她显然掌握着许多不为人知的秘密，包括你父亲死亡的真相。\n\n「在阴影中，我们守望着光明。」"),

        ("merchant_karl", "商人卡尔", "行商巨贾", "#d2691e",
         "精明的商人，控制着地区的贸易网络。",
         "卡尔是一个白手起家的商人，他的商队遍布王国各地。他不关心政治——除非政治影响到他的生意。\n\n他可以成为你最有价值的经济盟友，但他的忠诚只属于金币。\n\n「每个人都有价格，区别只是货币不同。」"),
    ]

    ## 角色解锁状态（首次对话即解锁）
    def is_codex_unlocked(char_id):
        return char_id in persistent.gallery_unlocked


screen character_codex():
    tag menu
    use game_menu(_("角色图鉴"), scroll="viewport"):
        vbox:
            spacing 16

            ## 标题
            hbox:
                spacing 8
                text "角色图鉴" size 26 color "#d4a942" font "msyh.ttf"

            $ _codex_unlocked = len([1 for cid, *_ in codex_characters if is_codex_unlocked(cid)])
            text "已解锁 [_codex_unlocked]/[len(codex_characters)] 位角色" size 14 color "#6a5e48"

            null height 10

            for char_id, char_name, char_title, char_color, char_brief, char_detail in codex_characters:
                $ _c_unlocked = is_codex_unlocked(char_id)

                frame:
                    xfill True
                    xpadding 20
                    ypadding 16
                    background Solid("#1a152840" if _c_unlocked else "#0f0d1a40")

                    if _c_unlocked:
                        button:
                            action Show("codex_detail", char_name=char_name, char_title=char_title, char_color=char_color, char_brief=char_brief, char_detail=char_detail, char_id=char_id)
                            xfill True
                            background None

                            hbox:
                                spacing 16
                                yalign 0.5

                                ## 角色头像框
                                frame:
                                    xsize 56
                                    ysize 56
                                    background Solid(char_color + "30")
                                    $ _cx_av = ui_avatar(char_id, 52)
                                    if _cx_av:
                                        add _cx_av xalign 0.5 yalign 0.5
                                    else:
                                        text char_name[0] xalign 0.5 yalign 0.5 size 26 color char_color font "msyh.ttf"

                                vbox:
                                    spacing 3
                                    text char_name size 20 color "#e0d8c8" font "msyh.ttf" bold True
                                    text char_title size 13 color "#8a7e60"
                                    text char_brief size 12 color "#6a5e48" xmaximum 550

                                ## 好感度
                                $ _codex_rel_var = "rel_" + ("aldric" if char_id == "aldric" else ("elena" if char_id == "elena" else ("bishop" if char_id == "bishop" else ("baron" if char_id == "baron" else ("captain" if char_id == "captain" else ("queen" if char_id == "queen" else ("prince" if char_id == "prince" else ("lily" if char_id == "lily_master" else ""))))))))
                                if _codex_rel_var:
                                    $ _codex_rel_val = getattr(store, _codex_rel_var, 0)
                                    vbox:
                                        xalign 1.0
                                        text "[_codex_rel_val]" size 16 color char_color bold True xalign 0.5
                                        text "好感" size 10 color "#6a5e48" xalign 0.5

                                $ _cx_arrow = ui_icon("ui_play", 18)
                                if _cx_arrow:
                                    add _cx_arrow xalign 1.0 yalign 0.5
                                else:
                                    text ">" xalign 1.0 yalign 0.5 size 16 color "#d4a94260"
                    else:
                        hbox:
                            spacing 16
                            yalign 0.5

                            frame:
                                xsize 56
                                ysize 56
                                background Solid("#0f0d1a")
                                ## 资源体检: 未解锁位由挂锁图标替代问号
                                $ _clk = ui_icon("ui_lock", 26)
                                if _clk:
                                    add Transform(_clk, matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.45)) xalign 0.5 yalign 0.5
                                else:
                                    text "？" xalign 0.5 yalign 0.5 size 26 color "#2a2040"

                            vbox:
                                spacing 3
                                text "？？？" size 20 color "#3a3040" font "msyh.ttf"
                                text "在游戏中遇到此角色后解锁" size 13 color "#2a2030"


## 角色详情弹窗
screen codex_detail(char_name="", char_title="", char_color="#d4a942", char_brief="", char_detail="", char_id=""):
    modal True
    zorder 250

    add Solid("#000000cc")

    frame:
        xalign 0.5
        yalign 0.5
        xpadding 40
        ypadding 30
        xminimum 650
        xmaximum 700
        background Solid("#0f0d1af5")

        vbox:
            spacing 12

            ## 标题
            hbox:
                spacing 12
                frame:
                    xsize 52
                    ysize 52
                    background Solid(char_color + "30")
                    $ _dt_av = ui_avatar(char_id, 48)
                    if _dt_av:
                        add _dt_av xalign 0.5 yalign 0.5
                    else:
                        text char_name[0] xalign 0.5 yalign 0.5 size 24 color char_color font "msyh.ttf"
                vbox:
                    text char_name size 28 color char_color font "msyh.ttf" bold True
                    text char_title size 15 color "#8a7e60"

            add Solid("#d4a94230") xsize 1.0 ysize 1

            ## 详细介绍
            viewport:
                xfill True
                ysize 300
                mousewheel True
                draggable True

                text char_detail size 16 color "#c8b890" line_spacing 6

            add Solid("#d4a94220") xsize 1.0 ysize 1

            ## 关闭按钮
            textbutton "关闭":
                xalign 0.5
                text_size 18
                text_color "#8a7e60"
                text_hover_color "#d4a942"
                action Hide("codex_detail")

    key "K_ESCAPE" action Hide("codex_detail")
    key "mouseup_3" action Hide("codex_detail")


################################################################################
## 2. 决策日志系统 (Decision Journal)
################################################################################

default _decisions = []

init python:
    ## 决策记录: 列表 of (章节, 选择描述, 结果简述)
    ## 在剧情中通过 log_decision() 记录
    ## 使用 default 变量，确保决策日志随存档保存/加载

    def log_decision(chapter, choice, result=""):
        """记录一个决策。用法： $ log_decision("第一章", "选择外交手段", "与男爵达成停战")"""
        store._decisions.append((chapter, choice, result))
        caption = choice + ("\n" + result if result else "")
        if not store.change_journal_entries or store.change_journal_entries[-1][1:3] != ("choice", caption):
            record_journal_choice(caption)

    def get_decisions():
        return store._decisions

    def get_decisions_by_chapter(ch):
        return [(c, choice, result) for c, choice, result in store._decisions if c == ch]

screen decision_journal():
    tag menu
    use game_menu(_("决策日志"), scroll="viewport"):
        vbox:
            spacing 16

            ## 标题
            hbox:
                spacing 8
                $ _hdr_jrnl = ui_icon("ico_scroll", 26)
                if _hdr_jrnl:
                    add _hdr_jrnl yalign 0.5
                else:
                    text "【卷】" size 24 color "#d4a942" yalign 0.5
                text "决策日志" size 26 color "#d4a942" font "msyh.ttf"

            $ _all_decisions = get_decisions()
            text "共 [len(_all_decisions)] 条决策记录" size 14 color "#6a5e48"
            textbutton journal_copy["title"] action Show("change_journal")

            null height 8

            if len(_all_decisions) == 0:
                frame:
                    xfill True
                    xpadding 24
                    ypadding 20
                    background Solid("#1a152840")
                    text "尚无决策记录。在游戏中做出选择后，你的每个重要决定都会被记录在这里。" size 16 color "#6a5e48" font "msyh.ttf"
            else:
                ## 按章节分组显示
                $ _chapters_seen = []
                for ch, choice, result in _all_decisions:
                    if ch not in _chapters_seen:
                        $ _chapters_seen.append(ch)

                for ch_name in _chapters_seen:
                    ## 章节标题
                    frame:
                        xfill True
                        xpadding 16
                        ypadding 8
                        background Solid("#d4a94210")
                        text ch_name size 18 color "#d4a942" font "msyh.ttf" bold True

                    $ _ch_decisions = get_decisions_by_chapter(ch_name)
                    for idx, (_c, _choice, _result) in enumerate(_ch_decisions):
                        frame:
                            xfill True
                            xpadding 20
                            ypadding 10
                            background Solid("#1a152820")

                            vbox:
                                spacing 4
                                hbox:
                                    spacing 8
                                    $ _g0 = ui_icon("ico_plus", 14)
                                    if _g0:
                                        add Transform(_g0, matrixcolor=TintMatrix("#d4a94280")) yalign 0.0 yoffset 2
                                    else:
                                        text "+" size 14 color "#d4a94280" yalign 0.0 yoffset 2
                                    text _choice size 16 color "#e0d8c8" font "msyh.ttf"
                                if _result:
                                    hbox:
                                        spacing 8
                                        text "  " size 14
                                        text "-> [_result]" size 13 color "#8a7e60"

            null height 16

            ## 提示
            frame:
                xalign 0.5
                xpadding 24
                ypadding 12
                background Solid("#1a152840")
                hbox:
                    spacing 6
                    $ _hint2 = ui_icon("ico_alert", 16)
                    if _hint2:
                        add _hint2 yalign 0.5
                    text "每个决策都影响着故事的走向和最终结局" size 14 color "#8a7e60" font "msyh.ttf" yalign 0.5


################################################################################
## 3. 地图系统 (Map)
################################################################################

init python:
    ## 地点数据: (id, 名称, 描述, x%, y%, 解锁章节, 图标)
    map_locations = [
        ("aidenburg", "艾登堡", "你的领地，一切故事的起点", 0.35, 0.55, None, "城"),
        ("border", "北方边境", "与冯·哈根男爵领地接壤的前线", 0.35, 0.18, "chapter1", "剑"),
        ("halenborg", "哈伦堡", "区域领主会议的举办地", 0.65, 0.40, "chapter2", "殿"),
        ("market", "哈伦堡集市", "繁华的商贸中心", 0.72, 0.50, "chapter2", "市"),
        ("forest", "黑暗密林", "暗百合的秘密据点所在", 0.20, 0.38, "chapter3", "林"),
        ("underground", "暗百合密室", "隐藏在地下的秘密组织总部", 0.22, 0.50, "chapter3", "穴"),
        ("church", "大教堂", "主教马修斯的教区中心", 0.50, 0.60, "chapter1", "堂"),
        ("capital", "王都", "王国的权力中心", 0.75, 0.25, "chapter4", "都"),
        ("palace", "王宫", "伊莎贝拉王后的宫殿", 0.80, 0.20, "chapter4", "宫"),
        ("garden", "宫廷花园", "王宫中宁静的花园", 0.85, 0.30, "chapter4", "园"),
        ("dungeon", "地牢", "阴暗的囚禁之所", 0.45, 0.72, "chapter4", "牢"),
        ("battlefield", "决战之地", "最终的战场", 0.50, 0.10, "chapter5", "刃"),
    ]

    def is_location_unlocked(req):
        if req is None:
            return True
        if persistent.chapters_completed and req in persistent.chapters_completed:
            return True
        ## 当前正在玩的章节也应该解锁之前的地点
        ch_order = ["chapter1", "chapter2", "chapter3", "chapter4", "chapter5"]
        if req in ch_order:
            idx = ch_order.index(req)
            for i in range(idx):
                if ch_order[i] in (persistent.chapters_completed or set()):
                    continue
            return True  # 宽松解锁：只要到达该章节即可
        return False


init 10 python:
    ## 地点 id → UI 图标名(images/ui/*.png 的文件名, 不带扩展名)
    ## 用 init 10 而不是 init: 图标索引表在 images_def.rpy 的 init python(优先级 0) 里定义,
    ## 同优先级下 Ren'Py 按文件名排序执行, extras.rpy 在 images_def.rpy 之前,
    ## 在 init python 里直接引用 UI_MAP_ICONS 会 NameError。
    MAP_LOC_ICONS = {
        "aidenburg":   UI_MAP_ICONS["castle"],
        "border":      UI_MAP_ICONS["border"],
        "halenborg":   UI_MAP_ICONS["hall"],
        "market":      UI_MAP_ICONS["market"],
        "forest":      UI_MAP_ICONS["forest"],
        "underground": UI_MAP_ICONS["lily"],
        "church":      UI_MAP_ICONS["church"],
        "capital":     UI_MAP_ICONS["capital"],
        "palace":      UI_MAP_ICONS["palace"],
        "garden":      UI_MAP_ICONS["garden"],
        "dungeon":     UI_MAP_ICONS["dungeon"],
        "battlefield": UI_MUS_ICONS["war"],
    }

    def map_icon_for_name(loc_name):
        """按地点名反查图标名"""
        for _l in map_locations:
            if _l[1] == loc_name:
                return MAP_LOC_ICONS.get(_l[0], "")
        return ""


screen world_map():
    tag menu
    use game_menu(_("地图"), scroll=None):
        fixed:
            xsize 820
            ysize 560

            ## 底图: 羊皮纸全境图(缺图回退原来的暗底+网格)
            $ _wm_bg = "images/ui/world_map.png"
            if renpy.loadable(_wm_bg):
                add Transform(_wm_bg, size=(820, 560), fit="cover")
                add Solid("#0a081259") xsize 820 ysize 560
            else:
                add Solid("#0a0812") xsize 820 ysize 560
                for i in range(0, 820, 82):
                    add Solid("#d4a94208") xpos i ypos 0 xsize 1 ysize 560
                for i in range(0, 560, 56):
                    add Solid("#d4a94208") xpos 0 ypos i xsize 820 ysize 1

            ## 地图标题
            hbox:
                xpos 10
                ypos 10
                spacing 6
                $ _hd4 = ui_icon("ico_diamond", 14)
                if _hd4:
                    add _hd4 yalign 0.5
                text "王国全境图" size 16 color "#d4a942aa" font "msyh.ttf" yalign 0.5 outlines [(2, "#0a0812", 0, 0)]

            ## 地点标记
            for loc_id, loc_name, loc_desc, lx, ly, loc_req, loc_icon in map_locations:
                $ _loc_unlocked = is_location_unlocked(loc_req)
                $ _lx = int(lx * 820)
                $ _ly = int(ly * 560)
                $ _mi = ui_icon(MAP_LOC_ICONS.get(loc_id, ""), 28) if _loc_unlocked else None
                $ _mlk = None if _loc_unlocked else ui_icon("ui_lock", 18)

                if _loc_unlocked:
                    button:
                        xpos _lx - 20
                        ypos _ly - 20
                        xsize 40
                        ysize 40
                        background None
                        padding (0, 0)
                        action Show("map_location_detail", loc_name=loc_name, loc_desc=loc_desc, loc_icon=loc_icon)

                        vbox:
                            spacing 2
                            xalign 0.5
                            if _mi:
                                add _mi xalign 0.5
                            else:
                                text loc_icon xalign 0.5 size 22
                            text loc_name xalign 0.5 size 10 color "#d4a942" font "msyh.ttf" outlines [(1, "#0a0812", 0, 0)]
                else:
                    frame:
                        xpos _lx - 12
                        ypos _ly - 12
                        xsize 24
                        ysize 24
                        background Solid("#1a1528")
                        padding (2, 2)
                        if _mlk:
                            add Transform(_mlk, matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.35)) xalign 0.5 yalign 0.5
                        else:
                            text "？" xalign 0.5 yalign 0.5 size 12 color "#2a2040"


## 地点详情弹窗
screen map_location_detail(loc_name="", loc_desc="", loc_icon=""):
    zorder 260
    modal True

    add Solid("#00000099")

    frame:
        xalign 0.5
        yalign 0.5
        xpadding 40
        ypadding 30
        xminimum 400
        background Solid("#0f0d1af5")

        vbox:
            spacing 12
            xalign 0.5

            $ _di = ui_icon(map_icon_for_name(loc_name), 72)
            if _di:
                add _di xalign 0.5
            else:
                text loc_icon xalign 0.5 size 40
            text loc_name size 26 color "#d4a942" font "msyh.ttf" xalign 0.5 bold True
            add Solid("#d4a94230") xsize 300 ysize 1 xalign 0.5
            text loc_desc size 16 color "#c8b890" xalign 0.5 text_align 0.5

            null height 8

            textbutton "关闭":
                xalign 0.5
                text_size 16
                text_color "#8a7e60"
                text_hover_color "#d4a942"
                action Hide("map_location_detail")

    key "K_ESCAPE" action Hide("map_location_detail")
    key "mouseup_1" action Hide("map_location_detail")


################################################################################
## 4. 收藏品系统 (Collectibles)
################################################################################

init python:
    ## 收藏品数据: (id, 名称, 类型, 描述, 内容文本)
    collectible_items = {
        "letter_father_unsent": ("未寄出的信", "信件",
            "收信人的名字被墨水涂掉了，但信的内容清晰可读。",
            "……我已经没有多少时间了。那些人正在步步紧逼。如果我的判断没有错，他们会在入冬前动手……\n\n……我唯一担心的是孩子。他还不够成熟，还不了解这座城堡下面埋着什么秘密。但也许这样更好。无知有时候是最好的盔甲……\n\n……如果你收到这封信，说明我已经不在了。请照顾好他。不是因为他是我的儿子——是因为这片土地需要一个好的领主……"),
        "letter_father_1": ("地下结构图", "文件",
            "从书房夹层取得带红墨标注及密码的城堡地下图",
            "上面画着一幅图——看起来像是城堡的地下结构图。\n\n图上用红墨标注了几个位置，旁边写着密密麻麻的小字，但用的是某种你不认识的密码。"),

        "letter_father_2": ("密码日记", "文件",
            "查阅父亲日记获取集市线索，非信件",
            "今天在集市上看到了一个熟悉的符号——倒置的百合花。暗百合在领地内留下了接头暗号。我按照暗号去了约定地点，见到了他们的联络人。他告诉我，暗百合内部出现了分裂。有人被王后收买了。我必须更加小心。"),
        "letter_to_root": ("交给根", "信件",
            "父亲的亲笔信",
            "信封上写着：交给根。"),

        "poison_bottle": ("毒露证词", "文件",
            "记录卡尔口述无色无味三日内发作的毒露信息",
            "那是一种无色无味的毒药，服下后会在三天内发作，症状……酷似急性恶疾。"),

        "baron_pact": ("未核实的指控信", "信件",
            "王子在信中声称马修斯、蒙塔古及格里芬涉及你父亲被害，但具体指控内容尚未核实。",
            "据王子所说，这三个人参与了对你父亲的谋害。\n\n主教提供了宗教审判的借口，宰相负责执行，而格里芬也参与了谋害。\n\n信的最后一行写着：这是我的诚意。现在，你愿意信任我了吗？"),

        "elena_locket": ("艾琳娜的挂坠", "饰品",
            "艾琳娜不小心遗落的挂坠盒",
            "一枚精致的银质挂坠盒，表面刻着王室的百合花纹。打开后里面有一幅微型肖像画——画中是一个年轻的女孩和一个穿着王室服装的女人。\n\n女孩的面容与艾琳娜极为相似，而那个女人...是年轻时的伊莎贝拉王后？"),

        "lily_symbol": ("刺青记录", "文件",
            "记录袭击者手腕或卫兵描下的匕首穿百合刺青",
            "一把匕首刺穿一朵百合花。"),
        "father_knife": ("刻花小刀", "信物",
            "收起父亲箱中刀柄刻有百合花的小刀",
            "小刀的刀柄上刻着一朵花的图案——你仔细辨认，那似乎是一朵百合花。"),
        "corsair_whistle": ("渡鸦铜哨", "信物",
            "赛琳赠予的铜哨",
            "吹响它，附近水里要是有我的人，会来。要是没有——那就跑快点。"),
        "messenger_badge": ("信使徽章", "信物",
            "取得银质倒置百合徽章及标注望日子时的秘密路线图",
            "徽章背面刻着两个字——信使。\n\n还有一张羊皮纸，上面画着一幅地图——标注了从城堡到集市的一条秘密路线。\n\n地图上有一个地点被画了圈，旁边写着：每月望日，子时。"),

        "war_map": ("城堡密道路线图", "文件",
            "修缮期间工匠绘制的地下室至城外树林通道示意图",
            "手绘密道图：标记地下室入口、仅容一人通行的狭窄通道及通往城外树林的隐蔽出口。线条粗糙但路线清晰，标注了关键转折点与出口方位。"),

        "queen_decree": ("未拆密令", "文件",
            "持有盖有王后印鉴但未拆封的密令",
            "你小心翼翼地抽出来——那是一封火漆未启的密令，印鉴正是王后的百合纹章。它本该在昨夜送出，却被什么人匆忙遗落在这里。"),
    }

    collectible_hints = {
        "war_map":         "修缮期间工匠绘制的地下室至城外树林通道示意图",
        "lily_symbol":     "有些身份的证物，只有在最不经意的搜身里才会露出来。",
        "poison_bottle":   "记录卡尔口述无色无味三日内发作的毒露信息",
        "letter_father_1": "父亲生前没说出口的话，往往藏在最常去却最少被打扫的房间。",
        "letter_father_2": "查阅父亲日记获取集市线索，非信件",
        "baron_pact":      "王子在信中声称马修斯、蒙塔古及格里芬涉及你父亲被害，但具体指控内容尚未核实。",
        "queen_decree":    "只有走进她的宫殿，并且走得足够深的人，才碰得到这种东西。",
        "elena_locket":    "一枚遗落的挂坠盒。它的主人还没决定是否让你看到它。",
    }

    if persistent.collectibles_found is None:
        persistent.collectibles_found = set()

    def collect_item(item_id):
        """收集一个物品。用法： $ collect_item("letter_father_1")"""
        already_had = item_id in persistent.collectibles_found
        persistent.collectibles_found.add(item_id)
        if item_id in collectible_items:
            name = collectible_items[item_id][0]
            record_change("collection", name)
            if already_had:
                renpy.show_screen("collectible_found_toast", item_name=name + "（已收集）")
            else:
                renpy.show_screen("collectible_found_toast", item_name=name)
            renpy.play("audio/sfx/ui_confirm.ogg", channel="sound")

screen collectible_found_toast(item_name=""):
    zorder 260

    frame at stat_toast_anim:
        xalign 0.5
        ypos 60
        background Solid("#1a1020ee")
        xpadding 28
        ypadding 12

        hbox:
            spacing 10
            $ _toast_chest = ui_icon("ico_chest", 20)
            if _toast_chest:
                add _toast_chest yalign 0.5
            else:
                text "【物】" size 18 yalign 0.5
            text "获得收藏品：" size 16 color "#8a7e60" font "msyh.ttf" yalign 0.5
            text item_name size 18 color "#d4a942" font "msyh.ttf" bold True yalign 0.5
            textbutton journal_copy["open_collection"] action [Hide("collectible_found_toast"), ShowMenu("collectibles_screen")] text_size 16

    timer 5.0 action Hide("collectible_found_toast")


screen collectibles_screen():
    tag menu
    use game_menu(_("收藏品"), scroll="viewport"):
        vbox:
            spacing 16
            text "收藏页展示历史发现，非当前可用背包物品。" size 16 color "#c8b890"
            textbutton journal_copy["open_bag"] action Show("inventory_screen")
            textbutton journal_copy["title"] action Show("change_journal")

            hbox:
                spacing 8
                $ _hdr_col = ui_icon("ico_chest", 26)
                if _hdr_col:
                    add _hdr_col yalign 0.5
                else:
                    text "【物】" size 24 color "#d4a942" yalign 0.5
                text "收藏品" size 26 color "#d4a942" font "msyh.ttf"

            $ _found = len(persistent.collectibles_found) if persistent.collectibles_found else 0
            $ _total = len(collectible_items)
            text "已收集 [_found]/[_total]" size 14 color "#6a5e48"

            bar:
                value StaticValue(_found, _total)
                xmaximum 400
                ysize 6
                left_bar Solid("#d4a942")
                right_bar Solid("#1a1528")

            null height 10

            ## 按类型分组
            $ _types_seen = []
            for _cid in collectible_items:
                $ _ctype = collectible_items[_cid][1]
                if _ctype not in _types_seen:
                    $ _types_seen.append(_ctype)

            for _type_name in _types_seen:
                ## 类型标题
                frame:
                    xfill True
                    xpadding 12
                    ypadding 6
                    background Solid("#d4a94210")
                    text _type_name size 16 color "#d4a942" font "msyh.ttf"

                for _cid in collectible_items:
                    $ _c_data = collectible_items[_cid]
                    if _c_data[1] == _type_name:
                        $ _c_found = _cid in persistent.collectibles_found

                        frame:
                            xfill True
                            xpadding 20
                            ypadding 12
                            background Solid("#1a152840" if _c_found else "#0f0d1a40")

                            if _c_found:
                                button:
                                    action Show("collectible_detail", item_name=_c_data[0], item_type=_c_data[1], item_desc=_c_data[2], item_text=_c_data[3])
                                    xfill True
                                    background None

                                    hbox:
                                        spacing 14
                                        yalign 0.5

                                        frame:
                                            xsize 40
                                            ysize 40
                                            background Solid("#d4a94220")
                                            $ _col_ico = ui_icon("ico_scroll", 30)
                                            if _col_ico:
                                                add _col_ico xalign 0.5 yalign 0.5
                                            else:
                                                text "【卷】" xalign 0.5 yalign 0.5 size 18

                                        vbox:
                                            spacing 2
                                            text _c_data[0] size 16 color "#e0d8c8" font "msyh.ttf" bold True
                                            text _c_data[2] size 12 color "#8a7e60"

                                        $ _col_arrow = ui_icon("ui_play", 18)
                                        if _col_arrow:
                                            add _col_arrow xalign 1.0 yalign 0.5
                                        else:
                                            text ">" xalign 1.0 yalign 0.5 size 16 color "#d4a94260"
                            else:
                                hbox:
                                    spacing 14
                                    yalign 0.5
                                    frame:
                                        xsize 40
                                        ysize 40
                                        background Solid("#0f0d1a")
                                        ## 资源体检: 同上
                                        $ _zlk = ui_icon("ui_lock", 20)
                                        if _zlk:
                                            add Transform(_zlk, matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.45)) xalign 0.5 yalign 0.5
                                        else:
                                            text "？" xalign 0.5 yalign 0.5 size 18 color "#2a2040"
                                    vbox:
                                        text "？？？" size 16 color "#3a3040" font "msyh.ttf"
                                        text collectible_hints.get(_cid, "在游戏中探索发现") size 12 color "#2a2030"


## 收藏品详情
screen collectible_detail(item_name="", item_type="", item_desc="", item_text=""):
    modal True
    zorder 260

    add Solid("#000000cc")

    frame:
        xalign 0.5
        yalign 0.5
        xpadding 40
        ypadding 30
        xminimum 600
        xmaximum 650
        background Solid("#0f0d1af5")

        vbox:
            spacing 12

            hbox:
                spacing 10
                $ _cd_scroll = ui_icon("ico_scroll", 24)
                if _cd_scroll:
                    add _cd_scroll yalign 0.5
                else:
                    text "【卷】" size 22 yalign 0.5
                vbox:
                    text item_name size 24 color "#d4a942" font "msyh.ttf" bold True
                    text "[item_type] — [item_desc]" size 13 color "#8a7e60"

            add Solid("#d4a94230") xsize 1.0 ysize 1

            viewport:
                xfill True
                ysize 300
                mousewheel True
                draggable True

                text item_text size 16 color "#c8b890" line_spacing 8

            add Solid("#d4a94220") xsize 1.0 ysize 1

            textbutton "关闭":
                xalign 0.5
                text_size 18
                text_color "#8a7e60"
                text_hover_color "#d4a942"
                action Hide("collectible_detail")

    key "K_ESCAPE" action Hide("collectible_detail")


################################################################################
## 5. 片尾字幕滚动 (Credits Roll)
################################################################################

screen credits_roll():
    zorder 300
    modal True

    add Solid("#0a0812")

    ## 滚动字幕
    viewport at credits_scroll_anim:
        xfill True
        ysize 720
        xalign 0.5

        vbox:
            spacing 20
            xalign 0.5
            null height 720

            ## 游戏标题
            text "权谋之庭" size 56 color "#d4a942" font "msyh.ttf" xalign 0.5 outlines [(3, "#000000cc", 0, 0)]
            text "Court of Shadows" size 24 color "#8a7e60" xalign 0.5
            add Solid("#d4a94240") xsize 300 ysize 1 xalign 0.5

            null height 40

            ## 制作团队
            text "— 制 作 —" size 18 color "#d4a942" xalign 0.5
            null height 10
            text "游戏设计 & 编程" size 14 color "#8a7e60" xalign 0.5
            text "小燚" size 22 color "#e0d8c8" font "msyh.ttf" xalign 0.5
            null height 20

            text "剧本 & 世界观" size 14 color "#8a7e60" xalign 0.5
            text "小燚" size 22 color "#e0d8c8" font "msyh.ttf" xalign 0.5
            null height 20

            text "UI/UX 设计" size 14 color "#8a7e60" xalign 0.5
            text "小燚 & Claude" size 22 color "#e0d8c8" font "msyh.ttf" xalign 0.5
            null height 20

            text "音乐 & 音效" size 14 color "#8a7e60" xalign 0.5
            text "小燚" size 22 color "#e0d8c8" font "msyh.ttf" xalign 0.5
            null height 40

            add Solid("#d4a94230") xsize 200 ysize 1 xalign 0.5
            null height 20

            ## 引擎
            text "— 技 术 —" size 18 color "#d4a942" xalign 0.5
            null height 10
            text "游戏引擎" size 14 color "#8a7e60" xalign 0.5
            text "Ren'Py 8.5.2" size 22 color "#e0d8c8" xalign 0.5
            null height 20

            text "AI 辅助开发" size 14 color "#8a7e60" xalign 0.5
            text "Claude (Anthropic)" size 22 color "#e0d8c8" xalign 0.5
            null height 40

            add Solid("#d4a94230") xsize 200 ysize 1 xalign 0.5
            null height 20

            ## 角色结局卡
            text "— 角 色 —" size 18 color "#d4a942" xalign 0.5
            null height 10

            for _cid, _cname, _ctitle, _ccolor, _cbrief, _cdetail in codex_characters:
                frame:
                    xalign 0.5
                    xpadding 30
                    ypadding 12
                    xminimum 400
                    background Solid("#1a152830")

                    hbox:
                        spacing 14
                        xalign 0.5
                        frame:
                            xsize 36
                            ysize 36
                            background Solid(_ccolor + "30")
                            $ _cr_av = ui_avatar(_cid, 34)
                            if _cr_av:
                                add _cr_av xalign 0.5 yalign 0.5
                            else:
                                text _cname[0] xalign 0.5 yalign 0.5 size 18 color _ccolor font "msyh.ttf"
                        vbox:
                            text _cname size 18 color _ccolor font "msyh.ttf"
                            text _ctitle size 12 color "#6a5e48"

            null height 40
            add Solid("#d4a94230") xsize 200 ysize 1 xalign 0.5
            null height 30

            ## 感谢
            text "— 特 别 感 谢 —" size 18 color "#d4a942" xalign 0.5
            null height 10
            text "玩家反馈" size 14 color "#8a7e60" xalign 0.5
            text "北城　栀子　千品　阿威克" size 18 color "#e0d8c8" font "msyh.ttf" xalign 0.5
            text "沈虞舟　洋溢　Måneskin　打遍天下无敌手" size 18 color "#e0d8c8" font "msyh.ttf" xalign 0.5
            text "西伯利亚土豆子　金牛座花露水　麒莲　大制图家" size 18 color "#e0d8c8" font "msyh.ttf" xalign 0.5
            text "世界的尽头　Zane　玖　秦霸先" size 18 color "#e0d8c8" font "msyh.ttf" xalign 0.5
            text "w一_一w　Matrix　策策　北看成南" size 18 color "#e0d8c8" font "msyh.ttf" xalign 0.5
            text "114514" size 18 color "#e0d8c8" font "msyh.ttf" xalign 0.5
            null height 16
            text "感谢每一位玩家的支持" size 20 color "#c8b890" font "msyh.ttf" xalign 0.5
            text "你们的选择，造就了这个故事" size 16 color "#8a7e60" xalign 0.5
            null height 60

            ## 版权
            text "© 2026 小燚工作室" size 14 color "#4a4030" xalign 0.5
            text "All Rights Reserved" size 12 color "#3a3020" xalign 0.5

            null height 400

    ## 跳过提示
    frame:
        xalign 1.0
        yalign 1.0
        xoffset -20
        yoffset -20
        background Solid("#0a081280")
        xpadding 16
        ypadding 8
        text "点击跳过" size 13 color "#4a4030"

    key "mouseup_1" action Hide("credits_roll")
    key "K_ESCAPE" action Hide("credits_roll")
    key "K_SPACE" action Hide("credits_roll")

transform credits_scroll_anim:
    yoffset 0
    linear 45.0 yoffset -3000


################################################################################
## 6. 章节结束统计 (Chapter Summary)
################################################################################

init python:
    ## 记录章节开始时的属性快照
    _chapter_start_stats = {}

    def snapshot_chapter_start():
        """在章节开始时调用，记录初始属性"""
        _chapter_start_stats["power"] = store.power
        _chapter_start_stats["wealth"] = store.wealth
        _chapter_start_stats["faith"] = store.faith
        _chapter_start_stats["loyalty"] = store.loyalty
        _chapter_start_stats["reputation"] = store.reputation
        _chapter_start_stats["intrigue"] = store.intrigue

    def get_stat_delta(stat):
        """获取属性相对章节开始时的变化"""
        start = _chapter_start_stats.get(stat, 0)
        current = getattr(store, stat, 0)
        return current - start

screen chapter_summary(ch_name="第一章", ch_title="新主登基"):
    zorder 250
    modal True

    add Solid("#0a0812ee")

    frame:
        xalign 0.5
        yalign 0.5
        xpadding 50
        ypadding 40
        xminimum 600
        background Solid("#0f0d1af5")

        vbox:
            spacing 14
            xalign 0.5

            ## 标题
            text "[ch_name] 完成" size 16 color "#8a7e60" xalign 0.5
            text ch_title size 32 color "#d4a942" font "msyh.ttf" xalign 0.5 outlines [(2, "#000000cc", 0, 0)]

            add Solid("#d4a94230") xsize 400 ysize 1 xalign 0.5

            null height 6

            ## 属性变化对比
            hbox:
                spacing 6
                xalign 0.5
                $ _hd5 = ui_icon("ico_diamond", 16)
                if _hd5:
                    add _hd5 yalign 0.5
                text "属性变化" size 18 color "#d4a942" font "msyh.ttf" yalign 0.5

            null height 4

            grid 2 3:
                spacing 10
                xalign 0.5

                for _stat_key, _stat_label, _stat_color in [("power", "权力", "#e74c3c"), ("wealth", "财富", "#f39c12"), ("faith", "信仰", "#9b59b6"), ("loyalty", "忠诚", "#3498db"), ("reputation", "声望", "#2ecc71"), ("intrigue", "谋略", "#7f8c8d")]:
                    $ _sd = get_stat_delta(_stat_key)
                    $ _sv = getattr(store, _stat_key, 0)
                    $ _s_sign = "+" if _sd > 0 else ""
                    $ _s_dcolor = "#2ecc71" if _sd > 0 else ("#e74c3c" if _sd < 0 else "#6a5e48")

                    frame:
                        xsize 240
                        xpadding 14
                        ypadding 8
                        background Solid("#1a152840")

                        hbox:
                            spacing 8
                            text _stat_label size 14 color "#e0d8c8" font "msyh.ttf" xsize 50
                            text "[_sv]" size 16 color _stat_color bold True xsize 30
                            if _sd != 0:
                                text "([_s_sign][_sd])" size 13 color _s_dcolor yalign 0.5

            null height 10

            ## 本章决策
            $ _ch_decs = get_decisions_by_chapter(ch_name)
            if len(_ch_decs) > 0:
                $ _sum_scroll = ui_icon("ico_scroll", 20)
                if _sum_scroll:
                    hbox:
                        spacing 8
                        xalign 0.5
                        add _sum_scroll yalign 0.5
                        text "本章决策" size 18 color "#d4a942" font "msyh.ttf" yalign 0.5
                else:
                    text "【卷】 本章决策" size 18 color "#d4a942" font "msyh.ttf" xalign 0.5
                for _dc, _dchoice, _dresult in _ch_decs:
                    hbox:
                        spacing 8
                        xalign 0.5
                        $ _g1 = ui_icon("ico_plus", 14)
                        if _g1:
                            add Transform(_g1, matrixcolor=TintMatrix("#d4a94280")) yalign 0.0 yoffset 3
                        else:
                            text "+" size 12 color "#d4a94280" yalign 0.0 yoffset 3
                        text _dchoice size 14 color "#c8b890"

            null height 14

            add Solid("#d4a94220") xsize 400 ysize 1 xalign 0.5

            textbutton "继续":
                xalign 0.5
                text_size 20
                text_color "#d4a942"
                text_hover_color "#ffd866"
                text_font "msyh.ttf"
                action Return()

    key "K_RETURN" action Return()
    key "K_SPACE" action Return()
    key "mouseup_1" action Return()

    ## 安全超时：30秒后自动继续
    timer 30.0 action Return()

## 便捷调用 label
label show_chapter_summary(ch_name="第一章", ch_title="新主登基"):
    call screen chapter_summary(ch_name, ch_title)
    return


################################################################################
## 7. New Game+ 系统
################################################################################

default persistent.ng_plus_unlocked = False
default persistent.ng_plus_bonus_power = 0
default persistent.ng_plus_bonus_wealth = 0
default persistent.ng_plus_bonus_intrigue = 0

init python:
    def activate_ng_plus():
        """通关后激活 New Game+"""
        persistent.ng_plus_unlocked = True
        ## 二周目奖励：保留 20% 的属性
        persistent.ng_plus_bonus_power = int(store.power * 0.2)
        persistent.ng_plus_bonus_wealth = int(store.wealth * 0.2)
        persistent.ng_plus_bonus_intrigue = int(store.intrigue * 0.2)

    def apply_ng_plus():
        """在新游戏开始时应用 New Game+ 奖励"""
        if persistent.ng_plus_unlocked:
            old_stats = {key: getattr(store, key) for key in ("power", "wealth", "intrigue")}
            old_gold = get_gold()
            store.power += persistent.ng_plus_bonus_power
            store.wealth += persistent.ng_plus_bonus_wealth
            store.intrigue += persistent.ng_plus_bonus_intrigue
            clamp_stats()
            for key, old in old_stats.items():
                record_change("stat", _stat_names[key], old, getattr(store, key))
            record_change("stat", "金币", old_gold, get_gold())

screen ng_plus_banner():
    zorder 200

    frame at fade_in_up(0.5):
        xalign 0.5
        ypos 40
        background Solid("#1a1020ee")
        xpadding 28
        ypadding 12

        vbox:
            spacing 4
            xalign 0.5
            text "New Game+" size 20 color "#ffd700" font "msyh.ttf" xalign 0.5
            text "二周目加成已生效" size 14 color "#d4a942" xalign 0.5
            hbox:
                spacing 16
                xalign 0.5
                if persistent.ng_plus_bonus_power > 0:
                    text "权力+[persistent.ng_plus_bonus_power]" size 12 color "#e74c3c"
                if persistent.ng_plus_bonus_wealth > 0:
                    text "财富+[persistent.ng_plus_bonus_wealth]" size 12 color "#f39c12"
                if persistent.ng_plus_bonus_intrigue > 0:
                    text "谋略+[persistent.ng_plus_bonus_intrigue]" size 12 color "#7f8c8d"

    timer 4.0 action Hide("ng_plus_banner")


################################################################################
## 8. 关键抉择倒计时 (Timed Choice)
################################################################################

default _timed_choice_remaining = 0
default _timed_choice_default = 0

screen timed_choice_timer(seconds=10):
    zorder 180

    $ _tc_pct = float(_timed_choice_remaining) / float(seconds) if seconds > 0 else 0.0
    $ _tc_color = "#2ecc71" if _tc_pct > 0.5 else ("#f39c12" if _tc_pct > 0.2 else "#e74c3c")

    frame:
        xalign 0.5
        ypos 8
        xsize 300
        background Solid("#0f0d1acc")
        xpadding 16
        ypadding 8

        vbox:
            spacing 4
            hbox:
                xfill True
                hbox:
                    spacing 5
                    $ _tc_ico = ui_icon("ico_alert", 14)
                    if _tc_ico:
                        add _tc_ico yalign 0.5
                    text "限时决策" size 13 color _tc_color font "msyh.ttf" yalign 0.5
                text "[_timed_choice_remaining]秒" size 14 color _tc_color bold True xalign 1.0

            bar:
                value StaticValue(_tc_pct, 1.0)
                xfill True
                ysize 4
                left_bar Solid(_tc_color)
                right_bar Solid("#1a1528")

    timer 1.0 action If(_timed_choice_remaining > 1, SetVariable("_timed_choice_remaining", _timed_choice_remaining - 1), [Hide("timed_choice_timer"), Jump("_timed_choice_timeout")]) repeat True


## 用法示例 label:
## label some_timed_choice:
##     $ _timed_choice_remaining = 10
##     $ _timed_choice_default = 1  # 超时默认选第几个(0-based)
##     show screen timed_choice_timer(seconds=10)
##     menu:
##         "选项A":
##             ...
##         "选项B":
##             ...
##     hide screen timed_choice_timer
##     return

label _timed_choice_timeout:
    hide screen timed_choice_timer
    ## 超时时由调用方处理默认选择
    return


################################################################################
## 9. 辅助功能设置 (Accessibility)
################################################################################

default persistent.text_size_offset = 0
default persistent.high_contrast = False
default persistent.accessibility_preferences_migrated = False

init python:
    def _migrate_legacy_accessibility_preferences(legacy, native):
        """Move old custom accessibility values to Ren'Py once."""
        if getattr(legacy, "accessibility_preferences_migrated", False):
            return False

        legacy_size = getattr(legacy, "text_size_offset", 0)
        size_factor = {
            -2: 0.9,
            4: 1.25,
            8: 1.5,
        }.get(legacy_size)

        ## Default legacy values carry no user intent, so preserve any native
        ## preference already selected through Ren'Py's accessibility menu.
        if size_factor is not None:
            native.font_size = size_factor
        if getattr(legacy, "high_contrast", False):
            native.high_contrast = True

        legacy.accessibility_preferences_migrated = True
        return True

    _migrate_legacy_accessibility_preferences(persistent, preferences)

screen accessibility_settings():
    tag menu
    use game_menu(_("辅助功能"), scroll="viewport"):
        vbox:
            spacing 20

            hbox:
                spacing 8
                $ _hdr_acc = ui_icon("ico_touch", 26)
                if _hdr_acc:
                    add _hdr_acc yalign 0.5
                else:
                    text "【辅】" size 24 color "#d4a942" yalign 0.5
                text "辅助功能" size 26 color "#d4a942" font "msyh.ttf"

            null height 8

            ## 字体大小调节
            frame:
                xfill True
                xpadding 20
                ypadding 16
                background Solid("#1a152840")

                vbox:
                    spacing 10

                    text "字体大小" size 18 color "#e0d8c8" font "msyh.ttf"
                    text "调整游戏文字的显示大小" style "accessibility_helper_text" color "#6a5e48"

                    $ _ts_label = "小" if preferences.font_size == 0.9 else ("大" if preferences.font_size == 1.25 else ("特大" if preferences.font_size == 1.5 else "标准"))
                    text "当前： [_ts_label]" style "accessibility_status_text" color "#d4a942"

                    hbox:
                        spacing 12

                        $ _tc_small = "#d4a942" if preferences.font_size == 0.9 else "#6a5e48"
                        textbutton "小":
                            text_size 16
                            text_color _tc_small
                            text_hover_color "#ffd866"
                            selected preferences.font_size == 0.9
                            action Preference("font size", 0.9)

                        $ _tc_std = "#d4a942" if preferences.font_size == 1.0 else "#6a5e48"
                        textbutton "标准":
                            text_size 18
                            text_color _tc_std
                            text_hover_color "#ffd866"
                            selected preferences.font_size == 1.0
                            action Preference("font size", 1.0)

                        $ _tc_big = "#d4a942" if preferences.font_size == 1.25 else "#6a5e48"
                        textbutton "大":
                            text_size 20
                            text_color _tc_big
                            text_hover_color "#ffd866"
                            selected preferences.font_size == 1.25
                            action Preference("font size", 1.25)

                        $ _tc_xl = "#d4a942" if preferences.font_size == 1.5 else "#6a5e48"
                        textbutton "特大":
                            text_size 22
                            text_color _tc_xl
                            text_hover_color "#ffd866"
                            selected preferences.font_size == 1.5
                            action Preference("font size", 1.5)

            ## 高对比度
            frame:
                xfill True
                xpadding 20
                ypadding 16
                background Solid("#1a152840")

                vbox:
                    spacing 10
                    text "高对比度模式" size 18 color "#e0d8c8" font "msyh.ttf"
                    text "增强文字与背景的对比度，方便阅读" style "accessibility_helper_text" color "#6a5e48"

                    hbox:
                        spacing 16
                        $ _hc_on = "#d4a942" if preferences.high_contrast else "#6a5e48"
                        textbutton "开启":
                            text_size 16
                            text_color _hc_on
                            text_hover_color "#ffd866"
                            selected preferences.high_contrast
                            action Preference("high contrast text", "enable")

                        $ _hc_off = "#d4a942" if not preferences.high_contrast else "#6a5e48"
                        textbutton "关闭":
                            text_size 16
                            text_color _hc_off
                            text_hover_color "#ffd866"
                            selected not preferences.high_contrast
                            action Preference("high contrast text", "disable")

            ## 自动文字速度
            frame:
                xfill True
                xpadding 20
                ypadding 16
                background Solid("#1a152840")

                vbox:
                    spacing 10
                    text "文字显示速度" size 18 color "#e0d8c8" font "msyh.ttf"
                    text "调整对话文字的显示速度" style "accessibility_helper_text" color "#6a5e48"

                    bar:
                        value Preference("text speed")
                        xmaximum 400
                        ysize 28
                        left_bar Solid("#d4a942")
                        right_bar Solid("#1a1528")

            ## 自动前进速度
            frame:
                xfill True
                xpadding 20
                ypadding 16
                background Solid("#1a152840")

                vbox:
                    spacing 10
                    text "自动前进速度" size 18 color "#e0d8c8" font "msyh.ttf"
                    text "自动前进模式下的等待时间" style "accessibility_helper_text" color "#6a5e48"

                    bar:
                        value Preference("auto-forward time")
                        xmaximum 400
                        ysize 28
                        left_bar Solid("#d4a942")
                        right_bar Solid("#1a1528")


style accessibility_helper_text is default:
    size (gui.interface_text_size * 3 // 5)

style accessibility_status_text is default:
    size (gui.interface_text_size * 2 // 3)
