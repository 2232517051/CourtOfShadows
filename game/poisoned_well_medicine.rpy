## Only the labelled plant antidote can replace the physician's fresh preparation.
default poisoned_well_medicine_used = False

init 20 python:
    _random_events["exp_poisoned_well"]["choices"].append({
        "text": "交出影月草解毒剂，请医师核对后使用（消耗一瓶）",
        "held_item": "shadowleaf_antidote",
        "stat_req": None,
        "success": {
            "narration": "你把艾琳娜留下的药瓶交给医师，告诉他瓶签上写明的用法。医师先去检查井边留下的药渣，再回来核对病人的症状，确认这次投入井里的是植物性毒药，可以用这瓶解毒剂。\n\n他按病人的情况分好药，叫人另取干净的水。你留下侍从帮忙照料，把空瓶收了回来；守井的人仍不能撤，废水也不能再给牲畜饮用。\n\n三天后，病人陆续恢复了体力，你才放下心来。带来的药够用，也省下了另买药材的钱。可投毒的人还没找到，这口井也不能就此重新启用，你催卫队继续追查。",
            "effects": [("item", "shadowleaf_antidote", -1),
                        ("stat", "loyalty", 12), ("stat", "faith", 5), ("stat", "reputation", 5),
                        ("flag", "poisoned_well_medicine_used", True)],
        },
        "failure": None,
    })
