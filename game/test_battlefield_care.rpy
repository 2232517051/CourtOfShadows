testsuite test_battlefield_care:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase healthy_romance:
        run Start("test_battlefield_care_healthy")
        advance until eval (_care_test_done) timeout 10.0
        assert eval ("你没受伤？" in _care_text and "皮外伤" not in _care_text and "流血" not in _care_text)
        assert eval (injury_head + injury_body + injury_limb + crisis_injuries == 0)

    testcase healthy_formal:
        run Start("test_battlefield_care_formal")
        advance until eval (_care_test_done) timeout 10.0
        assert eval ("我没受伤。让他先看伤兵。" in _care_text and "握住你的手" not in _care_text and "回握" not in _care_text)

    testcase head_wound:
        run Start("test_battlefield_care_head")
        advance until eval (_care_test_done) timeout 10.0
        assert eval ("头上的伤" in _care_text and "手臂上的伤口" not in _care_text and "皮外伤" not in _care_text)
        assert eval (injury_head == 1 and injury_body == 0 and injury_limb == 0 and get_item_qty("bandage") == _care_bandages)

    testcase torso_wound:
        run Start("test_battlefield_care_body")
        advance until eval (_care_test_done) timeout 10.0
        assert eval ("胸腹一阵疼痛" in _care_text and injury_body == 1 and "头上的伤" not in _care_text)

    testcase limb_wound:
        run Start("test_battlefield_care_limb")
        advance until eval (_care_test_done) timeout 10.0
        assert eval ("受伤的肢体" in _care_text and injury_limb == 1)

    testcase crisis_wound:
        run Start("test_battlefield_care_crisis")
        advance until eval (_care_test_done) timeout 10.0
        assert eval ("尚未痊愈的伤处" in _care_text and "我没受伤" not in _care_text)
        assert eval (crisis_injuries == 2 and injury_head + injury_body + injury_limb == 0)

label test_battlefield_care_setup:
    call test_journey_setup
    $ crisis_injuries = 0
    $ elena_romance = True
    $ _care_test_done = False
    $ _care_history_start = len(_history_list)
    $ _care_bandages = get_item_qty("bandage")
    return

label test_battlefield_care_run:
    call ch5_battlefield_care
    $ _care_text = "\n".join(entry.what for entry in _history_list[_care_history_start:])
    $ _care_test_done = True
    pause
    return

label test_battlefield_care_healthy:
    call test_battlefield_care_setup
    jump test_battlefield_care_run

label test_battlefield_care_formal:
    call test_battlefield_care_setup
    $ elena_romance = False
    jump test_battlefield_care_run

label test_battlefield_care_head:
    call test_battlefield_care_setup
    $ injury_head = 1
    jump test_battlefield_care_run

label test_battlefield_care_body:
    call test_battlefield_care_setup
    $ injury_body = 1
    jump test_battlefield_care_run

label test_battlefield_care_limb:
    call test_battlefield_care_setup
    $ injury_limb = 1
    jump test_battlefield_care_run

label test_battlefield_care_crisis:
    call test_battlefield_care_setup
    $ crisis_injuries = 2
    jump test_battlefield_care_run
