default change_journal_entries = []

init python:
    journal_copy = {"title": "变动记录", "empty": "旧存档的历史变动无法追溯，仅记录更新后的变化。",
        "bag": "背包变动", "stat": "属性变化", "rel": "关系变化", "choice": "抉择记录",
        "collection": "收藏变动", "pending": "待领取", "open_bag": "查看背包", "open_collection": "查看收藏"}
    def record_change(kind, name, before=None, after=None, item_id=None):
        if before is not None and before == after:
            return
        store.change_journal_entries.append((getattr(store, "story_chapter_num", 0) or 0, kind, name, before, after, item_id))

    def record_journal_choice(caption):
        record_change("choice", caption)

    JOURNAL_ICON_ATLAS = "images/ui/change_journal/icons-v1.png"
    JOURNAL_STAT_ICONS = {
        "健康度": 0, "勇气": 1, "金币": 2, "财富": 2,
        "权力": 3, "信仰": 4, "忠诚": 5, "声望": 6, "谋略": 7,
        "繁荣度": 8, "教育水平": 9, "基础设施": 10,
    }
    JOURNAL_KIND_ICONS = {"rel": 11, "choice": 12, "collection": 13, "pending": 14}

    def journal_record_icon(kind, name):
        index = JOURNAL_STAT_ICONS.get(name, 15) if kind == "stat" else JOURNAL_KIND_ICONS.get(kind, 15)
        width, height = renpy.image_size(JOURNAL_ICON_ATLAS)
        col, row = index % 4, index // 4
        left, top = int(col * width / 4), int(row * height / 4)
        right, bottom = int((col + 1) * width / 4), int((row + 1) * height / 4)
        return Transform(Crop((left, top, right - left, bottom - top), JOURNAL_ICON_ATLAS), xysize=(42, 42))

screen change_journal():
    modal True
    zorder 450
    default journal_page = 0
    add Solid("#000000b0")
    frame:
        align (0.5, 0.5)
        xysize (1100, 620)
        padding (52, 22, 28, 22)
        background Transform("images/ui/change_journal/ledger-v1.png", xysize=(1100, 620))
        vbox:
            spacing 14
            hbox:
                spacing 24
                text journal_copy["title"] size 28 color "#ead5ad"
                textbutton journal_copy["open_bag"] action [Hide("change_journal"), Show("inventory_screen")] text_size 18
                textbutton journal_copy["open_collection"] action [Hide("change_journal"), ShowMenu("collectibles_screen")] text_size 18
                textbutton "X" action Hide("change_journal") text_size 22
            text journal_copy["empty"] size 15 color "#b7c0c4"
            null height 9
            $ _entries = list(reversed(change_journal_entries))
            $ _pages = max(1, (len(_entries) + 29) // 30)
            $ _page = min(journal_page, _pages - 1)
            viewport:
                ysize 398
                xfill True
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    spacing 8
                    for _ch, _kind, _name, _before, _after, _item in _entries[_page * 30:(_page + 1) * 30]:
                        frame:
                            xfill True
                            padding (14, 10)
                            background Solid("#09121a40")
                            hbox:
                                spacing 14
                                if _item and get_item_art(_item):
                                    use item_art(_item, 42)
                                else:
                                    add journal_record_icon(_kind, _name) yalign 0.5
                                vbox:
                                    xsize 640
                                    spacing 3
                                    text journal_copy.get(_kind, _kind) size 13 color "#b9a17b"
                                    text _name substitute False size 18 color "#e2ddd2" xmaximum 670
                                if _before is not None:
                                    vbox:
                                        text ("%+d" % (_after - _before)) size 21 color ("#99c3a3" if _after > _before else "#db9e91")
                                        text ("%d → %d" % (_before, _after)) size 14 color "#c4c8c9"
            hbox:
                spacing 30
                textbutton "←" sensitive _page > 0 action SetScreenVariable("journal_page", _page - 1)
                text ("%d / %d" % (_page + 1, _pages)) size 18 color "#ead5ad"
                textbutton "→" sensitive _page + 1 < _pages action SetScreenVariable("journal_page", _page + 1)
    key "K_ESCAPE" action Hide("change_journal")
    key "game_menu" action Hide("change_journal")
