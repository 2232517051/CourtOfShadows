testsuite test_scarred_equipment:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase all_appearances_and_save:
        run Start("test_scarred_loadout") until screen "battle_demo_loadout" timeout 10.0
        $ test_scarred_asset_matrix()
        assert eval (player_scarred and "loadouts_scarred" in battle_actor_image())
        click "猎矛"
        click "棉甲"
        pause 0.5
        $ test_estate_capture("scarred-gambeson-spear")
        click "卸下护甲"
        assert eval (battle_actor_image().endswith("loadouts_scarred/tunic-spear.png"))
        pause 0.5
        $ test_estate_capture("scarred-tunic-spear")
        click "锁子甲"
        click "骑士长剑"
        pause 0.5
        $ test_estate_capture("scarred-chain-knight")
        click "开始演练"
        pause until screen "combat_screen" timeout 5.0
        assert eval (battle_visual_enabled() and "loadouts_scarred" in battle_actor_image())
        run FileSave("scarred-equipment", confirm=False)
        $ player_scarred = False
        run Function(test_scarred_load)
        pause until eval (player_scarred) timeout 10.0
        assert eval (equipped_weapon == "knight_sword" and equipped_armor == "chainmail" and battle_visual_enabled())
        click "换武器"
        click "猎矛"
        pause 0.5
        $ test_estate_capture("scarred-weapon-picker")
        click "换上武器"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (battle_actor_image().endswith("loadouts_scarred/chain-spear.png"))
        assert eval (player_scarred and combat_player_attack == calc_player_combat_stats()["attack"])
        $ test_estate_capture("scarred-swapped-battle")

    testcase preparation_preserves_scar:
        run Start("test_scarred_preparation") until screen "item_preparation_screen" timeout 10.0
        assert eval (player_scarred and "loadouts_scarred" in battle_actor_image())
        pause 0.5
        $ test_estate_capture("scarred-preparation")
        click "检查背包与装备"
        click "猎矛"
        click id "inventory_equip"
        run Hide("inventory_screen")
        assert eval (battle_loadout_path(equipped_weapon, equipped_armor).endswith("loadouts_scarred/leather-spear.png"))

label test_scarred_loadout:
    $ _new_run_bootstrap_done = True
    $ battle_demo_prepare()
    $ player_scarred = True
    $ combat_visual_demo_mode = True
    call screen battle_demo_loadout
    $ init_combat("bandit")
    call combat_start_internal
    return

label test_scarred_preparation:
    $ _new_run_bootstrap_done = True
    $ battle_demo_prepare()
    $ player_scarred = True
    scene bg market
    call item_preparation("market")
    return

init python:
    def test_scarred_asset_matrix():
        paths = set()
        for armor in BATTLE_ARMORS:
            for weapon in BATTLE_WEAPONS:
                clear = battle_loadout_path(weapon, armor, False)
                scar = battle_loadout_path(weapon, armor, True)
                assert clear != scar
                assert renpy.loadable(clear) and renpy.loadable(scar)
                assert renpy.image_size(scar) == (1254, 1254)
                paths.add(scar)
        assert len(paths) == len(BATTLE_ARMORS) * len(BATTLE_WEAPONS)

    def test_scarred_load():
        if not renpy.session.get("scarred_load", False):
            renpy.session["scarred_load"] = True
            renpy.load("1-scarred-equipment")
