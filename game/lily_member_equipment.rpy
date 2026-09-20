## Member equipment is separate from the poisoned evidence from the night attack.
init python:
    def lily_equipment_waiting():
        return (store.dark_lily_joined and store.lily_full_member
                and not store.dark_lily_destroyed
                and (not store.lily_traitor_fate
                     or any(source not in store.story_delivery_sources
                            for source in ("lily_member_blade", "lily_member_cloak"))))

label lily_member_cloak_delivery:
    if not dark_lily_joined or not lily_full_member or dark_lily_destroyed or lily_traitor_fate not in ("released", "executed", "double_agent"):
        return
    if "lily_member_cloak" in story_delivery_sources:
        return
    $ hide_all_chars()
    "门边的人递来一件黑斗篷。你展开一角，看见暗紫色的衬里和领口的百合扣，手上不由得停了停。如今连你也要带着这个标记出入了；收下归收下，什么时候穿到人前，还得由你自己斟酌。"
    $ hide_all_chars("lily_master_img")
    show lily_master_img at left with dissolve
    lily_master "还有这个。比甲轻，赶路方便。真要挨刀，它可挡不住。"
    $ _lily_cloak_delivery = deliver_story_items("lily_member_cloak", "暗百合交付的斗篷", {"shadow_cloak": 1})
    $ hide_all_chars()
    if _lily_cloak_delivery == "pending":
        "你的行囊已经装满，只好请对方先替你留着。"
    else:
        "你把斗篷重新叠好，收进行囊。"
    return

label lily_member_blade_delivery:
    if not dark_lily_joined or not lily_full_member or lily_traitor_fate not in ("released", "executed", "double_agent"):
        return
    if "lily_member_blade" in story_delivery_sources:
        return
    $ hide_all_chars()
    "临走前，首领叫人取来一把带鞘的短刃，放在桌上。护手处刻着百合纹，握柄缠着黑皮。"
    $ hide_all_chars("lily_master_img")
    show lily_master_img at left with dissolve
    lily_master "给你留的。带在身边，狭窄的地方比长剑好用。"
    $ _lily_blade_delivery = deliver_story_items("lily_member_blade", "暗百合交付的短刃", {"assassin_blade": 1})
    $ hide_all_chars()
    if _lily_blade_delivery == "pending":
        "你检查了刀鞘，准备收进行囊，却发现里面已经装不下这把短刃。首领让人替你收好，等你腾出地方再取。"
    else:
        "握柄倒很趁手，你试过之后，把短刃插回鞘里，收进行囊。首领说的用途不假，只是护手上的百合纹太容易惹人注意，你不打算随便拿给旁人看。"
    return
