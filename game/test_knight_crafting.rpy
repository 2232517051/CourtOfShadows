testsuite test_knight_crafting:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase story_ore_to_equipped_combat:
        run Start("test_knight_crafting_story")
        advance until screen "item_preparation_screen" timeout 15.0
        assert eval (re_smuggler_outcome == "buy" and get_item_qty("iron_ore") == 3 and not can_craft("knight_sword"))
        $ _test.gold = get_gold()
        click "购买与出售"
        $ buy_item("iron_ore")
        $ buy_item("iron_ore")
        $ buy_item("leather_scraps")
        $ buy_item("leather_scraps")
        click "X"
        assert eval (get_gold() == _test.gold - 18 and can_craft("knight_sword"))
        click "制作用品"
        scroll id "crafting_recipe_scroll" amount 1 until "骑士长剑" timeout 5.0
        pause 0.5
        click "骑士长剑"
        pause 3.0
        $ test_estate_capture("knight-crafting-recipe")
        $ renpy.random.seed(1)
        click "锤 制作"
        pause until screen "crafting_result_screen" timeout 5.0
        assert eval (get_item_qty("knight_sword") == 1 and not has_item("iron_ore") and not has_item("leather_scraps"))
        click "确定"
        pause until screen "crafting_screen" timeout 5.0
        click "X"
        click "检查背包与装备"
        click "骑士长剑"
        click id "inventory_equip"
        assert eval (equipped_weapon == "knight_sword" and has_item("iron_sword"))
        run Hide("inventory_screen")
        click "整备完毕，继续"
        pause until screen "combat_screen" timeout 10.0
        assert eval (battle_visual_enabled() and battle_actor_image().endswith("leather-knight.png") and combat_player_accuracy == 8)
        pause 0.5
        $ test_estate_capture("crafted-knight-sword-battle")

    testcase failed_forging_keeps_equipment:
        run Start("test_knight_crafting_story")
        advance until screen "item_preparation_screen" timeout 15.0
        click "购买与出售"
        $ buy_item("iron_ore")
        $ buy_item("iron_ore")
        $ buy_item("leather_scraps")
        $ buy_item("leather_scraps")
        click "X"
        $ _test.result = test_knight_crafting_failure()
        assert eval (_test.result[0] == "failure" and not has_item("knight_sword"))
        assert eval (get_item_qty("iron_ore") == 3 and get_item_qty("leather_scraps") == 1 and equipped_weapon == "iron_sword")

label test_knight_crafting_story:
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
    def test_knight_crafting_failure():
        # Select an actual failing roll; never replace the crafting implementation.
        for seed in range(1000):
            renpy.random.seed(seed)
            if renpy.random.randint(1, 100) > get_success_rate("knight_sword"):
                renpy.random.seed(seed)
                return do_craft("knight_sword")
        raise AssertionError("No failing crafting seed found")
