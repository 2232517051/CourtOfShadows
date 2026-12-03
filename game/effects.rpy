default ch3_recap_lily_line = "你面临抉择——加入暗百合还是将其捣毁。"   ## ch4 开场回顾的第三章关键行; 爽约路线在 ch3_hq_gate 改写
## ============================================================
## 大厂级演出效果系统
## effects.rpy — 震屏/闪白/章节卡/教程/评分/属性通知
## ============================================================

################################################################################
## 1. 屏幕特效 Transform
################################################################################

## ── 震屏（轻微） ──
transform screen_shake_light:
    xoffset 0 yoffset 0
    ease 0.05 xoffset 5
    ease 0.05 xoffset -5
    ease 0.05 yoffset 3
    ease 0.05 xoffset 3
    ease 0.05 yoffset -3
    ease 0.05 xoffset -2
    ease 0.05 xoffset 0 yoffset 0

## ── 震屏（强烈） ──
transform screen_shake_heavy:
    xoffset 0 yoffset 0
    ease 0.04 xoffset 12
    ease 0.04 xoffset -10
    ease 0.04 yoffset 8
    ease 0.04 xoffset 8
    ease 0.04 yoffset -6
    ease 0.04 xoffset -6
    ease 0.04 yoffset 4
    ease 0.04 xoffset 4
    ease 0.04 xoffset -2
    ease 0.04 yoffset -2
    ease 0.04 xoffset 0 yoffset 0

## ── 角色登场 (从下方滑入) ──
transform char_entrance:
    alpha 0.0 yoffset 50
    ease 0.5 alpha 1.0 yoffset 0

## ── 角色退场 ──
transform char_exit:
    alpha 1.0 yoffset 0
    ease 0.4 alpha 0.0 yoffset 30

## ── 角色说话时轻微弹跳 ──
transform char_speak:
    yoffset 0
    ease 0.1 yoffset -5
    ease 0.15 yoffset 0

## ── 慢放大（戏剧性时刻） ──
transform dramatic_zoom:
    zoom 1.0
    ease 2.0 zoom 1.05

## ── 呼吸效果（待机角色） ──
transform char_idle:
    block:
        ease 3.0 yoffset -3
        ease 3.0 yoffset 0
        repeat


################################################################################
## 2. 全屏闪白/闪红/渐黑
################################################################################

## ── 闪白 ──
screen flash_white():
    zorder 200
    add Solid("#ffffff") at flash_effect
    timer 0.5 action Hide("flash_white")

## ── 闪红（受伤/死亡） ──
screen flash_red():
    zorder 200
    add Solid("#ff0000") at flash_effect
    timer 0.6 action Hide("flash_red")

## ── 闪金（成就/重要获得） ──
screen flash_gold():
    zorder 200
    add Solid("#d4a942") at flash_effect_slow
    timer 0.8 action Hide("flash_gold")

transform flash_effect:
    alpha 0.8
    ease 0.5 alpha 0.0

transform flash_effect_slow:
    alpha 0.6
    ease 0.8 alpha 0.0


################################################################################
## 3. 章节过场动画 (Chapter Title Card)
################################################################################

screen chapter_title(chapter_num="第一章", chapter_name="新主登基", chapter_desc=""):
    zorder 200
    modal True

    ## 全黑背景
    add Solid("#0a0812")

    ## 装饰粒子
    text "·" xpos 200 ypos 200 size 10 color "#d4a94220" at particle_float(200, 200, 6.0)
    text "·" xpos 900 ypos 400 size 8 color "#d4a94218" at particle_float(900, 400, 8.0)

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 8

        ## 上装饰线
        add Solid("#d4a94250") xsize 300 ysize 1 xalign 0.5 at fade_in_up(0.3)

        null height 12

        ## 章节编号
        text chapter_num:
            xalign 0.5
            size 22
            color "#8a7e60"
            font "msyh.ttf"
            at fade_in_up(0.5)

        ## 章节名
        text chapter_name:
            xalign 0.5
            size 52
            color "#d4a942"
            font "msyh.ttf"
            outlines [(3, "#000000cc", 0, 0), (6, "#d4a94220", 0, 0)]
            at fade_in_up(0.8)

        ## 章节描述
        if chapter_desc:
            null height 6
            text chapter_desc:
                xalign 0.5
                size 18
                color "#6a5e48"
                at fade_in_up(1.1)

        null height 12

        ## 下装饰线
        add Solid("#d4a94250") xsize 300 ysize 1 xalign 0.5 at fade_in_up(1.3)

    ## 底部提示
    text "点击继续":
        xalign 0.5
        yalign 0.95
        size 14
        color "#4a4030"
        at fade_in_up(2.0)

    ## 点击继续 (1.5秒后允许)
    timer 1.5 action SetVariable("_chapter_card_clickable", True)
    if _chapter_card_clickable:
        key "mouseup_1" action Return()
        key "K_RETURN" action Return()
        key "K_SPACE" action Return()

    ## 安全超时：15秒后自动继续，防止卡死
    timer 15.0 action Return()

default _chapter_card_clickable = False

## 便捷调用 label
label show_chapter(ch_num="第一章", ch_name="新主登基", ch_desc=""):
    $ _chapter_card_clickable = False
    call screen chapter_title(ch_num, ch_name, ch_desc)
    return


################################################################################
## 4. 属性变化通知系统 (自动弹出)
################################################################################

init python:

    def save_progress_before_exit():
        """Save the current playable position and persistent unlocks."""
        try:
            renpy.force_autosave(block=True)
        except Exception as exc:
            ## Saving failure must not trap the player in the game.
            renpy.log("exit autosave failed: {!r}".format(exc))
        try:
            renpy.save_persistent()
        except Exception as exc:
            renpy.log("persistent save before exit failed: {!r}".format(exc))

    def save_persistent_before_menu():
        """Flush unlocks without replacing the last playable autosave."""
        try:
            renpy.save_persistent()
        except Exception as exc:
            renpy.log("persistent save before menu failed: {!r}".format(exc))

    ## 属性中文名映射
    _stat_names = {
        "power": "权力", "wealth": "财富", "faith": "信仰",
        "loyalty": "忠诚", "reputation": "声望", "intrigue": "谋略",
    }

    def mark_important_choice():
        """标记下一个选项为重要抉择。用法: $ mark_important_choice()
        效果：选项出现前播放音效，选项区域有特殊视觉提示，防误触延迟加长。"""
        store.important_choice = True
        renpy.sound.play("audio/sfx/ui_confirm.ogg")

    _rel_names = {
        "rel_aldric": "奥尔德里克", "rel_elena": "艾琳娜",
        "rel_bishop": "主教马修斯", "rel_baron": "冯·哈根男爵",
        "rel_captain": "队长雷恩", "rel_queen": "伊莎贝拉王后",
        "rel_prince": "弗雷德里克王子", "rel_lily": "暗百合",
        "rel_hilda": "希尔达伯爵夫人", "rel_grey": "格雷伯爵",
        "rel_wells": "威尔斯子爵", "rel_stein": "施泰因伯爵夫人",
        "rel_people": "民心",
        "rel_corsair": "赛琳",
    }

    def _show_stat_toast(name, delta, is_rel):
        ## 每次调用分配唯一 tag, 让连续多次变化能并列堆叠而不是互相覆盖
        idx = getattr(store, "_stat_toast_counter", 0) + 1
        store._stat_toast_counter = idx
        slot = (idx - 1) % 5
        renpy.show_screen(
            "stat_toast",
            stat_name=name, delta=delta, is_rel=is_rel,
            slot=slot, tag_id=idx,
            _tag="stat_toast_" + str(idx),
        )

    def change_stat(stat, delta):
        """改变属性并显示通知。用法： $ change_stat("power", 10)"""
        old_gold = get_gold() if stat == "wealth" else None
        old = getattr(store, stat, 0)
        new = max(0, min(100, old + delta))
        setattr(store, stat, new)
        name = _stat_names.get(stat, stat)
        ## 记录属性历史（趋势箭头用）
        record_stat(stat, new)
        record_change("stat", name, old, new)
        if old_gold is not None:
            record_change("stat", "金币", old_gold, get_gold())
        if new != old:
            _show_stat_toast(name, new - old, False)
        check_max_stat()
        ## 属性预警检测: 高位只在跨过阈值的那一次提示, 低位在跌入或继续下跌时提示。原先只要属性停在高位,
        ## 每次变动都会再弹一遍 (玩家反馈: 第五章 100 权力一直弹「引起了王后的警惕」)。
        warning = get_stat_warning(stat)
        if warning and ((new <= STAT_DANGER_LOW and (old > STAT_DANGER_LOW or new < old)) or (new >= STAT_DANGER_HIGH and old < STAT_DANGER_HIGH)):
            renpy.show_screen("stat_warning_toast", warning_text=warning, is_danger=(new <= STAT_DANGER_LOW))
        ## 检查隐藏成就
        check_hidden_achievements()

    ## 关系阈值 (value: (状态名, 颜色, 后果说明))
    REL_THRESHOLDS = {
         60: ("信任",   "#1abc9c", "对方视你为可托付之人，将在关键时刻全力相助。"),
         30: ("友善",   "#27ae60", "对方开始将你视为盟友，愿意提供援助。"),
          0: ("中立",   "#8a7e60", "双方关系回归中立，敌意已经消散。"),
        -30: ("警惕",   "#e67e22", "对方开始戒备你——他们将在暗中阻挠。"),
        -60: ("敌视",   "#c0392b", "对方将你视为威胁，会主动给你制造麻烦。"),
    }

    ## 每章被动效果：{rel_key: [(min_val, [(stat, delta), ...], 说明文字), ...]}
    ## 条目从高到低排列，取第一个满足条件的
    REL_CHAPTER_BONUSES = {
        "rel_aldric": [
            ( 60, [("intrigue", 4)],               "奥尔德里克暗中提供情报与谋略建议"),
            ( 30, [("intrigue", 2)],               "奥尔德里克偶尔给予指点"),
            (-30, [("intrigue", -2)],              "奥尔德里克的刁难让你疲于应对"),
            (-60, [("intrigue", -4), ("reputation", -3)], "奥尔德里克公开与你作对"),
        ],
        "rel_captain": [
            ( 60, [("power", 3), ("loyalty", 3)],  "队长雷恩率队忠心拱卫，将士用命"),
            ( 30, [("power", 2)],                  "将士士气尚可，勉强听令"),
            (-30, [("power", -2), ("loyalty", -2)],"队长雷恩消极怠工，军心涣散"),
            (-60, [("power", -4), ("loyalty", -4)],"雷恩暗中煽动士兵，领地防务告急"),
        ],
        "rel_bishop": [
            ( 60, [("faith", 4), ("reputation", 3)],    "主教马修斯公开为你背书，信众对你心存敬意"),
            ( 30, [("faith", 2)],                        "教会对你保持善意，信仰事务顺遂"),
            (-30, [("faith", -3), ("reputation", -2)],   "主教态度冷淡，信众渐渐疏远你"),
            (-60, [("faith", -5), ("reputation", -4)],   "主教公开批评你，你在信众中形象大损"),
        ],
        "rel_elena": [
            ( 60, [("intrigue", 3), ("wealth", 2)], "艾琳娜主动共享情报网络，谋略与商贸均有裨益"),
            ( 30, [("intrigue", 2)],                "艾琳娜偶尔提供有用情报"),
            (-30, [("intrigue", -2)],               "艾琳娜对你有所保留，情报来源受阻"),
            (-60, [("intrigue", -3), ("reputation", -2)], "艾琳娜散布对你不利的消息"),
        ],
        "rel_baron": [
            ( 60, [("wealth", 4)],                  "冯·哈根男爵主动推动贸易，财富增加"),
            ( 30, [("wealth", 2)],                  "与男爵的贸易往来如常，略有收益"),
            (-30, [("wealth", -3)],                 "男爵暗中阻挠贸易，财富受损"),
            (-60, [("wealth", -5), ("loyalty", -2)],"男爵联合领主对你实施贸易封锁"),
        ],
        "rel_queen": [
            ( 60, [("reputation", 4), ("power", 2)], "王后的青睐令你声名大振，权力得以巩固"),
            ( 30, [("reputation", 2)],               "王室对你印象尚佳，声望略有提升"),
            (-30, [("reputation", -3)],              "王后的冷眼令朝臣们对你敬而远之"),
            (-60, [("reputation", -5), ("power", -3)],"王后公开表达不满，你的地位岌岌可危"),
        ],
    }

    ## rel_X -> X_met 命名约定; 例外列于此
    _REL_TO_MET = {
        "rel_lily":   "lily_master_met",
        "rel_people": "people_met",
        "rel_stein":  "steinfurt_met",  # 施泰因 -> Steinfurt 德语化
    }

    def change_rel(rel, delta):
        """改变好感度并显示通知，跨越阈值时弹出后果说明。"""
        ## 首次调用自动 set met flag (UI 状态界面好感条守卫用)
        if rel.startswith("rel_"):
            met_var = _REL_TO_MET.get(rel) or (rel[4:] + "_met")
            if not getattr(store, met_var, False):
                setattr(store, met_var, True)

        old = getattr(store, rel, 0)
        new = max(-100, min(100, old + delta))
        setattr(store, rel, new)
        name = _rel_names.get(rel, rel)
        record_change("rel", name, old, new)
        if new != old:
            _show_stat_toast(name, new - old, True)

        ## 检测是否跨越关键阈值
        crossed = None
        for thresh in sorted(REL_THRESHOLDS.keys(), reverse=(delta > 0)):
            if delta > 0 and old < thresh <= new:
                crossed = thresh
                break
            elif delta < 0 and new < thresh <= old:
                crossed = thresh
                break
        if crossed is not None:
            t_label, t_color, t_desc = REL_THRESHOLDS[crossed]
            renpy.show_screen("rel_threshold_popup",
                npc_name=name, threshold_label=t_label,
                threshold_color=t_color, desc=t_desc)

        ## 检查隐藏成就
        check_hidden_achievements()

    def _apply_rel_effects_python():
        """计算本章关系被动效果，返回 list of (npc_name, [(stat_label, delta)], desc)"""
        results = []
        stat_labels = {
            "power": "权力", "intrigue": "谋略", "faith": "信仰",
            "wealth": "财富", "reputation": "声望", "loyalty": "忠诚",
        }
        for rel_key, tiers in REL_CHAPTER_BONUSES.items():
            rel_val = getattr(store, rel_key, 0)
            npc_name = _rel_names.get(rel_key, rel_key)
            for min_val, effects, desc in tiers:
                if rel_val >= min_val:
                    ## 应用效果（走 attr_system 的 change_stat，带缩放和弹窗）
                    labeled = []
                    for stat, d in effects:
                        change_stat(stat, d)
                        labeled.append((stat_labels.get(stat, stat), d))
                    if labeled:
                        results.append((npc_name, labeled, desc))
                    break
        return results

## 系统退出事件先完成自动存档，避免移动端划掉进程时丢失最近进度。
define config.quit_action = ShowMenu(
    "confirm",
    _("保存当前进度并退出游戏吗？"),
    [Function(save_progress_before_exit), Quit(confirm=False)],
    Return(),
)

## ── 属性变化弹幕 ──
screen stat_toast(stat_name="", delta=0, is_rel=False, slot=0, tag_id=0):
    zorder 250
    $ sign = "+" if delta > 0 else ""
    $ color = "#2ecc71" if delta > 0 else "#e74c3c"
    ## 资源体检: 浮层图标图形化——关系用交握之手, 属性按中文名反查专属徽记
    $ _tk = None if is_rel else UI_STAT_BY_CN.get(stat_name)
    $ _ti = ui_icon("ui_relation", 20) if is_rel else (ui_icon(UI_STAT_ICONS[_tk], 20) if _tk else None)

    frame at stat_toast_anim:
        xalign 0.5
        ypos 60 + slot * 46
        background Solid("#0f0d1aee")
        xpadding 28
        ypadding 12

        hbox:
            spacing 10
            if _ti:
                add _ti yalign 0.5
            text stat_name size 17 color "#e0d8c8" font "msyh.ttf" yalign 0.5
            text "[sign][delta]" size 20 color color bold True yalign 0.5

    timer 2.0 action Hide("stat_toast_" + str(tag_id))

## ── 关系阈值突破弹窗 ──
## 中间偏上出现，3秒后自动消失
transform rel_threshold_anim:
    on show:
        alpha 0.0 zoom 0.94
        ease 0.4 alpha 1.0 zoom 1.0
    on hide:
        ease 0.4 alpha 0.0 zoom 1.04

screen rel_threshold_popup(npc_name, threshold_label, threshold_color, desc):
    zorder 188
    modal False

    frame at rel_threshold_anim:
        xalign 0.5
        yalign 0.18
        xsize 420
        background Solid("#0f0d1af0")
        xpadding 32
        ypadding 22

        vbox:
            spacing 10
            xalign 0.5

            add Solid(threshold_color) xsize 180 ysize 1 xalign 0.5

            hbox:
                spacing 8
                xalign 0.5
                text "[npc_name]" size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                text " · " size 16 color "#8a7e60" font "msyh.ttf" yalign 0.5
                text "[threshold_label]" size 18 color threshold_color font "msyh.ttf" bold True yalign 0.5

            text "[desc]" size 14 color "#a8a090" font "msyh.ttf" text_align 0.5 xalign 0.5

            add Solid(threshold_color) xsize 180 ysize 1 xalign 0.5

    timer 3.0 action Hide("rel_threshold_popup")

transform stat_toast_anim:
    on show:
        alpha 0.0 yoffset -20
        ease 0.3 alpha 1.0 yoffset 0
    on hide:
        ease 0.3 alpha 0.0 yoffset -20


################################################################################
## 5. 抉择前自动存档提示
################################################################################

screen autosave_indicator():
    zorder 150
    frame:
        xalign 1.0
        yalign 0.0
        xoffset -10
        yoffset 10
        background Solid("#0f0d1acc")
        xpadding 16
        ypadding 8

        hbox:
            spacing 6
            $ _as_quill = ui_icon("ico_quill", 18)
            if _as_quill:
                add _as_quill yalign 0.5
            else:
                text "【存】" size 14 yalign 0.5
            text "自动存档已完成" size 13 color "#8a7e60" yalign 0.5

    timer 2.0 action Hide("autosave_indicator")

## 在关键抉择前调用
label autosave_before_choice:
    $ renpy.force_autosave(block=True)
    show screen autosave_indicator
    pause 0.5
    return


################################################################################
## 6. 隐私政策弹窗 (首次启动必须同意)
################################################################################

default persistent.privacy_agreed = False

screen privacy_policy_screen():
    zorder 350
    modal True

    add Solid("#000000dd")

    frame:
        xalign 0.5
        yalign 0.5
        xpadding 40
        ypadding 30
        xmaximum 700
        background Solid("#0f0d1af5")

        vbox:
            spacing 14
            xalign 0.5

            text "用户协议与隐私政策":
                size 26
                color "#d4a942"
                font "msyh.ttf"
                xalign 0.5
                outlines [(2, "#000000cc", 0, 0)]

            add Solid("#d4a94230") xsize 500 ysize 1 xalign 0.5

            null height 4

            viewport:
                xfill True
                ysize 340
                scrollbars "vertical"
                mousewheel True
                draggable True

                vbox:
                    spacing 10

                    text "{b}隐私政策{/b}" size 18 color "#e0d8c8" font "msyh.ttf"

                    text '欢迎使用《权谋之庭》（以下简称"本游戏"）。开发者FFire的工作室非常重视您的隐私保护。请在使用前仔细阅读以下内容：' size 14 color "#c0b8a8"

                    text "{b}1. 个人信息收集{/b}" size 15 color "#d4a942" font "msyh.ttf"
                    text "本游戏为纯单机游戏，{b}不会收集、上传或分享您的任何个人信息{/b}。游戏存档仅保存在您的本地设备上，不会传输至任何服务器。" size 14 color "#c0b8a8"

                    text "{b}2. 传感器使用{/b}" size 15 color "#d4a942" font "msyh.ttf"
                    text "本游戏基于RenPy引擎开发，引擎底层框架（SDL）会访问设备传感器（如加速度计、陀螺仪），仅用于检测屏幕方向以适配横竖屏显示。传感器数据仅在本地使用，不会被收集、存储或上传。" size 14 color "#c0b8a8"

                    text "{b}3. 第三方SDK说明{/b}" size 15 color "#d4a942" font "msyh.ttf"
                    text "本游戏使用以下引擎自带组件：" size 14 color "#c0b8a8"
                    text "- {b}视频播放组件{/b}（video_play_edit_sdk）：用于播放游戏内过场动画，可能访问传感器以适配显示方向。该组件不会收集或上传任何个人信息。" size 14 color "#c0b8a8"
                    text "本游戏未集成任何广告SDK、统计SDK、推送SDK或社交SDK。" size 14 color "#c0b8a8"

                    text "{b}4. 存储权限{/b}" size 15 color "#d4a942" font "msyh.ttf"
                    text "本游戏使用设备本地存储空间保存游戏进度（存档）和用户设置。存储权限仅用于读写游戏自身的存档文件，不会访问您设备上的其他文件（如照片、通讯录等）。" size 14 color "#c0b8a8"

                    text "{b}5. 网络访问{/b}" size 15 color "#d4a942" font "msyh.ttf"
                    text "本游戏不需要网络连接，不会访问互联网，不会与任何服务器通信。" size 14 color "#c0b8a8"

                    text "{b}6. 用户权利{/b}" size 15 color "#d4a942" font "msyh.ttf"
                    text "您可以随时通过卸载游戏来删除所有本地数据。如有疑问请联系开发者：2232517051@qq.com" size 14 color "#c0b8a8"

                    text "{b}7. 适龄提示{/b}" size 15 color "#d4a942" font "msyh.ttf"
                    text "本游戏适合12岁及以上用户。游戏包含中世纪宫廷题材的虚构剧情。" size 14 color "#c0b8a8"

                    null height 4
                    text "版本：3.13.0 | 更新日期：2026年11月 | 开发者：FFire的工作室" size 12 color "#6a5e48"

            null height 8
            add Solid("#d4a94230") xsize 500 ysize 1 xalign 0.5
            null height 4

            hbox:
                xalign 0.5
                spacing 40

                textbutton "不同意（退出）":
                    text_size 18
                    text_color "#8a7e60"
                    text_hover_color "#e74c3c"
                    text_font "msyh.ttf"
                    action Quit(confirm=False)

                textbutton "同意并继续":
                    text_size 20
                    text_color "#d4a942"
                    text_hover_color "#ffd866"
                    text_font "msyh.ttf"
                    text_outlines [(2, "#000000cc", 0, 0)]
                    action [SetField(persistent, "privacy_agreed", True), Return()]


################################################################################
## 7. 新手引导 (首次游玩显示)
################################################################################

default persistent.tutorial_seen = False

screen tutorial_overlay():
    zorder 300
    modal True

    add Solid("#000000cc")

    frame:
        xalign 0.5
        yalign 0.5
        xpadding 50
        ypadding 40
        xminimum 600
        background Solid("#0f0d1af5")

        vbox:
            spacing 16
            xalign 0.5

            ## 标题
            ## 资源体检: 半角 * 换成菱形图标
            hbox:
                spacing 8
                xalign 0.5
                $ _hd1 = ui_icon("ico_diamond", 22)
                if _hd1:
                    add _hd1 yalign 0.5
                text "操作指南":
                    size 30
                    color "#d4a942"
                    font "msyh.ttf"
                    yalign 0.5
                    outlines [(2, "#000000cc", 0, 0)]

            add Solid("#d4a94230") xsize 400 ysize 1 xalign 0.5

            null height 8

            ## 操作说明
            vbox:
                spacing 10

                hbox:
                    spacing 12
                    $ _tut_mouse = ui_icon("ico_hand", 22)
                    if _tut_mouse:
                        add _tut_mouse yalign 0.0
                    else:
                        text "【鼠】" size 20 yalign 0.0
                    vbox:
                        text "点击屏幕 / 回车" size 18 color "#e0d8c8" font "msyh.ttf"
                        text "推进对话" size 14 color "#8a7e60"

                hbox:
                    spacing 12
                    $ _tut_key = ui_icon("ico_key_s", 22)
                    if _tut_key:
                        add _tut_key yalign 0.0
                    else:
                        text "【S】" size 20 yalign 0.0
                    vbox:
                        text "按 S 键" size 18 color "#e0d8c8" font "msyh.ttf"
                        text "查看领主状态（属性 & 人物关系）" size 14 color "#8a7e60"

                hbox:
                    spacing 12
                    $ _tut_save = ui_icon("ico_quill", 22)
                    if _tut_save:
                        add _tut_save yalign 0.0
                    else:
                        text "【存】" size 20 yalign 0.0
                    vbox:
                        text "右键 / ESC" size 18 color "#e0d8c8" font "msyh.ttf"
                        text "打开游戏菜单（存档/读档/设置）" size 14 color "#8a7e60"

                hbox:
                    spacing 12
                    $ _tt = ui_icon(UI_STAT_ICONS["power"], 22)
                    if _tt:
                        add _tt yalign 0.0
                    else:
                        text "剑" size 20 yalign 0.0
                    vbox:
                        text "选择很重要！" size 18 color "#d4a942" font "msyh.ttf"
                        text "每个决定影响属性、好感度和故事走向" size 14 color "#8a7e60"

            null height 12

            ## 手机额外提示
            if renpy.variant("small") or renpy.variant("touch"):
                vbox:
                    spacing 6
                    add Solid("#d4a94220") xsize 400 ysize 1 xalign 0.5
                    null height 4
                    hbox:
                        spacing 6
                        xalign 0.5
                        $ _tut_touch = ui_icon("ico_touch", 20)
                        if _tut_touch:
                            add _tut_touch yalign 0.5
                        text "触屏操作" size 16 color "#d4a942" font "msyh.ttf" yalign 0.5
                    text "• 点击屏幕推进对话" size 13 color "#8a7e60" xalign 0.5
                    text "• 底部快捷栏：存档、状态、设置" size 13 color "#8a7e60" xalign 0.5
                    text "• 返回键打开菜单" size 13 color "#8a7e60" xalign 0.5
                null height 8

            add Solid("#d4a94230") xsize 400 ysize 1 xalign 0.5

            null height 8

            textbutton "开始冒险":
                xalign 0.5
                text_size 22
                text_color "#d4a942"
                text_hover_color "#ffd866"
                text_font "msyh.ttf"
                text_outlines [(2, "#000000cc", 0, 0)]
                action [SetField(persistent, "tutorial_seen", True), Return()]


################################################################################
## 7. 评分引导 (通关后)
################################################################################

default persistent.rating_asked = False

screen rating_popup():
    zorder 300
    modal True

    add Solid("#000000cc")

    frame:
        xalign 0.5
        yalign 0.5
        xpadding 50
        ypadding 40
        xminimum 480
        background Solid("#0f0d1af5")

        vbox:
            spacing 14
            xalign 0.5

            ## 资源体检: 同上
            hbox:
                spacing 8
                xalign 0.5
                $ _hd2 = ui_icon("ico_diamond", 20)
                if _hd2:
                    add _hd2 yalign 0.5
                text "感谢游玩！":
                    size 28
                    color "#d4a942"
                    font "msyh.ttf"
                    yalign 0.5

            add Solid("#d4a94230") xsize 300 ysize 1 xalign 0.5

            text "如果你愿意，可以在获取本游戏的平台留下评价。":
                size 18
                color "#e0d8c8"
                xalign 0.5

            text "此处不会打开网页或商店。":
                size 16
                color "#8a7e60"
                xalign 0.5

            null height 10

            textbutton "关闭":
                xalign 0.5
                text_size 20
                text_color "#d4a942"
                text_hover_color "#ffd866"
                text_font "msyh.ttf"
                action [SetField(persistent, "rating_asked", True), Hide("rating_popup")]


################################################################################
## 8. 成就解锁弹窗
################################################################################

screen achievement_popup(ach_name="", ach_desc="", ach_key=""):
    zorder 260

    frame at achievement_pop_anim:
        xalign 0.5
        ypos 100
        background Solid("#1a1528f0")
        xpadding 30
        ypadding 16

        hbox:
            spacing 14
            yalign 0.5

            ## 成就类别徽章；无专属徽章时使用现有奖杯图标
            frame:
                xsize 44
                ysize 44
                background Solid("#d4a94225")
                $ _ap = ach_badge(ach_key, True, False, 36) if ach_key else None
                if _ap:
                    add _ap xalign 0.5 yalign 0.5
                else:
                    add ui_icon("ui_trophy", 36) xalign 0.5 yalign 0.5

            vbox:
                spacing 2
                text "成就解锁" size 13 color "#d4a942"
                text ach_name size 20 color "#e0d8c8" font "msyh.ttf" bold True
                if ach_desc:
                    text ach_desc size 13 color "#8a7e60"

    timer 3.5 action Hide("achievement_popup")

transform achievement_pop_anim:
    on show:
        alpha 0.0 yoffset -30
        ease 0.4 alpha 1.0 yoffset 0
    on hide:
        ease 0.5 alpha 0.0 yoffset -30


################################################################################
## 9. CG 解锁辅助函数
################################################################################

init python:
    def unlock_gallery(img_name):
        """在剧情中展示CG时调用，解锁画廊。用法： $ unlock_gallery("bg_castle_exterior")"""
        if img_name not in persistent.gallery_unlocked:
            persistent.gallery_unlocked.add(img_name)


################################################################################
## 9. BGM 渐变播放辅助
################################################################################

init python:
    def play_bgm(track, fadein=2.0, fadeout=1.5):
        """播放BGM并自动crossfade。用法： $ play_bgm("audio/music/tension.ogg")"""
        renpy.music.play(track, channel="music", fadein=fadein, fadeout=fadeout)

    def stop_bgm(fadeout=2.0):
        """停止BGM。用法： $ stop_bgm()"""
        renpy.music.stop(channel="music", fadeout=fadeout)


################################################################################
## 10. 剧情回顾系统 (Previously on...)
################################################################################

init python:
    ## 每章结束后更新回顾文本
    _chapter_recaps = {
        "chapter1": (
            "第一章 · 新主登基",
            [
                "父亲突然离世，你从王都赶回艾登堡继承领主之位。",
                "老骑士奥尔德里克、卫队长雷恩、主教马修斯以及王后派来的艾琳娜——各怀心思的人围绕在你身边。",
                "一封来自'暗百合'的神秘密信暗示父亲的死另有隐情。",
                "冯·哈根男爵趁你立足未稳，在边境集结军队施压。",
                "你化解了第一次危机，颁布了第一道政令，开始了权力之路。",
            ]
        ),
        "chapter2": (
            "第二章 · 领主会议",
            [
                "你前往哈伦堡出席区域领主会议。",
                "冯·哈根男爵在会上发难，企图侵占你的铁矿。",
                "王后借机推行新税法，各方势力暗中角力。",
                "会议中一场突如其来的暗杀袭击，差点要了你的命。",
                "你在权谋的夹缝中艰难求存，积累了宝贵的政治经验。",
            ]
        ),
        "chapter3": (
            "第三章 · 暗百合",
            [
                "领地内出现神秘失踪事件，暗百合的符号频繁出现。",
                "你深入调查，发现暗百合是一个遍布王国的秘密组织。",
                "父亲生前与暗百合有着不为人知的联系。",
                "[ch3_recap_lily_line]",   ## 动态: 赴约=默认值; 爽约在 ch3_hq_gate 换成不去版
                "父亲死因的真相逐渐浮出水面。",
            ]
        ),
        "chapter4": (
            "第四章 · 王都风云",
            [
                "你踏上前往王都觐见王后的旅途。",
                "王宫中暗流涌动——王后、王子、贵族各有算计。",
                "你被卷入更大的政治漩涡，必须在各方势力间周旋。",
                "与艾琳娜的关系发生了微妙的变化。",
                "一场更大的风暴正在酝酿。",
            ]
        ),
    }

    def get_recap(chapter_id):
        return _chapter_recaps.get(chapter_id, None)

screen story_recap(chapter_id):
    zorder 200
    modal True

    add Solid("#0a0812ee")

    $ recap = get_recap(chapter_id)

    if recap:
        $ recap_title, recap_lines = recap

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 10
            xmaximum 700

            text "前情提要" size 16 color "#8a7e60" xalign 0.5 at fade_in_up(0.2)

            add Solid("#d4a94240") xsize 200 ysize 1 xalign 0.5 at fade_in_up(0.3)

            text recap_title:
                size 36 color "#d4a942" font "msyh.ttf" xalign 0.5
                outlines [(2, "#000000cc", 0, 0)]
                at fade_in_up(0.4)

            null height 8

            for idx, line in enumerate(recap_lines):
                hbox:
                    spacing 10
                    xalign 0.5
                    at fade_in_up(0.6 + idx * 0.2)

                    $ _g0 = ui_icon("ico_plus", 14)
                    if _g0:
                        add Transform(_g0, matrixcolor=TintMatrix("#d4a94280")) yalign 0.0 yoffset 4
                    else:
                        text "+" size 14 color "#d4a94280" yalign 0.0 yoffset 4
                    text line size 18 color "#c8b890" xmaximum 600

            null height 16

            add Solid("#d4a94240") xsize 200 ysize 1 xalign 0.5 at fade_in_up(1.8)

        text "点击继续":
            xalign 0.5 yalign 0.95 size 14 color "#4a4030"
            at fade_in_up(2.0)

        timer 1.0 action SetVariable("_recap_clickable", True)
        if _recap_clickable:
            key "mouseup_1" action Return()
            key "K_RETURN" action Return()
            key "K_SPACE" action Return()

    else:
        ## recap 数据缺失时自动跳过，避免卡死
        timer 0.5 action Return()

    ## 安全超时：15秒后自动继续，防止任何情况下的卡死
    timer 15.0 action Return()

default _recap_clickable = False

## 便捷调用
label show_recap(chapter_id="chapter1"):
    $ _recap_clickable = False
    call screen story_recap(chapter_id)
    return


################################################################################
## 11. 结局路线图
################################################################################

init python:
    _ending_info = {
        "iron_lord":    ("铁腕领主", "以铁与血铸就和平", "#c0392b", "剑"),
        "shadow_king":  ("影中之王", "在阴影中操控一切", "#2c3e50", "刃"),
        "holy_guardian": ("圣光守护", "以信仰之光驱散黑暗", "#f39c12", "十"),
        "peoples_lord": ("人民领主", "守护最平凡的幸福", "#27ae60", "心"),
        "truth":        ("真相大白", "正义也许会迟到", "#3498db", "秤"),
        "borgia":       ("毒药公爵", "成为母亲故事里那个王后 (坏结局)", "#5d2e8c", "毒"),
        "vassal":       ("附庸领主", "保住城堡，失去自主 (妥协结局)", "#8a7e60", "盾"),
        "fall":         ("艾登堡陷落", "什么都没做的代价 (失败结局)", "#3d3a36", "灰"),
        "sea":          ("南渡", "放下一切，向南走", "#4a7c8a", "帆"),
    }

    _ending_keys = ["iron_lord", "shadow_king", "holy_guardian", "peoples_lord", "truth", "borgia", "vassal", "fall", "sea"]

    _key_choices = [
        ("第一章", "第一个危机", ["外交", "军事", "教会", "间谍"]),
        ("第一章", "第一道政令", ["军事", "民生", "治安", "建设"]),
        ("第二章", "领主会议立场", ["支持王后", "反对王后", "折中方案"]),
        ("第三章", "暗百合", ["加入", "摧毁", "利用", "回绝"]),
        ("第四章", "王都阵营", ["王后", "王子", "中立"]),
        ("第五章", "最终决战", ["铁腕", "暗影", "圣光", "人民", "真相", "南渡"]),
    ]

screen ending_route_map():
    tag menu
    use game_menu(_("结局路线"), scroll="viewport"):
        vbox:
            spacing 16

            ## 标题
            hbox:
                spacing 8
                $ _hdr_route = ui_icon("ico_map", 26)
                if _hdr_route:
                    add _hdr_route yalign 0.5
                else:
                    text "【图】" size 24 color "#d4a942" yalign 0.5
                text "结局路线图" size 26 color "#d4a942" font "msyh.ttf"

            $ seen = persistent.endings_seen if persistent.endings_seen else set()
            text "已解锁 [len(seen)]/9 个结局" size 14 color "#6a5e48"

            null height 10

            ## 结局卡片
            for eid in _ending_keys:
                $ e_name, e_desc, e_color, e_icon = _ending_info[eid]
                $ is_seen = eid in seen

                frame:
                    xfill True
                    xpadding 20
                    ypadding 16
                    background Solid("#1a152840" if is_seen else "#0f0d1a40")

                    hbox:
                        spacing 16
                        yalign 0.5

                        ## 图标
                        frame:
                            xsize 52
                            ysize 52
                            background Solid(e_color + "30" if is_seen else "#1a1528")

                            $ _ei = ui_icon(UI_ENDING_ICONS.get(eid, ""), 44) if is_seen else None
                            if _ei:
                                add _ei xalign 0.5 yalign 0.5
                            elif is_seen:
                                text e_icon xalign 0.5 yalign 0.5 size 24
                            else:
                                $ _eil = ui_icon("ui_lock", 40)
                                if _eil:
                                    add Transform(_eil, matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.5)) xalign 0.5 yalign 0.5
                                else:
                                    text "？" xalign 0.5 yalign 0.5 size 24 color "#2a2040"

                        vbox:
                            spacing 3
                            if is_seen:
                                text e_name size 20 color "#e0d8c8" font "msyh.ttf" bold True
                                text e_desc size 14 color "#8a7e60"
                            else:
                                text "？？？ — 未解锁" size 20 color "#3a3040" font "msyh.ttf"
                                text "完成游戏解锁此结局" size 14 color "#2a2030"

                        if is_seen:
                            $ _ea = ui_icon("ui_play", 18)
                            if _ea:
                                add Transform(_ea, matrixcolor=TintMatrix(e_color)) xalign 1.0 yalign 0.5
                            else:
                                text ">" xalign 1.0 yalign 0.5 size 20 color e_color

            ## ── 南境游记 DLC 结局（独立 set，不并入上面 8 结局计数）──
            null height 14
            $ s_seen = persistent.southern_endings_seen if persistent.southern_endings_seen else set()
            hbox:
                spacing 8
                $ _sd = ui_icon("ico_diamond", 20)
                if _sd:
                    add Transform(_sd, matrixcolor=TintMatrix("#2e8b8b")) yalign 0.5
                else:
                    text "◆" size 20 color "#2e8b8b" yalign 0.5
                text "外章 · 潮汐港分支" size 22 color "#2e8b8b" font "msyh.ttf"
            text "已解锁 [len(s_seen)]/5 条分支" size 14 color "#6a5e48"
            null height 6

            for sid, sname, sdesc, scolor, sicon in _southern_ending_info:
                $ s_is = sid in s_seen
                frame:
                    xfill True
                    xpadding 20
                    ypadding 14
                    background Solid("#1a152840" if s_is else "#0f0d1a40")

                    hbox:
                        spacing 16
                        yalign 0.5

                        frame:
                            xsize 52
                            ysize 52
                            background Solid(scolor + "30" if s_is else "#1a1528")
                            $ _si = ui_icon(UI_SOUTH_ICONS.get(sid, ""), 44) if s_is else None
                            if _si:
                                add _si xalign 0.5 yalign 0.5
                            elif s_is:
                                text sicon xalign 0.5 yalign 0.5 size 22
                            else:
                                $ _sl = ui_icon("ui_lock", 40)
                                if _sl:
                                    add Transform(_sl, matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.5)) xalign 0.5 yalign 0.5
                                else:
                                    text "？" xalign 0.5 yalign 0.5 size 24 color "#2a2040"

                        vbox:
                            spacing 3
                            if s_is:
                                text sname size 20 color "#e0d8c8" font "msyh.ttf" bold True
                                text sdesc size 14 color "#8a7e60"
                            else:
                                text "？？？ — 未解锁" size 20 color "#3a3040" font "msyh.ttf"
                                text "在外章中走出此分支" size 14 color "#2a2030"

                        if s_is:
                            $ _sa = ui_icon("ui_play", 18)
                            if _sa:
                                add Transform(_sa, matrixcolor=TintMatrix(scolor)) xalign 1.0 yalign 0.5
                            else:
                                text ">" xalign 1.0 yalign 0.5 size 20 color scolor

            null height 16
            add Solid("#d4a94220") xsize 1.0 ysize 1
            null height 10

            ## 关键分支点提示 (只在至少通关1次后显示)
            if len(seen) > 0:
                hbox:
                    spacing 8
                    $ _g1 = ui_icon("ico_plus", 20)
                    if _g1:
                        add Transform(_g1, matrixcolor=TintMatrix("#d4a942")) yalign 0.5
                    else:
                        text "+" size 20 color "#d4a942" yalign 0.5
                    text "关键分支点" size 22 color "#d4a942" font "msyh.ttf"

                null height 6

                for ch_name, choice_name, options in _key_choices:
                    frame:
                        xfill True
                        xpadding 16
                        ypadding 10
                        background Solid("#1a152820")

                        hbox:
                            spacing 12
                            text ch_name size 13 color "#d4a942" yalign 0.5 xminimum 60
                            text choice_name size 16 color "#c8b890" font "msyh.ttf" yalign 0.5
                            ## 资源体检: ASCII -> 换成箭头图标
                            $ _ar = ui_icon("ui_play", 12)
                            if _ar:
                                add Transform(_ar, matrixcolor=TintMatrix("#6a5e48")) yalign 0.5
                            else:
                                text "→" size 14 color "#6a5e48" yalign 0.5
                            text " / ".join(options) size 13 color "#6a5e48" yalign 0.5

            null height 16

            ## 提示
            frame:
                xalign 0.5
                xpadding 24
                ypadding 12
                background Solid("#1a152840")
                hbox:
                    spacing 6
                    $ _hint1 = ui_icon("ico_alert", 16)
                    if _hint1:
                        add _hint1 yalign 0.5
                    text "不同的选择组合将导向不同的结局" size 14 color "#8a7e60" font "msyh.ttf" yalign 0.5


################################################################################
## 12. 属性预警弹窗
################################################################################

screen stat_warning_toast(warning_text="", is_danger=True):
    zorder 255
    $ w_color = "#e74c3c" if is_danger else "#f39c12"
    $ w_icon = "!" if is_danger else "!"

    frame at stat_warning_anim:
        xalign 0.98
        ypos 60
        background Solid("#1a0a0aee" if is_danger else "#1a1510ee")
        xpadding 24
        ypadding 10

        hbox:
            spacing 8
            text w_icon size 18 color w_color yalign 0.5
            text warning_text size 15 color w_color font "msyh.ttf" yalign 0.5

    timer 2.5 action Hide("stat_warning_toast")

transform stat_warning_anim:
    on show:
        alpha 0.0 yoffset -15
        ease 0.3 alpha 1.0 yoffset 0
    on hide:
        ease 0.4 alpha 0.0 yoffset -15


################################################################################
## 13. 动态BGM系统 — 根据剧情紧张度切换配乐
################################################################################

init python:
    ## 紧张度等级: calm, normal, tense, battle, mystery
    _bgm_layers = {
        "calm":    "audio/music/castle_calm.ogg",
        "normal":  "audio/music/great_hall.ogg",
        "tense":   "audio/music/tension.ogg",
        "battle":  "audio/music/battle_prepare.ogg",
        "mystery": "audio/music/night_mystery.ogg",
        "victory": "audio/music/victory.ogg",
        "sad":     "audio/music/sad.ogg",
    }

    _current_mood = "normal"

    def set_mood(mood, fadein=2.0, fadeout=1.5):
        """根据紧张度自动切换BGM。用法： $ set_mood("tense")"""
        global _current_mood
        if mood == _current_mood:
            return
        _current_mood = mood
        track = _bgm_layers.get(mood)
        if track and renpy.loadable(track):
            renpy.music.play(track, channel="music", fadein=fadein, fadeout=fadeout, if_changed=True)

    def get_mood():
        return _current_mood

    def auto_mood():
        """根据当前属性自动判断紧张度"""
        ## 任一核心属性极低 -> 紧张
        danger_stats = [store.power, store.wealth, store.loyalty]
        if any(s <= 15 for s in danger_stats):
            set_mood("tense")
            return
        ## 关系全部友好 -> 平静
        rels = [store.rel_aldric, store.rel_elena, store.rel_captain]
        if all(r >= 40 for r in rels):
            set_mood("calm")
            return
        set_mood("normal")


################################################################################
## 14. 通关后多结局提示系统
################################################################################

screen ending_complete_hint(current_ending=""):
    zorder 280
    modal True

    add Solid("#000000dd")

    $ seen = persistent.endings_seen if persistent.endings_seen else set()
    $ total = len(_ending_keys)
    $ remaining = total - len(seen)

    frame:
        xalign 0.5
        yalign 0.5
        xpadding 50
        ypadding 40
        xminimum 550
        background Solid("#0f0d1af5")

        vbox:
            spacing 14
            xalign 0.5

            ## 当前结局
            hbox:
                spacing 8
                xalign 0.5
                $ _hd3 = ui_icon("ico_diamond", 22)
                if _hd3:
                    add _hd3 yalign 0.5
                text "恭喜通关！" size 30 color "#d4a942" font "msyh.ttf" yalign 0.5 outlines [(2, "#000000cc", 0, 0)]

            add Solid("#d4a94230") xsize 400 ysize 1 xalign 0.5

            if current_ending and current_ending in _ending_info:
                $ e_name, e_desc, e_color, e_icon = _ending_info[current_ending]
                hbox:
                    xalign 0.5
                    spacing 10
                    text e_icon size 28 yalign 0.5
                    vbox:
                        text e_name size 24 color e_color font "msyh.ttf" bold True
                        text e_desc size 15 color "#8a7e60"

            null height 8

            ## 结局收集进度
            hbox:
                xalign 0.5
                spacing 6
                text "结局收集：" size 16 color "#c8b890" font "msyh.ttf"
                text "[len(seen)]/[total]" size 18 color "#d4a942" bold True

            ## 进度条
            bar:
                value StaticValue(len(seen), total)
                xmaximum 350
                ysize 8
                left_bar Solid("#d4a942")
                right_bar Solid("#1a1528")
                xalign 0.5

            null height 6

            ## 未解锁结局提示
            if remaining > 0:
                frame:
                    xalign 0.5
                    xpadding 20
                    ypadding 12
                    background Solid("#1a152860")

                    vbox:
                        spacing 6
                        text "还有 [remaining] 个结局等待发现：" size 15 color "#c8b890" font "msyh.ttf"

                        for eid in _ending_keys:
                            if eid not in seen:
                                $ ei = _ending_info[eid]
                                hbox:
                                    spacing 8
                                    ## 资源体检: bullet 换成挂锁
                                    $ _ul = ui_icon("ui_lock", 14)
                                    if _ul:
                                        add Transform(_ul, matrixcolor=TintMatrix("#6a5e48")) yalign 0.5
                                    else:
                                        text "•" size 14 color "#6a5e48"
                                    text "？？？" size 14 color "#4a4040"
                                    text "— 尝试不同的选择路线" size 13 color "#3a3030"
            else:
                ## 全结局完成提示
                hbox:
                    spacing 8
                    xalign 0.5
                    text "恭喜！你已解锁全部结局！" size 18 color "#ffd700" font "msyh.ttf" yalign 0.5

            ## 二周目奖励提示 (批30 w一_一w 反馈"可玩性被埋没": NG+ 原是 activate_ng_plus 静默激活,
            ## 玩家不知道下周目会继承属性 → 在结局屏明示, 把"换条路再玩"变成有实利的选择)
            if persistent.ng_plus_unlocked:
                frame:
                    xalign 0.5
                    xpadding 20
                    ypadding 12
                    background Solid("#2a1f0860")

                    vbox:
                        spacing 6
                        xalign 0.5
                        text "◆ 已解锁二周目" size 16 color "#ffd700" font "msyh.ttf" xalign 0.5
                        text "下周目开局自动继承部分属性，换一条路线更好上手：" size 13 color "#c8b890" font "msyh.ttf" xalign 0.5
                        $ _ngp = persistent.ng_plus_bonus_power or 0
                        $ _ngw = persistent.ng_plus_bonus_wealth or 0
                        $ _ngi = persistent.ng_plus_bonus_intrigue or 0
                        if _ngp > 0 or _ngw > 0 or _ngi > 0:
                            hbox:
                                xalign 0.5
                                spacing 14
                                if _ngp > 0:
                                    text "权力+[_ngp]" size 14 color "#e74c3c" font "msyh.ttf"
                                if _ngw > 0:
                                    text "财富+[_ngw]" size 14 color "#f39c12" font "msyh.ttf"
                                if _ngi > 0:
                                    text "谋略+[_ngi]" size 14 color "#7f8c8d" font "msyh.ttf"
                        else:
                            text "（这条路线没攒下这三项，换条路会很不一样）" size 13 color "#8a7e60" font "msyh.ttf" xalign 0.5

            null height 12

            hbox:
                xalign 0.5
                spacing 20

                textbutton "查看路线图":
                    text_size 18
                    text_color "#d4a942"
                    text_hover_color "#ffd866"
                    text_font "msyh.ttf"
                    action [Hide("ending_complete_hint"), ShowMenu("ending_route_map")]

                textbutton "返回主菜单":
                    text_size 18
                    text_color "#8a7e60"
                    text_hover_color "#c8b890"
                    text_font "msyh.ttf"
                    action [Hide("ending_complete_hint"), Function(save_persistent_before_menu), MainMenu(confirm=False)]

                if remaining > 0:
                    textbutton "再玩一次":
                        text_size 18
                        text_color "#2ecc71"
                        text_hover_color "#44e88a"
                        text_font "msyh.ttf"
                        action [Hide("ending_complete_hint"), Start()]


################################################################################
## 15. 淡入上浮 Transform（供各 screen 使用）
################################################################################

## fade_in_up 已在前面定义，此处补充更多实用动画

## ── 从左滑入 ──
transform slide_in_left(delay=0.0):
    alpha 0.0 xoffset -40
    pause delay
    ease 0.4 alpha 1.0 xoffset 0

## ── 脉冲高亮 ──
transform pulse_glow:
    block:
        ease 0.8 alpha 0.6
        ease 0.8 alpha 1.0
        repeat


################################################################################
## 关系被动效果 — 每章开头调用
## 用法: call apply_rel_chapter_effects from _call_rel_chN
################################################################################

screen rel_chapter_effect_summary(effects_list):
    ## effects_list: [(npc_name, [(stat_label, delta), ...], desc), ...]
    zorder 192
    modal True

    add Solid("#00000099")

    frame:
        xalign 0.5
        yalign 0.45
        xsize 500
        background Solid("#0f0d1af8")
        xpadding 40
        ypadding 32

        vbox:
            spacing 18
            xalign 0.5

            ## 标题
            vbox:
                spacing 6
                xalign 0.5
                add Solid("#d4a942") xsize 240 ysize 1 xalign 0.5
                text "人际关系影响" size 20 color "#d4a942" font "msyh.ttf" bold True xalign 0.5
                add Solid("#d4a942") xsize 240 ysize 1 xalign 0.5

            ## 每个NPC的效果
            for npc_name, stat_effects, desc in effects_list:
                vbox:
                    spacing 4
                    ## NPC名称
                    text "[npc_name]" size 16 color "#c8b890" font "msyh.ttf"
                    ## 说明文字
                    text "[desc]" size 13 color "#8a7e60" font "msyh.ttf"
                    ## 属性变化
                    hbox:
                        spacing 10
                        for stat_label, delta in stat_effects:
                            if delta > 0:
                                text "[stat_label] +[delta]" size 14 color "#2ecc71" font "msyh.ttf"
                            else:
                                text "[stat_label] [delta]" size 14 color "#e74c3c" font "msyh.ttf"

            ## 确认按钮
            textbutton "继续":
                xalign 0.5
                action Hide("rel_chapter_effect_summary")
                text_style "gui_button_text"
                text_font "msyh.ttf"
                text_size 18
                text_color "#d4a942"

label apply_rel_chapter_effects:
    ## 计算并应用被动效果
    $ _rel_effects = _apply_rel_effects_python()
    ## 只有存在有效效果时才显示汇总面板
    if _rel_effects:
        show screen rel_chapter_effect_summary(_rel_effects)
        $ renpy.pause(0)   ## 等待玩家点击关闭
    return
