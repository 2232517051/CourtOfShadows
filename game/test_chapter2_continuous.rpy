testsuite test_chapter2_continuous:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
        $ config.interact_callbacks.append(test_chapter2_ensure_driver)
    after testcase:
        $ config.interact_callbacks.remove(test_chapter2_ensure_driver)
        run Hide("test_chapter2_driver")
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase chapter_route:
        run Start("test_chapter2_continuous_fixture")
        run Show("test_chapter2_driver")
        pause until eval (story_chapter_num == 3) timeout 150.0
        run Hide("test_chapter2_driver")
        assert eval (ch2_journey_done and ch2_journey_arrived and assassination_survived)
        assert eval (ch2_ambush_outcome == "retreat" and not combat_active)
        assert eval (equipped_weapon == "iron_sword" and equipped_armor == "leather_armor")
        assert eval (ch2_journey_outcome == "smoke" and get_item_qty("smoke_bomb") == 0)
        assert eval (sum(name == "item_preparation_screen" for name, caption in _ch2_actions) == 2)
        assert eval (any("支持男爵，反对新税法" in caption for name, caption in _ch2_actions) and any(name == "chapter_summary" for name, caption in _ch2_actions))
        $ print("CHAPTER2_ACTIONS", _ch2_actions)

screen test_chapter2_driver():
    zorder 10000
    timer 0.03 repeat True action Function(test_chapter2_step, _update_screens=False)

init python:
    def test_chapter2_ensure_driver():
        # Random events use call_in_new_context, which clears the screen layer.
        # Reinstall only this test's input driver, never bypass the event itself.
        if not renpy.get_screen("test_chapter2_driver"):
            renpy.show_screen("test_chapter2_driver")

    def test_chapter2_buttons(displayable):
        result = []
        if isinstance(displayable, renpy.display.behavior.Button):
            action = displayable.clicked
            if action is not None and renpy.is_sensitive(action):
                result.append((displayable, action))
        for child in displayable.visit():
            result.extend(test_chapter2_buttons(child))
        return result

    def test_chapter2_text(displayable):
        if isinstance(displayable, renpy.text.text.Text):
            return " ".join(str(t) for t in displayable.text)
        return " ".join(test_chapter2_text(c) for c in displayable.visit())

    def test_chapter2_step():
        # Exercise rendered controls; never substitute call_screen or jump past story.
        screens = ("random_event_screen", "random_event_result_screen", "choice", "estate_choice", "item_preparation_screen", "journey_choices",
                   "combat_preview", "combat_screen", "combat_retreat", "combat_victory",
                   "combat_defeat", "chapter_summary", "story_recap", "rel_chapter_effect_summary")
        preferred = ("用烟雾掩护", "立刻下令警戒", "整备完毕，继续", "寻找绕行", "迎战", "撤退", "继续", "暂不")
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
            store._ch2_actions.append((name, caption))
            print("CHAPTER2_CLICK", name, caption, flush=True)
            renpy.display.screen.push_current_screen(screen)
            try:
                result = renpy.run(chosen[1])
            finally:
                renpy.display.screen.pop_current_screen()
            if result is not None:
                renpy.end_interaction(result)
            return
        renpy.queue_event("dismiss")

label test_chapter2_continuous_fixture:
    call test_journey_setup
    $ _ch2_actions = []
    $ first_decree = "民生"
    $ southern_outcome = "delegated"
    $ story_chapter_num = 1
    $ intrigue = 60
    $ power = 60
    $ faith = 50
    $ loyalty = 60
    $ reputation = 60
    $ random_event_cooldown = 2
    jump chapter2_start
