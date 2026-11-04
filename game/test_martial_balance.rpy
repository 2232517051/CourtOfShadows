## Deterministic policy probes, not substitutes for campaign playtesting.
init python:
    def test_martial_balance_matrix(mode):
        import random
        import json
        old_random = store._combat_random
        old_sound = store.battle_play_sound
        old_feedback = store.battle_present_action
        old_difficulty = persistent.difficulty
        results = []
        try:
            persistent.difficulty = mode
            store.battle_play_sound = lambda *args: None
            store.battle_present_action = lambda *args, **kwargs: None
            for enemy, scene in (("bandit", "road_bandits"), ("ambush_attacker", "return_ambush"), ("cedric", "cedric_duel"), ("erik", "erik_duel")):
                for weapon in ("iron_sword", "hunting_spear", "iron_mace"):
                    for armor in (None, "chainmail"):
                        for stance in ("balanced", "defensive", "offensive"):
                            wins, rounds, health = 0, [], []
                            for seed in range(40):
                                store._combat_random = random.Random(seed)
                                store.equipped_weapon = weapon
                                store.equipped_armor = armor
                                store.equipped_accessory = None
                                store.prologue_study_focus = "sword"
                                store.ch1_exp_sparring_result = "victory" if enemy != "bandit" else ""
                                store.cedric_duel_outcome = store.erik_duel_outcome = None
                                store.injury_head = store.injury_body = store.injury_limb = 0
                                store.combat_visual_scene = scene
                                store.ch2_ambush_ready = False
                                init_combat(enemy)
                                store.combat_stance = stance
                                for turn in range(1, 81):
                                    refresh_combat_player_stats()
                                    apply_bleed_tick()
                                    if min(store.combat_player_hp, store.combat_enemy_hp) <= 0:
                                        break
                                    store.combat_player_stamina = min(100, store.combat_player_stamina + get_stance_mods()[3])
                                    use_respite()
                                    if store.combat_player_stunned:
                                        store.combat_player_stunned = False
                                    elif store.combat_player_stamina < battle_attack_cost("slash"):
                                        player_defend()
                                    else:
                                        player_attack("slash", "body")
                                    if store.combat_enemy_hp <= 0:
                                        break
                                    enemy_turn()
                                    if store.combat_player_hp <= 0:
                                        break
                                    finish_item_turn()
                                    store.combat_turn += 1
                                wins += int(store.combat_enemy_hp <= 0 and store.combat_player_hp > 0)
                                rounds.append(turn)
                                health.append(store.combat_player_hp)
                            results.append(dict(enemy=enemy, weapon=weapon, armor=armor, stance=stance,
                                wins=wins, trials=40, mean_turns=round(sum(rounds)/40.0, 2), mean_hp=round(sum(health)/40.0, 2)))
            with open(config.basedir + "/outputs/martial-combat/balance-" + mode + ".json", "w") as report:
                json.dump(results, report, indent=2)
        finally:
            persistent.difficulty = old_difficulty
            store._combat_random = old_random
            store.battle_play_sound = old_sound
            store.battle_present_action = old_feedback
            store.combat_active = False
            store.combat_visual_scene = None

testsuite test_martial_balance:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.difficulty = persistent.difficulty
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ persistent.difficulty = _test.difficulty
    testcase normal_matrix:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        $ test_martial_balance_matrix("normal")
    testcase hard_matrix:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        $ test_martial_balance_matrix("hard")
    testcase easy_matrix:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        $ test_martial_balance_matrix("easy")
    testcase difficulty_snapshot:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        $ persistent.difficulty = "hard"
        $ _test.base_enemy = dict(ENEMY_DATABASE["bandit"])
        $ _test.preview = battle_enemy_stats("bandit")
        $ init_combat("bandit")
        assert eval (combat_enemy_hp == _test.preview["hp"] and combat_enemy_attack == _test.preview["attack"])
        assert eval (battle_enemy_stats("bandit") == _test.preview and ENEMY_DATABASE["bandit"] == _test.base_enemy)
        assert eval (battle_enemy_stats("captain_training", "hard") == battle_enemy_stats("captain_training", "easy"))
        $ persistent.difficulty = "easy"
        $ refresh_combat_player_stats()
        assert eval (combat_enemy_hp == _test.preview["hp"] and combat_enemy_attack == _test.preview["attack"])
        $ persistent.difficulty = "hard"
        run Show("combat_preview", enemy_id="bandit")
        pause 0.5
        $ renpy.screenshot(config.basedir + "/outputs/martial-combat/hard-preview.png")

    testcase enemy_stamina_budget:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        $ test_enemy_stamina_budget()

    testcase difficulty_save_load:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        $ persistent.difficulty = "hard"
        $ renpy.session["martial_difficulty_loaded"] = False
        click "开始演练"
        pause until screen "combat_turn_wait" timeout 5.0
        assert eval (combat_enemy_max_hp == battle_enemy_stats("bandit", "hard")["hp"])
        $ combat_player_hp = 47
        $ combat_player_stamina = 31
        $ combat_player_bleed_turns = 2
        $ combat_player_bleed_dmg = 3
        $ combat_player_first_strike = False
        run FileSave("martial-difficulty", confirm=False)
        $ renpy.session["martial_saved_enemy"] = renpy.get_save_data("1-martial-difficulty").get("combat_enemy_max_hp")
        $ persistent.difficulty = "easy"
        run Function(test_martial_difficulty_load)
        pause until screen "combat_turn_wait" timeout 5.0
        $ test_martial_load_report()
        assert eval (combat_enemy_max_hp == battle_enemy_stats("bandit", "hard")["hp"])
        assert eval (combat_enemy_attack == battle_enemy_stats("bandit", "hard")["attack"])
        assert eval ((combat_player_hp, combat_player_stamina, combat_player_bleed_turns) == (47, 31, 2))
        assert eval (not combat_player_first_strike and combat_turn == 1)

init python:
    def test_martial_load_report():
        import json
        with open(config.basedir + "/outputs/martial-combat/load-debug.json", "w") as report:
            json.dump(dict(saved=renpy.session.get("martial_saved_enemy"), loaded=store.combat_enemy_max_hp,
                expected=battle_enemy_stats("bandit", "hard")["hp"], mode=persistent.difficulty), report)

    def test_martial_difficulty_load():
        if not renpy.session.get("martial_difficulty_loaded", False):
            renpy.session["martial_difficulty_loaded"] = True
            renpy.load("1-martial-difficulty")

init python:
    def test_enemy_stamina_budget():
        original = store._combat_random
        class HighRoll:
            def randint(self, low, high):
                return high
        try:
            store._combat_random = HighRoll()
            init_combat("cedric")
            store.combat_enemy_stamina = 19
            enemy_turn()
            assert store.combat_enemy_stamina == 9, "unaffordable heavy must fall back to slash"
            init_combat("cedric")
            store.combat_enemy_stamina = 20
            enemy_turn()
            assert store.combat_enemy_stamina == 0, "affordable heavy must remain available"
            init_combat("cedric")
            store.combat_enemy_stamina = 9
            enemy_turn()
            assert store.combat_enemy_stamina == 24, "low stamina must rest"
        finally:
            store._combat_random = original
            store.combat_active = False
