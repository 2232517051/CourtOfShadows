init python:
    def test_martial_rules():
        store.combat_visual_scene = "road_bandits"
        store.prologue_study_focus = ""
        store.ch1_exp_sparring_result = ""
        store.cedric_duel_outcome = None
        store.erik_duel_outcome = None
        store.injury_head = store.injury_body = store.injury_limb = 0
        baseline = calc_player_combat_stats()
        for value in (0, 50, 100, 1000):
            store.power = store.intrigue = store.faith = store.reputation = value
            assert calc_player_combat_stats() == baseline, "political stat leakage"
        store.prologue_study_focus = "sword"
        assert calc_player_combat_stats()["attack"] == baseline["attack"] + 3
        store.ch1_exp_sparring_result = "defeat"
        assert calc_player_combat_stats()["attack"] == baseline["attack"] + 5
        store.injury_head = store.injury_body = store.injury_limb = 2
        injured = calc_player_combat_stats()
        assert injured["attack"] == baseline["attack"] + 1
        assert injured["max_hp"] == baseline["max_hp"] - 10
        assert injured["dodge"] == max(0, baseline["dodge"] - 10)
        store.injury_head = store.injury_body = store.injury_limb = 0
        original_random = store._combat_random
        class BoundaryRandom:
            def __init__(self, first):
                self.first = first
            def randint(self, low, high):
                if self.first is not None:
                    value, self.first = self.first, None
                    return value
                return 0 if low < 0 else high
        count = 0
        try:
            for weapon in (None, "iron_sword", "hunting_spear", "iron_mace", "knight_sword"):
                store.equipped_weapon = weapon
                for stance in ("balanced", "offensive", "defensive"):
                    for attack in ("slash", "heavy"):
                        for part in ("body", "head", "neck", "limbs"):
                            for stamina in (100, 81, 61, 41, 30):
                                for offset in (0, 1):
                                    init_combat("bandit")
                                    store.combat_stance = stance
                                    store.combat_player_stamina = stamina
                                    cost = battle_attack_cost(attack)
                                    if cost > stamina:
                                        continue
                                    chance = battle_hit_chance(attack, part)
                                    store._combat_random = BoundaryRandom(chance + offset)
                                    hit = player_attack(attack, part)
                                    assert hit == (offset == 0), (weapon, stance, attack, part, stamina, chance)
                                    assert store.combat_player_stamina == stamina - cost
                                    count += 1
            store.equipped_weapon = "iron_mace"
            init_combat("bandit")
            assert battle_attack_armor_break("heavy") == battle_attack_armor_break("slash") + 6
            store.combat_player_stamina = battle_attack_cost("heavy") - 1
            before = (store.combat_enemy_hp, store.combat_player_stamina)
            assert not player_attack("heavy", "body")
            assert before == (store.combat_enemy_hp, store.combat_player_stamina)
            store.combat_player_hp = 17
            store.combat_player_first_strike = False
            store.equipped_weapon = "hunting_spear"
            refresh_combat_player_stats()
            assert store.combat_player_hp == 17 and not store.combat_player_first_strike
            store.combat_visual_scene = "captain_training"
            before = calc_player_combat_stats()
            store.equipped_weapon = "royal_blade"
            store.equipped_armor = "plate_armor"
            assert calc_player_combat_stats() == before
            assert battle_attack_cost("slash") == 10
            assert battle_feedback_art((0, "", "", 0, "training_wood")) is None
            assert battle_feedback_art((0, "", "", 0, "knight_sword")) is None
        finally:
            store._combat_random = original_random
            store.combat_visual_scene = None
            store.combat_active = False
        renpy.log("MARTIAL: %d preview/resolution boundary checks passed" % count)
        import json
        with open(config.basedir + "/outputs/martial-combat/rules.json", "w") as report:
            json.dump({"boundary_checks": count, "passed": True}, report)

testsuite test_martial_combat:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase inventory_explanation:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        run Show("inventory_screen")
        pause 0.4
        $ renpy.screenshot(config.basedir + "/outputs/martial-combat/inventory.png")
        click "X"

    testcase rules_and_art:
        run Start("battle_visual_demo") until screen "battle_demo_loadout" timeout 10.0
        $ test_martial_rules()
        $ equipped_weapon = "iron_sword"
        $ equipped_armor = "leather_armor"
        click "开始演练"
        pause until screen "combat_screen" timeout 5.0
        pause 0.3
        $ renpy.screenshot(config.basedir + "/outputs/martial-combat/sword-stage.png")
        $ battle_present_action(battle_attack_name("slash"), "躯干 · 18伤害")
        $ renpy.restart_interaction()
        pause 0.2
        $ renpy.screenshot(config.basedir + "/outputs/martial-combat/sword-action.png")
        pause 1.0
        $ equipped_weapon = "hunting_spear"
        $ refresh_combat_player_stats()
        $ battle_present_action(battle_attack_name("slash"), "躯干 · 未命中")
        $ renpy.restart_interaction()
        pause 0.2
        $ renpy.screenshot(config.basedir + "/outputs/martial-combat/spear-action.png")
        pause 1.0
        $ equipped_weapon = "iron_mace"
        $ refresh_combat_player_stats()
        $ battle_present_action(battle_attack_name("heavy"), "躯干 · 24伤害")
        $ renpy.restart_interaction()
        pause 0.2
        $ renpy.screenshot(config.basedir + "/outputs/martial-combat/hammer-action.png")
        pause 1.0
        click "猛击"
        pause 0.2
        $ renpy.screenshot(config.basedir + "/outputs/martial-combat/hammer-targets.png")
        click "躯干"
        pause until eval (combat_phase == "player" and combat_turn == 2) timeout 6.0
        assert eval (combat_player_stamina < 100)
