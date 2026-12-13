"""The left panel's top-level accordion: Project params / System params / Car audio analysis /
DSP / ... (user request 2026-07-28) -- one collapsible `SidebarSection` per top-level item,
styled like the old static left-panel header bar (`.phead`) but clickable, with a twist triangle
matching the DSP-tree's `.ghead` group headers (`dsp_tree.TreeGroupSection`). Each section owns a
`body_layout()` that callers fill with whatever that section shows (the DSP tree, a flat params
list, or a "no data yet" placeholder) -- this module only owns the collapsible chrome.
"""

from __future__ import annotations

from typing import Optional

from PySide6.QtCore import QSettings, Qt
from PySide6.QtWidgets import QHBoxLayout, QLabel, QSizePolicy, QVBoxLayout, QWidget

from autosound_tcc.ui.tcc.labels import ElidedLabel
from autosound_tcc.ui.tcc import discard
from autosound_tcc.ui.tcc.theme import apply_caps


def _collapsed_key(section_id: str) -> str:
    return f"ui/sidebar_collapsed/{section_id}"


class SidebarSection(QWidget):
    """One top-level, collapsible left-panel section. Collapse state persists per section id via
    QSettings, same convention as `dsp_tree.TreeGroupSection`/`ParamsSection`."""

    def __init__(
        self, section_id: str, title: str, settings: QSettings, default_collapsed: bool = True,
        sub_below: bool = False,
    ) -> None:
        super().__init__()
        self._id = section_id
        self._settings = settings
        collapsed = settings.value(_collapsed_key(section_id), default_collapsed, type=bool)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        self._header = QWidget()
        self._header.setProperty("class", "sidebar-head")
        self._header.setCursor(Qt.CursorShape.PointingHandCursor)
        # Fixed vertical policy -- without it, a widget with extra room to give (only "DSP" gets
        # `stretch=1` in the outer left-panel layout) and no other stretch-priority sibling to hand
        # it to (true when body is collapsed/hidden) gets stretched to fill that room itself, even
        # at stretch factor 0 (verified empirically). Fixed makes that impossible regardless of
        # collapse state, so the header always stays pinned to its own sizeHint.
        self._header.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        column = QVBoxLayout(self._header)
        column.setContentsMargins(0, 0, 0, 0)
        column.setSpacing(0)
        head_layout = QHBoxLayout()
        head_layout.setContentsMargins(12, 8, 12, 2 if sub_below else 8)
        head_layout.setSpacing(8)
        column.addLayout(head_layout)
        self._twist = QLabel()
        self._twist.setProperty("class", "tw")
        head_layout.addWidget(self._twist)
        # Both elide, for the same reason the rows below them do: a header is the widest thing in
        # the panel as soon as its sub says something real -- `Audiotec-Fischer Helix DSP Ultra S`
        # under "DSP" -- and a header that insists on its width makes the whole column scroll
        # sideways, taking every row's right-hand end with it.
        # The title asks for its natural width and keeps it whenever the panel allows -- two
        # sections both reading "ПАРАМ…" is worse than no sub at all. The sub gives ground first.
        self._title_label = ElidedLabel(title, min_width=70, policy=QSizePolicy.Policy.Maximum)
        self._title_label.setProperty("class", "sidebar-title sec-title")
        apply_caps(self._title_label, spacing_px=1.4)
        self._fit_title_floor()
        head_layout.addWidget(self._title_label)
        # A state dot before the sub, for a section whose sub is a thing with a state — the DSP's
        # configuration in the processor, yellow or green (the Arbiter, 2026-09-23). The `tl-*`
        # classes are the traffic lights the rest of the window uses.
        self._dot = QLabel()
        self._dot.setFixedSize(9, 9)
        self._dot.setVisible(False)
        self._sub_label = ElidedLabel("")
        self._sub_label.setProperty("class", "phead-sub")
        # `sub_below`: the dot and the sub on a line of their own, where a section's status must
        # read whole at the column's narrowest (tcc#235: «не ві…»).
        sub_layout = head_layout
        if sub_below:
            sub_layout = QHBoxLayout()
            sub_layout.setContentsMargins(12, 0, 12, 8)
            sub_layout.setSpacing(6)
            column.addLayout(sub_layout)
        sub_layout.addWidget(self._dot)
        sub_layout.addWidget(self._sub_label, 1)
        if sub_below:
            # On the header line the sub itself takes the room left (stretch 1): a stretch beside it
            # took half of it, and a version on one line with the DSP's title (finding 206) was
            # cut while that half stood empty.
            head_layout.addStretch(1)
        self._head_layout = head_layout
        #: The controls `add_header_widget` put at the line's right end, counted in `head_need`.
        self._extra: list[QWidget] = []
        self._header.mousePressEvent = self._on_header_clicked  # type: ignore[assignment]
        outer.addWidget(self._header, 0, Qt.AlignmentFlag.AlignTop)

        self._body = QWidget()
        self._body_layout = QVBoxLayout(self._body)
        self._body_layout.setContentsMargins(0, 0, 0, 0)
        self._body_layout.setSpacing(0)
        # stretch=1: when the *outer* left-panel layout hands this whole section extra vertical
        # room (only "DSP" gets `stretch=1` there), that room must go to the body -- e.g. the DSP
        # tree's own QScrollArea, which otherwise sized itself to its content and left a big blank
        # gap below it (user report 2026-07-28) rather than actually filling/scrolling the section.
        # Combined with the header's Fixed policy above, this also keeps the header pinned when
        # body is collapsed (hidden) instead of inflating to soak up the room itself.
        outer.addWidget(self._body, 1)

        self._set_collapsed(collapsed)

    def body_layout(self) -> QVBoxLayout:
        return self._body_layout

    def head_need(self) -> int:
        """The header's width with its title whole and its sub at the floor, the dot counted
        whether it shows yet or not (a project's load shows it after the sheet is measured)."""
        head, margins = self._head_layout, self._head_layout.contentsMargins()
        extra = sum(widget.sizeHint().width() + head.spacing() for widget in self._extra)
        return (margins.left() + margins.right() + self._twist.minimumSizeHint().width()
                + self._title_label.sizeHint().width() + self._dot.width()
                + self._sub_label.minimumWidth() + 3 * head.spacing() + extra)

    def set_title(self, text: str) -> None:
        self._title_label.setText(text)
        self._fit_title_floor()

    #: The title's floor: whole up to this width, so two sections never both read «ПАРАМ…».
    TITLE_FLOOR_PX = 70

    def _fit_title_floor(self) -> None:
        """A title shorter than the floor keeps its own width as its floor: «DSP» held 70 px for
        ~35 of text, room its header line's version needed (finding 206)."""
        label = self._title_label
        natural = label.fontMetrics().horizontalAdvance(getattr(label, "_full", label.text())) + 2
        label.set_min_width(min(self.TITLE_FLOOR_PX, natural))

    def set_sub(self, text: str) -> None:
        self._sub_label.setText(text)

    def set_sub_level(self, level: Optional[str]) -> None:
        """Colour the sub by its severity (`sev` in the sheet); None for its quiet default."""
        self._sub_label.setProperty("sev", level)
        self._sub_label.style().unpolish(self._sub_label)
        self._sub_label.style().polish(self._sub_label)

    def set_dot(self, status: Optional[str]) -> None:
        """A `tl-<status>` dot before the sub, or none."""
        self._dot.setVisible(status is not None)
        if status is not None:
            self._dot.setProperty("class", f"tl tl-{status}")
            self._dot.style().unpolish(self._dot)
            self._dot.style().polish(self._dot)

    def set_sub_tip(self, text: str) -> None:
        """Set after the sub it is about: `set_tip` keeps it through the resizes that re-cut the
        label, where `setToolTip` lasted until the next one."""
        self._sub_label.set_tip(text)
        self._dot.setToolTip(text)

    def dot_status(self) -> Optional[str]:
        if not self._dot.isVisible() and self._dot.isHidden():
            return None
        cls = str(self._dot.property("class") or "")
        return cls.rsplit("tl-", 1)[-1] if "tl-" in cls else None

    def sub_text(self) -> str:
        return self._sub_label.text()

    def add_header_widget(self, widget: QWidget) -> None:
        """A control at the right end of the header — clicked, it does its own thing and does not
        fold the section. The line's right margin and its gaps narrow to make room for it."""
        margins = self._head_layout.contentsMargins()
        # 4 and 4: on CI's DejaVu Sans the DSP line's «v_003 · in the DSP: v_002» needs 141 px and had 137
        # at the default 260 px column with 6 and 6 (finding 206).
        self._head_layout.setContentsMargins(margins.left(), margins.top(), 4, margins.bottom())
        self._head_layout.setSpacing(4)
        self._head_layout.addWidget(widget)
        self._extra.append(widget)

    def _on_header_clicked(self, event) -> None:
        self._set_collapsed(not self._body.isHidden())
        self._settings.setValue(_collapsed_key(self._id), self._body.isHidden())

    def _set_collapsed(self, collapsed: bool) -> None:
        self._body.setHidden(collapsed)
        self._twist.setText("▸" if collapsed else "▾")


def _group_collapsed_key(group_id: str) -> str:
    return f"ui/sidebar_group_collapsed/{group_id}"


class CollapsibleGroup(QWidget):
    """A second-level collapsible group *inside* a `SidebarSection` — styled like the DSP tree's
    `.ghead` group headers so the two panels read as the same hierarchy, but owning nothing but
    the chrome: callers fill `body_layout()`.

    Its collapse state lives under its own QSettings prefix, deliberately not the tree's
    `ui/tree_collapsed/...`: the same group id (`physical_outputs`) appears in both panels and
    they are looked at for different reasons — the tree is the working surface, this is the whole
    rig — so collapsing one must not fold the other.
    """

    def __init__(
        self,
        group_id: str,
        title: str,
        settings: QSettings,
        count: str = "",
        default_collapsed: bool = True,
    ) -> None:
        super().__init__()
        self._id = group_id
        self._settings = settings
        collapsed = settings.value(
            _group_collapsed_key(group_id), default_collapsed, type=bool
        )

        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        self._header = QWidget()
        self._header.setProperty("class", "ghead")
        self._header.setCursor(Qt.CursorShape.PointingHandCursor)
        self._header.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        head_layout = QHBoxLayout(self._header)
        head_layout.setContentsMargins(8, 4, 8, 4)
        head_layout.setSpacing(6)
        self._twist = QLabel()
        self._twist.setProperty("class", "tw")
        head_layout.addWidget(self._twist)
        title_label = QLabel(title.upper())
        title_label.setProperty("class", "sec-title")
        apply_caps(title_label, spacing_px=1.0)
        head_layout.addWidget(title_label)
        if count:
            count_label = QLabel(count)
            count_label.setProperty("class", "cnt")
            head_layout.addWidget(count_label)
        head_layout.addStretch(1)
        self._header.mousePressEvent = self._on_header_clicked  # type: ignore[assignment]
        outer.addWidget(self._header)

        self._body = QWidget()
        self._body_layout = QVBoxLayout(self._body)
        self._body_layout.setContentsMargins(0, 0, 0, 0)
        self._body_layout.setSpacing(0)
        outer.addWidget(self._body)

        self._set_collapsed(collapsed)

    def body_layout(self) -> QVBoxLayout:
        return self._body_layout

    def is_collapsed(self) -> bool:
        return self._body.isHidden()

    def _on_header_clicked(self, event) -> None:
        self._set_collapsed(not self._body.isHidden())
        self._settings.setValue(_group_collapsed_key(self._id), self._body.isHidden())

    def _set_collapsed(self, collapsed: bool) -> None:
        self._body.setHidden(collapsed)
        self._twist.setText("▸" if collapsed else "▾")


def clear_layout(layout: QVBoxLayout) -> None:
    """Remove and dispose of every widget in `layout` -- shared by callers that rebuild a
    section's body from scratch on project load (same setParent(None)+deleteLater() pattern as
    `dsp_tree.DspTreeWidget.set_view`, for the same reason: setParent(None) drops the widget from
    the visual tree immediately instead of leaving a stale, un-laid-out child around until the
    next event-loop pass)."""
    while layout.count():
        item = layout.takeAt(0)
        widget = item.widget()
        if widget:
            discard.drop(widget)
