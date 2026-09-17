testsuite test_battle_visuals:
    before testcase:
        $ _test.battle_privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.battle_privacy

    testcase loadout_and_battle:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        pause 0.5
        $ test_estate_capture("battle-sword-leather")
        click "猎矛"
        click "锁子甲"
        assert eval (equipped_weapon == "hunting_spear" and equipped_armor == "chainmail")
        pause 0.5
        $ test_estate_capture("battle-spear-chain")
        click "开始演练"
        pause until screen "combat_screen" timeout 5.0
        pause 0.5
        $ test_estate_capture("battle-stage")
        assert eval (battle_visual_supported() and combat_player_first_strike)
        click "突刺"
        pause 0.3
        $ test_estate_capture("battle-targets")
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        click "换武器"
        click "铁剑"
        pause until eval (combat_turn == 3 and combat_phase == "player") timeout 5.0
        assert eval (equipped_weapon == "iron_sword" and has_item("hunting_spear") and not combat_player_first_strike)
        assert eval (combat_player_accuracy == calc_player_combat_stats()["accuracy"])
        $ combat_player_stamina = 10
        $ combat_stance = "offensive"
        $ _test.battle_hp = combat_enemy_hp
        $ _test.battle_turn = combat_turn
        $ combat_attack_type = "slash"
        $ execute_player_attack("body")
        assert eval (combat_turn == _test.battle_turn and combat_enemy_hp == _test.battle_hp and combat_phase == "player")
        click "药 物品"
        click "烟雾弹"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        pause until screen "battle_demo_loadout" timeout 5.0

    testcase unarmed:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        click "卸下武器"
        click "卸下护甲"
        assert eval (equipped_weapon is None and equipped_armor is None)
        pause 0.5
        $ test_estate_capture("battle-unarmed")
        click "开始演练"
        pause until screen "combat_screen" timeout 5.0
        assert eval (battle_visual_supported())
        click "拳击"
        click "返回"

    testcase save_load_appearance:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        click "猎矛"
        click "锁子甲"
        click "开始演练"
        pause until screen "combat_screen" timeout 5.0
        run FileSave("battle-appearance", confirm=False)
        pause 0.2
        $ equipped_weapon = "iron_sword"
        $ equipped_armor = "leather_armor"
        run Function(test_battle_load_once)
        pause until eval (equipped_weapon == "hunting_spear" and equipped_armor == "chainmail") timeout 10.0
        pause 0.5
        $ test_estate_capture("battle-loaded")
        assert eval (battle_visual_supported() and combat_phase == "player")

    testcase menu_entry:
        pause until screen "main_menu" timeout 10.0
        pause 0.5
        $ test_estate_capture("battle-main-menu")
        click "战斗演练"
        pause until screen "battle_demo_loadout" timeout 10.0

    testcase registered_layer_matrix:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        click "卸下护甲"
        click "卸下武器"
        pause 0.3
        $ test_estate_capture("registered-cloth-unarmed")
        click "铁剑"
        pause 0.3
        $ test_estate_capture("registered-cloth-sword")
        click "猎矛"
        pause 0.3
        $ test_estate_capture("registered-cloth-spear")
        click "皮甲"
        click "卸下武器"
        pause 0.3
        $ test_estate_capture("registered-leather-unarmed")
        click "铁剑"
        pause 0.3
        $ test_estate_capture("registered-leather-sword")
        click "猎矛"
        pause 0.3
        $ test_estate_capture("registered-leather-spear")
        click "锁子甲"
        click "卸下武器"
        pause 0.3
        $ test_estate_capture("registered-chain-unarmed")
        click "铁剑"
        pause 0.3
        $ test_estate_capture("registered-chain-sword")
        click "猎矛"
        pause 0.3
        $ test_estate_capture("registered-chain-spear")
        $ test_registered_layer_contract()

    testcase equipment_combinations:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        $ _test.sword_stats = calc_player_combat_stats()
        click "猎矛"
        assert eval (get_item_count("iron_sword") == 1 and get_item_count("hunting_spear") == 0)
        assert eval (calc_player_combat_stats()["first_strike"] and calc_player_combat_stats()["accuracy"] != _test.sword_stats["accuracy"])
        pause 0.4
        $ test_estate_capture("equipment-spear-leather")
        click "锁子甲"
        assert eval (calc_player_combat_stats()["defense"] > _test.sword_stats["defense"] and calc_player_combat_stats()["dodge"] < _test.sword_stats["dodge"])
        click "铁剑"
        pause 0.4
        $ test_estate_capture("equipment-sword-chain")
        click "皮甲"
        assert eval (calc_player_combat_stats() == _test.sword_stats)
        click "卸下武器"
        click "卸下护甲"
        assert eval (all(get_item_count(i) == 1 for i in ("iron_sword", "hunting_spear", "leather_armor", "chainmail")))
        $ test_equipment_round_trips()
        pause 0.4
        $ test_estate_capture("equipment-round-trips")

init python:
    def test_registered_layer_contract():
        for armor in BATTLE_ARMORS:
            for weapon in BATTLE_WEAPONS:
                layers = battle_actor_layers(weapon, armor)
                assert layers.count("hand_left.png") == 1
                assert layers.count("hand_right.png") == 1
                for layer in layers:
                    path = BATTLE_LAYER_ROOT + layer
                    assert renpy.loadable(path), path
                    assert renpy.image_size(path) == (1254, 1254), path
                if weapon:
                    assert layers.index("hand_right.png") > layers.index(BATTLE_WEAPONS[weapon])
                if weapon == "hunting_spear":
                    assert layers.index("hand_left.png") > layers.index("spear.png")

    def test_equipment_round_trips():
        items = ("iron_sword", "hunting_spear", "leather_armor", "chainmail")
        for repeat in range(30):
            for item in items:
                assert equip_item(item)
                assert all(get_item_count(i) + int(get_equipped(items_database[i]["type"]) == i) == 1 for i in items)
            assert unequip_slot("weapon")
            assert unequip_slot("armor")
            assert all(get_item_count(i) == 1 for i in items)
        assert equip_item("iron_sword")
        assert equip_item("leather_armor")

    def test_battle_load_once():
        if not renpy.session.get("battle_appearance_loaded", False):
            renpy.session["battle_appearance_loaded"] = True
            renpy.load("1-battle-appearance")
