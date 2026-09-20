testsuite test_text_punctuation:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.guide = persistent.inventory_guide_seen
        $ persistent.privacy_agreed = True
        $ persistent.inventory_guide_seen = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ persistent.inventory_guide_seen = _test.guide

    testcase rendered_dialogue_and_ui:
        run Start("test_quotes_fixture") until screen "test_quotes_screen" timeout 5.0
        assert eval (normalize_display_quotes("「背包」 『装备』 ﹁称谓﹂ ﹃引用﹄") == "“背包” ‘装备’ “称谓” ‘引用’")
        pause 0.4
        $ test_estate_capture("ordinary-chinese-quotes")
        click id "quote_button"
        pause until screen "say" timeout 3.0
        pause 0.4
        $ test_estate_capture("ordinary-dialogue-quotes")

screen test_quotes_screen():
    modal True
    frame:
        align (0.5, 0.5)
        padding (40, 30)
        background Solid("#101c25")
        vbox:
            spacing 20
            text "「背包」与『装备』" size 30 color "#ead5ad"
            text "旧记录：﹁查看行装﹂，再选﹃装备﹄。" size 24 color "#dedbd1"
            textbutton "打开「背包」" id "quote_button" action Return()

label test_quotes_fixture:
    $ quick_menu = False
    call screen test_quotes_screen
    "他说：「先检查行装。」"
    return
