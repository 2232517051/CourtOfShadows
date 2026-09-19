testsuite test_halberd_crafting:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase story_ore_to_equipped_combat:
        run Start("test_halberd_crafting_story")
        advance until screen "item_preparation_screen" timeout 15.0
        assert eval (re_smuggler_outcome == "buy" and get_item_qty("iron_ore") == 3 and not can_craft("halberd"))
        $ _test.gold = get_gold()
        click "购买与出售"
        $ buy_item("iron_ore")
        $ buy_item("iron_ore")
        $ buy_item("iron_ore")
        $ buy_item("leather_scraps")
        $ buy_item("leather_scraps")
        $ buy_item("leather_scraps")
        click "X"
        assert eval (get_gold() == _test.gold - 27 and can_craft("halberd"))
        click "制作用品"
        pause until screen "crafting_screen" timeout 5.0
        pause 0.5
        drag pos (0.25, 0.8) to pos (0.25, 0.3) steps 30
        pause 0.5
        $ test_estate_capture("halberd-before-select")
        click "戟"
        pause 3.0
        $ test_estate_capture("halberd-crafting-recipe")
        $ renpy.random.seed(1)
        click "锤 制作"
        pause until screen "crafting_result_screen" timeout 5.0
        assert eval (get_item_qty("halberd") == 1 and not has_item("iron_ore") and not has_item("leather_scraps"))
        click "确定"
        pause until screen "crafting_screen" timeout 5.0
        click "X"
        click "检查背包与装备"
        click "戟"
        click id "inventory_equip"
        assert eval (equipped_weapon == "halberd" and has_item("iron_sword"))
        run Hide("inventory_screen")
        click "整备完毕，继续"
        pause until screen "combat_screen" timeout 10.0
        assert eval (battle_visual_enabled() and battle_actor_image().endswith("leather-halberd.png") and combat_player_accuracy == 8)
        pause 0.5
        $ test_estate_capture("crafted-halberd-battle")
        assert eval (combat_player_first_strike and battle_attack_name("slash") == "突刺")
        $ combat_enemy_hp = combat_enemy_max_hp = 500
        click "突刺"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (not combat_player_first_strike)
        click "换武器"
        click "铁剑"
        click "换上武器"
        pause until eval (combat_turn == 3 and combat_phase == "player") timeout 5.0
        $ player_scarred = True
        click "换武器"
        scroll id "battle_weapon_scroll" amount 1000
        click "戟"
        click "换上武器"
        pause until eval (combat_turn == 4 and combat_phase == "player") timeout 5.0
        assert eval (not combat_player_first_strike and battle_actor_image().endswith("loadouts_scarred/leather-halberd.png"))

    testcase failed_forging_keeps_equipment:
        run Start("test_halberd_crafting_story")
        advance until screen "item_preparation_screen" timeout 15.0
        click "购买与出售"
        $ buy_item("iron_ore")
        $ buy_item("iron_ore")
        $ buy_item("iron_ore")
        $ buy_item("leather_scraps")
        $ buy_item("leather_scraps")
        $ buy_item("leather_scraps")
        click "X"
        $ _test.result = test_halberd_crafting_failure()
        assert eval (_test.result[0] == "failure" and not has_item("halberd"))
        assert eval (get_item_qty("iron_ore") == 3 and get_item_qty("leather_scraps") == 2 and equipped_weapon == "iron_sword")

    testcase all_armor_gallery:
        run Start("test_halberd_gallery") until screen "test_halberd_gallery" timeout 10.0
        pause 0.5
        $ test_estate_capture("halberd-all-armor")
        $ test_scarred_asset_matrix()

screen test_halberd_gallery():
    add Solid("#1b2830")
    grid 4 2:
        align (0.5, 0.5)
        for scar in (False, True):
            for armor in (None, "gambeson", "leather_armor", "chainmail"):
                add battle_loadout_path("halberd", armor, scar) xysize (300, 340) fit "contain"

label test_halberd_gallery:
    $ _new_run_bootstrap_done = True
    call screen test_halberd_gallery
    return

label test_halberd_crafting_story:
    call test_journey_setup
    $ intrigue = 70
    $ crafting_skill_bonus = 0
    $ story_delivery_sources = set()
    $ story_delivery_pending = {}
    $ set_gold(200)
    call re_smuggler_buy
    call item_preparation("castle")
    $ combat_visual_scene = "road_bandits"
    $ init_combat("bandit")
    call combat_start_internal
    return

init python:
    def test_halberd_crafting_failure():
        # Select an actual failing roll; never replace the crafting implementation.
        for seed in range(1000):
            renpy.random.seed(seed)
            if renpy.random.randint(1, 100) > get_success_rate("halberd"):
                renpy.random.seed(seed)
                return do_craft("halberd")
        raise AssertionError("No failing crafting seed found")
