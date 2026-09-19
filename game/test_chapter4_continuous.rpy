## A capital visit and rescue carried through to the next chapter.
testsuite test_chapter4_continuous:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run Hide("test_chapter4_driver")
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase rescue_route:
        run Start("test_chapter4_continuous_fixture")
        run Show("test_chapter4_driver")
        pause until eval (story_chapter_num == 5) timeout 300.0
        run Hide("test_chapter4_driver")
        assert eval (prince_ally and not prince_betrayed)
        assert eval (ch4_rescue_combat_outcome == "retreat" and not ch4_rescue_partial)
        assert eval (not combat_active and combat_visual_scene is None and not ch4_rescue_bleeding)
        assert eval (equipped_weapon == "iron_sword" and equipped_armor == "leather_armor")
        assert eval (any(name == "item_preparation_screen" for name, caption in _ch4_actions))
        assert eval (any(name == "chapter_summary" for name, caption in _ch4_actions))
        $ print("CHAPTER4_RESULT", ch4_rescue_combat_outcome, prince_pact_status, get_item_qty("smoke_bomb"), flush=True)

screen test_chapter4_driver():
    zorder 10000
    timer 0.03 repeat True action Function(test_chapter4_step, _update_screens=False)

init python:
    def test_chapter4_step():
        screens = ("random_event_screen", "random_event_result_screen", "injury_screen", "crisis_event",
                   "choice", "estate_choice", "item_preparation_screen",
                   "combat_preview", "combat_screen", "combat_retreat", "combat_victory",
                   "combat_defeat", "chapter_summary", "story_recap", "rel_chapter_effect_summary")
        preferred = ("与王子结盟", "冒险营救王子", "直接迷香放倒", "硬闯——直接杀出去",
                     "整备完毕，继续", "迎接挑战", "迎战", "撤退", "先压住伤口，找人处理", "继续", "暂不")
        for name in screens:
            screen = renpy.get_screen(name)
            if screen is None:
                continue
            if name in ("choice", "estate_choice") and not screen.scope.get("choice_ready", False):
                return
            buttons = test_chapter2_buttons(screen)
            if not buttons:
                continue
            chosen = buttons[0]
            for wanted in preferred:
                matches = [pair for pair in buttons if wanted in test_chapter2_text(pair[0])]
                if matches:
                    chosen = matches[0]
                    break
            caption = test_chapter2_text(chosen[0])
            store._ch4_actions.append((name, caption))
            print("CHAPTER4_CLICK", name, caption, flush=True)
            result = renpy.run(chosen[1])
            if result is not None:
                renpy.end_interaction(result)
            return
        renpy.queue_event("dismiss")

label test_chapter4_continuous_fixture:
    call test_journey_setup
    $ _ch4_actions = []
    $ story_chapter_num = 3
    $ dark_lily_joined = True
    $ elena_spy_known = True
    $ intrigue = 85
    $ power = 85
    $ wealth = 60
    $ faith = 60
    $ loyalty = 70
    $ reputation = 70
    $ courage = 100
    $ random_event_cooldown = 2
    jump chapter4_start
