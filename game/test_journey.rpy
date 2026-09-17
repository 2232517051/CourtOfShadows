testsuite test_journey:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
        $ _test.difficulty = persistent.difficulty
        $ persistent.difficulty = "normal"
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ persistent.difficulty = _test.difficulty

    testcase preparation_detour:
        run Start("test_journey_preparation_fixture")
        advance until screen "item_preparation_screen" timeout 15.0
        $ test_estate_capture("journey-preparation")
        click "整备完毕，继续"
        advance until screen "journey_choices" timeout 15.0
        $ test_estate_capture("journey-choices")
        click "让卫队掩护，寻找绕行的路"
        advance until eval (_journey_test_done) timeout 15.0
        assert eval (ch2_journey_outcome == "detour" and ch2_journey_done and ch2_journey_arrived)
        assert eval (wealth == 30 and get_item_qty("smoke_bomb") == 1 and get_item_qty("bandage") == 2)
        assert eval (not journey_resolve("pay") and wealth == 30)

    testcase actual_chapter_road:
        run Start("test_journey_actual_chapter")
        advance until screen "journey_choices" timeout 20.0
        click "让卫队掩护，寻找绕行的路"
        advance until eval (ch2_journey_arrived) timeout 20.0
        assert eval (ch2_journey_done and ch2_journey_outcome == "detour" and wealth == 30)
        $ test_estate_capture("journey-arrival")

    testcase deferred_care:
        run Start("test_journey_deferred_care_fixture")
        advance until eval (_journey_test_done) timeout 15.0
        assert eval (ch2_journey_care_completed and not ch2_journey_bleeding)
        assert eval (injury_body == 1 and get_item_qty("bandage") == 2 and wealth == 30)
        assert eval (combat_player_bleed_turns == 0 and not ch2_journey_bandaged)

    testcase rollback_care:
        run Start("test_journey_care_fixture")
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "用绷带包扎（消耗一卷，止血；不消除重伤）"
        pause until screen "say" timeout 5.0
        assert eval (ch2_journey_bandaged and get_item_qty("bandage") == 1)
        run Function(test_journey_rollback_once)
        pause until screen "choice" timeout 5.0
        assert eval (not ch2_journey_bandaged and ch2_journey_bleeding and get_item_qty("bandage") == 2)
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "先压住伤处，进城后求医"
        advance until eval (_journey_test_done) timeout 10.0
        assert eval (not ch2_journey_bandaged and get_item_qty("bandage") == 2)

    testcase pay:
        run Start("test_journey_fixture")
        advance until screen "journey_choices" timeout 15.0
        click "交出资财，让对方移开倒木"
        advance until eval (_journey_test_done) timeout 15.0
        assert eval (ch2_journey_outcome == "pay" and wealth == 22 and ch2_journey_arrived)

    testcase smoke:
        run Start("test_journey_fixture")
        advance until screen "journey_choices" timeout 15.0
        click "用烟雾掩护车队撤离"
        advance until eval (_journey_test_done) timeout 15.0
        assert eval (ch2_journey_outcome == "smoke" and not has_item("smoke_bomb") and wealth == 30)

    testcase resources_and_care:
        run Start("test_journey_fixture")
        advance until screen "journey_choices" timeout 15.0
        $ wealth = 7
        $ remove_item("smoke_bomb")
        assert eval (not journey_resolve("pay") and wealth == 7)
        assert eval (not journey_resolve("smoke") and ch2_journey_outcome is None)
        assert eval (not journey_bandage() and get_item_qty("bandage") == 2)
        $ ch2_journey_bleeding = True
        $ injury_body = 1
        $ combat_player_bleed_turns = 2
        $ _test.bandaged = journey_bandage()
        assert eval (_test.bandaged and get_item_qty("bandage") == 1 and injury_body == 1)
        assert eval (not journey_bandage() and combat_player_bleed_turns == 0)
        $ test_estate_capture("journey-no-resources")
        click "让卫队掩护，寻找绕行的路"
        advance until eval (_journey_test_done) timeout 15.0

    testcase combat_retreat:
        run Start("test_journey_fixture")
        advance until screen "journey_choices" timeout 15.0
        click "亲自迎战头目，卫队守住两翼"
        advance until screen "combat_preview" timeout 15.0
        click "迎战"
        pause until screen "combat_screen" timeout 10.0
        pause 0.8
        $ combat_player_bleed_turns = 2
        $ combat_player_bleed_dmg = 2
        $ injury_body = 1
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 10.0
        click "继续"
        advance until screen "choice" timeout 15.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        $ test_estate_capture("journey-aftercare")
        click "用绷带包扎（消耗一卷，止血；不消除重伤）"
        advance until eval (_journey_test_done) timeout 15.0
        assert eval (ch2_journey_bandaged and not ch2_journey_bleeding and injury_body == 1)
        assert eval (get_item_qty("bandage") == 1 and not has_item("smoke_bomb") and wealth == 30)
        assert eval (combat_visual_scene is None and not combat_active and ch2_journey_arrived)
        run FileSave("journey-aftercare", confirm=False)
        $ ch2_journey_bandaged = False
        run Function(test_journey_load_once)
        pause until eval (ch2_journey_bandaged) timeout 10.0
        assert eval (get_item_qty("bandage") == 1 and injury_body == 1 and ch2_journey_arrived)

    testcase victory:
        run Start("test_journey_fixture")
        advance until screen "journey_choices" timeout 15.0
        click "亲自迎战头目，卫队守住两翼"
        advance until screen "combat_preview" timeout 15.0
        click "迎战"
        pause until screen "combat_screen" timeout 10.0
        pause 0.8
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 10.0
        $ _test.reward = battle_stat_delta("wealth", combat_reward_wealth)
        click "继续"
        advance until eval (_journey_test_done) timeout 15.0
        assert eval (ch2_journey_outcome == "victory" and wealth == 30 + _test.reward and ch2_journey_arrived)

    testcase defeat:
        run Start("test_journey_fixture")
        advance until screen "journey_choices" timeout 15.0
        click "亲自迎战头目，卫队守住两翼"
        advance until screen "combat_preview" timeout 15.0
        click "迎战"
        pause until screen "combat_screen" timeout 10.0
        pause 0.8
        $ combat_player_bleed_turns = 2
        run Show("_test_finish_battle", outcome="defeat")
        pause until screen "combat_defeat" timeout 10.0
        click "忍辱负重，继续前行"
        advance until screen "choice" timeout 15.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "先压住伤处，进城后求医"
        advance until eval (_journey_test_done) timeout 15.0
        assert eval (ch2_journey_outcome == "defeat" and injury_head + injury_body + injury_limb > 0)
        assert eval (ch2_journey_bleeding and not ch2_journey_bandaged and get_item_qty("bandage") == 2)

label test_journey_preparation_fixture:
    call test_journey_setup
    scene bg study
    call ch2_journey_preparation
    jump test_journey_run

label test_journey_fixture:
    call test_journey_setup
    jump test_journey_run

label test_journey_setup:
    $ _new_run_bootstrap_done = True
    $ _journey_test_done = False
    $ combat_active = False
    $ init_starting_inventory()
    $ equip_item("iron_sword")
    $ equip_item("leather_armor")
    $ add_item("smoke_bomb")
    $ wealth = 30
    $ ch2_journey_outcome = None
    $ ch2_journey_done = False
    $ ch2_journey_arrived = False
    $ ch2_journey_care_completed = False
    $ ch2_journey_bleeding = False
    $ ch2_journey_bandaged = False
    $ injury_head = 0
    $ injury_body = 0
    $ injury_limb = 0
    scene bg forest_path
    return

label test_journey_run:
    call ch2_journey_encounter
    call ch2_journey_arrival
    $ _journey_test_done = True
    pause
    return

init python:
    def test_journey_load_once():
        if not renpy.session.get("journey_loaded", False):
            renpy.session["journey_loaded"] = True
            renpy.load("1-journey-aftercare")

label test_journey_actual_chapter:
    call test_journey_setup
    jump ch2_road_approach

label test_journey_care_fixture:
    call test_journey_setup
    $ ch2_journey_bleeding = True
    call ch2_journey_aftercare
    $ _journey_test_done = True
    pause
    return

init python:
    def test_journey_rollback_once():
        if not renpy.session.get("journey_rollback", False):
            renpy.session["journey_rollback"] = True
            renpy.rollback(force=True)


label test_journey_deferred_care_fixture:
    call test_journey_setup
    $ ch2_journey_arrived = True
    $ ch2_journey_bleeding = True
    $ combat_player_bleed_turns = 2
    $ combat_player_bleed_dmg = 2
    $ injury_body = 1
    call ch2_journey_settle_care
    call ch2_journey_settle_care
    $ _journey_test_done = True
    pause
    return
