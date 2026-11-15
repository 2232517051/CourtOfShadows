testsuite test_release_3120:
    testcase metadata_screens:
        $ _test.timeout = 30.0
        $ _test.release_privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
        run Show("changelog_screen")
        pause 1.0
        assert screen "changelog_screen"
        $ renpy.screenshot(config.basedir + "/outputs/release-postwar/changelog.png")
        run Hide("changelog_screen")
        run Show("about")
        pause 1.0
        assert screen "about"
        $ renpy.screenshot(config.basedir + "/outputs/release-postwar/about.png")
        run Hide("about")
        $ persistent.privacy_agreed = _test.release_privacy
