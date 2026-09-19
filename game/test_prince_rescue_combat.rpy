testsuite test_prince_rescue_combat:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.difficulty = persistent.difficulty
        $ persistent.privacy_agreed = True
        $ persistent.difficulty = "normal"
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ persistent.difficulty = _test.difficulty

    testcase victory_reaches_prince:
        run Start("test_rescue_combat_entry")
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        pause 0.5
        click "硬闯——直接杀出去"
        advance until screen "combat_preview" timeout 10.0
        assert eval (battle_visual_enabled("palace_guard") and battle_background().endswith("dungeon-passage-v1.png"))
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        assert eval (battle_actor_image().endswith("leather-spear.png") and battle_enemy_image().endswith("palace-guard-v1.png"))
        pause 0.6
        $ test_estate_capture("rescue-guard-battle")
        click "突刺"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (combat_enemy_stamina == 100 and not combat_player_first_strike)
        $ combat_player_bleed_turns = 2
        $ combat_player_bleed_dmg = 3
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        click "继续"
        advance until screen "choice" timeout 15.0
        assert eval (ch4_rescue_bleeding and not ch4_rescue_care_done)
        assert eval (any("护城河的水冰冷刺骨" in h.what for h in _history_list) and any("城墙上的信号灯亮了" in h.what for h in _history_list))
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        pause 0.5
        click "用绷带包扎（消耗一卷，止血；不消除重伤）"
        advance until screen "choice" timeout 15.0
        assert eval (ch4_rescue_bandaged and ch4_rescue_care_done and not ch4_rescue_bleeding)
        assert "问他是否还有没说出口的理由"
        assert eval (ch4_rescue_combat_outcome == "victory" and power == 25 and wealth == 30 and loyalty == 50 and not ch4_rescue_partial and not combat_active)

    testcase defeat_retains_injury:
        run Start("test_rescue_combat_entry")
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        pause 0.5
        click "硬闯——直接杀出去"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        run Show("_test_finish_battle", outcome="defeat")
        pause until screen "combat_defeat" timeout 5.0
        assert eval (combat_defeat_stat_text() == "无属性扣除")
        click "继续"
        advance until screen "choice" timeout 15.0
        assert eval (ch4_rescue_combat_outcome == "defeat" and injury_head + injury_body + injury_limb == 1 and power == 20 and loyalty == 50 and not ch4_rescue_partial)
        assert "问他是否还有没说出口的理由"

    testcase partial_rescue_skips_palace_aftercare:
        run Start("test_partial_rescue_aftercare_entry")
        advance until screen "choice" timeout 15.0
        assert "问他是否还有没说出口的理由"
        assert eval (not ch4_rescue_care_done and not ch4_rescue_bandaged and get_item_qty("bandage") == _partial_bandages)
        assert eval (not any("护城河的水冰冷刺骨" in h.what or "雷恩接过缰绳，让你先腾出手" in h.what for h in _history_list))

    testcase smoke_in_fight:
        run Start("test_rescue_combat_entry")
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        pause 0.5
        click "硬闯——直接杀出去"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        advance until screen "choice" timeout 15.0
        assert eval (ch4_rescue_combat_outcome == "retreat" and not has_item("smoke_bomb") and power == 20 and not ch4_rescue_partial)
        assert "问他是否还有没说出口的理由"

label test_partial_rescue_aftercare_entry:
    call test_journey_setup
    $ ch4_rescue_partial = True
    $ ch4_rescue_bleeding = True
    $ ch4_rescue_care_done = False
    $ ch4_rescue_bandaged = False
    $ _partial_bandages = get_item_qty("bandage")
    jump ch4_rescue_aftermath

label test_rescue_combat_entry:
    call test_journey_setup
    $ power = 20
    $ wealth = 30
    $ loyalty = 50
    $ ch4_rescue_partial = False
    $ ch4_rescue_smoke_used = False
    $ ch4_rescue_combat_outcome = None
    $ ch4_rescue_bleeding = False
    $ ch4_rescue_bandaged = False
    $ ch4_rescue_care_done = False
    $ add_item("bandage")
    $ add_item("hunting_spear")
    $ equip_item("hunting_spear")
    scene bg dungeon
    jump ch4_rescue_patrol
