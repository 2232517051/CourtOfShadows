## Personal combat is independent of political influence and reputation.
init python:
    def battle_enemy_stats(enemy_id, difficulty=None):
        # Fresh copy: previews and subsequent encounters must not compound scaling.
        enemy = dict(ENEMY_DATABASE.get(enemy_id, {}))
        if not enemy or enemy_id == "captain_training":
            return enemy
        mode = difficulty if difficulty is not None else persistent.difficulty
        hp_pct, attack_pct = {"easy": (90, 85), "hard": (115, 120)}.get(mode, (100, 100))
        enemy["hp"] = max(1, (enemy["hp"] * hp_pct + 50) // 100)
        enemy["attack"] = max(1, (enemy["attack"] * attack_pct + 50) // 100)
        return enemy

    def battle_difficulty_hint(enemy_id):
        if enemy_id == "captain_training":
            return "训练木剑战斗不受难度影响。"
        return {"easy": "简单：生命90%，攻击85%", "normal": "普通：生命100%，攻击100%",
                "hard": "困难：生命115%，攻击120%"}.get(persistent.difficulty, "普通：生命100%，攻击100%")

    def martial_base_stats():
        stats = dict(attack=24, defense=10, dodge=12, crit=6,
                     max_hp=110, accuracy=0, armor_break=0, first_strike=False)
        if getattr(store, "prologue_study_focus", "") == "sword":
            stats["attack"] += 3
            stats["accuracy"] += 3
        if getattr(store, "ch1_exp_sparring_result", "") in ("victory", "defeat", "draw"):
            stats["attack"] += 2
            stats["defense"] += 1
            stats["accuracy"] += 2
        if getattr(store, "cedric_duel_outcome", None) == "victory":
            stats["attack"] += 2
            stats["defense"] += 1
        if getattr(store, "erik_duel_outcome", None) == "victory":
            stats["dodge"] += 1
            stats["crit"] += 2
        if store.injury_head > 0:
            stats["accuracy"] -= 5
            stats["crit"] -= 2
        if store.injury_body > 0:
            stats["attack"] -= 4
            stats["defense"] -= 2
            stats["max_hp"] -= 10
        if store.injury_limb > 0:
            stats["dodge"] -= 10
        return stats

    def battle_weapon_profile():
        # cost (normal/heavy), accuracy (normal/heavy), heavy penetration.
        if captain_training_active():
            return (10, 20, 85, 70, 0)
        weapon = store.equipped_weapon
        if weapon in ("iron_sword", "knight_sword", "royal_blade"):
            return (8, 18, 88, 72, 0)
        if weapon == "hunting_spear":
            return (12, 22, 84, 72, 0)
        if weapon in ("iron_mace", "blessed_mace"):
            return (14, 26, 80, 66, 6)
        return (10, 20, 85, 70, 0)

    def battle_attack_armor_break(attack_type):
        return store.combat_player_armor_break + (battle_weapon_profile()[4] if attack_type == "heavy" else 0)

    def battle_weapon_hint():
        if captain_training_active():
            return ""
        weapon = store.equipped_weapon
        if weapon in ("iron_sword", "knight_sword", "royal_blade"):
            return "剑攻击更省体力。"
        if weapon == "hunting_spear":
            return "猎矛耗体力，仅首回合直接攻击可抢先手"
        if weapon in ("iron_mace", "blessed_mace"):
            return "锤耗力高，重击额外忽略6点防御。"
        return ""
