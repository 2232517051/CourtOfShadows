testsuite test_field_investigation:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase victory_and_bandage:
        run Start("test_field_fight_fixture")
        advance until screen "combat_preview" timeout 10.0
        assert eval (battle_visual_enabled("forest_attacker") and battle_background().endswith("forest-fog-v1.png"))
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        pause 0.8
        $ test_estate_capture("field-fight")
        assert eval (equipped_weapon == "hunting_spear" and equipped_armor == "gambeson" and player_scarred)
        $ _test.hp = combat_player_hp
        click "突刺"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (combat_player_hp == _test.hp and not combat_player_first_strike)
        $ combat_player_bleed_turns = 2
        $ combat_player_bleed_dmg = 3
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        assert eval (combat_reward_wealth == 0 and combat_reward_power == 0 and combat_reward_reputation == 0)
        click "继续"
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "用绷带止血（消耗一卷，不消除重伤）"
        advance until eval (_field_test_done) timeout 10.0
        assert eval (ch3_field_combat_outcome == "victory" and not dark_lily_field_intel)
        assert eval (ch3_field_bandaged and get_item_qty("bandage") == 1 and injury_body == 2)
        assert eval (not combat_active and combat_visual_scene is None and combat_player_bleed_turns == 0)
        assert eval (wealth == 50 and power == 50 and not ch3_field_bandage())

    testcase actual_story_smoke:
        run Start("test_field_story_fixture")
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "亲自去失踪地点调查"
        advance until screen "item_preparation_screen" timeout 10.0
        click "整备完毕，继续"
        advance until screen "crisis_event" timeout 10.0
        assert eval (not crisis_failure_injury and crisis_injuries == 2)
        $ crisis_difficulty = 100
        click "迎接挑战"
        advance until screen "combat_preview" timeout 15.0
        assert eval (crisis_injuries == 2 and crisis_result == "fail")
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        advance until screen "choice" timeout 20.0
        assert eval (ch3_field_combat_outcome == "retreat" and get_item_qty("smoke_bomb") == 0)
        assert eval (not dark_lily_field_intel and not combat_active and combat_visual_scene is None)
        assert eval (injury_body == 2 and player_scarred)
        $ trigger_crisis("intrigue", 100, "test", "test_field_setup", "test_field_setup", courage_cost=0)
        $ resolve_crisis(True)
        assert eval (crisis_failure_injury and crisis_injuries == 3)

    testcase defeat_and_care:
        run Start("test_field_fight_fixture")
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        $ combat_player_bleed_turns = 2
        $ combat_player_bleed_dmg = 3
        run Show("_test_finish_battle", outcome="defeat")
        pause until screen "combat_defeat" timeout 5.0
        click "忍辱负重，继续前行"
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "压住伤口，回堡处理"
        advance until eval (_field_test_done) timeout 10.0
        assert eval (ch3_field_combat_outcome == "defeat" and not dark_lily_field_intel)
        assert eval (get_item_qty("bandage") == 2 and not ch3_field_bandaged and combat_player_bleed_turns == 0)
        assert eval (power == 48 and injury_body == 2 and not ch3_field_bleeding)

    testcase preparation:
        run Start("test_field_preparation_fixture") until screen "item_preparation_screen" timeout 10.0
        pause 0.5
        $ test_estate_capture("field-preparation")
        click "检查背包与装备"
        click "骑士长剑"
        click id "inventory_equip"
        run Hide("inventory_screen")
        click "整备完毕，继续"
        advance until eval (_field_test_done) timeout 5.0
        assert eval (equipped_weapon == "knight_sword" and player_scarred and injury_body == 2)

    testcase investigation_success:
        run Start("test_field_success_fixture")
        advance until screen "choice" timeout 15.0
        assert eval (dark_lily_field_intel and ch3_field_combat_outcome is None and not combat_active)
        assert eval (get_item_qty("smoke_bomb") == 1 and get_item_qty("bandage") == 2)

label test_field_setup:
    $ _new_run_bootstrap_done = True
    $ battle_demo_prepare()
    $ power = 50
    $ wealth = 50
    $ player_scarred = True
    $ injury_body = 2
    $ dark_lily_field_intel = False
    $ ch3_field_combat_outcome = None
    $ ch3_field_bleeding = False
    $ ch3_field_bandaged = False
    $ _field_test_done = False
    $ equip_item("hunting_spear")
    $ equip_item("gambeson")
    return

label test_field_fight_fixture:
    call test_field_setup
    scene bg forest_investigation
    call ch3_field_escape
    # Reentry must not run the encounter or grant/deduct anything again.
    call ch3_field_escape
    $ _field_test_done = True
    pause
    return

label test_field_story_fixture:
    call test_field_setup
    $ random_event_cooldown = 100
    $ crisis_injuries = 2
    $ courage = 100
    jump ch3_strange_signs

label test_field_preparation_fixture:
    call test_field_setup
    scene bg castle_exterior
    call item_preparation("forest_investigation")
    $ _field_test_done = True
    pause
    return

label test_field_success_fixture:
    call test_field_setup
    jump ch3_dark_lily_field_win
