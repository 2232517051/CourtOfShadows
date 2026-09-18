testsuite test_captain_support:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase action_and_context:
        run Start("test_captain_support_fixture") until screen "combat_screen" timeout 10.0
        assert eval captain_support_ready()
        $ test_captain_support_boundaries()
        $ _test.before = combat_enemy_hp
        $ _test.damage = captain_support_damage()
        pause 0.8
        $ test_estate_capture("captain-support-ready")
        click id "captain_support"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (combat_enemy_hp == _test.before - _test.damage and not captain_support_ready())
        assert eval ("comp_captain" in companion_skill_used and not combat_player_first_strike)
        $ _test.hp = combat_enemy_hp
        run Function(captain_support_action)
        assert eval (combat_enemy_hp == _test.hp and combat_turn == 2)
        $ test_estate_capture("captain-support-used")
        run FileSave("captain-support", confirm=False)
        $ companion_skill_used = set()
        run Function(test_captain_support_load)
        pause until eval ("comp_captain" in companion_skill_used) timeout 10.0
        assert eval (not captain_support_ready())

    testcase chapter_entry:
        run Start("test_captain_departure")
        advance until screen "item_preparation_screen" timeout 15.0
        click "与雷恩安排协同"
        pause until screen "captain_preparation_screen" timeout 5.0
        assert eval (not recruited_companions and "comp_captain" not in active_companions)
        click id "captain_assign"
        assert eval ("comp_captain" in recruited_companions and "comp_captain" in active_companions)
        click "装备猎矛"
        assert eval (companion_equipment["comp_captain"]["weapon"] == "hunting_spear" and not has_item("hunting_spear"))
        pause 0.6
        $ test_estate_capture("captain-return-coordination")
        click "返回整备"
        click "整备完毕，继续"
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "立刻下令警戒"
        advance until screen "combat_preview" timeout 15.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        assert eval (captain_support_ready() and not companion_skill_used)
        pause 0.8
        click id "captain_support"
        pause until eval ("comp_captain" in companion_skill_used) timeout 5.0

    testcase preparation_guards:
        run Start("test_captain_departure")
        advance until screen "item_preparation_screen" timeout 15.0
        $ rel_captain = 29
        click "与雷恩安排协同"
        run Function(captain_assign_support)
        assert eval (not recruited_companions and "comp_captain" not in active_companions)
        $ rel_captain = 30
        run Function(renpy.restart_interaction)
        click id "captain_assign"
        assert eval ("comp_captain" in active_companions)
        click id "captain_assign"
        assert eval ("comp_captain" not in active_companions and "comp_captain" in recruited_companions)
        $ combat_active = True
        run Function(captain_assign_support)
        assert eval ("comp_captain" not in active_companions)
        $ combat_active = False
        $ item_preparation_place = "market"
        run Function(captain_assign_support)
        assert eval ("comp_captain" not in active_companions)

    testcase classic_equipment_support:
        run Start("test_captain_support_fixture") until screen "combat_screen" timeout 10.0
        $ equipped_weapon = "executioner_axe"
        run Function(renpy.restart_interaction)
        pause 0.8
        assert eval (not battle_visual_enabled() and captain_support_ready())
        $ test_estate_capture("captain-support-classic")
        click id "captain_support"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (not captain_support_ready())

    testcase support_victory:
        run Start("test_captain_support_fixture") until screen "combat_screen" timeout 10.0
        $ combat_enemy_hp = 1
        click id "captain_support"
        pause until screen "combat_victory" timeout 5.0
        click "继续"
        pause until eval (_captain_test_done) timeout 5.0
        assert eval (ch2_ambush_captive and ch2_ambush_outcome == "victory" and not combat_active)

label test_captain_departure:
    call test_return_setup
    $ recruited_companions = set()
    $ active_companions = [None, None]
    $ companion_equipment = {}
    $ first_decree = "reduce_taxes"
    $ story_chapter_num = 2
    $ rel_captain = 40
    jump ch2_assassination

label test_captain_support_fixture:
    $ _new_run_bootstrap_done = True
    $ _captain_test_done = False
    scene bg return_ambush
    $ battle_demo_prepare()
    $ combat_visual_demo_mode = False
    $ combat_visual_scene = "return_ambush"
    $ ch2_ambush_begin(True)
    $ recruited_companions = {"comp_captain"}
    $ active_companions = ["comp_captain", None]
    $ companion_equipment = {"comp_captain": {"weapon": "knight_sword", "armor": "chainmail"}}
    $ rel_captain = 40
    $ init_combat("ambush_attacker")
    $ combat_enemy_hp = combat_enemy_max_hp = 500
    call combat_start_internal
    $ ch2_ambush_resolve(combat_result)
    $ _captain_test_done = True
    while True:
        pause 0.1

init python:
    def test_captain_support_load():
        if not renpy.session.get("captain_support_load", False):
            renpy.session["captain_support_load"] = True
            renpy.load("1-captain-support")

    def test_captain_support_boundaries():
        # Gate both UI and direct backend calls in unavailable scene/state variants.
        baseline = store.combat_enemy_hp
        for field, value in (("combat_visual_scene", "forest_investigation"),
                             ("combat_visual_scene", "cedric_duel"),
                             ("ch2_ambush_ready", False),
                             ("ch2_ambush_captain_wounded", True),
                             ("active_companions", [None, None]),
                             ("recruited_companions", set()),
                             ("combat_phase", "enemy"),
                             ("combat_active", False)):
            old = getattr(store, field)
            try:
                setattr(store, field, value)
                assert not captain_support_ready(), field
                captain_support_action()
                assert store.combat_enemy_hp == baseline and not store.companion_skill_used
            finally:
                setattr(store, field, old)
        armed = captain_support_damage()
        old_gear = store.companion_equipment
        old_rel = store.rel_captain
        try:
            store.companion_equipment = {}
            assert captain_support_damage() == armed - 10
            store.rel_captain = 70
            assert captain_support_damage() > armed - 10
        finally:
            store.companion_equipment = old_gear
            store.rel_captain = old_rel
