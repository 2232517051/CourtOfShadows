## A single art path for inventory, shop, crafting and battle supplies.
init python:
    ITEM_SUPPLY_ATLAS_ORDER = ("health_potion", "stamina_potion", "bandage", "war_paint", "smoke_bomb", "potent_medicine")

    def get_item_art(item_id):
        if item_id not in items_database:
            return None
        # The same six authored supply illustrations serve every item surface.
        # Prefer the shared atlas so loose legacy files cannot change one screen.
        if item_id in ITEM_SUPPLY_ATLAS_ORDER and renpy.loadable("images/battle/supplies-v1.png"):
            index = ITEM_SUPPLY_ATLAS_ORDER.index(item_id)
            edges = (0, 440, 815, 1254)
            col, row = index % 3, index // 3
            return Crop((edges[col], row * 627, edges[col + 1] - edges[col], 627), "images/battle/supplies-v1.png")
        path = "images/items/%s.png" % item_id
        return path if renpy.loadable(path) else None

screen item_art(item_id, size=48):
    fixed:
        xysize (size, size)
        $ _art_path = get_item_art(item_id)
        if _art_path:
            add _art_path fit "contain" xysize (size, size) align (0.5, 0.5)
        else:
            text get_item_icon(item_id) align (0.5, 0.5) size max(16, size // 3) color get_rarity_color(item_id)
