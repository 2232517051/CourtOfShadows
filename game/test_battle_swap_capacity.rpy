testsuite test_battle_swap_capacity:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase full_bag_blocks_without_spending_turn:
        run Start("test_swap_full_bag") until screen "combat_screen" timeout 10.0
        click "换武器"
        click "猎矛"
        pause 0.3
        assert eval (renpy.get_screen_variable("_reason", screen="battle_weapon_picker") == "行囊已满，放不下换下的武器")
        $ _test.items = list(inventory_items)
        assert eval (not battle_swap_weapon("hunting_spear"))
        assert eval (inventory_items == _test.items and equipped_weapon == "iron_sword" and combat_turn == 1 and combat_phase == "player")
        pause 0.5
        $ test_estate_capture("weapon-swap-capacity-blocked")
        # Taking the last spear now frees a slot for the sword.
        $ remove_item("hunting_spear", 1)
        run Function(renpy.restart_interaction)
        assert eval (battle_weapon_reason("hunting_spear") == "")
        click "换上武器"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (equipped_weapon == "hunting_spear" and get_item_qty("iron_sword") == 1 and not has_item("hunting_spear"))
        assert eval (get_inventory_count() == get_max_inventory_slots() and battle_actor_image().endswith("leather-spear.png") and not combat_player_first_strike)
        $ test_estate_capture("weapon-swap-capacity-success")

    testcase full_bag_can_stack_returned_weapon:
        run Start("test_swap_full_bag") until screen "combat_screen" timeout 10.0
        # Replace another filler so both weapons remain in a full bag.
        $ inventory_items = inventory_items[:-1] + [("iron_sword", 1)]
        assert eval (get_inventory_count() == get_max_inventory_slots() and battle_weapon_reason("hunting_spear") == "")
        click "换武器"
        click "猎矛"
        click "换上武器"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (get_item_qty("hunting_spear") == 1 and get_item_qty("iron_sword") == 2 and equipped_weapon == "hunting_spear")

label test_swap_full_bag:
    $ _new_run_bootstrap_done = True
    $ battle_demo_prepare()
    $ inventory_items = [("hunting_spear", 2)] + [(iid, 1) for iid, info in items_database.items() if iid not in ("iron_sword", "hunting_spear") and not info.get("quest_item", False)][:get_max_inventory_slots() - 1]
    $ combat_visual_scene = "road_bandits"
    $ quick_menu = False
    $ init_combat("bandit")
    $ combat_enemy_hp = combat_enemy_max_hp = 500
    call combat_start_internal
    return
