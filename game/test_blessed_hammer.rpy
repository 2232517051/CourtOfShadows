testsuite test_blessed_hammer:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase craft_equip_and_attack:
        run Start("test_hammer_workshop") until screen "inventory_screen" timeout 10.0
        assert eval (has_item("blessed_mace") and not has_item("iron_ore") and not has_item("holy_water"))
        assert eval (not equip_item("blessed_mace") and equipped_weapon == "iron_sword")
        $ faith = 40
        click "祝福战锤"
        click id "inventory_equip"
        assert eval (equipped_weapon == "blessed_mace" and has_item("iron_sword"))
        $ test_scarred_asset_matrix()
        $ test_estate_capture("hammer-inventory")
        run Hide("inventory_screen")
        advance until screen "combat_screen" timeout 10.0
        assert eval (battle_visual_enabled() and combat_player_armor_break == 20 and battle_attack_name("slash") == "锤击")
        pause 0.6
        $ test_estate_capture("hammer-battle")
        $ combat_enemy_hp = combat_enemy_max_hp = 500
        click "锤击"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (any("锤击" in entry for entry in combat_log) and combat_player_stamina < 100)
        click "换武器"
        click "铁剑"
        click "换上武器"
        pause until eval (combat_turn == 3 and combat_phase == "player") timeout 5.0
        assert eval (has_item("blessed_mace") and combat_player_armor_break == 0)
        $ faith = 39
        click "换武器"
        click "祝福战锤"
        assert eval (not battle_swap_weapon("blessed_mace") and combat_turn == 3 and combat_phase == "player")
        assert eval (equipped_weapon == "iron_sword" and has_item("blessed_mace") and "40" in battle_weapon_reason("blessed_mace"))
        pause 0.5
        $ test_estate_capture("hammer-faith-blocked")
        $ faith = 40
        $ player_scarred = True
        run Function(renpy.restart_interaction)
        pause 0.5
        $ test_estate_capture("hammer-scarred-picker")
        click "换上武器"
        pause until eval (combat_turn == 4 and combat_phase == "player") timeout 5.0
        assert eval (equipped_weapon == "blessed_mace" and has_item("iron_sword") and combat_player_armor_break == 20 and not combat_player_first_strike)
        assert eval (battle_actor_image().endswith("loadouts_scarred/leather-hammer.png"))
        $ test_estate_capture("hammer-scarred-battle")

label test_hammer_workshop:
    $ _new_run_bootstrap_done = True
    $ battle_demo_prepare()
    $ faith = 39
    $ intrigue = 60
    $ inventory_items = [("iron_ore", 3), ("holy_water", 2)]
    $ test_hammer_craft()
    $ combat_visual_demo_mode = True
    show screen inventory_screen
    while renpy.get_screen("inventory_screen"):
        pause 0.1
    $ init_combat("bandit")
    call combat_start_internal
    return

init python:
    def test_hammer_craft():
        # Deterministic success exercises the real material exchange, not a grant.
        original = renpy.random.randint
        try:
            renpy.random.randint = lambda a, b: 50
            assert do_craft("blessed_mace") == ("success", 1)
        finally:
            renpy.random.randint = original
