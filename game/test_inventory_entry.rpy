testsuite test_inventory_entry:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.font_size = preferences.font_size
        $ persistent.privacy_agreed = True
    after testcase:
        $ preferences.font_size = _test.font_size
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase story_button_and_keyboard:
        run Start("test_accessibility_render_fixture") until screen "say" timeout 5.0
        $ preferences.font_size = 1.5
        $ renpy.restart_interaction()
        pause 0.3
        assert eval (inventory_entry_available())
        $ _test.bounds = renpy.test.testfocus.focus_from_displayable(renpy.get_widget("quick_menu", "quick_preferences"))
        assert eval (_test.bounds.x + _test.bounds.w <= config.screen_width)
        $ test_estate_capture("story-backpack-entry")
        click id "quick_inventory"
        pause until screen "inventory_screen" timeout 3.0
        assert eval (renpy.get_widget("inventory_screen", "inventory_actor") is not None)
        $ test_estate_capture("story-backpack-open")
        keysym "K_i"
        pause until eval (not renpy.get_screen("inventory_screen")) timeout 3.0
        keysym "K_i"
        pause until screen "inventory_screen" timeout 3.0
        keysym "K_ESCAPE"
        pause until eval (not renpy.get_screen("inventory_screen")) timeout 3.0
        $ combat_active = True
        $ renpy.restart_interaction()
        pause 0.2
        keysym "K_i"
        pause 0.2
        assert eval (not inventory_entry_available() and not renpy.get_screen("inventory_screen"))
        $ combat_active = False
        run ShowMenu("preferences") until screen "preferences" timeout 3.0
        keysym "K_i"
        pause 0.2
        assert eval (not inventory_entry_available() and not renpy.get_screen("inventory_screen"))
        click "« 返回"
        pause until screen "say" timeout 3.0
