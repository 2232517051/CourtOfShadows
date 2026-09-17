testsuite test_supply_art:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase preparation_stock_art:
        run Start("test_supply_art_fixture") until screen "inventory_screen" timeout 10.0
        assert eval (all(get_item_art(i) is not None for i in ITEM_SUPPLY_STOCK))
        click "皮革碎片"
        pause 0.4
        $ test_estate_capture("supply-leather")
        click "水袋"
        pause 0.4
        $ test_estate_capture("supply-waterskin")
        click "圣水"
        pause 0.4
        $ test_estate_capture("supply-holy-water")
        click "解毒药"
        pause 0.4
        $ test_estate_capture("supply-antidote")
        run Hide("inventory_screen")
        advance until screen "crafting_screen" timeout 10.0
        click "祝福战锤"
        pause 0.4
        $ test_estate_capture("supply-hammer-materials")

label test_supply_art_fixture:
    $ _new_run_bootstrap_done = True
    $ battle_demo_prepare()
    $ inventory_items = [("leather_scraps", 2), ("waterskin", 2), ("holy_water", 2), ("antidote", 1), ("iron_ore", 3)]
    show screen inventory_screen
    while renpy.get_screen("inventory_screen"):
        pause 0.1
    call open_crafting(["blessed_mace"])
    return
