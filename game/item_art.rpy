## A single art path for inventory, shop, crafting and battle supplies.
init python:
    def get_item_art(item_id):
        if item_id not in items_database:
            return None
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
