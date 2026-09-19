## Optional real binary fixture, copied only into the isolated test savedir.
testsuite test_historical_inventory:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
        $ renpy.session["historical393_requested"] = False
        $ renpy.session["historical393_loaded"] = False
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ renpy.session["historical393_requested"] = False

    testcase historical_inventory:
        if not eval (renpy.can_load("historical393-items")):
            skip
        run Function(test_load_historical393)
        pause until eval (renpy.session.get("historical393_loaded", False)) timeout 15.0
        pause 1.0
        $ print("HISTORICAL393_RAW", inventory_items, equipped_weapon, equipped_armor, flush=True)
        assert eval (isinstance(inventory_items, list) and not combat_active)
        assert eval (all(iid in items_database and qty > 0 for iid, qty in inventory_items))
        $ print("HISTORICAL393_STATE", story_chapter_num, inventory_items, equipped_weapon, equipped_armor, flush=True)
        run Show("inventory_screen")
        pause until screen "inventory_screen" timeout 5.0
        pause 0.5
        $ test_estate_capture("historical393-inventory")
        click "铁剑"
        click id "inventory_equip"
        click "皮甲"
        click id "inventory_equip"
        assert eval (equipped_weapon == "iron_sword" and equipped_armor == "leather_armor")
        assert eval (get_item_qty("health_potion") == 2 and get_item_qty("bandage") == 2)
        run Hide("inventory_screen")
        run Jump("test_historical393_battle")
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        assert eval (battle_actor_image().endswith("leather-sword.png"))
        pause 0.5
        $ test_estate_capture("historical393-equipped-battle")

label test_historical393_battle:
    call combat_with_preview("bandit", "road_bandits")
    pause
    return

init python:
    def test_load_historical393():
        if not renpy.session.get("historical393_requested", False):
            renpy.session["historical393_requested"] = True
            renpy.load("historical393-items")

    def test_historical393_loaded():
        if renpy.session.get("historical393_requested", False):
            renpy.session["historical393_loaded"] = True

    config.after_load_callbacks.append(test_historical393_loaded)
