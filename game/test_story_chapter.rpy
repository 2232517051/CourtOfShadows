testsuite test_story_chapter:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase shared_preparation_save:
        run Start("test_chapter_shared_fixture") until screen "item_preparation_screen" timeout 10.0
        assert eval (_get_current_chapter_num() == 3)
        assert eval (_check_event_conditions({"min_chapter": 3, "max_chapter": 3}))
        assert eval (not _check_event_conditions({"min_chapter": 1, "max_chapter": 2}))
        click "制作用品"
        pause until screen "crafting_screen" timeout 5.0
        assert eval (_get_current_chapter_num() == 3)
        run FileSave("chapter-shared", confirm=False)
        $ story_chapter_num = 1
        run Function(test_chapter_load)
        pause until eval (story_chapter_num == 3) timeout 10.0
        assert eval (_get_current_chapter_num() == 3)

    testcase real_chapter_entry:
        run Start("test_chapter_real_fixture")
        advance until eval (story_chapter_num == 3) timeout 10.0
        assert eval (_get_current_chapter_num() == 3)
        run MainMenu(confirm=False)
        run Start("test_chapter_prologue_fixture")
        advance until eval (story_chapter_num == 0) timeout 10.0
        assert eval (_get_current_chapter_num() == 0)

    testcase legacy_inference:
        run Start("test_chapter_legacy_fixture") until screen "item_preparation_screen" timeout 10.0
        assert eval (story_chapter_num is None and _get_current_chapter_num() == 3)
        assert eval (infer_story_chapter("game/chapter5_expansion.rpy") == 5)
        assert eval (infer_story_chapter("game/crafting.rpy", ["_call_ch2_field", "_call_ch4_workbench", "_call_item_supply_craft"]) == 4)
        assert eval (infer_story_chapter("game/inventory.rpy", [], 2) == 2)
        assert eval (infer_story_chapter("game/prologue_deepening.rpy", [], 5) == 0)

    testcase remaining_chapter_entries:
        run Start("test_chapter_one_fixture")
        advance until eval (story_chapter_num == 1) timeout 10.0
        assert eval (_get_current_chapter_num() == 1)
        run MainMenu(confirm=False)
        run Start("test_chapter_two_fixture")
        advance until eval (story_chapter_num == 2) timeout 10.0
        assert eval (_get_current_chapter_num() == 2)
        run MainMenu(confirm=False)
        run Start("test_chapter_four_fixture")
        advance until eval (story_chapter_num == 4) timeout 10.0
        assert eval (_get_current_chapter_num() == 4)
        run MainMenu(confirm=False)
        run Start("test_chapter_five_fixture")
        advance until eval (story_chapter_num == 5) timeout 10.0
        assert eval (_get_current_chapter_num() == 5)

label test_chapter_shared_fixture:
    $ _new_run_bootstrap_done = True
    $ battle_demo_prepare()
    $ story_chapter_num = 3
    scene bg castle_exterior
    call item_preparation("forest_investigation")
    return

label test_chapter_real_fixture:
    $ _new_run_bootstrap_done = True
    jump chapter3_start

label test_chapter_prologue_fixture:
    $ _new_run_bootstrap_done = True
    jump prologue

label test_chapter_one_fixture:
    $ _new_run_bootstrap_done = True
    jump chapter1_start

label test_chapter_two_fixture:
    $ _new_run_bootstrap_done = True
    jump chapter2_start

label test_chapter_four_fixture:
    $ _new_run_bootstrap_done = True
    jump chapter4_start

label test_chapter_five_fixture:
    $ _new_run_bootstrap_done = True
    jump chapter5_start

label test_chapter_legacy_fixture:
    $ _new_run_bootstrap_done = True
    $ battle_demo_prepare()
    $ story_chapter_num = None
    scene bg castle_exterior
    call item_preparation("forest_investigation") from _call_ch3_legacy_shared_test
    return

init python:
    def test_chapter_load():
        if not renpy.session.get("chapter_shared_loaded", False):
            renpy.session["chapter_shared_loaded"] = True
            renpy.load("1-chapter-shared")
