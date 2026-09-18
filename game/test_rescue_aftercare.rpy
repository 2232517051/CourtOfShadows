testsuite test_rescue_aftercare:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase bandage_save_load:
        run Start("test_rescue_bleeding_fixture")
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        pause 0.5
        click "用绷带包扎（消耗一卷，止血；不消除重伤）"
        advance until screen "test_custody_screen" timeout 10.0
        assert eval (ch4_rescue_bandaged and ch4_rescue_care_done and not ch4_rescue_bleeding and get_item_qty("bandage") == 1 and injury_body == 1)
        assert eval (combat_player_bleed_turns == 0 and combat_player_bleed_dmg == 0)
        run FileSave("rescue-aftercare", confirm=False)
        run Function(test_custody_load, "rescue-aftercare")
        pause 0.8
        pause until eval (renpy.session.get("loaded-rescue-aftercare", False)) timeout 10.0
        assert eval (ch4_rescue_bandaged and ch4_rescue_care_done and get_item_qty("bandage") == 1 and injury_body == 1)
        assert eval (not bandage_prince_rescue_wound() and get_item_qty("bandage") == 1)

    testcase no_bandage_field_care:
        run Start("test_rescue_no_bandage_fixture")
        advance until screen "choice" timeout 10.0
        assert eval (not any("消耗一卷" in item.caption for item in renpy.get_screen("choice").scope["items"]))
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        pause 0.5
        click "先压住伤口，找人处理"
        advance until screen "test_custody_screen" timeout 10.0
        assert eval (ch4_rescue_care_done and not ch4_rescue_bandaged and not ch4_rescue_bleeding and injury_body == 1 and not has_item("bandage"))

    testcase battle_blocks_aftercare:
        run Start("test_rescue_bleeding_fixture")
        advance until screen "choice" timeout 10.0
        $ combat_active = True
        assert eval (not bandage_prince_rescue_wound() and get_item_qty("bandage") == 2 and ch4_rescue_bleeding)
        $ combat_active = False

label test_rescue_care_setup:
    call test_journey_setup
    $ ch4_rescue_combat_outcome = "defeat"
    $ ch4_rescue_bleeding = True
    $ ch4_rescue_bandaged = False
    $ ch4_rescue_care_done = False
    $ combat_player_bleed_turns = 2
    $ combat_player_bleed_dmg = 3
    $ injury_body = 1
    $ inventory_items = [("bandage", 2)]
    return

label test_rescue_bleeding_fixture:
    call test_rescue_care_setup
    call ch4_rescue_aftercare
    $ renpy.checkpoint()
    call screen test_custody_screen
    return

label test_rescue_no_bandage_fixture:
    call test_rescue_care_setup
    $ inventory_items = []
    call ch4_rescue_aftercare
    $ renpy.checkpoint()
    call screen test_custody_screen
    return
