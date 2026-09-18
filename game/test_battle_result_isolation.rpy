testsuite test_battle_result_isolation:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase stale_result_cleared:
        run Start("test_result_isolation_fixture")
        advance until screen "combat_preview" timeout 10.0
        assert eval (combat_result is None and ch2_ambush_outcome is None and not ch2_ambush_captive)
        run Show("test_abort_preview")
        click "test-abort"
        pause until eval (_result_preview_returned) timeout 5.0
        assert eval (combat_result is None and combat_visual_scene is None and quick_menu)

    testcase ambush_retries_then_retreats:
        run Start("test_result_ambush_fixture")
        advance until screen "combat_preview" timeout 10.0
        run Show("test_abort_preview")
        click "test-abort"
        pause 0.3
        assert eval (renpy.get_screen("combat_preview") is not None and not _result_preview_returned and ch2_ambush_outcome is None)
        click "迎战"
        pause until screen "combat_turn_wait" timeout 5.0
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        advance until eval (_result_preview_returned) timeout 5.0
        assert eval (combat_result == "retreat" and ch2_ambush_outcome == "retreat" and not ch2_ambush_captive)
        assert eval (not has_item("smoke_bomb") and not combat_active and ch2_ambush_wounded == 4)

screen test_abort_preview():
    zorder 999
    textbutton "test-abort":
        action [Hide("test_abort_preview"), Return(None)]

label test_result_isolation_setup:
    call test_journey_setup
    $ ch2_ambush_begin(True)
    $ combat_result = "victory"
    $ combat_visual_scene = None
    $ quick_menu = True
    $ _result_preview_returned = False
    return

label test_result_isolation_fixture:
    call test_result_isolation_setup
    call combat_with_preview("ambush_attacker", "return_ambush")
    $ _result_preview_returned = True
    pause
    return

label test_result_ambush_fixture:
    call test_result_isolation_setup
    call ch2_ambush_fight
    $ _result_preview_returned = True
    pause
    return
