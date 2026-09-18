testsuite test_erik_duel:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.difficulty = persistent.difficulty
        $ persistent.privacy_agreed = True
        $ persistent.difficulty = "normal"
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ persistent.difficulty = _test.difficulty

    testcase accept_victory:
        run Start("test_erik_event") until screen "random_event_screen" timeout 10.0
        click "接受决斗，亲自迎战"
        advance until screen "combat_preview" timeout 10.0
        assert eval (battle_visual_enabled("erik") and battle_enemy_image().endswith("erik-v1.png"))
        pause 0.5
        assert eval (battle_preview_context("erik") == "骑士比武 · 禁用补给 · 可随时认输")
        $ test_estate_capture("erik-duel-preview-rules")
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        assert eval (combat_is_sparring() and not ENEMY_DATABASE["erik"]["has_shield"])
        pause 0.6
        $ test_estate_capture("erik-duel-battle")
        $ _test.hp = combat_player_hp
        click "突刺"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (combat_player_hp == _test.hp and not combat_player_first_strike)
        assert eval (combat_item_reason("smoke_bomb") and not use_combat_item("smoke_bomb"))
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        pause 0.5
        $ test_estate_capture("erik-duel-victory")
        click "继续"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (erik_duel_outcome == "victory" and power == 25 and reputation == 28 and wealth == 20 and loyalty == 50)
        click "继续"
        pause until eval (_erik_test_done) timeout 5.0
        assert eval (not combat_active and combat_visual_scene is None and injury_body == 2)

    testcase accept_defeat:
        run Start("test_erik_event") until screen "random_event_screen" timeout 10.0
        click "接受决斗，亲自迎战"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        run Show("_test_finish_battle", outcome="defeat")
        pause until screen "combat_defeat" timeout 5.0
        click "继续"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (erik_duel_outcome == "defeat" and power == 22 and reputation == 12 and loyalty == 50 and injury_body == 2)

    testcase wager_victory:
        run Start("test_erik_event") until screen "random_event_screen" timeout 10.0
        click "提出赌注，再与他交锋"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        click "继续"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (erik_duel_outcome == "victory" and wealth == 38 and intrigue == 23 and reputation == 25 and power == 20)

    testcase wager_surrender:
        run Start("test_erik_event") until screen "random_event_screen" timeout 10.0
        click "提出赌注，再与他交锋"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        click "认输"
        pause until screen "combat_retreat" timeout 5.0
        pause 0.5
        $ test_estate_capture("erik-duel-surrender")
        click "继续"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (erik_duel_outcome == "retreat" and wealth == 15 and reputation == 22 and power == 20 and loyalty == 50 and injury_body == 2)

    testcase refuse:
        run Start("test_erik_event") until screen "random_event_screen" timeout 10.0
        click "婉言拒绝「不必用武力解决」"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (erik_duel_outcome is None and not combat_active and reputation == 18 and intrigue == 23)

label test_erik_event:
    call test_cedric_setup
    $ erik_duel_outcome = None
    $ power = 20
    $ reputation = 20
    $ wealth = 20
    $ intrigue = 20
    $ _erik_test_done = False
    scene bg castle_exterior
    call _random_event_handler(_random_events["duel_challenge"])
    $ _erik_test_done = True
    pause
    return
