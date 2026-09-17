testsuite test_combat_injuries:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase injury_immediate_and_reload:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        $ test_enemy_injury_refresh()
        run MainMenu(confirm=False)
        run Start("test_injury_saved_fixture") until screen "combat_screen" timeout 5.0
        pause until screen "combat_turn_wait" timeout 5.0
        pause 0.2
        run FileSave("injury-stale", confirm=False)
        run Function(test_injury_load)
        pause until eval (combat_player_attack != 999) timeout 10.0
        assert eval (combat_player_attack == calc_player_combat_stats()["attack"] and combat_player_dodge == calc_player_combat_stats()["dodge"])
        assert eval (combat_player_hp == 51 and combat_buff_damage == 8 and combat_buff_turns == 2 and not combat_player_first_strike)
        pause 0.5
        $ test_estate_capture("injury-loaded-stats")
        click "换武器"
        click "骑士长剑"
        click "换上武器"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (combat_player_attack == calc_player_combat_stats()["attack"] and combat_player_dodge == calc_player_combat_stats()["dodge"])
        assert eval (combat_player_hp <= 51 and not combat_player_first_strike)

label test_injury_saved_fixture:
    $ _new_run_bootstrap_done = True
    $ battle_demo_prepare()
    $ combat_visual_demo_mode = True
    $ init_combat("bandit")
    $ injury_head = 1
    $ injury_limb = 1
    $ combat_player_hp = 51
    $ combat_buff_damage = 8
    $ combat_buff_turns = 2
    $ combat_player_first_strike = False
    $ combat_player_attack = 999
    call combat_start_internal
    return

init python:
    class _InjuryTestRolls:
        def __init__(self, rolls):
            self.rolls = iter(rolls)
        def randint(self, low, high):
            value = next(self.rolls)
            assert low <= value <= high
            return value

    def test_enemy_injury_refresh():
        original = store._combat_random
        try:
            for part, rolls, injury in (
                ("head", [100, 10, 1, 100, 0, 1], "injury_head"),
                ("neck", [100, 1, 1, 100, 0, 100, 1], "injury_head"),
                ("body", [1, 50, 1, 100, 0, 1], "injury_body"),
                ("limbs", [100, 90, 1, 100, 0, 1], "injury_limb")):
                battle_demo_prepare()
                init_combat("bandit")
                before = calc_player_combat_stats()
                store.combat_player_hp = 70
                store.combat_buff_damage = 8
                store.combat_buff_turns = 2
                store.combat_player_first_strike = False
                store._combat_random = _InjuryTestRolls(rolls)
                enemy_turn()
                assert getattr(store, injury) == 1, part
                after = calc_player_combat_stats()
                for field in ("attack", "defense", "dodge", "crit", "accuracy", "armor_break"):
                    assert getattr(store, "combat_player_" + field) == after[field], (part, field)
                assert before != after, part
                assert store.combat_player_hp < 70
                assert store.combat_player_max_hp == after["max_hp"]
                assert store.combat_buff_damage == 8 and store.combat_buff_turns == 2
                assert not store.combat_player_first_strike
                hp = store.combat_player_hp
                refresh_combat_player_stats()
                assert store.combat_player_hp == hp
        finally:
            store._combat_random = original

    def test_injury_load():
        if not renpy.session.get("injury_load", False):
            renpy.session["injury_load"] = True
            renpy.load("1-injury-stale")
