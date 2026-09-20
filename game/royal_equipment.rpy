## A physical gift sent with the prince's first letter, before his arrest.
label prince_royal_blade_delivery:
    if not prince_ally or prince_betrayed or "prince_royal_blade" in story_delivery_sources:
        return
    $ hide_all_chars()
    "你解开信封旁的长布包，里面是一柄连鞘长剑。护手镀着金，红色的宝石嵌在剑首。你抽出一截剑刃，刃面上看不出锈迹。"
    "剑鞘上还贴着一张短笺：「这是王室传下来的旧剑。我把它交给你，往后带兵时用得上。剑饰太显眼，离开王都前仍用布裹好。——F」"
    $ _royal_blade_delivery = deliver_story_items("prince_royal_blade", "王子随信送来的王室之刃", {"royal_blade": 1})
    if _royal_blade_delivery == "pending":
        "行囊已经装满了。你重新裹好长剑，交给随从暂存，等腾出位置再领。"
    else:
        "你把剑推回鞘里，又看了看那张短笺。王子肯送来这样的旧剑，你自然领情；可剑饰太显眼，他的提醒也确实在理。你仔细裹好剑饰，才把它收进行装。"
    return
