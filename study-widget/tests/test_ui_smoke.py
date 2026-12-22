"""Interactive smoke tests (off-screen) on a COPY of the plan."""
import datetime as dt
import os
import re
import shutil
import sys
import tempfile
import time
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("QT_QPA_FONTDIR", "C:/Windows/Fonts")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

from PySide6.QtCore import QPoint, Qt  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

from app import Widget  # noqa: E402
from plan_model import Plan  # noqa: E402
from store import Store  # noqa: E402
from week_view import SectionBlock, WeekRow  # noqa: E402

REAL = os.path.join(os.path.dirname(os.path.dirname(HERE)), "START HERE - My 6-Month Plan.md")
app = QApplication.instance() or QApplication(sys.argv)


def lines(path):
    with open(path, encoding="utf-8") as f:
        return f.read().splitlines()


class Smoke(unittest.TestCase):
    def make(self, day, discreet=False):
        self.tmp = tempfile.mkdtemp()
        self.path = os.path.join(self.tmp, "plan.md")
        with open(REAL, encoding="utf-8", newline="") as f:
            text = f.read().replace("- [x] ", "- [ ] ")      # start every test from a clean plan
        with open(self.path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        store = Store(os.path.join(self.tmp, "state.json"))
        store.data["settings"]["mission_hidden"] = discreet
        self.w = Widget(Plan(self.path), store, day, tray=False)
        self.w.color_picker = lambda item: "yellow"
        self.w.show()
        QTest.qWait(50)
        return self.w

    def tearDown(self):
        self.w.pill.close()
        self.w.close()
        self.w.deleteLater()
        QTest.qWait(20)
        shutil.rmtree(self.tmp, ignore_errors=True)

    def rows(self):
        return [r for r in self.w.findChildren(WeekRow) if not r.isHidden()]

    def row(self, startswith):
        for r in self.rows():
            if r.full_text.startswith(startswith):
                return r
        self.fail(f"no row starting with {startswith!r}: {[r.full_text for r in self.rows()]}")

    def click(self, r):
        self.w.scroll.ensureWidgetVisible(r)
        QTest.qWait(20)
        QTest.mouseClick(r, Qt.LeftButton, Qt.NoModifier, QPoint(20, 12))
        QTest.qWait(50)

    def test_shows_whole_week_in_sections(self):
        self.make(dt.date(2027, 1, 21))                  # Thursday of Week 1
        names = [b.name for b in self.w.findChildren(SectionBlock)]
        self.assertEqual(names[:5], ["LeetCode", "AI", "LLD", "Project", "Interview"])
        self.assertEqual(len(self.rows()), 17)           # every task of the week, not a daily slice
        lc = self.row("LC 217")
        self.assertIn(">217<", lc.main.text())            # the number is shown on its own, in bold colour

    def test_concepts_show_under_learn_tasks(self):
        self.make(dt.date(2027, 1, 21))
        r = self.row("Learn: how an LLM turns text")
        self.assertIsNotNone(r.details_box)
        self.assertFalse(r.details_box.isHidden())
        texts = " ".join(lb.text() for lb in r.details_box.findChildren(type(r.main)))
        self.assertIn("BPE", texts)
        before = lines(self.path)
        inside = r.details_box.geometry().center()
        QTest.mouseClick(r, Qt.LeftButton, Qt.NoModifier, inside)   # reading the concepts must not tick the task
        QTest.qWait(50)
        self.assertEqual(lines(self.path), before)
        QTest.mouseClick(r.toggle, Qt.LeftButton)                   # "Hide topics"
        QTest.qWait(50)
        self.assertTrue(self.row("Learn: how an LLM turns text").details_box.isHidden())

    def test_click_row_flips_exactly_one_line(self):
        self.make(dt.date(2027, 2, 2))
        before = lines(self.path)
        r = next(x for x in self.rows() if not x.full_text.startswith("LC"))
        self.click(r)
        after = lines(self.path)
        diff = [i for i, (a, b) in enumerate(zip(before, after)) if a != b]
        self.assertEqual(len(before), len(after))
        self.assertEqual(len(diff), 1)
        self.assertIn("- [ ] ", before[diff[0]])
        self.assertEqual(before[diff[0]].replace("- [ ] ", "- [x] ", 1), after[diff[0]])

    def test_lc_tick_stores_resolve(self):
        self.make(dt.date(2027, 2, 3))
        self.click(self.row("LC 121"))
        rs = self.w.store.data["resolves"]
        self.assertEqual([(r["lc"], r["color"], r["title"]) for r in rs],
                         [(121, "yellow", "Best Time to Buy and Sell Stock")])
        self.assertTrue(any(ln.startswith("  - [x] LC 121") for ln in lines(self.path)))

    def test_timer_finish_then_pill_ticks_task(self):
        w = self.make(dt.date(2027, 2, 3))
        target = next(s for s, real in w.timer_tasks() if real.startswith("LC 3 "))
        w.timer_page.combo.setCurrentText(target)
        w.timer.task = target
        w.timer.start()
        w.timer.end_ts = time.time() - 1
        w.timer._tick()
        QTest.qWait(50)
        self.assertTrue(w.pill.done_box.isVisible())
        self.assertEqual(w.timer.mode, "break")    # break starts automatically (default on)
        QTest.mouseClick(w.pill.yes, Qt.LeftButton)
        QTest.qWait(50)
        self.assertTrue(any(ln.startswith("  - [x] LC 3 ") for ln in lines(self.path)))
        self.assertEqual(w.store.sessions_on(dt.date(2027, 2, 3))[0], 1)

    def test_drag_on_row_neither_moves_nor_ticks(self):
        w = self.make(dt.date(2027, 2, 3))
        pos = w.pos()
        before = lines(self.path)
        r = self.row("LC 121")
        QTest.mousePress(r, Qt.LeftButton, Qt.NoModifier, QPoint(20, 10))
        QTest.mouseMove(r, QPoint(80, 30))
        QTest.mouseRelease(r, Qt.LeftButton, Qt.NoModifier, QPoint(80, 30))
        QTest.qWait(50)
        self.assertEqual(w.pos(), pos)
        self.assertEqual(lines(self.path), before)

    def test_discreet_mode_masks_job_search_rows(self):
        self.make(dt.date(2027, 1, 12), discreet=True)   # setup week has "Read your Tokyo job contract"
        texts = [r.full_text for r in self.rows()]
        self.assertFalse(any("contract" in t.lower() for t in texts), texts)
        self.assertIn("Personal task", texts)

    def test_discreet_mid_plan_week(self):
        self.make(dt.date(2027, 4, 7), discreet=True)    # Week 12
        texts = [r.full_text for r in self.rows()]
        names = [b.name for b in self.w.findChildren(SectionBlock)]
        self.assertIn("Practice", names)
        self.assertNotIn("Interview", names)
        self.assertFalse(any(re.search(r"live loops|mock #|apply wave|debrief", t, re.I) for t in texts), texts)
        self.assertTrue(any("Ticketmaster" in t for t in texts), texts)   # a study row with a "Hello Interview" link stays
        self.assertTrue(any(t == "Practice session" for t in texts))

    def test_week_browsing(self):
        w = self.make(dt.date(2027, 1, 21))
        w.set_offset(1)
        self.assertTrue(any(r.full_text.startswith("LC 125") for r in self.rows()))   # Week 2: two pointers
        w.set_offset(0)
        self.assertTrue(any(r.full_text.startswith("LC 217") for r in self.rows()))


if __name__ == "__main__":
    unittest.main()
