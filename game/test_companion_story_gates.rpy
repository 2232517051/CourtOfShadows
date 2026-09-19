testsuite test_companion_story_gates:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase recruitment_and_identity:
        run Start("test_companion_story_gates_fixture") until screen "companions_screen" timeout 10.0
        assert eval (not is_companion_available("comp_elena") and not recruit_companion("comp_elena"))
        assert eval (not is_companion_available("comp_lily_agent") and not recruit_companion("comp_lily_agent"))
        $ elena_spy_known = True
        $ _test.recruited = recruit_companion("comp_elena")
        $ _test.assigned = set_active_companion("comp_elena", 0)
        assert eval (_test.recruited and _test.assigned)
        $ dark_lily_joined = True
        assert eval (is_companion_available("comp_lily_agent"))
        $ dark_lily_destroyed = True
        assert eval (not recruit_companion("comp_lily_agent"))
        $ dark_lily_destroyed = False
        $ combat_active = True
        assert eval (not recruit_companion("comp_lily_agent") and not recruit_companion("comp_captain"))
        $ combat_active = False
        $ _test.recruited = recruit_companion("comp_lily_agent")
        assert eval (_test.recruited)

    testcase legacy_equipment_without_spoiler:
        run Start("test_companion_story_gates_fixture") until screen "companions_screen" timeout 10.0
        $ recruited_companions = {"comp_elena"}
        $ companion_equipment = {"comp_elena": {"weapon": "hunting_spear", "armor": None}}
        run Function(renpy.restart_interaction)
        click "艾琳娜"
        pause 0.6
        assert eval (companion_visible_profile("comp_elena")["title"] == "侍女")
        assert eval ("暗百合" not in companion_visible_profile("comp_elena")["desc"] and not set_active_companion("comp_elena", 0))
        $ test_estate_capture("companion-elena-unrevealed")
        $ _test.returned = unequip_companion("comp_elena", "weapon")
        assert eval (_test.returned and has_item("hunting_spear"))
        $ elena_identity_exposed_known = True
        run Function(renpy.restart_interaction)
        assert eval (is_companion_available("comp_elena") and set_active_companion("comp_elena", 0))
        assert eval (companion_visible_profile("comp_elena")["title"] == "暗影侍女")

    testcase assigned_before_story_change:
        run Start("test_companion_story_gates_fixture") until screen "companions_screen" timeout 10.0
        $ recruited_companions = {"comp_elena", "comp_lily_agent"}
        $ active_companions = ["comp_elena", "comp_lily_agent"]
        $ companion_equipment = {"comp_elena": {"weapon": "hunting_spear"}}
        assert eval (get_active_companions() == [])
        assert eval (active_companions == ["comp_elena", "comp_lily_agent"] and companion_equipment["comp_elena"]["weapon"] == "hunting_spear")
        run Function(renpy.restart_interaction)
        click "艾琳娜"
        pause 0.6
        $ test_estate_capture("companion-assignment-paused")
        $ elena_spy_known = True
        $ dark_lily_joined = True
        assert eval (get_active_companions() == ["comp_elena", "comp_lily_agent"])
        $ dark_lily_destroyed = True
        assert eval (get_active_companions() == ["comp_elena"])
        $ _test.removed = set_active_companion(None, 1)
        assert eval (_test.removed and active_companions[1] is None)

label test_companion_story_gates_fixture:
    call test_journey_setup
    $ first_decree = "reduce_taxes"
    $ story_chapter_num = 3
    $ rel_elena = rel_lily = rel_captain = 80
    $ recruited_companions = set()
    $ active_companions = [None, None]
    $ companion_equipment = {}
    $ elena_spy_known = False
    $ elena_identity_exposed_known = False
    $ dark_lily_joined = False
    $ dark_lily_destroyed = False
    show screen companions_screen
    while True:
        pause 0.1
