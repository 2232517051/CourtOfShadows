## Binary saves made by the pre-postwar release, loaded by the current engine.
## Runs only with a caller-selected isolated save directory.
init 999 python:
    import os
    if os.environ.get("COS_POSTWAR_TEST_SAVES"):
        config.savedir = os.environ["COS_POSTWAR_TEST_SAVES"]

    def postwar_legacy_jump(fragment):
        nodes = [s for s in renpy.game.script.all_stmts if isinstance(s, renpy.ast.Say) and fragment in s.what]
        assert len(nodes) == 1, (fragment, len(nodes))
        renpy.jump(nodes[0].name)

    def postwar_legacy_load(slot):
        if not renpy.session.get("postwar_legacy_requested"):
            renpy.session["postwar_legacy_requested"] = True
            renpy.load(slot)

    def postwar_legacy_after_load():
        if renpy.session.get("postwar_legacy_requested"):
            renpy.session["postwar_legacy_loaded"] = True

    config.after_load_callbacks.append(postwar_legacy_after_load)

testsuite make_postwar_legacy:
    before testcase:
        if eval (hasattr(store, "postwar_started") or not os.environ.get("COS_POSTWAR_TEST_SAVES")):
            skip
        $ persistent.privacy_agreed = True
        $ preferences.transitions = 0
        assert eval (bool(os.environ.get("COS_POSTWAR_TEST_SAVES")))
        assert eval (not hasattr(store, "postwar_started"))
    after testcase:
        run MainMenu(confirm=False)
    testcase before_iron:
        run Start("test_legacy_before_iron")
        pause until screen "say" timeout 10.0
        pause 0.2
        run FileSave("legacy-before-iron", confirm=False)
        assert eval (renpy.can_load("1-legacy-before-iron"))
    testcase after_iron:
        run Start("test_legacy_after_iron")
        pause until screen "say" timeout 10.0
        pause 0.2
        run FileSave("legacy-after-iron", confirm=False)
        assert eval (renpy.can_load("1-legacy-after-iron"))
    testcase before_vassal:
        run Start("test_legacy_before_vassal")
        pause until screen "say" timeout 10.0
        pause 0.2
        run FileSave("legacy-before-vassal", confirm=False)
        assert eval (renpy.can_load("1-legacy-before-vassal"))

label test_legacy_before_iron:
    $ _new_run_bootstrap_done = True
    $ set_gold(200)
    $ self_rule_declared = True
    $ northern_lords_unified = True
    $ built_granary = True
    $ postwar_legacy_jump("是的。虽然是建立在武力之上的和平")

label test_legacy_after_iron:
    $ _new_run_bootstrap_done = True
    $ set_gold(200)
    $ self_rule_declared = False
    $ postwar_legacy_jump("成为北方最强大的领主。")

label test_legacy_before_vassal:
    $ _new_run_bootstrap_done = True
    $ set_gold(0)
    $ rel_aldric = 0
    $ rel_captain = 0
    $ elena_romance = False
    $ marriage_route = False
    $ postwar_legacy_jump("暗百合在王旗进城前就撤空了据点")

testsuite test_postwar_legacy:
    before testcase:
        if not eval (os.environ.get("COS_POSTWAR_TEST_SAVES")):
            skip
        $ _test.timeout = 30.0
        assert eval (bool(os.environ.get("COS_POSTWAR_TEST_SAVES")))
        $ persistent.privacy_agreed = True
        $ preferences.transitions = 0
        $ renpy.session["postwar_legacy_requested"] = False
        $ renpy.session["postwar_legacy_loaded"] = False
    after testcase:
        run MainMenu(confirm=False)
    testcase before_iron:
        run Function(postwar_legacy_load, "1-legacy-before-iron")
        pause until eval (renpy.session.get("postwar_legacy_loaded", False)) timeout 15.0
        assert eval (not postwar_started and get_gold() == 200)
        advance until screen "choice" timeout 45.0
        assert eval (postwar_started and postwar_route == "iron_lord")
        assert eval (postwar_before["self_rule_declared"] and postwar_before["built_granary"])
        assert eval ("stores" in postwar_options("food") and get_gold() == 200)
    testcase after_iron:
        run Function(postwar_legacy_load, "1-legacy-after-iron")
        pause until eval (renpy.session.get("postwar_legacy_loaded", False)) timeout 15.0
        assert eval (not postwar_started and get_gold() == 200)
        advance
        pause 0.2
        assert eval (not postwar_started and not postwar_completed)
        assert eval (not renpy.get_screen("choice"))
    testcase before_vassal:
        run Function(postwar_legacy_load, "1-legacy-before-vassal")
        pause until eval (renpy.session.get("postwar_legacy_loaded", False)) timeout 15.0
        assert eval (not postwar_started and get_gold() == 0)
        advance until screen "choice" timeout 45.0
        assert eval (postwar_route == "vassal" and postwar_before["rel_aldric"] == 0)
        assert eval ("market" not in postwar_options("food") and get_gold() == 0)
