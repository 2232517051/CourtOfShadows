# -*- coding: utf-8 -*-
"""属性成长预算估算（3.13，玩家反馈「属性极其容易溢出，最高难度也很简单」）。

按故事顺序走脚本：菜单按策略取一个选项，菜单外的 change_stat 顶层全计、条件块内按半数计，
再套用 difficulty.rpy 的难度倍率、递减收益和章节总量预算。它把互斥分支也算了进去，
所以绝对值偏高，只用于比较「有预算 / 无预算」和不同参数，不能当作真实玩家数据。

用法: python -B Tools/sim_stat_budget.py   → 控制台 + Tools/report_stat_budget.txt
退出码 0 = 落在目标区间内。
"""
from __future__ import annotations

import io
import random
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / "game"

ORDER = [
    ("序章", ["prologue.rpy", "prologue_deepening.rpy", "father_growth.rpy"]),
    ("第一章", ["script.rpy", "chapter1_deepening.rpy", "chapter1_expansion.rpy"]),
    ("第二章", ["chapter2.rpy", "chapter2_expansion.rpy"]),
    ("第三章", ["chapter3.rpy", "chapter3_expansion.rpy"]),
    ("第四章", ["chapter4.rpy", "chapter4_expansion.rpy", "chapter4_prince.rpy", "chapters_deepening.rpy"]),
    ("第五章前", ["chapter5_expansion.rpy", "governance.rpy", "npc_depth.rpy", "npc_sidelines.rpy", "interludes.rpy"]),
]
STATS = ["power", "wealth", "faith", "loyalty", "reputation", "intrigue"]
START = {"power": 30, "wealth": 40, "faith": 50, "loyalty": 50, "reputation": 40, "intrigue": 20}
MULT = {"easy": (1.5, 0.5), "normal": (1.0, 1.0), "hard": (0.7, 1.5)}

# 与 game/difficulty.rpy 保持一致（Tools/test_stat_budget.py 校验）
BUDGET_STATS = ("power", "faith", "loyalty", "reputation", "intrigue")
OVER_RATE = 0.25
BUDGET_BY_CHAPTER = {
    "normal": (215, 245, 265, 285, 305, 320),
    "hard": (210, 235, 252, 268, 284, 300),
}

CHANGE = re.compile(r'change_stat\("(\w+)",\s*(-?\d+)\)')


def indent(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def parse(name: str):
    path = GAME / name
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8").split("\n")
    events, i = [], 0
    while i < len(lines):
        line = lines[i]
        if line.strip() == "menu:":
            base = indent(line)
            options, current, j = [], None, i + 1
            while j < len(lines):
                inner = lines[j]
                if inner.strip() and indent(inner) <= base:
                    break
                if re.match(r'^\s*"(.+?)"(\s+if .+)?:\s*$', inner) and indent(inner) == base + 4:
                    current = []
                    options.append(current)
                elif current is not None:
                    current.extend((s, int(d)) for s, d in CHANGE.findall(inner))
                j += 1
            if len(options) >= 2:
                events.append(("menu", options))
            i = j
            continue
        found = CHANGE.findall(line)
        if found and not line.strip().startswith("#"):
            events.append(("fix", 1.0 if indent(line) <= 4 else 0.5, [(s, int(d)) for s, d in found]))
        i += 1
    return events


EVENTS = {name: parse(name) for _, names in ORDER for name in names}


def budget_adjust(stat, gain, total, budget, carry):
    """Mirror of stat_budget_adjust in game/difficulty.rpy."""
    if gain <= 0 or budget is None or stat not in BUDGET_STATS:
        return gain, carry
    room = max(0, budget - total)
    if gain <= room:
        return gain, carry
    extra = (gain - room) * OVER_RATE + carry
    whole = int(extra)
    return room + whole, extra - whole


def run(policy, difficulty, rng, use_budget=True, focus=None):
    stats = dict(START)
    carry = {s: 0.0 for s in STATS}
    snapshots = []
    table = BUDGET_BY_CHAPTER.get(difficulty) if use_budget else None
    for chapter, (_, names) in enumerate(ORDER):
        budget = table[chapter] if table else None
        for name in names:
            for event in EVENTS[name]:
                if event[0] == "fix":
                    if rng.random() > event[1]:
                        continue
                    picks = event[2]
                else:
                    options = event[1]
                    if policy == "focus":
                        picks = max(options, key=lambda o: (sum(d for s, d in o if s == focus), sum(d for s, d in o)))
                    else:
                        picks = rng.choice(options)
                for stat, delta in picks:
                    if stat not in stats:
                        continue
                    positive, negative = MULT[difficulty]
                    adjusted = int(delta * (positive if delta > 0 else negative))
                    if adjusted == 0 and delta != 0:
                        adjusted = 1 if delta > 0 else -1
                    current = stats[stat]
                    if adjusted > 0:
                        if current >= 80:
                            adjusted = int(adjusted * 0.2)
                        elif current >= 60:
                            adjusted = max(1, int(adjusted * 0.4))
                        elif current >= 40:
                            adjusted = max(1, int(adjusted * 0.7))
                        adjusted, carry[stat] = budget_adjust(
                            stat, adjusted, sum(stats[s] for s in BUDGET_STATS), budget, carry[stat])
                    stats[stat] = max(0, min(100, current + adjusted))
        snapshots.append(dict(stats))
    return snapshots


def summarize(difficulty, use_budget, runs=300):
    rng = random.Random(20261127)
    results = [run("random", difficulty, rng, use_budget) for _ in range(runs)]
    last = [r[-1] for r in results]
    third = [r[3] for r in results]

    def count(rows, threshold):
        return statistics.mean(sum(1 for s in BUDGET_STATS if row[s] >= threshold) for row in rows)

    focus_power = run("focus", difficulty, random.Random(5), use_budget, "power")
    focus_intrigue = run("focus", difficulty, random.Random(5), use_budget, "intrigue")
    return {
        "chapters": ["/".join(str(round(statistics.mean(r[i][s] for r in results))) for s in STATS) for i in range(len(ORDER))],
        "ch3_55": count(third, 55), "ch3_60": count(third, 60),
        "end_65": count(last, 65), "end_72": count(last, 72),
        "focus_power": [snap["power"] for snap in focus_power],
        "focus_intrigue": [snap["intrigue"] for snap in focus_intrigue],
    }


def main() -> int:
    lines = []

    def emit(text=""):
        lines.append(text)
        print(text)

    emit("属性成长预算估算（随机 300 局 / 专精 1 局；五项 = 权力/信仰/忠诚/声望/谋略）")
    emit("各章末均值顺序: 权力/财富/信仰/忠诚/声望/谋略")
    checks = []
    for difficulty in ("normal", "hard"):
        for use_budget in (False, True):
            data = summarize(difficulty, use_budget)
            emit("")
            emit(f"[{difficulty}] {'有预算 ' + str(BUDGET_BY_CHAPTER[difficulty]) if use_budget else '无预算（3.12 及以前）'}")
            emit("  随机各章末: " + " | ".join(data["chapters"]))
            emit(f"  随机: 第三章末 >=55 的项数 {data['ch3_55']:.1f}, >=60 {data['ch3_60']:.1f}; 终局 >=65 {data['end_65']:.1f}, >=72 {data['end_72']:.1f}")
            emit(f"  专精权力各章末 {data['focus_power']}; 专精谋略各章末 {data['focus_intrigue']}")
            if use_budget:
                if difficulty == "normal":
                    checks.append(("普通: 随机终局达 65 的项数在 2-3.3 之间", 2.0 <= data["end_65"] <= 3.3))
                    checks.append(("普通: 专精权力终局不低于 80", data["focus_power"][-1] >= 80))
                else:
                    checks.append(("困难: 随机终局达 72 的项数不超过 1.6", data["end_72"] <= 1.6))
                    checks.append(("困难: 专精权力终局不低于 78", data["focus_power"][-1] >= 78))
    emit("")
    for label, ok in checks:
        emit(f"{'通过' if ok else '不通过'}  {label}")
    (ROOT / "Tools" / "report_stat_budget.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 0 if all(ok for _, ok in checks) else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "buffer"):
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
    sys.exit(main())
