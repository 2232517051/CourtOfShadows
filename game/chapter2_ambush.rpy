## Return ambush: opening facts persist; the played engagement decides the escape.
image bg return_ambush = Transform("images/battle/ambush-night-v1.png", xysize=(1280, 720))
default ch2_ambush_ready = False
default ch2_ambush_outcome = None
default ch2_ambush_captive = False
default ch2_ambush_dead = 0
default ch2_ambush_wounded = 0
default ch2_ambush_captain_wounded = False
default ch2_ambush_face_wounded = False
default ch2_ambush_player_hurt = False
default ch2_ambush_bandaged = False
default ch2_ambush_bleeding = False

init 10 python:
    ENEMY_DATABASE["ambush_attacker"] = dict(ENEMY_DATABASE["dark_lily_assassin"],
        name="黑衣袭击者", desc="持弯刀，堵住卫队侧翼", hp=70, attack=19,
        dodge=14, crit=12, difficulty="危险", loot_power=(5, 5),
        loot_wealth=(0, 0), loot_reputation=(0, 0),
        loot_desc="你守住了侧翼，卫兵得以围住一个受伤的袭击者。")

    def ch2_ambush_begin(ready):
        store.ch2_ambush_ready = ready
        store.ch2_ambush_outcome = None
        store.ch2_ambush_captive = False
        store.ch2_ambush_dead = 0 if ready else 1
        store.ch2_ambush_captain_wounded = not ready
        store.ch2_ambush_face_wounded = not ready
        store.ch2_ambush_player_hurt = not ready
        store.ch2_ambush_bandaged = False
        store.ch2_ambush_bleeding = False

    def ch2_ambush_resolve(outcome):
        if store.ch2_ambush_outcome is not None or outcome not in ("victory", "retreat", "defeat"):
            return False
        store.ch2_ambush_outcome = outcome
        store.assassination_survived = True
        store.ch2_ambush_captive = outcome == "victory"
        # Includes Rein among wounded in the surprised route; excludes the player.
        store.ch2_ambush_wounded = (3 if store.ch2_ambush_ready else 2) if outcome == "victory" else (4 if outcome == "retreat" else 5)
        store.ch2_ambush_player_hurt = (store.ch2_ambush_face_wounded or
            store.combat_player_hp < store.combat_player_max_hp or
            bool(store.injury_head or store.injury_body or store.injury_limb))
        store.ch2_ambush_bleeding = store.combat_player_bleed_turns > 0
        return True

    def ch2_ambush_bandage():
        if not store.ch2_ambush_bleeding or store.ch2_ambush_bandaged or not has_item("bandage"):
            return False
        if not remove_item("bandage", 1):
            return False
        store.ch2_ambush_bandaged = True
        store.ch2_ambush_bleeding = False
        store.combat_player_bleed_turns = 0
        store.combat_player_bleed_dmg = 0
        return True

label ch2_ambush_fight:
    $ hide_all_chars()
    label .retry:
    call combat_with_preview("ambush_attacker", "return_ambush") from _call_return_ambush_combat
    if combat_result not in ("victory", "defeat", "retreat"):
        jump .retry
    $ ch2_ambush_resolve(combat_result)
    $ log_decision("第二章", "归途夜袭：" + {"victory": "守住侧翼，抓到俘虏", "retreat": "撤离，没抓到俘虏", "defeat": "被卫队救出，没抓到俘虏"}[ch2_ambush_outcome])
    $ play_music("audio/music/night_mystery.ogg", fadein=1.0)
    return

label ch2_ambush_aftermath:
    $ hide_all_chars()
    if ch2_ambush_outcome == "victory":
        "你逼退了面前的黑衣人。两名卫兵从盾阵里抢出来，将他压倒在地，踢开弯刀。雷恩立即叫人收拢队伍，不许追入林中。"
        "其余袭击者撤进树后。你想看清他们往哪边逃，却又怕卫兵追得太远，便收住了催促。眼下总算抓到了一个活口：卫兵用皮带捆住他的双手，又从靴筒里搜出一把短刀。"
    elif ch2_ambush_outcome == "retreat":
        "你退回盾牌后面，把路口让给卫兵。他们轮流掩护伤者往外走，直到林中的弩箭够不到你们，才停下来清点人数。"
        "没能抓到俘虏，断后的士兵又有两人受了伤。你本想弄清是谁设的伏，如今连回头搜查都不敢轻易开口。袭击者没有追出树林，你催着队伍先把伤员带走。"
    else:
        "你的手臂已经抬不起来。雷恩叫人把你拖到盾后，两名卫兵顶上你原来的位置，另几人扶着伤者向路口退去。"
        "等队伍重新聚拢，你才看见又有几名士兵的罩衣被血浸透了。人人忙着救人，哪还顾得上抓俘虏。你原本想问的话只得咽回去，先看他们能不能跟上队伍。"

    if ch2_ambush_ready:
        "你等雷恩把人数核对完，听见没有死人，才敢稍稍松口气。伤者共有[ch2_ambush_wounded]人，一个也不能落下。你又沿队伍看了一遍，确认他们都有人照应。"
    else:
        "中第一箭的卫兵没能救回来。一匹马倒在林道上，队伍里另有[ch2_ambush_wounded]人受伤，雷恩也在其中。"
        "你让士兵先处理雷恩的肩膀。剪开染血的衣料后，他坐在路边，用右手指着林道，仍在吩咐留人警戒。"
        "士兵折断箭杆，处理伤口，替雷恩扎好了肩膀。他试着抬起左臂，很快又放下。你看着心里一沉。他一直能把吩咐说得清清楚楚，让你险些以为这伤并不碍事；可这条胳膊分明连抬起都吃力。你叫士兵扶住他，别急着起身。"

    if ch2_ambush_bleeding:
        menu:
            "用绷带止血（消耗一卷）" if has_item("bandage"):
                $ ch2_ambush_bandage()
                "你从行囊中取出绷带，压住伤处绕了几圈。血慢慢止住了，活动时却仍然疼。"
            "用布压住伤口，回堡后请大夫处理":
                "你接过卫兵递来的布，紧紧按住伤口。艾登堡已经不远，不能在这里久留。"

    if ch2_ambush_captive:
        jump ch2_ambush_interrogation

    "一个断后的卫兵递来一块布，上面画着匕首刺穿百合花的图案。他说，撤出林子前，他查看过袭击者的尸体。他们不仅穿着同样的黑衣，手腕上竟也有一样的刺青，他就照着画了下来。"
    $ collect_item("lily_symbol")
    if father_death_known:
        "竟和密信上的标记一样。写信的人请你赴约，这些人却在归途上设伏，究竟是要谈，还是要杀？你把两件事反复想了一遍，仍不敢断定他们受同一个人指使。"
    else:
        "雷恩认出那是暗百合的标记。你把这张布收好，准备带回去给奥尔德里克看。"
    if ch2_ambush_ready:
        jump ch2_ambush_elena
    jump ch2_end
