## Move a real bottle into the ending's custody before the time skip.
default borgia_poison_source = None
default borgia_poison_used = False

init python:
    def reserve_borgia_poison():
        if store.combat_active:
            return None
        if store.borgia_poison_source is not None:
            return store.borgia_poison_source
        if has_item("twilight_dew"):
            if not remove_item("twilight_dew", 1):
                return None
            source = "inventory"
        else:
            delivery_id = "elena_twilight_dew"
            entry = store.story_delivery_pending.get(delivery_id)
            if entry and entry["items"].get("twilight_dew", 0) > 0:
                pending = dict(store.story_delivery_pending)
                items = dict(entry["items"])
                items["twilight_dew"] -= 1
                if items["twilight_dew"] == 0:
                    del items["twilight_dew"]
                if items:
                    pending[delivery_id] = dict(entry, items=items)
                else:
                    del pending[delivery_id]
                store.story_delivery_pending = pending
                source = "elena_reserve"
            else:
                # This bottle already existed in the original finale text. It is
                # private ending stock, never a repeatable inventory reward.
                source = "cabinet"
        store.borgia_poison_source = source
        return source

    def use_borgia_reserved_poison():
        if store.combat_active or store.borgia_poison_source is None or store.borgia_poison_used:
            return False
        store.borgia_poison_used = True
        return True

label borgia_prepare_poison:
    if borgia_poison_source is not None:
        return
    $ _borgia_source = reserve_borgia_poison()
    $ hide_all_chars()
    scene bg study with dissolve
    if _borgia_source == "inventory":
        "你解开行囊，取出那瓶暮色之露。瓶签还在，你确认过药名，便把它与伤药分开。到了真要用它的时候，你反倒格外小心，收好后又检查了一遍，生怕忙乱中拿错。"
    elif _borgia_source == "elena_reserve":
        "你打开药箱，取出艾琳娜先前替你封存的暮色之露。那时行囊装不下，她便把这瓶药留在这里；如今来取，却已是为了接下来的安排。你记得自己对她作过的保证，手在瓶塞上停了一会儿，最终还是把药收好，没有放回去。"
    elif _borgia_source == "cabinet":
        "你走到书房深处的旧木柜前。最底层的暗格里，放着你继任以来悄悄收集的暮色之露。你取出小瓶，检查封口。暗中收集的时候，你就知道它终有派上用场的一天，到了眼前，却仍不愿把这瓶东西交给旁人经手。"
    return
