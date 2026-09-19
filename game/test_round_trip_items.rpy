## One live inventory across production travel/care/preparation/ambush blocks.
## Council dialogue is deliberately omitted; this is not a whole-chapter run.
testsuite test_round_trip_items:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.difficulty = persistent.difficulty
        $ persistent.privacy_agreed = True
        $ persistent.difficulty = "normal"
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ persistent.difficulty = _test.difficulty

    testcase outward_care_return_resupply:
        run Start("test_round_trip_items_fixture")
        advance until screen "journey_choices" timeout 15.0
        click "亲自迎战头目，卫队守住两翼"
        advance until screen "combat_preview" timeout 15.0
        click "迎战"
        pause until screen "combat_screen" timeout 10.0
        # Deterministic wound input; subsequent care and inventory are production code.
        $ injury_body = 1
        $ combat_player_bleed_turns = 2
        $ combat_player_bleed_dmg = 2
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 10.0
        click "继续"
        advance until screen "choice" timeout 15.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "用绷带包扎（消耗一卷，止血；不消除重伤）"
        advance until screen "item_preparation_screen" timeout 20.0
        assert eval (ch2_journey_outcome == "retreat" and ch2_journey_done and ch2_journey_arrived and ch2_journey_care_completed)
        assert eval (ch2_journey_bandaged and not ch2_journey_bleeding and injury_body == 1)
        assert eval (get_item_qty("bandage") == 1 and not has_item("smoke_bomb"))
        assert eval (equipped_weapon == "iron_sword" and equipped_armor == "leather_armor")
        $ _test.gold = get_gold()
        click "购买与出售"
        pause until screen "shop_screen" timeout 5.0
        scroll pos (0.3, 0.6) amount 4
        click id "item_buy_smoke_bomb"
        assert eval (get_item_qty("smoke_bomb") == 1 and get_gold() == _test.gold - items_database["smoke_bomb"]["price"])
        click "X"
        click "整备完毕，继续"
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "立刻下令警戒"
        advance until screen "combat_preview" timeout 15.0
        assert eval (injury_body == 1 and get_item_qty("bandage") == 1 and get_item_qty("smoke_bomb") == 1)
        click "迎战"
        pause until screen "combat_screen" timeout 10.0
        assert eval (combat_player_bleed_turns == 0 and combat_player_defense == calc_player_combat_stats()["defense"])
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 10.0
        click "继续"
        advance until screen "chapter_summary" timeout 30.0
        assert eval (ch2_ambush_outcome == "retreat" and not ch2_ambush_captive and ch2_ambush_dead == 0 and ch2_ambush_wounded == 4)
        assert eval (injury_body == 1 and get_item_qty("bandage") == 1 and not has_item("smoke_bomb"))
        assert eval (not combat_active and combat_visual_scene is None)
        $ test_estate_capture("round-trip-items-summary")

label test_round_trip_items_fixture:
    call test_journey_setup
    $ ch2_return_prepared = False
    $ intrigue = 50
    $ random_event_cooldown = 2
    $ first_decree = "reduce_taxes"
    $ story_chapter_num = 2
    $ elena_spy_known = False
    $ father_death_known = False
    call ch2_journey_encounter
    call ch2_journey_arrival
    call ch2_journey_settle_care
    jump ch2_assassination
