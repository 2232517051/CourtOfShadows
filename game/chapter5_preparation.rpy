## Personal kit follows the estate report and precedes chapter-five encounters.
default ch5_personal_prepared = False

label ch5_personal_preparation:
    if ch5_personal_prepared:
        return
    $ hide_all_chars()
    scene bg study with dissolve
    "听完各处的回报，你让人把留存的物品取来，重新清点随身装备和药品。缺的东西还能在城里补齐，要换的兵器也得先拿在手里试一试。"
    call item_preparation("finale") from _call_finale_item_preparation
    $ ch5_personal_prepared = True
    return
