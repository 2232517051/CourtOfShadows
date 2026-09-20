## One of the two plate suits already described in the wartime reserve.
label reserve_plate_delivery:
    if "father_reserve_plate" in story_delivery_sources:
        return
    $ hide_all_chars()
    "奥尔德里克揭开铠甲上的油布，逐一检查搭扣与皮带。你让他将其中一套拨给自己，另一套交由雷恩安排。"
    $ hide_all_chars("aldric_img")
    show aldric_img at left with dissolve
    aldric "我记下了。穿戴时让人帮您扣好背后的带子，别让甲片错了位。"
    $ _reserve_plate_delivery = deliver_story_items("father_reserve_plate", "父亲战备库中的板甲", {"plate_armor": 1})
    $ hide_all_chars()
    if _reserve_plate_delivery == "pending":
        "你的行囊已经装满，放不下这套铠甲。奥尔德里克把它另放在一边，登记在你的名下，等你整理好行囊再来领。"
    else:
        "你收下铠甲，让奥尔德里克继续清点库里的弓弩。"
    return
