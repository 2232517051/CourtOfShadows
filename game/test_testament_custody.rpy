testsuite test_testament_custody:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase key_save_load:
        run Start("test_custody_key") until screen "test_custody_screen" timeout 10.0
        run FileSave("custody-key", confirm=False)
        run Function(test_custody_load, "custody-key")
        pause 0.8
        pause until eval (renpy.session.get("loaded-custody-key", False)) timeout 10.0
        assert eval (bishop_gave_key and matthias_has_testament_known and not testament_original_obtained and not royal_private_seal_obtained)
        assert eval (not has_item("royal_testament") and not has_item("royal_private_seal"))

    testcase vault_save_load:
        run Start("test_custody_vault") until screen "test_custody_screen" timeout 10.0
        run FileSave("custody-vault", confirm=False)
        run Function(test_custody_load, "custody-vault")
        pause 0.8
        pause until eval (renpy.session.get("loaded-custody-vault", False)) timeout 10.0
        assert eval (testament_original_obtained and royal_private_seal_obtained and matthias_has_testament_known)
        assert eval (get_item_qty("royal_testament") == 1 and get_item_qty("royal_private_seal") == 1)

    testcase scroll_only_save_load:
        run Start("test_custody_scroll") until screen "test_custody_screen" timeout 10.0
        run FileSave("custody-scroll", confirm=False)
        run Function(test_custody_load, "custody-scroll")
        pause 0.8
        pause until eval (renpy.session.get("loaded-custody-scroll", False)) timeout 10.0
        assert eval (testament_original_obtained and testament_from_bishop_hand and not royal_private_seal_obtained)
        assert eval (get_item_qty("royal_testament") == 1 and not has_item("royal_private_seal"))

init python:
    def test_custody_load(slot):
        if not renpy.session.get("loaded-" + slot, False):
            renpy.session["loaded-" + slot] = True
            renpy.load("1-" + slot)

screen test_custody_screen():
    modal True
    text "物证存读档验证" align (0.5, 0.5)

label test_custody_key:
    call test_testament_setup
    $ bishop_gave_key = True
    $ matthias_has_testament_known = False
    $ renpy.checkpoint()
    call screen test_custody_screen
    return

label test_custody_vault:
    call test_testament_setup
    $ bishop_gave_key = False
    $ testament_original_obtained = True
    $ matthias_has_testament_known = False
    $ renpy.checkpoint()
    call screen test_custody_screen
    return

label test_custody_scroll:
    call test_testament_setup
    $ bishop_gave_key = False
    $ testament_original_obtained = True
    $ testament_from_bishop_hand = True
    $ renpy.checkpoint()
    call screen test_custody_screen
    return
