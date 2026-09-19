testsuite test_royal_equipment:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase letter_to_battle:
        run Start("test_royal_letter")
        advance until screen "choice" timeout 25.0
        assert eval (get_item_qty("royal_blade") == 1 and griffin_known and not prince_betrayed)
        run Show("inventory_screen")
        click "王室之刃"
        click id "inventory_equip"
        assert eval (equipped_weapon == "royal_blade" and has_item("iron_sword"))
        run Hide("inventory_screen")
        run Jump("test_royal_battle")
        advance until screen "combat_preview" timeout 10.0
        pause 0.5
        $ test_estate_capture("royal-blade-preview")
        click "迎战"
        pause until screen "combat_turn_wait" timeout 5.0
        assert eval (battle_visual_enabled() and battle_actor_image().endswith("leather-royal.png") and combat_player_accuracy == 10 and combat_player_attack == 55 and combat_player_crit == 25)
        $ combat_enemy_hp = combat_enemy_max_hp = 500
        pause 0.5
        click "斩击"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        click "换武器"
        click "铁剑"
        click "换上武器"
        pause until eval (combat_turn == 3 and combat_phase == "player") timeout 5.0
        $ player_scarred = True
        click "换武器"
        scroll id "battle_weapon_scroll" amount 1000
        click "王室之刃"
        click "换上武器"
        pause until eval (combat_turn == 4 and combat_phase == "player") timeout 5.0
        assert eval (battle_actor_image().endswith("loadouts_scarred/leather-royal.png") and combat_player_accuracy == 10)
        $ test_estate_capture("royal-blade-scar-battle")

    testcase full_bag_letter:
        run Start("test_royal_full_letter")
        advance until screen "choice" timeout 25.0
        assert eval (not has_item("royal_blade") and story_delivery_pending["prince_royal_blade"]["items"] == {"royal_blade": 1})
        run Function(open_story_delivery, "prince_royal_blade")
        pause until screen "event_item_delivery_problem" timeout 5.0
        pause 0.5
        $ test_estate_capture("royal-blade-pending")
        click "重新交接"
        assert eval (not has_item("royal_blade"))
        $ remove_item(inventory_items[0][0])
        click "重新交接"
        assert eval (get_item_qty("royal_blade") == 1 and "prince_royal_blade" not in story_delivery_pending)
        run Jump("test_royal_repeat")
        advance until eval (_royal_test_done) timeout 10.0
        assert eval (get_item_qty("royal_blade") == 1)

    testcase excluded_routes:
        run Start("test_royal_excluded")
        advance until eval (_royal_test_done) timeout 10.0
        assert eval (not has_item("royal_blade") and not story_delivery_sources and not story_delivery_pending)

    testcase all_armor_gallery:
        run Start("test_royal_gallery") until screen "test_royal_gallery" timeout 5.0
        pause 0.5
        $ test_estate_capture("royal-blade-all-armor")
        $ test_scarred_asset_matrix()

screen test_royal_gallery():
    add Solid("#1b2830")
    grid len(BATTLE_ARMORS) 2:
        align (0.5, 0.5)
        for scar in (False, True):
            for armor in BATTLE_ARMORS:
                add battle_loadout_path("royal_blade", armor, scar) xysize (int(1230 / len(BATTLE_ARMORS)), 340) fit "contain"

label test_royal_setup:
    call test_journey_setup
    $ power = intrigue = faith = reputation = 50
    $ player_scarred = False
    $ prince_ally = True
    $ prince_betrayed = False
    $ griffin_known = False
    $ story_delivery_sources = set()
    $ story_delivery_pending = {}
    $ _royal_test_done = False
    return

label test_royal_letter:
    call test_royal_setup
    jump ch4_prince_morning_letter

label test_royal_full_letter:
    call test_royal_setup
    $ inventory_items = [(iid, 1) for iid, info in items_database.items() if not info.get("quest_item") and iid != "royal_blade"][:get_max_inventory_slots()]
    jump ch4_prince_morning_letter

label test_royal_repeat:
    call prince_royal_blade_delivery
    call prince_royal_blade_delivery
    $ _royal_test_done = True
    pause
    return

label test_royal_excluded:
    call test_royal_setup
    $ prince_ally = False
    call prince_royal_blade_delivery
    $ prince_ally = True
    $ prince_betrayed = True
    call prince_royal_blade_delivery
    $ _royal_test_done = True
    pause
    return

label test_royal_battle:
    call combat_with_preview("palace_guard", "prince_rescue")
    pause
    return

label test_royal_gallery:
    $ _new_run_bootstrap_done = True
    call screen test_royal_gallery
    return
