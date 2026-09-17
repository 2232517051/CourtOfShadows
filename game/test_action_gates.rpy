testsuite test_action_gates:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
    testcase stale_and_low_stamina:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        $ test_action_gate_invariants()
        click "开始演练"
        pause until screen "combat_screen" timeout 5.0
        click "防御"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (any("稳住架势" in s for s in combat_log) and not any("你举盾" in s for s in combat_log))
        click "闪避"
        pause until eval (combat_turn == 3 and combat_phase == "player") timeout 5.0

init python:
    def test_action_gate_invariants():
        battle_demo_prepare()
        init_combat("bandit")
        fields = ("combat_phase", "combat_player_stamina", "combat_enemy_hp",
                  "combat_enemy_stamina", "combat_player_hp", "combat_stance",
                  "combat_defend_active", "combat_dodge_bonus", "combat_attack_type")
        actions = (player_defend_and_next, dodge_stance_and_next, shield_bash_and_next,
                   toggle_stance, retreat_and_check, execute_player_attack)
        for active, phase in ((False, "player"), (True, "enemy"), (True, "victory"),
                              (True, "defeat"), (True, "retreat")):
            store.combat_active, store.combat_phase = active, phase
            store.combat_attack_type = "slash"
            before = tuple(getattr(store, f) for f in fields), list(store.combat_log)
            for action in actions:
                action()
            assert before == (tuple(getattr(store, f) for f in fields), list(store.combat_log))
        store.combat_active, store.combat_phase = True, "player"
        store.combat_player_stamina = 4
        before = tuple(getattr(store, f) for f in fields), list(store.combat_log)
        dodge_stance_and_next()
        shield_bash_and_next()
        execute_player_attack()
        assert before == (tuple(getattr(store, f) for f in fields), list(store.combat_log))
        battle_demo_prepare()
