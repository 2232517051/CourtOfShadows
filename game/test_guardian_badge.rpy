testsuite test_guardian_badge:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu" timeout 5.0
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase accept_equip_battle:
        run Start("test_badge_scene")
        advance until screen "choice" timeout 30.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 5.0
        click "我收下。我会像你一样，守护应该守护的东西。"
        advance until screen "item_preparation_screen" timeout 30.0
        assert eval (aldric_badge_given and get_item_qty("guardian_badge") == 1 and equipped_trinket is None)
        $ _badge_base_defense = calc_player_combat_stats()["defense"]
        click "检查背包与装备"
        click "守护者徽章"
        pause 0.5
        $ test_estate_capture("guardian-badge-inventory")
        click id "inventory_equip"
        assert eval (equipped_trinket == "guardian_badge" and calc_player_combat_stats()["defense"] == _badge_base_defense + 5)
        run Hide("inventory_screen")
        click "整备完毕，继续"
        pause until screen "combat_preview" timeout 5.0
        click "迎战"
        pause until screen "combat_turn_wait" timeout 5.0
        assert eval (battle_visual_enabled() and combat_player_defense == _badge_base_defense + 5 and not unequip_slot("trinket"))
        $ combat_enemy_hp = combat_enemy_max_hp = 500
        click "斩击"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        $ test_estate_capture("guardian-badge-battle")

    testcase hesitant_full_bag:
        run Start("test_badge_full_scene")
        advance until screen "choice" timeout 30.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 5.0
        click "我不确定自己配得上这份传承，但我会努力去配得上。"
        advance until screen "item_preparation_screen" timeout 30.0
        assert eval (aldric_badge_given and not has_item("guardian_badge") and "aldric_guardian_badge" in story_delivery_pending)
        run Function(open_story_delivery, "aldric_guardian_badge")
        pause until screen "event_item_delivery_problem" timeout 5.0
        pause 0.5
        $ test_estate_capture("guardian-badge-pending")
        click "重新交接"
        assert eval (not has_item("guardian_badge"))
        $ remove_item(inventory_items[0][0])
        click "重新交接"
        $ sync_guardian_badge()
        assert eval (get_item_qty("guardian_badge") == 1 and not story_delivery_pending)

    testcase decline:
        run Start("test_badge_scene")
        advance until screen "choice" timeout 30.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 5.0
        click "你留着吧，奥尔德里克。先王把它给了你，它属于你。"
        advance until screen "item_preparation_screen" timeout 30.0
        assert eval (not aldric_badge_given and not has_item("guardian_badge") and not story_delivery_pending and not story_delivery_sources)
        $ _test.badge_rel, _test.badge_rep = rel_aldric, reputation
        pause 0.5
        $ test_estate_capture("guardian-badge-later-offer")
        click id "guardian_badge_request"
        assert eval (aldric_badge_given and get_item_qty("guardian_badge") == 1 and equipped_trinket is None)
        assert eval (renpy.get_widget("item_preparation_screen", "guardian_badge_request") is None)
        $ request_guardian_badge("castle")
        assert eval (get_item_qty("guardian_badge") == 1 and (rel_aldric, reputation) == (_test.badge_rel, _test.badge_rep))

    testcase later_offer_location_and_full_bag:
        run Start("test_badge_later_full") until screen "item_preparation_screen" timeout 5.0
        $ test_badge_location_guards()
        click id "guardian_badge_request"
        assert eval (aldric_badge_given and not has_item("guardian_badge") and "aldric_guardian_badge" in story_delivery_pending)
        click id "preparation_pending_items"
        pause until screen "event_item_delivery_problem" timeout 5.0
        $ remove_item(inventory_items[0][0])
        click "重新交接"
        assert eval (get_item_qty("guardian_badge") == 1 and not story_delivery_pending)

    testcase legacy_save_and_no_respawn:
        run Start("test_badge_legacy") until screen "test_badge_wait" timeout 5.0
        run FileSave("guardian-legacy", confirm=False)
        run Function(test_badge_load)
        pause until eval (has_item("guardian_badge")) timeout 10.0
        $ sync_guardian_badge()
        assert eval (get_item_qty("guardian_badge") == 1)
        $ _test.equipped = equip_item("guardian_badge")
        $ sync_guardian_badge()
        assert eval (_test.equipped and get_item_qty("guardian_badge") == 0 and equipped_trinket == "guardian_badge")
        $ _test.removed = unequip_slot("trinket")
        $ _test.sold = sell_item("guardian_badge")
        $ sync_guardian_badge()
        assert eval (_test.removed and _test.sold == "ok" and not has_item("guardian_badge"))

screen test_badge_wait():
    text "test" align (0.5, 0.5)

init python:
    def test_badge_location_guards():
        for place in ("market", "harrenburg_return", "forest_investigation"):
            assert not can_request_guardian_badge(place)
            request_guardian_badge(place)
            assert not store.aldric_badge_given
        for place in ("castle", "capital_departure", "finale"):
            assert can_request_guardian_badge(place)
        store.combat_active = True
        request_guardian_badge("castle")
        assert not store.aldric_badge_given
        store.combat_active = False
        store.aldric_promise_done = False
        request_guardian_badge("castle")
        assert not store.aldric_badge_given
        store.aldric_promise_done = True

    def test_badge_load():
        if not renpy.session.get("guardian_badge_loaded"):
            renpy.session["guardian_badge_loaded"] = True
            renpy.load("1-guardian-legacy")

label test_badge_setup:
    call test_journey_setup
    $ power = intrigue = faith = reputation = 50
    $ aldric_badge_given = False
    $ aldric_promise_done = False
    $ aldric_personal_done = True
    $ queen_poisoned_king_known = True
    $ story_delivery_sources = set()
    $ story_delivery_pending = {}
    return

label test_badge_scene:
    call test_badge_setup
    jump test_badge_run

label test_badge_full_scene:
    call test_badge_setup
    $ inventory_items = [(iid, 1) for iid, info in items_database.items() if not info.get("quest_item") and iid != "guardian_badge"][:get_max_inventory_slots()]
    jump test_badge_run

label test_badge_run:
    call npc_aldric_promise
    call item_preparation("castle")
    call combat_with_preview("bandit", "road_bandits")
    return

label test_badge_legacy:
    call test_badge_setup
    $ aldric_badge_given = True
    $ renpy.checkpoint()
    call screen test_badge_wait
    return

label test_badge_later_full:
    call test_badge_setup
    $ aldric_promise_done = True
    $ inventory_items = [(iid, 1) for iid, info in items_database.items() if not info.get("quest_item") and iid != "guardian_badge"][:get_max_inventory_slots()]
    call item_preparation("capital_departure")
    return
