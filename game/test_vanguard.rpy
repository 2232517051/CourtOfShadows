testsuite test_vanguard:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.difficulty = persistent.difficulty
        $ persistent.privacy_agreed = True
        $ persistent.difficulty = "normal"
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ persistent.difficulty = _test.difficulty

    testcase chapter_entry_victory:
        run Start("test_vanguard_chapter")
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 5.0
        pause 0.5
        click "亲自率领前锋出击"
        advance until screen "combat_preview" timeout 10.0
        assert eval (battle_visual_enabled("royal_scout") and battle_background().endswith("vanguard-field-v1.png"))
        pause 0.5
        assert eval (battle_preview_context("royal_scout") == "前锋交战 · 雷恩指挥队伍，你迎战沟边的斥候")
        $ test_estate_capture("vanguard-preview-context")
        click "迎战"
        pause until screen "combat_turn_wait" timeout 5.0
        pause 0.5
        $ test_estate_capture("vanguard-battle")
        click "斩击"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        $ combat_player_bleed_turns = 0
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        click "继续"
        advance until screen "choice" timeout 15.0
        assert eval (ch5_vanguard_outcome == "victory" and power == 53 and reputation == 52 and rel_captain == 38)
        assert eval (iron_war_score == 20 and injury_head + injury_body + injury_limb == 0)
        assert "留下食物和士兵守这里"

    testcase defeat_medical_care:
        run Start("test_vanguard_fixture")
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_turn_wait" timeout 5.0
        $ combat_player_bleed_turns = 3
        $ combat_player_bleed_dmg = 2
        run Show("_test_finish_battle", outcome="defeat")
        pause until screen "combat_defeat" timeout 5.0
        click "继续"
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 5.0
        pause 0.5
        click "回后队找医师处理"
        advance until eval (_vanguard_done) timeout 10.0
        assert eval (ch5_vanguard_outcome == "defeat" and injury_head + injury_body + injury_limb == 1)
        assert eval (power == 50 and reputation == 50 and rel_captain == 38 and iron_war_score == 20)
        assert eval (not ch5_vanguard_bleeding and combat_player_bleed_turns == 0 and not ch5_vanguard_bandaged)

    testcase smoke_and_bandage:
        run Start("test_vanguard_fixture")
        advance until screen "combat_preview" timeout 10.0
        $ _test.bandages = get_item_qty("bandage")
        click "迎战"
        pause until screen "combat_turn_wait" timeout 5.0
        $ combat_player_bleed_turns = 3
        $ combat_player_bleed_dmg = 2
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 5.0
        pause 0.5
        click "用绷带止血（消耗一卷，不消除重伤）"
        advance until eval (_vanguard_done) timeout 10.0
        assert eval (ch5_vanguard_outcome == "retreat" and not has_item("smoke_bomb") and get_item_qty("bandage") == _test.bandages - 1)
        assert eval (ch5_vanguard_bandaged and not ch5_vanguard_bleeding and combat_player_bleed_turns == 0)
        assert eval (power == 50 and reputation == 50 and rel_captain == 38 and iron_war_score == 20)

    testcase delegate_frontline:
        run Start("test_vanguard_chapter")
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 5.0
        pause 0.5
        click "让雷恩指挥前锋，自己统领全局"
        advance until screen "choice" timeout 15.0
        assert eval (ch5_vanguard_outcome is None and not combat_active and has_item("smoke_bomb"))
        assert eval (power == 51 and iron_war_score == 23 and rel_captain == 54)

label test_vanguard_setup:
    call test_journey_setup
    $ ch5_vanguard_outcome = None
    $ ch5_vanguard_bleeding = False
    $ ch5_vanguard_bandaged = False
    $ power = 50
    $ reputation = 50
    $ loyalty = 50
    $ rel_captain = 50
    $ iron_war_score = 20
    $ _vanguard_done = False
    scene bg battlefield
    return

label test_vanguard_chapter:
    call test_vanguard_setup
    jump ch5_vanguard_choice

label test_vanguard_fixture:
    call test_vanguard_setup
    call ch5_vanguard_fight
    call ch5_vanguard_fight
    $ _vanguard_done = True
    pause
    return
