testsuite test_companion_equipment:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy

    testcase equipment_and_guards:
        run Start("test_companion_gear_fixture") until screen "test_companion_gear_screen" timeout 10.0
        $ _test.base = get_companion_stats("comp_captain")
        click "装备骑士长剑"
        click "装备锁子甲"
        assert eval (companion_equipment["comp_captain"] == {"weapon": "knight_sword", "armor": "chainmail"})
        assert eval (get_companion_stats("comp_captain")["attack"] == _test.base["attack"] + 10)
        assert eval (get_companion_stats("comp_captain")["defense"] == _test.base["defense"] + 15 and get_companion_stats("comp_captain")["dodge"] == _test.base["dodge"] - 8)
        assert eval (not has_item("knight_sword") and not has_item("chainmail") and not _companion_test_advanced)
        pause 0.5
        $ test_estate_capture("companion-equipment-controls")
        click "装备铁剑"
        assert eval (has_item("knight_sword") and not has_item("iron_sword") and get_companion_stats("comp_captain")["attack"] == _test.base["attack"] + 5)
        assert eval (not equip_companion("comp_captain", "bandage", "armor") and not equip_companion("comp_captain", "war_paint", "weapon"))
        assert eval (not equip_companion("comp_captain", "blessed_mace", "weapon"))
        assert eval ("bandage" not in companion_equipment_choices("armor") and "war_paint" not in companion_equipment_choices("weapon"))
        $ combat_active = True
        assert eval (not equip_companion("comp_captain", "knight_sword") and not unequip_companion("comp_captain", "weapon") and not set_active_companion("comp_captain", 0))
        $ combat_active = False
        $ test_companion_full_bag()
        run Hide("test_companion_gear_screen")
        run Show("companions_screen")
        click "队长雷恩"
        pause 0.5
        $ test_estate_capture("companion-management")

label test_companion_gear_fixture:
    $ _new_run_bootstrap_done = True
    $ _companion_test_advanced = False
    $ combat_active = False
    $ power = 0
    $ faith = 20
    $ rel_captain = 40
    $ recruited_companions = {"comp_captain"}
    $ active_companions = [None, None]
    $ companion_equipment = {}
    $ companion_injuries = {}
    $ inventory_items = [(iid, 1) for iid in ("knight_sword", "chainmail", "iron_sword", "bandage", "war_paint", "blessed_mace")]
    show screen test_companion_gear_screen
    pause
    $ _companion_test_advanced = True
    pause
    return

screen test_companion_gear_screen():
    modal True
    frame:
        align (0.5, 0.5)
        xsize 600
        padding (24, 24)
        vbox:
            spacing 12
            use companion_equipment_slot("comp_captain", "weapon", "武器")
            use companion_equipment_slot("comp_captain", "armor", "护甲")

init python:
    def test_companion_full_bag():
        # A stack remaining in the bag cannot fund a new slot for the old weapon.
        store.inventory_items = [("knight_sword", 2)] + [(iid, 1) for iid, info in items_database.items()
            if not info.get("quest_item") and iid not in ("knight_sword", "iron_sword", "chainmail")][:get_max_inventory_slots()-1]
        before = list(store.inventory_items)
        assert not equip_companion("comp_captain", "knight_sword")
        assert not unequip_companion("comp_captain", "armor")
        assert store.inventory_items == before
        assert store.companion_equipment["comp_captain"] == {"weapon": "iron_sword", "armor": "chainmail"}
        # Legacy saves may contain a bandage in an armor slot. No bogus defense,
        # but its physical item is retained until the player has space to retrieve it.
        store.inventory_items = []
        store.companion_equipment["comp_captain"] = {"weapon": None, "armor": "bandage"}
        assert get_companion_stats("comp_captain")["defense"] == companion_data["comp_captain"]["base_defense"]
        assert unequip_companion("comp_captain", "armor") and get_item_qty("bandage") == 1
