# Study plan desktop widget

A small (340 × 520) Windows desktop widget for `START HERE - My 6-Month Plan.md` (one folder up).

## Start it

Double-click **`Start widget.cmd`**. The first run sets up Python and Qt in `%LOCALAPPDATA%\study-widget\venv`, outside OneDrive, which takes a few minutes. The card appears in the top-right corner, with a blue ring icon in the system tray. Only one copy runs at a time.

**Move it:** drag the **top header** (week title). Clicking tasks never moves it.

## What it shows

The **whole current week**, not a daily slice: "Week 1", the dates and topics, one progress bar ("4 of 17 done · 4 days left"), then one section per area, each with its own colour and icon:

- **LeetCode:** each problem starts with its number in bold (e.g. **217** Contains Duplicate). The bonus problems are listed underneath in grey.
- **AI, LLD, HLD, Project, Interview** (shown as "Practice" in discreet mode).
- **Topics to read:** the indented `  - ` lines under a task in the plan (for example the concepts under "Learn: how an LLM turns text into the next token") appear as a bullet list under that task. They're open for tasks you haven't done; "Hide topics" / "Show N topics to read" toggles them. Clicking the topics never ticks the task.
- **Re-solve today:** when you tick a LeetCode problem, pick green, yellow or red. It comes back as a soft red card at the top on the plan's schedule (red: days 1, 4, 11, 30; yellow: days 3, 14; green: day 7). Click it to mark "Solved it again" or "Couldn't: start over".
- **Sunday check:** the week's end-of-week question, at the bottom.

Click a task (or its circle) to tick it. Use ⋯ → **Previous week / Next week** to see other weeks, for example to tick last weekend's work on Monday.

**Discreet mode** (on by default; ⋯ menu) is for the office laptop. It masks job-search tasks, such as applying, contracts and salary, as "Personal task", and hides their topics. That includes the timer and notifications.

**Timer:** 25 minutes by default, with presets and ±5. **Pop out mini timer** gives a small pill that stays on top of other windows. When time is up it plays a sound, starts a 5-minute break and asks "Finished …? Yes, tick it".

Ticking writes `[x]` into the plan file with a safe atomic write. Editing the plan by hand also works: the widget reloads automatically.

## Settings (⋯ button)

- Keep on the desktop (behind windows) or on top
- Discreet mode
- **Start with Windows** (off by default; adds a shortcut to your Startup folder)
- Open or reload the plan, hide (double-click the tray icon to show again), quit

## Files

| File | What |
|---|---|
| `app.py` | Card, week view, tray, settings, discreet mode |
| `week_view.py` | The week view's pieces: section icons, task rows with topics, re-solve card, Sunday check |
| `plan_model.py` | Reads the plan (tasks, topics, bonus problems, Sunday check), works out the week, ticks boxes |
| `store.py` | Local data the plan can't hold (re-solves, tick dates, timer sessions, settings), saved in `data/state.json`, which is not committed |
| `timer.py` | Timer engine (wall clock, so it survives sleep), timer page, mini pill |
| `ui_parts.py` | Shared painted pieces: progress bar, tick circle, icon buttons, timer parts |
| `tests/` | `test_plan_model.py` (parser and store) and `test_ui_smoke.py` (whole week shown, topics, clicks, ticks, timer, drag, discreet, week browsing), both run on a copy of the plan. `sweep.py` lists anything the parser misses |

Run the tests: `%LOCALAPPDATA%\study-widget\venv\Scripts\python.exe -m unittest discover -s tests`

Preview a date: `...\python.exe app.py --plan copy.md --data tmp.json --today 2027-02-03 --screenshot out.png` (add `--tab timer`, `pill` or `scrolled`)
