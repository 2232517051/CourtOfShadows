## Physical custody follows the existing accepted-gift flag, including old saves.
init python:
    def can_request_guardian_badge(place):
        return (place in ("castle", "capital_departure", "finale")
                and store.aldric_promise_done and not store.aldric_badge_given
                and not store.combat_active
                and "aldric_guardian_badge" not in store.story_delivery_sources)

    def request_guardian_badge(place):
        if not can_request_guardian_badge(place):
            return
        store.aldric_badge_given = True
        sync_guardian_badge()
        if "aldric_guardian_badge" not in store.story_delivery_pending:
            renpy.notify("奥尔德里克把保存的徽章交给了你。")

    def sync_guardian_badge():
        if not store.aldric_badge_given or store.combat_active:
            return
        source = "aldric_guardian_badge"
        if source in store.story_delivery_sources:
            return
        if has_item("guardian_badge") or store.equipped_trinket == "guardian_badge":
            store.story_delivery_sources = store.story_delivery_sources | {source}
            return
        deliver_story_items(source, "奥尔德里克交给你的徽章", {"guardian_badge": 1})

    config.after_load_callbacks.append(sync_guardian_badge)
