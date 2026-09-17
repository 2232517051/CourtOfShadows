init python:
    BATTLE_SUPPLY_ORDER = ("health_potion", "stamina_potion", "bandage", "war_paint", "smoke_bomb", "potent_medicine")

    def battle_supply_icon(item, size=88):
        if item not in BATTLE_SUPPLY_ORDER:
            return Null()
        index = BATTLE_SUPPLY_ORDER.index(item)
        edges = (0, 440, 815, 1254)
        col, row = index % 3, index // 3
        return Transform(Crop((edges[col], row * 627, edges[col + 1] - edges[col], 627), "images/battle/supplies-v1.png"), xysize=(size, size), fit="contain")

    def battle_supply_effect(item):
        reason = combat_item_reason(item)
        if reason:
            return reason
        stats = items_database[item]["stats"]
        parts = []
        heal = min(stats.get("heal", 0), store.combat_player_max_hp - store.combat_player_hp)
        stamina = min(stats.get("stamina_restore", 0), store.combat_player_max_stamina - store.combat_player_stamina)
        if heal > 0:
            parts.append("本次恢复%d点生命" % heal)
        if stamina > 0:
            parts.append("本次恢复%d点体力" % stamina)
        if stats.get("cure_bleed") and store.combat_player_bleed_turns > 0:
            parts.append("解除流血")
        if stats.get("buff_damage"):
            parts.append("基础攻击 +%d，持续%d个行动回合" % (stats["buff_damage"], stats.get("buff_turns", 3)))
        if stats.get("guaranteed_flee"):
            return "立即撤退，不获得胜利奖励"
        return " · ".join(parts) + " · 消耗本回合"
