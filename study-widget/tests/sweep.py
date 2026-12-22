"""Diagnostic: list bold headers the parser doesn't recognise and empty categories, week by week."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from plan_model import CATEGORIES, Plan, _CAT_RE, _END_RE  # noqa: E402

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(HERE)),
                                                           "START HERE - My 6-Month Plan.md")
plan = Plan(path)
lines = open(path, encoding="utf-8").read().splitlines()
week = None
for ln in lines:
    m = re.match(r"^### Weeks? (\d+)", ln)
    if m:
        week = int(m.group(1))
        continue
    if ln.startswith("## ") and not ln.startswith("## PHASE"):
        week = None
    if week and re.match(r"^(- )?\*\*", ln) and not _CAT_RE.match(ln) and not _END_RE.match(ln):
        print(f"W{week:>2} UNMATCHED: {ln[:90]}")
    if week and _CAT_RE.match(ln) and re.search(r"\*\*[^*]*\S", ln.split("**", 2)[-1] if ln.count("**") >= 2 else ""):
        pass
for n in sorted(plan.weeks):
    w = plan.weeks[n]
    empty = [c for c in CATEGORIES if not w.by_category(c)] if n else []
    counts = {c: len(w.by_category(c)) for c in CATEGORIES}
    print(f"W{n:>2} {counts}  empty={empty}")
