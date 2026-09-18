## These unique documents follow story custody and never compete with supplies.
init 5 python:
    items_database.update({
        "royal_testament": {
            "name": "先王遗诏原件", "type": "evidence", "stats": {},
            "price": 0, "rarity": "rare", "quest_item": True,
            "desc": "先王留下的原始遗诏，将摄政权交给卡尔·冯·艾登。可用来核对官方公布的版本；告发时仍须结合证词和其他物证。",
        },
        "royal_private_seal": {
            "name": "先王私印", "type": "evidence", "stats": {},
            "price": 0, "rarity": "rare", "quest_item": True,
            "desc": "与遗诏一同藏在铁箱中的金色印章，刻有先王的私人纹章。可核对诏书印记的细节，辨认仿印。",
        },
    })

    def sync_testament_items():
        give = {}
        for owned, item in ((store.testament_original_obtained, "royal_testament"),
                            (store.royal_private_seal_obtained, "royal_private_seal")):
            if owned and not has_item(item):
                give[item] = 1
        if give:
            inventory_exchange(give=give)
