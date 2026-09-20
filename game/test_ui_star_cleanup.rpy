testsuite test_ui_star_cleanup:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase affected_screens_render:
        run Start("test_accessibility_render_fixture") until screen "say" timeout 5.0
        run Show("stats_screen")
        pause 0.4
        assert eval (renpy.get_screen("stats_screen") is not None)
        $ test_estate_capture("stars-stats_screen")
        run Hide("stats_screen")
        pause 0.1
        run Show("companions_screen")
        pause 0.4
        assert eval (renpy.get_screen("companions_screen") is not None)
        $ test_estate_capture("stars-companions_screen")
        run Hide("companions_screen")
        pause 0.1
        run Show("crafting_screen")
        pause 0.4
        assert eval (renpy.get_screen("crafting_screen") is not None)
        $ test_estate_capture("stars-crafting_screen")
        run Hide("crafting_screen")
        pause 0.1
        run Show("cg_gallery")
        pause 0.4
        assert eval (renpy.get_screen("cg_gallery") is not None)
        $ test_estate_capture("stars-cg_gallery")
        run Hide("cg_gallery")
        pause 0.1
        run Show("character_codex")
        pause 0.4
        assert eval (renpy.get_screen("character_codex") is not None)
        $ test_estate_capture("stars-character_codex")
        run Hide("character_codex")
        pause 0.1
        run Show("music_room")
        pause 0.4
        assert eval (renpy.get_screen("music_room") is not None)
        $ test_estate_capture("stars-music_room")
        run Hide("music_room")
        pause 0.1
        run Show("achievement_screen")
        pause 0.4
        assert eval (renpy.get_screen("achievement_screen") is not None)
        $ test_estate_capture("stars-achievement_screen")
        run Hide("achievement_screen")
        pause 0.1
        run Show("balance_debug")
        pause 0.4
        assert eval (renpy.get_screen("balance_debug") is not None)
        $ test_estate_capture("stars-balance_debug")
        run Hide("balance_debug")
        pause 0.1
        run Show("achievement_popup")
        pause 0.4
        assert eval (renpy.get_screen("achievement_popup") is not None)
        $ test_estate_capture("stars-achievement_popup")
        run Hide("achievement_popup")
        pause 0.1
        run Show("ng_plus_banner")
        pause 0.4
        assert eval (renpy.get_screen("ng_plus_banner") is not None)
        $ test_estate_capture("stars-ng_plus_banner")
        run Hide("ng_plus_banner")
        pause 0.1
