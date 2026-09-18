## A previous confession remains true when the main investigation catches up.
default prince_testament_informed = False
default royal_private_seal_obtained = False

init python:
    def reconcile_testament_custody():
        # A key grants access, not possession. Preserve completed legacy pickups.
        if store.bishop_gave_key:
            store.matthias_has_testament_known = True
        if store.testament_original_obtained:
            store.matthias_has_testament_known = True
            # Historical vault/key pickups include the seal. The chapter-four
            # handover records only a scroll and must not invent a seal.
            if not store.testament_from_bishop_hand:
                store.royal_private_seal_obtained = True
        sync_testament_items()

label ch3_bishop_willing_handover:
    $ set_mood("tense")
    $ play_music("audio/music/church_choir.ogg", fadein=2.0)
    scene bg church_interior with dissolve
    $ hide_all_chars("player_char_img")
    show player_char_img at left with dissolve
    player "马修斯，我来取遗诏。只有口供，到了王都还是会有人不认。"
    $ hide_all_chars("bishop_img")
    show bishop_img at left with dissolve
    bishop "我知道。既然已经把当年的事告诉了你，就不该再让你空手去。跟我来。"
    $ hide_all_chars()
    "他带你走进地下室，打开假墙后的铁箱。羊皮卷旁放着先王的私人印章，还有一封费雷恩留给他的信。"
    scene bg castle_treasury with dissolve
    $ unlock_gallery("bg_castle_treasury")
    "你们一同拆阅。遗诏将摄政权交给了你的父亲；信中则说明，官方版本所用的是仿印，可以用箱中这枚私印核对。"
    $ hide_all_chars("bishop_img")
    show bishop_img at left with dissolve
    bishop "原件、印章和信，你都带走。我会把自己亲眼见过的事写下来，署上名字。"
    $ hide_all_chars()
    "你将三件物证包好收起。马修斯送你回到教堂，叫人取来纸笔。"
    $ testament_original_obtained = True
    $ royal_private_seal_obtained = True
    $ sync_testament_items()
    $ testament_from_bishop_hand = True
    $ matthias_has_testament_known = True
    $ testament_forged_known = True
    $ ferein_role_known = True
    $ father_was_regent_known = True
    if ch3_prepared_first:
        jump ch3_post_evidence
    jump ch3_prepare_evidence
