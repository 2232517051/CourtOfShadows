testsuite test_iron_hammer:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase purchase_equip_fight_swap:
        run Start("test_field_kit_purchase") until screen "item_preparation_screen" timeout 10.0
        click "购买与出售"
        $ _test.cash = get_gold()
        click id "item_buy_iron_mace"
        assert eval (has_item("iron_mace") and get_gold() == _test.cash - 25)
        click "X"
        click "检查背包与装备"
        click "铁锤"
        click id "inventory_equip"
        assert eval (equipped_weapon == "iron_mace" and has_item("iron_sword"))
        run Hide("inventory_screen")
        click "整备完毕，继续"
        pause until screen "combat_screen" timeout 10.0
        $ combat_enemy_hp = combat_enemy_max_hp = 500
        assert eval (battle_visual_enabled() and battle_actor_image().endswith("leather-ironhammer.png") and combat_player_armor_break == 15)
        pause 0.8
        $ test_estate_capture("iron-hammer-battle")
        click "锤击"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (any("锤击" in entry for entry in combat_log))
        click "换武器"
        click "铁剑"
        click "换上武器"
        pause until eval (combat_turn == 3 and combat_phase == "player") timeout 5.0
        assert eval (has_item("iron_mace") and combat_player_armor_break == 0)
        $ player_scarred = True
        click "换武器"
        scroll id "battle_weapon_scroll" amount 1 until "铁锤" timeout 5.0
        click "铁锤"
        pause 0.5
        $ test_estate_capture("iron-hammer-picker")
        click "换上武器"
        pause until eval (combat_turn == 4 and combat_phase == "player") timeout 5.0
        assert eval (battle_actor_image().endswith("loadouts_scarred/leather-ironhammer.png") and combat_player_armor_break == 15)
        $ test_scarred_asset_matrix()
        $ test_estate_capture("iron-hammer-scarred-battle")

    testcase all_armor_poses:
        run Start("test_iron_hammer_gallery") until screen "test_iron_hammer_gallery" timeout 10.0
        pause 0.5
        $ test_estate_capture("iron-hammer-all-poses")

screen test_iron_hammer_gallery():
    add Solid("#1b2830")
    grid 4 2:
        align (0.5, 0.5)
        for scar in (False, True):
            for armor in (None, "gambeson", "leather_armor", "chainmail"):
                add battle_loadout_path("iron_mace", armor, scar) xysize (300, 340) fit "contain"

label test_iron_hammer_gallery:
    call screen test_iron_hammer_gallery
    return
