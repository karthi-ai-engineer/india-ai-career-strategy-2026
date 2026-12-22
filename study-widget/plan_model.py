"""Reads the START HERE plan file, works out "this week" and "today", and ticks boxes back into it.

The markdown file is the single source of truth for done / not done.
"""
from __future__ import annotations

import datetime as dt
import os
import re
import tempfile
import time
from dataclasses import dataclass, field

PLAN_START = dt.date(2027, 1, 18)          # Monday of Week 1
SETUP_START = dt.date(2027, 1, 11)         # Setup week
PLAN_END = dt.date(2027, 7, 4)             # Sunday of Week 24
APPLY_DATE = dt.date(2027, 3, 15)          # Week 9: start applying
CHECKPOINTS = [(1, dt.date(2027, 2, 28)), (2, dt.date(2027, 3, 28)),
               (3, dt.date(2027, 4, 25)), (4, dt.date(2027, 6, 6))]
BLOCK_21_24 = 21                           # weeks 21-24 share one checklist in the file

CATEGORIES = ["DSA", "AI", "LLD", "HLD", "Project", "Interview"]

_CHECK_RE = re.compile(r"^(\s*)- \[( |x|X)\] (.+?)\s*$")
_WEEK_RE = re.compile(r"^### Week (\d+) · (.+)$")
_BLOCK_RE = re.compile(r"^### Weeks 21")
_CAT_RE = re.compile(r"^(?:- )?\*\*(?:🚀 )?(DSA|AI|LLD|HLD|Project|Interview|SQL/CS)\b([^*]*)\*\*")
_ITEM_HEAD_RE = re.compile(r"^\*\*(?:🚀 )?(DSA|AI|LLD|HLD|Project|Interview)\b([^*]*)\*\*")
_END_RE = re.compile(r"^\*\*(End-of-week check|✅)")
_LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)")
_LC_RE = re.compile(r"^LC (\d+)\b")
_MIXED_RE = re.compile(r"(\d+) timed mixed sets?")
_DETAIL_RE = re.compile(r"^(\s+)- (?!\[[ xX]\] )(.+?)\s*$")
_BONUS_RE = re.compile(r"^- \*Bonus")
_CHECKQ_RE = re.compile(r"^\*\*End-of-week check:\*\*\s*(.+)$")


def clean(md: str) -> str:
    """Markdown → plain display text."""
    s = _LINK_RE.sub(r"\1", md)
    s = s.replace("**", "").replace("`", "")
    s = re.sub(r"(?<!\w)\*(?!\s)([^*]+?)\*(?!\w)", r"\1", s)
    s = s.replace("†", "").strip()
    return re.sub(r"\s{2,}", " ", s)


@dataclass
class Item:
    line_no: int
    raw: str                 # text after "[ ] ", markdown kept
    checked: bool
    category: str | None
    week: int                # 0 = setup, 1..20, 21 = weeks 21-24 block, -1 = stories
    indent: str = ""
    details: list[str] = field(default_factory=list)   # indented "  - " lines under the task (concepts to read)

    @property
    def text(self) -> str:
        return clean(self.raw)

    @property
    def url(self) -> str | None:
        m = _LINK_RE.search(self.raw)
        return m.group(2) if m else None

    @property
    def lc(self) -> int | None:
        m = _LC_RE.match(self.text)
        return int(m.group(1)) if m else None

    @property
    def title(self) -> str:
        """Display text without the "LC 123" prefix for LeetCode items."""
        return self.text.split(" ", 2)[2] if self.lc is not None and len(self.text.split(" ", 2)) > 2 else self.text

    @property
    def key(self) -> str:
        return f"{self.week}:{self.raw}"


@dataclass
class Section:
    category: str
    header: str
    items: list[Item] = field(default_factory=list)
    bonus: list[int] = field(default_factory=list)     # "Bonus (only if time)" LeetCode numbers


@dataclass
class Week:
    number: int
    title: str
    sections: list[Section] = field(default_factory=list)
    check: str = ""                                     # "End-of-week check" question

    @property
    def items(self) -> list[Item]:
        return [i for s in self.sections for i in s.items]

    def by_category(self, cat: str) -> list[Item]:
        return [i for s in self.sections if s.category == cat for i in s.items]

    def header_for(self, cat: str) -> str:
        for s in self.sections:
            if s.category == cat and s.header:
                return s.header
        return ""


def _infer_category(text: str) -> str:
    t = text.lower()
    if "lld" in t and "hld" in t:
        return "LLD"
    for cat, words in (("DSA", ("dsa", "lc ", "problem", "re-solve", "mixed set")),
                       ("HLD", ("hld",)), ("LLD", ("lld", "machine coding")),
                       ("AI", ("ai design", "ai mock", " ai ")),
                       ("Interview", ("debrief", "offer", "interview", "story", "stories", "apply", "resume", "mock"))):
        if any(w in " " + t for w in words):
            return cat
    return "Interview"


class Plan:
    def __init__(self, path: str):
        self.path = path
        self.mtime = 0.0
        self.weeks: dict[int, Week] = {}
        self.stories: list[Item] = []
        self.load()

    # ---------- parsing ----------
    def load(self) -> None:
        with open(self.path, "rb") as f:
            data = f.read()
        self.mtime = os.path.getmtime(self.path)
        text = data.decode("utf-8-sig")
        lines = text.splitlines()
        weeks: dict[int, Week] = {}
        stories: list[Item] = []
        cur: Week | None = None
        cat: str | None = None
        in_stories = False
        last: Item | None = None             # the task that indented detail lines belong to
        for n, line in enumerate(lines):
            dm = _DETAIL_RE.match(line)
            if dm and last is not None and len(dm.group(1)) > len(last.indent):
                last.details.append(clean(dm.group(2)))
                continue
            if not _CHECK_RE.match(line):
                last = None
            if line.startswith("## "):
                in_stories = line.startswith("## 8.")
                if line.startswith("## 5. Setup week"):
                    cur = weeks.setdefault(0, Week(0, "Setup week"))
                    cur.sections.append(Section("Setup", "Setup week"))
                    cat = "Setup"
                elif not line.startswith("## PHASE"):
                    cur, cat = None, None
                continue
            m = _WEEK_RE.match(line)
            if m:
                num = int(m.group(1))
                title = m.group(2).split(" · ", 1)[1] if " · " in m.group(2) else ""
                cur = weeks.setdefault(num, Week(num, title))
                cat = None
                continue
            if _BLOCK_RE.match(line):
                cur = weeks.setdefault(BLOCK_21_24, Week(BLOCK_21_24, "Maintenance + finals"))
                cat = None
                continue
            if in_stories:
                cm = _CHECK_RE.match(line)
                if cm and re.match(r"\d+\. ", cm.group(3)):
                    stories.append(Item(n, cm.group(3), cm.group(2) != " ", "Interview", -1, cm.group(1)))
                continue
            if cur is None:
                continue
            if _END_RE.match(line):
                em = _CHECKQ_RE.match(line)
                if em:
                    cur.check = clean(em.group(1))
                cat = None
                continue
            if _BONUS_RE.match(line):
                if cur.sections and cur.sections[-1].category == "DSA":
                    cur.sections[-1].bonus = [int(x) for x in re.findall(r"LC (\d+)", line)]
                continue
            cmatch = _CAT_RE.match(line)
            if cmatch:
                cat = cmatch.group(1)
                rest = clean(cmatch.group(2))
                header = rest.split(":", 1)[1].strip(" ·:") if ":" in rest else ""
                header = header[:1].upper() + header[1:]
                if cat != "SQL/CS":
                    cur.sections.append(Section(cat, header))
                continue
            cm = _CHECK_RE.match(line)
            if cm and not cm.group(1):
                hm = _ITEM_HEAD_RE.match(cm.group(3))     # "- [ ] **LLD: Drill 5 (...)**: ..." = header + task
                if hm:
                    cat = hm.group(1)
                    rest = clean(hm.group(2))
                    header = rest.split(":", 1)[1].strip(" ·:") if ":" in rest else ""
                    cur.sections.append(Section(cat, header[:1].upper() + header[1:]))
            if cm:
                raw = cm.group(3)
                c = cat if cat and cat != "SQL/CS" else None
                if c is None or cur.number == BLOCK_21_24:
                    c = "Setup" if cur.number == 0 else _infer_category(clean(raw))
                if not cur.sections or cur.sections[-1].category != c:
                    cur.sections.append(Section(c, ""))
                last = Item(n, raw, cm.group(2) != " ", c, cur.number, cm.group(1))
                cur.sections[-1].items.append(last)
        for w in weeks.values():
            w.sections = [s for s in w.sections if s.items]
        self.weeks, self.stories = weeks, stories

    def reload_if_changed(self) -> bool:
        try:
            m = os.path.getmtime(self.path)
        except OSError:
            return False
        if m != self.mtime:
            self.load()
            return True
        return False

    # ---------- write-back ----------
    def set_checked(self, item: Item, checked: bool) -> bool:
        """Flip one checkbox in the file. Re-reads the file first, so hand edits are never lost."""
        with open(self.path, "rb") as f:
            data = f.read()
        bom = data.startswith(b"\xef\xbb\xbf")
        text = data.decode("utf-8-sig")
        lines = text.splitlines(keepends=True)

        def matches(ln: str) -> bool:
            m = _CHECK_RE.match(ln.rstrip("\r\n"))
            return bool(m) and m.group(3) == item.raw

        idx = item.line_no if item.line_no < len(lines) and matches(lines[item.line_no]) else None
        if idx is None:  # file changed: find the same item text
            hits = [i for i, ln in enumerate(lines) if matches(ln)]
            if not hits:
                return False
            idx = min(hits, key=lambda i: abs(i - item.line_no))
        ln = lines[idx]
        new = re.sub(r"- \[( |x|X)\]", "- [x]" if checked else "- [ ]", ln, count=1)
        if new == ln:
            item.checked = checked
            return True
        lines[idx] = new
        out = "".join(lines).encode("utf-8")
        if bom:
            out = b"\xef\xbb\xbf" + out
        folder = os.path.dirname(os.path.abspath(self.path))
        fd, tmp = tempfile.mkstemp(prefix=".plan-", suffix=".tmp", dir=folder)
        with os.fdopen(fd, "wb") as f:
            f.write(out)
        for attempt in range(5):           # OneDrive can hold the file for a moment
            try:
                os.replace(tmp, self.path)
                break
            except PermissionError:
                time.sleep(0.3 * (attempt + 1))
        else:
            os.remove(tmp)
            return False
        self.load()
        return True

    # ---------- dates ----------
    @staticmethod
    def phase(today: dt.date) -> str:
        if today < SETUP_START:
            return "before"
        if today < PLAN_START:
            return "setup"
        if today > PLAN_END:
            return "after"
        return "active"

    @staticmethod
    def week_number(today: dt.date) -> int:
        """Real week 1..24 (0 before start)."""
        if today < PLAN_START:
            return 0
        return min(24, (today - PLAN_START).days // 7 + 1)

    def week_for(self, today: dt.date) -> Week | None:
        n = self.week_number(today)
        if self.phase(today) in ("before", "setup"):
            return self.weeks.get(0)
        if n >= BLOCK_21_24:
            return self.weeks.get(BLOCK_21_24)
        return self.weeks.get(n)

    @staticmethod
    def week_start(today: dt.date) -> dt.date:
        return today - dt.timedelta(days=today.weekday())

    # ---------- today ----------
    @staticmethod
    def day_categories(today: dt.date, week_no: int) -> list[str]:
        early = week_no <= 6
        return {
            0: ["DSA"],
            1: ["AI", "Interview"],
            2: ["DSA"],
            3: ["LLD" if early else "HLD"],
            4: [],
            5: ["DSA", "LLD", "AI", "Project"],
            6: ["AI", "LLD" if early else "HLD", "Project", "Interview"],
        }[today.weekday()]

    LIMITS = {"DSA": 3, "AI": 3, "LLD": 2, "HLD": 2, "Project": 2, "Interview": 2, "Setup": 10}

    def today_items(self, today: dt.date) -> list[Item]:
        week = self.week_for(today)
        if week is None:
            return []
        if week.number == 0:
            return [i for i in week.items if not i.checked]
        out: list[Item] = []
        for cat in self.day_categories(today, self.week_number(today)):
            open_items = [i for i in week.by_category(cat) if not i.checked]
            out.extend(open_items[: self.LIMITS.get(cat, 2)])
        return out

    def remaining_this_week(self, today: dt.date) -> int:
        week = self.week_for(today)
        return sum(1 for i in week.items if not i.checked) if week else 0

    # ---------- mission stats ----------
    def all_week_items(self) -> list[Item]:
        return [i for n, w in self.weeks.items() if n >= 1 for i in w.items]

    def stats(self, today: dt.date) -> dict:
        items = self.all_week_items()
        done = [i for i in items if i.checked]
        def worth(i: Item) -> int:
            m = _MIXED_RE.search(i.text)
            return 2 * int(m.group(1)) if m else (1 if i.lc else 0)

        problems = sum(worth(i) for i in done)
        problems_total = sum(worth(i) for i in items)
        proj = [i for i in items if i.category == "Project"]
        nxt = next(((n, d) for n, d in CHECKPOINTS if d >= today), None)
        return {
            "plan_pct": round(100 * len(done) / len(items)) if items else 0,
            "problems": problems,
            "problems_target": problems_total,
            "project_done": sum(1 for i in proj if i.checked),
            "project_total": len(proj),
            "stories_done": sum(1 for i in self.stories if i.checked),
            "stories_total": len(self.stories) or 10,
            "apply_days": (APPLY_DATE - today).days,
            "next_checkpoint": (nxt[0], (nxt[1] - today).days) if nxt else None,
            "days_to_start": (PLAN_START - today).days,
        }
