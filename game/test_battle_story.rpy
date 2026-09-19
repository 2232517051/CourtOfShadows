testsuite test_battle_story:
    before testcase:
        $ _test.story_privacy = persistent.privacy_agreed
        $ persistent.privacy_agreed = True
        $ _test.story_difficulty = persistent.difficulty
        $ persistent.difficulty = "normal"
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.story_privacy
        $ persistent.difficulty = _test.story_difficulty

    testcase road_choices_and_payment:
        run Start("test_item_event_fixture") until screen "random_event_screen" timeout 10.0
        assert eval (len(_random_events["road_bandits"]["choices"]) == 3 and sum(bool(c.get("combat_id")) for c in _random_events["road_bandits"]["choices"]) == 1)
        assert eval (not any("拔剑迎战" in c["text"] for c in _random_events["road_bandits"]["choices"]))
        $ _test.wealth = wealth
        click "用金币打发「花钱消灾」"
        pause until screen "random_event_result_screen" timeout 5.0
        assert eval (wealth == _test.wealth - 8 and not combat_active)
        click "继续"
        advance until eval (_item_test_done) timeout 5.0
        assert eval (last_event_result == "路遇山贼 成功")

    testcase road_retreat_persistence:
        run Start("test_item_event_fixture") until screen "random_event_screen" timeout 10.0
        $ quick_menu = True
        $ injury_body = 1
        $ _test.power = power
        $ _test.gold = get_gold()
        click "迎战头目（回合战斗，可使用装备与补给）"
        advance until screen "combat_preview" timeout 10.0
        assert eval (not combat_visual_demo_mode and not quick_menu)
        click "整理装备"
        click "铁剑"
        click id "inventory_equip"
        click "X"
        pause 0.5
        $ test_estate_capture("story-preview")
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        pause 0.8
        assert eval (battle_visual_enabled() and injury_body == 1 and power == _test.power)
        assert eval (equipped_weapon == "iron_sword" and "road-bandit" in battle_enemy_image())
        pause 0.3
        $ test_estate_capture("story-battle")
        run FileSave("story-battle-visual", confirm=False)
        $ combat_visual_scene = None
        run Function(test_story_load_once)
        pause until eval (battle_visual_enabled()) timeout 10.0
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        advance until eval (_item_test_done) timeout 5.0
        assert eval (combat_result == "retreat" and combat_visual_scene is None and quick_menu)
        assert eval (get_gold() == _test.gold and not has_item("smoke_bomb") and equipped_weapon == "iron_sword" and injury_body == 1)

    testcase road_victory:
        run Start("test_item_event_fixture") until screen "random_event_screen" timeout 10.0
        $ power = 85
        $ wealth = 99
        $ _test.power = power
        $ _test.wealth = wealth
        click "迎战头目（回合战斗，可使用装备与补给）"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        pause 0.8
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        assert eval (battle_visual_enabled())
        $ _test.reward_power = battle_stat_delta("power", combat_reward_power)
        $ _test.reward_wealth = battle_stat_delta("wealth", combat_reward_wealth)
        pause 0.5
        $ test_estate_capture("story-victory")
        click "继续"
        advance until eval (_item_test_done) timeout 5.0
        assert eval (power == _test.power + _test.reward_power and wealth == _test.wealth + _test.reward_wealth)
        assert eval (combat_visual_scene is None and last_event_result == "路遇山贼 胜利")

    testcase road_defeat:
        run Start("test_item_event_fixture") until screen "random_event_screen" timeout 10.0
        $ _test.power = power
        click "迎战头目（回合战斗，可使用装备与补给）"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        pause 0.8
        run Show("_test_finish_battle", outcome="defeat")
        pause until screen "combat_defeat" timeout 5.0
        click "忍辱负重，继续前行"
        advance until eval (_item_test_done) timeout 5.0
        assert eval (power == _test.power - 2 and injury_head + injury_body + injury_limb > 0)
        assert eval (combat_visual_scene is None and last_event_result == "路遇山贼 战败")

    testcase scarred_appearance:
        run Start("test_item_event_fixture") until screen "random_event_screen" timeout 10.0
        $ player_scarred = True
        click "迎战头目（回合战斗，可使用装备与补给）"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        pause 0.8
        assert eval (battle_visual_enabled() and "loadouts_scarred" in battle_actor_image())
        $ test_estate_capture("story-scar-battle")
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        advance until eval (_item_test_done) timeout 5.0
        assert eval (combat_visual_scene is None and player_scarred)

init python:
    def test_story_load_once():
        if not renpy.session.get("story_visual_loaded", False):
            renpy.session["story_visual_loaded"] = True
            renpy.load("1-story-battle-visual")
