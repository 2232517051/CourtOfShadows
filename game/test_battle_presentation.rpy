testsuite test_battle_presentation:
    before testcase:
        $ _test.presentation_privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.presentation_privacy

    testcase hit_miss_and_equipment:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        click "猎矛"
        click "开始演练"
        pause until screen "combat_screen" timeout 5.0
        pause 0.8
        $ _test.enemy_hp = combat_enemy_hp
        run Function(test_visual_attack_roll, True)
        assert eval (combat_enemy_hp < _test.enemy_hp and battle_feedback_event[4] == "hunting_spear")
        pause 0.15
        $ test_estate_capture("presentation-hit")
        pause 1.0
        assert eval (battle_feedback_event is None)
        $ _test.enemy_hp = combat_enemy_hp
        run Function(test_visual_attack_roll, False)
        assert eval (combat_enemy_hp == _test.enemy_hp and "未命中" in battle_feedback_event[2])
        pause 0.15
        $ test_estate_capture("presentation-miss")
        $ test_feedback_snapshot()

    testcase victory_result:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        click "开始演练"
        pause until screen "combat_screen" timeout 5.0
        pause 0.8
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        pause 0.7
        assert eval (combat_reward_power >= 0 and combat_reward_wealth >= 0)
        $ test_estate_capture("presentation-victory")
        click "继续"
        pause until screen "battle_demo_loadout" timeout 5.0
        assert eval (not combat_active)

    testcase defeat_result:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        click "开始演练"
        pause until screen "combat_screen" timeout 5.0
        pause 0.8
        run Show("_test_finish_battle", outcome="defeat")
        pause until screen "combat_defeat" timeout 5.0
        pause 0.7
        $ test_estate_capture("presentation-defeat")
        click "忍辱负重，继续前行"
        pause until screen "battle_demo_loadout" timeout 5.0
        assert eval (not combat_active)

    testcase retreat_result:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        click "开始演练"
        pause until screen "combat_screen" timeout 5.0
        pause 0.8
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 5.0
        pause 0.7
        $ test_estate_capture("presentation-retreat")
        click "继续"
        pause until screen "battle_demo_loadout" timeout 5.0

    testcase classic_result_compatibility:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        click "开始演练"
        pause until screen "combat_screen" timeout 5.0
        pause 0.8
        run SetVariable("combat_visual_demo_mode", False)
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        pause 0.7
        $ test_estate_capture("presentation-classic-victory")
        click "继续"
        pause until screen "battle_demo_loadout" timeout 5.0

init python:
    class BattleVisualTestRng:
        def __init__(self, hit):
            self.hit = hit
        def randint(self, low, high):
            return low if self.hit else high

    def test_visual_attack_roll(hit):
        original = store._combat_random
        try:
            store._combat_random = BattleVisualTestRng(hit)
            player_attack("slash", "body")
        finally:
            store._combat_random = original
        renpy.restart_interaction()

    def test_feedback_snapshot():
        # Screenshot encoding may outlast the UI timer; start a fresh event.
        battle_present_action("突刺", "躯干 · 未命中")
        event = store.battle_feedback_event
        old_weapon = store.equipped_weapon
        try:
            store.equipped_weapon = "iron_sword"
            assert event[4] == "hunting_spear"
            battle_present_action("防御", "防御中", 2)
            current = store.battle_feedback_event
            battle_feedback_clear(event[0])
            assert store.battle_feedback_event == current
        finally:
            store.equipped_weapon = old_weapon

    def test_visual_finish(outcome):
        if outcome == "victory":
            store.combat_enemy_hp = 0
        elif outcome == "defeat":
            store.combat_player_hp = 0
        store.combat_phase = outcome
        renpy.end_interaction("action")

# Run the transition from the UI event loop, as real combat buttons do.
screen _test_finish_battle(outcome):
    timer 0.05 action [Hide("_test_finish_battle"), Function(test_visual_finish, outcome)]
