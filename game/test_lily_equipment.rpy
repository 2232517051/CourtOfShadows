testsuite test_lily_equipment:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase member_scene_to_battle:
        run Start("test_lily_equipment_scene")
        advance until screen "choice" timeout 25.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 5.0
        pause 0.5
        click "放她走。"
        advance until screen "item_preparation_screen" timeout 25.0
        assert eval (lily_traitor_fate == "released" and get_item_qty("assassin_blade") == 1)
        click "检查背包与装备"
        click "刺客之刃"
        click id "inventory_equip"
        assert eval (equipped_weapon == "assassin_blade" and has_item("iron_sword"))
        run Hide("inventory_screen")
        click "整备完毕，继续"
        pause until screen "combat_turn_wait" timeout 5.0
        assert eval (battle_visual_enabled() and battle_actor_image().endswith("leather-assassin.png") and combat_player_accuracy == 12 and combat_player_crit >= 30)
        pause 0.5
        $ test_estate_capture("lily-blade-battle")
        $ combat_enemy_hp = combat_enemy_max_hp = 500
        click "刺击"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        click "换武器"
        click "铁剑"
        click "换上武器"
        pause until eval (combat_turn == 3 and combat_phase == "player") timeout 5.0
        $ player_scarred = True
        click "换武器"
        scroll id "battle_weapon_scroll" amount 1000
        click "刺客之刃"
        click "换上武器"
        pause until eval (combat_turn == 4 and combat_phase == "player") timeout 5.0
        assert eval (battle_actor_image().endswith("loadouts_scarred/leather-assassin.png") and combat_player_accuracy == 12)

    testcase full_bag_once:
        run Start("test_lily_equipment_full")
        advance until eval (_lily_test_done) timeout 20.0
        assert eval (not has_item("assassin_blade") and story_delivery_pending["lily_member_blade"]["items"] == {"assassin_blade": 1})
        run Function(open_story_delivery, "lily_member_blade")
        pause until screen "event_item_delivery_problem" timeout 5.0
        pause 0.5
        $ test_estate_capture("lily-blade-pending")
        click "重新交接"
        assert eval (not has_item("assassin_blade"))
        $ remove_item(inventory_items[0][0])
        click "重新交接"
        assert eval (get_item_qty("assassin_blade") == 1 and "lily_member_blade" not in story_delivery_pending)

    testcase partner_excluded:
        run Start("test_lily_equipment_partner")
        advance until eval (_lily_test_done) timeout 10.0
        assert eval (not has_item("assassin_blade") and not story_delivery_sources and lily_traitor_fate == "")

    testcase other_fates_and_repeat:
        run Start("test_lily_equipment_other_fates")
        advance until eval (_lily_test_done) timeout 20.0
        assert eval (get_item_qty("assassin_blade") == 1 and _lily_test_relation_unchanged)

    testcase gallery:
        run Start("test_lily_equipment_gallery") until screen "test_lily_equipment_gallery" timeout 5.0
        pause 0.5
        $ test_estate_capture("lily-blade-all-armor")
        $ test_scarred_asset_matrix()

screen test_lily_equipment_gallery():
    add Solid("#1b2830")
    grid 4 2:
        align (0.5, 0.5)
        for scar in (False, True):
            for armor in (None, "gambeson", "leather_armor", "chainmail"):
                add battle_loadout_path("assassin_blade", armor, scar) xysize (300, 340) fit "contain"

label test_lily_equipment_setup:
    call test_journey_setup
    $ dark_lily_joined = True
    $ lily_full_member = True
    $ lily_traitor_fate = ""
    $ story_delivery_sources = set()
    $ story_delivery_pending = {}
    $ _lily_test_done = False
    return

label test_lily_equipment_scene:
    call test_lily_equipment_setup
    call npc_lily_test
    call item_preparation("castle")
    $ combat_visual_scene = "road_bandits"
    $ init_combat("bandit")
    call combat_start_internal
    return

label test_lily_equipment_full:
    call test_lily_equipment_setup
    $ lily_traitor_fate = "double_agent"
    $ inventory_items = [(iid, 1) for iid, info in items_database.items() if not info.get("quest_item") and iid != "assassin_blade"][:get_max_inventory_slots()]
    call lily_member_blade_delivery
    call lily_member_blade_delivery
    $ _lily_test_done = True
    pause
    return

label test_lily_equipment_partner:
    call test_lily_equipment_setup
    $ lily_full_member = False
    call npc_lily_test
    call lily_member_blade_delivery
    $ _lily_test_done = True
    pause
    return

label test_lily_equipment_other_fates:
    call test_lily_equipment_setup
    $ lily_traitor_fate = "executed"
    $ _lily_old_rel = rel_lily
    call npc_lily_test
    call npc_lily_test
    $ _lily_test_relation_unchanged = rel_lily == _lily_old_rel
    $ _lily_test_done = True
    pause
    return

label test_lily_equipment_gallery:
    $ _new_run_bootstrap_done = True
    call screen test_lily_equipment_gallery
    return
