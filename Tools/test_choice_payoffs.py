from __future__ import annotations

"""Source contracts for choices whose recorded variables must be read later.

Player feedback (2026-07..11): "小时候的选择只影响属性" / "重大选择选了和没选一样".
Each entry pins one earlier choice variable to the later scene that pays it off.
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / "game"


def read(name: str) -> str:
    return (GAME / name).read_text(encoding="utf-8")


def branch_body(text: str, variable: str, value: str) -> str | None:
    """Return the indented block under `if/elif <variable> == "<value>":`."""
    lines = text.split("\n")
    head = re.compile(rf'^(\s*)(?:if|elif) {re.escape(variable)} == "{re.escape(value)}":\s*$')
    for index, line in enumerate(lines):
        match = head.match(line)
        if not match:
            continue
        indent = len(match.group(1))
        body = []
        for following in lines[index + 1:]:
            if following.strip() and len(following) - len(following.lstrip(" ")) <= indent:
                break
            body.append(following)
        return "\n".join(body)
    return None


# (variable, defining file, paying file, {branch value: anchor phrase})
PAYOFFS = (
    ("prologue_grief_choice", "prologue.rpy", "chapter1_deepening.rpy",
     {"cry": "老卫兵把你抱起来", "silent": "你没有哭", "pray": "请让她去一个不疼的地方"}),
    ("prologue_father_visit", "prologue.rpy", "chapter1_deepening.rpy",
     {"question": "别太相信那个托马斯", "comfort": "你长大了", "ignore": "路上小心"}),
    ("prologue_bully_choice", "prologue.rpy", "chapter2.rpy",
     {"fight": "带着鼻血回来", "report": "第二天令尊来找老夫谈了一次", "endure": "你一声没吭"}),
    ("prologue_banquet_style", "prologue.rpy", "chapter2.rpy",
     {"shine": "鼓了一下掌", "observe": "一杯酒端了一整晚", "network": "老法官下过棋"}),
    ("prologue_father_question", "prologue.rpy", "chapter3.rpy",
     {"war": "我们家的人不退", "secret": "没来得及告诉你的那个「有」", "faith": "信这面盾牌"}),
    ("prologue_secret_heard", "prologue.rpy", "chapter3.rpy",
     {"confront": "不是什么教区的名字", "eavesdrop": "金鹰飞不了多久了", "report_priest": "老掌院报告"}),
    # 批2: 第一章的决定在第五章动员日和第二章酒馆兑现
    ("ch1_deep_bridge_choice", "chapter1_deepening.rpy", "chapter5_expansion.rpy",
     {"repair": "去年领主修好的那座桥", "note": "桥还断着", "villagers": "旧门板"}),
    ("ch1_deep_scouts_choice", "chapter1_deepening.rpy", "chapter5_expansion.rpy",
     {"envoy": "想必是误会", "pursue": "深蓝底银边的布片", "report": "东面巡逻", "traps": "绊索"}),
    ("ch1_deep_sheep_verdict", "chapter1_deepening.rpy", "chapter5_expansion.rpy",
     {"neighbors": "羊毛毡", "split": "各站在队伍的一头", "fences": "村长替他报了病", "fine": "到得比大多数人都早"}),
    ("ch1_exp_market_verdict", "chapter1_expansion.rpy", "chapter5_expansion.rpy",
     {"compromise": "公秤", "farmer_side": "跑了两个镇子", "merchant_side": "不多一粒"}),
    ("ch1_deep_blackmarket_choice", "chapter1_deepening.rpy", "chapter5_expansion.rpy",
     {"shutdown": "柴刀和草叉", "infiltrate": "整整一车", "buy": "没有人问这些东西是哪里来的"}),
    ("ch1_deep_guard_funeral", "chapter1_deepening.rpy", "chapter5_expansion.rpy",
     {"military": "三声号角", "peaceful": "烤饼", "tower": "上弗雷德里克塔"}),
    ("ch1_exp_toast_style", "chapter1_expansion.rpy", "chapter2.rpy",
     {"humble": "学徒", "bold": "手都凉了半截", "cunning": "记住谁伸了手"}),
    # 批3: 三处此前完全没有记录的选择补上记录, 另兑现序章深化里的两处
    ("deep_farewell_promise", "prologue_deepening.rpy", "chapter1_expansion.rpy",
     {"strong": "后来被他打哭了", "wise": "跟傻瓜没什么区别", "stay": "没等到人"}),
    ("deep_night_visitor", "prologue_deepening.rpy", "chapter3.rpy",
     {"demand": "胆子不小", "heed": "比他父亲好打交道", "dismiss": "和他父亲一模一样"}),
    ("ch2_elena_night", "chapter2.rpy", "chapter3.rpy",
     {"open": "我握了你的手", "distance": "没办法再行礼走开", "deflect": "时候到了"}),
    ("ch2_council_reply", "chapter2.rpy", "baron_clash.rpy",
     {"calm": "关于椅子的话", "sharp": "可没有格雷伯爵", "humble": "我这就来指教你了"}),
    ("ch1_arrival_style", "script.rpy", "chapter5_expansion.rpy",
     {"greet": "老领主当年怎么守城", "order": "用拐杖撑着站直了身体", "silent": "手上的动作都会快一些"}),
)


class ChoicePayoffContractTests(unittest.TestCase):
    def test_each_recorded_choice_is_read_by_its_payoff_scene(self) -> None:
        for variable, source_file, paying_file, branches in PAYOFFS:
            source = read(source_file)
            paying = read(paying_file)
            for value, phrase in branches.items():
                with self.subTest(variable=variable, value=value):
                    self.assertIn(f'$ {variable} = "{value}"', source)
                    body = branch_body(paying, variable, value)
                    self.assertIsNotNone(
                        body, f"{paying_file} never reads {variable}=={value}"
                    )
                    self.assertIn(phrase, body)

    def test_payoffs_are_additive_and_skip_when_the_prologue_was_skipped(self) -> None:
        # 序章变量默认空串: 从章节选择直接开局的玩家不触发任何兑现段, 原有文字保持原样。
        everything = "\n".join(p.read_text(encoding="utf-8") for p in sorted(GAME.glob("*.rpy")))
        for variable, _, _, _ in PAYOFFS:
            self.assertEqual(everything.count(f'default {variable} = ""'), 1, variable)
        chapter2 = read("chapter2.rpy")
        self.assertIn('player "正是。伯爵夫人大人。"', chapter2)
        self.assertIn(
            'countess_stein "嗯。我见过你父亲几次。他是个好人——这在贵族里很少见。"',
            chapter2,
        )
        self.assertIn('count_grey "那次回来后，老夫狠狠教训过他。', chapter2)

    def test_chapter_one_echoes_change_siege_readiness_only_where_designed(self) -> None:
        expansion = read("chapter5_expansion.rpy")
        for variable, value, rewarded in (
            ("ch1_deep_bridge_choice", "repair", True),
            ("ch1_deep_bridge_choice", "note", False),
            ("ch1_deep_bridge_choice", "villagers", False),
            ("ch1_deep_blackmarket_choice", "buy", True),
            ("ch1_deep_blackmarket_choice", "infiltrate", True),
            ("ch1_deep_blackmarket_choice", "shutdown", False),
            ("ch1_deep_guard_funeral", "tower", False),
        ):
            body = branch_body(expansion, variable, value)
            self.assertIsNotNone(body)
            self.assertEqual("$ ch5_exp_defender_bonus += 1" in body, rewarded, (variable, value))

    def test_father_warning_recall_requires_having_told_him(self) -> None:
        self.assertIn(
            'if prologue_secret_heard and prologue_father_visit == "question":',
            read("chapter3.rpy"),
        )


if __name__ == "__main__":
    unittest.main()
