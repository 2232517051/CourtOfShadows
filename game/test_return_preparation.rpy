testsuite test_return_preparation:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase supplies_reach_ambush:
        run Start("test_return_to_ambush")
        advance until screen "item_preparation_screen" timeout 15.0
        assert eval (renpy.get_screen("item_preparation_screen").scope["place"] == "harrenburg_return")
        assert eval (get_item_qty("bandage") == 1 and not has_item("smoke_bomb") and injury_body == 1)
        pause 0.5
        $ test_estate_capture("return-preparation")
        click "购买与出售"
        pause until screen "shop_screen" timeout 5.0
        $ _test.gold = get_gold()
        scroll pos (0.3, 0.6) amount 4
        click id "item_buy_smoke_bomb"
        assert eval (get_gold() == _test.gold - items_database["smoke_bomb"]["price"] and get_item_qty("smoke_bomb") == 1)
        click "X"
        pause until screen "item_preparation_screen" timeout 5.0
        click "检查背包与装备"
        click "猎矛"
        click id "inventory_equip"
        click "棉甲"
        click id "inventory_equip"
        run Hide("inventory_screen")
        click "整备完毕，继续"
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "立刻下令警戒"
        advance until screen "combat_preview" timeout 15.0
        assert eval (ch2_return_prepared and injury_body == 1 and equipped_weapon == "hunting_spear" and equipped_armor == "gambeson")
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        assert eval (battle_visual_enabled() and combat_visual_scene == "return_ambush" and combat_player_defense == calc_player_combat_stats()["defense"])
        pause 0.5
        $ test_estate_capture("return-prepared-ambush")
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 5.0
        assert eval (not has_item("smoke_bomb") and get_item_qty("bandage") == 1 and injury_body == 1)

    testcase preparation_does_not_reset_items:
        run Start("test_return_repeat")
        advance until screen "item_preparation_screen" timeout 15.0
        click "整备完毕，继续"
        advance until eval (_return_test_done) timeout 10.0
        assert eval (ch2_return_prepared and get_item_qty("bandage") == 1 and not has_item("smoke_bomb"))
        assert eval (injury_body == 1 and equipped_weapon == "iron_sword" and equipped_armor == "leather_armor")

label test_return_setup:
    call test_journey_setup
    $ ch2_return_prepared = False
    $ player_scarred = False
    $ random_event_cooldown = 2
    $ intrigue = 50
    $ injury_body = 1
    $ remove_item("bandage", 1)
    $ remove_item("smoke_bomb", 1)
    $ add_item("hunting_spear")
    $ add_item("gambeson")
    $ _return_test_done = False
    return

label test_return_to_ambush:
    call test_return_setup
    jump ch2_assassination

label test_return_repeat:
    call test_return_setup
    call ch2_return_preparation
    call ch2_return_preparation
    $ _return_test_done = True
    pause
    return
