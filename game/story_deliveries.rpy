## Story property remains owned when there is no room to carry it.
default story_delivery_sources = set()
default story_delivery_pending = {}
default companion_return_serial = 0

init python:
    def deliver_story_items(source, title, give):
        if source in store.story_delivery_sources:
            return "pending" if source in store.story_delivery_pending else "received"
        if not give or any(item not in items_database or not isinstance(qty, int) or qty <= 0 for item, qty in give.items()):
            return "invalid"
        if getattr(store, "combat_active", False):
            return "combat"
        store.story_delivery_sources = store.story_delivery_sources | {source}
        if inventory_exchange(give=give):
            return "received"
        pending = dict(store.story_delivery_pending)
        pending[source] = {"title": title, "items": dict(give)}
        store.story_delivery_pending = pending
        for item, qty in give.items():
            record_change("pending", title + " · " + items_database[item]["name"], 0, qty, item)
        renpy.notify("行囊已满，物品已留存。可从背包的待领物品中领取。")
        return "pending"

    def claim_story_delivery(source):
        if getattr(store, "combat_active", False):
            return False
        entry = store.story_delivery_pending.get(source)
        if not entry or not inventory_exchange(give=entry["items"]):
            renpy.notify("空间仍不足，整份物品继续留存。")
            return False
        pending = dict(store.story_delivery_pending)
        del pending[source]
        store.story_delivery_pending = pending
        renpy.hide_screen("event_item_delivery_problem")
        renpy.notify("物品已放入行囊。")
        return True

    def open_story_delivery(source=None):
        if not store.story_delivery_pending or getattr(store, "combat_active", False):
            return
        if source is None:
            source = next(iter(store.story_delivery_pending))
        if source not in store.story_delivery_pending:
            return
        entry = store.story_delivery_pending[source]
        effects = [("item", item, qty) for item, qty in entry["items"].items()]
        renpy.show_screen("event_item_delivery_problem", effects=effects, source=entry["title"], pending_source=source, _zorder=410)

    def switch_story_delivery(source, direction):
        sources = list(store.story_delivery_pending)
        if source not in sources or direction not in (-1, 1):
            return
        index = (sources.index(source) + direction) % len(sources)
        open_story_delivery(sources[index])

    def claim_story_delivery_ui(source):
        # Function actions must not return the boolean and end the story interaction.
        claim_story_delivery(source)
