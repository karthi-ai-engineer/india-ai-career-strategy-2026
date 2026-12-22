"""Local sidecar data the plan file can't hold: re-solve schedule, tick dates, timer sessions, settings.

Saved as JSON in study-widget/data/state.json (never committed).
"""
from __future__ import annotations

import datetime as dt
import json
import os
import tempfile

# Re-solve offsets (days) from the plan's §3 schedule.
SCHEDULE = {
    "red": [(1, "re-code"), (4, "re-code"), (11, "re-code"), (30, "say it")],
    "yellow": [(3, "re-code"), (14, "say it")],
    "green": [(7, "say it")],
}

DEFAULTS = {
    "resolves": [],          # {lc, title, color, base, step}
    "activity": {},          # "YYYY-MM-DD": ticks that day
    "daily": {},             # "YYYY-MM-DD": ["cards", ...] daily repeat tasks done
    "weekly": {},            # "YYYY-Www": ["review", "block:<raw>", ...]
    "sessions": [],          # {date, mins, task}
    "settings": {"mission_hidden": True, "layer": "desktop", "autostart": False,
                 "pos": None, "pill_pos": None, "break_on": True, "sound_on": True},
}


class Store:
    def __init__(self, path: str):
        self.path = path
        self.data = json.loads(json.dumps(DEFAULTS))
        if os.path.exists(path):
            try:
                with open(path, encoding="utf-8") as f:
                    saved = json.load(f)
                for k, v in saved.items():
                    if k == "settings":
                        self.data["settings"].update(v)
                    else:
                        self.data[k] = v
            except (OSError, ValueError):
                pass

    def save(self) -> None:
        folder = os.path.dirname(self.path)
        os.makedirs(folder, exist_ok=True)
        fd, tmp = tempfile.mkstemp(prefix=".state-", suffix=".tmp", dir=folder)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(self.data, f, indent=1)
        os.replace(tmp, self.path)

    # ---------- settings ----------
    def get(self, key, default=None):
        return self.data["settings"].get(key, default)

    def set(self, key, value) -> None:
        self.data["settings"][key] = value
        self.save()

    # ---------- activity (drives the Mon-Sun dots) ----------
    def log_tick(self, day: dt.date) -> None:
        k = day.isoformat()
        self.data["activity"][k] = self.data["activity"].get(k, 0) + 1
        self.save()

    def active_on(self, day: dt.date) -> bool:
        return self.data["activity"].get(day.isoformat(), 0) > 0

    # ---------- daily / weekly repeating tasks ----------
    def daily_done(self, day: dt.date, key: str) -> bool:
        return key in self.data["daily"].get(day.isoformat(), [])

    def set_daily(self, day: dt.date, key: str, done: bool) -> None:
        lst = self.data["daily"].setdefault(day.isoformat(), [])
        if done and key not in lst:
            lst.append(key)
        if not done and key in lst:
            lst.remove(key)
        self.save()

    @staticmethod
    def week_key(day: dt.date) -> str:
        y, w, _ = day.isocalendar()
        return f"{y}-W{w:02d}"

    def weekly_done(self, day: dt.date, key: str) -> bool:
        return key in self.data["weekly"].get(self.week_key(day), [])

    def set_weekly(self, day: dt.date, key: str, done: bool) -> None:
        lst = self.data["weekly"].setdefault(self.week_key(day), [])
        if done and key not in lst:
            lst.append(key)
        if not done and key in lst:
            lst.remove(key)
        self.save()

    # ---------- re-solves ----------
    def add_resolve(self, lc: int, title: str, color: str, day: dt.date) -> None:
        self.remove_resolve(lc, save=False)
        self.data["resolves"].append({"lc": lc, "title": title, "color": color,
                                      "base": day.isoformat(), "step": 0})
        self.save()

    def remove_resolve(self, lc: int, save: bool = True) -> None:
        self.data["resolves"] = [r for r in self.data["resolves"] if r["lc"] != lc]
        if save:
            self.save()

    @staticmethod
    def next_due(r: dict) -> tuple[dt.date, str] | None:
        sched = SCHEDULE[r["color"]]
        if r["step"] >= len(sched):
            return None
        off, how = sched[r["step"]]
        return dt.date.fromisoformat(r["base"]) + dt.timedelta(days=off), how

    def resolves_upcoming(self) -> list[tuple[dict, dt.date, str]]:
        out = []
        for r in self.data["resolves"]:
            nd = self.next_due(r)
            if nd:
                out.append((r, nd[0], nd[1]))
        return sorted(out, key=lambda x: x[1])

    def resolves_due(self, today: dt.date) -> list[tuple[dict, dt.date, str]]:
        return [x for x in self.resolves_upcoming() if x[1] <= today]

    def resolve_pass(self, lc: int) -> None:
        for r in self.data["resolves"]:
            if r["lc"] == lc:
                r["step"] += 1
        self.save()

    def resolve_fail(self, lc: int, today: dt.date) -> None:
        for r in self.data["resolves"]:
            if r["lc"] == lc:
                r.update(color="red", base=today.isoformat(), step=0)
        self.save()

    # ---------- timer sessions ----------
    def log_session(self, day: dt.date, mins: int, task: str) -> None:
        self.data["sessions"].append({"date": day.isoformat(), "mins": mins, "task": task})
        self.save()

    def sessions_on(self, day: dt.date) -> tuple[int, int]:
        s = [x for x in self.data["sessions"] if x["date"] == day.isoformat()]
        return len(s), sum(x["mins"] for x in s)
