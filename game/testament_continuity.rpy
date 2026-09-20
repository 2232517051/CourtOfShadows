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
    bishop "我知道。那晚既然已经开了口，就不该到今天还让你为难。跟我来，我把东西交给你。"
    $ hide_all_chars()
    "他带你走进地下室，打开假墙后的铁箱。羊皮卷旁放着先王的私人印章，还有一封费雷恩留给他的信。"
    scene bg castle_treasury with dissolve
    $ unlock_gallery("bg_castle_treasury")
    "遗诏把摄政权交给了你的父亲。读到他的名字，你仍停了很久，才接着拆阅费雷恩的信。信中说，官方版本用的是仿印，可以拿箱中这枚私印核对。原件就在眼前，你几乎舍不得让它离开手边。"
    $ hide_all_chars("bishop_img")
    show bishop_img at left with dissolve
    bishop "原件、印章和信，你都带走。我还会把亲眼见到的事写下来，署上名字。这一次若有人来问，我不会再躲着不见。"
    $ hide_all_chars()
    "你把三件物证仔细包好。走上地下室的台阶时，手仍护着包裹；这些东西总算不必继续藏在铁箱里了。马修斯送你回到教堂，叫人取来纸笔，你便留下来等他写。"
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
