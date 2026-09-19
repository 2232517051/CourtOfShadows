testsuite test_companion_management_actions:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase manage_without_advancing_story:
        run Start("test_companion_management_actions_fixture") until screen "companions_screen" timeout 10.0
        pause 0.6
        click id "companion_recruit_comp_captain"
        pause until eval ("comp_captain" in recruited_companions) timeout 3.0
        assert eval ("comp_captain" in recruited_companions and not _management_story_advanced)
        scroll pos (0.68, 0.65) amount 12
        click id "companion_assign_0"
        assert eval (active_companions[0] == "comp_captain" and not _management_story_advanced)
        click id "companion_assign_1"
        assert eval (active_companions == [None, "comp_captain"] and not _management_story_advanced)
        click id "companion_remove_1"
        assert eval (active_companions == [None, None] and not _management_story_advanced)
        $ companion_equipment["comp_captain"] = {"weapon": "knight_sword", "armor": "chainmail"}
        $ inventory_items = [(iid, 1) for iid, info in items_database.items() if not info.get("quest_item") and iid not in ("knight_sword", "chainmail")][:get_max_inventory_slots()]
        run Function(renpy.restart_interaction)
        scroll pos (0.68, 0.65) amount 12
        click id "companion_dismiss"
        assert eval ("comp_captain" not in recruited_companions and not _management_story_advanced)
        assert eval (len(story_delivery_pending) == 1 and not has_item("knight_sword") and not has_item("chainmail"))
        assert eval (renpy.get_screen("companions_screen") and renpy.get_screen_variable("selected_companion", screen="companions_screen") is None)
        $ test_estate_capture("companion-dismiss-keeps-story")

label test_companion_management_actions_fixture:
    call test_journey_setup
    $ _management_story_advanced = False
    $ first_decree = "reduce_taxes"
    $ story_chapter_num = 2
    $ rel_captain = 40
    $ recruited_companions = set()
    $ active_companions = [None, None]
    $ companion_equipment = {}
    $ story_delivery_pending = {}
    $ story_delivery_sources = set()
    show screen companions_screen
    pause
    $ _management_story_advanced = True
    while True:
        pause 0.1
