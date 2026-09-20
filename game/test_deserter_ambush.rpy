testsuite test_deserter_ambush:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.difficulty = persistent.difficulty
        $ _test.rng = _combat_random
        $ persistent.privacy_agreed = True
        $ persistent.difficulty = "normal"
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ persistent.difficulty = _test.difficulty
        $ _combat_random = _test.rng

    testcase victory:
        run Start("test_deserter_event") until screen "random_event_screen" timeout 10.0
        click "上前救助“也许真有伤兵”"
        advance until screen "combat_preview" timeout 10.0
        assert eval (battle_visual_enabled("deserter") and battle_enemy_image().endswith("deserter-v1.png"))
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        assert eval (not combat_is_sparring() and not captain_support_present())
        pause 0.6
        $ test_estate_capture("deserter-combat")
        $ _combat_random = __import__("random").Random(1)
        click "突刺"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (combat_enemy_hp < combat_enemy_max_hp and not combat_player_first_strike)
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        click "继续"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (deserter_ambush_outcome == "victory" and power == 23 and wealth == 27 and loyalty == 50)
        assert eval (get_item_qty("dagger") == 1 and "deserter_dagger" in story_delivery_sources)
        run Show("inventory_screen")
        click "匕首"
        click id "inventory_equip"
        assert eval (equipped_weapon == "dagger" and battle_loadout_path(equipped_weapon, equipped_armor).endswith("leather-dagger.png"))
        run Hide("inventory_screen")
        click "继续"
        pause until eval (_deserter_test_done) timeout 5.0
        assert eval (not combat_active and combat_visual_scene is None)

    testcase defeat:
        run Start("test_deserter_event") until screen "random_event_screen" timeout 10.0
        click "上前救助“也许真有伤兵”"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        run Show("_test_finish_battle", outcome="defeat")
        pause until screen "combat_defeat" timeout 5.0
        click "继续"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (deserter_ambush_outcome == "defeat" and power == 18 and loyalty == 47 and wealth == 30)
        assert eval (injury_head + injury_body + injury_limb == 1 and not _re_is_success)
        assert eval (not has_item("dagger") and "deserter_dagger" not in story_delivery_sources)

    testcase smoke_retreat:
        run Start("test_deserter_event") until screen "random_event_screen" timeout 10.0
        click "上前救助“也许真有伤兵”"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (deserter_ambush_outcome == "retreat" and not has_item("smoke_bomb") and power == 20 and wealth == 30 and loyalty == 50)
        assert eval (_re_outcome is _random_events["deserter_ambush"]["choices"][1]["retreat"] and not _re_is_success)
        assert eval (not has_item("dagger") and "deserter_dagger" not in story_delivery_sources)

    testcase full_bag_reward:
        run Start("test_deserter_event") until screen "random_event_screen" timeout 10.0
        $ inventory_items = [(iid, 1) for iid, info in items_database.items() if not info.get("quest_item") and iid != "dagger"][:get_max_inventory_slots()]
        click "上前救助“也许真有伤兵”"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        click "继续"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (not has_item("dagger") and story_delivery_pending["deserter_dagger"]["items"] == {"dagger": 1} and power == 23)
        run Function(open_story_delivery, "deserter_dagger")
        pause until screen "event_item_delivery_problem" timeout 5.0
        pause 0.6
        $ test_estate_capture("deserter-dagger-pending")
        click "重新交接"
        assert eval (not has_item("dagger") and "deserter_dagger" in story_delivery_pending)
        $ remove_item(inventory_items[0][0])
        click "重新交接"
        pause until eval (not renpy.get_screen("event_item_delivery_problem")) timeout 5.0
        assert eval (get_item_qty("dagger") == 1 and "deserter_dagger" not in story_delivery_pending)
        $ deliver_story_items("deserter_dagger", "逃兵被俘后收缴的匕首", {"dagger": 1})
        assert eval (get_item_qty("dagger") == 1)

    testcase wounded_retreat_bandage:
        run Start("test_deserter_event") until screen "random_event_screen" timeout 10.0
        click "上前救助“也许真有伤兵”"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        $ combat_player_bleed_turns = 2
        $ combat_player_bleed_dmg = 3
        $ injury_body = 1
        $ add_item("bandage", 2)
        $ _test.bandages = get_item_qty("bandage")
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        pause until screen "random_event_result_screen" timeout 5.0
        click "继续"
        advance until screen "choice" timeout 5.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 5.0
        pause 0.5
        click "用绷带止血（消耗一卷，不消除重伤）"
        advance until eval (_deserter_test_done) timeout 5.0
        assert eval (combat_player_bleed_turns == 0 and combat_player_bleed_dmg == 0 and injury_body == 1)
        assert eval (get_item_qty("bandage") == _test.bandages - 1 and not has_item("smoke_bomb"))
        assert eval (not bandage_deserter_wound() and get_item_qty("bandage") == _test.bandages - 1)

    testcase unarmed_entry:
        run Start("test_deserter_event") until screen "random_event_screen" timeout 10.0
        $ _test.unequipped = unequip_slot("weapon")
        assert eval (_test.unequipped and equipped_weapon is None and has_item("hunting_spear"))
        click "上前救助“也许真有伤兵”"
        advance until screen "combat_preview" timeout 10.0
        assert eval (any("手里没有兵器" in h.what for h in _history_list))
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        assert eval (battle_actor_image().endswith("leather-unarmed.png") and not combat_player_first_strike)
        pause 0.5
        $ test_estate_capture("deserter-unarmed-entry")

    testcase no_bandage_aftercare:
        run Start("test_deserter_aftercare_no_supplies")
        advance until screen "choice" timeout 5.0
        assert eval (len(renpy.get_screen("choice").scope["items"]) == 1)
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 5.0
        pause 0.5
        click "请随从帮忙处理"
        advance until eval (_deserter_test_done) timeout 5.0
        assert eval (combat_player_bleed_turns == 0 and injury_body == 1 and not has_item("bandage"))

    testcase peaceful_surrender:
        run Start("test_deserter_event") until screen "random_event_screen" timeout 10.0
        $ loyalty = 60
        $ _test.expected_loyalty = loyalty + battle_stat_delta("loyalty", 8)
        click "以仁感化“喊话招降”"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (deserter_ambush_outcome is None and not combat_active and power == 23 and loyalty == _test.expected_loyalty and reputation == 25)

label test_deserter_aftercare_no_supplies:
    call test_journey_setup
    $ inventory_items = []
    $ combat_player_bleed_turns = 2
    $ combat_player_bleed_dmg = 3
    $ injury_body = 1
    $ _deserter_test_done = False
    call deserter_ambush_aftercare
    $ _deserter_test_done = True
    pause
    return

label test_deserter_event:
    call test_journey_setup
    $ add_item("hunting_spear")
    $ equip_item("hunting_spear")
    $ power = 20
    $ loyalty = 50
    $ reputation = 20
    $ intrigue = 30
    $ deserter_ambush_outcome = None
    $ story_delivery_sources = set()
    $ story_delivery_pending = {}
    $ _deserter_test_done = False
    call _random_event_handler(_random_events["deserter_ambush"])
    $ _deserter_test_done = True
    pause
    return
