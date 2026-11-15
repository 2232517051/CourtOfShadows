## Carry a frontline consumable through a full iron-lord route to credits.
testsuite test_chapter5_continuous:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run Hide("test_chapter5_driver")
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase iron_route:
        run Start("test_chapter5_continuous_fixture")
        run Show("test_chapter5_driver")
        pause until eval (renpy.get_screen("credits_roll") is not None) timeout 300.0
        run Hide("test_chapter5_driver")
        assert eval (ending_type == "iron_lord")
        assert eval (postwar_completed and postwar_route == "iron_lord")
        assert eval (ch5_vanguard_outcome == "retreat" and not has_item("smoke_bomb"))
        assert eval (not combat_active and combat_visual_scene is None and not ch5_vanguard_bleeding)
        assert eval (equipped_weapon == "iron_sword" and equipped_armor == "leather_armor")
        assert eval (any(name == "item_preparation_screen" for name, caption in _ch5_actions))
        assert eval (any(name == "battle_items_picker" and "使用" in caption for name, caption in _ch5_actions))
        $ print("CHAPTER5_RESULT", ending_type, iron_battle_outcome, ch5_vanguard_outcome, get_item_qty("smoke_bomb"), flush=True)

screen test_chapter5_driver():
    zorder 10000
    timer 0.03 repeat True action Function(test_chapter5_step, _update_screens=False)

init python:
    def test_chapter5_step():
        screens = ("battle_items_picker", "random_event_screen", "random_event_result_screen", "injury_screen", "crisis_event",
                   "choice", "estate_choice", "item_preparation_screen",
                   "combat_preview", "combat_screen", "combat_retreat", "combat_victory",
                   "combat_defeat", "chapter_summary", "story_recap", "rel_chapter_effect_summary")
        preferred = ("率军迎敌，兑现", "以铁和血终结战争", "亲自率领前锋出击",
                     "整备完毕，继续", "迎接挑战", "迎战", "回后队找医师处理", "继续", "暂不")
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
            wanted_order = preferred
            if name == "battle_items_picker":
                wanted_order = ("使用",) if screen.scope.get("selected_supply") == "smoke_bomb" else ("烟雾弹",)
            elif name == "combat_screen":
                wanted_order = ("物品",) if has_item("smoke_bomb") else ("撤退",)
            for wanted in wanted_order:
                matches = [pair for pair in buttons if wanted in test_chapter2_text(pair[0])]
                if matches:
                    chosen = matches[0]
                    break
            caption = test_chapter2_text(chosen[0])
            store._ch5_actions.append((name, caption))
            print("CHAPTER5_CLICK", name, caption, flush=True)
            # SetScreenVariable resolves its owner at invocation time.
            # Match ScreenDisplayable.event rather than the timer's own screen.
            renpy.display.screen.push_current_screen(screen)
            try:
                result = renpy.run(chosen[1])
            finally:
                renpy.display.screen.pop_current_screen()
            if result is not None:
                renpy.end_interaction(result)
            return
        renpy.queue_event("dismiss")

label test_chapter5_continuous_fixture:
    call test_journey_setup
    $ _ch5_actions = []
    $ story_chapter_num = 4
    $ dark_lily_joined = True
    $ prince_ally = True
    $ prince_pact_status = "sworn"
    $ elena_spy_known = True
    $ intrigue = 85
    $ power = 85
    $ wealth = 60
    $ faith = 60
    $ loyalty = 70
    $ reputation = 70
    $ courage = 100
    $ random_event_cooldown = 2
    jump chapter5_start
