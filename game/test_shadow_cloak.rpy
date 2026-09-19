testsuite test_shadow_cloak:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase member_equip_and_fight:
        run Start("test_cloak_member")
        advance until screen "item_preparation_screen" timeout 25.0
        assert eval (get_item_qty("shadow_cloak") == 1 and equipped_armor == "leather_armor" and not lily_equipment_waiting())
        click "检查背包与装备"
        click "暗影斗篷"
        click id "inventory_equip"
        assert eval (equipped_armor == "shadow_cloak" and has_item("leather_armor"))
        run Hide("inventory_screen")
        pause 0.5
        $ test_estate_capture("cloak-preparation")
        click "整备完毕，继续"
        pause until screen "combat_turn_wait" timeout 5.0
        assert eval (battle_visual_enabled() and battle_actor_image().endswith("cloak-sword.png") and combat_player_defense == 30 and combat_player_dodge == 40)
        $ test_estate_capture("cloak-battle")
        $ combat_enemy_hp = combat_enemy_max_hp = 500
        click "斩击"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        $ player_scarred = True
        click "换武器"
        scroll id "battle_weapon_scroll" amount 1000
        click "刺客之刃"
        click "换上武器"
        pause until eval (combat_turn == 3 and combat_phase == "player") timeout 5.0
        assert eval (battle_actor_image().endswith("loadouts_scarred/cloak-assassin.png"))
        $ test_estate_capture("cloak-scar-battle")

    testcase old_member_full_bag:
        run Start("test_cloak_full")
        advance until eval (_cloak_done) timeout 20.0
        assert eval (not has_item("shadow_cloak") and story_delivery_pending["lily_member_cloak"]["items"] == {"shadow_cloak": 1})
        run Function(open_story_delivery, "lily_member_cloak")
        pause until screen "event_item_delivery_problem" timeout 5.0
        click "重新交接"
        assert eval (not has_item("shadow_cloak"))
        $ remove_item(inventory_items[0][0])
        click "重新交接"
        assert eval (get_item_qty("shadow_cloak") == 1 and "lily_member_cloak" not in story_delivery_pending)
        run Jump("test_cloak_repeat")
        advance until eval (_cloak_repeat_done) timeout 10.0
        assert eval (not has_item("shadow_cloak") and not lily_equipment_waiting())

    testcase excluded_and_other_fates:
        run Start("test_cloak_excluded")
        advance until eval (_cloak_done) timeout 20.0
        assert eval (_cloak_excluded_ok and get_item_qty("shadow_cloak") == 1)

    testcase gallery:
        run Start("test_cloak_gallery") until screen "test_cloak_gallery" timeout 5.0
        $ test_scarred_asset_matrix()
        pause 0.5
        $ test_estate_capture("cloak-weapons")
        $ _cloak_gallery_scar = True
        pause 0.5
        $ test_estate_capture("cloak-weapons-scar")

screen test_cloak_gallery():
    add Solid("#24313b")
    grid 6 2:
        align (0.5, 0.5)
        for weapon in BATTLE_WEAPONS:
            add battle_loadout_path(weapon, "shadow_cloak", _cloak_gallery_scar) xysize (205, 330) fit "contain"
        null

label test_cloak_member:
    call test_lily_equipment_setup
    $ dark_lily_destroyed = False
    $ player_scarred = False
    $ power = intrigue = faith = reputation = 50
    $ lily_traitor_fate = "released"
    scene bg dungeon
    call npc_lily_test
    call item_preparation("castle")
    $ combat_visual_scene = "road_bandits"
    $ init_combat("bandit")
    call combat_start_internal
    return

label test_cloak_full:
    call test_lily_equipment_setup
    $ dark_lily_destroyed = False
    $ lily_traitor_fate = "double_agent"
    $ story_delivery_sources = {"lily_member_blade"}
    $ inventory_items = [(iid, 1) for iid, info in items_database.items() if not info.get("quest_item") and iid != "shadow_cloak"][:get_max_inventory_slots()]
    $ _cloak_done = False
    $ _cloak_repeat_done = False
    $ assert lily_equipment_waiting()
    call npc_lily_test
    call npc_lily_test
    $ _cloak_done = True
    pause
    return

label test_cloak_repeat:
    $ remove_item("shadow_cloak")
    call npc_lily_test
    $ _cloak_repeat_done = True
    pause
    return

label test_cloak_excluded:
    call test_lily_equipment_setup
    $ _cloak_done = False
    $ dark_lily_destroyed = False
    call lily_member_cloak_delivery
    $ lily_traitor_fate = "executed"
    $ lily_full_member = False
    call lily_member_cloak_delivery
    $ lily_full_member = True
    $ dark_lily_destroyed = True
    call lily_member_cloak_delivery
    $ _cloak_excluded_ok = not has_item("shadow_cloak") and not story_delivery_sources and not lily_equipment_waiting()
    $ dark_lily_destroyed = False
    call lily_member_cloak_delivery
    call lily_member_cloak_delivery
    $ _cloak_done = True
    pause
    return

label test_cloak_gallery:
    $ _new_run_bootstrap_done = True
    $ _cloak_gallery_scar = False
    call screen test_cloak_gallery
    return
