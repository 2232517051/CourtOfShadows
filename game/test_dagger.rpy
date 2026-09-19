testsuite test_dagger:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase purchase_fight_swap:
        run Start("test_field_kit_purchase") until screen "item_preparation_screen" timeout 10.0
        $ _test.base = calc_player_combat_stats()
        click "购买与出售"
        $ _test.gold = get_gold()
        click id "item_buy_dagger"
        assert eval (has_item("dagger") and get_gold() == _test.gold - 15)
        click "X"
        click "检查背包与装备"
        click "匕首"
        click id "inventory_equip"
        assert eval (equipped_weapon == "dagger" and has_item("iron_sword"))
        run Hide("inventory_screen")
        click "整备完毕，继续"
        pause until screen "combat_screen" timeout 10.0
        assert eval (battle_visual_enabled() and battle_actor_image().endswith("leather-dagger.png"))
        assert eval (combat_player_accuracy == 15 and combat_player_crit == _test.base["crit"] + 20 and combat_player_attack == _test.base["attack"] - 2)
        $ combat_enemy_hp = combat_enemy_max_hp = 500
        pause 0.6
        $ test_estate_capture("dagger-battle")
        click "刺击"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (any("刺击" in entry for entry in combat_log))
        click "换武器"
        click "铁剑"
        click "换上武器"
        pause until eval (combat_turn == 3 and combat_phase == "player") timeout 5.0
        assert eval (combat_player_crit == _test.base["crit"] and combat_player_accuracy == _test.base["accuracy"] and get_item_qty("dagger") == 1)
        $ player_scarred = True
        click "换武器"
        scroll id "battle_weapon_scroll" amount 600
        click "匕首"
        pause 0.5
        $ test_estate_capture("dagger-picker")
        click "换上武器"
        pause until eval (combat_turn == 4 and combat_phase == "player") timeout 5.0
        assert eval (combat_player_crit == _test.base["crit"] + 20 and battle_actor_image().endswith("loadouts_scarred/leather-dagger.png") and not combat_player_first_strike)

    testcase armor_gallery:
        run Start("test_dagger_gallery") until screen "test_dagger_gallery" timeout 10.0
        pause 0.5
        $ test_estate_capture("dagger-all-armor")
        $ test_scarred_asset_matrix()

screen test_dagger_gallery():
    add Solid("#1b2830")
    grid 4 2:
        align (0.5, 0.5)
        for scar in (False, True):
            for armor in (None, "gambeson", "leather_armor", "chainmail"):
                add battle_loadout_path("dagger", armor, scar) xysize (300, 340) fit "contain"

label test_dagger_gallery:
    call screen test_dagger_gallery
    return
