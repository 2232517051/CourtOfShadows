testsuite test_father_growth:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.difficulty = persistent.difficulty
        $ persistent.privacy_agreed = True
        $ persistent.difficulty = "normal"
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ persistent.difficulty = _test.difficulty

    testcase childhood_gate_children:
        run Start("test_growth_childhood")
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        $ renpy.screenshot(config.basedir + "/outputs/father-growth/childhood-works.png")
        click "跟随父亲走侧门"
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        $ renpy.screenshot(config.basedir + "/outputs/father-growth/childhood-alarm.png")
        click "照看避难的孩童"
        advance until eval (_growth_child_done) timeout 10.0
        assert eval (father_growth_work == "gate" and father_growth_alarm == "children")
        assert eval ((power, intrigue, wealth, loyalty, reputation) == _growth_before)
        advance until screen "choice" timeout 10.0
        assert eval (len(renpy.get_screen_variable("items", screen="choice")) == 4)
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "绕行侧门小路"
        advance until eval (_growth_done) timeout 10.0
        assert eval (ch1_growth_patrol_outcome == "gate" and not combat_active)

    testcase childhood_drain_messages:
        run Start("test_growth_childhood")
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "检查排水沟细节"
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "去门房传递消息"
        advance until eval (_growth_child_done) timeout 10.0
        assert eval (father_growth_work == "drain" and father_growth_alarm == "messages")
        assert eval ((power, intrigue, wealth, loyalty, reputation) == _growth_before)
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "遣村民向城堡求援"
        advance until eval (_growth_done) timeout 10.0
        assert eval (ch1_growth_patrol_outcome == "signal")

    testcase old_save_wait_and_no_repeat:
        run Start("test_growth_adult")
        advance until screen "choice" timeout 10.0
        assert eval (not father_growth_work and not father_growth_alarm)
        assert eval (len(renpy.get_screen_variable("items", screen="choice")) == 2)
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "退回村庄求援"
        advance until eval (_growth_done) timeout 10.0
        assert eval (ch1_growth_patrol_outcome == "wait" and _growth_repeat_unchanged)
        assert eval ((power, intrigue, wealth, loyalty, reputation) == _growth_before)

    testcase childhood_cover:
        run Start("test_growth_cover")
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "退回村庄借掩护"
        advance until eval (_growth_done) timeout 10.0
        assert eval (ch1_growth_patrol_outcome == "cover" and not combat_active)

    testcase combat_victory:
        run Start("test_growth_adult")
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "正面迎战劫匪"
        advance until screen "combat_preview" timeout 10.0
        click "整理装备"
        click "铁剑"
        click id "inventory_equip"
        click "X"
        click "迎战"
        pause until screen "combat_screen" timeout 10.0
        assert eval (battle_visual_enabled() and equipped_weapon == "iron_sword")
        pause 0.8
        $ renpy.screenshot(config.basedir + "/outputs/father-growth/combat-victory.png")
        $ combat_player_bleed_turns = 3
        $ combat_player_bleed_dmg = 2
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        click "继续"
        advance until eval (_growth_done) timeout 15.0
        assert eval (ch1_growth_patrol_outcome == "victory" and not combat_active and combat_visual_scene is None)
        assert eval (equipped_weapon == "iron_sword" and _growth_repeat_unchanged)
        assert eval (not combat_player_bleed_turns and not combat_player_bleed_dmg)
        assert eval (injury_head + injury_body + injury_limb >= 2)

    testcase combat_defeat:
        run Start("test_growth_adult")
        advance until screen "choice" timeout 10.0
        $ injury_body = 0
        $ _test.power_before_defeat = power
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "正面迎战劫匪"
        advance until screen "combat_preview" timeout 10.0
        click "整理装备"
        click "铁剑"
        click id "inventory_equip"
        click "X"
        click "迎战"
        pause until screen "combat_screen" timeout 10.0
        assert eval (battle_visual_enabled() and equipped_weapon == "iron_sword")
        pause 0.8
        $ renpy.screenshot(config.basedir + "/outputs/father-growth/combat-defeat.png")
        $ combat_player_bleed_turns = 3
        $ combat_player_bleed_dmg = 2
        run Show("_test_finish_battle", outcome="defeat")
        pause until screen "combat_defeat" timeout 5.0
        click "继续"
        advance until eval (_growth_done) timeout 15.0
        assert eval (ch1_growth_patrol_outcome == "defeat" and not combat_active and combat_visual_scene is None)
        assert eval (equipped_weapon == "iron_sword" and _growth_repeat_unchanged)
        assert eval (not combat_player_bleed_turns and not combat_player_bleed_dmg)
        assert eval (injury_head + injury_body + injury_limb > 0 and power == _test.power_before_defeat - 2)

    testcase combat_retreat:
        run Start("test_growth_adult")
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "正面迎战劫匪"
        advance until screen "combat_preview" timeout 10.0
        click "整理装备"
        click "铁剑"
        click id "inventory_equip"
        click "X"
        click "迎战"
        pause until screen "combat_screen" timeout 10.0
        assert eval (battle_visual_enabled() and equipped_weapon == "iron_sword")
        run FileSave("growth-battle-test", confirm=False)
        $ father_growth_work = "gate"
        run Function(test_growth_load_once)
        pause until screen "combat_screen" timeout 10.0
        assert eval (not father_growth_work and ch1_growth_patrol_outcome is None and battle_visual_enabled())
        pause 0.8
        $ renpy.screenshot(config.basedir + "/outputs/father-growth/combat-retreat.png")
        $ combat_player_bleed_turns = 3
        $ combat_player_bleed_dmg = 2
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        advance until eval (_growth_done) timeout 15.0
        assert eval (ch1_growth_patrol_outcome == "retreat" and not combat_active and combat_visual_scene is None)
        assert eval (equipped_weapon == "iron_sword" and _growth_repeat_unchanged)
        assert eval (not combat_player_bleed_turns and not combat_player_bleed_dmg)
        assert eval (injury_head + injury_body + injury_limb >= 2)
        assert eval (get_item_qty("smoke_bomb") == _growth_smoke_before - 1)
        assert eval (quick_menu)

init python:
    def test_growth_load_once():
        if not renpy.session.get("growth_load_once", False):
            renpy.session["growth_load_once"] = True
            renpy.load("1-growth-battle-test")

label test_growth_setup:
    call test_cedric_setup
    $ quick_menu = True
    $ father_growth_work = ""
    $ father_growth_alarm = ""
    $ ch1_growth_patrol_outcome = None
    $ _growth_child_done = False
    $ _growth_done = False
    $ _growth_before = (power, intrigue, wealth, loyalty, reputation)
    $ _growth_smoke_before = get_item_qty("smoke_bomb")
    $ renpy.session["growth_load_once"] = False
    return

label test_growth_childhood:
    call test_growth_setup
    call growth_father_works
    call growth_father_alarm
    $ _growth_child_done = True
    pause 0.1
    call growth_village_memory
    jump test_growth_patrol

label test_growth_cover:
    call test_growth_setup
    $ father_growth_alarm = "children"
    jump test_growth_patrol

label test_growth_adult:
    call test_growth_setup
    call growth_village_memory
    jump test_growth_patrol

label test_growth_patrol:
    call growth_first_patrol
    $ _growth_after = (power, wealth, injury_head, injury_body, injury_limb, list(inventory_items), ch1_growth_patrol_outcome)
    call growth_first_patrol
    $ _growth_repeat_unchanged = _growth_after == (power, wealth, injury_head, injury_body, injury_limb, list(inventory_items), ch1_growth_patrol_outcome)
    $ _growth_done = True
    pause
    return

