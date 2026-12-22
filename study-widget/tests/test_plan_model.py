"""Tests against a COPY of the real plan file (the real file is never modified)."""
import datetime as dt
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

from plan_model import Plan, BLOCK_21_24  # noqa: E402
from store import Store  # noqa: E402

REAL = os.path.join(os.path.dirname(os.path.dirname(HERE)), "START HERE - My 6-Month Plan.md")


class PlanTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.path = os.path.join(self.tmp, "plan.md")
        shutil.copyfile(REAL, self.path)
        self.plan = Plan(self.path)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_all_weeks_parsed(self):
        for n in list(range(0, 21)) + [BLOCK_21_24]:
            self.assertIn(n, self.plan.weeks, f"week {n} missing")
            self.assertTrue(self.plan.weeks[n].items, f"week {n} has no items")

    def test_week_categories(self):
        w1 = self.plan.weeks[1]
        self.assertEqual(len(w1.by_category("DSA")), 6)
        self.assertTrue(w1.by_category("AI"))
        self.assertTrue(w1.by_category("LLD"))
        self.assertEqual(w1.header_for("DSA"), "Arrays & Hashing")
        w3 = self.plan.weeks[3]
        self.assertEqual([i.lc for i in w3.by_category("DSA")], [121, 3, 424, 560, 1423])
        w19 = self.plan.weeks[19]
        self.assertEqual(len(w19.by_category("DSA")), 3)
        self.assertEqual(len(w19.by_category("Interview")), 1)
        self.assertEqual(len(self.plan.weeks[7].by_category("HLD")), 2)

    def test_stories(self):
        self.assertEqual(len(self.plan.stories), 10)

    def test_dates(self):
        self.assertEqual(Plan.phase(dt.date(2026, 12, 22)), "before")
        self.assertEqual(Plan.phase(dt.date(2027, 1, 12)), "setup")
        self.assertEqual(Plan.week_number(dt.date(2027, 2, 3)), 3)
        self.assertEqual(Plan.week_number(dt.date(2027, 6, 30)), 24)
        self.assertEqual(self.plan.week_for(dt.date(2027, 6, 30)).number, BLOCK_21_24)
        self.assertEqual(self.plan.week_for(dt.date(2026, 12, 22)).number, 0)

    def test_today_wednesday_week3(self):
        items = self.plan.today_items(dt.date(2027, 2, 3))
        self.assertEqual([i.lc for i in items], [121, 3, 424])
        self.assertEqual(self.plan.today_items(dt.date(2027, 2, 5)), [])  # Friday = rest

    def test_write_back_roundtrip(self):
        item = self.plan.weeks[3].by_category("DSA")[0]
        with open(self.path, "rb") as f:
            before = f.read()
        self.assertTrue(self.plan.set_checked(item, True))
        new = self.plan.weeks[3].by_category("DSA")[0]
        self.assertTrue(new.checked)
        self.assertEqual([i.lc for i in self.plan.today_items(dt.date(2027, 2, 3))], [3, 424, 560])
        self.assertTrue(self.plan.set_checked(new, False))
        with open(self.path, "rb") as f:
            self.assertEqual(f.read(), before)   # byte-identical after undo

    def test_write_back_after_file_edit(self):
        item = self.plan.weeks[3].by_category("DSA")[1]
        with open(self.path, "r", encoding="utf-8", newline="") as f:
            text = f.read()
        with open(self.path, "w", encoding="utf-8", newline="") as f:
            f.write("extra line\n" + text)     # line numbers shift
        self.assertTrue(self.plan.set_checked(item, True))
        self.assertTrue(self.plan.weeks[3].by_category("DSA")[1].checked)

    def test_stats(self):
        s = self.plan.stats(dt.date(2027, 2, 3))
        self.assertEqual(s["apply_days"], 40)
        self.assertEqual(s["next_checkpoint"], (1, 25))
        self.assertEqual(s["stories_total"], 10)
        self.assertGreater(s["project_total"], 5)


class StoreTests(unittest.TestCase):
    def test_resolve_schedule(self):
        tmp = tempfile.mkdtemp()
        try:
            st = Store(os.path.join(tmp, "s.json"))
            d = dt.date(2027, 1, 25)
            st.add_resolve(11, "Container With Most Water", "red", d)
            st.add_resolve(49, "Group Anagrams", "yellow", d)
            self.assertEqual([r["lc"] for r, _, _ in st.resolves_due(d + dt.timedelta(days=1))], [11])
            st.resolve_pass(11)
            self.assertEqual([r["lc"] for r, _, _ in st.resolves_due(d + dt.timedelta(days=3))], [49])
            st.resolve_fail(49, d + dt.timedelta(days=3))
            r49 = [r for r in st.data["resolves"] if r["lc"] == 49][0]
            self.assertEqual((r49["color"], r49["step"]), ("red", 0))
            st2 = Store(os.path.join(tmp, "s.json"))   # persisted
            self.assertEqual(len(st2.data["resolves"]), 2)
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
