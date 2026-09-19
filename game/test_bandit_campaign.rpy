testsuite test_bandit_campaign:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase report_once_no_second_cost:
        run Start("test_campaign_report")
        advance until eval (_campaign_test_done) timeout 10.0
        assert eval (ch1_mercenary_reported and wealth == 50 and ch1_exp_bandit_plan == "mercenary")

    testcase other_plans_not_resolved:
        run Start("test_campaign_other_plans")
        advance until eval (_campaign_test_done) timeout 10.0
        assert eval (not ch1_mercenary_reported and wealth == 50)

label test_campaign_report:
    $ _new_run_bootstrap_done = True
    $ _campaign_test_done = False
    $ wealth = 50
    $ ch1_exp_bandit_plan = "mercenary"
    $ ch1_mercenary_reported = False
    scene bg study
    call ch1_mercenary_campaign_report
    call ch1_mercenary_campaign_report
    $ _campaign_test_done = True
    pause
    return

label test_campaign_other_plans:
    $ _new_run_bootstrap_done = True
    $ _campaign_test_done = False
    $ wealth = 50
    $ ch1_mercenary_reported = False
    $ ch1_exp_bandit_plan = "military"
    call ch1_mercenary_campaign_report
    $ ch1_exp_bandit_plan = "negotiate"
    call ch1_mercenary_campaign_report
    $ ch1_exp_bandit_plan = "ambush"
    call ch1_mercenary_campaign_report
    $ ch1_exp_bandit_plan = ""
    call ch1_mercenary_campaign_report
    $ _campaign_test_done = True
    pause
    return
