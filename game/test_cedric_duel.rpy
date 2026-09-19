testsuite test_cedric_duel:
    before testcase:
        $ _test.privacy = persistent.privacy_agreed
        $ _test.difficulty = persistent.difficulty
        $ persistent.privacy_agreed = True
        $ persistent.difficulty = "normal"
    after testcase:
        run MainMenu(confirm=False)
        $ persistent.privacy_agreed = _test.privacy
        $ persistent.difficulty = _test.difficulty

    testcase story_victory:
        run Start("test_cedric_story")
        advance until screen "choice" timeout 10.0
        pause until eval (renpy.get_screen_variable("choice_ready", screen="choice")) timeout 4.0
        click "接受挑战，亲自上阵"
        advance until screen "combat_preview" timeout 10.0
        assert eval (battle_visual_enabled("cedric") and battle_enemy_image().endswith("cedric-v1.png"))
        pause 0.5
        $ test_estate_capture("cedric-preview")
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        assert eval (combat_is_sparring() and battle_actor_image().endswith("cloth-spear.png"))
        $ _test.hp = combat_player_hp
        click "突刺"
        click "躯干"
        pause until eval (combat_turn == 2 and combat_phase == "player") timeout 5.0
        assert eval (combat_player_hp == _test.hp and not combat_player_first_strike)
        pause 0.5
        $ test_estate_capture("cedric-fight")
        click "物品"
        click "烟雾弹"
        assert eval (combat_item_reason("smoke_bomb") and not use_combat_item("smoke_bomb") and get_item_qty("smoke_bomb") == 1)
        $ test_estate_capture("cedric-supplies-disabled")
        run Hide("battle_items_picker")
        run Show("_test_finish_battle", outcome="victory")
        pause until screen "combat_victory" timeout 5.0
        assert eval (combat_reward_power == 0 and combat_reward_wealth == 0 and combat_reward_reputation == 0)
        $ test_estate_capture("cedric-victory")
        click "继续"
        advance until eval (_cedric_test_done) timeout 10.0
        assert eval (cedric_duel_outcome == "victory" and re_duel_met and power == 47 and reputation == 38)
        assert eval (wealth == 50 and loyalty == 50 and injury_body == 2 and not combat_active and combat_visual_scene is None)

    testcase defeat_and_normal_battle:
        run Start("test_cedric_direct")
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        $ inflict_bleed("player", 99, 3)
        $ inflict_bleed("enemy", 99, 3)
        assert eval (combat_player_bleed_turns == 0 and combat_enemy_bleed_turns == 0)
        run Show("_test_finish_battle", outcome="defeat")
        pause until screen "combat_defeat" timeout 5.0
        $ test_estate_capture("cedric-defeat")
        click "继续"
        advance until eval (_cedric_test_done) timeout 10.0
        assert eval (cedric_duel_outcome == "defeat" and power == 42 and reputation == 38 and loyalty == 50)
        assert eval (injury_head == 0 and injury_limb == 0 and injury_body == 2)
        $ init_combat("bandit")
        $ inflict_bleed("player", 3, 2)
        assert eval (not combat_is_sparring() and combat_player_bleed_turns == 2)
        $ apply_combat_defeat()
        assert eval (power == 40 and loyalty == 47)

    testcase injury_rules:
        run Start("test_cedric_rules") until eval (getattr(store, "_cedric_test_done", False)) timeout 10.0
        assert eval (_cedric_safe_hit and _cedric_normal_hit)

    testcase unsupported_art_fallback:
        run Start("test_cedric_classic") until screen "combat_screen" timeout 10.0
        assert eval (combat_is_sparring() and not battle_visual_enabled())
        $ test_estate_capture("cedric-classic-fallback")
        click "认输"
        pause until screen "combat_retreat" timeout 5.0
        click "继续"
        advance until eval (_cedric_test_done) timeout 10.0
        assert eval (combat_result == "retreat" and loyalty == 50 and power == 40)

    testcase surrender_save_load:
        run Start("test_cedric_direct")
        advance until screen "combat_preview" timeout 10.0
        click "迎战"
        pause until screen "combat_screen" timeout 5.0
        run FileSave("cedric-test", confirm=False)
        run Function(test_cedric_load)
        pause until screen "combat_screen" timeout 5.0
        assert eval (combat_is_sparring() and combat_enemy_id == "cedric")
        click "认输"
        pause until screen "combat_retreat" timeout 5.0
        $ test_estate_capture("cedric-concede")
        click "继续"
        advance until eval (_cedric_test_done) timeout 10.0
        assert eval (cedric_duel_outcome == "retreat" and re_duel_met and power == 40 and reputation == 30)
        assert eval (loyalty == 50 and wealth == 50 and get_item_qty("smoke_bomb") == 1 and injury_body == 2)

label test_cedric_setup:
    $ renpy.session["cedric_load"] = False
    $ _new_run_bootstrap_done = True
    $ battle_demo_prepare()
    $ combat_visual_demo_mode = False
    $ combat_visual_scene = None
    $ quick_menu = False
    $ re_duel_met = False
    $ cedric_duel_outcome = None
    $ _cedric_test_done = False
    $ power = 40
    $ reputation = 30
    $ loyalty = 50
    $ wealth = 50
    $ injury_head = 0
    $ injury_limb = 0
    $ injury_body = 2
    $ equip_item("hunting_spear")
    $ equip_item("gambeson")
    return

init python:
    class CedricHitRng:
        def __init__(self):
            self.first = True
        def randint(self, low, high):
            if self.first:
                self.first = False
                return high
            return low

    def test_cedric_enemy_strike(enemy_id):
        init_combat(enemy_id)
        old_rng = store._combat_random
        old_hp = store.combat_player_hp
        try:
            store._combat_random = CedricHitRng()
            enemy_turn()
        finally:
            store._combat_random = old_rng
        return (store.combat_player_hp < old_hp, store.injury_head, store.combat_player_bleed_turns)

    def test_cedric_load():
        if not renpy.session.get("cedric_load", False):
            renpy.session["cedric_load"] = True
            renpy.load("1-cedric-test")

label test_cedric_rules:
    call test_cedric_setup
    $ _cedric_safe_hit = test_cedric_enemy_strike("cedric") == (True, 0, 0)
    $ _cedric_normal_hit = test_cedric_enemy_strike("bandit") == (True, 1, 3)
    $ _cedric_test_done = True
    pause
    return

label test_cedric_classic:
    call test_cedric_setup
    $ combat_visual_scene = "cedric_duel"
    # This database-only weapon has no visual loadout; royal_blade now does.
    $ add_item("executioner_axe", 1)
    $ equip_item("executioner_axe")
    $ init_combat("cedric")
    call combat_start_internal
    $ _cedric_test_done = True
    pause
    return

label test_cedric_story:
    call test_cedric_setup
    call re_duel_challenge
    call re_duel_accept
    $ _cedric_test_done = True
    pause
    return

label test_cedric_direct:
    call test_cedric_setup
    call re_duel_accept
    call re_duel_accept
    $ _cedric_test_done = True
    pause
    return
