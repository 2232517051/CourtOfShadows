testsuite test_bandit_campaign:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase report_once_no_second_cost:
        run Start("test_campaign_report")
        advance until eval (_campaign_test_done) timeout 10.0
        assert eval (ch1_mercenary_reported and wealth == 50 and ch1_exp_bandit_plan == "mercenary")

    testcase other_plans_not_resolved:
        run Start("test_campaign_other_plans")
        advance until eval (_campaign_test_done) timeout 10.0
        assert eval (not ch1_mercenary_reported and wealth == 50)

    testcase military_weapon_to_journey:
        run Start("test_campaign_military")
        advance until screen "campaign_equipment_choice" timeout 15.0
        assert eval (ch1_bandit_reported_plan == "military")
        pause 0.5
        $ test_estate_capture("campaign-equipment-choice")
        click "领用铁锤"
        advance until screen "item_preparation_screen" timeout 15.0
        click "检查背包与装备"
        click "铁锤"
        click id "inventory_equip"
        assert eval (equipped_weapon == "iron_mace" and ch1_bandit_equipment_choice == "iron_mace")
        run Hide("inventory_screen")
        click "整备完毕，继续"
        advance until screen "journey_choices" timeout 15.0
        click "亲自迎战头目，卫队守住两翼"
        advance until screen "combat_preview" timeout 5.0
        click "迎战"
        pause until screen "combat_turn_wait" timeout 5.0
        assert eval (battle_actor_image().endswith("leather-ironhammer.png") and combat_player_armor_break == 15)

    testcase negotiated_full_bag:
        run Start("test_campaign_negotiate")
        advance until screen "campaign_equipment_choice" timeout 15.0
        click "领用猎矛"
        advance until screen "item_preparation_screen" timeout 15.0
        assert eval (ch1_bandit_reported_plan == "negotiate" and not has_item("hunting_spear") and "blackwolf_armory" in story_delivery_pending)
        run Function(open_story_delivery, "blackwolf_armory")
        pause until screen "event_item_delivery_problem" timeout 5.0
        $ remove_item(inventory_items[0][0])
        click "重新交接"
        assert eval (get_item_qty("hunting_spear") == 1)
        run Jump("test_campaign_repeat")
        advance until eval (_campaign_test_done) timeout 10.0
        assert eval (get_item_qty("hunting_spear") == 1 and ch1_bandit_equipment_choice == "hunting_spear")

    testcase ambush_leave_for_guards:
        run Start("test_campaign_ambush")
        advance until screen "campaign_equipment_choice" timeout 15.0
        click "留给卫队"
        advance until screen "item_preparation_screen" timeout 15.0
        assert eval (ch1_bandit_reported_plan == "ambush" and ch1_bandit_equipment_choice == "garrison" and not has_item("iron_mace") and not has_item("hunting_spear"))

    testcase no_campaign_no_armory:
        run Start("test_campaign_unavailable")
        advance until eval (_campaign_test_done) timeout 10.0
        assert eval (ch1_bandit_reported_plan == "" and ch1_bandit_equipment_choice is None and not story_delivery_sources)

label test_campaign_report:
    $ _new_run_bootstrap_done = True
    $ _campaign_test_done = False
    $ wealth = 50
    $ ch1_exp_bandit_plan = "mercenary"
    $ ch1_mercenary_reported = False
    scene bg study
    call ch1_mercenary_campaign_report
    call ch1_mercenary_campaign_report
    $ _campaign_test_done = True
    pause
    return

label test_campaign_other_plans:
    $ _new_run_bootstrap_done = True
    $ _campaign_test_done = False
    $ wealth = 50
    $ ch1_mercenary_reported = False
    $ ch1_exp_bandit_plan = "military"
    call ch1_mercenary_campaign_report
    $ ch1_exp_bandit_plan = "negotiate"
    call ch1_mercenary_campaign_report
    $ ch1_exp_bandit_plan = "ambush"
    call ch1_mercenary_campaign_report
    $ ch1_exp_bandit_plan = ""
    call ch1_mercenary_campaign_report
    $ _campaign_test_done = True
    pause
    return

label test_campaign_setup:
    call test_journey_setup
    $ ch1_bandit_reported_plan = ""
    $ ch1_bandit_equipment_choice = None
    $ ch1_mercenary_reported = False
    $ _campaign_test_done = False
    $ story_delivery_sources = set()
    $ story_delivery_pending = {}
    return

label test_campaign_military:
    call test_campaign_setup
    $ ch1_exp_bandit_plan = "military"
    jump test_campaign_departure

label test_campaign_negotiate:
    call test_campaign_setup
    $ ch1_exp_bandit_plan = "negotiate"
    $ inventory_items = [(iid, 1) for iid, info in items_database.items() if not info.get("quest_item") and iid != "hunting_spear"][:get_max_inventory_slots()]
    jump test_campaign_departure

label test_campaign_ambush:
    call test_campaign_setup
    $ ch1_exp_bandit_plan = "ambush"
    jump test_campaign_departure

label test_campaign_departure:
    call ch1_bandit_campaign_report
    call ch2_journey_preparation
    call ch2_journey_encounter
    return

label test_campaign_repeat:
    call ch1_bandit_campaign_report
    call ch1_campaign_equipment
    $ _campaign_test_done = True
    pause
    return

label test_campaign_unavailable:
    call test_campaign_setup
    $ ch1_exp_bandit_plan = ""
    call ch1_bandit_campaign_report
    call ch1_campaign_equipment
    $ ch1_exp_bandit_plan = "mercenary"
    call ch1_bandit_campaign_report
    call ch1_campaign_equipment
    $ _campaign_test_done = True
    pause
    return
