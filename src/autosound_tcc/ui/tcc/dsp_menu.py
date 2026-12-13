"""The DSP section's one header line and its «⋯» menu (finding 206, the Arbiter 2026-11-26).

Before: under «▾ DSP» the version sat on a line of its own, then «Перевірити налаштування» and
«Показати версію…» each on a line of their own, both cut, and «Збережено в DSP…» in the header beside
the title cut the column by 7-28 px (finding 202). Now the header is one line — `▾ DSP ● v_004 ⋯` —
and every action of the section is an item of the menu behind `⋯` (the session's proposal, his OK:
the gear reads as the app's settings), its text whole: «Перевірити налаштування…», «Показати
версію…», and «Збережено в DSP…» when it is offered, after a separator. What an action leaves on
the section (the version looked at, and the way back) is on a grey strip under the header line
(`shown_version.row`), so a closed menu hides nothing that matters.

Each item is a `QAction` owned by the module that acts on it (`FileCheck.button`,
`window._shown_pick`, `window._cfg_btn`); this module only builds the button, the menu and their
order. Out of `main_window.py`, which may not grow (`tests/test_structure_ratchet.py`).
"""

from __future__ import annotations

from PySide6.QtCore import QPoint, Qt
from PySide6.QtGui import QAction
from PySide6.QtWidgets import QMenu, QSizePolicy, QToolButton

from autosound_tcc.ui.tcc import i18n


class ActionTip:
    """A menu item's hover, with the `set_text`/`text` a button's `HoverTip` has: the menu shows
    it (`setToolTipsVisible`), the item keeps it while the menu is closed."""

    def __init__(self, action: QAction, text: str = "") -> None:
        self._action = action
        self.set_text(text)

    def set_text(self, text: str) -> None:
        self._action.setToolTip(text or "")

    def text(self) -> str:
        return self._action.toolTip()


def action(window, text: str) -> QAction:
    """An item for the DSP menu, owned by the window: alive as long as the window is."""
    item = QAction(text, window)
    # Without a tooltip of its own, a QAction shows its text as one; an item with no hover shows none.
    item.setToolTip("")
    return item


def build(window, items) -> QToolButton:
    """The `⋯` at the header line's right end and its menu: `items` in order, `None` a separator.
    Qt hides a separator with no visible item after it, so an item that is not offered leaves
    no stray line. Kept as `window._dsp_more` and `window._dsp_menu`."""
    menu = QMenu(window)
    menu.setToolTipsVisible(True)
    menu.setSeparatorsCollapsible(True)
    for item in items:
        if item is None:
            menu.addSeparator()
        else:
            menu.addAction(item)
    button = QToolButton()
    button.setText("⋯")
    button.setProperty("class", "dsp-more")
    button.setCursor(Qt.CursorShape.PointingHandCursor)
    button.setAccessibleName(i18n.t("dspMoreActions"))
    button.setToolTip(i18n.t("dspMoreActions"))
    button.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
    button.setFixedWidth(22)
    # Clicked, it opens the menu and does not fold the section: the header's own click is a
    # mouse press on the header, which a child button takes for itself.
    button.clicked.connect(lambda _checked=False: open_menu(window))
    button.setVisible(False)
    window._dsp_more = button
    window._dsp_menu = menu
    window._dsp_section.add_header_widget(button)
    return button


def offered(window) -> list[QAction]:
    """The items the menu would show now, in order."""
    return [item for item in window._dsp_menu.actions() if not item.isSeparator() and item.isVisible()]


def sync(window, has_version: bool) -> None:
    """The `⋯` is there while the section has a version to act on, and nothing is offered without one."""
    window._dsp_more.setVisible(bool(has_version))
    window._dsp_more.setToolTip(i18n.t("dspMoreActions"))
    window._dsp_more.setAccessibleName(i18n.t("dspMoreActions"))


def open_menu(window) -> None:
    button = window._dsp_more
    window._dsp_menu.exec(button.mapToGlobal(QPoint(button.width() - window._dsp_menu.sizeHint().width(),
                                                    button.height())))
