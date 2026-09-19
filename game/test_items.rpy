## Actual-engine regressions for transfers, consumables and reachable menus.
init python:
    def test_item_behaviour():
        init_starting_inventory()
        assert all(i in items_database for i in ITEM_SUPPLY_STOCK)
        assert all(r["result_id"] in items_database and all(i in items_database for i in r["materials"]) for r in crafting_recipes.values())
        for recipe in crafting_recipes.values():
            material_cost = sum(items_database[i]["price"] * q for i, q in recipe["materials"].items())
            assert get_sell_price(recipe["result_id"]) * recipe["result_qty"] * 2 <= material_cost
        assert equip_item("iron_sword")
        assert equip_item("leather_armor")
        assert not has_item("iron_sword")
        assert get_equipment_bonuses()["damage"] > 0
        # A full bag can swap its last copy, but cannot orphan the old weapon.
        store.equipped_weapon = "iron_sword"
        fillers = [i for i in items_database if i not in ("iron_sword", "hunting_spear", "linen_cloth", "bandage") and not items_database[i].get("quest_item")]
        store.inventory_items = [("hunting_spear", 2)] + [(i, 1) for i in fillers[:get_max_inventory_slots()-1]]
        before = list(store.inventory_items)
        assert not equip_item("hunting_spear")
        assert store.inventory_items == before and store.equipped_weapon == "iron_sword"
        assert remove_item("hunting_spear") and equip_item("hunting_spear")
        assert has_item("iron_sword") and not has_item("hunting_spear")
        assert not unequip_slot("weapon")
        assert store.equipped_weapon == "hunting_spear"
        store._shop_stock = list(ITEM_SUPPLY_STOCK)
        cash = get_gold()
        assert buy_item("linen_cloth") == "bag_full" and get_gold() == cash
        store.recruited_companions = {"comp_captain"}
        store.companion_equipment = {"comp_captain": {"weapon": "blessed_mace", "armor": None}}
        # No room for the companion's returned weapon: leave it equipped.
        store.inventory_items = [(i, 1) for i in items_database if i != "blessed_mace" and not items_database[i].get("quest_item")][:get_max_inventory_slots()]
        assert not unequip_companion("comp_captain")
        assert store.companion_equipment["comp_captain"]["weapon"] == "blessed_mace"
        # Crafting can reuse a slot vacated by its materials.
        store.inventory_items = [("linen_cloth", 2)] + [(i, 1) for i in fillers[:get_max_inventory_slots()-1]]
        assert can_craft("bandage")
        assert inventory_exchange({"linen_cloth": 2}, {"bandage": 2})
        assert get_item_count("bandage") == 2 and not has_item("linen_cloth")
        before = list(store.inventory_items)
        assert not inventory_exchange({"linen_cloth": 2}, {"bandage": 2})
        assert store.inventory_items == before
        init_starting_inventory()
        store._shop_stock = list(ITEM_SUPPLY_STOCK)
        money = get_gold()
        assert buy_item("linen_cloth") == "ok"
        assert get_gold() == money - 4 and get_item_count("linen_cloth") == 1
        assert sell_item("linen_cloth") == "ok" and get_gold() == money - 2
        assert buy_item("royal_signet") == "invalid"
        store.injury_limb = 1
        store.combat_injury_chapter = 1
        advance_combat_injuries(2)
        assert store.injury_limb == 0
        store.injury_limb = 1
        advance_combat_injuries(2)
        assert store.injury_limb == 1
        store.injury_limb = 0
        assert equip_item("iron_sword")
        assert equip_item("leather_armor")
        for iid in ("potent_medicine", "war_paint", "smoke_bomb", "stamina_potion"):
            assert add_item(iid, 2)
        assert init_combat("bandit")
        hpmax = store.combat_player_max_hp
        assert not use_combat_item("health_potion")
        assert get_item_count("health_potion") == 2
        store.combat_player_hp = hpmax - 12
        assert use_combat_item("health_potion") and store.combat_player_hp == hpmax
        assert get_item_count("health_potion") == 1
        store.combat_player_bleed_turns = 3
        store.combat_player_bleed_dmg = 4
        assert use_combat_item("bandage")
        assert store.combat_player_bleed_turns == 0 and store.combat_player_bleed_dmg == 0
        store.combat_player_stamina = 75
        assert use_combat_item("stamina_potion") and store.combat_player_stamina == 100
        attack = effective_player_attack()
        assert use_combat_item("war_paint") and effective_player_attack() == attack + 10
        assert not use_combat_item("war_paint") and get_item_count("war_paint") == 1
        finish_item_turn()
        assert store.combat_buff_turns == 3
        for remaining in (2, 1, 0):
            store.combat_turn += 1
            finish_item_turn()
            assert store.combat_buff_turns == remaining
        assert effective_player_attack() == attack
        assert not equip_item("hunting_spear")
        assert use_combat_item("smoke_bomb") and store.combat_phase == "retreat"
        assert not store.combat_guaranteed_flee
        assert init_combat("bandit")
        assert store.combat_buff_turns == 0 and store.combat_phase == "player"
        store.combat_active = False
        init_starting_inventory()
        add_item("hunting_spear")
        assert equip_item("hunting_spear") and init_combat("bandit")
        store.combat_enemy_hp = 500
        hp = store.combat_player_hp
        player_attack("slash", "body")
        enemy_turn()
        assert store.combat_player_hp == hp and not store.combat_player_first_strike
        store.combat_active = False
        init_starting_inventory()

testsuite test_item_gameplay:
    before testcase:
        $ _test.item_privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.item_privacy

    testcase preparation:
        run Start("test_item_preparation_fixture") until screen "item_preparation_screen" timeout 10.0
        $ test_item_behaviour()
        pause 0.5
        $ test_estate_capture("items-preparation")
        click "检查背包与装备"
        pause 0.4
        $ test_estate_capture("items-inventory")
        run Hide("inventory_screen")
        click "购买与出售"
        pause until screen "shop_screen" timeout 5.0
        pause 0.5
        $ test_estate_capture("items-shop")
        $ _test.cash_before_buy = get_gold()
        click id "item_buy_bandage"
        assert eval (get_item_count("bandage") == 3 and get_gold() == _test.cash_before_buy - 5)
        click "X"
        pause until screen "item_preparation_screen" timeout 5.0
        click "制作用品"
        pause until screen "crafting_screen" timeout 5.0
        $ add_item("linen_cloth", 2)
        click "绷带"
        pause 0.3
        $ test_estate_capture("items-crafting")
        click "锤 制作"
        pause until screen "crafting_result_screen" timeout 5.0
        assert eval (get_item_count("linen_cloth") < 2)
        $ test_estate_capture("items-craft-result")
        click "确定"
        pause until screen "crafting_screen" timeout 5.0
        click "X"
        pause until screen "item_preparation_screen" timeout 5.0
        click "整备完毕，继续"
        pause until eval (_item_test_done) timeout 5.0

    testcase battle:
        run Start("test_item_battle_fixture") until screen "combat_screen" timeout 10.0
        pause 0.7
        $ test_estate_capture("items-combat")
        click "药 物品"
        click "治疗药水"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (get_item_count("health_potion") == 1)
        click "药 物品"
        pause 0.3
        $ test_estate_capture("items-combat-supplies")
        click "烟雾弹"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        pause until eval (_item_test_done) timeout 5.0
        assert eval (combat_result == "retreat" and not combat_active and get_item_count("smoke_bomb") == 0)

    testcase save_load:
        run Start("test_item_preparation_fixture") until screen "item_preparation_screen" timeout 10.0
        $ add_item("hunting_spear")
        $ equip_item("hunting_spear")
        $ _test.item_saved_gold = get_gold()
        click "整备完毕，继续"
        pause until eval (_item_test_done) timeout 5.0
        run FileSave("items-regression", confirm=False)
        pause 0.3
        $ equipped_weapon = None
        $ inventory_items = []
        $ extra_gold = -1000
        run Function(test_item_load_once)
        pause until eval (equipped_weapon == "hunting_spear" and get_item_count("health_potion") == 2) timeout 10.0
        assert eval (get_gold() == _test.item_saved_gold)
        assert eval (not has_item("hunting_spear"))

    testcase victory:
        run Start("test_item_victory_fixture") until screen "combat_screen" timeout 10.0
        pause 0.7
        click "药 物品"
        click "战争涂料"
        pause until screen "combat_victory" timeout 5.0
        pause 0.7
        $ test_estate_capture("items-victory")
        click "继续"
        pause until eval (_item_test_done) timeout 5.0
        assert eval (combat_result == "victory" and not combat_active and combat_buff_turns == 0)

    testcase defeat:
        run Start("test_item_defeat_fixture") until screen "combat_defeat" timeout 10.0
        pause 0.7
        $ test_estate_capture("items-defeat")
        click "忍辱负重，继续前行"
        pause until eval (_item_test_done) timeout 5.0
        assert eval (combat_result == "defeat" and not combat_active)
        assert eval (injury_head + injury_body + injury_limb > 0)

    testcase story_encounter:
        run Start("test_item_event_fixture") until screen "random_event_screen" timeout 10.0
        click "迎战头目（回合战斗，可使用装备与补给）"
        advance until screen "combat_preview" timeout 10.0
        pause 0.7
        $ test_estate_capture("items-preview")
        click "整理装备"
        click "铁剑"
        click id "inventory_equip"
        assert eval (equipped_weapon == "iron_sword" and not has_item("iron_sword"))
        click "X"
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        pause 0.7
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        advance until eval (_item_test_done) timeout 10.0
        assert eval (last_event_result == "路遇山贼 撤退" and get_item_count("smoke_bomb") == 0)

    testcase wounded_road_encounter:
        run Start("test_item_event_fixture") until screen "random_event_screen" timeout 10.0
        click "迎战头目（回合战斗，可使用装备与补给）"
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
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 5.0
        pause 0.5
        click "用绷带止血（消耗一卷，不消除重伤）"
        advance until eval (_item_test_done) timeout 5.0
        assert eval (last_event_result == "路遇山贼 撤退" and not has_item("smoke_bomb"))
        assert eval (get_item_qty("bandage") == _test.bandages - 1 and injury_body == 1)
        assert eval (combat_player_bleed_turns == 0 and combat_player_bleed_dmg == 0)

    testcase rollback:
        run Start("test_item_rollback_fixture") until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "交出一份绷带"
        pause until screen "say" timeout 5.0
        assert eval (get_item_count("bandage") == 1)
        run Function(test_item_rollback_once)
        pause until screen "choice" timeout 5.0
        assert eval (get_item_count("bandage") == 2)
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "交出一份绷带"
        pause until screen "say" timeout 5.0
        assert eval (get_item_count("bandage") == 1)

label test_item_event_fixture:
    $ _new_run_bootstrap_done = True
    $ _item_test_done = False
    $ combat_active = False
    $ init_starting_inventory()
    $ add_item("smoke_bomb")
    call _random_event_handler(_random_events["road_bandits"]) from _call_test_item_event
    $ _item_test_done = True
    pause
    return

label test_item_rollback_fixture:
    $ _new_run_bootstrap_done = True
    $ combat_active = False
    $ init_starting_inventory()
    menu:
        "交出一份绷带":
            $ remove_item("bandage")
    "回退测试：已交出一份绷带。"
    return

init python:
    def test_item_rollback_once():
        if not renpy.session.get("items_rollback_attempted", False):
            renpy.session["items_rollback_attempted"] = True
            renpy.rollback(force=True)

    def test_item_load_once():
        if not renpy.session.get("items_load_attempted", False):
            renpy.session["items_load_attempted"] = True
            renpy.load("1-items-regression")

label test_item_victory_fixture:
    $ _new_run_bootstrap_done = True
    $ _item_test_done = False
    $ combat_active = False
    $ init_starting_inventory()
    $ add_item("war_paint")
    $ init_combat("bandit")
    $ combat_enemy_hp = 2
    $ combat_enemy_bleed_turns = 2
    $ combat_enemy_bleed_dmg = 1
    call combat_start_internal from _call_test_item_victory
    $ _item_test_done = True
    pause
    return

label test_item_defeat_fixture:
    $ _new_run_bootstrap_done = True
    $ _item_test_done = False
    $ combat_active = False
    $ init_starting_inventory()
    $ init_combat("bandit")
    $ combat_player_hp = 1
    $ combat_player_bleed_turns = 1
    $ combat_player_bleed_dmg = 1
    call combat_start_internal from _call_test_item_defeat
    $ _item_test_done = True
    pause
    return

label test_item_preparation_fixture:
    $ _new_run_bootstrap_done = True
    $ _item_test_done = False
    $ combat_active = False
    $ init_starting_inventory()
    call item_preparation("castle") from _call_test_item_preparation
    $ _item_test_done = True
    pause
    return

label test_item_battle_fixture:
    $ _new_run_bootstrap_done = True
    $ _item_test_done = False
    $ combat_active = False
    $ init_starting_inventory()
    $ equip_item("iron_sword")
    $ equip_item("leather_armor")
    $ add_item("smoke_bomb")
    $ init_combat("bandit")
    $ combat_player_hp -= 40
    call combat_start_internal from _call_test_item_battle
    $ _item_test_done = True
    pause
    return
