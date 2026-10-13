default _forest_feedback_done = False

testsuite forest_feedback:
    before testcase:
        $ _test.timeout = 30.0
        $ _test.feedback_difficulty = persistent.difficulty
        $ _test.forest_privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False) until screen "main_menu" timeout 10.0
        $ persistent.privacy_agreed = _test.forest_privacy
        $ persistent.difficulty = _test.feedback_difficulty

    testcase crisis_preview:
        $ _test.feedback_difficulty = persistent.difficulty
        $ persistent.difficulty = "hard"
        run Start("test_feedback_crisis_preview") until screen "crisis_event" timeout 10.0
        assert eval (crisis_success_chance == 60)
        pause 1.0
        $ __import__("os").makedirs(config.basedir + "/outputs/feedback-balance", exist_ok=True)
        $ renpy.screenshot(config.basedir + "/outputs/feedback-balance/crisis_hard_redesigned.png")
        click "迎接挑战"
        pause 0.7
        $ renpy.screenshot(config.basedir + "/outputs/feedback-balance/crisis_result_redesigned.png")
        advance until eval (_forest_feedback_done) timeout 15.0
        $ persistent.difficulty = _test.feedback_difficulty

    testcase crisis_disabled:
        run Start("test_feedback_crisis_disabled") until screen "crisis_event" timeout 10.0
        pause 1.0
        assert eval (not has_courage(crisis_courage_cost))
        $ renpy.screenshot(config.basedir + "/outputs/feedback-balance/crisis_disabled_redesigned.png")
        click "退缩"
        advance until eval (_forest_feedback_done) timeout 15.0

    testcase crisis_required:
        run Start("test_feedback_crisis_required") until screen "crisis_event" timeout 10.0
        pause 1.0
        assert eval (not crisis_allow_skip)
        $ renpy.screenshot(config.basedir + "/outputs/feedback-balance/crisis_required_redesigned.png")
        click "迎接挑战"
        advance until eval (_forest_feedback_done) timeout 15.0

    testcase childhood_poison_research:
        run Start("test_feedback_poison_research") until screen "say" timeout 10.0
        advance until screen "choice" timeout 15.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "自行查阅药典，需要谋略35或童年毒草经历，免费。"
        advance until eval (ch3_herbalist_lead_known) timeout 15.0
        assert eval (wealth == 30 and ch3_black_liquid_sampled)

    testcase childhood_books_negotiation:
        run Start("test_feedback_books_negotiation") until screen "say" timeout 10.0
        advance until screen "choice" timeout 15.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "谈判策略“分化瓦解暗百合”"
        advance until eval (ch3_cult_leader_fate == "negotiated") timeout 20.0
        assert eval (ch3_cult_leader_fate == "negotiated")

    testcase completed_reentry:
        run Start("test_forest_feedback_completed")
        advance until eval (_forest_feedback_done) timeout 5.0

    testcase legacy_reentry:
        run Start("test_forest_feedback_legacy")
        advance until eval (_forest_feedback_done) timeout 5.0

    testcase high_stat_rewards:
        $ _high = 80
        $ _low = 20
        python:
            for _n in range(50):
                _high = _difficulty_adjusted_stat_value(_high, 3, "hard")
            for _n in range(5):
                _low = _difficulty_adjusted_stat_value(_low, 3, "hard")
        assert eval (_high == 80)
        assert eval (_low == 30)
        assert eval (_difficulty_adjusted_stat_value(80, 10, "hard") == 81)
        assert eval (_difficulty_adjusted_stat_value(80, -4, "hard") == 74)

    testcase childhood_healing:
        run Start("test_forest_feedback_healing") until screen "say" timeout 10.0
        advance until screen "choice" timeout 15.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "请教更多关于毒药的知识"
        advance until eval (vera_antidote_learned) timeout 15.0
        assert eval (vera_antidote_learned and ch3_antidote_learned)

label test_forest_feedback_completed:
    $ _forest_feedback_done = False
    $ ch3_exp_investigation_completed = True
    $ ch3_herbalist_met = True
    $ ch3_cult_leader_fate = ""
    $ _feedback_before = (intrigue, faith, crafting_skill_bonus, list(inventory_items))
    call ch3_exp_investigation
    call ch3_exp_herbalist
    python:
        assert _feedback_before == (intrigue, faith, crafting_skill_bonus, list(inventory_items))
    $ _forest_feedback_done = True
    pause
    return

label test_forest_feedback_legacy:
    $ _forest_feedback_done = False
    $ ch3_exp_investigation_completed = False
    $ ch3_herbalist_met = True
    $ ch3_cult_leader_fate = "captured"
    $ _feedback_before = (intrigue, faith, crafting_skill_bonus, list(inventory_items))
    call ch3_exp_investigation
    call ch3_exp_herbalist
    python:
        assert _feedback_before == (intrigue, faith, crafting_skill_bonus, list(inventory_items))
    $ _forest_feedback_done = True
    pause
    return

label test_forest_feedback_healing:
    $ reset_medical_fixture()
    $ ch3_herbalist_met = False
    $ ch3_exp_investigation_completed = False
    $ ch3_black_liquid_sampled = True
    $ ch3_herbalist_lead_known = True
    $ deep_mother_herb = "healing"
    $ intrigue = 10
    call ch3_exp_herbalist
    return

label test_feedback_crisis_preview:
    scene bg forest_path
    $ _forest_feedback_done = False
    $ intrigue = 50
    $ courage = 60
    $ crisis_injuries = 0
    $ dark_lily_joined = False
    $ trigger_crisis("intrigue", 6, "蒙面人的手在桌沿下按住了什么东西。这一刻——你的谎要圆得没有缝，眼神不能有半分闪躲。", "test_feedback_crisis_done", "test_feedback_crisis_done", failure_injury=False)
    call crisis_encounter
    return

label test_feedback_crisis_done:
    $ _forest_feedback_done = True
    pause
    return

label test_feedback_poison_research:
    $ deep_mother_herb = "poison"
    $ intrigue = 10
    $ wealth = 30
    $ ch3_herbalist_lead_known = False
    call ch3_exp_crime_scene
    return

label test_feedback_books_negotiation:
    $ deep_forbidden_choice = "study"
    $ intrigue = 45
    $ ch3_cult_infiltrated = True
    $ ch3_cult_leader_fate = ""
    call ch3_exp_confrontation
    return

label test_feedback_crisis_disabled:
    scene bg forest_path
    $ _forest_feedback_done = False
    $ courage = 5
    $ crisis_injuries = 2
    $ trigger_crisis("intrigue", 6, "", "test_feedback_crisis_done", "test_feedback_crisis_done", failure_injury=False)
    call crisis_encounter
    $ _forest_feedback_done = True
    pause
    return

label test_feedback_crisis_required:
    scene bg forest_path
    $ _forest_feedback_done = False
    $ courage = 60
    $ crisis_injuries = 0
    $ trigger_crisis("intrigue", 6, "", "test_feedback_crisis_done", "test_feedback_crisis_done", allow_skip=False, failure_injury=False)
    call crisis_encounter
    return
