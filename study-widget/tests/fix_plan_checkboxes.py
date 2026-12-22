"""One-off: give checkbox-less LLD/HLD drill lines a checkbox so the widget can track them.

Usage: python fix_plan_checkboxes.py PLAN.md [--apply]
Only touches bold category lines that carry their own task text (e.g. '**LLD: Drill 5 (...)**: 90 min ...')
and have no checkbox item under them.
"""
import io
import re
import sys

path = sys.argv[1]
apply = "--apply" in sys.argv
text = io.open(path, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in text else "\n"
lines = text.split(nl)
cat_re = re.compile(r"^(- )?(\*\*(?:🚀 )?(?:LLD|HLD)\b[^*]*\*\*)(.*)$")
changed = []
for i, ln in enumerate(lines):
    m = cat_re.match(ln)
    if not m:
        continue
    trailing = m.group(3).strip(" :")
    if not trailing and not re.search(r"\((?:\[|Drill|Design)|Drill \d|Design #", m.group(2)):
        continue
    # does a checkbox follow before the next blank line?
    j, has_box = i + 1, False
    while j < len(lines) and lines[j].strip():
        if re.match(r"^(- )?\*\*", lines[j]):      # next section starts
            break
        if re.match(r"^\s*- \[[ xX]\] ", lines[j]):
            has_box = True
            break
        j += 1
    if has_box:
        continue
    new = "- [ ] " + m.group(2) + m.group(3)
    changed.append((i + 1, ln, new))
    lines[i] = new
for n, old, new in changed:
    print(f"line {n}:\n  - {old[:110]}\n  + {new[:110]}")
print(f"{len(changed)} line(s)")
if apply and changed:
    io.open(path, "w", encoding="utf-8", newline="").write(nl.join(lines))
    print("applied")
