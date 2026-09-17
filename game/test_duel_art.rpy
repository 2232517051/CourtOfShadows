## Asset staging only: this screen does not start or settle the story duel.
testsuite test_duel_art:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase castle_and_cedric:
        run Start("test_duel_art_stage") until screen "test_duel_art_stage_screen" timeout 10.0
        assert eval (renpy.loadable("images/battle/cedric-v1.png") and renpy.loadable("images/battle/castle-duel-v1.png"))
        pause 0.5
        $ test_estate_capture("castle-cedric-art-stage")

label test_duel_art_stage:
    $ _new_run_bootstrap_done = True
    $ quick_menu = False
    call screen test_duel_art_stage_screen
    return

screen test_duel_art_stage_screen():
    modal True
    add "images/battle/castle-duel-v1.png" xysize (1280, 720)
    add "images/battle/loadouts_v3/chain-knight.png" pos (225, 120) xysize (375, 375)
    add "images/battle/cedric-v1.png" pos (715, 132) xysize (356, 356)
