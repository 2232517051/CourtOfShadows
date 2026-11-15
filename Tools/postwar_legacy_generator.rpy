## Copy this generator and game/test_postwar_legacy.rpy into the archived
## pre-postwar game's game directory. Set COS_POSTWAR_TEST_SAVES first.
## The current runtime loads the resulting fixtures; it never generates them.
testsuite make_postwar_legacy:
    enabled bool(os.environ.get("COS_POSTWAR_TEST_SAVES")) and not renpy.has_label("postwar_play")
    before testcase:
        $ persistent.privacy_agreed = True
        $ preferences.transitions = 0
        assert eval (bool(os.environ.get("COS_POSTWAR_TEST_SAVES")))
        assert eval (not hasattr(store, "postwar_started"))
    after testcase:
        run MainMenu(confirm=False)
    testcase before_iron:
        run Start("test_legacy_before_iron")
        pause until screen "say" timeout 10.0
        pause 0.2
        run FileSave("legacy-before-iron", confirm=False)
        assert eval (renpy.can_load("1-legacy-before-iron"))
    testcase after_iron:
        run Start("test_legacy_after_iron")
        pause until screen "say" timeout 10.0
        pause 0.2
        run FileSave("legacy-after-iron", confirm=False)
        assert eval (renpy.can_load("1-legacy-after-iron"))
    testcase before_vassal:
        run Start("test_legacy_before_vassal")
        pause until screen "say" timeout 10.0
        pause 0.2
        run FileSave("legacy-before-vassal", confirm=False)
        assert eval (renpy.can_load("1-legacy-before-vassal"))

