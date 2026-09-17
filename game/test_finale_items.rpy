testsuite test_finale_items:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase actual_finale_inventory:
        run Start("test_borgia_finale_fixture")
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "用毒药清理一切——以母亲的方式收尾"
        advance until eval (borgia_poison_source is not None) timeout 10.0
        assert eval (borgia_poison_source == "inventory" and get_item_qty("twilight_dew") == 1 and not borgia_poison_used)
        assert eval (story_delivery_pending["elena_twilight_dew"]["items"] == {"twilight_dew": 1})
        run FileSave("borgia-reserved", confirm=False)
        $ borgia_poison_source = None
        run Function(test_borgia_load)
        pause until eval (borgia_poison_source == "inventory") timeout 10.0
        assert eval (get_item_qty("twilight_dew") == 1 and reserve_borgia_poison() == "inventory")
        advance until eval (borgia_poison_used) timeout 35.0
        assert eval (get_item_qty("twilight_dew") == 1 and not use_borgia_reserved_poison())

    testcase pending_full_bag:
        run Start("test_borgia_pending_fixture")
        advance until eval (_finale_item_test_done) timeout 10.0
        assert eval (borgia_poison_source == "elena_reserve" and not borgia_poison_used)
        assert eval (get_inventory_count() == get_max_inventory_slots() and not has_item("twilight_dew"))
        assert eval (story_delivery_pending["elena_twilight_dew"]["items"] == {"iron_ore": 1})
        assert eval ("elena_twilight_dew" in story_delivery_sources and reserve_borgia_poison() == "elena_reserve")
        $ _test.qty = get_item_qty("iron_ore")
        $ _test.redelivery = deliver_story_items("elena_twilight_dew", "test", {"twilight_dew": 1})
        assert eval (_test.redelivery == "pending" and story_delivery_pending["elena_twilight_dew"]["items"] == {"iron_ore": 1})
        $ borgia_poison_source = None
        $ story_delivery_pending = {"elena_twilight_dew": {"title": "test", "items": {"twilight_dew": 1}}}
        assert eval (reserve_borgia_poison() == "elena_reserve" and not story_delivery_pending)
        assert eval (deliver_story_items("elena_twilight_dew", "test", {"twilight_dew": 1}) == "received" and not has_item("twilight_dew"))

    testcase legacy_cabinet:
        run Start("test_borgia_legacy_fixture")
        advance until eval (borgia_poison_source is not None) timeout 10.0
        assert eval (borgia_poison_source == "cabinet" and not has_item("twilight_dew") and not borgia_poison_used)
        advance until eval (borgia_poison_used) timeout 35.0
        assert eval (reserve_borgia_poison() == "cabinet" and not has_item("twilight_dew"))

    testcase no_combat_transfer:
        run Start("test_borgia_guard_fixture") until screen "inventory_screen" timeout 10.0
        $ combat_active = True
        assert eval (reserve_borgia_poison() is None and get_item_qty("twilight_dew") == 2)
        assert eval (not use_borgia_reserved_poison() and borgia_poison_source is None)
        $ combat_active = False

label test_borgia_setup:
    $ _new_run_bootstrap_done = True
    $ battle_demo_prepare()
    $ inventory_items = [("twilight_dew", 2)]
    $ story_delivery_sources = set()
    $ story_delivery_pending = {}
    $ borgia_poison_source = None
    $ borgia_poison_used = False
    $ deep_mother_herb = "poison"
    $ poison_evidence = True
    $ intrigue = 80
    $ _finale_item_test_done = False
    return

label test_borgia_finale_fixture:
    call test_borgia_setup
    $ story_delivery_pending = {"elena_twilight_dew": {"title": "test", "items": {"twilight_dew": 1}}}
    jump ch5_final_choice

label test_borgia_pending_fixture:
    call test_borgia_setup
    $ inventory_items = [(iid, 1) for iid, info in items_database.items() if not info.get("quest_item") and iid not in ("twilight_dew", "iron_ore")][:get_max_inventory_slots()]
    $ deliver_story_items("elena_twilight_dew", "艾琳娜配制的暮色之露", {"twilight_dew": 1, "iron_ore": 1})
    call borgia_prepare_poison
    call borgia_prepare_poison
    $ _finale_item_test_done = True
    pause
    return

label test_borgia_legacy_fixture:
    call test_borgia_setup
    $ inventory_items = []
    jump ending_borgia

label test_borgia_guard_fixture:
    call test_borgia_setup
    call screen inventory_screen
    return

init python:
    def test_borgia_load():
        if not renpy.session.get("borgia_loaded", False):
            renpy.session["borgia_loaded"] = True
            renpy.load("1-borgia-reserved")
