import json
import unittest
from pathlib import Path

from src.tasks.cultivation_goal.flow_weekly import weekly_targets


class WeeklyTargetsTest(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).resolve().parents[1] / "assets/game/weeklyboss_item/boss_names.json"
        self.names = json.loads(path.read_text(encoding="utf-8-sig"))
        self.available = sorted(self.names)
        self.sources = {"a": "贵腐巢母", "b": "讨债人", "c": "贵腐巢母"}

    def resolve(self, *labels):
        return weekly_targets(labels, self.sources, self.available, self.names)

    def test_selected_row_beats_catalog_order(self):
        self.assertEqual(self.resolve("a"), ["Hollowflower Seeds"])
        self.assertEqual(self.resolve("b"), ["Eternal Memory"])

    def test_priority_uses_row_order_without_duplicates(self):
        self.assertEqual(self.resolve("a", "b", "c"), ["Hollowflower Seeds", "Eternal Memory"])

    def test_missing_or_ambiguous_never_falls_back_to_first(self):
        self.assertEqual(self.resolve(), [])
        self.assertEqual(self.resolve("a", "unknown"), [])
        self.available.remove("Hollowflower Seeds")
        self.assertEqual(self.resolve("a"), [])
        self.names["Eternal Memory"]["zh_CN"] = "贵腐巢母"
        self.available.append("Hollowflower Seeds")
        self.assertEqual(self.resolve("a"), [])
