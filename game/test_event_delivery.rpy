testsuite test_event_delivery:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
        $ _test.difficulty = persistent.difficulty
        $ persistent.difficulty = "normal"
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ persistent.difficulty = _test.difficulty

    testcase full_bag_retry:
        run Start("test_delivery_fixture") until screen "random_event_screen" timeout 10.0
        click "购买药草“采购药材物资”"
        pause until screen "event_item_delivery_problem" timeout 5.0
        assert eval (wealth == 40 and not has_item("bandage") and not has_item("medicinal_herbs"))
        assert eval (event_delivery_status(_random_events["wandering_merchant"]["choices"][0]["success"]["effects"])[1] == "还需腾出 2 格")
        $ test_estate_capture("event-delivery-full")
        click "整理行囊"
        pause until screen "inventory_screen" timeout 5.0
        click "X"
        $ remove_item(inventory_items[0][0])
        assert eval (event_delivery_status(_random_events["wandering_merchant"]["choices"][0]["success"]["effects"])[1] == "还需腾出 1 格")
        click "重新交接"
        pause until screen "event_item_delivery_problem" timeout 5.0
        assert eval (wealth == 40 and not has_item("bandage") and not has_item("medicinal_herbs"))
        $ remove_item(inventory_items[0][0])
        click "重新交接"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (wealth == 35 and get_item_qty("bandage") == 3 and get_item_qty("medicinal_herbs") == 2)
        click "继续"
        advance until eval (_delivery_done) timeout 5.0

    testcase cancel:
        run Start("test_delivery_fixture") until screen "random_event_screen" timeout 10.0
        click "购买药草“采购药材物资”"
        pause until screen "event_item_delivery_problem" timeout 5.0
        click "取消交接"
        advance until eval (_delivery_done) timeout 5.0
        assert eval (wealth == 40 and not has_item("bandage") and not has_item("medicinal_herbs"))

label test_delivery_fixture:
    $ _new_run_bootstrap_done = True
    $ _delivery_done = False
    $ combat_active = False
    $ wealth = 40
    $ power = 0
    $ inventory_items = [(iid, 1) for iid, info in items_database.items() if not info.get("quest_item") and iid not in ("bandage", "medicinal_herbs")][:get_max_inventory_slots()]
    call _random_event_handler(_random_events["wandering_merchant"])
    $ _delivery_done = True
    pause
    return
