testsuite test_story_deliveries:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase companion_return:
        run Start("test_story_delivery_companion")
        advance until screen "inventory_screen" timeout 10.0
        assert eval ("comp_captain" not in recruited_companions and active_companions == [None, None])
        assert eval (not has_item("knight_sword") and not has_item("chainmail") and len(story_delivery_pending) == 1)
        click "待领物品 1"
        pause until screen "event_item_delivery_problem" timeout 5.0
        $ test_estate_capture("story-delivery-companion")
        click "重新交接"
        assert eval (not has_item("knight_sword") and not has_item("chainmail"))
        $ remove_item(inventory_items[0][0])
        click "重新交接"
        assert eval (not has_item("knight_sword") and not has_item("chainmail"))
        click "整理行囊"
        pause until eval (not renpy.get_screen("event_item_delivery_problem")) timeout 5.0
        $ remove_item(inventory_items[0][0])
        click "待领物品 1"
        click "重新交接"
        assert eval (get_item_qty("knight_sword") == 1 and get_item_qty("chainmail") == 1 and not story_delivery_pending)
        assert eval (not dismiss_companion("comp_captain"))
        assert eval (not claim_story_delivery("companion_return_0"))
        $ test_delivery_second_dismiss()
        assert eval (get_item_qty("knight_sword") == 1 and companion_return_serial == 2)

    testcase story_rewards:
        run Start("test_story_delivery_rewards")
        advance until eval (_story_delivery_done) timeout 25.0
        assert eval (len(story_delivery_pending) == 2 and not has_item("iron_ore") and not has_item("twilight_dew"))
        assert eval (has_item("shadowleaf_antidote") and re_smuggler_outcome == "buy" and ch3_deep_cure_found)
        run FileSave("story-delivery", confirm=False)
        $ story_delivery_pending = {}
        run Function(test_story_delivery_load)
        pause until eval (len(story_delivery_pending) == 2) timeout 10.0
        assert eval (deliver_story_items("smuggler_ore", "test", {"iron_ore": 3}) == "pending")
        $ remove_item(inventory_items[0][0])
        $ _test.claimed = claim_story_delivery("smuggler_ore")
        assert eval (_test.claimed and get_item_qty("iron_ore") == 3 and len(story_delivery_pending) == 1)
        assert eval (deliver_story_items("smuggler_ore", "test", {"iron_ore": 3}) == "received" and get_item_qty("iron_ore") == 3)
        $ remove_item(inventory_items[0][0])
        $ _test.claimed = claim_story_delivery("elena_twilight_dew")
        assert eval (_test.claimed and get_item_qty("twilight_dew") == 1 and not story_delivery_pending)

    testcase choose_pending_batch:
        run Start("test_story_delivery_choice")
        advance until screen "inventory_screen" timeout 10.0
        click "待领物品 3"
        pause until screen "event_item_delivery_problem" timeout 5.0
        assert eval (renpy.get_screen("event_item_delivery_problem").scope["pending_source"] == "returned_gear")
        click "重新交接"
        assert eval (len(story_delivery_pending) == 3 and not has_item("knight_sword"))
        click "下一份"
        assert eval (renpy.get_screen("event_item_delivery_problem").scope["pending_source"] == "ore_reward")
        $ test_estate_capture("story-delivery-choice")
        click "重新交接"
        pause until eval (not renpy.get_screen("event_item_delivery_problem")) timeout 5.0
        assert eval (get_item_qty("iron_ore") == 3 and len(story_delivery_pending) == 2 and not _story_delivery_done)
        click "待领物品 2"
        click "上一份"
        assert eval (renpy.get_screen("event_item_delivery_problem").scope["pending_source"] == "dew_reward")
        click "下一份"
        assert eval (renpy.get_screen("event_item_delivery_problem").scope["pending_source"] == "returned_gear")
        click "暂不领取"
        assert eval (not has_item("knight_sword") and not has_item("chainmail") and not has_item("twilight_dew"))
        assert eval (not claim_story_delivery("ore_reward") and get_item_qty("iron_ore") == 3)

    testcase departure_pending_items:
        run Start("test_story_delivery_departure") until screen "item_preparation_screen" timeout 10.0
        assert eval (len(story_delivery_pending) == 1 and not has_item("knight_sword"))
        $ test_estate_capture("departure-pending-items")
        click id "preparation_pending_items"
        pause until screen "event_item_delivery_problem" timeout 5.0
        click "重新交接"
        assert eval (len(story_delivery_pending) == 1 and not _story_delivery_done)
        click "整理行囊"
        pause until screen "inventory_screen" timeout 5.0
        $ remove_item(inventory_items[0][0])
        $ remove_item(inventory_items[0][0])
        run Hide("inventory_screen")
        click id "preparation_pending_items"
        click "重新交接"
        pause until eval (not renpy.get_screen("event_item_delivery_problem")) timeout 5.0
        assert eval (not story_delivery_pending and has_item("knight_sword") and has_item("chainmail") and not _story_delivery_done)
        click "检查背包与装备"
        pause until screen "inventory_screen" timeout 5.0
        pause 0.3
        scroll pos (0.3, 0.6) amount 15
        pause 0.6
        $ test_estate_capture("departure-inventory-scroll")
        click "骑士长剑"
        click id "inventory_equip"
        click "锁子甲"
        click id "inventory_equip"
        run Hide("inventory_screen")
        assert eval (equipped_weapon == "knight_sword" and equipped_armor == "chainmail")
        pause 0.6
        $ test_estate_capture("departure-claimed-equipped")
        click "整备完毕，继续"
        pause until eval (_story_delivery_done) timeout 5.0
        assert eval (not story_delivery_pending)

    testcase combat_guard:
        run Start("test_story_delivery_companion")
        advance until screen "inventory_screen" timeout 10.0
        $ combat_active = True
        assert eval (not claim_story_delivery("companion_return_0") and len(story_delivery_pending) == 1)
        assert eval (deliver_story_items("during_combat", "test", {"iron_ore": 1}) == "combat" and "during_combat" not in story_delivery_sources)
        $ combat_active = False

label test_story_delivery_setup:
    $ _new_run_bootstrap_done = True
    $ _story_delivery_done = False
    $ combat_active = False
    $ story_delivery_sources = set()
    $ story_delivery_pending = {}
    $ medical_item_grants = set()
    $ companion_return_serial = 0
    $ power = 0
    $ inventory_items = [(iid, 1) for iid, info in items_database.items() if not info.get("quest_item") and iid not in ("knight_sword", "chainmail", "iron_ore", "twilight_dew")][:get_max_inventory_slots()]
    return

label test_story_delivery_companion:
    call test_story_delivery_setup
    $ recruited_companions = {"comp_captain"}
    $ active_companions = ["comp_captain", None]
    $ companion_equipment = {"comp_captain": {"weapon": "knight_sword", "armor": "chainmail"}}
    $ dismiss_companion("comp_captain")
    show screen inventory_screen
    pause
    return

label test_story_delivery_choice:
    call test_story_delivery_setup
    $ deliver_story_items("returned_gear", "队长雷恩归还的装备", {"knight_sword": 1, "chainmail": 1})
    $ deliver_story_items("ore_reward", "收到的铁矿石", {"iron_ore": 3})
    $ deliver_story_items("dew_reward", "留下的暮色之露", {"twilight_dew": 1})
    $ remove_item(inventory_items[0][0])
    show screen inventory_screen
    pause
    $ _story_delivery_done = True
    return

label test_story_delivery_departure:
    call test_story_delivery_setup
    $ equipped_weapon = "iron_sword"
    $ equipped_armor = "leather_armor"
    $ deliver_story_items("returned_gear", "队长雷恩归还的装备", {"knight_sword": 1, "chainmail": 1})
    scene bg castle_exterior
    call item_preparation("castle")
    $ _story_delivery_done = True
    pause
    return

label test_story_delivery_rewards:
    call test_story_delivery_setup
    call re_smuggler_buy
    call ch3_deep_cure_poison
    $ _story_delivery_done = True
    pause
    return

init python:
    def test_story_delivery_load():
        if not renpy.session.get("story_delivery_load", False):
            renpy.session["story_delivery_load"] = True
            renpy.load("1-story-delivery")

    def test_delivery_second_dismiss():
        assert remove_item("knight_sword")
        store.recruited_companions = {"comp_captain"}
        store.companion_equipment = {"comp_captain": {"weapon": "knight_sword", "armor": None}}
        assert dismiss_companion("comp_captain")
