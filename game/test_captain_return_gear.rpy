testsuite test_captain_return_gear:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase castle_return:
        run Start("test_captain_return_gear_fixture")
        pause until screen "chapter_summary" timeout 10.0
        pause 0.6
        click "继续"
        advance until eval (companion_equipment["comp_captain"]["weapon"] is None) timeout 25.0
        assert eval (get_item_qty("knight_sword") == 1 and get_item_qty("chainmail") == 1)
        assert eval ("comp_captain" in recruited_companions and active_companions == ["comp_captain", None])
        assert eval (ch2_ambush_captain_wounded and not story_delivery_pending)
        $ _test.serial = companion_return_serial
        $ _test.again = captain_return_journey_equipment()
        assert eval (not _test.again and companion_return_serial == _test.serial and get_item_qty("knight_sword") == 1)

    testcase full_bag:
        run Start("test_captain_return_gear_full")
        pause until screen "chapter_summary" timeout 10.0
        pause 0.6
        click "继续"
        advance until eval (companion_equipment["comp_captain"]["weapon"] is None) timeout 25.0
        assert eval (not has_item("knight_sword") and not has_item("chainmail") and len(story_delivery_pending) == 1)
        $ _test.source = next(iter(story_delivery_pending))
        assert eval (story_delivery_pending[_test.source]["items"] == {"knight_sword": 1, "chainmail": 1})
        $ inventory_items = []
        $ _test.claimed = claim_story_delivery(_test.source)
        assert eval (_test.claimed and get_item_qty("knight_sword") == 1 and get_item_qty("chainmail") == 1)
        $ _test.again = captain_return_journey_equipment()
        assert eval (not _test.again and not story_delivery_pending)

label test_captain_return_gear_setup:
    call test_return_setup
    $ combat_active = False
    $ recruited_companions = {"comp_captain"}
    $ active_companions = ["comp_captain", None]
    $ companion_equipment = {"comp_captain": {"weapon": "knight_sword", "armor": "chainmail"}}
    $ inventory_items = []
    $ story_delivery_pending = {}
    $ story_delivery_sources = set()
    $ ch2_ambush_begin(False)
    $ ch2_ambush_resolve("retreat")
    return

label test_captain_return_gear_fixture:
    call test_captain_return_gear_setup
    jump ch2_end

label test_captain_return_gear_full:
    call test_captain_return_gear_setup
    $ inventory_items = [(iid, 1) for iid, info in items_database.items() if not info.get("quest_item") and iid not in ("knight_sword", "chainmail")][:get_max_inventory_slots()]
    jump ch2_end
