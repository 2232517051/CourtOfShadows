testsuite test_name_input:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase chinese_name_render:
        run Start("test_name_input_fixture")
        pause until screen "name_input_screen" timeout 5.0
        # Test runner key names do not accept CJK; emulate committed IME text.
        $ renpy.pygame.event.post(renpy.pygame.event.Event(renpy.pygame.TEXTINPUT, text="赵梓涵"))
        pause 0.3
        assert eval (_name_input_value == "赵梓涵")
        pause 0.3
        $ test_estate_capture("chinese-name-input")
        click "确认"
        pause until screen "test_custody_screen" timeout 5.0
        assert eval (player_name == "赵梓涵" and _test_name_result == "confirm")

label test_name_input_fixture:
    $ _name_input_value = ""
    call screen name_input_screen
    $ _test_name_result = _return
    $ player_name = _name_input_value
    call screen test_custody_screen
    return
