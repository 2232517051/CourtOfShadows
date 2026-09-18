testsuite test_estate_medical_kit:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase report_to_battle:
        run Start("test_estate_kit_fight")
        advance until screen "combat_screen" timeout 15.0
        assert eval (get_item_qty("health_potion") == 1 and get_item_qty("bandage") == 2)
        pause until screen "combat_turn_wait" timeout 5.0
        $ combat_player_hp = combat_player_max_hp - 30
        $ combat_player_bleed_turns = 2
        $ combat_player_bleed_dmg = 3
        $ combat_enemy_stunned = True
        click "物品"
        click "绷带"
        pause 0.5
        $ test_estate_capture("estate-kit-bandage")
        click "使用"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (get_item_qty("bandage") == 1 and combat_player_bleed_turns == 0 and combat_player_hp == combat_player_max_hp - 15)
        $ combat_enemy_stunned = True
        click "物品"
        click "治疗药水"
        click "使用"
        pause until eval (combat_turn == 3 and combat_phase == "player") timeout 5.0
        assert eval (not has_item("health_potion") and combat_player_hp == combat_player_max_hp)

    testcase full_bag_and_repeat_report:
        run Start("test_estate_kit_full")
        advance until eval (_estate_kit_test_done) timeout 15.0
        assert eval (story_delivery_pending["estate_medical_kit"]["items"] == {"health_potion": 1, "bandage": 2} and not has_item("bandage"))
        run Function(open_story_delivery, "estate_medical_kit")
        pause until screen "event_item_delivery_problem" timeout 5.0
        click "重新交接"
        assert eval (not has_item("health_potion") and not has_item("bandage"))
        $ remove_item(inventory_items[0][0])
        click "重新交接"
        assert eval (not has_item("health_potion") and not has_item("bandage"))
        $ remove_item(inventory_items[0][0])
        click "重新交接"
        pause until eval (not renpy.get_screen("event_item_delivery_problem")) timeout 5.0
        assert eval (get_item_qty("health_potion") == 1 and get_item_qty("bandage") == 2 and not story_delivery_pending)
        $ remove_item("health_potion", 1)
        $ remove_item("bandage", 2)
        $ estate_deliver_medical_kit()
        assert eval (not has_item("health_potion") and not has_item("bandage"))

    testcase prerequisites:
        run Start("test_estate_kit_gates")
        advance until eval (_estate_kit_test_done) timeout 10.0
        assert eval (not has_item("health_potion") and not has_item("bandage") and not story_delivery_sources)

label test_estate_kit_setup:
    call test_estate_reset_fixture
    $ inventory_items = []
    $ story_delivery_sources = set()
    $ story_delivery_pending = {}
    $ combat_active = False
    $ built_clinic = True
    $ estate_preparation = "medicine"
    $ _estate_kit_test_done = False
    return

label test_estate_kit_fight:
    call test_estate_kit_setup
    call estate_finale_report
    $ combat_visual_scene = "road_bandits"
    $ init_combat("bandit")
    call combat_start_internal
    return

label test_estate_kit_full:
    call test_estate_kit_setup
    $ inventory_items = [(iid, 1) for iid, info in items_database.items() if not info.get("quest_item") and iid not in ("health_potion", "bandage")][:get_max_inventory_slots()]
    call estate_finale_report
    $ _estate_kit_health = governance_health
    call estate_finale_report
    $ assert governance_health == _estate_kit_health
    $ _estate_kit_test_done = True
    pause
    return

label test_estate_kit_gates:
    call test_estate_kit_setup
    $ assert estate_deliver_medical_kit() is None
    $ estate_preparation_settled = True
    $ built_clinic = False
    $ assert estate_deliver_medical_kit() is None
    $ built_clinic = True
    $ estate_preparation = "supplies"
    $ assert estate_deliver_medical_kit() is None
    $ estate_preparation = "medicine"
    $ combat_active = True
    $ assert estate_deliver_medical_kit() == "combat"
    $ combat_active = False
    $ _estate_kit_test_done = True
    pause
    return
