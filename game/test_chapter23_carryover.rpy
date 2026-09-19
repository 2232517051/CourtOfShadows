## Follow the real chapter transition without resetting inventory or story state.
testsuite test_chapter23_carryover:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
        $ config.interact_callbacks.append(test_chapter23_ensure_driver)
    after testcase:
        $ config.interact_callbacks.remove(test_chapter23_ensure_driver)
        run Hide("test_chapter23_driver")
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase journey_to_ending:
        run Start("test_chapter23_fixture")
        pause until eval (renpy.get_screen("credits_roll") is not None) timeout 900.0
        run Hide("test_chapter23_driver")
        assert eval (_ch23_boundary is not None)
        assert eval (_ch23_boundary["smoke"] == 0 and get_item_qty("smoke_bomb") == 0)
        assert eval (_ch23_boundary["ambush"] == "retreat" and ch2_ambush_outcome == "retreat")
        assert eval (_ch23_boundary["gear"] == ("iron_sword", "leather_armor"))
        assert eval ((equipped_weapon, equipped_armor) == _ch23_boundary["gear"])
        assert eval (not combat_active and combat_visual_scene is None)
        assert eval (any(name == "chapter_summary" for name, caption in _ch2_actions))
        assert eval (any(name == "chapter_summary" for name, caption in _ch3_actions))
        assert eval (any("亲自去失踪地点调查" in caption for name, caption in _ch3_actions))
        assert eval (any(name == "chapter_summary" for name, caption in _ch4_actions))
        assert eval (any(name == "item_preparation_screen" for name, caption in _ch5_actions))
        assert eval (ending_type is not None)
        $ print("CHAPTER25_CARRYOVER", _ch23_boundary, get_item_qty("smoke_bomb"), ch4_rescue_combat_outcome, ending_type, flush=True)

screen test_chapter23_driver():
    zorder 10000
    timer 0.03 repeat True action Function(test_chapter23_step, _update_screens=False)

init python:
    def test_chapter23_ensure_driver():
        if not renpy.get_screen("test_chapter23_driver"):
            renpy.show_screen("test_chapter23_driver")

    def test_chapter23_step():
        chapter = getattr(store, "story_chapter_num", 0)
        if renpy.get_screen("credits_roll") is not None:
            return
        if chapter >= 5:
            test_chapter5_step()
        elif chapter == 4:
            test_chapter4_step()
        elif chapter == 3:
            if store._ch23_boundary is None:
                store._ch23_boundary = {
                    "smoke": get_item_qty("smoke_bomb"),
                    "gear": (store.equipped_weapon, store.equipped_armor),
                    "ambush": store.ch2_ambush_outcome,
                }
                print("CHAPTER23_BOUNDARY", store._ch23_boundary, flush=True)
            test_chapter3_step()
        else:
            test_chapter2_step()

label test_chapter23_fixture:
    $ _ch3_actions = []
    $ _ch4_actions = []
    $ _ch5_actions = []
    $ _ch23_boundary = None
    jump test_chapter2_continuous_fixture
