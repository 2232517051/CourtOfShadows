testsuite test_poisoned_well_medicine:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase use_labelled_bottle:
        run Start("test_well_with_medicine") until screen "random_event_screen" timeout 10.0
        assert eval (len(available_event_choices(_random_events["exp_poisoned_well"])) == 4)
        scroll pos (0.5, 0.6) amount 12
        pause 0.6
        $ test_estate_capture("well-medicine-choice")
        click "交出影月草解毒剂，请医师核对后使用（消耗一瓶）"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (poisoned_well_medicine_used and not has_item("shadowleaf_antidote"))
        assert "消耗 影月草解毒剂 ×1"
        assert eval (get_item_qty("lily_antidote") == 1 and get_item_qty("antidote") == 1 and wealth == 40)
        scroll pos (0.5, 0.6) amount 8
        pause 0.6
        $ test_estate_capture("well-medicine-result")
        click "继续"
        pause until eval (_well_test_done) timeout 5.0
        assert eval (last_event_result == "毒井悬案 成功")

    testcase wrong_bottles:
        run Start("test_well_wrong_medicine") until screen "random_event_screen" timeout 10.0
        assert eval ([i for i, c in available_event_choices(_random_events["exp_poisoned_well"])] == [0, 1, 2])
        $ _test.wealth_cost = battle_stat_delta("wealth", -5)
        click "请医师研制解药“治疗优先”"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (not poisoned_well_medicine_used and wealth == 40 + _test.wealth_cost)
        assert eval (has_item("lily_antidote") and has_item("antidote"))

    testcase missing_bottle_is_atomic:
        run Start("test_well_wrong_medicine") until screen "random_event_screen" timeout 10.0
        $ _test.before = (wealth, loyalty, faith, reputation)
        $ _test.applied = _apply_effects(_random_events["exp_poisoned_well"]["choices"][3]["success"]["effects"])
        assert eval (not _test.applied and not poisoned_well_medicine_used)
        assert eval ((wealth, loyalty, faith, reputation) == _test.before and has_item("lily_antidote") and has_item("antidote"))

label test_well_setup:
    $ _new_run_bootstrap_done = True
    $ combat_active = False
    $ story_chapter_num = 4
    $ inventory_items = [("lily_antidote", 1), ("antidote", 1)]
    $ wealth = 40
    $ poisoned_well_medicine_used = False
    $ _well_test_done = False
    scene bg castle_exterior
    return

label test_well_with_medicine:
    call test_well_setup
    $ add_item("shadowleaf_antidote")
    call _random_event_handler(_random_events["exp_poisoned_well"])
    $ _well_test_done = True
    pause
    return

label test_well_wrong_medicine:
    call test_well_setup
    call _random_event_handler(_random_events["exp_poisoned_well"])
    $ _well_test_done = True
    pause
    return
