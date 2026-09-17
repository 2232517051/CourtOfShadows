testsuite test_battle_supplies:
    before testcase:
        $ _test.supply_privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.supply_privacy

    testcase supplies_and_effects:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        $ add_item("stamina_potion")
        $ add_item("war_paint")
        $ add_item("potent_medicine")
        click "开始演练"
        pause until screen "combat_screen" timeout 5.0
        pause 0.8
        assert eval (combat_item_reason("health_potion") is not None)
        assert eval (combat_item_reason("stamina_potion") is not None)
        click "物品"
        pause 0.4
        $ test_estate_capture("supplies-full-health")
        click "返回"
        run SetVariable("combat_player_hp", combat_player_max_hp - 10)
        run SetVariable("combat_player_bleed_turns", 2)
        run SetVariable("combat_enemy_stunned", True)
        assert eval ("10点生命" in battle_supply_effect("bandage") and "解除流血" in battle_supply_effect("bandage"))
        $ _test.bandages = get_item_qty("bandage")
        click "物品"
        click "绷带"
        pause 0.4
        $ test_estate_capture("supplies-bandage-preview")
        assert eval (get_item_qty("bandage") == _test.bandages and combat_turn == 1)
        click "使用"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (combat_player_hp == combat_player_max_hp and combat_player_bleed_turns == 0)
        assert eval (get_item_qty("bandage") == _test.bandages - 1)
        run SetVariable("combat_buff_turns", 2)
        assert eval (combat_item_reason("war_paint") is not None)
        assert eval ("立即撤退" in battle_supply_effect("smoke_bomb"))
