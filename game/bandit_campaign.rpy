## The commission occurs in the council; its existing result is reported later.
default ch1_mercenary_reported = False

label ch1_mercenary_campaign_report:
    if ch1_exp_bandit_plan != "mercenary" or ch1_mercenary_reported:
        return
    $ ch1_mercenary_reported = True
    $ hide_all_chars()
    "你翻到铁匠峡谷的剿匪回报。灰鸦接下委托后，三天内带回了十二颗人头，其中一颗是黑狼帮匪首的。"
    "艾登堡的卫队没有伤亡，佣金已从先前拨出的款项中结清。商路重新通行，沿途关卡又有税款入账。"
    return
