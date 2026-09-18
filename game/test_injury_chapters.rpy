testsuite test_injury_chapters:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase entry_2:
        run Start("test_injury_entry_2")
        advance until eval (combat_injury_chapter == 2) timeout 10.0
        assert eval (story_chapter_num == 2 and injury_head == 0 and injury_body == 0 and injury_limb == 0)

    testcase entry_3:
        run Start("test_injury_entry_3")
        advance until eval (combat_injury_chapter == 3) timeout 10.0
        assert eval (story_chapter_num == 3 and injury_head == 0 and injury_body == 0 and injury_limb == 0)

    testcase entry_4:
        run Start("test_injury_entry_4")
        advance until eval (combat_injury_chapter == 4) timeout 10.0
        assert eval (story_chapter_num == 4 and injury_head == 0 and injury_body == 0 and injury_limb == 0)

    testcase entry_5:
        run Start("test_injury_entry_5")
        advance until eval (combat_injury_chapter == 5) timeout 10.0
        assert eval (story_chapter_num == 5 and injury_head == 0 and injury_body == 0 and injury_limb == 0)

    testcase same_chapter_reentry:
        run Start("test_injury_same_chapter")
        advance until eval (story_chapter_num == 4) timeout 10.0
        advance until screen "chapter_title" timeout 10.0
        assert eval (combat_injury_chapter == 4 and injury_head == 1 and injury_body == 1 and injury_limb == 1)

    testcase legacy_midchapter_construction:
        run Start("test_injury_legacy_construction")
        advance until eval (_injury_construction_done) timeout 10.0
        assert eval (injury_head == 1 and injury_body == 1 and injury_limb == 1 and combat_injury_chapter == 3)

    testcase construction_keeps_new_wounds:
        run Start("test_injury_construction")
        advance until eval (_injury_construction_done) timeout 10.0
        assert eval (injury_head == 1 and injury_body == 1 and injury_limb == 1)
        assert eval (calc_player_combat_stats() == _injury_stats_before and combat_injury_chapter == 4)
        $ advance_combat_injuries(5)
        assert eval (injury_head == 0 and injury_body == 0 and injury_limb == 0)
        assert eval (calc_player_combat_stats()["attack"] > _injury_stats_before["attack"] and calc_player_combat_stats()["dodge"] > _injury_stats_before["dodge"])

label test_injury_chapter_setup:
    $ _new_run_bootstrap_done = True
    $ injury_head = injury_body = injury_limb = 1
    return

label test_injury_entry_2:
    call test_injury_chapter_setup
    $ combat_injury_chapter = 1
    jump chapter2_start

label test_injury_entry_3:
    call test_injury_chapter_setup
    $ combat_injury_chapter = 2
    jump chapter3_start

label test_injury_entry_4:
    call test_injury_chapter_setup
    $ combat_injury_chapter = 3
    jump chapter4_start

label test_injury_entry_5:
    call test_injury_chapter_setup
    $ combat_injury_chapter = 4
    jump chapter5_start

label test_injury_same_chapter:
    call test_injury_chapter_setup
    $ combat_injury_chapter = 4
    jump chapter4_start

label test_injury_construction:
    call test_injury_chapter_setup
    $ combat_injury_chapter = 4
    $ story_chapter_num = 4
    $ estate_orders = {}
    $ power = intrigue = reputation = 50
    $ _injury_stats_before = calc_player_combat_stats()
    $ _injury_construction_done = False
    call estate_chapter_completion(4)
    call estate_chapter_completion(4)
    $ _injury_construction_done = True
    pause
    return

label test_injury_legacy_construction:
    call test_injury_chapter_setup
    $ combat_injury_chapter = 3
    $ story_chapter_num = 4
    $ estate_orders = {}
    $ _injury_construction_done = False
    call estate_chapter_completion(4)
    $ _injury_construction_done = True
    pause
    return
