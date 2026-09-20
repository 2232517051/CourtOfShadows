testsuite test_knight_equipment:
    before testcase:
        $ _test.developer = config.developer
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        $ config.developer = _test.developer
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase release_menu_hides_demo:
        $ config.developer = False
        $ renpy.restart_interaction()
        pause 0.3
        assert eval (renpy.get_widget("main_menu", "developer_battle_demo") is None)
        $ config.developer = True
        $ renpy.restart_interaction()
        pause 0.3
        assert eval (renpy.get_widget("main_menu", "developer_battle_demo") is not None)
        run Start("test_knight_received") until screen "inventory_screen" timeout 10.0

    testcase received_gear_equips:
        run Start("test_knight_received") until screen "inventory_screen" timeout 10.0
        pause 0.5
        assert eval (renpy.get_widget("inventory_screen", "inventory_actor") is not None)
        $ test_estate_capture("inventory-before-equip")
        assert eval (has_item("knight_sword") and has_item("chainmail"))
        $ _test.base = calc_player_combat_stats()
        click "骑士长剑"
        pause 0.3
        $ test_estate_capture("inventory-equipment-detail")
        click id "inventory_equip"
        assert eval (equipped_weapon == "knight_sword" and not has_item("knight_sword") and has_item("iron_sword"))
        assert eval (calc_player_combat_stats()["attack"] == _test.base["attack"] + 5 and calc_player_combat_stats()["accuracy"] == _test.base["accuracy"] + 3 and calc_player_combat_stats()["crit"] == _test.base["crit"] + 5)
        click "锁子甲"
        click id "inventory_equip"
        assert eval (equipped_armor == "chainmail" and has_item("leather_armor") and not has_item("chainmail"))
        assert eval (calc_player_combat_stats()["defense"] == _test.base["defense"] + 7 and calc_player_combat_stats()["dodge"] == _test.base["dodge"] - 6)
        pause 0.5
        $ test_estate_capture("knight-inventory-equipped")
        run Hide("inventory_screen")
        advance until screen "combat_screen" timeout 10.0
        assert eval (battle_visual_enabled() and battle_actor_image().endswith("chain-knight.png"))
        pause 0.6
        $ test_estate_capture("knight-chain-battle")
        assert eval (combat_player_attack == calc_player_combat_stats()["attack"])
        $ _test.attack = combat_player_attack
        click "斩击"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (combat_player_attack == calc_player_combat_stats()["attack"])
        click "换武器"
        click "铁剑"
        click "换上武器"
        pause until eval (combat_turn == 3 and combat_phase == "player") timeout 5.0
        assert eval (equipped_weapon == "iron_sword" and get_item_qty("knight_sword") == 1)
        click "换武器"
        click "骑士长剑"
        pause 0.5
        $ test_estate_capture("knight-weapon-picker")
        click "换上武器"
        pause until eval (combat_turn == 4 and combat_phase == "player") timeout 5.0
        assert eval (equipped_weapon == "knight_sword" and get_item_qty("iron_sword") == 1 and not combat_player_first_strike)
        assert eval (combat_player_accuracy == calc_player_combat_stats()["accuracy"] and combat_player_crit == calc_player_combat_stats()["crit"])

    testcase appearances_and_save:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        click "骑士长剑"
        assert eval (equipped_weapon == "knight_sword")
        $ test_estate_capture("knight-leather-loadout")
        click "卸下护甲"
        assert eval (battle_actor_image().endswith("tunic-knight.png"))
        $ test_estate_capture("knight-cloth-loadout")
        click "锁子甲"
        $ test_estate_capture("knight-chain-loadout")
        click "开始演练"
        pause until screen "combat_screen" timeout 5.0
        run FileSave("knight-equipment", confirm=False)
        $ equipped_weapon = "iron_sword"
        $ equipped_armor = "leather_armor"
        run Function(test_knight_load)
        pause until eval (equipped_weapon == "knight_sword" and equipped_armor == "chainmail") timeout 10.0
        assert eval (battle_visual_enabled() and battle_actor_image().endswith("chain-knight.png"))
        assert eval (combat_player_attack == calc_player_combat_stats()["attack"])
        $ test_estate_capture("knight-loaded")

label test_knight_received:
    $ _new_run_bootstrap_done = True
    $ battle_demo_prepare()
    $ remove_item("knight_sword")
    $ remove_item("chainmail")
    $ story_delivery_sources = set()
    $ story_delivery_pending = {}
    $ deliver_story_items("test_knight_return", "队长雷恩归还的装备", {"knight_sword": 1, "chainmail": 1})
    $ quick_menu = False
    $ combat_visual_scene = "road_bandits"
    show screen inventory_screen
    while renpy.get_screen("inventory_screen"):
        pause 0.1
    $ init_combat("bandit")
    call combat_start_internal
    return

init python:
    def test_knight_load():
        if not renpy.session.get("knight_load", False):
            renpy.session["knight_load"] = True
            renpy.load("1-knight-equipment")
