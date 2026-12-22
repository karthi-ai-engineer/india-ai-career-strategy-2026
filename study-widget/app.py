"""Study plan desktop widget: the week view (simple, clean).

Run:  Start widget.cmd
Dev:  python app.py --plan <copy.md> --data <state.json> --today 2027-01-21 [--screenshot out.png --tab week|timer|pill]
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import subprocess
import sys

from PySide6.QtCore import QFileSystemWatcher, QLockFile, QPoint, QRectF, Qt, QTimer
from PySide6.QtGui import QAction, QActionGroup, QColor, QCursor, QIcon, QPainter, QPen, QPixmap
from PySide6.QtWidgets import (QApplication, QFrame, QGraphicsDropShadowEffect, QHBoxLayout, QMenu, QPushButton,
                               QScrollArea, QStackedWidget, QSystemTrayIcon, QVBoxLayout, QWidget)

from plan_model import _LINK_RE, BLOCK_21_24, PLAN_START, Item, Plan, clean
from store import Store
from timer import Pill, TimerModel, TimerPage
from ui_parts import BLUE, Bar, IconButton, font
from week_view import GREY, INK, NoteCard, ResolveCard, SectionBlock, WeekRow, text_label

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PLAN = os.path.join(os.path.dirname(HERE), "START HERE - My 6-Month Plan.md")
DEFAULT_DATA = os.path.join(HERE, "data", "state.json")
CARD_W, CARD_H = 340, 520
STARTUP_LNK = os.path.join(os.environ.get("APPDATA", ""), r"Microsoft\Windows\Start Menu\Programs\Startup",
                           "Study Plan Widget.lnk")
MENU_QSS = ("QMenu { background: white; border: 1px solid #e5e5ea; border-radius: 10px; padding: 6px; }"
            f"QMenu::item {{ padding: 7px 16px; border-radius: 6px; color: {INK}; }}"
            "QMenu::item:selected { background: #f2f2f7; }"
            f"QMenu::item:disabled {{ color: {GREY}; }}"
            "QMenu::separator { height: 1px; background: #e5e5ea; margin: 4px 8px; }")
SCROLL_QSS = ("QScrollArea { background: transparent; border: none; }"
              "QScrollArea > QWidget > QWidget { background: transparent; }"
              "QScrollBar:vertical { width: 6px; background: transparent; margin: 2px 0; }"
              "QScrollBar::handle:vertical { background: #d1d1d6; border-radius: 3px; min-height: 24px; }"
              "QScrollBar::add-line, QScrollBar::sub-line { height: 0; }"
              "QScrollBar::add-page, QScrollBar::sub-page { background: transparent; }")
ORDER = ["Setup", "DSA", "AI", "LLD", "HLD", "Project", "Interview"]
NAMES = {"Setup": "Setup", "DSA": "LeetCode", "AI": "AI", "LLD": "LLD", "HLD": "HLD", "Project": "Project",
         "Interview": "Interview"}

# Words that reveal a job search on a work screen (discreet mode masks these rows).
SENSITIVE = re.compile(r"apply|applying|application|resume|recruiter|referral|linkedin|job contract|notice period|salary|"
                       r"negotiat|offers?\b|live loops|onsite|resign|open to work|india|book leave|levels\.fyi|"
                       r"why this company|target compan|wave \d|interview", re.I)


def clear(layout) -> None:
    while layout.count():
        it = layout.takeAt(0)
        if it.widget():
            it.widget().deleteLater()
        elif it.layout():
            clear(it.layout())


def tray_icon() -> QIcon:
    pm = QPixmap(64, 64)
    pm.fill(Qt.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)
    p.setPen(QPen(QColor("#dbe6f3"), 9))
    p.drawEllipse(QRectF(8, 8, 48, 48))
    pen = QPen(QColor(BLUE), 9)
    pen.setCapStyle(Qt.RoundCap)
    p.setPen(pen)
    p.drawArc(QRectF(8, 8, 48, 48), 90 * 16, -250 * 16)
    p.end()
    return QIcon(pm)


def make_shortcut(lnk: str, target: str, args: str, workdir: str) -> None:
    """Create a Windows .lnk via PowerShell/WScript (paths passed through env vars, so Unicode is safe)."""
    ps = ("$s=(New-Object -ComObject WScript.Shell).CreateShortcut($env:SW_LNK);"
          "$s.TargetPath=$env:SW_TGT;$s.Arguments=$env:SW_ARGS;$s.WorkingDirectory=$env:SW_WD;$s.Save()")
    env = dict(os.environ, SW_LNK=lnk, SW_TGT=target, SW_ARGS=args, SW_WD=workdir)
    subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps], env=env, check=True,
                   creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))


def week_dates(n: int) -> tuple[dt.date, dt.date]:
    if n == 0:
        return PLAN_START - dt.timedelta(days=7), PLAN_START - dt.timedelta(days=1)
    start = PLAN_START + dt.timedelta(days=7 * (n - 1))
    end = start + dt.timedelta(days=6 if n < BLOCK_21_24 else 27)
    return start, end


def date_range(a: dt.date, b: dt.date) -> str:
    return f"{a.day}–{b.day} {b:%b}" if a.month == b.month else f"{a.day} {a:%b} – {b.day} {b:%b}"


class DragHeader(QWidget):
    """Only the header moves the window, and only after the mouse really moves."""

    def __init__(self, win: "Widget"):
        super().__init__()
        self.win = win
        self._start: QPoint | None = None
        self._moving = False
        self.setCursor(Qt.SizeAllCursor)

    def mousePressEvent(self, e):
        if e.button() == Qt.LeftButton:
            self._start = e.globalPosition().toPoint()
            self._offset = self._start - self.win.frameGeometry().topLeft()
            self._moving = False

    def mouseMoveEvent(self, e):
        if self._start is None:
            return
        p = e.globalPosition().toPoint()
        if not self._moving and (p - self._start).manhattanLength() > 5:
            self._moving = True
        if self._moving:
            self.win.move(p - self._offset)

    def mouseReleaseEvent(self, e):
        if self._moving:
            self.win.store.set("pos", [self.win.x(), self.win.y()])
        self._start, self._moving = None, False


class Widget(QWidget):
    def __init__(self, plan: Plan, store: Store, fixed_today: dt.date | None = None, tray: bool = True):
        super().__init__(None)
        self.plan, self.store, self.fixed_today = plan, store, fixed_today
        self.view_offset = 0                 # browse other weeks from the ⋯ menu
        self.collapsed: set[str] = set(store.get("collapsed", []))   # open tasks whose topic list you closed
        self.opened: set[str] = set(store.get("opened", []))         # done tasks whose topic list you opened
        self._day = self.today()
        self._task_map: dict[str, tuple] = {}
        self.color_picker = self.ask_color   # replaceable in tests
        self.setWindowTitle("Study plan")
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.apply_layer(store.get("layer", "desktop"), first=True)

        self.timer = TimerModel(25)
        self.timer.finished.connect(self.on_timer_finished)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(14, 10, 14, 18)
        self.card = QFrame()
        self.card.setObjectName("card")
        self.card.setFixedSize(CARD_W, CARD_H)
        self.card.setStyleSheet("#card { background: white; border: 1px solid #ececf0; border-radius: 18px; }")
        sh = QGraphicsDropShadowEffect(self.card)
        sh.setBlurRadius(28)
        sh.setOffset(0, 8)
        sh.setColor(QColor(30, 45, 60, 40))
        self.card.setGraphicsEffect(sh)
        outer.addWidget(self.card)

        self.stack = QStackedWidget()
        cl = QVBoxLayout(self.card)
        cl.setContentsMargins(0, 0, 0, 0)
        cl.addWidget(self.stack)

        self.main_page = QWidget()
        self.main_lay = QVBoxLayout(self.main_page)
        self.main_lay.setContentsMargins(0, 0, 0, 0)
        self.main_lay.setSpacing(0)
        self.stack.addWidget(self.main_page)

        self.timer_page = TimerPage(self.timer, self.show_main, self.pop_out, store)
        tscroll = QScrollArea()
        tscroll.setWidgetResizable(True)
        tscroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        tscroll.setStyleSheet(SCROLL_QSS)
        wrap = QWidget()
        wl = QVBoxLayout(wrap)
        wl.setContentsMargins(12, 12, 8, 10)
        wl.addWidget(self.timer_page)
        tscroll.setWidget(wrap)
        self.timer_scroll = tscroll
        self.stack.addWidget(tscroll)

        self.pill = Pill(self.timer, self.expand_from_pill, store)
        self.pill.yes.clicked.connect(self.tick_from_timer)

        self.tray = None
        if tray and QSystemTrayIcon.isSystemTrayAvailable():
            self.make_tray()

        self.scroll: QScrollArea | None = None
        self.rebuild()
        self.place()

        self.watch = QFileSystemWatcher([plan.path])
        self.watch.fileChanged.connect(lambda _p: QTimer.singleShot(400, self._reload_from_disk))
        self.clock = QTimer(self)
        self.clock.timeout.connect(self.periodic)
        self.clock.start(30_000)

    # ---------- basics ----------
    def today(self) -> dt.date:
        return self.fixed_today or dt.date.today()

    @property
    def discreet(self) -> bool:
        return self.store.get("mission_hidden", True)

    def show_text(self, text: str, cat: str | None, raw: str | None = None) -> str:
        """What a row shows. In discreet mode interview prep reads "Practice session" and job-search rows
        "Personal task". Link labels (e.g. "Hello Interview: Uber") are not scanned: they are reading links."""
        if not self.discreet:
            return text
        if cat == "Interview":
            return "Practice session"
        scan = clean(_LINK_RE.sub("", raw)) if raw is not None else text
        return "Personal task" if SENSITIVE.search(scan) else text

    def item_text(self, item: Item) -> str:
        return self.show_text(item.text, item.category, item.raw)

    def apply_layer(self, layer: str, first: bool = False) -> None:
        flags = Qt.Tool | Qt.FramelessWindowHint
        flags |= Qt.WindowStaysOnTopHint if layer == "top" else Qt.WindowStaysOnBottomHint
        visible = self.isVisible()
        self.setWindowFlags(flags)
        if not first and visible:
            self.show()
        if layer == "desktop":
            QTimer.singleShot(200, self.pin_to_desktop)

    def pin_to_desktop(self) -> None:
        """Make the desktop own the window so 'Show desktop' (Win+D) doesn't hide it."""
        if sys.platform != "win32":
            return
        try:
            import ctypes
            user32 = ctypes.windll.user32
            user32.FindWindowW.restype = ctypes.c_void_p
            progman = user32.FindWindowW("Progman", None)
            if progman:
                user32.SetWindowLongPtrW(ctypes.c_void_p(int(self.winId())), -8, ctypes.c_void_p(progman))
        except Exception:
            pass

    def place(self) -> None:
        self.adjustSize()
        pos = self.store.get("pos")
        scr = QApplication.primaryScreen().availableGeometry()
        if pos and scr.adjusted(-200, -50, 200, 50).contains(QPoint(*pos)):
            self.move(*pos)
        else:
            self.move(scr.right() - self.width() + 4, scr.top() + 4)

    # ---------- tray ----------
    def make_tray(self) -> None:
        self.tray = QSystemTrayIcon(tray_icon(), self)
        self.tray.setToolTip("Study plan widget")
        m = QMenu()
        m.setStyleSheet(MENU_QSS)
        m.addAction("Show / hide widget", self.toggle_visible)
        m.addAction("Focus timer (mini)", self.pop_out)
        m.addSeparator()
        m.addAction("Quit", QApplication.quit)
        self.tray.setContextMenu(m)
        self.tray.activated.connect(lambda r: self.toggle_visible() if r == QSystemTrayIcon.DoubleClick else None)
        self.tray.show()

    def notify(self, title: str, text: str) -> None:
        if self.tray:
            self.tray.showMessage(title, text)

    def toggle_visible(self) -> None:
        self.setVisible(not self.isVisible())
        if self.isVisible() and self.store.get("layer", "desktop") == "desktop":
            self.pin_to_desktop()

    # ---------- data helpers ----------
    def is_done(self, item: Item) -> bool:
        if item.week == BLOCK_21_24:
            return self.store.weekly_done(self.today(), "block:" + item.raw)
        return item.checked

    def current_number(self) -> int:
        t = self.today()
        if self.plan.phase(t) in ("before", "setup"):
            return 0
        return min(Plan.week_number(t), BLOCK_21_24)

    def week(self, offset: int | None = None):
        off = self.view_offset if offset is None else offset
        n = max(0, min(BLOCK_21_24, self.current_number() + off))
        return self.plan.weeks.get(n)

    @staticmethod
    def grouped(week) -> list[tuple[str, str, list[Item], list[int]]]:
        groups: dict[str, dict] = {}
        for s in week.sections:
            g = groups.setdefault(s.category, {"header": "", "items": [], "bonus": []})
            if not g["header"] and s.header:
                g["header"] = s.header
            g["items"] += s.items
            g["bonus"] += s.bonus
        return [(c, groups[c]["header"], groups[c]["items"], groups[c]["bonus"]) for c in ORDER if c in groups]

    def timer_tasks(self) -> list[tuple[str, str]]:
        """(shown text, full text) for the timer's task list: due re-solves + open tasks this week."""
        out: list[tuple[str, tuple]] = []
        t = self.today()
        for r, _due, _how in self.store.resolves_due(t):
            out.append((f"Re-solve LC {r['lc']} {r['title']}", ("resolve", r)))
        week = self.week(0)
        if week:
            for i in week.items:
                if not self.is_done(i):
                    out.append((self.item_text(i), ("item", i)))
        seen: dict[str, int] = {}
        shown: list[tuple[str, str]] = []
        self._task_map = {}
        for text, payload in out:
            seen[text] = seen.get(text, 0) + 1
            label = text if seen[text] == 1 else f"{text} ({seen[text]})"
            self._task_map[label] = payload
            full = payload[1].text if payload[0] == "item" else text
            shown.append((label, full))
        return shown

    # ---------- building ----------
    def rebuild(self) -> None:
        keep = self.scroll.verticalScrollBar().value() if self.scroll else 0
        clear(self.main_lay)
        t = self.today()
        week = self.week()
        L = self.main_lay

        # header: drag here to move the widget
        hdr = DragHeader(self)
        hv = QVBoxLayout(hdr)
        hv.setContentsMargins(18, 16, 16, 12)
        hv.setSpacing(10)
        top = QHBoxLayout()
        top.setSpacing(6)
        titles = QVBoxLayout()
        titles.setSpacing(2)
        title, sub = self.header_text(week)
        titles.addWidget(text_label(title, 22, 700, INK, wrap=False))
        sl = text_label(sub, 13, 400, GREY, wrap=False)
        sl.setText(sl.fontMetrics().elidedText(sub, Qt.ElideRight, CARD_W - 116))
        sl.setToolTip(sub)
        titles.addWidget(sl)
        top.addLayout(titles, 1)
        tb = IconButton("clock", 34, INK, "#f2f2f7", "Focus timer")
        tb.clicked.connect(self.show_timer)
        top.addWidget(tb, 0, Qt.AlignTop)
        more = IconButton("more", 34, INK, "#f2f2f7", "Change week, settings")
        more.clicked.connect(self.show_menu)
        top.addWidget(more, 0, Qt.AlignTop)
        hv.addLayout(top)

        items = week.items if week else []
        done = sum(1 for i in items if self.is_done(i))
        hv.addWidget(Bar(INK, done / len(items) if items else 0))
        prog = QHBoxLayout()
        prog.setSpacing(6)
        status = f"{done} of {len(items)} done"
        if week and self.view_offset == 0 and week.number not in (0, BLOCK_21_24):
            left = (week_dates(week.number)[1] - t).days + 1
            if 0 < left <= 7:
                status += f" · {left} day{'s' if left != 1 else ''} left"
        prog.addWidget(text_label(status, 12, 400, GREY, wrap=False), 1)
        if self.view_offset:
            back = QPushButton("This week ›")
            back.setCursor(Qt.PointingHandCursor)
            back.setFont(font(12, 600))
            back.setStyleSheet(f"QPushButton {{ border: none; background: transparent; color: {BLUE}; padding: 0; }}")
            back.clicked.connect(lambda: self.set_offset(0))
            prog.addWidget(back)
        hv.addLayout(prog)
        L.addWidget(hdr)

        # body
        body = QWidget()
        bl = QVBoxLayout(body)
        bl.setContentsMargins(18, 2, 12, 18)
        bl.setSpacing(16)
        if self.view_offset == 0:
            for r, _due, _how in self.store.resolves_due(t):
                card = ResolveCard(r["lc"], r["title"])
                card.clicked.connect(lambda lc=r["lc"]: self.resolve_menu(lc))
                bl.addWidget(card)
        if week is None:
            bl.addWidget(text_label("No plan for this week.", 13, 400, GREY))
        else:
            for cat, header, its, bonus in self.grouped(week):
                bl.addWidget(self.section(cat, header, its, bonus))
            if week.check:
                check = week.check
                if not (self.discreet and SENSITIVE.search(check)):
                    bl.addWidget(NoteCard("Sunday check", check))
        bl.addStretch(1)
        sc = QScrollArea()
        sc.setWidgetResizable(True)
        sc.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        sc.setStyleSheet(SCROLL_QSS)
        sc.setWidget(body)
        L.addWidget(sc, 1)
        self.scroll = sc
        if keep:
            QTimer.singleShot(0, lambda: sc.verticalScrollBar().setValue(keep))

        tasks = self.timer_tasks()
        self.timer_page.set_tasks([s for s, _ in tasks])
        self.timer_page.set_footer(*self.store.sessions_on(t))

    def header_text(self, week) -> tuple[str, str]:
        t = self.today()
        if week is None:
            return "Study plan", ""
        if week.number == 0:
            days = (PLAN_START - t).days
            when = f"Week 1 starts in {days} day{'s' if days != 1 else ''}" if days > 0 else "Get ready"
            return "Setup week", f"{date_range(*week_dates(0))} · {when}"
        parts = [p.replace("🚀", "").strip() for p in week.title.split(" · ")]
        if self.discreet:
            parts = [p for p in parts if not SENSITIVE.search(p)]
        parts = [p for p in parts if p]
        name = f"Week {week.number}" if week.number != BLOCK_21_24 else "Weeks 21–24"
        return name, f"{date_range(*week_dates(week.number))} · {', '.join(parts[:3])}"

    def section(self, cat: str, header: str, items: list[Item], bonus: list[int]) -> QWidget:
        name = "Practice" if (cat == "Interview" and self.discreet) else NAMES.get(cat, cat)
        sub = header
        if cat == "Setup":
            sub = "Before Week 1"
        if self.discreet and SENSITIVE.search(sub):
            sub = ""
        d = sum(1 for i in items if self.is_done(i))
        block = SectionBlock(cat, name, sub, f"{d} of {len(items)}")
        for i in items:
            done = self.is_done(i)
            shown = self.item_text(i)
            masked = shown != i.text
            details = [] if masked else i.details
            key = i.key
            expanded = (key in self.opened) if done else (key not in self.collapsed)
            row = WeekRow(shown if (masked or i.lc is None) else i.title, None if masked else i.lc, cat, done,
                          details, expanded, full_text=shown,
                          on_toggle=lambda _=False, k=key, dn=done: self.toggle_details(k, dn),
                          url=None if masked else i.url)
            row.clicked.connect(lambda it=i, dn=done: self.toggle_item(it, not dn))
            block.add(row)
        if bonus:
            bl = text_label("Bonus if time: " + " · ".join(str(b) for b in bonus), 12, 400, GREY)
            bl.setContentsMargins(6, 4, 6, 0)
            block.add(bl)
        return block

    # ---------- actions ----------
    def set_offset(self, off: int) -> None:
        cur = self.current_number()
        self.view_offset = max(-cur, min(BLOCK_21_24 - cur, off))
        if self.scroll:
            self.scroll.verticalScrollBar().setValue(0)
        self.rebuild()

    def toggle_details(self, key: str, done: bool) -> None:
        if done:
            self.opened ^= {key}
            self.store.set("opened", sorted(self.opened))
        else:
            self.collapsed ^= {key}
            self.store.set("collapsed", sorted(self.collapsed))
        self.rebuild()

    def toggle_mission(self) -> None:
        self.store.set("mission_hidden", not self.discreet)
        self.rebuild()

    def toggle_item(self, item: Item, done: bool) -> None:
        t = self.today()
        color = None
        if done and item.lc:
            color = self.color_picker(item)
            if color is None:
                return
        if item.week == BLOCK_21_24:
            self.store.set_weekly(t, "block:" + item.raw, done)
        elif not self.plan.set_checked(item, done):
            self.notify("Study plan", "Couldn't update the plan file. Is it open and locked somewhere?")
            return
        self.store.set_daily(t, "done:" + item.key, done)
        if done:
            self.store.log_tick(t)
            if color:
                self.store.add_resolve(item.lc, item.title, color, t)
        elif item.lc:
            self.store.remove_resolve(item.lc)
        self.rebuild()

    def ask_color(self, item: Item) -> str | None:
        m = QMenu(self)
        m.setStyleSheet(MENU_QSS)
        head = m.addAction(f"How did {item.lc} go?")
        head.setEnabled(False)
        m.addSeparator()
        acts = {m.addAction("Green · solved alone"): "green", m.addAction("Yellow · needed a hint or was slow"): "yellow",
                m.addAction("Red · needed the solution"): "red"}
        return acts.get(m.exec(QCursor.pos()))

    def resolve_menu(self, lc: int) -> None:
        m = QMenu(self)
        m.setStyleSheet(MENU_QSS)
        ok = m.addAction("Solved it again")
        again = m.addAction("Couldn't: start this problem over")
        a = m.exec(QCursor.pos())
        if a is ok:
            self.store.resolve_pass(lc)
            self.store.log_tick(self.today())
        elif a is again:
            self.store.resolve_fail(lc, self.today())
        self.rebuild()

    def show_menu(self) -> None:
        m = QMenu(self)
        m.setStyleSheet(MENU_QSS)
        cur = self.current_number()
        n = cur + self.view_offset
        prev = m.addAction("‹  Previous week", lambda: self.set_offset(self.view_offset - 1))
        prev.setEnabled(n > 0)
        nxt = m.addAction("Next week  ›", lambda: self.set_offset(self.view_offset + 1))
        nxt.setEnabled(n < BLOCK_21_24)
        if self.view_offset:
            m.addAction("Back to this week", lambda: self.set_offset(0))
        m.addSeparator()
        grp = QActionGroup(m)
        layer = self.store.get("layer", "desktop")
        for key, text in (("desktop", "Keep on desktop (behind windows)"), ("top", "Keep on top of windows")):
            a = QAction(text, m, checkable=True, checked=layer == key)
            a.triggered.connect(lambda _=False, k=key: self.set_layer(k))
            grp.addAction(a)
            m.addAction(a)
        m.addSeparator()
        a = QAction("Discreet mode (hide job-search details)", m, checkable=True, checked=self.discreet)
        a.triggered.connect(self.toggle_mission)
        m.addAction(a)
        a = QAction("Start with Windows", m, checkable=True, checked=os.path.exists(STARTUP_LNK))
        a.triggered.connect(self.set_autostart)
        m.addAction(a)
        m.addSeparator()
        m.addAction("Open plan file", lambda: os.startfile(self.plan.path))
        m.addAction("Reload plan", self.reload)
        m.addAction("Hide (double-click the tray icon to show)", self.hide)
        m.addSeparator()
        m.addAction("Quit", QApplication.quit)
        m.exec(QCursor.pos())

    def set_layer(self, layer: str) -> None:
        self.store.set("layer", layer)
        pos = self.pos()
        self.apply_layer(layer)
        self.move(pos)
        self.show()

    def set_autostart(self, on: bool) -> None:
        pythonw = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
        try:
            if on:
                make_shortcut(STARTUP_LNK, pythonw, f'"{os.path.join(HERE, "app.py")}"', HERE)
            elif os.path.exists(STARTUP_LNK):
                os.remove(STARTUP_LNK)
            self.store.set("autostart", on)
        except Exception:
            self.notify("Study plan", "Couldn't change the startup setting.")

    def reload(self) -> None:
        self.plan.load()
        self.rebuild()

    # ---------- timer ----------
    def show_timer(self) -> None:
        self.rebuild()
        self.stack.setCurrentWidget(self.timer_scroll)

    def show_main(self) -> None:
        self.stack.setCurrentWidget(self.main_page)
        self.rebuild()

    def pop_out(self) -> None:
        self.pill.adjustSize()
        pos = self.store.get("pill_pos")
        scr = QApplication.primaryScreen().availableGeometry()
        if not (pos and scr.contains(QPoint(*pos))):
            self.pill.move(scr.center().x() - self.pill.width() // 2, scr.bottom() - self.pill.height() - 24)
        self.pill.show()
        self.pill.raise_()
        self.show_main()

    def expand_from_pill(self) -> None:
        self.pill.hide()
        self.show()
        self.show_timer()

    def on_timer_finished(self, mode: str) -> None:
        t = self.today()
        if self.store.get("sound_on", True) and sys.platform == "win32":
            try:
                import winsound
                winsound.PlaySound("SystemAsterisk", winsound.SND_ALIAS | winsound.SND_ASYNC)
            except Exception:
                pass
        if mode == "focus":
            shown = self.timer.task
            payload = self._task_map.get(shown)
            real = payload[1].text if payload and payload[0] == "item" else shown
            self.store.log_session(t, self.timer.minutes, real)
            self.store.log_tick(t)
            mins = self.timer.minutes
            if self.store.get("break_on", True):
                self.timer.start_break()
            self.pill.show_done(f"{mins} min done." + (f" Finished {shown}?" if payload else ""), bool(payload))
            self.pill.brk.setVisible(not self.store.get("break_on", True))
            self.pill.show()
            self.pill.raise_()
            self.notify("Focus session done", f"{mins} min · {shown}")
        else:
            self.notify("Break over", "Ready for the next focus session?")
        self.rebuild()

    def tick_from_timer(self) -> None:
        payload = self._task_map.get(self.timer.task)
        self.pill.hide_done()
        if not payload:
            return
        kind, obj = payload
        if kind == "item":
            if not self.is_done(obj):
                self.toggle_item(obj, True)
        else:
            self.store.resolve_pass(obj["lc"])
            self.store.log_tick(self.today())
            self.rebuild()

    # ---------- refresh ----------
    def _reload_from_disk(self) -> None:
        if os.path.exists(self.plan.path) and self.plan.path not in self.watch.files():
            self.watch.addPath(self.plan.path)       # OneDrive replaces the file; re-arm the watcher
        if self.plan.reload_if_changed() and self.stack.currentWidget() is self.main_page:
            self.rebuild()

    def periodic(self) -> None:
        changed = self.plan.reload_if_changed()
        if self.today() != self._day:
            self._day = self.today()
            self.view_offset = 0
            changed = True
        if changed and self.stack.currentWidget() is self.main_page:
            self.rebuild()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", default=DEFAULT_PLAN)
    ap.add_argument("--data", default=DEFAULT_DATA)
    ap.add_argument("--today", help="pretend today is YYYY-MM-DD (testing)")
    ap.add_argument("--screenshot", help="save a PNG and quit")
    ap.add_argument("--tab", default="week", choices=["week", "timer", "pill", "lastweek", "scrolled"])
    ap.add_argument("--reveal", action="store_true", help="screenshot with discreet mode off")
    args = ap.parse_args()

    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    app.setApplicationName("Study plan widget")
    store = Store(args.data)
    test_mode = bool(args.today or args.screenshot)
    if not test_mode:                      # one copy only: two writers on the plan file would clash
        os.makedirs(os.path.dirname(args.data), exist_ok=True)
        lock = QLockFile(os.path.join(os.path.dirname(args.data), "widget.lock"))
        if not lock.tryLock(200):          # a dead owner's lock is cleaned up automatically
            return 0
        app._lock = lock
    if args.reveal:
        store.data["settings"]["mission_hidden"] = False
    plan = Plan(args.plan)
    fixed = dt.date.fromisoformat(args.today) if args.today else None
    w = Widget(plan, store, fixed, tray=not test_mode)
    if args.tab == "lastweek":
        w.set_offset(-1)
    if args.tab == "timer":
        w.show_timer()
    w.show()
    if store.get("layer", "desktop") == "desktop":
        QTimer.singleShot(300, w.pin_to_desktop)
    if args.screenshot:
        def snap():
            target = w
            if args.tab == "pill":
                w.pop_out()
                target = w.pill
            if args.tab == "scrolled" and w.scroll:
                w.scroll.verticalScrollBar().setValue(w.scroll.verticalScrollBar().maximum() // 3)
                QApplication.processEvents()
            target.grab().save(args.screenshot)
            app.quit()
        QTimer.singleShot(900, snap)
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
