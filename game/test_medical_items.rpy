## Actual-engine coverage for provenance, crafting, handoff and recovery.
init python:
    def reset_medical_fixture():
        store._new_run_bootstrap_done = True
        store.combat_active = False
        init_starting_inventory()
        store.medical_item_grants = set()
        store.vera_practice_reserved = False
        store.vera_practice_pending = False
        store.vera_recovery_diagnosed = False
        store.vera_recovery_status = ""
        store.vera_recovery_completed = False
        store.vera_antidote_learned = False
        store.shadowleaf_antidote_learned = False
        store.ch3_herbalist_met = True
        store.ch3_cult_leader_fate = "captured"
        store.governance_health = 50
        store._medical_test_done = False

    def test_medical_transactions():
        reset_medical_fixture()
        store.inventory_items = [(i, 1) for i in items_database if not items_database[i].get("quest_item")][:get_max_inventory_slots()]
        capacity = get_inventory_count()
        assert grant_medical_item("test-elena", "shadowleaf_antidote")
        assert grant_medical_item("test-vera", "lily_antidote")
        assert get_inventory_count() == capacity
        assert not grant_medical_item("test-vera", "lily_antidote")
        assert get_item_qty("lily_antidote") == 1
        assert sell_item("lily_antidote") == "invalid"
        assert sell_item("shadowleaf_antidote") == "invalid"
        assert all(i[0] not in ("lily_antidote", "shadowleaf_antidote", "antidote") for i in get_combat_items())
        store.ch3_antidote_learned = True
        store.shadowleaf_antidote_learned = True
        assert not knows_recipe("antidote")
        store.vera_antidote_learned = True
        assert knows_recipe("antidote")
        # Wrong/unlabelled medicine cannot substitute for Vera's.
        remove_item("lily_antidote")
        store.vera_recovery_diagnosed = True
        assert not arrange_vera_recovery("supplied")
        assert get_item_qty("shadowleaf_antidote") == 1
        assert grant_medical_item("test-vera-2", "lily_antidote")
        assert arrange_vera_recovery("supplied")
        assert not arrange_vera_recovery("supplied")
        assert not store.vera_recovery_completed
        assert complete_vera_recovery() and store.governance_health == 52
        assert not complete_vera_recovery() and store.governance_health == 52
        # Keep a whole material grant pending rather than lose half to a full bag.
        store.inventory_items = [(i, 1) for i in items_database if i not in ("medicinal_herbs", "dark_lily_extract") and not items_database[i].get("quest_item")][:get_max_inventory_slots()]
        assert not reserve_vera_practice_materials() and store.vera_practice_pending
        remove_item(store.inventory_items[0][0])
        remove_item(store.inventory_items[0][0])
        assert claim_vera_practice_materials()
        assert get_item_qty("medicinal_herbs") == 3 and get_item_qty("dark_lily_extract") == 1
        assert not claim_vera_practice_materials() and not reserve_vera_practice_materials()
        reset_medical_fixture()

    def test_medical_load_once():
        if not renpy.session.get("medical_load_once", False):
            renpy.session["medical_load_once"] = True
            renpy.load("1-medical-regression")

    def test_medical_rollback_once():
        if not renpy.session.get("medical_rollback_once", False):
            renpy.session["medical_rollback_once"] = True
            renpy.rollback(force=True)

testsuite test_medical_gameplay:
    before testcase:
        $ _test.timeout = 30.0
        $ _test.medical_privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False) until screen "main_menu" timeout 6.0
        $ persistent.privacy_agreed = _test.medical_privacy

    testcase pharmacy:
        run Start("test_medical_pharmacy_fixture") until screen "vera_medicine_screen" timeout 10.0
        $ test_medical_transactions()
        $ vera_antidote_learned = True
        $ grant_medical_item("screen-elena", "shadowleaf_antidote")
        $ grant_medical_item("screen-vera", "lily_antidote")
        $ reserve_vera_practice_materials()
        run Function(renpy.restart_interaction)
        pause 0.7
        $ test_estate_capture("medical-workbench")
        click "核对随身物品"
        click "暗百合解药"
        pause 0.5
        $ test_estate_capture("medical-inventory")
        click "X"
        click "按薇拉的方子配药"
        pause until screen "crafting_screen" timeout 5.0
        click "暗百合解药"
        pause 0.4
        $ test_estate_capture("medical-recipe")
        $ intrigue = 50
        $ renpy.random.seed(1)
        click "锤 制作"
        pause until screen "crafting_result_screen" timeout 5.0
        assert eval (get_item_qty("lily_antidote") == 2 and get_item_qty("shadowleaf_antidote") == 1 and get_item_qty("medicinal_herbs") == 0)
        click "确定"
        pause until screen "crafting_screen" timeout 5.0
        click "X"
        pause until screen "vera_medicine_screen" timeout 5.0
        click "离开药桌"
        pause until eval (_medical_test_done) timeout 5.0

    testcase prepared:
        run Start("test_medical_prepared_fixture") until screen "say" timeout 10.0
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        $ test_estate_capture("medical-choice-prepared")
        click "交出一瓶暗百合解药，立即救治（消耗一瓶；完成后民生健康 +2）"
        pause until screen "say" timeout 5.0
        assert eval (get_item_qty("lily_antidote") == 0 and vera_recovery_status == "supplied" and not vera_recovery_completed)
        advance until eval (_medical_test_done) timeout 15.0
        assert eval (vera_recovery_completed and governance_health == 52)
        $ _repeat_recovery = complete_vera_recovery()
        assert eval (not _repeat_recovery and governance_health == 52)

    testcase unprepared:
        run Start("test_medical_unprepared_fixture") until screen "say" timeout 10.0
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        assert eval (not has_item("lily_antidote") and has_item("shadowleaf_antidote"))
        $ test_estate_capture("medical-choice-unprepared")
        click "请薇拉重新配药，留人照料（三天；完成后民生健康 +1）"
        advance until eval (_medical_test_done) timeout 15.0
        assert eval (vera_recovery_status == "commissioned" and governance_health == 51 and get_item_qty("shadowleaf_antidote") == 1)

    testcase rollback:
        run Start("test_medical_prepared_fixture") until screen "say" timeout 10.0
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "交出一瓶暗百合解药，立即救治（消耗一瓶；完成后民生健康 +2）"
        pause until screen "say" timeout 5.0
        assert eval (get_item_qty("lily_antidote") == 0)
        run Function(test_medical_rollback_once)
        pause until screen "choice" timeout 5.0
        assert eval (get_item_qty("lily_antidote") == 1 and vera_recovery_status == "" and governance_health == 50)

    testcase save_load:
        run Start("test_medical_prepared_fixture") until screen "say" timeout 10.0
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "交出一瓶暗百合解药，立即救治（消耗一瓶；完成后民生健康 +2）"
        advance until eval (_medical_test_done) timeout 15.0
        run FileSave("medical-regression", confirm=False)
        pause 0.3
        $ vera_recovery_status = ""
        $ vera_recovery_completed = False
        $ inventory_items = []
        run Function(test_medical_load_once)
        pause until eval (vera_recovery_completed and vera_recovery_status == "supplied") timeout 10.0
        assert eval (not has_item("lily_antidote") and governance_health == 52 and not complete_vera_recovery())

    testcase vera_lesson_source:
        run Start("test_vera_source_fixture") until screen "say" timeout 10.0
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "请教更多关于毒药的知识"
        advance until screen "vera_medicine_screen" timeout 15.0
        assert eval (vera_antidote_learned and get_item_qty("lily_antidote") == 1 and get_item_qty("shadowleaf_antidote") == 0)
        assert eval (get_item_qty("medicinal_herbs") == 3 and get_item_qty("dark_lily_extract") == 1)

    testcase elena_source:
        run Start("test_elena_source_fixture") until screen "say" timeout 10.0
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "留着自用——关键时刻能救命"
        advance until eval (getattr(store, "_medical_test_done", False)) timeout 15.0
        assert eval (shadowleaf_antidote_learned and not vera_antidote_learned)
        assert eval (get_item_qty("shadowleaf_antidote") == 1 and get_item_qty("lily_antidote") == 0 and not knows_recipe("antidote"))

    testcase legacy_fields:
        run Start("test_medical_legacy_fixture") until screen "say" timeout 10.0
        run FileSave("medical-legacy", confirm=False)
        pause 0.3
        $ inventory_items = []
        run Function(test_medical_legacy_load_once)
        pause until eval (get_item_qty("antidote") == 2 and hasattr(store, "vera_antidote_learned")) timeout 10.0
        pause 0.3
        assert eval (not vera_antidote_learned and not shadowleaf_antidote_learned and not vera_recovery_completed)
        assert eval (get_item_qty("lily_antidote") == 0 and get_item_qty("shadowleaf_antidote") == 0 and not knows_recipe("antidote"))

    testcase unavailable_routes:
        run Start("test_medical_other_routes_fixture") until eval (getattr(store, "_medical_test_done", False)) timeout 10.0
        assert eval (not vera_recovery_diagnosed and not vera_recovery_completed and governance_health == 50)

label test_medical_pharmacy_fixture:
    $ reset_medical_fixture()
    scene bg healer_house
    call vera_medicine_workbench from _call_test_medical_workbench
    $ _medical_test_done = True
    pause
    return

label test_medical_prepared_fixture:
    $ reset_medical_fixture()
    $ vera_antidote_learned = True
    $ grant_medical_item("test-prepared", "lily_antidote")
    call vera_captive_recovery from _call_test_medical_prepared
    $ _medical_test_done = True
    pause
    return

label test_medical_unprepared_fixture:
    $ reset_medical_fixture()
    $ grant_medical_item("test-wrong-medicine", "shadowleaf_antidote")
    call vera_captive_recovery from _call_test_medical_unprepared
    $ _medical_test_done = True
    pause
    return

label test_medical_other_routes_fixture:
    $ reset_medical_fixture()
    $ ch3_cult_leader_fate = "arrested"
    call vera_captive_recovery from _call_test_medical_arrested
    $ ch3_cult_leader_fate = "negotiated"
    call vera_captive_recovery from _call_test_medical_negotiated
    $ ch3_cult_leader_fate = "replaced"
    call vera_captive_recovery from _call_test_medical_replaced
    $ ch3_cult_leader_fate = "captured"
    $ ch3_herbalist_met = False
    call vera_captive_recovery from _call_test_medical_unmet
    $ _medical_test_done = True
    pause
    return

init python:
    def test_medical_legacy_load_once():
        if not renpy.session.get("medical_legacy_load_once", False):
            renpy.session["medical_legacy_load_once"] = True
            renpy.load("1-medical-legacy")

label test_vera_source_fixture:
    $ reset_medical_fixture()
    $ ch3_herbalist_met = False
    $ ch3_black_liquid_sampled = True
    $ ch3_herbalist_lead_known = True
    $ intrigue = 50
    call ch3_exp_herbalist from _call_test_vera_source
    return

label test_elena_source_fixture:
    $ reset_medical_fixture()
    call ch3_deep_cure from _call_test_elena_source
    $ _medical_test_done = True
    pause
    return

label test_medical_legacy_fixture:
    $ reset_medical_fixture()
    $ inventory_items = [("antidote", 2)]
    $ ch3_antidote_learned = True
    python:
        if not renpy.session.get("medical_legacy_stripped", False):
            renpy.session["medical_legacy_stripped"] = True
            for field in ("vera_antidote_learned", "shadowleaf_antidote_learned", "medical_item_grants", "vera_practice_reserved", "vera_practice_pending", "vera_recovery_diagnosed", "vera_recovery_status", "vera_recovery_completed"):
                delattr(store, field)
    "旧字段存档回读测试。"
    return
