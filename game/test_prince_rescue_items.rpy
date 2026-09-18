testsuite test_prince_rescue_items:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase carried_smoke_covers_rescue:
        run Start("test_prince_rescue_supplied")
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        pause 0.5
        $ test_estate_capture("rescue-smoke-choice")
        $ _test.stats = (power, intrigue, reputation)
        click "用烟雾掩护众人撤离（烟雾弹 ×1）"
        advance until eval (ch4_rescue_smoke_used) timeout 5.0
        assert eval (get_item_qty("smoke_bomb") == 1 and (power, intrigue, reputation) == _test.stats and not ch4_rescue_partial)
        assert eval (not use_prince_rescue_smoke() and get_item_qty("smoke_bomb") == 1)
        advance until screen "choice" timeout 15.0
        assert "问他是否还有没说出口的理由"
        assert eval (get_item_qty("smoke_bomb") == 1 and not ch4_rescue_partial)

    testcase no_smoke_keeps_existing_options:
        run Start("test_prince_rescue_unsupplied")
        advance until screen "choice" timeout 10.0
        assert eval (not any("烟雾弹" in item.caption for item in renpy.get_screen("choice").scope["items"]))
        assert eval (not use_prince_rescue_smoke() and not ch4_rescue_smoke_used)
        assert "硬闯——直接杀出去"

    testcase combat_cannot_spend_story_supply:
        run Start("test_prince_rescue_supplied")
        advance until screen "choice" timeout 10.0
        $ combat_active = True
        assert eval (not use_prince_rescue_smoke() and get_item_qty("smoke_bomb") == 2 and not ch4_rescue_smoke_used)
        $ combat_active = False

label test_prince_rescue_supplied:
    call test_journey_setup
    $ ch4_rescue_combat_outcome = None
    $ ch4_rescue_partial = False
    $ ch4_rescue_smoke_used = False
    $ inventory_items = [("smoke_bomb", 2)]
    scene bg dungeon
    jump ch4_rescue_patrol

label test_prince_rescue_unsupplied:
    call test_journey_setup
    $ ch4_rescue_combat_outcome = None
    $ ch4_rescue_partial = False
    $ ch4_rescue_smoke_used = False
    $ inventory_items = []
    scene bg dungeon
    jump ch4_rescue_patrol
