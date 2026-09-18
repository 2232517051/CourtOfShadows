testsuite test_equipment_icons:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase inventory_and_gallery:
        run Start("test_equipment_icons_fixture") until screen "inventory_screen" timeout 10.0
        assert eval (all(get_item_art(i) is not None for i in TEST_EQUIPMENT_ICONS))
        click "王室之刃"
        pause 0.4
        $ test_estate_capture("equipment-icons-inventory")
        run Hide("inventory_screen")
        advance until screen "test_equipment_icons_gallery" timeout 5.0
        pause 0.5
        $ test_estate_capture("equipment-icons-gallery")

    testcase entire_database_art:
        run Start("test_all_item_icons_fixture") until screen "test_all_item_icons_gallery" timeout 10.0
        assert eval (all(get_item_art(i) is not None for i in items_database))
        pause 0.5
        $ test_estate_capture("all-item-icons-gallery")

init python:
    TEST_EQUIPMENT_ICONS = ("royal_blade", "battle_axe", "iron_mace", "halberd", "dagger", "assassin_blade", "shadow_cloak", "plate_armor", "lucky_coin", "war_medal", "holy_cross")

screen test_equipment_icons_gallery():
    add Solid("#111c25")
    grid 6 2:
        align (0.5, 0.5)
        spacing 12
        for iid in TEST_EQUIPMENT_ICONS:
            vbox:
                xsize 180
                use item_art(iid, 150)
                text items_database[iid]["name"] size 20
                use item_art(iid, 56)
        null

label test_equipment_icons_fixture:
    $ _new_run_bootstrap_done = True
    $ battle_demo_prepare()
    $ inventory_items = [(iid, 1) for iid in TEST_EQUIPMENT_ICONS]
    show screen inventory_screen
    while renpy.get_screen("inventory_screen"):
        pause 0.1
    call screen test_equipment_icons_gallery
    return

screen test_all_item_icons_gallery():
    add Solid("#111c25")
    vpgrid:
        cols 8
        xysize (1200, 660)
        align (0.5, 0.5)
        mousewheel True
        draggable True
        for iid in sorted(items_database):
            vbox:
                xsize 150
                ysize 128
                use item_art(iid, 96)
                text items_database[iid]["name"] size 16

label test_all_item_icons_fixture:
    $ _new_run_bootstrap_done = True
    $ battle_demo_prepare()
    $ quick_menu = False
    call screen test_all_item_icons_gallery
    return
