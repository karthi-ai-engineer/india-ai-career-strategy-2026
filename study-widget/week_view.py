"""Building blocks for the simple week view (v3 design: white card, one colour per section, soft timeline)."""
from __future__ import annotations

import html
import os

from PySide6.QtCore import QRectF, Qt, Signal
from PySide6.QtGui import QColor, QPainter, QPainterPath
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QPushButton, QSizePolicy, QVBoxLayout, QWidget

from ui_parts import CheckCircle, IconButton, font, rpen

INK = "#1c1c1e"
GREY = "#6e6e73"
DONE = "#a1a1a6"
HOVER = "#f5f5f7"

# category -> (accent, soft tint)
SEC = {
    "Setup": ("#2f6fd6", "#e7effc"),
    "DSA": ("#2f6fd6", "#e7effc"),
    "AI": ("#7a4fd6", "#efe9fb"),
    "LLD": ("#1a8f7f", "#e3f4f1"),
    "HLD": ("#d9682b", "#fdeee4"),
    "Project": ("#2f9e57", "#e5f5ea"),
    "Interview": ("#d6457f", "#fce9f1"),
    "Re-solve": ("#c4321f", "#ffdcd8"),
}


class FitLabel(QLabel):
    """Word-wrapped label whose size hint is exactly the height its text needs at its current width."""

    def sizeHint(self):
        s = super().sizeHint()
        if self.width() > 0:
            s.setHeight(self.heightForWidth(self.width()))
        return s

    def minimumSizeHint(self):
        s = super().minimumSizeHint()
        if self.width() > 0:
            s.setHeight(self.heightForWidth(self.width()))
        return s

    def resizeEvent(self, e):
        super().resizeEvent(e)
        if e.oldSize().width() != e.size().width():
            self.updateGeometry()


def text_label(text: str, px: int, weight: int = 400, color: str = INK, wrap: bool = True, rich: bool = False) -> QLabel:
    lb = FitLabel() if wrap else QLabel()
    lb.setTextFormat(Qt.RichText if rich else Qt.PlainText)
    lb.setText(text)
    lb.setFont(font(px, weight))
    lb.setStyleSheet(f"color: {color}; background: transparent;")
    lb.setWordWrap(wrap)
    lb.setTextInteractionFlags(Qt.NoTextInteraction)
    if wrap:
        lb.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
    return lb


class SectionIcon(QWidget):
    """Rounded square in the section's tint with a simple stroke glyph."""

    def __init__(self, kind: str, size: int = 32, parent=None):
        super().__init__(parent)
        self.kind = kind
        self.setFixedSize(size, size)

    def paintEvent(self, _):
        accent, soft = SEC.get(self.kind, SEC["DSA"])
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.setPen(Qt.NoPen)
        p.setBrush(QColor(soft))
        p.drawRoundedRect(QRectF(0, 0, self.width(), self.height()), 10, 10)
        c = self.width() / 2
        p.setPen(rpen(QColor(accent), 1.7))
        p.setBrush(Qt.NoBrush)
        path = QPainterPath()
        k = self.kind
        if k == "DSA":                                       # </> brackets
            path.moveTo(c - 2.5, c - 4.5); path.lineTo(c - 6.5, c); path.lineTo(c - 2.5, c + 4.5)
            path.moveTo(c + 2.5, c - 4.5); path.lineTo(c + 6.5, c); path.lineTo(c + 2.5, c + 4.5)
        elif k == "Setup":                                   # checklist
            path.moveTo(c - 6, c - 3); path.lineTo(c - 4.5, c - 1.5); path.lineTo(c - 2, c - 4.5)
            path.moveTo(c + 0.5, c - 3); path.lineTo(c + 6, c - 3)
            path.moveTo(c - 6, c + 3.5); path.lineTo(c - 4.5, c + 5); path.lineTo(c - 2, c + 2)
            path.moveTo(c + 0.5, c + 3.5); path.lineTo(c + 6, c + 3.5)
        elif k == "AI":                                      # sparkle
            path.moveTo(c - 1, c - 7); path.quadTo(c - 0.5, c - 1.5, c + 4.5, c - 1)
            path.quadTo(c - 0.5, c - 0.5, c - 1, c + 5); path.quadTo(c - 1.5, c - 0.5, c - 6.5, c - 1)
            path.quadTo(c - 1.5, c - 1.5, c - 1, c - 7)
            path.moveTo(c + 5, c + 3); path.lineTo(c + 5, c + 7)
            path.moveTo(c + 3, c + 5); path.lineTo(c + 7, c + 5)
        elif k == "LLD":                                     # two blocks joined
            path.addRoundedRect(QRectF(c - 7, c - 7, 6, 6), 1.5, 1.5)
            path.addRoundedRect(QRectF(c + 1, c + 1, 6, 6), 1.5, 1.5)
            path.moveTo(c - 4, c - 1); path.lineTo(c - 4, c + 4); path.lineTo(c + 1, c + 4)
        elif k == "HLD":                                     # stacked servers
            for dy in (-6, -1, 4):
                path.addRoundedRect(QRectF(c - 6.5, c + dy, 13, 3.6), 1.4, 1.4)
        elif k == "Project":                                 # folder
            path.moveTo(c - 7, c - 4); path.lineTo(c - 2.5, c - 4); path.lineTo(c - 1, c - 2.5)
            path.lineTo(c + 7, c - 2.5); path.lineTo(c + 7, c + 5.5); path.lineTo(c - 7, c + 5.5)
            path.closeSubpath()
        elif k == "Interview":                               # microphone
            path.addRoundedRect(QRectF(c - 2.5, c - 7, 5, 8.5), 2.5, 2.5)
            path.moveTo(c - 5.5, c - 1); path.quadTo(c - 5.5, c + 4.5, c, c + 4.5)
            path.quadTo(c + 5.5, c + 4.5, c + 5.5, c - 1)
            path.moveTo(c, c + 4.5); path.lineTo(c, c + 7)
        elif k == "Re-solve":                                # circular arrow
            path.arcMoveTo(QRectF(c - 5.5, c - 5.5, 11, 11), 50)
            path.arcTo(QRectF(c - 5.5, c - 5.5, 11, 11), 50, 290)
            path.moveTo(c + 4.5, c - 7.5); path.lineTo(c + 4, c - 3.6); path.lineTo(c + 7.8, c - 3.2)
        p.drawPath(path)


class ClickArea(QWidget):
    """A widget that emits clicked on a real click (a drag or a tiny move doesn't count)."""
    clicked = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setCursor(Qt.PointingHandCursor)
        self.setAttribute(Qt.WA_Hover)
        self.hover = False
        self.no_click: list[QWidget] = []      # child areas that must not tick (e.g. the concept list)

    def enterEvent(self, e):
        self.hover = True
        self.update()

    def leaveEvent(self, e):
        self.hover = False
        self.update()

    def mousePressEvent(self, e):
        self._press = e.position().toPoint()
        e.accept()                              # never start a window drag from here

    def mouseReleaseEvent(self, e):
        p = e.position().toPoint()
        moved = (p - getattr(self, "_press", p)).manhattanLength() > 6
        if any(w.isVisible() and w.geometry().contains(p) for w in self.no_click):
            return
        if e.button() == Qt.LeftButton and self.rect().contains(p) and not moved:
            self.clicked.emit()


def detail_html(line: str) -> str:
    """'Tokenization: BPE, ...' -> bold lead-in + text."""
    head, sep, rest = line.partition(":")
    if sep and 0 < len(head) <= 32 and rest.strip():
        return (f'<span style="color:#3a3a3c; font-weight:600">{html.escape(head)}:</span>'
                f'{html.escape(rest)}')
    return html.escape(line)


class WeekRow(ClickArea):
    """One task: text on the left (LeetCode number in bold colour), round tick on the right, concepts underneath."""

    def __init__(self, text: str, lc: int | None, cat: str, checked: bool, details: list[str], expanded: bool,
                 full_text: str = "", on_toggle=None, url: str | None = None, parent=None):
        super().__init__(parent)
        accent, _soft = SEC.get(cat, SEC["DSA"])
        self.full_text = full_text or text
        self.checked = checked
        self.setMinimumHeight(34)
        outer = QHBoxLayout(self)
        outer.setContentsMargins(6, 6, 6, 6)
        outer.setSpacing(10)
        col = QVBoxLayout()
        col.setSpacing(4)
        shown = text if len(text) <= 120 else text[:117].rsplit(" ", 1)[0].rstrip(",;:·(") + " …"
        body = html.escape(shown)
        if lc is not None:
            body = (f'<span style="color:{DONE if checked else accent}; font-weight:700">{lc}</span>'
                    f'&nbsp;&nbsp;{body}')
        if checked:
            body = f"<s>{body}</s>"
        self.main = text_label(body, 14, 400, DONE if checked else INK, rich=True)
        col.addWidget(self.main)
        self.details_box = None
        if details:
            box = QWidget()
            bl = QVBoxLayout(box)
            bl.setContentsMargins(0, 0, 0, 0)
            bl.setSpacing(3)
            for d in details:
                line = QHBoxLayout()
                line.setSpacing(6)
                dot = QLabel("•")
                dot.setFont(font(12, 700))
                dot.setStyleSheet(f"color: {accent}; background: transparent;")
                dot.setFixedHeight(dot.fontMetrics().lineSpacing())
                dot.setAlignment(Qt.AlignCenter)
                line.addWidget(dot, 0, Qt.AlignTop)
                line.addWidget(text_label(detail_html(d), 12, 400, GREY, rich=True), 1)
                bl.addLayout(line)
            box.setVisible(expanded)
            col.addWidget(box)
            self.details_box = box
            n = len(details)
            tog = QPushButton("Hide topics" if expanded else f"Show {n} topic{'s' if n != 1 else ''} to read")
            tog.setCursor(Qt.PointingHandCursor)
            tog.setFont(font(12, 600))
            tog.setStyleSheet(f"QPushButton {{ border: none; background: transparent; color: {accent};"
                              f" text-align: left; padding: 0; }}")
            tog.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Fixed)
            if on_toggle:
                tog.clicked.connect(on_toggle)
            col.addWidget(tog, 0, Qt.AlignLeft)
            self.toggle = tog
            self.no_click = [box]
        outer.addLayout(col, 1)
        self.link = None
        if url:
            self.link = IconButton("link", 22, GREY, "#f2f2f7", "Open the reading link")
            self.link.clicked.connect(lambda: os.startfile(url))
            outer.addWidget(self.link, 0, Qt.AlignTop)
        outer.addWidget(CheckCircle(accent, checked, 22), 0, Qt.AlignTop)
        self.setToolTip(self.full_text)

    def paintEvent(self, _):
        if self.hover:
            p = QPainter(self)
            p.setRenderHint(QPainter.Antialiasing)
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(HOVER))
            p.drawRoundedRect(self.rect(), 10, 10)


class SectionBlock(QWidget):
    """Icon + soft line on the left; name, sub-title, count and the rows on the right."""

    def __init__(self, cat: str, name: str, sub: str, count: str, parent=None):
        super().__init__(parent)
        self.name = name
        _accent, soft = SEC.get(cat, SEC["DSA"])
        h = QHBoxLayout(self)
        h.setContentsMargins(0, 0, 0, 0)
        h.setSpacing(10)
        gutter = QVBoxLayout()
        gutter.setSpacing(6)
        gutter.addWidget(SectionIcon(cat), 0, Qt.AlignHCenter)
        line = QFrame()
        line.setFixedWidth(2)
        line.setMinimumHeight(6)
        line.setStyleSheet(f"background: {soft}; border-radius: 1px;")
        gutter.addWidget(line, 1, Qt.AlignHCenter)
        h.addLayout(gutter)
        self.col = QVBoxLayout()
        self.col.setSpacing(0)
        head = QHBoxLayout()
        head.setContentsMargins(6, 0, 6, 2)
        titles = QVBoxLayout()
        titles.setSpacing(0)
        titles.addWidget(text_label(name, 15, 700, INK, wrap=False))
        if sub:
            sl = text_label(sub, 12, 400, GREY, wrap=False)
            sl.setText(sl.fontMetrics().elidedText(sub, Qt.ElideRight, 190))
            sl.setToolTip(sub)
            titles.addWidget(sl)
        head.addLayout(titles, 1)
        head.addWidget(text_label(count, 12, 600, GREY, wrap=False), 0, Qt.AlignTop)
        self.col.addLayout(head)
        h.addLayout(self.col, 1)

    def add(self, w: QWidget) -> None:
        self.col.addWidget(w)


class ResolveCard(ClickArea):
    def __init__(self, lc: int, title: str, parent=None):
        super().__init__(parent)
        self.full_text = f"LC {lc} {title}"
        self.setMinimumHeight(54)
        h = QHBoxLayout(self)
        h.setContentsMargins(12, 9, 12, 9)
        h.setSpacing(12)
        h.addWidget(SectionIcon("Re-solve"), 0, Qt.AlignVCenter)
        v = QVBoxLayout()
        v.setSpacing(1)
        v.addWidget(text_label("Re-solve today", 12, 600, "#b42d1c", wrap=False))
        t = text_label(f'<b>{lc}</b>&nbsp;&nbsp;{html.escape(title)}', 14, 400, INK, wrap=False, rich=True)
        t.setToolTip(self.full_text)
        v.addWidget(t)
        h.addLayout(v, 1)
        h.addWidget(CheckCircle("#e8796b", False, 22), 0, Qt.AlignVCenter)
        self.setToolTip("Click when you've re-solved it")

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.setPen(Qt.NoPen)
        p.setBrush(QColor("#ffe9e6" if self.hover else "#fff1f0"))
        p.drawRoundedRect(self.rect(), 14, 14)


class NoteCard(QFrame):
    def __init__(self, caption: str, text: str, parent=None):
        super().__init__(parent)
        self.setObjectName("note")
        self.setStyleSheet("#note { background: #f5f5f7; border-radius: 12px; }")
        v = QVBoxLayout(self)
        v.setContentsMargins(12, 10, 12, 10)
        v.setSpacing(4)
        cap = text_label(caption.upper(), 10, 700, GREY, wrap=False)
        f = cap.font()
        f.setLetterSpacing(f.SpacingType.PercentageSpacing, 108)
        cap.setFont(f)
        v.addWidget(cap)
        v.addWidget(text_label(text, 12, 400, INK))
