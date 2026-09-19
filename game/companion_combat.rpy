## Scene-authorized support actions. Recruitment alone never teleports an ally.
default captain_cover_pending = 0

init python:
    def captain_support_present():
        return (store.combat_active and store.combat_visual_scene == "return_ambush"
                and store.combat_enemy_id == "ambush_attacker"
                and store.ch2_ambush_ready and not store.ch2_ambush_captain_wounded
                and "comp_captain" in store.recruited_companions
                and "comp_captain" in store.active_companions)

    def captain_support_ready():
        return (captain_support_present() and store.combat_phase == "player"
                and store.combat_player_hp > 0 and store.combat_enemy_hp > 0
                and not store.combat_player_stunned
                and "comp_captain" not in store.companion_skill_used)

    def captain_support_damage():
        stats = get_companion_stats("comp_captain")
        defense = store.combat_enemy_defense * (2 if store.combat_enemy_defend_active else 1)
        return max(1, stats["attack"] - int(defense * 0.7))

    def captain_cover_strength():
        return max(1, get_companion_stats("comp_captain")["defense"] // 2)

    def captain_cover_action():
        if not captain_support_ready():
            return
        store.companion_skill_used.add("comp_captain")
        store.captain_cover_pending = captain_cover_strength()
        store.combat_targeting = False
        store.combat_defend_active = False
        store.combat_dodge_bonus = 0
        store.combat_combo_count = 0
        store.combat_player_first_strike = False
        store.combat_opening_attack = False
        add_combat_log("你向雷恩靠拢，和他并肩守住缺口。本回合受到的直接伤害减少%d点，至少承受1点。" % store.captain_cover_pending)
        battle_present_action("雷恩 · 掩护", "本回合减伤%d点" % store.captain_cover_pending, "captain")
        store.combat_phase = "enemy"
        renpy.end_interaction("action")

    def captain_cover_reduce(damage, cover):
        if cover <= 0:
            return damage
        reduced = min(cover, max(0, damage - 1))
        if reduced:
            add_combat_log("雷恩与你相互掩护，少受%d点伤害。" % reduced)
        return damage - reduced

    def captain_support_action():
        if not captain_support_ready():
            return
        store.companion_skill_used.add("comp_captain")
        damage = captain_support_damage()
        store.combat_enemy_hp = max(0, store.combat_enemy_hp - damage)
        store.combat_targeting = False
        store.combat_defend_active = False
        store.combat_dodge_bonus = 0
        store.combat_combo_count = 0
        store.combat_player_first_strike = False
        store.combat_opening_attack = False
        store.combat_enemy_defend_active = False
        add_combat_log("你让出一步，雷恩从侧面击中袭击者，造成%d点伤害。" % damage)
        battle_play_sound("impact")
        battle_present_action("雷恩 · 精准打击", "造成%d点伤害" % damage, "captain")
        store.combat_phase = "victory" if store.combat_enemy_hp <= 0 else "enemy"
        renpy.end_interaction("action")

screen captain_support_command():
    if captain_support_present():
        button:
            id "captain_support"
            style "battle_ui_button"
            pos (48, 145)
            xysize (194, 94)
            padding (10, 10)
            sensitive captain_support_ready()
            action Function(captain_support_action)
            hbox:
                spacing 10
                add "images/ui/avatar/captain.png" xysize (48, 48) yalign 0.5
                vbox:
                    spacing 5
                    text "雷恩支援" size 18 color "#e2dccf"
                    if "comp_captain" in companion_skill_used:
                        text "本场已使用" size 13 color "#a7afb0"
                    else:
                        text "精准打击" size 14 color "#d0ba91"
                        text "本场一次，占用行动" size 12 color "#a7afb0"
        button:
            id "captain_cover"
            style "battle_ui_button"
            pos (48, 247)
            xysize (194, 74)
            padding (10, 10)
            sensitive captain_support_ready()
            action Function(captain_cover_action)
            vbox:
                spacing 4
                text "让雷恩掩护" size 18 color "#e2dccf"
                text ("本回合减伤%d · 共用支援次数" % captain_cover_strength()) size 12 color "#d0ba91"
                text "占用行动 · 伤害最低为1" size 12 color "#a7afb0"
