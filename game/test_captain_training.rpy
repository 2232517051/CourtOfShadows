testsuite test_captain_training:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.difficulty = persistent.difficulty
        $ persistent.privacy_agreed = True
        $ persistent.difficulty = "normal"
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ persistent.difficulty = _test.difficulty

    testcase practice_rules_and_victory:
        run Start("test_training_direct")
        advance until screen "combat_preview" timeout 10.0
        assert eval (battle_visual_enabled("captain_training") and battle_gear_name("weapon") == "训练木剑")
        assert eval (_training_stats_independent)
        pause 0.5
        $ test_estate_capture("training-preview")
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        assert eval (combat_is_sparring() and battle_weapon_reason("iron_sword") and not battle_swap_weapon("iron_sword"))
        assert eval (combat_item_reason("smoke_bomb") and not use_combat_item("smoke_bomb"))
        click "木剑击打"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        pause 0.5
        $ test_estate_capture("training-battle")
        assert eval (injury_body == 2 and not combat_player_bleed_turns)
        $ player_scarred = True
        pause 0.5
        $ test_estate_capture("training-scar")
        assert eval (battle_actor_image().endswith("training-hero-scar-v1.png"))
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        pause 0.4
        $ test_estate_capture("training-victory")
        click "继续"
        pause until eval (_training_done) timeout 5.0
        assert eval (captain_training_outcome == "victory" and not captain_training_active() and not combat_active and test_training_unchanged())

    testcase save_load_and_wood_sound:
        $ renpy.session["training_loaded"] = False
        run Start("test_training_direct")
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        run FileSave("training-test", confirm=False)
        run Function(test_training_load)
        pause until screen "combat_screen" timeout 5.0
        assert eval (captain_training_active() and combat_enemy_id == "captain_training" and combat_player_attack == captain_training_stats()["attack"])
        $ battle_play_sound("parry")
        assert eval (renpy.music.get_playing(channel="sound") == "audio/sfx/battle/wood_parry.mp3")
        click "认输"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        pause until eval (_training_done) timeout 5.0
        assert eval (not captain_training_active() and test_training_unchanged() and injury_body == 2)

    testcase defeat_keeps_injury_and_equipment:
        run Start("test_training_direct")
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        run Show("_test_finish_battle", outcome="defeat")
        pause until screen "combat_defeat" timeout 5.0
        click "继续"
        pause until eval (_training_done) timeout 5.0
        assert eval (captain_training_outcome == "defeat" and injury_body == 2 and loyalty == 50 and test_training_unchanged())

    testcase story_surrender_then_retry:
        run Start("test_training_story")
        advance until screen "combat_preview" timeout 15.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        click "认输"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "“再来一次。”"
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        click "继续"
        advance until eval (ch1_exp_captain_respect) timeout 10.0
        assert eval (ch1_exp_sparring_result == "victory" and captain_training_outcome == "victory" and test_training_unchanged())

init python:
    def test_training_load():
        if not renpy.session.get("training_loaded", False):
            renpy.session["training_loaded"] = True
            renpy.load("1-training-test")

    def test_training_unchanged():
        return (list(store.inventory_items), store.equipped_weapon, store.equipped_armor) == store._training_inventory_before

label test_training_setup:
    call test_cedric_setup
    $ prologue_study_focus = "sword"
    $ ch1_exp_captain_respect = False
    $ _training_done = False
    $ _training_inventory_before = (list(inventory_items), equipped_weapon, equipped_armor)
    $ combat_visual_scene = "captain_training"
    $ _training_stats_before = calc_player_combat_stats()
    $ _training_old_weapon = equipped_weapon
    $ equipped_weapon = "royal_blade"
    $ _training_stats_independent = calc_player_combat_stats() == _training_stats_before
    $ equipped_weapon = _training_old_weapon
    $ combat_visual_scene = None
    return

label test_training_direct:
    call test_training_setup
    call captain_training_fight
    $ _training_done = True
    pause
    return

label test_training_story:
    call test_training_setup
    jump ch1_exp_training_yard
