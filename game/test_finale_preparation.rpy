testsuite test_finale_preparation:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase report_claim_and_equip:
        run Start("test_finale_preparation_full")
        advance until screen "item_preparation_screen" timeout 15.0
        assert eval (renpy.get_screen("item_preparation_screen").scope["place"] == "finale" and current_story_chapter() == 5 and not ch5_personal_prepared)
        assert eval ("estate_medical_kit" in story_delivery_pending)
        pause 0.5
        $ test_estate_capture("finale-preparation-pending")
        click id "preparation_pending_items"
        click "重新交接"
        assert eval (not has_item("bandage") and not has_item("health_potion"))
        click "整理行囊"
        pause until screen "inventory_screen" timeout 5.0
        $ remove_item(inventory_items[-1][0])
        $ remove_item(inventory_items[-1][0])
        run Hide("inventory_screen")
        click id "preparation_pending_items"
        click "重新交接"
        pause until eval (not renpy.get_screen("event_item_delivery_problem")) timeout 5.0
        assert eval (get_item_qty("bandage") == 2 and get_item_qty("health_potion") == 1)
        click "检查背包与装备"
        click "铁剑"
        click id "inventory_equip"
        assert eval (equipped_weapon == "iron_sword")
        run Hide("inventory_screen")
        click "整备完毕，继续"
        pause until eval (_finale_prep_done) timeout 5.0
        assert eval (ch5_personal_prepared and not story_delivery_pending and not combat_active)

    testcase shop_craft_and_no_repeat:
        run Start("test_finale_preparation_empty")
        advance until screen "item_preparation_screen" timeout 15.0
        click "购买与出售"
        pause until screen "shop_screen" timeout 5.0
        $ _test.gold = get_gold()
        click id "item_buy_iron_sword"
        assert eval (get_item_qty("iron_sword") == 1 and get_gold() == _test.gold - items_database["iron_sword"]["price"])
        click "X"
        click "制作用品"
        pause until screen "crafting_screen" timeout 5.0
        assert eval (current_story_chapter() == 5)
        click "X"
        pause until screen "item_preparation_screen" timeout 5.0
        click "整备完毕，继续"
        pause until eval (_finale_prep_done) timeout 5.0
        assert eval (ch5_personal_prepared and _finale_prep_repeat_done)

label test_finale_preparation_setup:
    call test_estate_kit_setup
    $ story_chapter_num = 5
    $ ch5_personal_prepared = False
    $ _finale_prep_done = False
    $ _finale_prep_repeat_done = False
    return

label test_finale_preparation_full:
    call test_finale_preparation_setup
    $ inventory_items = [("iron_sword", 1)] + [(iid, 1) for iid, info in items_database.items() if not info.get("quest_item") and iid not in ("health_potion", "bandage", "iron_sword")][:get_max_inventory_slots() - 1]
    $ equipped_weapon = None
    call estate_finale_report
    call ch5_personal_preparation
    $ _finale_prep_done = True
    pause
    return

label test_finale_preparation_empty:
    call test_finale_preparation_setup
    $ built_clinic = False
    $ estate_preparation = "skip"
    call estate_finale_report
    call ch5_personal_preparation
    call ch5_personal_preparation
    $ _finale_prep_repeat_done = True
    $ _finale_prep_done = True
    pause
    return
