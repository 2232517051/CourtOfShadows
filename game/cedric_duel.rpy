## A public, nonlethal challenge. The story owns its rewards.
default cedric_duel_outcome = None

init 20 python:
    ENEMY_DATABASE["cedric"] = dict(ENEMY_DATABASE["bandit"],
        name="塞德里克", desc="银鹰骑士团 · 点到为止",
        difficulty="比武", hp=110, attack=38, defense=16, dodge=14,
        crit=8, stamina=100, ai="balanced", has_shield=True,
        armor_coverage={"head": 0, "neck": 40, "body": 65, "limbs": 45},
        sparring=True, loot_power=(0, 0), loot_wealth=(0, 0),
        loot_reputation=(0, 0), loot_desc="塞德里克收住兵器，承认落败。")

init python:
    def combat_is_sparring():
        return bool(ENEMY_DATABASE.get(store.combat_enemy_id, {}).get("sparring", False))

label cedric_duel_fight:
    $ combat_result = None
    label .retry:
    call combat_with_preview("cedric", "cedric_duel") from _call_cedric_playable_duel
    if combat_result not in ("victory", "defeat", "retreat"):
        jump .retry
    $ cedric_duel_outcome = combat_result
    play music "audio/music/castle_calm.ogg" fadeout 1.0 fadein 1.0
    $ hide_all_chars()
    scene bg castle_exterior with dissolve
    return

screen duel_result_panel(outcome):
    $ _duel_text = ENEMY_DATABASE.get(combat_enemy_id, {}).get("duel_result_text", {"victory": "塞德里克退开一步，向你致意。", "defeat": "雷恩叫停了比武，塞德里克收回长剑。", "retreat": "塞德里克收住兵器，等你退出交锋。"})
    add battle_background() xysize (1280, 720)
    add Solid("#0e0c09a8")
    add battle_enemy_image() pos (65, 115) xysize (510, 510)
    frame:
        pos (680, 110)
        xysize (534, 480)
        padding (38, 32)
        background battle_ui_panel()
        vbox:
            spacing 24
            text {"victory": "比武获胜", "defeat": "比武落败", "retreat": "你已认输"}[outcome] size 34 color "#edd4a0"
            text _duel_text[outcome] size 20 color "#d8c8aa" xmaximum 450
            add Solid("#9a7d4d80") xysize (456, 1)
            text "这场比武不产生持续伤势，也不扣除忠诚。已有伤势仍需休养。" size 18 color "#caba9c" xmaximum 450
            text "回合数  [combat_turn]" size 18 color "#d8c8aa"
            textbutton "继续":
                style "battle_preview_primary"
                xfill True
                ysize 60
                action Return(outcome + "_done")
