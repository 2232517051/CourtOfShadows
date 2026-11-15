## Runtime acceptance for the new postwar chapter.
default _postwar_test_returned = False

init python:
    def postwar_test_load_once():
        if not renpy.session.get("postwar_loaded", False):
            renpy.session["postwar_loaded"] = True
            renpy.load("1-postwar-regression")

    def postwar_test_export(name):
        from pathlib import Path
        headings = {"iron_self":"北境自立", "iron_crown":"铁腕领主与王子盟约", "shadow":"影中之王", "holy":"圣光守护", "people":"人民领主", "truth_home":"真相大白与返乡", "truth_court":"真相大白与赴任", "vassal":"附庸领主"}
        rows = ["# " + headings.get(name, name) + "：实测路线阅读稿", "", "以下记录本次测试实际走到的剧情，不合并互斥分支。", ""]
        for h in store._history_list:
            rows.extend([(str(h.who) + "：" if h.who else "") + h.what, ""])
        Path(config.basedir, "outputs", "postwar", name + "-阅读稿.md").write_text("\n".join(rows), encoding="utf-8")

testsuite test_postwar:
    before testcase:
        $ _test.timeout = 30.0
        $ _test.pw_privacy = persistent.privacy_agreed
        $ _test.pw_font = preferences.font_size
        $ _test.pw_transitions = preferences.transitions
        $ persistent.privacy_agreed = True
        $ preferences.transitions = 0
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.pw_privacy
        $ preferences.font_size = _test.pw_font
        $ preferences.transitions = _test.pw_transitions

    testcase iron_self:
        run Start("test_postwar_iron_self")
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "food")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        $ renpy.screenshot(config.basedir + "/outputs/postwar/food-menu.png")
        click '启用公仓留种，实行按户借粮制'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "project")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '优先疏浚水渠，确保春耕用水'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "muster")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '批准分批返乡，保留必要轮值'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "politics")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '联络旧盟友，试行共管粮站'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "companion")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '准你整理卷宗，但最终裁决权，唯我独掌。'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "relief")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '拨出50金币，先兑现登记补助'
        pause 0.1
        advance until eval (_postwar_test_returned) timeout 45.0
        assert eval (postwar_completed)
        assert eval (postwar_politics == "depots")
        assert eval (not postwar_begin(postwar_route))

    testcase iron_crown:
        run Start("test_postwar_iron_crown")
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "food")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '从商队购粮（50金币）'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "project")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '优先修复运粮道路，恢复商队通行'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "muster")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '暂留护送队，优先保障运粮安全'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "politics")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '亲自核对征用与归还名册'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "companion")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '亲自审阅所有请愿'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "relief")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '拨出50金币，先兑现登记补助'
        pause 0.1
        advance until eval (_postwar_test_returned) timeout 45.0
        assert eval (postwar_completed)
        assert eval (postwar_politics == "audit")
        assert eval (not postwar_begin(postwar_route))

        $ renpy.session["postwar_loaded"] = False
        assert eval (get_gold() == 100)
        run FileSave("postwar-regression", confirm=False)
        $ set_gold(999)
        $ postwar_food = ""
        run Function(postwar_test_load_once)
        pause until eval (postwar_food == "market") timeout 10.0
        assert eval (postwar_completed and get_gold() == 100)
        assert eval (not postwar_choose("food", "market") and get_gold() == 100)

    testcase shadow:
        run Start("test_postwar_shadow")
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "food")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '从商队购粮（35金币）'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "project")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '优先修复运粮道路，恢复商队通行'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "muster")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '批准分批返乡，保留必要轮值'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "politics")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '保护证人，用收据公开追偿'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "companion")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '准你整理卷宗，但最终裁决权，唯我独掌。'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "relief")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '公布分期日期，保留周转资金'
        pause 0.1
        advance until eval (_postwar_test_returned) timeout 45.0
        assert eval (postwar_completed)
        assert eval (postwar_politics == "witness")
        assert eval (not postwar_begin(postwar_route))

    testcase holy:
        run Start("test_postwar_holy")
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "food")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '缩减城堡用度，分批发放现有存粮'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "project")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '优先扩建现有诊所，安置伤病者'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "muster")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '暂留护送队，优先保障运粮安全'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "politics")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '教区与村代表共同核对'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "companion")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '亲自审阅所有请愿'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "relief")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '公布分期日期，保留周转资金'
        pause 0.1
        advance until eval (_postwar_test_returned) timeout 45.0
        assert eval (postwar_completed)
        assert eval (postwar_politics == "joint")
        assert eval (not postwar_begin(postwar_route))

    testcase people:
        run Start("test_postwar_people")
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "food")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '缩减城堡用度，分批发放现有存粮'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "project")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '优先疏浚水渠，确保春耕用水'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "muster")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '批准分批返乡，保留必要轮值'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "politics")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        $ preferences.font_size = 1.5
        pause 0.5
        $ renpy.screenshot(config.basedir + "/outputs/postwar/politics-large.png")
        click '当面听取各户申诉'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "companion")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '准你整理卷宗，但最终裁决权，唯我独掌。'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "relief")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '公布分期日期，保留周转资金'
        pause 0.1
        advance until eval (_postwar_test_returned) timeout 45.0
        assert eval (postwar_completed)
        assert eval (postwar_politics == "hear")
        assert eval (not postwar_begin(postwar_route))

    testcase truth_home:
        run Start("test_postwar_truth_home")
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "food")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '邀请曾受助村庄签订共济借据'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "project")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '优先修复运粮道路，恢复商队通行'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "muster")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '暂留护送队，优先保障运粮安全'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "politics")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '先归还没有争议的财物'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "companion")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '准你整理卷宗，但最终裁决权，唯我独掌。'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "relief")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '拨出50金币，先兑现登记补助'
        pause 0.1
        advance until eval (_postwar_test_returned) timeout 45.0
        assert eval (postwar_completed)
        assert eval (postwar_politics == "restitution")
        assert eval (not postwar_begin(postwar_route))

    testcase truth_court:
        run Start("test_postwar_truth_court")
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "food")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '缩减城堡用度，分批发放现有存粮'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "project")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '优先疏浚水渠，确保春耕用水'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "muster")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '批准分批返乡，保留必要轮值'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "politics")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '逐案听证，允许双方举证'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "companion")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '亲自审阅所有请愿'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "relief")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '公布分期日期，保留周转资金'
        pause 0.1
        advance until eval (_postwar_test_returned) timeout 45.0
        assert eval (postwar_completed)
        assert eval (postwar_politics == "appeals")
        assert eval (not postwar_begin(postwar_route))

    testcase vassal:
        run Start("test_postwar_vassal")
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "food")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '缩减城堡用度，分批发放现有存粮'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "project")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '优先疏浚水渠，确保春耕用水'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "muster")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '批准分批返乡，保留必要轮值'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "politics")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '按协约申请暂缓征收种粮'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "companion")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '准你整理卷宗，但最终裁决权，唯我独掌。'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "relief")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '公布分期日期，保留周转资金'
        pause 0.1
        advance until eval (_postwar_test_returned) timeout 45.0
        assert eval (postwar_completed)
        assert eval (postwar_politics == "petition")
        assert eval (not postwar_begin(postwar_route))

    testcase iron_delegates:
        run Start("test_postwar_iron_delegates")
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "food")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '缩减城堡用度，分批发放现有存粮'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "project")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '优先修复运粮道路，恢复商队通行'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "muster")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '批准分批返乡，保留必要轮值'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "politics")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '推动各城推举代表，商议轮值机制'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "companion")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '亲自审阅所有请愿'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "relief")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '公布分期日期，保留周转资金'
        pause 0.1
        advance until eval (_postwar_test_returned) timeout 45.0
        assert eval (postwar_completed)
        assert eval (postwar_politics == "delegates")
        assert eval (not postwar_begin(postwar_route))

    testcase iron_register:
        run Start("test_postwar_iron_register")
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "food")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '缩减城堡用度，分批发放现有存粮'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "project")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '优先疏浚水渠，确保春耕用水'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "muster")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '暂留护送队，优先保障运粮安全'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "politics")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '先核实各城负担，再议分摊比例'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "companion")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '准你整理卷宗，但最终裁决权，唯我独掌。'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "relief")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '拨出50金币，先兑现登记补助'
        pause 0.1
        advance until eval (_postwar_test_returned) timeout 45.0
        assert eval (postwar_completed)
        assert eval (postwar_politics == "register")
        assert eval (not postwar_begin(postwar_route))

    testcase iron_delegate:
        run Start("test_postwar_iron_delegate")
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "food")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '从商队购粮（50金币）'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "project")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '优先修复运粮道路，恢复商队通行'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "muster")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '批准分批返乡，保留必要轮值'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "politics")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '交原管事处理，留下申诉期限'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "companion")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '准你整理卷宗，但最终裁决权，唯我独掌。'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "relief")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '拨出50金币，先兑现登记补助'
        pause 0.1
        advance until eval (_postwar_test_returned) timeout 45.0
        assert eval (postwar_completed)
        assert eval (postwar_politics == "delegate")
        assert eval (not postwar_begin(postwar_route))

    testcase shadow_secret:
        run Start("test_postwar_shadow_secret")
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "food")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '从商队购粮（65金币）'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "project")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '优先疏浚水渠，确保春耕用水'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "muster")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '暂留护送队，优先保障运粮安全'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "politics")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '暗中核查，先把粮车送回'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "companion")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '亲自审阅所有请愿'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "relief")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '公布分期日期，保留周转资金'
        pause 0.1
        advance until eval (_postwar_test_returned) timeout 45.0
        assert eval (postwar_completed)
        assert eval (postwar_politics == "secret")
        assert eval (not postwar_begin(postwar_route))

    testcase holy_parish:
        run Start("test_postwar_holy_parish")
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "food")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '启用公仓留种，实行按户借粮制'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "project")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '优先修复运粮道路，恢复商队通行'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "muster")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '批准分批返乡，保留必要轮值'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "politics")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '先由教区登记，再发放救济'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "companion")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '准你整理卷宗，但最终裁决权，唯我独掌。'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "relief")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '公布分期日期，保留周转资金'
        pause 0.1
        advance until eval (_postwar_test_returned) timeout 45.0
        assert eval (postwar_completed)
        assert eval (postwar_politics == "parish")
        assert eval (not postwar_begin(postwar_route))

    testcase people_wards:
        run Start("test_postwar_people_wards")
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "food")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '缩减城堡用度，分批发放现有存粮'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "project")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '优先疏浚水渠，确保春耕用水'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "muster")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '批准分批返乡，保留必要轮值'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "politics")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '先按街坊安排临时住处'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "companion")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '亲自审阅所有请愿'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "relief")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '公布分期日期，保留周转资金'
        pause 0.1
        advance until eval (_postwar_test_returned) timeout 45.0
        assert eval (postwar_completed)
        assert eval (postwar_politics == "wards")
        assert eval (not postwar_begin(postwar_route))

    testcase vassal_installments:
        run Start("test_postwar_vassal_installments")
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "food")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '缩减城堡用度，分批发放现有存粮'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "project")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '优先修复运粮道路，恢复商队通行'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "muster")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '批准分批返乡，保留必要轮值'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "politics")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '列出分期贡单，先交可用部分'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "companion")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '亲自审阅所有请愿'
        pause 0.1
        advance until screen "choice" timeout 45.0
        assert eval (postwar_phase == "relief")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click '公布分期日期，保留周转资金'
        pause 0.1
        advance until eval (_postwar_test_returned) timeout 45.0
        assert eval (postwar_completed)
        assert eval (postwar_politics == "installments")
        assert eval (not postwar_begin(postwar_route))

label test_postwar_iron_self:
    $ _new_run_bootstrap_done = True
    $ postwar_started = False
    $ postwar_completed = False
    $ set_gold(200)
    $ self_rule_declared = True
    $ northern_lords_unified = True
    $ built_granary = True
    $ famine_prevented = True
    $ built_watchtower = True
    $ ch5_pay_advance_pension = True
    $ iron_battle_outcome = 'pyrrhic'
    $ iron_battle_dead = 60
    $ iron_battle_wounded = 100
    call postwar_play("iron_lord")
    $ postwar_test_export("iron_self")
    $ _postwar_test_returned = True
    pause
    return

label test_postwar_iron_crown:
    $ _new_run_bootstrap_done = True
    $ postwar_started = False
    $ postwar_completed = False
    $ set_gold(200)
    $ iron_postwar_policy = 'clemency'
    $ prince_pact_honored = True
    $ elena_romance = True
    call postwar_play("iron_lord")
    $ postwar_test_export("iron_crown")
    $ _postwar_test_returned = True
    pause
    return

label test_postwar_shadow:
    $ _new_run_bootstrap_done = True
    $ postwar_started = False
    $ postwar_completed = False
    $ set_gold(200)
    $ dark_lily_joined = True
    $ gov_merchant_outcome = 'regulated'
    call postwar_play("shadow_king")
    $ postwar_test_export("shadow")
    $ _postwar_test_returned = True
    pause
    return

label test_postwar_holy:
    $ _new_run_bootstrap_done = True
    $ postwar_started = False
    $ postwar_completed = False
    $ set_gold(200)
    $ built_clinic = True
    $ alliance_church = True
    $ marriage_route = True
    $ marriage_warm = True
    call postwar_play("holy_guardian")
    $ postwar_test_export("holy")
    $ _postwar_test_returned = True
    pause
    return

label test_postwar_people:
    $ _new_run_bootstrap_done = True
    $ postwar_started = False
    $ postwar_completed = False
    $ set_gold(0)
    $ harsh_with_refugees = True
    $ famine_prevented = True
    call postwar_play("peoples_lord")
    $ postwar_test_export("people")
    $ _postwar_test_returned = True
    pause
    return

label test_postwar_truth_home:
    $ _new_run_bootstrap_done = True
    $ postwar_started = False
    $ postwar_completed = False
    $ set_gold(200)
    $ truth_declined_regency = True
    $ queen_reconciled = True
    $ famine_prevented = True
    call postwar_play("truth")
    $ postwar_test_export("truth_home")
    $ _postwar_test_returned = True
    pause
    return

label test_postwar_truth_court:
    $ _new_run_bootstrap_done = True
    $ postwar_started = False
    $ postwar_completed = False
    $ set_gold(200)
    $ truth_declined_regency = False
    call postwar_play("truth")
    $ postwar_test_export("truth_court")
    $ _postwar_test_returned = True
    pause
    return

label test_postwar_vassal:
    $ _new_run_bootstrap_done = True
    $ postwar_started = False
    $ postwar_completed = False
    $ set_gold(0)
    $ rel_aldric = 0
    $ rel_captain = 0
    $ elena_romance = False
    $ marriage_route = True
    $ marriage_warm = False
    call postwar_play("vassal")
    $ postwar_test_export("vassal")
    $ _postwar_test_returned = True
    pause
    return

label test_postwar_iron_delegates:
    $ _new_run_bootstrap_done = True
    $ postwar_started = False
    $ postwar_completed = False
    $ set_gold(200)
    $ self_rule_declared = True
    $ iron_postwar_policy = 'execution'
    call postwar_play("iron_lord")
    $ postwar_test_export("iron_delegates")
    $ _postwar_test_returned = True
    pause
    return

label test_postwar_iron_register:
    $ _new_run_bootstrap_done = True
    $ postwar_started = False
    $ postwar_completed = False
    $ set_gold(200)
    $ self_rule_declared = True
    $ iron_postwar_policy = 'annexation'
    call postwar_play("iron_lord")
    $ postwar_test_export("iron_register")
    $ _postwar_test_returned = True
    pause
    return

label test_postwar_iron_delegate:
    $ _new_run_bootstrap_done = True
    $ postwar_started = False
    $ postwar_completed = False
    $ set_gold(200)
    $ iron_postwar_policy = 'annexation'
    $ prince_ally = True
    $ prince_betrayed = False
    call postwar_play("iron_lord")
    $ postwar_test_export("iron_delegate")
    $ _postwar_test_returned = True
    pause
    return

label test_postwar_shadow_secret:
    $ _new_run_bootstrap_done = True
    $ postwar_started = False
    $ postwar_completed = False
    $ set_gold(200)
    $ gov_merchant_outcome = 'monopoly'
    call postwar_play("shadow_king")
    $ postwar_test_export("shadow_secret")
    $ _postwar_test_returned = True
    pause
    return

label test_postwar_holy_parish:
    $ _new_run_bootstrap_done = True
    $ postwar_started = False
    $ postwar_completed = False
    $ set_gold(200)
    $ built_granary = True
    call postwar_play("holy_guardian")
    $ postwar_test_export("holy_parish")
    $ _postwar_test_returned = True
    pause
    return

label test_postwar_people_wards:
    $ _new_run_bootstrap_done = True
    $ postwar_started = False
    $ postwar_completed = False
    $ set_gold(200)
    call postwar_play("peoples_lord")
    $ postwar_test_export("people_wards")
    $ _postwar_test_returned = True
    pause
    return

label test_postwar_vassal_installments:
    $ _new_run_bootstrap_done = True
    $ postwar_started = False
    $ postwar_completed = False
    $ set_gold(200)
    $ rel_aldric = 0
    $ rel_captain = 0
    $ elena_romance = False
    $ marriage_route = False
    call postwar_play("vassal")
    $ postwar_test_export("vassal_installments")
    $ _postwar_test_returned = True
    pause
    return

testsuite test_postwar_visual:
    before testcase:
        $ _test.pw_privacy = persistent.privacy_agreed
        $ _test.pw_font = preferences.font_size
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.pw_privacy
        $ preferences.font_size = _test.pw_font
    testcase longest_paragraph:
        run Start("test_postwar_large_text")
        pause until screen "say" timeout 10.0
        pause 0.8
        $ renpy.screenshot(config.basedir + "/outputs/postwar/dialogue-" + ("small" if renpy.variant("small") else "desktop") + ".png")
        assert eval (renpy.get_screen_variable("_say_window_height", screen="say") < config.screen_height)

label test_postwar_large_text:
    $ _new_run_bootstrap_done = True
    $ preferences.font_size = 1.5
    scene bg council_hall
    '北境的风裹挟着三月残雪，刮过议事厅冰冷的石柱。你端坐于主位，目光扫过六城代表紧绷的面容。十二镇的粮车尚未集结，三处关隘的守备也亟待厘清。一位代表压低声音说道：“若按旧例摊派，我镇恐难支撑。”'
    pause
    return
