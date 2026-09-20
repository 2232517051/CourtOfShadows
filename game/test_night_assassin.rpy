testsuite test_night_assassin:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.difficulty = persistent.difficulty
        $ persistent.privacy_agreed = True
        $ persistent.difficulty = "normal"
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ persistent.difficulty = _test.difficulty

    testcase victory:
        run Start("test_night_assassin_event") until screen "random_event_screen" timeout 10.0
        click "正面交锋“与刺客搏斗”"
        advance until screen "combat_preview" timeout 10.0
        assert eval (battle_visual_enabled("study_assassin") and battle_enemy_image().endswith("study-assassin-v1.png"))
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        assert eval (not combat_is_sparring() and not captain_support_present())
        pause 0.6
        $ test_estate_capture("night-assassin-combat")
        click "突刺"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (any("突刺" in entry for entry in combat_log) and combat_turn == 2)
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        click "继续"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (night_assassin_outcome == "victory" and power == 25 and wealth == 30 and loyalty == 50 and intrigue == 33 and assassination_survived)
        click "继续"
        pause until eval (_night_test_done) timeout 5.0
        assert eval (not combat_active and combat_visual_scene is None)

    testcase defeat:
        run Start("test_night_assassin_event") until screen "random_event_screen" timeout 10.0
        click "正面交锋“与刺客搏斗”"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        $ combat_player_bleed_turns = 2
        $ combat_player_bleed_dmg = 3
        $ _test.bandages = get_item_qty("bandage")
        run Show("_test_finish_battle", outcome="defeat")
        pause until screen "combat_defeat" timeout 5.0
        assert eval (combat_defeat_stat_text() == "权力 -3")
        pause 0.5
        $ test_estate_capture("night-assassin-defeat")
        click "继续"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (night_assassin_outcome == "defeat" and power == 17 and loyalty == 50 and wealth == 25 and assassination_survived)
        assert eval (injury_head + injury_body + injury_limb == 1 and not _re_is_success)
        click "继续"
        pause until eval (_night_test_done) timeout 5.0
        assert eval (combat_player_bleed_turns == 0 and combat_player_bleed_dmg == 0)
        assert eval (injury_head + injury_body + injury_limb == 1 and get_item_qty("bandage") == _test.bandages and wealth == 25)

    testcase smoke_retreat:
        run Start("test_night_assassin_event") until screen "random_event_screen" timeout 10.0
        click "正面交锋“与刺客搏斗”"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        $ combat_player_bleed_turns = 2
        $ combat_player_bleed_dmg = 3
        $ injury_body = 1
        $ add_item("bandage", 2)
        $ _test.bandages = get_item_qty("bandage")
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (night_assassin_outcome == "retreat" and not has_item("smoke_bomb") and power == 20 and wealth == 30 and loyalty == 50)
        assert eval (_re_outcome is _random_events["night_assassin"]["choices"][0]["retreat"] and not _re_is_success)
        click "继续"
        advance until screen "choice" timeout 5.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 5.0
        pause 0.5
        click "用绷带止血（消耗一卷，不消除重伤）"
        advance until eval (_night_test_done) timeout 5.0
        assert eval (combat_player_bleed_turns == 0 and combat_player_bleed_dmg == 0 and injury_body == 1)
        assert eval (get_item_qty("bandage") == _test.bandages - 1 and not bandage_night_assassin_wound())

    testcase wounded_victory_physician:
        run Start("test_night_assassin_event") until screen "random_event_screen" timeout 10.0
        click "正面交锋“与刺客搏斗”"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        $ combat_player_bleed_turns = 2
        $ combat_player_bleed_dmg = 3
        $ injury_body = 1
        $ remove_item("bandage", get_item_qty("bandage"))
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        click "继续"
        pause until screen "random_event_result_screen" timeout 5.0
        click "继续"
        advance until screen "choice" timeout 5.0
        assert eval (len(renpy.get_screen("choice").scope["items"]) == 1)
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 5.0
        pause 0.5
        click "让侍卫去请医师"
        advance until eval (_night_test_done) timeout 5.0
        assert eval (combat_player_bleed_turns == 0 and combat_player_bleed_dmg == 0 and injury_body == 1 and wealth == 30)

    testcase classic_defeat_display:
        run Start("test_night_assassin_event") until screen "random_event_screen" timeout 10.0
        $ init_combat("study_assassin")
        run Show("combat_defeat_classic")
        pause 0.5
        assert eval (renpy.get_screen("combat_defeat_classic") is not None and combat_defeat_stat_text() == "权力 -3")
        $ test_estate_capture("night-assassin-classic-defeat")

    testcase call_guards:
        run Start("test_night_assassin_event") until screen "random_event_screen" timeout 10.0
        $ _test.guard_loyalty = loyalty + battle_stat_delta("loyalty", 3)
        click "呼叫侍卫“紧急求援”"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (night_assassin_outcome is None and not combat_active and power == 20 and loyalty == _test.guard_loyalty and assassination_survived)


label test_night_assassin_event:
    call test_journey_setup
    $ add_item("hunting_spear")
    $ equip_item("hunting_spear")
    $ power = 20
    $ loyalty = 50
    $ reputation = 20
    $ intrigue = 30
    $ assassination_survived = False
    $ night_assassin_outcome = None
    $ _night_test_done = False
    scene bg study_night
    call _random_event_handler(_random_events["night_assassin"])
    $ _night_test_done = True
    pause
    return
