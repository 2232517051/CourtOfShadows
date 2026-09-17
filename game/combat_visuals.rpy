## First playable visual encounter. Registered layers use a shared 1024 canvas.
default combat_visual_motion = ""
default combat_visual_demo_mode = False

init python:
    BATTLE_LAYER_ROOT = "images/battle/"
    BATTLE_WEAPONS = {None: None, "iron_sword": "sword.png", "hunting_spear": "spear.png"}
    BATTLE_ARMORS = {None: None, "gambeson": None, "leather_armor": "leather.png", "chainmail": "chain.png"}

    def battle_visual_supported():
        # Do not misrepresent unmade equipment or named opponents with a generic sprite.
        return (store.combat_enemy_id == "bandit"
                and store.equipped_weapon in BATTLE_WEAPONS
                and store.equipped_armor in BATTLE_ARMORS
                and not getattr(store, "player_scarred", False))

    def battle_actor_image():
        parts = [(0, 0), Transform(BATTLE_LAYER_ROOT + "base.png", size=(1024, 1024))]
        registrations = {"leather.png": ((141, -34), (737, 737)), "chain.png": ((46, 31), (932, 830)), "sword.png": ((0, -102), (1024, 1024)), "spear.png": ((35, -43), (860, 950))}
        for layer in (BATTLE_ARMORS.get(store.equipped_armor), BATTLE_WEAPONS.get(store.equipped_weapon)):
            if layer:
                if layer in ("sword.png", "spear.png") and store.equipped_armor == "chainmail":
                    # The off hand lies in front of the mail/belt, not behind it.
                    parts.extend([(385, 370), Crop((385, 370, 85, 70), Transform(BATTLE_LAYER_ROOT + "base.png", size=(1024, 1024)))])
                offset, dimensions = registrations[layer]
                parts.extend([offset, Transform(BATTLE_LAYER_ROOT + layer, size=dimensions, rotate=7 if layer == "spear.png" else 0, rotate_pad=False)])
        if store.equipped_weapon is None and store.equipped_armor == "chainmail":
            parts.extend([(385, 370), Crop((385, 370, 85, 70), Transform(BATTLE_LAYER_ROOT + "base.png", size=(1024, 1024)))])
        return Composite((1024, 1024), *parts)

    def battle_demo_equip(item):
        equip_item(item)

    def battle_demo_unequip(slot):
        unequip_slot(slot)

    def battle_attack_cost(attack_type):
        return max(5, (10 if attack_type == "slash" else 20) + get_stance_mods()[2])

    def battle_play_sound(name):
        path = "audio/sfx/battle/%s.mp3" % name
        if renpy.loadable(path):
            renpy.sound.play(path)

    def battle_hit_chance(attack_type, body_part):
        remaining = max(0, store.combat_player_stamina - battle_attack_cost(attack_type))
        penalty = get_fatigue_penalties(remaining)[0]
        dodge = 0 if store.combat_enemy_stunned else store.combat_enemy_dodge + store.combat_enemy_dodge_bonus
        accuracy = (85 if attack_type == "slash" else 70) + get_body_part_mod(body_part)[1] + store.combat_player_accuracy
        return max(10, min(95, accuracy - penalty - dodge))

    def battle_attack_name(attack_type):
        if attack_type == "heavy":
            return "猛击"
        return "突刺" if store.equipped_weapon == "hunting_spear" else ("拳击" if store.equipped_weapon is None else "斩击")

    def battle_gear_name(slot):
        item = get_equipped(slot)
        return items_database[item]["name"] if item else ("空手" if slot == "weapon" else "未着甲")

    def battle_swap_weapon(item_id):
        if store.combat_phase != "player" or item_id not in BATTLE_WEAPONS or not has_item(item_id):
            return False
        old = store.equipped_weapon
        if not inventory_exchange({item_id: 1}, {old: 1} if old else {}):
            return False
        store.equipped_weapon = item_id
        stats = calc_player_combat_stats()
        for field in ("attack", "defense", "dodge", "crit", "accuracy", "armor_break"):
            setattr(store, "combat_player_" + field, stats[field])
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
        for item in ("hunting_spear", "chainmail", "smoke_bomb"):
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
            add "images/battle/bandit.png" xysize (dimension, dimension) at battle_lunge(-1)
        elif combat_enemy_hit_flash and not preview:
            add "images/battle/bandit.png" xysize (dimension, dimension) at battle_recoil(1)
        else:
            add "images/battle/bandit.png" xysize (dimension, dimension)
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
    if combat_visual_demo_mode and battle_visual_supported():
        use battle_visual_screen
    else:
        use combat_classic_screen

screen battle_visual_screen():
    add "images/battle/road.png" xysize (1280, 720)
    add Solid("#11151b45")
    fixed:
        pos (108, 76)
        xysize (520, 520)
        use battle_actor(dimension=450)
    fixed:
        pos (680, 76)
        xysize (520, 520)
        use battle_actor(enemy=True, dimension=450)

    frame:
        pos (24, 16)
        xsize 250
        padding (18, 12)
        background Solid("#111821e8")
        vbox:
            spacing 5
            text player_name size 22 color "#e7d5aa"
            text (battle_gear_name("weapon") + " · " + battle_gear_name("armor")) size 15 color "#aeb9bd"
            bar value AnimatedValue(combat_player_hp, combat_player_max_hp, 0.3) xsize 210 ysize 12 left_bar Solid("#739169") right_bar Solid("#30353b")
            text "生命 [combat_player_hp]/[combat_player_max_hp]" size 15
            bar value AnimatedValue(combat_player_stamina, combat_player_max_stamina, 0.3) xsize 210 ysize 6 left_bar Solid("#80a7ba") right_bar Solid("#30353b")
            text "体力 [combat_player_stamina]/[combat_player_max_stamina]" size 15
            text ("攻 %d   防 %d   闪避 %d%%" % (combat_player_attack, combat_player_defense, combat_player_dodge)) size 14 color "#aeb9bd"
    frame:
        pos (1006, 16)
        xsize 250
        padding (18, 12)
        background Solid("#111821e8")
        vbox:
            spacing 5
            text combat_enemy_name size 22 color "#e7d5aa"
            text combat_enemy_desc size 15 color "#aeb9bd"
            bar value AnimatedValue(combat_enemy_hp, combat_enemy_max_hp, 0.3) xsize 210 ysize 12 left_bar Solid("#a55649") right_bar Solid("#30353b")
            text "生命 [combat_enemy_hp]/[combat_enemy_max_hp]" size 15
            text "体力 [combat_enemy_stamina]" size 15
            if combat_enemy_bleed_turns:
                text "流血 [combat_enemy_bleed_turns] 回合" size 14 color "#ee8b76"
            if combat_enemy_stunned:
                text "眩晕" size 14 color "#e7d5aa"
            if combat_enemy_defend_active:
                text "防御中" size 14 color "#8fb8d0"

    text "第 [combat_turn] 回合" xalign 0.5 ypos 28 size 21 color "#eeddb7" outlines [(2, "#111111", 0, 0)]
    if combat_player_bleed_turns or combat_defend_active or combat_dodge_bonus:
        text ("流血 %d   %s   %s" % (combat_player_bleed_turns, "防御中" if combat_defend_active else "", "闪避姿态" if combat_dodge_bonus else "")) xpos 120 ypos 465 size 18 color "#f0d7be" outlines [(2, "#111111", 0, 0)]

    if combat_show_damage:
        text combat_damage_text:
            xpos (885 if combat_damage_pos == "enemy" else 270)
            ypos 220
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

    frame:
        pos (24, 530)
        xysize (1232, 166)
        padding (18, 10)
        background Solid("#111821f2")
        vbox:
            spacing 9
            hbox:
                spacing 12
                if combat_phase == "player" and not combat_targeting:
                    for attack in ("slash", "heavy"):
                        button:
                            xysize (150, 60)
                            background Solid("#3c434b")
                            hover_background Solid("#59656d")
                            sensitive combat_player_stamina >= battle_attack_cost(attack)
                            action [SetVariable("combat_attack_type", attack), SetVariable("combat_targeting", True)]
                            vbox:
                                text battle_attack_name(attack) size 21 xalign 0.5
                                text ("体力 %d" % battle_attack_cost(attack)) size 15 color "#cabf9f" xalign 0.5
                    textbutton "防御" action Function(player_defend_and_next) text_size 21 yalign 0.5
                    textbutton "闪避" action Function(dodge_stance_and_next) sensitive combat_player_stamina >= 5 text_size 21 yalign 0.5
                    textbutton "药 物品" action Show("combat_items_panel") text_size 21 yalign 0.5
                    textbutton "换武器" action Show("battle_weapon_picker") text_size 21 yalign 0.5
                    textbutton get_stance_name() action Function(toggle_stance) text_size 21 yalign 0.5
                    textbutton "撤退" action Function(retreat_and_check) text_size 21 yalign 0.5
                elif combat_targeting:
                    for part in ("head", "neck", "body", "limbs"):
                        button:
                            xysize (215, 60)
                            background Solid("#3c434b")
                            hover_background Solid("#59656d")
                            sensitive combat_player_stamina >= battle_attack_cost(combat_attack_type)
                            action Function(execute_player_attack, body_part=part)
                            vbox:
                                text get_body_part_name(part) size 21 xalign 0.5
                                text ("命中 %d%% · %.2g倍伤害" % (battle_hit_chance(combat_attack_type, part), get_body_part_mod(part)[0])) size 15 xalign 0.5
                    textbutton "返回" action SetVariable("combat_targeting", False) text_size 21 yalign 0.5
                else:
                    text "对手行动中……" size 21 color "#cabf9f"
            for entry in combat_log[-2:]:
                text entry size 16 color "#bdc0c2"

screen battle_weapon_picker():
    modal True
    zorder 310
    add Solid("#00000090")
    frame:
        align (0.5, 0.5)
        padding (30, 24)
        background Solid("#17212bf5")
        vbox:
            spacing 16
            text "换武器会消耗本回合" size 24
            for item_id in ("iron_sword", "hunting_spear"):
                textbutton items_database[item_id]["name"] action Function(battle_swap_weapon, item_id) sensitive has_item(item_id) text_size 22
            textbutton "返回" action Hide("battle_weapon_picker") text_size 22

screen battle_demo_loadout():
    modal True
    zorder 300
    add "images/battle/road.png" xysize (1280, 720)
    fixed:
        pos (90, 100)
        xysize (520, 520)
        use battle_actor(preview=True)
    frame:
        pos (700, 30)
        xsize 500
        padding (30, 24)
        background Solid("#111821ed")
        vbox:
            spacing 8
            text "战斗演练" size 32 color "#e7d5aa"
            text "独立演练，不继承剧情进度。" size 18
            text "装备" size 24
            for item in ("iron_sword", "hunting_spear", "leather_armor", "chainmail"):
                textbutton items_database[item]["name"] action Function(battle_demo_equip, item) sensitive has_item(item) text_size 22
            textbutton "卸下武器" action Function(battle_demo_unequip, "weapon") text_size 20
            textbutton "卸下护甲" action Function(battle_demo_unequip, "armor") text_size 20
            text (battle_gear_name("weapon") + " · " + battle_gear_name("armor")) size 20 color "#e7d5aa"
            $ _gear_stats = calc_player_combat_stats()
            text ("攻击 %d   防御 %d   闪避 %d%%" % (_gear_stats["attack"], _gear_stats["defense"], _gear_stats["dodge"])) size 18 color "#bcc4c7"
            textbutton "开始演练" action Return(True) text_size 26
            textbutton "返回主菜单" action MainMenu(confirm=False) text_size 20

label battle_visual_demo:
    $ _new_run_bootstrap_done = True
    $ combat_visual_demo_mode = True
    $ battle_demo_prepare()
    call screen battle_demo_loadout
    $ init_combat("bandit")
    call combat_start_internal from _call_visual_demo_combat
    jump battle_visual_demo
