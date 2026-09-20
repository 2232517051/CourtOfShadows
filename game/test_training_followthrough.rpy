testsuite test_training_followthrough:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.difficulty = persistent.difficulty
        $ persistent.privacy_agreed = True
        $ persistent.difficulty = "normal"
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ persistent.difficulty = _test.difficulty

    testcase commerce_surrender:
        run Start("test_training_commerce_followthrough")
        advance until screen "combat_preview" timeout 15.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        click "认输"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "“教我练吧。”"
        advance until eval (any("第二天下午，你决定去巡视" in e.what for e in _history_list)) timeout 15.0
        $ test_training_report()
        assert eval (ch1_exp_sparring_result == "retreat" and captain_training_outcome == "retreat")
        assert eval (wealth == 53 and reputation == 36 and power == 41 and test_training_unchanged())
        assert eval (test_training_history_order("你回到书房"))

    testcase strategy_surrender:
        run Start("test_training_strategy_followthrough")
        advance until screen "combat_preview" timeout 15.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        click "认输"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "“教我练吧。”"
        advance until eval (any("第二天下午，你决定去巡视" in e.what for e in _history_list)) timeout 15.0
        $ test_training_report()
        assert eval (ch1_exp_sparring_result == "retreat" and captain_training_outcome == "retreat")
        assert eval (intrigue == 23 and reputation == 36 and power == 41 and test_training_unchanged())
        assert eval (test_training_history_order("走出校场后"))

    testcase theology_surrender:
        run Start("test_training_theology_followthrough")
        advance until screen "combat_preview" timeout 15.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        click "认输"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "“教我练吧。”"
        advance until eval (any("第二天下午，你决定去巡视" in e.what for e in _history_list)) timeout 15.0
        $ test_training_report()
        assert eval (ch1_exp_sparring_result == "retreat" and captain_training_outcome == "retreat")
        assert eval (faith == 23 and loyalty == 52 and power == 41 and test_training_unchanged())
        assert eval (test_training_history_order("明早我还来"))

init python:
    def test_training_history_order(term):
        text = "\n".join(e.what for e in store._history_list)
        leaving = "你把木剑放回架子"
        return text.count(leaving) == 1 and text.index(leaving) < text.index(term) and "三个回合" not in text and "剑术你不行" not in text and "我确实不会打仗" not in text

    def test_training_report():
        import json, os
        with open(os.path.join(os.environ["COS_TEST_SCREENSHOTS"], "followthrough-" + store.prologue_study_focus + ".json"), "w", encoding="utf-8") as f:
            json.dump(dict(power=store.power, reputation=store.reputation, wealth=store.wealth, intrigue=store.intrigue, faith=store.faith, loyalty=store.loyalty, unchanged=test_training_unchanged(), history=[e.what for e in store._history_list]), f, ensure_ascii=False)

label test_training_commerce_followthrough:
    call test_training_setup
    $ prologue_study_focus = "commerce"
    $ _history_list = []
    jump ch1_exp_training_yard

label test_training_strategy_followthrough:
    call test_training_setup
    $ prologue_study_focus = "strategy"
    $ _history_list = []
    jump ch1_exp_training_yard

label test_training_theology_followthrough:
    call test_training_setup
    $ prologue_study_focus = "theology"
    $ _history_list = []
    jump ch1_exp_training_yard
