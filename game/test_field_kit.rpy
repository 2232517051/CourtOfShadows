testsuite test_field_kit:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase purchase_equip_and_fight:
        run Start("test_field_kit_purchase") until screen "item_preparation_screen" timeout 10.0
        click "购买与出售"
        pause until screen "shop_screen" timeout 5.0
        $ _test.cash = get_gold()
        click id "item_buy_hunting_spear"
        click id "item_buy_gambeson"
        assert eval (get_gold() == _test.cash - 43 and has_item("hunting_spear") and has_item("gambeson"))
        click "X"
        pause until screen "item_preparation_screen" timeout 5.0
        click "检查背包与装备"
        $ _test.base = calc_player_combat_stats()
        click "猎矛"
        click id "inventory_equip"
        click "棉甲"
        click id "inventory_equip"
        assert eval (equipped_weapon == "hunting_spear" and equipped_armor == "gambeson")
        assert eval (has_item("iron_sword") and has_item("leather_armor") and not has_item("gambeson"))
        assert eval (calc_player_combat_stats()["attack"] == _test.base["attack"] + 1 and calc_player_combat_stats()["accuracy"] == _test.base["accuracy"] + 7)
        assert eval (calc_player_combat_stats()["defense"] == _test.base["defense"] + 2 and calc_player_combat_stats()["dodge"] == _test.base["dodge"] - 1)
        run Hide("inventory_screen")
        click "整备完毕，继续"
        pause until screen "combat_screen" timeout 10.0
        assert eval (battle_visual_enabled() and battle_actor_image().endswith("cloth-spear.png") and combat_player_first_strike)
        assert eval (combat_player_defense == calc_player_combat_stats()["defense"])
        pause 0.5
        $ test_estate_capture("spear-gambeson-battle")
        $ _test.hp = combat_player_hp
        $ _test.enemy_stamina = combat_enemy_stamina
        click "突刺"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (combat_player_hp == _test.hp and combat_enemy_stamina == _test.enemy_stamina and not combat_player_first_strike)
        click "换武器"
        click "铁剑"
        click "换上武器"
        pause until eval (combat_turn == 3 and combat_phase == "player") timeout 5.0
        assert eval (battle_actor_image().endswith("cloth-sword.png") and equipped_armor == "gambeson")
        click "换武器"
        click "猎矛"
        click "换上武器"
        pause until eval (combat_turn == 4 and combat_phase == "player") timeout 5.0
        assert eval (battle_actor_image().endswith("cloth-spear.png") and not combat_player_first_strike)

    testcase demo_armor_appearance:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        click "猎矛"
        click "棉甲"
        $ _test.armored = calc_player_combat_stats()
        assert eval (battle_actor_image().endswith("cloth-spear.png"))
        pause 0.5
        $ test_estate_capture("spear-gambeson-loadout")
        click "卸下护甲"
        assert eval (battle_actor_image().endswith("tunic-spear.png") and has_item("gambeson"))
        assert eval (calc_player_combat_stats()["defense"] == _test.armored["defense"] - 10 and calc_player_combat_stats()["dodge"] == _test.armored["dodge"] + 3)
        pause 0.5
        $ test_estate_capture("spear-no-armor-loadout")
        click "棉甲"
        click "开始演练"
        pause until screen "combat_screen" timeout 5.0
        assert eval (equipped_armor == "gambeson" and battle_visual_enabled())

label test_field_kit_purchase:
    $ _new_run_bootstrap_done = True
    $ battle_demo_prepare()
    $ remove_item("hunting_spear")
    $ remove_item("gambeson")
    $ set_gold(200)
    $ quick_menu = False
    scene bg castle_exterior
    call item_preparation("castle")
    $ combat_visual_scene = "road_bandits"
    $ init_combat("bandit")
    call combat_start_internal
    return
