testsuite test_postwar_review:
    before testcase:
        $ _test.timeout = 30.0
        $ _test.pw_privacy = persistent.privacy_agreed
        $ _test.pw_font = preferences.font_size
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.pw_privacy
        $ preferences.font_size = _test.pw_font
    testcase project_choices:
        run Start("test_postwar_project_review")
        advance until screen "choice" timeout 30.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 5.0
        pause 0.5
        $ renpy.screenshot(config.basedir + "/outputs/postwar/project-review-" + ("small" if renpy.variant("small") else "desktop") + ".png")
        click "优先扩建现有诊所，安置伤病者"
        advance until eval (postwar_project == "clinic") timeout 10.0
        assert eval (postwar_project == "clinic")
    testcase clinic_scene:
        run Start("test_postwar_clinic_review")
        advance until eval ("诊所" in (_last_say_what or "")) timeout 30.0
        pause 0.6
        assert eval (renpy.showing("bg postwar_clinic"))
        assert eval (renpy.get_screen_variable("_say_window_height", screen="say") < config.screen_height)
        $ renpy.screenshot(config.basedir + "/outputs/postwar/clinic-review-" + ("small" if renpy.variant("small") else "desktop") + ".png")

label test_postwar_project_review:
    $ _new_run_bootstrap_done = True
    $ preferences.font_size = 1.5
    $ built_clinic = True
    $ postwar_begin("holy_guardian")
    call postwar_project_scene
    pause
    return

label test_postwar_clinic_review:
    $ _new_run_bootstrap_done = True
    $ preferences.font_size = 1.5
    $ built_clinic = True
    $ postwar_begin("holy_guardian")
    $ postwar_choose("food", "ration")
    $ postwar_choose("project", "clinic")
    $ postwar_choose("muster", "escort")
    $ postwar_choose("politics", "joint")
    $ postwar_choose("companion", "reserve")
    call postwar_summer_scene
    pause
    return
