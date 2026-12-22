"""Focus timer: one wall-clock model shared by the timer page and the floating pill."""
from __future__ import annotations

import time

from PySide6.QtCore import QObject, QPoint, QTimer, Qt, Signal
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import (QComboBox, QFrame, QGraphicsDropShadowEffect, QHBoxLayout, QLabel, QSizePolicy,
                               QVBoxLayout, QWidget)

from ui_parts import (BLUE, BLUE_TEXT, BLUE_TINT, GREEN, INK, LINE, MUTED, IconButton, Ring, Switch, caps, font,
                      label, pill_button)

BREAK_MIN = 5


class TimerModel(QObject):
    changed = Signal()
    finished = Signal(str)       # "focus" or "break"

    def __init__(self, minutes: int = 25):
        super().__init__()
        self.minutes = minutes
        self.mode = "focus"
        self.running = False
        self.left = minutes * 60.0
        self.end_ts = 0.0
        self.task = ""
        self._t = QTimer(self)
        self._t.setInterval(250)
        self._t.timeout.connect(self._tick)

    @property
    def total(self) -> float:
        return (self.minutes if self.mode == "focus" else BREAK_MIN) * 60.0

    def remaining(self) -> int:
        if self.running:
            return max(0, int(round(self.end_ts - time.time())))
        return int(round(self.left))

    def label(self) -> str:
        r = self.remaining()
        return f"{r // 60:02d}:{r % 60:02d}"

    def progress(self) -> float:
        return self.remaining() / self.total if self.total else 0

    def start(self):
        if self.running:
            return
        self.end_ts = time.time() + self.left
        self.running = True
        self._t.start()
        self.changed.emit()

    def pause(self):
        if not self.running:
            return
        self.left = max(0, self.end_ts - time.time())
        self.running = False
        self._t.stop()
        self.changed.emit()

    def toggle(self):
        self.pause() if self.running else self.start()

    def reset(self, mode: str = "focus"):
        self._t.stop()
        self.running = False
        self.mode = mode
        self.left = self.total
        self.changed.emit()

    def set_minutes(self, m: int):
        self.minutes = max(5, min(90, m))
        self.reset("focus")

    def start_break(self):
        self.reset("break")
        self.start()

    def _tick(self):
        if self.remaining() <= 0:
            done = self.mode
            self._t.stop()
            self.running = False
            self.mode = "focus"
            self.left = self.minutes * 60.0
            self.changed.emit()
            self.finished.emit(done)
            return
        self.changed.emit()


class TimerPage(QWidget):
    """The timer page shown inside the main card."""

    def __init__(self, model: TimerModel, on_back, on_popout, store, parent=None):
        super().__init__(parent)
        self.m, self.store = model, store
        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(10)

        top = QHBoxLayout()
        back = IconButton("back", 32, tip="Back to plan")
        back.clicked.connect(on_back)
        top.addWidget(back)
        top.addWidget(label("Focus timer", 15, 700))
        top.addStretch(1)
        self.mode_chip = QLabel()
        self.mode_chip.setFont(font(12, 600))
        top.addWidget(self.mode_chip)
        lay.addLayout(top)

        lay.addWidget(label("Focusing on", 12, 600, MUTED))
        self.combo = QComboBox()
        self.combo.setFont(font(13))
        self.combo.setFixedHeight(34)
        self.combo.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)
        self.combo.setMinimumContentsLength(12)
        self.combo.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed)
        self.combo.setStyleSheet(
            f"QComboBox {{ border: 1px solid #d3d8de; border-radius: 8px; padding: 0 10px; color: {INK}; background: white; }}"
            "QComboBox::drop-down { border: none; width: 24px; }")
        self.combo.currentTextChanged.connect(lambda t: setattr(self.m, "task", t))
        lay.addWidget(self.combo)

        self.ring = Ring(150, 10)
        self.ring.big_px, self.ring.small_px = 32, 12
        rl = QHBoxLayout()
        rl.addStretch(1)
        rl.addWidget(self.ring)
        rl.addStretch(1)
        lay.addLayout(rl)

        adj = QHBoxLayout()
        adj.addStretch(1)
        minus = pill_button("−5", INK, "white", 36, 13, border="1px solid #d3d8de")
        minus.setFixedWidth(40)
        minus.clicked.connect(lambda: self.m.set_minutes(self.m.minutes - 5))
        plus = pill_button("+5", INK, "white", 36, 13, border="1px solid #d3d8de")
        plus.setFixedWidth(40)
        plus.clicked.connect(lambda: self.m.set_minutes(self.m.minutes + 5))
        self.mins_lbl = label("", 14, 600)
        self.mins_lbl.setFixedWidth(80)
        self.mins_lbl.setAlignment(Qt.AlignCenter)
        adj.addWidget(minus)
        adj.addWidget(self.mins_lbl)
        adj.addWidget(plus)
        adj.addStretch(1)
        lay.addLayout(adj)

        pre = QHBoxLayout()
        pre.addStretch(1)
        self.presets = {}
        for m in (15, 25, 45, 60):
            b = pill_button(str(m), INK, "#f1f3f6", 30, 12)
            b.setMinimumWidth(48)
            b.clicked.connect(lambda _=False, mm=m: self.m.set_minutes(mm))
            self.presets[m] = b
            pre.addWidget(b)
        pre.addStretch(1)
        lay.addLayout(pre)

        ctl = QHBoxLayout()
        self.run_btn = pill_button("Start", "white", BLUE, 40, 14, radius=8, weight=700)
        self.run_btn.clicked.connect(self.m.toggle)
        reset = pill_button("Reset", INK, "white", 40, 14, radius=8, border="1px solid #d3d8de")
        reset.clicked.connect(lambda: self.m.reset("focus"))
        ctl.addWidget(self.run_btn, 2)
        ctl.addWidget(reset, 1)
        lay.addLayout(ctl)

        pop = pill_button("Pop out mini timer", BLUE_TEXT, BLUE_TINT, 36, 13, radius=8)
        pop.clicked.connect(on_popout)
        lay.addWidget(pop)

        for text, key in (("Take a 5-min break after focus", "break_on"), ("Play a sound when time is up", "sound_on")):
            row = QHBoxLayout()
            row.setContentsMargins(4, 2, 4, 2)
            row.addWidget(label(text, 13))
            row.addStretch(1)
            sw = Switch(store.get(key, True))
            sw.toggled.connect(lambda v, k=key: store.set(k, v))
            row.addWidget(sw)
            line = QFrame()
            line.setFixedHeight(1)
            line.setStyleSheet(f"background: {LINE};")
            lay.addWidget(line)
            lay.addLayout(row)

        self.footer = label("", 12, 400, MUTED)
        self.footer.setAlignment(Qt.AlignCenter)
        lay.addWidget(self.footer)

        self.m.changed.connect(self.refresh)
        self.refresh()

    def set_tasks(self, tasks: list[str]):
        cur = self.combo.currentText()
        self.combo.blockSignals(True)
        self.combo.clear()
        self.combo.addItems(tasks or ["Study session"])
        if cur in tasks:
            self.combo.setCurrentText(cur)
        self.combo.blockSignals(False)
        self.m.task = self.combo.currentText()
        self.m.changed.emit()

    def refresh(self, *_):
        m = self.m
        brk = m.mode == "break"
        self.ring.set(m.progress(), m.label(), "Break" if brk else ("Focusing" if m.running else "Ready"),
                      GREEN if brk else BLUE)
        self.mode_chip.setText("Break" if brk else "Focus")
        self.mode_chip.setStyleSheet(
            f"color: {'#166534' if brk else BLUE_TEXT}; background: {'#e6f4ea' if brk else BLUE_TINT};"
            " border-radius: 10px; padding: 4px 10px;")
        self.mins_lbl.setText(f"{m.minutes} min")
        self.run_btn.setText("Pause" if m.running else ("Resume" if m.remaining() < m.total else "Start"))
        for mm, b in self.presets.items():
            on = mm == m.minutes
            b.setStyleSheet(
                f"QPushButton {{ color: {'white' if on else INK}; background: {BLUE if on else '#f1f3f6'};"
                " border: none; border-radius: 15px; padding: 0 10px; }")

    def set_footer(self, sessions: int, mins: int):
        self.footer.setText(f"Today: {sessions} focus session{'s' if sessions != 1 else ''} · {mins} min")


class Pill(QWidget):
    """Small always-on-top floating timer."""

    def __init__(self, model: TimerModel, on_expand, store):
        super().__init__(None, Qt.Tool | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowTitle("Focus timer")
        self.m, self.store = model, store
        self._drag: QPoint | None = None

        outer = QVBoxLayout(self)
        outer.setContentsMargins(14, 10, 14, 18)
        self.card = QFrame()
        self.card.setObjectName("pill")
        self.card.setStyleSheet(f"#pill {{ background: white; border: 1px solid {LINE}; border-radius: 32px; }}")
        sh = QGraphicsDropShadowEffect(self.card)
        sh.setBlurRadius(24)
        sh.setOffset(0, 6)
        sh.setColor(QColor(30, 45, 60, 60))
        self.card.setGraphicsEffect(sh)
        outer.addWidget(self.card)

        v = QVBoxLayout(self.card)
        v.setContentsMargins(12, 10, 10, 10)
        v.setSpacing(10)
        row = QHBoxLayout()
        row.setSpacing(12)
        self.ring = Ring(40, 5)
        row.addWidget(self.ring)
        txt = QVBoxLayout()
        txt.setSpacing(0)
        self.time_lbl = label("", 19, 700)
        self.sub_lbl = label("", 12, 400, MUTED)
        self.sub_lbl.setFixedWidth(150)
        txt.addWidget(self.time_lbl)
        txt.addWidget(self.sub_lbl)
        row.addLayout(txt, 1)
        self.play = IconButton("play", 40, "white", BLUE, "Start or pause")
        self.play.clicked.connect(self.m.toggle)
        row.addWidget(self.play)
        exp = IconButton("expand", 40, tip="Open the full timer")
        exp.clicked.connect(on_expand)
        row.addWidget(exp)
        v.addLayout(row)

        self.done_box = QWidget()
        db = QVBoxLayout(self.done_box)
        db.setContentsMargins(4, 0, 4, 2)
        db.setSpacing(8)
        self.done_lbl = label("", 15, 700, wrap=True)
        db.addWidget(self.done_lbl)
        btns = QHBoxLayout()
        self.yes = pill_button("Yes, tick it", "white", BLUE, 36, 13, radius=8)
        self.notyet = pill_button("Not yet", INK, "#f1f3f6", 36, 13, radius=8)
        self.brk = pill_button("Start break", "#166534", "#e6f4ea", 36, 13, radius=8)
        for b in (self.yes, self.notyet, self.brk):
            btns.addWidget(b)
        db.addLayout(btns)
        v.addWidget(self.done_box)
        self.done_box.hide()
        self.notyet.clicked.connect(self.hide_done)
        self.brk.clicked.connect(lambda: (self.hide_done(), self.m.start_break()))

        self.m.changed.connect(self.refresh)
        self.refresh()
        pos = store.get("pill_pos")
        if pos:
            self.move(*pos)

    def show_done(self, text: str, can_tick: bool):
        self.done_lbl.setText(text)
        self.yes.setVisible(can_tick)
        self.done_box.show()
        self.card.setStyleSheet(f"#pill {{ background: white; border: 1px solid {LINE}; border-radius: 20px; }}")
        self.adjustSize()

    def hide_done(self):
        self.done_box.hide()
        self.card.setStyleSheet(f"#pill {{ background: white; border: 1px solid {LINE}; border-radius: 32px; }}")
        self.adjustSize()

    def refresh(self, *_):
        m = self.m
        brk = m.mode == "break"
        color = GREEN if brk else (BLUE if m.running or m.remaining() == m.total else "#9aa1ab")
        self.ring.set(m.progress(), color=color)
        self.time_lbl.setText(m.label())
        self.time_lbl.setStyleSheet(f"color: {INK if m.running or brk else MUTED}; background: transparent;")
        ready = not m.running and m.remaining() >= m.total
        lead = "Focus · " if m.running else ("Ready · " if ready else "Paused · ")
        state = "Break · stand up, drink water" if brk else lead + (m.task or "Study session")
        self.sub_lbl.setText(self.sub_lbl.fontMetrics().elidedText(state, Qt.ElideRight, 150))
        self.play.set_icon("pause" if m.running else "play", GREEN if brk else BLUE)

    def mousePressEvent(self, e):
        if e.button() == Qt.LeftButton:
            self._drag = e.globalPosition().toPoint() - self.frameGeometry().topLeft()

    def mouseMoveEvent(self, e):
        if self._drag is not None:
            self.move(e.globalPosition().toPoint() - self._drag)

    def mouseReleaseEvent(self, e):
        if self._drag is not None:
            self._drag = None
            self.store.set("pill_pos", [self.x(), self.y()])
