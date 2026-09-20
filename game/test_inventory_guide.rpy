testsuite test_inventory_guide:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.guide_seen = persistent.inventory_guide_seen
        $ persistent.privacy_agreed = True
        $ persistent.inventory_guide_seen = False
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.inventory_guide_seen = _test.guide_seen
        $ persistent.privacy_agreed = _test.privacy
        $ renpy.save_persistent()

    testcase starting_kit_presentation:
        run Start("test_inventory_guide_starting_kit") until screen "inventory_guide" timeout 5.0
        pause 0.3
        assert eval (inventory_guide_items() == ["iron_sword", "leather_armor", "health_potion"])
        $ test_estate_capture("inventory-guide-starting-kit")
        click id "inventory_guide_open"
        pause until screen "inventory_screen" timeout 3.0

    testcase first_item_opens_real_bag_once:
        run Start("test_accessibility_render_fixture") until screen "say" timeout 5.0
        pause 0.4
        assert eval (not renpy.get_screen("inventory_guide"))
        $ add_item("iron_sword", 1)
        $ renpy.restart_interaction()
        pause until screen "inventory_guide" timeout 3.0
        $ test_estate_capture("inventory-guide-first-item")
        click id "inventory_guide_open"
        pause until screen "inventory_screen" timeout 3.0
        assert eval (persistent.inventory_guide_seen)
        click "铁剑"
        click id "inventory_equip"
        assert eval (equipped_weapon == "iron_sword")
        keysym "K_ESCAPE"
        pause 0.5
        assert eval (not renpy.get_screen("inventory_guide"))
        run Show("item_preparation_screen")
        pause 0.5
        assert eval (not renpy.get_screen("inventory_guide"))
        run Hide("item_preparation_screen")

    testcase old_save_preparation_fallback:
        run Start("test_accessibility_render_fixture") until screen "say" timeout 5.0
        $ quick_menu = False
        $ add_item("leather_armor", 1)
        run Show("item_preparation_screen")
        pause until screen "inventory_guide" timeout 3.0
        $ test_estate_capture("inventory-guide-preparation")
        click id "inventory_guide_dismiss"
        pause 0.4
        assert eval (persistent.inventory_guide_seen and not renpy.get_screen("inventory_guide"))
        run Hide("item_preparation_screen")

    testcase battle_preview_and_combat_guard:
        run Start("test_accessibility_render_fixture") until screen "say" timeout 5.0
        $ quick_menu = False
        $ add_item("bandage", 1)
        $ combat_active = True
        assert eval (not inventory_guide_needed())
        $ combat_active = False
        run Show("combat_preview")
        pause until screen "inventory_guide" timeout 3.0
        click id "inventory_guide_dismiss"
        assert eval (persistent.inventory_guide_seen)
        run Hide("combat_preview")

label test_inventory_guide_starting_kit:
    scene expression "images/battle/preview-v2.png"
    $ init_starting_inventory()
    jump test_accessibility_render_fixture
