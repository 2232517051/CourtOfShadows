testsuite test_deserter_ambush:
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
        run Start("test_deserter_event") until screen "random_event_screen" timeout 10.0
        click "上前救助「也许真有伤兵」"
        advance until screen "combat_preview" timeout 10.0
        assert eval (battle_visual_enabled("deserter") and battle_enemy_image().endswith("deserter-v1.png"))
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        assert eval (not combat_is_sparring() and not captain_support_present())
        pause 0.6
        $ test_estate_capture("deserter-combat")
        click "突刺"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (combat_enemy_hp < combat_enemy_max_hp and not combat_player_first_strike)
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        click "继续"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (deserter_ambush_outcome == "victory" and power == 23 and wealth == 27 and loyalty == 50)
        click "继续"
        pause until eval (_deserter_test_done) timeout 5.0
        assert eval (not combat_active and combat_visual_scene is None)

    testcase defeat:
        run Start("test_deserter_event") until screen "random_event_screen" timeout 10.0
        click "上前救助「也许真有伤兵」"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        run Show("_test_finish_battle", outcome="defeat")
        pause until screen "combat_defeat" timeout 5.0
        click "继续"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (deserter_ambush_outcome == "defeat" and power == 18 and loyalty == 47 and wealth == 30)
        assert eval (injury_head + injury_body + injury_limb == 1 and not _re_is_success)

    testcase smoke_retreat:
        run Start("test_deserter_event") until screen "random_event_screen" timeout 10.0
        click "上前救助「也许真有伤兵」"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (deserter_ambush_outcome == "retreat" and not has_item("smoke_bomb") and power == 20 and wealth == 30 and loyalty == 50)
        assert eval (_re_outcome is _random_events["deserter_ambush"]["choices"][1]["retreat"] and not _re_is_success)

    testcase peaceful_surrender:
        run Start("test_deserter_event") until screen "random_event_screen" timeout 10.0
        $ loyalty = 60
        $ _test.expected_loyalty = loyalty + battle_stat_delta("loyalty", 8)
        click "以仁感化「喊话招降」"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (deserter_ambush_outcome is None and not combat_active and power == 23 and loyalty == _test.expected_loyalty and reputation == 25)

label test_deserter_event:
    call test_journey_setup
    $ add_item("hunting_spear")
    $ equip_item("hunting_spear")
    $ power = 20
    $ loyalty = 50
    $ reputation = 20
    $ intrigue = 30
    $ deserter_ambush_outcome = None
    $ _deserter_test_done = False
    call _random_event_handler(_random_events["deserter_ambush"])
    $ _deserter_test_done = True
    pause
    return
