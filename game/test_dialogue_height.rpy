testsuite test_dialogue_height:
    before testcase:
        $ _test.old_font_size = preferences.font_size
        $ _test.old_text_cps = preferences.text_cps
        $ _test.old_privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
        $ preferences.text_cps = 0
    after testcase:
        run MainMenu(confirm=False)
        $ preferences.font_size = _test.old_font_size
        $ preferences.text_cps = _test.old_text_cps
        $ persistent.privacy_agreed = _test.old_privacy

    testcase long_narration_large_font:
        $ preferences.font_size = 1.5
        run Start("test_dialogue_height_fixture")
        pause until screen "say" timeout 5.0
        $ _bounds = renpy.test.testfocus.focus_from_displayable(renpy.get_displayable("say", "what"))
        $ _menu = renpy.test.testfocus.focus_from_displayable(renpy.get_displayable("quick_menu", "quick_menu_bar"))
        assert eval (_bounds.y >= 0 and _bounds.y + _bounds.h <= _menu.y)

    testcase normal_font_and_named_dialogue:
        $ preferences.font_size = 1.0
        run Start("test_dialogue_height_fixture")
        pause until screen "say" timeout 5.0
        $ _bounds = renpy.test.testfocus.focus_from_displayable(renpy.get_displayable("say", "what"))
        $ _menu = renpy.test.testfocus.focus_from_displayable(renpy.get_displayable("quick_menu", "quick_menu_bar"))
        assert eval (_bounds.y >= 0 and _bounds.y + _bounds.h <= _menu.y)
        $ preferences.font_size = 1.5
        click pos (0.5, 0.1)
        pause 0.3
        $ _bounds = renpy.test.testfocus.focus_from_displayable(renpy.get_displayable("say", "what"))
        $ _menu = renpy.test.testfocus.focus_from_displayable(renpy.get_displayable("quick_menu", "quick_menu_bar"))
        assert eval (_bounds.y >= 0 and _bounds.y + _bounds.h <= _menu.y)

label test_dialogue_height_fixture:
    $ quick_menu = True
    scene black
    $ _height_sample = next(node.what for node in renpy.game.script.namemap.values() if isinstance(node, renpy.ast.Say) and node.what.startswith("卫队核对据点里的人"))
    "[_height_sample]"
    $ hide_all_chars("captain_img")
    show captain_img at left
    captain "[_height_sample]"
    return
