testsuite test_ambush:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.difficulty = persistent.difficulty
        $ persistent.privacy_agreed = True
        $ persistent.difficulty = "normal"
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ persistent.difficulty = _test.difficulty

    testcase prepared_victory:
        run Start("test_ambush_prepared")
        advance until screen "combat_preview" timeout 20.0
        assert eval (battle_visual_enabled("ambush_attacker"))
        $ test_estate_capture("ambush-prepared-preview")
        click "迎战"
        pause until screen "combat_screen" timeout 10.0
        pause 0.8
        assert eval (combat_enemy_name == "黑衣袭击者" and equipped_weapon == "iron_sword")
        assert eval (ch2_ambush_captain_wounded == False and ch2_ambush_dead == 0)
        $ test_estate_capture("ambush-prepared-fight")
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 10.0
        click "继续"
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "放了他，让他带话回去"
        advance until screen "chapter_summary" timeout 30.0
        assert eval (ch2_ambush_outcome == "victory" and ch2_ambush_captive == True)
        assert eval (ch2_ambush_dead == 0 and ch2_ambush_wounded == 3)
        assert eval (elena_spy_known == True and not combat_active and combat_visual_scene is None)
        assert eval (get_item_qty("smoke_bomb") == 1 and get_item_qty("bandage") == 2)
        assert eval (not ch2_ambush_resolve("victory"))
        click "继续"
        advance until screen "choice" timeout 25.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "尊重他——明日再说"
        advance until screen "choice" timeout 25.0
        assert eval (not ch2_ambush_bleeding and combat_player_bleed_turns == 0)
        $ test_estate_capture("ambush-return-care")

    testcase prepared_retreat:
        run Start("test_ambush_prepared")
        advance until screen "combat_preview" timeout 20.0
        assert eval (battle_visual_enabled("ambush_attacker"))
        $ test_estate_capture("ambush-prepared-preview")
        click "迎战"
        pause until screen "combat_screen" timeout 10.0
        pause 0.8
        assert eval (combat_enemy_name == "黑衣袭击者" and equipped_weapon == "iron_sword")
        assert eval (ch2_ambush_captain_wounded == False and ch2_ambush_dead == 0)
        $ test_estate_capture("ambush-prepared-fight")
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 10.0
        click "继续"
        advance until screen "chapter_summary" timeout 30.0
        assert eval (ch2_ambush_outcome == "retreat" and ch2_ambush_captive == False)
        assert eval (ch2_ambush_dead == 0 and ch2_ambush_wounded == 4)
        assert eval (elena_spy_known == True and not combat_active and combat_visual_scene is None)
        assert eval (get_item_qty("smoke_bomb") == 0 and get_item_qty("bandage") == 2)
        assert eval (not ch2_ambush_resolve("victory"))
        click "继续"
        advance until screen "choice" timeout 25.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "尊重他——明日再说"
        advance until screen "choice" timeout 25.0
        assert eval (not ch2_ambush_bleeding and combat_player_bleed_turns == 0)
        $ test_estate_capture("ambush-return-care")

    testcase prepared_defeat:
        run Start("test_ambush_prepared")
        advance until screen "combat_preview" timeout 20.0
        assert eval (battle_visual_enabled("ambush_attacker"))
        $ test_estate_capture("ambush-prepared-preview")
        click "迎战"
        pause until screen "combat_screen" timeout 10.0
        pause 0.8
        assert eval (combat_enemy_name == "黑衣袭击者" and equipped_weapon == "iron_sword")
        assert eval (ch2_ambush_captain_wounded == False and ch2_ambush_dead == 0)
        $ test_estate_capture("ambush-prepared-fight")
        run Show("_test_finish_battle", outcome="defeat")
        pause until screen "combat_defeat" timeout 10.0
        click "忍辱负重，继续前行"
        advance until screen "chapter_summary" timeout 30.0
        assert eval (ch2_ambush_outcome == "defeat" and ch2_ambush_captive == False)
        assert eval (ch2_ambush_dead == 0 and ch2_ambush_wounded == 5)
        assert eval (elena_spy_known == True and not combat_active and combat_visual_scene is None)
        assert eval (get_item_qty("smoke_bomb") == 1 and get_item_qty("bandage") == 2)
        assert eval (not ch2_ambush_resolve("victory"))
        click "继续"
        advance until screen "choice" timeout 25.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "尊重他——明日再说"
        advance until screen "choice" timeout 25.0
        assert eval (not ch2_ambush_bleeding and combat_player_bleed_turns == 0)
        $ test_estate_capture("ambush-return-care")

    testcase surprised_victory:
        run Start("test_ambush_surprised")
        advance until screen "combat_preview" timeout 20.0
        assert eval (battle_visual_enabled("ambush_attacker"))
        $ test_estate_capture("ambush-surprised-preview")
        click "迎战"
        pause until screen "combat_screen" timeout 10.0
        pause 0.8
        assert eval (combat_enemy_name == "黑衣袭击者" and equipped_weapon == "iron_sword")
        assert eval (ch2_ambush_captain_wounded == True and ch2_ambush_dead == 1)
        $ test_estate_capture("ambush-surprised-fight")
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 10.0
        click "继续"
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "用绷带止血（消耗一卷）"
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "放了他，让他带话回去"
        advance until screen "chapter_summary" timeout 30.0
        assert eval (ch2_ambush_outcome == "victory" and ch2_ambush_captive == True)
        assert eval (ch2_ambush_dead == 1 and ch2_ambush_wounded == 2)
        assert eval (elena_spy_known == False and not combat_active and combat_visual_scene is None)
        assert eval (get_item_qty("smoke_bomb") == 1 and get_item_qty("bandage") == 1)
        assert eval (not ch2_ambush_resolve("victory"))
        click "继续"
        advance until screen "choice" timeout 25.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "尊重他——明日再说"
        advance until screen "choice" timeout 25.0
        assert eval (not ch2_ambush_bleeding and combat_player_bleed_turns == 0)
        $ test_estate_capture("ambush-return-care")

    testcase surprised_retreat:
        run Start("test_ambush_surprised")
        advance until screen "combat_preview" timeout 20.0
        assert eval (battle_visual_enabled("ambush_attacker"))
        $ test_estate_capture("ambush-surprised-preview")
        click "迎战"
        pause until screen "combat_screen" timeout 10.0
        pause 0.8
        assert eval (combat_enemy_name == "黑衣袭击者" and equipped_weapon == "iron_sword")
        assert eval (ch2_ambush_captain_wounded == True and ch2_ambush_dead == 1)
        $ test_estate_capture("ambush-surprised-fight")
        click "物品"
        click "烟雾弹"
        click "使用"
        pause until screen "combat_retreat" timeout 10.0
        click "继续"
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "用绷带止血（消耗一卷）"
        advance until screen "chapter_summary" timeout 30.0
        assert eval (ch2_ambush_outcome == "retreat" and ch2_ambush_captive == False)
        assert eval (ch2_ambush_dead == 1 and ch2_ambush_wounded == 4)
        assert eval (elena_spy_known == False and not combat_active and combat_visual_scene is None)
        assert eval (get_item_qty("smoke_bomb") == 0 and get_item_qty("bandage") == 1)
        assert eval (not ch2_ambush_resolve("victory"))
        click "继续"
        advance until screen "choice" timeout 25.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "尊重他——明日再说"
        advance until screen "choice" timeout 25.0
        assert eval (not ch2_ambush_bleeding and combat_player_bleed_turns == 0)
        $ test_estate_capture("ambush-return-care")

    testcase surprised_defeat:
        run Start("test_ambush_surprised")
        advance until screen "combat_preview" timeout 20.0
        assert eval (battle_visual_enabled("ambush_attacker"))
        $ test_estate_capture("ambush-surprised-preview")
        click "迎战"
        pause until screen "combat_screen" timeout 10.0
        pause 0.8
        assert eval (combat_enemy_name == "黑衣袭击者" and equipped_weapon == "iron_sword")
        assert eval (ch2_ambush_captain_wounded == True and ch2_ambush_dead == 1)
        $ test_estate_capture("ambush-surprised-fight")
        $ combat_player_bleed_turns = 3
        run Show("_test_finish_battle", outcome="defeat")
        pause until screen "combat_defeat" timeout 10.0
        click "忍辱负重，继续前行"
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "用绷带止血（消耗一卷）"
        advance until screen "chapter_summary" timeout 30.0
        assert eval (ch2_ambush_outcome == "defeat" and ch2_ambush_captive == False)
        assert eval (ch2_ambush_dead == 1 and ch2_ambush_wounded == 5)
        assert eval (elena_spy_known == False and not combat_active and combat_visual_scene is None)
        assert eval (get_item_qty("smoke_bomb") == 1 and get_item_qty("bandage") == 1)
        assert eval (not ch2_ambush_resolve("victory"))
        click "继续"
        advance until screen "choice" timeout 25.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "尊重他——明日再说"
        advance until screen "choice" timeout 25.0
        assert eval (not ch2_ambush_bleeding and combat_player_bleed_turns == 0)
        $ test_estate_capture("ambush-return-care")

    testcase personal_interrogation:
        run Start("test_ambush_prepared")
        advance until screen "combat_preview" timeout 20.0
        assert eval (battle_visual_enabled("ambush_attacker"))
        $ test_estate_capture("ambush-prepared-preview")
        click "迎战"
        pause until screen "combat_screen" timeout 10.0
        pause 0.8
        assert eval (combat_enemy_name == "黑衣袭击者" and equipped_weapon == "iron_sword")
        assert eval (ch2_ambush_captain_wounded == False and ch2_ambush_dead == 0)
        $ test_estate_capture("ambush-prepared-fight")
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 10.0
        click "继续"
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "亲自审讯——用智慧而非暴力"
        advance until screen "chapter_summary" timeout 30.0
        assert eval (ch2_ambush_outcome == "victory" and ch2_ambush_captive == True)
        assert eval (ch2_ambush_dead == 0 and ch2_ambush_wounded == 3)
        assert eval (elena_spy_known == True and not combat_active and combat_visual_scene is None)
        assert eval (get_item_qty("smoke_bomb") == 1 and get_item_qty("bandage") == 2)
        assert eval (not ch2_ambush_resolve("victory"))
        click "继续"
        advance until screen "choice" timeout 25.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "尊重他——明日再说"
        advance until screen "choice" timeout 25.0
        assert eval (not ch2_ambush_bleeding and combat_player_bleed_turns == 0)
        $ test_estate_capture("ambush-return-care")

    testcase wounded_captain_interrogation:
        run Start("test_ambush_surprised")
        advance until screen "combat_preview" timeout 20.0
        assert eval (battle_visual_enabled("ambush_attacker"))
        $ test_estate_capture("ambush-surprised-preview")
        click "迎战"
        pause until screen "combat_screen" timeout 10.0
        pause 0.8
        assert eval (combat_enemy_name == "黑衣袭击者" and equipped_weapon == "iron_sword")
        assert eval (ch2_ambush_captain_wounded == True and ch2_ambush_dead == 1)
        $ test_estate_capture("ambush-surprised-fight")
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 10.0
        click "继续"
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "用绷带止血（消耗一卷）"
        advance until screen "choice" timeout 20.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "交给雷恩审讯"
        advance until screen "chapter_summary" timeout 30.0
        assert eval (ch2_ambush_outcome == "victory" and ch2_ambush_captive == True)
        assert eval (ch2_ambush_dead == 1 and ch2_ambush_wounded == 2)
        assert eval (elena_spy_known == False and not combat_active and combat_visual_scene is None)
        assert eval (get_item_qty("smoke_bomb") == 1 and get_item_qty("bandage") == 1)
        assert eval (not ch2_ambush_resolve("victory"))
        click "继续"
        advance until screen "choice" timeout 25.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "尊重他——明日再说"
        advance until screen "choice" timeout 25.0
        assert eval (not ch2_ambush_bleeding and combat_player_bleed_turns == 0)
        $ test_estate_capture("ambush-return-care")


label test_ambush_prepared:
    call test_journey_setup
    $ elena_spy_known = False
    $ father_death_known = False
    jump ch2_ambush_prepared

label test_ambush_surprised:
    call test_journey_setup
    $ elena_spy_known = False
    $ father_death_known = False
    jump ch2_ambush_surprised
