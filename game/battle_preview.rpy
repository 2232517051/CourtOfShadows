## Cinematic preparation screen; all equipment, values and actions remain live.
init python:
    def battle_preview_context(enemy_id):
        if enemy_id == "captain_training":
            return "校场训练 · 使用木剑 · 禁用补给 · 可随时认输"
        # The preview precedes start_combat: consult its requested opponent,
        # not combat_enemy_id left over from the previous encounter.
        if ENEMY_DATABASE.get(enemy_id, {}).get("sparring", False):
            return "骑士比武 · 禁用补给 · 可随时认输"
        return {
            "road_bandits": "路遇山贼 · 迎战拦路者，为队伍清出道路",
            "return_ambush": "归途夜袭 · 卫队守住车队，你迎战面前的袭击者",
            "forest_investigation": "林中遇袭 · 退向马匹，与卫兵会合",
            "deserter_ambush": "路旁伏击 · 挡住逃兵，等待随从接应",
            "night_assassin": "书房遇刺 · 摆脱刺客，退向侍卫",
            "prince_rescue": "营救王子 · 突破门口守卫，与同伴撤离",
            "vanguard_skirmish": "前锋交战 · 雷恩指挥队伍，你迎战沟边的斥候",
        }.get(store.combat_visual_scene, "战斗即将开始")

style battle_preview_secondary is button:
    background Solid("#14212ac0")
    hover_background Solid("#34434be8")
    padding (22, 8)

style battle_preview_secondary_text is button_text:
    font "msyh.ttf"
    size 18
    color "#d5cebf"
    hover_color "#ffffff"
    outlines []
    align (0.5, 0.5)

style battle_preview_primary is battle_preview_secondary:
    background Solid("#b9a17b")
    hover_background Solid("#e0c99f")

style battle_preview_primary_text is battle_preview_secondary_text:
    size 23
    color "#141b20"
    hover_color "#141b20"

screen battle_preview_stat(caption, value):
    vbox:
        xsize 88
        spacing 4
        text caption size 13 color "#a5adaf"
        text str(value) size 25 color "#e2dccf"

screen battle_preview_v2(enemy_id):
    $ _enemy = battle_enemy_stats(enemy_id)
    $ _stats = calc_player_combat_stats()
    add battle_background() xysize (1280, 720)
    # New scene backgrounds do not all contain the old painted HUD backing.
    # Keep live stats readable against snow, mud and bright stone alike.
    add Solid("#101a23eb") pos (0, 500) xysize (1280, 220)
    text "战前准备" xcenter 640 ypos 35 size 35 color "#e9e2d5" outlines [(1, "#141b20", 0, 1)]
    text battle_preview_context(enemy_id) xcenter 640 ypos 84 size 17 color "#b6b8b5" outlines [(1, "#141b20", 0, 1)]
    fixed:
        pos (132, 121)
        xysize (378, 378)
        use battle_actor(preview=True, dimension=378)
    add battle_enemy_image() pos (777, 121) xysize (378, 378)
    text player_name pos (80, 520) size 26 color "#e9e2d5"
    text (battle_gear_name("weapon") + " · " + battle_gear_name("armor")) pos (220, 531) size 15 color "#b4b5ac"
    text _enemy.get("name", "") pos (730, 520) size 26 color "#e9e2d5"
    text ("对手评级：" + _enemy.get("difficulty", "")) pos (1080, 530) size 15 color "#c7b08c"
    hbox:
        pos (80, 563)
        spacing 14
        use battle_preview_stat("生命", max(1, _stats["max_hp"] - 8) if combat_visual_scene == "return_ambush" and not ch2_ambush_ready else _stats["max_hp"])
        use battle_preview_stat("攻击", _stats["attack"])
        use battle_preview_stat("防御", _stats["defense"])
        use battle_preview_stat("闪避", "%d%%" % _stats["dodge"])
        use battle_preview_stat("暴击", "%d%%" % _stats["crit"])
    hbox:
        pos (730, 563)
        spacing 14
        use battle_preview_stat("生命", _enemy.get("hp", 0))
        use battle_preview_stat("攻击", _enemy.get("attack", 0))
        use battle_preview_stat("防御", _enemy.get("defense", 0))
        use battle_preview_stat("闪避", "%d%%" % _enemy.get("dodge", 0))
        use battle_preview_stat("暴击", "%d%%" % _enemy.get("crit", 0))
    if combat_visual_scene == "return_ambush" and not ch2_ambush_ready:
        text "弩箭擦伤：减少8点生命；开战后流血两回合" pos (80, 622) size 15 color "#d99e8d"
    elif injury_head or injury_body or injury_limb:
        text "伤势未愈，战斗力受到影响" pos (80, 622) size 15 color "#d99e8d"
    if not captain_training_active():
        text battle_difficulty_hint(enemy_id) pos (730, 622) size 15 color "#c7b08c"
        textbutton "整理装备" style "battle_preview_secondary" pos (80, 657) xysize (180, 42) action Show("inventory_screen")
    textbutton "迎战" style "battle_preview_primary" pos (520, 650) xysize (240, 49) action [Hide("combat_preview"), Return("fight")]
    textbutton "查看属性" style "battle_preview_secondary" pos (1020, 657) xysize (180, 42) action Show("stats_screen")
