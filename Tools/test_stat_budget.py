from __future__ import annotations

"""Contracts for the 3.13 stat growth budget (player feedback: stats overflow too easily)."""

import importlib.util
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / "game"


def read(name: str) -> str:
    return (GAME / name).read_text(encoding="utf-8")


def load_sim():
    spec = importlib.util.spec_from_file_location("sim_stat_budget", ROOT / "Tools" / "sim_stat_budget.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class StatBudgetSourceContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.difficulty = read("difficulty.rpy")

    def test_budget_table_matches_the_simulator(self) -> None:
        sim = load_sim()
        for name, values in sim.BUDGET_BY_CHAPTER.items():
            literal = "(" + ", ".join(str(v) for v in values) + ")"
            self.assertRegex(self.difficulty, rf'"{name}":\s+{re.escape(literal)}')
        self.assertIn(f"_STAT_BUDGET_OVER_RATE = {sim.OVER_RATE}", self.difficulty)
        self.assertIn(
            "_STAT_BUDGET_STATS = (" + ", ".join(f'"{s}"' for s in sim.BUDGET_STATS) + ")",
            self.difficulty,
        )
        # 简单难度不设预算; 财富是货币, 不计入
        table = re.search(r"_stat_budget_by_chapter = \{(.*?)\n    \}", self.difficulty, re.DOTALL).group(1)
        self.assertNotIn('"easy"', table)
        self.assertNotIn("wealth", "".join(sim.BUDGET_STATS))

    def test_change_stat_applies_budget_after_diminishing_returns(self) -> None:
        body = self.difficulty[self.difficulty.index("def change_stat_with_difficulty"):]
        body = body[:body.index("def change_rel_with_difficulty")]
        self.assertLess(body.index("_diminishing_returns(current, adjusted)"), body.index("stat_budget_adjust("))
        self.assertLess(body.index("stat_budget_adjust("), body.index("_original_change_stat(stat, adjusted)"))
        self.assertIn("if adjusted > 0:", body)
        self.assertIn("renpy.notify(STAT_BUDGET_HINT)", body)
        self.assertIn("store.stat_budget_hint_shown = True", body)

    def test_state_is_saved_with_the_game(self) -> None:
        for line in (
            "default stat_gain_carry = {}",
            "default stat_budget_exempt = False",
            "default stat_budget_hint_shown = False",
        ):
            self.assertIn(line, self.difficulty)

    def test_finale_enumeration_runs_without_the_budget(self) -> None:
        chapter5 = read("chapter5.rpy")
        label = chapter5.index("label ch5_final_choice:")
        exempt = chapter5.index("$ stat_budget_exempt = True", label)
        routes = chapter5.index("_finale_routes = get_current_finale_route_availability()", label)
        self.assertLess(exempt, routes)
        self.assertIn("if getattr(store, \"stat_budget_exempt\", False):\n            return None", self.difficulty)

    def test_battle_reward_preview_uses_the_same_rule(self) -> None:
        presentation = read("battle_presentation.rpy")
        self.assertIn("return preview_stat_gain(stat, base_delta)", presentation)
        self.assertIn("def preview_stat_gain(stat, base_delta):", self.difficulty)

    def test_difficulty_descriptions_mention_the_budget(self) -> None:
        self.assertIn('"desc": "标准难度，属性成长有总量上限，需要有所侧重。"', self.difficulty)
        self.assertIn('"desc": "属性增益-30%，减益+50%，成长上限更低，必须专精方向。"', self.difficulty)
        self.assertIn('"desc": "属性增益+50%，减益-50%，适合体验剧情"', self.difficulty)


class StatBudgetRuleTests(unittest.TestCase):
    def setUp(self) -> None:
        self.sim = load_sim()

    def test_gain_under_budget_is_untouched(self) -> None:
        self.assertEqual(self.sim.budget_adjust("power", 5, 200, 265, 0.0), (5, 0.0))

    def test_gain_over_budget_is_quartered_with_carry(self) -> None:
        gain, carry = self.sim.budget_adjust("power", 3, 300, 265, 0.0)
        self.assertEqual(gain, 0)
        self.assertAlmostEqual(carry, 0.75)
        gain, carry = self.sim.budget_adjust("power", 3, 300, 265, carry)
        self.assertEqual(gain, 1)
        self.assertAlmostEqual(carry, 0.5)

    def test_gain_straddling_the_budget_keeps_the_room(self) -> None:
        gain, carry = self.sim.budget_adjust("intrigue", 6, 263, 265, 0.0)
        self.assertEqual(gain, 3)  # 2 points of room + a quarter of the remaining 4
        self.assertAlmostEqual(carry, 0.0)

    def test_wealth_losses_and_easy_mode_are_not_budgeted(self) -> None:
        self.assertEqual(self.sim.budget_adjust("wealth", 5, 400, 265, 0.0), (5, 0.0))
        self.assertEqual(self.sim.budget_adjust("power", -5, 400, 265, 0.0), (-5, 0.0))
        self.assertEqual(self.sim.budget_adjust("power", 5, 400, None, 0.0), (5, 0.0))

    def test_simulated_targets_hold(self) -> None:
        normal = self.sim.summarize("normal", True, runs=120)
        hard = self.sim.summarize("hard", True, runs=120)
        unbudgeted = self.sim.summarize("normal", False, runs=120)
        self.assertGreater(unbudgeted["end_65"], 4.5)
        self.assertLessEqual(normal["end_65"], 3.3)
        self.assertGreaterEqual(normal["focus_power"][-1], 80)
        self.assertLessEqual(hard["end_72"], 1.6)
        self.assertGreaterEqual(hard["focus_power"][-1], 78)


if __name__ == "__main__":
    unittest.main()
