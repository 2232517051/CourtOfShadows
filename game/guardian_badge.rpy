## Physical custody follows the existing accepted-gift flag, including old saves.
init python:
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
