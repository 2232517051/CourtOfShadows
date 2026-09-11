from pathlib import Path
from types import SimpleNamespace
import copy
import textwrap
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load_runtime(difficulty="normal", wealth=40):
    state = SimpleNamespace(estate_orders={}, estate_preparation=None, estate_preparation_settled=False,
                            wealth=wealth, reputation=30, loyalty=30, power=30, intrigue=30,
                            governance_education=0, governance_health=50,
                            governance_prosperity=50, governance_infrastructure=50,
                            **{"built_" + p: False for p in
                               ("school", "clinic", "granary", "watchtower")})
    namespace = {"store": state}
    # Execute the real project's multiplier and diminishing-return definitions.
    source = (ROOT / "game/difficulty.rpy").read_text(encoding="utf-8")
    start = source.index("    def get_difficulty_multiplier(delta):")
    end = source.index("    def _difficulty_adjusted_stat_value", start)
    namespace.update(persistent=SimpleNamespace(difficulty=difficulty),
                     _difficulty_config={
                         "easy": {"positive": 1.5, "negative": 0.5},
                         "normal": {"positive": 1, "negative": 1},
                         "hard": {"positive": .7, "negative": 1.5}})
    exec(textwrap.dedent(source[start:end]), namespace)

    def change_stat(name, delta):
        adjusted = namespace["get_difficulty_multiplier"](delta)
        if adjusted == 0 and delta != 0:
            adjusted = 1 if delta > 0 else -1
        old = getattr(state, name)
        adjusted = namespace["_diminishing_returns"](old, adjusted)
        setattr(state, name, max(0, min(100, old + adjusted)))

    namespace["change_stat"] = change_stat
    for field, fn in [("education", "change_education"), ("health", "change_health"),
                      ("prosperity", "change_prosperity"),
                      ("infrastructure", "change_infrastructure")]:
        def change(delta, name="governance_" + field):
            setattr(state, name, max(0, min(100, getattr(state, name) + delta)))
        namespace[fn] = change
    body = (ROOT / "game/governance.rpy").read_text(encoding="utf-8").split("## Chapter-end estate orders.", 1)[1].split("\nlabel estate_legacy_building", 1)[0]
    python_source = body.split("init python:\n", 1)[1].split("\nscreen estate_choice", 1)[0]
    python_source = "\n".join(line for line in python_source.splitlines()
                              if not line.startswith("#"))
    exec(textwrap.dedent(python_source), namespace)
    return state, SimpleNamespace(**namespace)


class ConstructionTests(unittest.TestCase):
    def test_three_orders_finish_in_following_chapters(self):
        s, api = load_runtime()
        for chapter, project in enumerate(("granary", "clinic", "school"), 1):
            self.assertTrue(api.estate_place_order(chapter, project))
            self.assertFalse(getattr(s, "built_" + project))
            self.assertEqual(api.estate_complete_orders(chapter), ())
            self.assertEqual(api.estate_enter_chapter(chapter + 1), (project,))
            self.assertTrue(getattr(s, "built_" + project))
        self.assertEqual(s.wealth, 31)
        self.assertEqual(api.estate_available_projects(4), ())
        self.assertFalse(s.built_watchtower)

    def test_reentering_cannot_double_charge_or_reward(self):
        s, api = load_runtime()
        self.assertTrue(api.estate_place_order(1, "clinic"))
        self.assertFalse(api.estate_place_order(1, "granary"))
        self.assertEqual(s.wealth, 37)
        api.estate_enter_chapter(2)
        after = copy.deepcopy(vars(s))
        for _ in range(3):
            api.estate_enter_chapter(2)
            api.estate_finale_snapshot()
        self.assertEqual(vars(s), after)

    def test_budget_matches_all_difficulties(self):
        for difficulty, cost in (("easy", 1), ("normal", 3), ("hard", 4)):
            with self.subTest(difficulty=difficulty):
                s, api = load_runtime(difficulty, cost - 1)
                self.assertEqual(api.estate_build_cost(), cost)
                self.assertFalse(api.estate_place_order(1, "school"))
                self.assertEqual(s.estate_orders, {})
                s.wealth = cost
                self.assertTrue(api.estate_place_order(1, "school"))
                self.assertEqual(s.wealth, 0)

    def test_skip_is_final_and_free(self):
        s, api = load_runtime(wealth=0)
        self.assertTrue(api.estate_place_order(1, None))
        self.assertFalse(api.estate_place_order(1, "school"))
        self.assertEqual(api.estate_enter_chapter(2), ())
        self.assertEqual(s.wealth, 0)

    def test_unknown_project_and_invalid_round_are_rejected(self):
        s, api = load_runtime()
        before = copy.deepcopy(vars(s))
        for round_id, project in ((0, "school"), (4, "clinic"), (5, None),
                                  (1, "castle")):
            self.assertFalse(api.estate_place_order(round_id, project))
        self.assertEqual(vars(s), before)

    def test_pending_order_blocks_another_build(self):
        s, api = load_runtime()
        api.estate_place_order(1, "school")
        self.assertFalse(api.estate_place_order(2, "clinic"))
        self.assertEqual(s.wealth, 37)

    def test_legacy_buildings_are_not_granted_again(self):
        s, api = load_runtime()
        s.built_clinic = True
        before = s.governance_health
        self.assertEqual(api.estate_enter_chapter(3), ())
        self.assertFalse(api.estate_place_order(1, "school"))
        self.assertFalse(api.estate_place_order(2, "school"))
        self.assertNotIn("clinic", api.estate_available_projects(3))
        self.assertEqual(s.governance_health, before)
        self.assertTrue(api.estate_place_order(3, "school"))

    def test_external_completion_does_not_duplicate_effects(self):
        s, api = load_runtime()
        api.estate_place_order(1, "clinic")
        s.built_clinic = True
        self.assertEqual(api.estate_enter_chapter(2), ())
        self.assertEqual(s.governance_health, 50)

    def test_preparation_requires_its_facility_and_is_single_choice(self):
        s, api = load_runtime()
        self.assertFalse(api.estate_choose_preparation("medicine"))
        s.built_granary = True
        self.assertEqual(api.estate_available_preparations(), ("supplies",))
        self.assertTrue(api.estate_choose_preparation("supplies"))
        self.assertFalse(api.estate_choose_preparation("skip"))
        self.assertEqual(api.estate_available_preparations(), ())

    def test_no_facility_can_skip_preparation(self):
        s, api = load_runtime()
        self.assertTrue(api.estate_choose_preparation("skip"))
        self.assertEqual(s.estate_preparation, "skip")

    def test_save_roundtrip_preserves_pending_and_settled_receipts(self):
        import pickle
        s, api = load_runtime()
        api.estate_place_order(1, "watchtower")
        pending = pickle.loads(pickle.dumps(vars(s)))
        api.estate_enter_chapter(2)
        settled = copy.deepcopy(vars(s))
        s.__dict__.update(pending)
        api.estate_enter_chapter(2)
        self.assertEqual(vars(s), settled)

    def test_all_219_valid_paths_preserve_three_build_limit(self):
        import itertools
        count = 0
        for difficulty in ("easy", "normal", "hard"):
            for picks in itertools.product((None, "school", "clinic", "granary", "watchtower"), repeat=3):
                projects = [p for p in picks if p is not None]
                if len(set(projects)) != len(projects):
                    continue
                s, api = load_runtime(difficulty, wealth=100)
                for chapter, pick in enumerate(picks, 1):
                    self.assertTrue(api.estate_place_order(chapter, pick))
                    api.estate_enter_chapter(chapter + 1)
                before = copy.deepcopy(vars(s))
                snapshot = api.estate_finale_snapshot()
                self.assertEqual(set(snapshot["built"]), set(projects))
                self.assertLessEqual(len(snapshot["built"]), 3)
                self.assertEqual(s.wealth, 100 - api.estate_build_cost() * len(projects))
                self.assertEqual(vars(s), before)
                count += 1
        self.assertEqual(count, 219)


    def test_preparation_pays_once_and_respects_real_difficulty(self):
        for action, facility, stat in (("supplies", "granary", "wealth"),
                                      ("medicine", "clinic", "loyalty"),
                                      ("sentries", "watchtower", "power"),
                                      ("registers", "school", "intrigue")):
            for difficulty in ("easy", "normal", "hard"):
                with self.subTest(action=action, difficulty=difficulty):
                    s, api = load_runtime(difficulty)
                    setattr(s, "built_" + facility, True)
                    self.assertTrue(api.estate_choose_preparation(action))
                    old = getattr(s, stat)
                    expected = api._diminishing_returns(old, api.get_difficulty_multiplier(3))
                    self.assertEqual(api.estate_settle_preparation(), action)
                    self.assertEqual(getattr(s, stat), old + expected)
                    after = copy.deepcopy(vars(s))
                    self.assertIsNone(api.estate_settle_preparation())
                    self.assertEqual(vars(s), after)

    def test_skipping_preparation_never_grants_bonus(self):
        s, api = load_runtime()
        api.estate_choose_preparation("skip")
        before = copy.deepcopy(vars(s))
        self.assertIsNone(api.estate_settle_preparation())
        self.assertEqual(vars(s), before)

    def test_chapter_calls_preserve_crisis_order_and_old_return_names(self):
        ch2 = (ROOT / "game/chapter2.rpy").read_text(encoding="utf-8")
        ch3 = (ROOT / "game/chapter3.rpy").read_text(encoding="utf-8")
        ch4 = (ROOT / "game/chapter4.rpy").read_text(encoding="utf-8")
        self.assertLess(ch2.index("call estate_chapter_completion(2)"), ch2.index("call gov_famine_crisis"))
        self.assertLess(ch3.index("call estate_chapter_completion(3)"), ch3.index("call gov_plague"))
        self.assertGreater(ch4.index("call estate_chapter_completion(4)"), ch4.index("label ch4_end:"))
        self.assertLess(ch4.index("call estate_chapter_completion(4)"), ch4.index("call estate_prepare_for_war"))
        for n, src in ((2, ch2), (3, ch3)):
            self.assertNotIn(f"call gov_building({n})", src)
            self.assertIn(f"from _call_gov_build{n}", src)
        for n, name, target in ((1, "script.rpy", "call southern_arc"),
                                (2, "chapter2.rpy", "jump chapter3_start"),
                                (3, "chapter3.rpy", "jump chapter4_start")):
            src = (ROOT / "game" / name).read_text(encoding="utf-8")
            self.assertEqual(src.count(f"call estate_choose_building({n})"), 1)
            self.assertLess(src.index(f"call estate_choose_building({n})"), src.index(target))
        self.assertNotIn("call estate_choose_building", (ROOT / "game/chapter5.rpy").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
