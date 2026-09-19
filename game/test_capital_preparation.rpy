testsuite test_capital_preparation:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase supplies_to_encounter:
        run Start("test_capital_encounter")
        advance until screen "item_preparation_screen" timeout 15.0
        assert eval (item_preparation_place == "capital_departure" and not has_item("smoke_bomb") and injury_body == 1)
        pause 0.6
        $ test_estate_capture("capital-preparation")
        click "购买与出售"
        pause until screen "shop_screen" timeout 5.0
        $ _test.gold = get_gold()
        scroll pos (0.3, 0.6) amount 4
        click id "item_buy_smoke_bomb"
        assert eval (get_gold() == _test.gold - items_database["smoke_bomb"]["price"] and get_item_qty("smoke_bomb") == 1)
        click "X"
        click "检查背包与装备"
        click "猎矛"
        click id "inventory_equip"
        click "棉甲"
        click id "inventory_equip"
        run Hide("inventory_screen")
        click "整备完毕，继续"
        advance until screen "random_event_screen" timeout 10.0
        assert eval (ch4_departure_prepared and item_preparation_place is None and injury_body == 1)
        click "迎战头目（回合战斗，可使用装备与补给）"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        assert eval (battle_visual_enabled() and equipped_weapon == "hunting_spear" and equipped_armor == "gambeson")
        pause 0.8
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        advance until eval (_capital_test_done) timeout 10.0
        assert eval (not has_item("smoke_bomb") and injury_body == 1 and last_event_result == "路遇山贼 撤退")

    testcase continue_without_purchase:
        run Start("test_capital_repeat")
        advance until screen "item_preparation_screen" timeout 15.0
        $ _test.gold = get_gold()
        click "整备完毕，继续"
        advance until eval (_capital_test_done) timeout 10.0
        assert eval (ch4_departure_prepared and item_preparation_place is None)
        assert eval (get_gold() == _test.gold and not has_item("smoke_bomb") and injury_body == 1)

label test_capital_setup:
    call test_return_setup
    $ story_chapter_num = 4
    $ ch4_departure_prepared = False
    $ _capital_test_done = False
    $ item_preparation_place = None
    return

label test_capital_encounter:
    call test_capital_setup
    call ch4_departure_preparation
    call _random_event_handler(_random_events["road_bandits"])
    $ _capital_test_done = True
    pause
    return

label test_capital_repeat:
    call test_capital_setup
    call ch4_departure_preparation
    call ch4_departure_preparation
    $ _capital_test_done = True
    pause
    return
