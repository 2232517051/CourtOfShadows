testsuite test_testament_items:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase handover_inventory:
        run Start("test_testament_confessed")
        advance until eval (testament_original_obtained) timeout 20.0
        run Show("inventory_screen")
        click "先王遗诏原件"
        assert eval (get_item_qty("royal_testament") == 1 and get_item_qty("royal_private_seal") == 1)
        assert "剧情专用 · 不可出售或丢弃"
        assert eval (renpy.get_widget("inventory_screen", "inventory_discard") is None)
        pause 0.6
        $ test_estate_capture("testament-inventory")
        click "先王私印"
        pause 0.6
        $ test_estate_capture("royal-seal-inventory")
        assert eval (not equip_item("royal_private_seal") and sell_item("royal_testament") == "invalid")
        $ sync_testament_items()
        $ sync_testament_items()
        assert eval (get_item_qty("royal_testament") == 1 and get_item_qty("royal_private_seal") == 1)

    testcase full_bag:
        run Start("test_testament_full_bag") until screen "test_custody_screen" timeout 10.0
        assert eval (get_inventory_count() == get_max_inventory_slots())
        assert eval (get_item_qty("royal_testament") == 1 and get_item_qty("royal_private_seal") == 1)
        assert eval (all(has_item(i) for i in _test_custody_supplies))

    testcase scroll_only:
        run Start("test_testament_scroll_item") until screen "inventory_screen" timeout 10.0
        assert eval (has_item("royal_testament") and not has_item("royal_private_seal"))
        assert eval (not equip_item("royal_testament") and sell_item("royal_private_seal") == "invalid")

label test_testament_full_bag:
    call test_testament_setup
    $ _test_custody_supplies = [i for i, data in items_database.items() if not data.get("quest_item")][:get_max_inventory_slots()]
    $ inventory_items = [(i, 1) for i in _test_custody_supplies]
    $ testament_original_obtained = True
    $ royal_private_seal_obtained = True
    $ sync_testament_items()
    call screen test_custody_screen
    return

label test_testament_scroll_item:
    call test_testament_setup
    $ inventory_items = []
    $ testament_original_obtained = True
    $ testament_from_bishop_hand = True
    $ sync_testament_items()
    show screen inventory_screen
    while renpy.get_screen("inventory_screen"):
        pause 0.1
    return
