init python:
    def test_change_journal_values():
        store.inventory_items = []
        store.change_journal_entries = []
        assert inventory_exchange(give={"bandage": 2}, commit=False)
        assert not change_journal_entries
        assert inventory_exchange(give={"bandage": 2})
        assert change_journal_entries[-1][3:5] == (0, 2)
        n = len(change_journal_entries)
        assert not inventory_exchange(take={"bandage": 3})
        assert inventory_exchange(take={"bandage": 1}, give={"bandage": 1})
        assert len(change_journal_entries) == n
        store.power = 98
        _original_change_stat("power", 10)
        assert change_journal_entries[-1][3:5] == (98, 100)
        n = len(change_journal_entries)
        _original_change_stat("power", 10)
        assert len(change_journal_entries) == n
        store.rel_captain = 99
        _original_change_rel("rel_captain", 5)
        assert change_journal_entries[-1][3:5] == (99, 100)
        store.equipped_weapon = None
        assert add_item("knight_sword")
        assert equip_item("knight_sword")
        assert change_journal_entries[-1][1] == "bag"
        assert change_journal_entries[-1][3:5] == (1, 0)
        before = get_gold()
        modify_gold(-99999)
        assert get_gold() == 0
        assert change_journal_entries[-1][3:5] == (before, 0)
        store.courage = store.max_courage - 1
        change_courage(8)
        assert change_journal_entries[-1][3:5] == (store.max_courage - 1, store.max_courage)
        store.governance_health = 2
        change_health(-10)
        assert change_journal_entries[-1][3:5] == (2, 0)
        store.intrigue = 0
        store.rel_elena = 0
        store.spy_network = False
        store.ch1_exp_study_secret = "read_all"
        assert ch2_can_research_lords()
        store.ch1_exp_study_secret = "sealed"
        assert not ch2_can_research_lords()
        for mode in ("", "gifts", "church", "research", "guard"):
            store.ch2_preparation_strategy = mode
            assert ch2_has_ambush_warning() == (mode == "guard")
        store.ch2_preparation_strategy = ""
        store.intrigue = 45
        assert ch2_has_ambush_warning()

testsuite test_change_journal:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase values_and_screen:
        run Start("test_change_journal_fixture")
        advance until screen "change_journal" timeout 10.0
        assert eval (len(change_journal_entries) >= 6)
        $ _test.entry_count = len(change_journal_entries)
        $ renpy.screenshot(config.basedir + "/outputs/player-feedback-2026-11-10/journal.png")
        run Hide("change_journal")
        run Show("stats_screen")
        pause 0.5
        $ renpy.screenshot(config.basedir + "/outputs/player-feedback-2026-11-10/stats.png")
        click "查看背包"
        pause until screen "inventory_screen" timeout 5.0
        pause 0.5
        $ renpy.screenshot(config.basedir + "/outputs/player-feedback-2026-11-10/inventory.png")
        click "变动记录"
        pause until screen "change_journal" timeout 5.0
        assert eval (len(change_journal_entries) == _test.entry_count)
        run Hide("change_journal")
        run Hide("inventory_screen")
        run FileSave("journal-regression", confirm=False)
        $ change_journal_entries = []
        run Function(test_journal_load_once)
        pause until eval (len(change_journal_entries) == _test.entry_count) timeout 10.0
        assert eval (len(change_journal_entries) == _test.entry_count)

    testcase choice_and_new_game:
        run Start("test_journal_choice_fixture")
        advance until screen "choice" timeout 10.0
        pause 0.8
        click "继续"
        pause until screen "change_journal" timeout 5.0
        assert eval (len(change_journal_entries) == 1 and change_journal_entries[0][1:3] == ("choice", "继续"))
        click "查看收藏"
        pause until screen "collectibles_screen" timeout 5.0
        pause 0.5
        $ renpy.screenshot(config.basedir + "/outputs/player-feedback-2026-11-10/collection.png")
        run MainMenu(confirm=False)
        run Start("test_journal_choice_fixture")
        advance until screen "choice" timeout 10.0
        assert eval (not change_journal_entries)

    testcase guard_warning_route:
        run Start("test_journal_guard_fixture")
        advance until screen "choice" timeout 10.0
        pause 0.8
        click "悄悄让雷恩做准备"
        advance until screen "combat_preview" timeout 20.0
        assert eval (ch2_ambush_ready and ch2_ambush_dead == 0 and not ch2_ambush_captain_wounded)

init python:
    def test_journal_load_once():
        if not renpy.session.get("journal_load_once", False):
            renpy.session["journal_load_once"] = True
            renpy.load("1-journal-regression")

label test_change_journal_fixture:
    $ _new_run_bootstrap_done = True
    $ init_starting_inventory()
    $ test_change_journal_values()
    show screen change_journal
    pause
    return

label test_journal_choice_fixture:
    $ _new_run_bootstrap_done = True
    menu:
        "继续":
            pass
    show screen change_journal
    pause
    return

label test_journal_guard_fixture:
    call test_journey_setup
    $ intrigue = 0
    $ rel_elena = 0
    $ spy_network = False
    $ ch2_preparation_strategy = "guard"
    jump ch2_ambush_warning_gate
