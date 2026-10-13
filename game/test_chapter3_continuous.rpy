## One continuous chapter route; the driver only activates rendered controls.
testsuite test_chapter3_continuous:
    before testcase:
        $ _test.chapter3_guide_seen = persistent.inventory_guide_seen
        $ _test.privacy = persistent.privacy_agreed
        $ _test.chapter3_difficulty = persistent.difficulty
        $ persistent.difficulty = "hard"
        $ persistent.privacy_agreed = True
        $ config.interact_callbacks.append(test_chapter3_ensure_driver)
    after testcase:
        $ config.interact_callbacks.remove(test_chapter3_ensure_driver)
        run Hide("test_chapter3_driver")
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ persistent.difficulty = _test.chapter3_difficulty
        $ persistent.inventory_guide_seen = _test.chapter3_guide_seen
        $ renpy.save_persistent()

    testcase chapter_route:
        run Start("test_chapter3_continuous_fixture")
        run Show("test_chapter3_driver")
        pause until eval (story_chapter_num == 4) timeout 300.0
        run Hide("test_chapter3_driver")
        assert eval (ch3_exp_investigation_completed and ch3_herbalist_met)
        assert eval (sum("请薇拉制作解药" in caption for name, caption in _ch3_actions) == 1)
        $ print("CH3_COMBAT_STATE", combat_active, combat_visual_scene, ch3_field_combat_outcome, flush=True)
        assert eval (not combat_active and combat_visual_scene is None)
        assert eval (equipped_weapon == "iron_sword" and equipped_armor == "leather_armor")
        assert eval (any("亲自去失踪地点调查" in caption for name, caption in _ch3_actions))
        assert eval (any(name == "item_preparation_screen" for name, caption in _ch3_actions))
        assert eval (any(name == "chapter_summary" for name, caption in _ch3_actions))
        assert eval (dark_lily_field_intel or ch3_field_combat_outcome in ("victory", "retreat", "defeat"))
        $ print("CHAPTER3_END_STATS", {s: getattr(store, s) for s in ("power", "intrigue", "faith", "loyalty", "wealth", "reputation")}, flush=True)
        $ print("CHAPTER3_RESULT", ch3_field_combat_outcome, dark_lily_field_intel, get_item_qty("smoke_bomb"), flush=True)

screen test_chapter3_driver():
    zorder 10000
    timer 0.03 repeat True action Function(test_chapter3_step, _update_screens=False)

init python:
    def test_chapter3_ensure_driver():
        if not renpy.get_screen("test_chapter3_driver"):
            renpy.show_screen("test_chapter3_driver")

    def test_chapter3_step():
        if renpy.get_screen("story_recap"):
            renpy.queue_event("K_RETURN")
            return
        screens = ("inventory_guide", "random_event_screen", "random_event_result_screen", "vera_medicine_screen", "injury_screen", "crisis_event",
                   "choice", "estate_choice", "item_preparation_screen",
                   "combat_preview", "combat_screen", "combat_retreat", "combat_victory",
                   "combat_defeat", "chapter_summary", "story_recap", "rel_chapter_effect_summary")
        preferred = ("知道了", "离开药桌", "请薇拉重新配药", "亲自去失踪地点调查", "整备完毕，继续", "迎接挑战", "迎战", "撤退",
                     "压住伤口，回堡处理", "继续", "暂不")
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
            store._ch3_actions.append((name, caption))
            print("CHAPTER3_CLICK", name, caption, flush=True)
            renpy.display.screen.push_current_screen(screen)
            try:
                result = renpy.run(chosen[1])
            finally:
                renpy.display.screen.pop_current_screen()
            if result is not None:
                renpy.end_interaction(result)
            return
        if getattr(store, "_dismiss_pause", True):
            renpy.queue_event("dismiss")

label test_chapter3_continuous_fixture:
    call test_journey_setup
    $ _ch3_actions = []
    $ story_chapter_num = 2
    $ ch2_ambush_outcome = "retreat"
    $ ch2_ambush_ready = True
    $ ch2_ambush_face_wounded = False
    $ assassination_survived = True
    $ intrigue = 0
    $ power = 60
    $ faith = 50
    $ loyalty = 60
    $ reputation = 60
    $ courage = 100
    $ random_event_cooldown = 2
    jump chapter3_start
