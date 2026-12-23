"""Arithmetic tests with invented IDs. No model outputs are used."""

import unittest
from pathlib import Path

from score import coverage, read, score


class CoverageTest(unittest.TestCase):
    def test_synthetic_demo(self):
        root = Path(__file__).parent
        results = score(read(root / "targets.json"), read(root / "demo/order.json"),
                        read(root / "demo/judgments.json"))
        self.assertEqual(results, {"sop": {"freshness": 3}, "mop": {"membership": 5},
                                   "eop": {"ownership": 6}})
        self.assertEqual(coverage([3, 5, 6, None]), (1, 2, 3))

    def test_short_and_empty_lists(self):
        targets = {"a": ["x", "y"], "b": ["z"]}
        order = {"a": ["K"], "b": []}
        judgments = {"a": {"x": [["K"]], "y": []}, "b": {"z": []}}
        self.assertEqual(score(targets, order, judgments),
                         {"a": {"x": 1, "y": None}, "b": {"z": None}})

    def test_reject_invalid_coverage_inputs(self):
        for items, answers in [(["K", "K"], {"x": []}), (["K"], {}),
                               (["K"], {"x": [["A"]]}), (["K"], {"x": [[]]})]:
            with self.subTest(items=items, answers=answers), self.assertRaises(ValueError):
                score({"a": ["x"]}, {"a": items}, {"a": answers})


if __name__ == "__main__":
    unittest.main()
