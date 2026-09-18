testsuite test_testament_continuity:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase prior_confession:
        run Start("test_testament_confessed")
        advance until eval (testament_original_obtained) timeout 20.0
        assert eval (royal_private_seal_obtained and testament_from_bishop_hand and matthias_has_testament_known)
        assert eval (rel_bishop == 30)

    testcase prior_formal_confession:
        run Start("test_testament_formal")
        advance until eval (testament_original_obtained) timeout 20.0
        assert eval (royal_private_seal_obtained and testament_from_bishop_hand and rel_bishop == 30)

    testcase already_held:
        run Start("test_testament_held")
        advance until screen "choice" timeout 20.0
        assert eval (testament_original_obtained and rel_bishop == 30 and not testament_from_bishop_hand)
        assert eval (not any("威逼" in item.caption or "利诱" in item.caption for item in renpy.get_screen("choice").scope["items"]))

    testcase no_confession:
        run Start("test_testament_unconfessed")
        advance until screen "choice" timeout 20.0
        assert eval (not testament_original_obtained and not royal_private_seal_obtained)
        assert "利诱——'帮助我，我可以保护教会'"

    testcase inform_prince:
        run Start("test_testament_prince")
        advance until screen "choice" timeout 25.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        pause 0.6
        $ test_estate_capture("prince-held-testament-choice")
        click "告诉他：遗诏原件已经在我手里"
        advance until screen "choice" timeout 15.0
        assert eval (prince_testament_informed and testament_original_obtained and royal_private_seal_obtained)
        assert "我拥你登基的承诺不变"

label test_testament_setup:
    $ _new_run_bootstrap_done = True
    $ testament_original_obtained = False
    $ royal_private_seal_obtained = False
    $ testament_from_bishop_hand = False
    $ bishop_confession_done = False
    $ bishop_doubt_done = False
    $ ch3_prepared_first = False
    $ rel_bishop = 30
    $ power = 50
    return

label test_testament_confessed:
    call test_testament_setup
    $ bishop_confession_done = True
    jump ch3_confront_bishop_early

label test_testament_formal:
    call test_testament_setup
    $ bishop_doubt_done = True
    jump ch3_confront_bishop_early

label test_testament_unconfessed:
    call test_testament_setup
    jump ch3_confront_bishop_early

label test_testament_held:
    call test_testament_setup
    $ testament_original_obtained = True
    jump ch3_confront_bishop_early

label test_testament_prince:
    call test_testament_setup
    $ testament_original_obtained = True
    $ royal_private_seal_obtained = True
    $ prince_testament_informed = False
    jump ch4_prince_farewell
