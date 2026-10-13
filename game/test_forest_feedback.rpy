default _forest_feedback_done = False

testsuite forest_feedback:
    before testcase:
        $ _test.timeout = 30.0
        $ _test.forest_privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False) until screen "main_menu" timeout 10.0
        $ persistent.privacy_agreed = _test.forest_privacy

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
