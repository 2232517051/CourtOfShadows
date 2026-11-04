## Authored complete loadouts: hands, sleeves and weapon form one coherent pose.
default combat_visual_motion = ""
default combat_visual_demo_mode = False
default combat_visual_scene = None

init python:
    BATTLE_LOADOUT_ROOT = "images/battle/loadouts_v3/"
    BATTLE_WEAPONS = {None: "unarmed", "iron_sword": "sword", "hunting_spear": "spear", "knight_sword": "knight", "blessed_mace": "hammer", "iron_mace": "ironhammer", "battle_axe": "axe", "dagger": "dagger", "halberd": "halberd", "assassin_blade": "assassin", "royal_blade": "royal"}
    BATTLE_ARMORS = {None: "tunic", "gambeson": "cloth", "leather_armor": "leather", "chainmail": "chain", "plate_armor": "plate", "shadow_cloak": "cloak"}

    def battle_visual_supported(enemy_id=None):
        if (enemy_id or store.combat_enemy_id) == "captain_training":
            return captain_training_active()
        # Do not misrepresent unmade equipment or named opponents with a generic sprite.
        return ((enemy_id or store.combat_enemy_id) in ("bandit", "ambush_attacker", "forest_attacker", "cedric", "erik", "deserter", "study_assassin", "palace_guard", "royal_scout")
                and store.equipped_weapon in BATTLE_WEAPONS
                and store.equipped_armor in BATTLE_ARMORS)

    def battle_visual_enabled(enemy_id=None):
        if captain_training_active():
            return battle_visual_supported(enemy_id)
        return (store.combat_visual_demo_mode or store.combat_visual_scene in ("road_bandits", "return_ambush", "forest_investigation", "cedric_duel", "erik_duel", "deserter_ambush", "night_assassin", "prince_rescue", "vanguard_skirmish")) and battle_visual_supported(enemy_id)

    def battle_background():
        if captain_training_active():
            return "images/battle/training-yard-v1.png"
        if store.combat_visual_scene == "vanguard_skirmish":
            return "images/battle/vanguard-field-v1.png"
        if store.combat_visual_scene == "prince_rescue":
            return "images/battle/dungeon-passage-v1.png"
        if store.combat_visual_scene == "night_assassin":
            return "images/battle/study-night-v1.png"
        if store.combat_visual_scene == "cedric_duel":
            return "images/battle/castle-duel-v1.png"
        if store.combat_visual_scene == "forest_investigation":
            return "images/battle/forest-fog-v1.png"
        return "images/battle/ambush-night-v1.png" if store.combat_visual_scene == "return_ambush" else "images/battle/preview-v2.png"

    def battle_enemy_image():
        if captain_training_active():
            return "images/battle/training-captain-v1.png"
        if store.combat_visual_scene == "vanguard_skirmish":
            return "images/battle/royal-scout-v1.png"
        if store.combat_visual_scene == "prince_rescue":
            return "images/battle/palace-guard-v1.png"
        if store.combat_visual_scene == "night_assassin":
            return "images/battle/study-assassin-v1.png"
        if store.combat_visual_scene == "deserter_ambush":
            return "images/battle/deserter-v1.png"
        if store.combat_visual_scene == "erik_duel":
            return "images/battle/erik-v1.png"
        if store.combat_visual_scene == "cedric_duel":
            return "images/battle/cedric-v1.png"
        if store.combat_visual_scene in ("return_ambush", "forest_investigation"):
            return "images/battle/ambush-attacker-v1.png"
        return "images/battle/road-bandit-v1.png" if store.combat_visual_scene == "road_bandits" else "images/battle/bandit.png"

    def battle_loadout_path(weapon, armor, scarred=None):
        # Unsupported equipment must not silently borrow an unrelated look.
        if scarred is None:
            scarred = getattr(store, "player_scarred", False)
        root = "images/battle/loadouts_scarred/" if scarred else BATTLE_LOADOUT_ROOT
        return root + "%s-%s.png" % (BATTLE_ARMORS[armor], BATTLE_WEAPONS[weapon])

    def battle_actor_image():
        if captain_training_active():
            return "images/battle/training-hero-scar-v1.png" if store.player_scarred else "images/battle/training-hero-v1.png"
        # Select the finished pose atomically. No detached hand/armor patches.
        return battle_loadout_path(store.equipped_weapon, store.equipped_armor)

    def battle_demo_equip(item):
        equip_item(item)

    def battle_demo_unequip(slot):
        unequip_slot(slot)

    def battle_attack_cost(attack_type):
        return max(5, battle_weapon_profile()[0 if attack_type == "slash" else 1] + get_stance_mods()[2])

    def battle_play_sound(name):
        if captain_training_active() and name == "parry":
            # Never use the steel clang for wooden training swords.
            name = "wood_parry"
        path = "audio/sfx/battle/%s.mp3" % name
        if renpy.loadable(path):
            renpy.sound.play(path)

    def battle_hit_chance(attack_type, body_part):
        remaining = max(0, store.combat_player_stamina - battle_attack_cost(attack_type))
        penalty = get_fatigue_penalties(remaining)[0]
        dodge = 0 if store.combat_enemy_stunned else store.combat_enemy_dodge + store.combat_enemy_dodge_bonus
        accuracy = battle_weapon_profile()[2 if attack_type == "slash" else 3] + get_body_part_mod(body_part)[1] + store.combat_player_accuracy
        return max(10, min(95, accuracy - penalty - dodge))

    def battle_attack_name(attack_type):
        if captain_training_active():
            return "木剑重击" if attack_type == "heavy" else "木剑击打"
        if attack_type == "heavy":
            return "猛击"
        if store.equipped_weapon in ("dagger", "assassin_blade"):
            return "刺击"
        if store.equipped_weapon == "battle_axe":
            return "劈砍"
        if store.equipped_weapon in ("blessed_mace", "iron_mace"):
            return "锤击"
        return "突刺" if store.equipped_weapon in ("hunting_spear", "halberd") else ("拳击" if store.equipped_weapon is None else "斩击")

    def battle_gear_name(slot):
        if captain_training_active():
            return "训练木剑" if slot == "weapon" else "轻便训练服"
        item = get_equipped(slot)
        return items_database[item]["name"] if item else ("空手" if slot == "weapon" else "未着甲")

    def battle_weapon_reason(item_id):
        if captain_training_active():
            return "校场训练只使用木剑"
        if item_id is None or item_id not in BATTLE_WEAPONS:
            return "无法更换这把武器"
        if item_id == store.equipped_weapon:
            return "正在使用这把武器"
        if not has_item(item_id):
            return "行囊中没有这把武器"
        required = items_database[item_id]["stats"].get("faith_req", 0)
        if store.faith < required:
            return "需要信仰 %d（当前 %d）" % (required, store.faith)
        old = store.equipped_weapon
        if not inventory_exchange({item_id: 1}, {old: 1} if old else {}, commit=False):
            return "行囊已满，放不下换下的武器"
        return ""

    def battle_swap_weapon(item_id):
        if not store.combat_active or store.combat_phase != "player" or battle_weapon_reason(item_id):
            return False
        old = store.equipped_weapon
        if not inventory_exchange({item_id: 1}, {old: 1} if old else {}):
            return False
        store.equipped_weapon = item_id
        refresh_combat_player_stats()
        # A mid-fight swap must never recreate the opening first-strike opportunity.
        store.combat_player_first_strike = False
        store.combat_defend_active = False
        store.combat_dodge_bonus = 0
        store.combat_targeting = False
        add_combat_log("你换上%s。" % items_database[item_id]["name"])
        store.combat_phase = "enemy"
        renpy.hide_screen("battle_weapon_picker")
        renpy.end_interaction("action")
        return True

    def battle_demo_prepare():
        store.combat_active = False
        store.power = 25
        store.intrigue = 20
        store.faith = 20
        store.reputation = 20
        store.player_scarred = False
        store.injury_head = store.injury_body = store.injury_limb = 0
        init_starting_inventory()
        for item in ("hunting_spear", "knight_sword", "gambeson", "chainmail", "smoke_bomb"):
            add_item(item)
        equip_item("iron_sword")
        equip_item("leather_armor")

transform battle_lunge(direction=1):
    xoffset 0
    easeout 0.12 xoffset (38 * direction)
    easein 0.22 xoffset 0

transform battle_recoil(direction=1):
    xoffset 0
    linear 0.06 xoffset (12 * direction)
    linear 0.08 xoffset (-5 * direction)
    linear 0.12 xoffset 0

screen battle_actor(enemy=False, preview=False, dimension=520):
    if enemy:
        if combat_hit_flash and not preview:
            add battle_enemy_image() xysize (dimension, dimension) at battle_lunge(-1)
        elif combat_enemy_hit_flash and not preview:
            add battle_enemy_image() xysize (dimension, dimension) at battle_recoil(1)
        else:
            add battle_enemy_image() xysize (dimension, dimension)
    else:
        if combat_visual_motion == "attack" and not preview:
            add battle_actor_image() xysize (dimension, dimension) at battle_lunge(1)
        elif combat_hit_flash and not preview:
            add battle_actor_image() xysize (dimension, dimension) at battle_recoil(-1)
        else:
            add battle_actor_image() xysize (dimension, dimension)

screen combat_screen():
    tag combat
    zorder 300
    modal True
    if battle_visual_enabled():
        use battle_visual_screen
    else:
        use combat_classic_screen
    use captain_support_command

screen battle_visual_screen():
    add battle_background() xysize (1280, 720)
    if combat_visual_scene in ("forest_investigation", "cedric_duel", "vanguard_skirmish"):
        add Crop((0, 500, 1280, 220), Transform("images/battle/preview-v2.png", xysize=(1280, 720))) pos (0, 500)
    fixed:
        pos (225, 120)
        xysize (400, 400)
        use battle_actor(dimension=375)
    fixed:
        pos (715, 132)
        xysize (400, 400)
        use battle_actor(enemy=True, dimension=356)

    add Solid("#101a23e8") pos (32, 17) xysize (365, 110)
    add Solid("#101a23e8") pos (887, 17) xysize (365, 110)
    add Solid("#a3917370") pos (48, 124) xysize (332, 1)
    add Solid("#a3917370") pos (903, 124) xysize (332, 1)
    fixed:
        pos (48, 25)
        xysize (338, 90)
        text player_name size 24 color "#f0dfbb"
        text (battle_gear_name("weapon") + " · " + battle_gear_name("armor")) xpos 94 ypos 9 size 14 color "#c7b18a"
        vbox:
            ypos 35
            spacing 5
            use battle_ui_meter(combat_player_hp, combat_player_max_hp, "#ad4940", "生命")
            use battle_ui_meter(combat_player_stamina, combat_player_max_stamina, "#71959f", "体力")
        text ("攻 %d   防 %d   闪避 %d%%" % (combat_player_attack, combat_player_defense, combat_player_dodge)) xpos 18 ypos 73 size 13 color "#c7b18a"
    fixed:
        pos (903, 25)
        xysize (338, 90)
        text combat_enemy_name size 20 color "#f0dfbb"
        text combat_enemy_desc xpos 157 ypos 6 xsize 178 size 12 color "#c7b18a"
        vbox:
            ypos 35
            spacing 5
            use battle_ui_meter(combat_enemy_hp, combat_enemy_max_hp, "#ad4940", "生命")
            use battle_ui_meter(combat_enemy_stamina, 100, "#71959f", "体力")
        hbox:
            ypos 76
            spacing 12
            if combat_enemy_bleed_turns:
                text "流血 [combat_enemy_bleed_turns] 回合" size 13 color "#ed9b82"
            if combat_enemy_stunned:
                text "眩晕" size 13 color "#e7d5aa"
            if combat_enemy_defend_active:
                text "防御中" size 13 color "#b0c6cd"
    text "第 [combat_turn] 回合" xcenter 640 ypos 54 size 20 color "#efdbb3" outlines [(1, "#100b06", 0, 1)]

    if battle_feedback_event:
        use battle_action_feedback(battle_feedback_event)

    if combat_player_bleed_turns or combat_defend_active or combat_dodge_bonus:
        text ("流血 %d   %s   %s" % (combat_player_bleed_turns, "防御中" if combat_defend_active else "", "闪避姿态" if combat_dodge_bonus else "")) xpos 242 ypos 456 size 16 color "#f0d7be" outlines [(2, "#111111", 0, 0)]
    if combat_show_damage:
        text combat_damage_text:
            xpos (885 if combat_damage_pos == "enemy" else 365)
            ypos 235
            size 44
            color "#ffe4a0"
            outlines [(3, "#281a13", 0, 0)]
            at combat_damage_float
        timer 0.9 action SetVariable("combat_show_damage", False)
    if combat_visual_motion:
        timer 0.36 action SetVariable("combat_visual_motion", "")
    if combat_hit_flash:
        timer 0.4 action SetVariable("combat_hit_flash", False)
    if combat_enemy_hit_flash:
        timer 0.4 action SetVariable("combat_enemy_hit_flash", False)

    if battle_weapon_hint():
        text battle_weapon_hint() xcenter 640 ypos 478 size 15 color "#dac7a5" outlines [(1, "#101319", 0, 1)]

    if combat_targeting:
        frame:
            pos (45, 501)
            xysize (1190, 131)
            padding (15, 14)
            background battle_ui_panel()
            hbox:
                spacing 9
                for part in ("head", "neck", "body", "limbs"):
                    button:
                        style "battle_ui_button"
                        xysize (222, 102)
                        sensitive combat_player_stamina >= battle_attack_cost(combat_attack_type)
                        action Function(execute_player_attack, body_part=part)
                        vbox:
                            align (0.5, 0.5)
                            spacing 12
                            text get_body_part_name(part) size 24 color "#ecdbb9" xalign 0.5
                            text ("命中 %d%% · %.2g倍伤害" % (battle_hit_chance(combat_attack_type, part), get_body_part_mod(part)[0])) size 15 color "#c7b18a" xalign 0.5
                textbutton "返回" style "battle_ui_button" xysize (226, 102) action SetVariable("combat_targeting", False)
    else:
        $ _ready = combat_phase == "player"
        use battle_ui_command(0, battle_attack_name("slash"), [SetVariable("combat_attack_type", "slash"), SetVariable("combat_targeting", True)], _ready and combat_player_stamina >= battle_attack_cost("slash"), "体力 %d" % battle_attack_cost("slash"))
        use battle_ui_command(1, battle_attack_name("heavy"), [SetVariable("combat_attack_type", "heavy"), SetVariable("combat_targeting", True)], _ready and combat_player_stamina >= battle_attack_cost("heavy"), "体力 %d" % battle_attack_cost("heavy"))
        use battle_ui_command(2, "防御", Function(player_defend_and_next), _ready)
        use battle_ui_command(3, "闪避", Function(dodge_stance_and_next), _ready and combat_player_stamina >= 5, "体力 5")
        use battle_ui_command(4, "物品", Show("battle_items_picker"), _ready)
        use battle_ui_command(5, "换武器", Show("battle_weapon_picker"), _ready and not captain_training_active())
        use battle_ui_command(6, get_stance_name(), Function(toggle_stance), _ready)
        use battle_ui_command(7, "认输" if combat_is_sparring() else "撤退", Function(retreat_and_check), _ready)

    frame:
        pos (45, 652)
        xsize 1190
        padding (5, 5)
        background Solid("#0b151fe8")
        vbox:
            spacing 3
            for entry in combat_log[-2:]:
                text entry size 15 color "#cdbb99" xmaximum 1170

screen battle_weapon_picker():
    modal True
    zorder 310
    default selected_weapon = equipped_weapon if equipped_weapon else "iron_sword"
    $ _weapon = items_database[selected_weapon]
    $ _current = selected_weapon == equipped_weapon
    $ _reason = battle_weapon_reason(selected_weapon)
    $ _available = not _reason
    key "game_menu" action Hide("battle_weapon_picker")
    add Solid("#050a10b8")
    fixed:
        pos (120, 60)
        xysize (1040, 600)
        add "images/battle/supplies-panel-v2.png" xysize (1040, 600)
        text "更换武器" pos (44, 25) size 30 color "#e2dccf"
        text ("当前：" + battle_gear_name("weapon")) pos (662, 38) size 16 color "#b6b9b6"
        add battle_loadout_path(selected_weapon, equipped_armor) pos (44, 94) xysize (510, 420) fit "contain"
        text "持握预览" pos (44, 103) size 16 color "#9fa9ab"
        viewport:
            id "battle_weapon_scroll"
            pos (662, 115)
            xysize (327, 192)
            mousewheel True
            draggable True
            scrollbars "vertical"
            vbox:
                spacing 6
                for item_id in (item for item in BATTLE_WEAPONS if item is not None):
                    button:
                        style "battle_ui_button"
                        xysize (307, 42)
                        selected selected_weapon == item_id
                        action SetScreenVariable("selected_weapon", item_id)
                        hbox:
                            yalign 0.5
                            spacing 12
                            text items_database[item_id]["name"] size 23 color "#e2dccf" xsize 125
                            text ("已装备" if item_id == equipped_weapon else ("未持有" if not has_item(item_id) else ("条件不足" if battle_weapon_reason(item_id) else "可更换"))) size 16 color "#b6b9b6" yalign 0.5
        text _weapon["desc"] pos (662, 319) xmaximum 327 size 18 color "#b3bcbd"
        text ("武器伤害 %+d   命中 %+d" % (_weapon["stats"].get("damage", 0), _weapon["stats"].get("accuracy", 0))) pos (662, 365) size 18 color "#d0ba91"
        if _weapon["stats"].get("armor_break"):
            text ("忽略 %d 点防御" % _weapon["stats"]["armor_break"]) pos (662, 395) size 18 color "#d0ba91"
        elif _weapon["stats"].get("crit"):
            text ("暴击率 +%d%%" % _weapon["stats"]["crit"]) pos (662, 395) size 18 color "#d0ba91"
        text (_reason or "换上武器会消耗本回合") pos (662, 445) xmaximum 327 size 18 color "#d0ba91"
        textbutton "换上武器":
            style "battle_preview_primary"
            pos (662, 535)
            xysize (327, 44)
            sensitive _available and combat_phase == "player"
            insensitive_background Solid("#25313a")
            text_insensitive_color "#858d90"
            action Function(battle_swap_weapon, selected_weapon)
        textbutton "返回" style "battle_preview_secondary" pos (44, 535) xysize (150, 44) action Hide("battle_weapon_picker")

screen battle_demo_loadout():
    modal True
    zorder 300
    add "images/battle/road.png" xysize (1280, 720)
    add Solid("#11100d30")
    fixed:
        pos (95, 103)
        xysize (540, 540)
        use battle_actor(preview=True, dimension=540)
    frame:
        pos (704, 36)
        xysize (526, 649)
        padding (36, 29)
        background battle_ui_panel()
        fixed:
            xysize (454, 591)
            text "战斗演练" size 32 color "#efddb7"
            text "独立演练，不继承剧情进度。" ypos 46 size 17 color "#bfae90"
            add Solid("#8e75454d") ypos 82 xysize (448, 1)
            text "装备" ypos 96 size 20 color "#d8c099"
            hbox:
                ypos 127
                spacing 16
                use battle_ui_equipment("iron_sword", "iron_sword", equipped_armor, compact=True)
                use battle_ui_equipment("hunting_spear", "hunting_spear", equipped_armor, compact=True)
                use battle_ui_equipment("knight_sword", "knight_sword", equipped_armor, compact=True)
            hbox:
                ypos 233
                spacing 16
                use battle_ui_equipment("leather_armor", equipped_weapon, "leather_armor", compact=True)
                use battle_ui_equipment("gambeson", equipped_weapon, "gambeson", compact=True)
                use battle_ui_equipment("chainmail", equipped_weapon, "chainmail", compact=True)
            hbox:
                ypos 339
                spacing 16
                textbutton "卸下武器" style "battle_ui_button" xysize (209, 46) action Function(battle_demo_unequip, "weapon") text_size 18
                textbutton "卸下护甲" style "battle_ui_button" xysize (209, 46) action Function(battle_demo_unequip, "armor") text_size 18
            text (battle_gear_name("weapon") + " · " + battle_gear_name("armor")) ypos 400 size 20 color "#e6ce9e"
            $ _gear_stats = calc_player_combat_stats()
            text ("攻击 %d   防御 %d   闪避 %d%%" % (_gear_stats["attack"], _gear_stats["defense"], _gear_stats["dodge"])) ypos 431 size 18 color "#c4b497"
            textbutton "开始演练" style "battle_ui_button" ypos 467 xfill True ysize 58 text_size 25 action Return(True)
            textbutton "返回主菜单" style "battle_ui_button" ypos 539 xfill True ysize 45 text_size 18 action MainMenu(confirm=False)


label battle_visual_demo:
    $ _new_run_bootstrap_done = True
    $ combat_visual_demo_mode = True
    $ quick_menu = False
    $ battle_demo_prepare()
    call screen battle_demo_loadout
    $ init_combat("bandit")
    call combat_start_internal from _call_visual_demo_combat
    jump battle_visual_demo
