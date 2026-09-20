testsuite test_court_choices:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.font_scale = preferences.font_size
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ preferences.font_size = _test.font_scale

    testcase tax_receipt_and_report:
        run Start("test_court_tax")
        advance until screen "choice" timeout 20.0
        assert eval (court_aid_received and court_tax_months == 12 and wealth == 30)
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "履行约定，送出已经核实的北方军情"
        advance until eval (_court_test_done) timeout 20.0
        assert eval (court_report_choice == "sent" and rel_queen == 3 and wealth == 30 and court_report_reply_seen)

    testcase actual_audience_preserves_commercial_education:
        run Start("test_court_audience")
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "提出附加条件——请求减免税赋"
        advance until screen "choice" timeout 20.0
        assert eval (court_aid_choice == "tax" and court_tax_months == 12)
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "只说不知——隐瞒暗百合"
        advance until eval (court_aid_received) timeout 20.0
        assert eval (court_aid_received and court_tax_months == 12)

    testcase save_load_retains_fulfilled_contract:
        $ renpy.session["court_contract_loaded"] = False
        run Start("test_court_broken")
        advance until eval (_court_test_done) timeout 20.0
        run FileSave("court-contract", confirm=False)
        $ court_report_choice = ""
        $ court_tax_months = 99
        run Function(test_court_load_once)
        pause until eval (court_report_choice == "broken") timeout 10.0
        assert eval (court_pact_reviewed and court_tax_months == 0 and court_garrison_status == "hostile")

    testcase large_text_preview:
        run Start("test_court_copy_preview")
        pause until screen "say" timeout 10.0
        pause 0.5
        $ test_estate_capture("court-large-text")
        assert eval (renpy.get_screen_variable("_say_window_height", screen="say") < config.screen_height)

    testcase withheld_report_and_royal_command:
        run Start("test_court_garrison")
        advance until screen "choice" timeout 20.0
        assert eval (court_garrison_status == "royal_command")
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "暂缓递交，先等两军说明来意"
        advance until eval (_court_test_done) timeout 20.0
        assert eval (court_report_choice == "withheld" and rel_queen == -3 and wealth == 30)

    testcase rescue_breaks_report_obligation:
        run Start("test_court_broken")
        advance until eval (_court_test_done) timeout 20.0
        assert eval (court_report_choice == "broken" and court_garrison_status == "hostile" and rel_queen == 0)

    testcase legacy_has_no_invented_promise:
        run Start("test_court_legacy")
        advance until eval (_court_test_done) timeout 10.0
        assert eval (not court_aid_received and not court_pact_reviewed and court_report_choice == "" and court_garrison_status == "")

    testcase evacuation_only_counts_once:
        run Start("test_court_preparation")
        advance until eval (_court_test_done) timeout 15.0
        assert eval (ch5_preparation_reviewed and ch5_exp_defender_bonus == 3)

    testcase repaired_walls_reduce_casualties:
        run Start("test_court_skirmish_walls")
        advance until screen "choice" timeout 15.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "冷静地拒绝"
        advance until screen "choice" timeout 15.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "正面迎击——用弓箭和城防阻击"
        advance until eval (ch5_exp_skirmish_result != "") timeout 20.0
        assert eval (ch5_exp_skirmish_result == "victory" and ch5_exp_casualties == 3)

    testcase other_priority_keeps_frontal_cost:
        run Start("test_court_skirmish_evacuation")
        advance until screen "choice" timeout 15.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "冷静地拒绝"
        advance until screen "choice" timeout 15.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "正面迎击——用弓箭和城防阻击"
        advance until eval (ch5_exp_skirmish_result != "") timeout 20.0
        assert eval (ch5_exp_skirmish_result == "pyrrhic" and ch5_exp_casualties == 7)

    testcase scouts_cover_ambush_withdrawal:
        run Start("test_court_skirmish_scouts")
        advance until screen "choice" timeout 15.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "冷静地拒绝"
        advance until screen "choice" timeout 15.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "伏击——引诱他们进入埋伏圈"
        advance until eval (ch5_exp_skirmish_result != "") timeout 20.0
        assert eval (ch5_exp_skirmish_result == "victory" and ch5_exp_casualties == 1)

label test_court_payoff(mode):
    call test_journey_setup
    $ _court_test_done = False
    $ court_aid_choice = "" if mode == "legacy" else ("tax" if mode == "tax" else "garrison")
    $ court_tax_months = 12 if mode == "tax" else 0
    $ court_aid_received = False
    $ court_pact_reviewed = False
    $ court_report_choice = ""
    $ court_report_reply_seen = False
    $ court_garrison_status = ""
    $ court_break_known = mode == "broken"
    $ rel_queen = 0
    scene bg study
    call court_aid_receipt
    call court_aid_receipt
    scene bg great_hall
    call court_pact_followup
    call court_pact_followup
    call court_report_reply
    call court_report_reply
    $ _court_test_done = True
    pause
    return

label test_court_preparation:
    call test_journey_setup
    $ _court_test_done = False
    $ ch5_preparation_priority = "evacuation"
    $ ch5_preparation_reviewed = False
    $ ch5_exp_defender_bonus = 0
    scene bg great_hall
    call ch5_preparation_followup
    call ch5_preparation_followup
    $ _court_test_done = True
    pause
    return

label test_court_skirmish(priority):
    call test_journey_setup
    $ ch5_preparation_priority = priority
    $ ch5_exp_skirmish_result = ""
    $ ch5_exp_casualties = 0
    jump ch5_exp_skirmish

label test_court_tax:
    call test_court_payoff("tax")
    return

label test_court_garrison:
    call test_court_payoff("garrison")
    return

label test_court_broken:
    call test_court_payoff("broken")
    return

label test_court_legacy:
    call test_court_payoff("legacy")
    return

label test_court_skirmish_walls:
    call test_court_skirmish("walls")
    return

label test_court_skirmish_evacuation:
    call test_court_skirmish("evacuation")
    return

label test_court_skirmish_scouts:
    call test_court_skirmish("scouts")
    return

label test_court_audience:
    call test_journey_setup
    $ court_aid_received = False
    $ court_aid_choice = ""
    $ court_tax_months = 0
    $ prologue_study_focus = "commerce"
    $ council_outcome = "支持"
    jump ch4_throne

label test_court_copy_preview:
    call test_journey_setup
    $ preferences.font_size = 1.5
    scene bg great_hall
    "报告里列着北方军队的动向。你收了王后的援助，也答应过按月送去军情，本该履行约定。可如今两军正向艾登堡逼近，她会不会利用这份情报对付艾登堡？你还不知道她的打算，不敢轻易把报告交出去。"
    pause
    return

init python:
    def test_court_load_once():
        if not renpy.session.get("court_contract_loaded", False):
            renpy.session["court_contract_loaded"] = True
            renpy.load("1-court-contract")
