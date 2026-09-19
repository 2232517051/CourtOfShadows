testsuite test_reserve_equipment:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase council_to_battle:
        run Start("test_reserve_scene")
        advance until screen "choice" timeout 25.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 5.0
        pause 0.5
        click "经济优先——没有钱粮，军队和民心都是空话。"
        advance until screen "item_preparation_screen" timeout 35.0
        assert eval (get_item_qty("plate_armor") == 1 and "father_reserve_plate" in story_delivery_sources)
        click "检查背包与装备"
        click "板甲"
        click id "inventory_equip"
        assert eval (equipped_armor == "plate_armor" and has_item("leather_armor"))
        run Hide("inventory_screen")
        click "整备完毕，继续"
        pause until screen "combat_turn_wait" timeout 5.0
        assert eval (battle_visual_enabled() and battle_actor_image().endswith("plate-sword.png") and combat_player_defense == 50 and combat_player_dodge == 10)
        pause 0.5
        $ test_estate_capture("reserve-plate-battle")
        $ combat_enemy_hp = combat_enemy_max_hp = 500
        click "斩击"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        $ player_scarred = True
        click "换武器"
        click "猎矛"
        click "换上武器"
        pause until eval (combat_turn == 3 and combat_phase == "player") timeout 5.0
        assert eval (battle_actor_image().endswith("loadouts_scarred/plate-spear.png") and combat_player_defense == 50)
        $ test_estate_capture("reserve-plate-scar-spear")

    testcase full_bag_once:
        run Start("test_reserve_full")
        advance until eval (_reserve_test_done) timeout 20.0
        assert eval (not has_item("plate_armor") and story_delivery_pending["father_reserve_plate"]["items"] == {"plate_armor": 1})
        run Function(open_story_delivery, "father_reserve_plate")
        pause until screen "event_item_delivery_problem" timeout 5.0
        click "重新交接"
        assert eval (not has_item("plate_armor"))
        $ remove_item(inventory_items[0][0])
        click "重新交接"
        assert eval (get_item_qty("plate_armor") == 1 and "father_reserve_plate" not in story_delivery_pending)

    testcase galleries:
        run Start("test_reserve_gallery") until screen "test_reserve_gallery" timeout 5.0
        pause 0.5
        $ test_estate_capture("plate-normal-gallery")
        $ _plate_gallery_scar = True
        run Function(renpy.restart_interaction)
        pause 0.5
        $ test_estate_capture("plate-scarred-gallery")
        assert eval (all(renpy.loadable(battle_loadout_path(w, "plate_armor", s)) for w in BATTLE_WEAPONS for s in (False, True)))

screen test_reserve_gallery():
    add Solid("#1b2830")
    $ _plate_cols = (len(BATTLE_WEAPONS) + 1) // 2
    grid _plate_cols 2:
        align (0.5, 0.5)
        for weapon in BATTLE_WEAPONS:
            add battle_loadout_path(weapon, "plate_armor", _plate_gallery_scar) xysize (1200 // _plate_cols, 340) fit "contain"
        if len(BATTLE_WEAPONS) % 2:
            null

label test_reserve_setup:
    call test_journey_setup
    $ power = intrigue = faith = reputation = 50
    $ player_scarred = False
    $ story_delivery_sources = set()
    $ story_delivery_pending = {}
    $ _reserve_test_done = False
    return

label test_reserve_scene:
    call test_reserve_setup
    $ add_item("hunting_spear")
    call interlude_ch4_ch5_council
    call reserve_plate_delivery
    $ power = intrigue = faith = reputation = 50
    call item_preparation("castle")
    $ combat_visual_scene = "road_bandits"
    $ init_combat("bandit")
    call combat_start_internal
    return

label test_reserve_full:
    call test_reserve_setup
    $ inventory_items = [(iid, 1) for iid, info in items_database.items() if not info.get("quest_item") and iid != "plate_armor"][:get_max_inventory_slots()]
    call reserve_plate_delivery
    call reserve_plate_delivery
    $ _reserve_test_done = True
    pause
    return

label test_reserve_gallery:
    $ _new_run_bootstrap_done = True
    $ _plate_gallery_scar = False
    call screen test_reserve_gallery
    return
