testsuite test_release_3130:
    testcase metadata_screens:
        $ _test.timeout = 30.0
        $ _test.release_privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
        run Show("changelog_screen")
        pause 1.0
        assert screen "changelog_screen"
        $ renpy.screenshot(config.basedir + "/outputs/release-3.13.0/changelog.png")
        run Hide("changelog_screen")
        run Show("about")
        pause 1.0
        assert screen "about"
        $ renpy.screenshot(config.basedir + "/outputs/release-3.13.0/about.png")
        run Hide("about")
        $ persistent.privacy_agreed = _test.release_privacy
