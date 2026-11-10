testsuite test_feedback_campaign:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.feedback_font = preferences.font_size
        $ _test.feedback_difficulty = persistent.difficulty
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ preferences.font_size = _test.feedback_font
        $ persistent.difficulty = _test.feedback_difficulty

    testcase early_decree_strength:
        run Start("test_feedback_council_military")
        advance until screen "choice" timeout 20.0
        assert eval (early_regulars == 60)
        run MainMenu(confirm=False)
        run Start("test_feedback_council_civil")
        advance until screen "choice" timeout 20.0
        assert eval (early_regulars == 40)

    testcase logistics_are_not_combatants:
        run Start("test_feedback_logistics")
        advance until eval (iron_total_troops > 0) timeout 20.0
        assert eval (iron_logistics == 200 and iron_player_militia == 50)
        assert eval (iron_total_troops == 250 and iron_enemy_troops == 1600)

    testcase broken_baron_alliance_not_double_counted:
        run Start("test_feedback_northern")
        advance until eval (iron_total_troops > 0) timeout 20.0
        assert eval (iron_allied_troops == iron_neighbor_levies)
        assert eval (iron_enemy_troops == 3000)

    testcase preparation_opens_distinct_approaches:
        run Start("test_feedback_preparation")
        pause until eval (_feedback_checks_done) timeout 10.0
        assert eval (_feedback_checks_done)

    testcase contract_receipts_and_reentry:
        run Start("test_feedback_contract")
        pause until eval (_feedback_contract_done) timeout 10.0
        assert eval (_feedback_contract_done)

    testcase badge_requires_current_route:
        run Start("test_feedback_badge_missing")
        advance until screen "choice" timeout 10.0
        assert eval (not any("银质徽章" in i.caption for i in renpy.get_screen("choice").scope["items"]))
        run MainMenu(confirm=False)
        run Start("test_feedback_badge_present")
        advance until screen "choice" timeout 10.0
        assert eval (any("银质徽章" in i.caption for i in renpy.get_screen("choice").scope["items"]))
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "出示在密道中找到的银质徽章"
        advance until screen "choice" timeout 20.0

    testcase archive_content_and_dagger:
        run Start("test_feedback_archive")
        pause until eval (_feedback_archive_done) timeout 10.0
        assert eval (_feedback_archive_done)
        run Show("collectible_detail", item_name=collectible_items["messenger_badge"][0], item_type=collectible_items["messenger_badge"][1], item_desc=collectible_items["messenger_badge"][2], item_text=collectible_items["messenger_badge"][3])
        pause 0.5
        $ renpy.screenshot(config.basedir + "/outputs/feedback-complete-audit/messenger-badge.png")
        $ preferences.font_size = 1.5
        pause 0.5
        $ renpy.screenshot(config.basedir + "/outputs/feedback-complete-audit/messenger-badge-large.png")

    testcase cipher_lesson_choice:
        run Start("test_feedback_cipher")
        advance until screen "choice" timeout 25.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "第二句是谎话——你说那句话的时候嘴角抽了一下"
        advance until screen "choice" timeout 15.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        assert eval (any("取四句的第一个字" in i.caption for i in renpy.get_screen("choice").scope["items"]))
        $ renpy.screenshot(config.basedir + "/outputs/feedback-complete-audit/cipher-choice.png")
        click "取四句的第一个字"
        advance until eval (ch1_deep_elena_first_lesson) timeout 25.0
        assert eval (ch1_deep_elena_first_lesson)

    testcase detachment_leaves_field_army:
        run Start("test_feedback_detachment")
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "让雷恩指挥前锋，自己统领全局"
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "留下食物和士兵守这里"
        advance until eval (iron_detached_troops == 10) timeout 10.0
        assert eval (iron_total_troops == 240)

    testcase famine_purchase_requires_funds:
        run Start("test_feedback_famine")
        advance until screen "choice" timeout 20.0
        assert eval (not any("购买粮食" in i.caption or "亲自下村" in i.caption for i in renpy.get_screen("choice").scope["items"]))
        assert eval (len([i for i in renpy.get_screen("choice").scope["items"] if i.action]) >= 2)
        $ wealth = 50
        $ set_gold(0)
        assert eval (not can_fund_famine_cost(3))
        $ persistent.difficulty = "hard"
        $ set_gold(1000)
        assert eval (can_fund_famine_cost(20))
        $ wealth = max(1, abs(get_difficulty_multiplier(-20))) - 1
        assert eval (not can_fund_famine_cost(20))

label test_feedback_famine:
    $ _new_run_bootstrap_done = True
    $ wealth = 0
    $ loyalty = 100
    $ built_granary = False
    $ governance_events_seen = []
    jump gov_famine_crisis

label test_feedback_detachment:
    $ _new_run_bootstrap_done = True
    $ iron_total_troops = 250
    $ iron_detached_troops = 0
    jump ch5_vanguard_choice

label test_feedback_cipher:
    $ _new_run_bootstrap_done = True
    call ch1_deep_elena_lesson
    pause
    return

label test_feedback_badge_missing:
    $ _new_run_bootstrap_done = True
    $ intrigue = 100
    $ ch3_messenger_badge_obtained = False
    jump ch3_lily_contact_choices

label test_feedback_badge_present:
    $ _new_run_bootstrap_done = True
    $ intrigue = 0
    $ ch3_messenger_badge_obtained = True
    jump ch3_lily_contact_choices

label test_feedback_archive:
    $ _new_run_bootstrap_done = True
    python:
        inventory_items = []
        story_delivery_sources = set()
        story_delivery_pending = {}
        assert deliver_story_items("father_knife", "刻花小刀", {"dagger": 1}) == "received"
        assert has_item("dagger")
        deliver_story_items("father_knife", "刻花小刀", {"dagger": 1})
        assert get_item_qty("dagger") == 1
        _feedback_archive_done = True
    pause
    return

label test_feedback_council_military:
    $ _new_run_bootstrap_done = True
    $ first_decree = "军事"
    jump ch1_exp_morning_council

label test_feedback_council_civil:
    $ _new_run_bootstrap_done = True
    $ first_decree = "民生"
    jump ch1_exp_morning_council

label test_feedback_logistics:
    $ _new_run_bootstrap_done = True
    $ power = 40
    $ loyalty = 30
    $ reputation = 40
    $ built_granary = True
    $ famine_prevented = True
    $ prince_ally = True
    $ prince_betrayed = False
    jump ending_iron_lord

label test_feedback_northern:
    $ _new_run_bootstrap_done = True
    $ northern_lords_unified = True
    $ alliance_baron = True
    $ resist_route = True
    jump ending_iron_lord

label test_feedback_preparation:
    $ _new_run_bootstrap_done = True
    python:
        wealth = 0
        faith = 0
        intrigue = 0
        rel_elena = 0
        spy_network = False
        ch1_exp_study_secret = "sealed"
        for strategy in ("", "research", "church", "guard", "gifts"):
            ch2_preparation_strategy = strategy
            assert ch2_can_discuss_wine() == (strategy == "research")
            assert ch3_can_offer_church_oath() == (strategy == "church")
            assert ch2_has_ambush_warning() == (strategy == "guard")
        wealth = 50
        faith = 50
        assert ch2_can_discuss_wine() and ch3_can_offer_church_oath()
        _feedback_checks_done = True
    pause
    return

label test_feedback_contract:
    $ _new_run_bootstrap_done = True
    python:
        for trained, total in ((False, 200), (True, 225)):
            karl_advance_paid = False
            karl_first_payment_received = False
            merchant_deal = False
            set_gold(0)
            sign_karl_contract(trained)
            assert get_gold() == 50 and merchant_deal
            sign_karl_contract(trained)
            assert get_gold() == 50
            assert settle_karl_first_month()
            assert get_gold() == total
            assert not settle_karl_first_month()
            assert get_gold() == total
        _feedback_contract_done = True
    pause
    return
