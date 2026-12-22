"""Small painted building blocks that match the canvas design (light, colourful)."""
from __future__ import annotations

from PySide6.QtCore import QRectF, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QSizePolicy, QWidget

FONT = "Segoe UI Variable Text"
INK = "#1b1d21"
MUTED = "#5c636e"
LINE = "#e1e5ea"
SOFT = "#f4f6f9"
TRACK = "#eceff3"
BLUE = "#0067c0"
BLUE_TEXT = "#0058a6"
BLUE_TINT = "#e6f0fa"
GREEN = "#15803d"

# category -> (tag text, tag tint, accent)
CAT = {
    "DSA": ("#0058a6", "#e6f0fa", "#0067c0"),
    "AI": ("#5b21b6", "#f1ebfd", "#6d28d9"),
    "LLD": ("#0f766e", "#e2f4f1", "#0f766e"),
    "HLD": ("#b23a0a", "#fdeee6", "#c2410c"),
    "Project": ("#166534", "#e6f4ea", "#15803d"),
    "Interview": ("#a3164f", "#fce8f1", "#be185d"),
    "Cards": ("#92400e", "#fdf3e2", "#b45309"),
    "Re-solve": ("#a61b1b", "#fde8e8", "#dc2626"),
    "Setup": ("#0058a6", "#e6f0fa", "#0067c0"),
    "Review": ("#a3164f", "#fce8f1", "#be185d"),
}
RESOLVE_DOT = {"red": "#dc2626", "yellow": "#eab308", "green": "#16a34a"}


def rpen(color, width: float) -> QPen:
    pen = QPen(color, width)
    pen.setCapStyle(Qt.RoundCap)
    pen.setJoinStyle(Qt.RoundJoin)
    return pen


def font(px: int, weight: int = 400) -> QFont:
    f = QFont(FONT)
    f.setPixelSize(px)
    f.setWeight(QFont.Weight(weight))
    return f


class WrapLabel(QLabel):
    """QLabel that reserves the height its wrapped text needs (stacked layouts don't do height-for-width)."""

    def resizeEvent(self, e):
        super().resizeEvent(e)
        need = self.heightForWidth(self.width())
        if need > 0 and need != self.minimumHeight():
            self.setMinimumHeight(need)
            win = self.window()
            QTimer.singleShot(0, win.adjustSize)


def label(text: str, px: int = 14, weight: int = 400, color: str = INK, wrap: bool = False) -> QLabel:
    lb = WrapLabel(text) if wrap else QLabel(text)
    lb.setFont(font(px, weight))
    lb.setStyleSheet(f"color: {color}; background: transparent;")
    lb.setWordWrap(wrap)
    lb.setTextInteractionFlags(Qt.NoTextInteraction)
    return lb


def caps(text: str, color: str = MUTED) -> QLabel:
    lb = label(text.upper(), 11, 600, color)
    f = lb.font()
    f.setLetterSpacing(QFont.PercentageSpacing, 108)
    lb.setFont(f)
    return lb


def chip(text: str, fg: str, bg: str, px: int = 12) -> QLabel:
    lb = QLabel(text)
    lb.setFont(font(px, 600))
    lb.setStyleSheet(f"color: {fg}; background: {bg}; border-radius: 9px; padding: 2px 7px;")
    lb.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
    return lb


def pill_button(text: str, fg: str = BLUE_TEXT, bg: str = BLUE_TINT, h: int = 36, px: int = 13,
                radius: int | None = None, border: str = "none", weight: int = 600) -> QPushButton:
    b = QPushButton(text)
    b.setCursor(Qt.PointingHandCursor)
    b.setFont(font(px, weight))
    r = h // 2 if radius is None else radius
    b.setFixedHeight(h)
    b.setStyleSheet(
        f"QPushButton {{ color: {fg}; background: {bg}; border: {border}; border-radius: {r}px; padding: 0 12px; }}"
        f"QPushButton:hover {{ background: {QColor(bg).darker(106).name()}; }}"
    )
    return b


class Ring(QWidget):
    """Circular progress ring with optional centre text."""

    def __init__(self, size: int, thickness: int, color: str = BLUE, parent=None):
        super().__init__(parent)
        self.setFixedSize(size, size)
        self.thickness, self.color = thickness, color
        self.value = 0.0
        self.big, self.small = "", ""
        self.big_px, self.small_px = max(11, size // 5), max(10, size // 15)

    def set(self, value: float, big: str = "", small: str = "", color: str | None = None) -> None:
        self.value = max(0.0, min(1.0, value))
        self.big, self.small = big, small
        if color:
            self.color = color
        self.update()

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        t = self.thickness
        r = QRectF(t / 2, t / 2, self.width() - t, self.height() - t)
        pen = QPen(QColor(TRACK), t)
        p.setPen(pen)
        p.drawEllipse(r)
        if self.value > 0:
            pen.setColor(QColor(self.color))
            pen.setCapStyle(Qt.RoundCap)
            p.setPen(pen)
            p.drawArc(r, 90 * 16, int(-self.value * 360 * 16))
        p.setPen(QColor(INK))
        if self.big and self.small:
            p.setFont(font(self.big_px, 700))
            p.drawText(QRectF(0, 0, self.width(), self.height() * 0.58), Qt.AlignHCenter | Qt.AlignBottom, self.big)
            p.setPen(QColor(MUTED))
            p.setFont(font(self.small_px))
            p.drawText(QRectF(0, self.height() * 0.6, self.width(), self.height() * 0.3), Qt.AlignHCenter | Qt.AlignTop, self.small)
        elif self.big:
            p.setFont(font(self.big_px, 700))
            p.drawText(self.rect(), Qt.AlignCenter, self.big)


class DayStrip(QWidget):
    """Mon-Sun circles: done (filled), today (ring), rest (dashed), upcoming (light ring)."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(36)
        self.states = ["up"] * 7

    def set_states(self, states: list[str]) -> None:
        self.states = states
        self.update()

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        names = "MTWTFSS"
        w = self.width() / 7
        for i, st in enumerate(self.states):
            cx = w * i + w / 2
            p.setFont(font(10, 600))
            p.setPen(QColor(BLUE_TEXT if st == "today" else MUTED))
            p.drawText(QRectF(cx - 20, 0, 40, 12), Qt.AlignCenter, names[i])
            c = QRectF(cx - 9, 15, 18, 18)
            if st == "done":
                p.setPen(Qt.NoPen)
                p.setBrush(QColor(BLUE))
                p.drawEllipse(c)
                pen = rpen(QColor("white"), 1.8)
                p.setPen(pen)
                path = QPainterPath()
                path.moveTo(cx - 4, 24)
                path.lineTo(cx - 1, 27)
                path.lineTo(cx + 4, 21)
                p.setBrush(Qt.NoBrush)
                p.drawPath(path)
            else:
                p.setBrush(QColor("white"))
                pen = QPen(QColor({"today": BLUE, "rest": "#b8bec7"}.get(st, "#d3d8de")), 2 if st != "rest" else 1.5)
                if st == "rest":
                    pen.setStyle(Qt.DashLine)
                p.setPen(pen)
                p.drawEllipse(c.adjusted(1, 1, -1, -1))


class Bar(QWidget):
    def __init__(self, color: str, value: float, parent=None):
        super().__init__(parent)
        self.setFixedHeight(6)
        self.color, self.value = color, value

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.setPen(Qt.NoPen)
        p.setBrush(QColor(TRACK))
        p.drawRoundedRect(self.rect(), 3, 3)
        if self.value > 0:
            p.setBrush(QColor(self.color))
            r = self.rect()
            r.setWidth(max(6, int(r.width() * self.value)))
            p.drawRoundedRect(r, 3, 3)


class CheckCircle(QWidget):
    def __init__(self, color: str, checked: bool, size: int = 20, parent=None):
        super().__init__(parent)
        self.setFixedSize(size, size)
        self.color, self.checked = color, checked
        self.setAttribute(Qt.WA_TransparentForMouseEvents)

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        r = QRectF(1, 1, self.width() - 2, self.height() - 2)
        if self.checked:
            p.setPen(Qt.NoPen)
            p.setBrush(QColor(self.color))
            p.drawEllipse(r)
            p.setPen(rpen(QColor("white"), 1.8))
            s = self.width()
            path = QPainterPath()
            path.moveTo(s * 0.3, s * 0.52)
            path.lineTo(s * 0.44, s * 0.66)
            path.lineTo(s * 0.72, s * 0.36)
            p.setBrush(Qt.NoBrush)
            p.drawPath(path)
        else:
            p.setPen(QPen(QColor(self.color), 1.5))
            p.setBrush(QColor("white"))
            p.drawEllipse(r.adjusted(0.5, 0.5, -0.5, -0.5))


class TaskRow(QWidget):
    """Clickable checklist row: circle, wrapped text, colour tag, optional extra button."""
    clicked = Signal()

    def __init__(self, text: str, tag: str, checked: bool = False, tooltip: str = "", extra: QWidget | None = None,
                 tag_text: str | None = None, parent=None):
        super().__init__(parent)
        fg, bg, accent = CAT.get(tag, CAT["DSA"])
        self.setCursor(Qt.PointingHandCursor)
        self.setAttribute(Qt.WA_Hover)
        self.setMinimumHeight(34)
        lay = QHBoxLayout(self)
        lay.setContentsMargins(6, 4, 6, 4)
        lay.setSpacing(9)
        lay.addWidget(CheckCircle(accent, checked, 16), 0, Qt.AlignVCenter)
        full = text
        self.full_text = text
        if len(text) > 60:
            text = text[:58].rsplit(" ", 1)[0].rstrip(",;:·(") + " …"
            tooltip = tooltip if tooltip and tooltip != full else full
        t = label(text, 13, 400, "#7b828c" if checked else INK, wrap=True)
        if checked:
            f = t.font()
            f.setStrikeOut(True)
            t.setFont(f)
        t.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        lay.addWidget(t, 1)
        if extra is not None:
            lay.addWidget(extra, 0, Qt.AlignVCenter)
        lay.addWidget(chip(tag_text or tag, fg, bg, 10), 0, Qt.AlignVCenter)
        if tooltip:
            self.setToolTip(tooltip)
        self.hover = False

    def enterEvent(self, e):
        self.hover = True
        self.update()

    def leaveEvent(self, e):
        self.hover = False
        self.update()

    def paintEvent(self, _):
        if self.hover:
            p = QPainter(self)
            p.setRenderHint(QPainter.Antialiasing)
            p.setPen(Qt.NoPen)
            p.setBrush(QColor("#f1f3f6"))
            p.drawRoundedRect(self.rect(), 8, 8)

    def mousePressEvent(self, e):
        self._press = e.position().toPoint()
        e.accept()                      # don't let a click on a row start a window drag

    def mouseReleaseEvent(self, e):
        p = e.position().toPoint()
        moved = (p - getattr(self, "_press", p)).manhattanLength() > 6
        if e.button() == Qt.LeftButton and self.rect().contains(p) and not moved:
            self.clicked.emit()


class Switch(QWidget):
    toggled = Signal(bool)

    def __init__(self, on: bool, parent=None):
        super().__init__(parent)
        self.setFixedSize(40, 22)
        self.on = on
        self.setCursor(Qt.PointingHandCursor)

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.setPen(Qt.NoPen)
        p.setBrush(QColor(BLUE if self.on else "#c5cad1"))
        p.drawRoundedRect(self.rect(), 11, 11)
        p.setBrush(QColor("white"))
        x = self.width() - 20 if self.on else 2
        p.drawEllipse(QRectF(x, 2, 18, 18))

    def mouseReleaseEvent(self, e):
        self.on = not self.on
        self.update()
        self.toggled.emit(self.on)


class IconButton(QPushButton):
    """Round button that paints a simple stroke icon."""

    def __init__(self, icon: str, size: int = 36, fg: str = INK, bg: str = "#f1f3f6", tip: str = "", parent=None):
        super().__init__(parent)
        self.icon_name, self.fg, self.bg = icon, fg, bg
        self.setFixedSize(size, size)
        self.setCursor(Qt.PointingHandCursor)
        self.setToolTip(tip)
        self.setAccessibleName(tip or icon)
        self.setStyleSheet("QPushButton { border: none; background: transparent; }")

    def sizeHint(self):
        return QSize(self.width(), self.height())

    def set_icon(self, icon: str, bg: str | None = None):
        self.icon_name = icon
        if bg:
            self.bg = bg
        self.update()

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        bg = QColor(self.bg)
        if self.underMouse():
            bg = bg.darker(108)
        p.setPen(Qt.NoPen)
        p.setBrush(bg)
        p.drawEllipse(QRectF(0, 0, self.width(), self.height()))
        c = self.width() / 2
        pen = rpen(QColor(self.fg), 1.6)
        p.setPen(pen)
        p.setBrush(Qt.NoBrush)
        path = QPainterPath()
        n = self.icon_name
        if n == "fwd":
            path.moveTo(c - 2, c - 5); path.lineTo(c + 3, c); path.lineTo(c - 2, c + 5)
        elif n == "back":
            path.moveTo(c + 2, c - 5); path.lineTo(c - 3, c); path.lineTo(c + 2, c + 5)
        elif n == "expand":
            path.moveTo(c + 1, c - 5); path.lineTo(c + 5, c - 5); path.lineTo(c + 5, c - 1)
            path.moveTo(c + 5, c - 5); path.lineTo(c + 0.5, c - 0.5)
            path.moveTo(c - 1, c + 5); path.lineTo(c - 5, c + 5); path.lineTo(c - 5, c + 1)
            path.moveTo(c - 5, c + 5); path.lineTo(c - 0.5, c + 0.5)
        elif n == "clock":
            path.addEllipse(QRectF(c - 5.5, c - 4.5, 11, 11))
            path.moveTo(c, c - 1.5); path.lineTo(c, c + 1); path.lineTo(c + 2, c + 2.3)
            path.moveTo(c - 1.8, c - 7); path.lineTo(c + 1.8, c - 7)
        elif n == "close":
            path.moveTo(c - 4, c - 4); path.lineTo(c + 4, c + 4)
            path.moveTo(c + 4, c - 4); path.lineTo(c - 4, c + 4)
        elif n == "more":
            p.setPen(Qt.NoPen); p.setBrush(QColor(self.fg))
            for dx in (-5, 0, 5):
                p.drawEllipse(QRectF(c + dx - 1.5, c - 1.5, 3, 3))
        elif n == "link":
            path.moveTo(c - 1, c - 4); path.lineTo(c + 4, c - 4); path.lineTo(c + 4, c + 1)
            path.moveTo(c + 4, c - 4); path.lineTo(c - 3, c + 3)
        elif n == "retry":
            path.arcMoveTo(QRectF(c - 5, c - 5, 10, 10), 60)
            path.arcTo(QRectF(c - 5, c - 5, 10, 10), 60, 280)
            path.moveTo(c + 3.5, c - 6.5); path.lineTo(c + 3, c - 3.5); path.lineTo(c + 6, c - 3)
        elif n == "eye":
            path.moveTo(c - 6, c)
            path.quadTo(c, c - 6, c + 6, c)
            path.quadTo(c, c + 6, c - 6, c)
            p.drawPath(path)
            path = QPainterPath()
            p.drawEllipse(QRectF(c - 2, c - 2, 4, 4))
        elif n == "eye-off":
            path.moveTo(c - 6, c)
            path.quadTo(c, c - 6, c + 6, c)
            path.quadTo(c, c + 6, c - 6, c)
            path.moveTo(c - 5, c + 5); path.lineTo(c + 5, c - 5)
        elif n in ("play", "pause"):
            p.setPen(Qt.NoPen); p.setBrush(QColor(self.fg))
            if n == "play":
                tri = QPainterPath(); tri.moveTo(c - 3, c - 5); tri.lineTo(c - 3, c + 5); tri.lineTo(c + 5, c); tri.closeSubpath()
                p.drawPath(tri)
            else:
                p.drawRoundedRect(QRectF(c - 4.5, c - 5, 3, 10), 1, 1)
                p.drawRoundedRect(QRectF(c + 1.5, c - 5, 3, 10), 1, 1)
        p.drawPath(path)
