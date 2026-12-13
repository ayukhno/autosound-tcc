"""«Показати версію…» (#249): one version looked at in the DSP tree, read-only.

`window._view` stays HEAD, whatever is looked at. That is what every reader that ACTS reads — the
channel switches, the delay panel's present values, the listening and protective dialogs, «Збережено
в DSP…», the preset the measurement panel and `get_tcc_state` are told — so none of them can be handed
a version somebody is merely looking at. Only what DRAWS asks `on_screen`: the tree, the pane, the
control layout's tabs, the dots, the width floor.

A key names the version (`v_002`, or `SQ/v_004` from another slot, as compare keys do). It is kept
through a language or theme change and through control mode, and through a watcher's reload that moved
nothing (a session rewriting `project.json`); a preset switch takes it back to HEAD, and so does a
watcher's reload that found HEAD or the set of versions changed, which says so once. A version that
cannot be read or drawn goes back to HEAD too, said. Out of `main_window.py`, which may not grow.

Finding 206 (the Arbiter, 2026-11-26): «Показати версію…» is an item of the DSP header's `⋯` menu
(`dsp_menu`), and its list is a box of a bounded height with an ordinary scrollbar — a menu of ~60
versions ran past the screen and scrolled by its edge arrows. The header names the current version
only; which version is on screen, and of which preset, is said on a grey strip under the header,
with «← Назад до поточної» under it in orange. With the current one on screen there is no strip.
"""

from __future__ import annotations

import functools
from typing import Callable, Optional

from PySide6.QtCore import QPoint, Qt
from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import (
    QAbstractItemView, QFrame, QLabel, QListWidget, QListWidgetItem, QPushButton, QSizePolicy, QVBoxLayout, QWidget,
)

from autosound_tcc.core import app_log
from autosound_tcc.state import ledger_line
from autosound_tcc.ui.tcc import dsp_check, dsp_menu, i18n, window_folder
from autosound_tcc.ui.tcc.detail_pane import is_other_preset


def key_of(window) -> Optional[str]:
    """The version looked at (`v_002`, `SQ/v_004`), or None for HEAD."""
    return getattr(window, "_shown_key", None)


def on_screen(window):
    """The view drawn: the looked-at version, or HEAD (`window._view`)."""
    looked_at = getattr(window, "_looked_at", None)
    return looked_at if looked_at is not None else getattr(window, "_view", None)


def _split(window, key: str) -> tuple[Optional[str], str]:
    return tuple(key.split("/", 1)) if is_other_preset(key) else (window._loaded_preset, key)


def _said(window, key: str) -> str:
    of, version = _split(window, key)
    text = ledger_line.label(window_folder.state_root(window), version)
    return f"{text} · {of}" if is_other_preset(key) else text


def _on_strip(window, key: str) -> str:
    """The version on screen as the strip names it: its preset always, then the version — the
    header «v_004 (показано v_004)» said whose v_004 only on the line below it (finding 206)."""
    of, version = _split(window, key)
    return f"{of} · {ledger_line.label(window_folder.state_root(window), version)}"


def read(window, load: Callable, root, profile):
    """The view to draw now. A version that cannot be read is said, and HEAD is drawn."""
    key = key_of(window)
    window._looked_at = None
    if key is not None:
        of, version = _split(window, key)
        try:
            window._looked_at = load(str(root), of, profile, version=version)
        except Exception as exc:  # noqa: BLE001 - gone or broken: a word and back to HEAD, not a crash
            app_log.logger().warning("the version looked at, %s of %s, could not be read: %s: %s",
                                     version, of, type(exc).__name__, exc, exc_info=exc)
            window._shown_key = None
            window._status_strip.notify(
                i18n.t("shownVersionUnreadable").format(version=version), level="warn",
                dismissible=True)
    return on_screen(window)


def offer_compare(window, load: Callable, root, preset: str, profile: dict,
                  current: Optional[str]) -> None:
    """«Порівняти з» for the channel tables: the other versions, newest first, each with the
    names it was saved under in the device; selected by default is the PREVIOUS one (the Arbiter,
    2026-09-23: «за замовчанням попередній»). With a version looked at, the list is that
    version's: it is what the left side of a comparison is, and its slot's list is the one offered.

    Previous is the ancestry, never the number below (hub #198): SQ-2 (v_006) is compared with SQ-1
    (v_003) even with v_004 and v_005 banked for another preset between them. The method stores that
    at save time; `ledger_line.previous_of` reads it.

    After this preset's versions come the other presets' (the Arbiter, 2026-09-25, finding 66:
    «порівнювати не тільки v_xxx в поточній конфігурації, але і з іншими конфігураціями»), keyed
    `SQ/v_004` so the loader reads each from its own preset."""
    key = key_of(window)
    looked_at = key is not None
    if looked_at:
        preset, current = _split(window, key)
    own, default, labels, others = ledger_line.compare_offer(root, preset, current)

    def read_one(key: str, _root=str(root), _preset=preset, _profile=profile, _load=load):
        of, version = key.split("/", 1) if is_other_preset(key) else (_preset, key)
        return _load(_root, of, _profile, version=version)

    # One read per version: the pane, the control layout's tabs and the dots all ask for it.
    loader = functools.lru_cache(maxsize=16)(read_one)
    # `preset`, `current`, `looked_at` and the checked marks ride along after `others` (5 to 8) so
    # `control_layout._fill_compare` can head and grey the own group the same way (tcc#103) --
    # appended, not inserted, so the existing `len(args) > 3`/`> 4` reads stay right.
    checks = dsp_check.marks(root, preset, own, others, profile, window_folder.shown(window))
    window._compare_args = (own, default, loader, labels, others, preset, current, looked_at, checks)
    window._compare_key = default
    window._detail.set_compare_choices(own, default, loader, labels=labels, others=others,
                                       preset=preset, current=current, looked_at=looked_at, checks=checks)
    window._sync_status_dots()


def sub(window, text: str) -> str:
    """The header names the current version only (finding 206): the one on screen is the strip's."""
    return text


#: The strip's back button: TCC's orange ring, and the strip's only control (finding 206).
BACK_CLASS = "link-btn shown-back"


def row(window) -> QWidget:
    """The grey strip under the header line: which version is on screen, and of which preset, and
    under it «← Назад до поточної». Shown only while a version other than the current is on screen."""
    widget = QFrame()
    widget.setProperty("class", "shown-strip")
    widget.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
    outer = QVBoxLayout(widget)
    outer.setContentsMargins(10, 4, 10, 4)
    outer.setSpacing(0)
    box = QFrame()
    box.setProperty("class", "shown-strip-box")
    column = QVBoxLayout(box)
    column.setContentsMargins(10, 8, 10, 8)
    column.setSpacing(8)
    # Wraps, at the column's width and never wider: a word-wrapping label's minimum is its longest
    # word, and `Ignored` keeps a long preset name from setting the left column's width (tcc#235).
    window._shown_mark = QLabel("")
    window._shown_mark.setProperty("class", "shown-mark")
    window._shown_mark.setWordWrap(True)
    window._shown_mark.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
    window._shown_back = QPushButton("")
    window._shown_back.setProperty("class", BACK_CLASS)
    window._shown_back.setCursor(Qt.CursorShape.PointingHandCursor)
    window._shown_back.clicked.connect(lambda _c=False: back(window))
    column.addWidget(window._shown_mark)
    column.addWidget(window._shown_back, 0, Qt.AlignmentFlag.AlignLeft)
    outer.addWidget(box)
    widget.setVisible(False)
    window._shown_row = widget
    return widget


def pick_action(window):
    """«Показати версію…», an item of the DSP menu (`dsp_menu`)."""
    window._shown_pick = dsp_menu.action(window, i18n.t("shownVersionPick"))
    window._shown_pick.triggered.connect(lambda _c=False: _open_picker(window))
    window._shown_pick.setVisible(False)
    return window._shown_pick


def sync(window) -> None:
    """The strip and the menu's item, from the key and the language of the moment."""
    if getattr(window, "_shown_row", None) is None:
        return
    has_version = bool(window._has_project and getattr(window._view, "version", None))
    key = key_of(window)
    pick = getattr(window, "_shown_pick", None)
    if pick is not None:
        pick.setVisible(has_version)
        pick.setText(i18n.t("shownVersionPick"))
    if getattr(window, "_dsp_more", None) is not None:
        dsp_menu.sync(window, has_version)
    window._shown_row.setVisible(has_version and key is not None)
    window._shown_mark.setVisible(key is not None)
    window._shown_back.setVisible(key is not None)
    window._shown_back.setText("← " + i18n.t("shownVersionBack"))
    window._shown_mark.setText(i18n.t("shownVersionMark").format(version=_on_strip(window, key))
                               if key else "")
    window._shown_mark.setToolTip(window._shown_mark.text())


def clear(window) -> None:
    """Nothing looked at any more, and the strip says so."""
    window._shown_key = None
    window._looked_at = None
    sync(window)


def show(window, key: str) -> None:
    window._shown_key = key
    window._shown_line = ledger_line.line_mark(window_folder.state_root(window), window._loaded_preset)
    window._safe_load_project()


def back(window) -> None:
    """The one way back to HEAD."""
    window._shown_key = None
    window._safe_load_project()


def draw_failed(window, exc: Exception) -> None:
    """A project load that could not be drawn (`_safe_load_project`). With a version looked at it is
    that version's doing: the key goes, HEAD is drawn and the strip says so — left set, every
    later load fails the same way with an empty tree. On HEAD itself the last good view stays on
    screen and what happened is said (a ledger once said `slot: 1`, and `QLabel(int)` aborted the
    process): a panel that cannot draw, not a session that ends."""
    app_log.logger().exception("the project could not be drawn from disk")
    key = key_of(window)
    if key is None:
        window._status_strip.notify(i18n.t("projectRenderFailed").format(
            error=f"{type(exc).__name__}: {str(exc)[:200]}"), level="warn")
        return
    window._shown_key = None
    window._looked_at = None
    window._status_strip.notify(i18n.t("shownVersionUnreadable").format(version=_split(window, key)[1]),
                                level="warn", dismissible=True)
    window._safe_load_project()


def say_copied(window, said: str) -> None:
    """Where a copied EQ is said. A looked-at version's EQ can legitimately be copied; the sentence
    names it, so nobody pastes it believing it is the current one."""
    key = key_of(window)
    window._status_strip.notify(i18n.t("shownVersionCopied").format(
        version=_said(window, key), said=said) if key else said)


def reload_at_head(window, load: Callable[[], None]) -> None:
    """The watcher's reload. A write that moved nothing — a session rewriting `project.json` —
    keeps the version looked at. HEAD or the set of versions changed: what is on disk has moved,
    so HEAD goes back on screen, said once. A shown version that is gone says so in `read`."""
    key = key_of(window)
    if key is None:
        load()
        return
    held = getattr(window, "_shown_line", None)
    if held is not None and not ledger_line.moved(
            held, ledger_line.line_mark(window_folder.state_root(window), window._loaded_preset)):
        load()
        return
    window._shown_key = None
    load()
    window._status_strip.notify(i18n.t("shownVersionReset").format(
        version=getattr(window._view, "version", "") or ""), level="warn", dismissible=True)


#: The version list's height, at most, as a share of the screen it opens on (finding 206: a menu of
#: every version of nine presets ran past the screen).
LIST_SCREEN_SHARE = 0.5


def picker_entries(window) -> list[tuple[str, Optional[str], bool]]:
    """«Показати версію…»'s list, from `compare_offer`: `(text, key, offered)` for every version of
    every slot, a slot's heading first (no key). The current one and the one already shown are not
    offered (the way back is the strip's button)."""
    root = window_folder.state_root(window)
    preset = window._loaded_preset
    head = getattr(window._view, "file_version", None) or window._view.version
    offer = ledger_line.compare_offer(root, preset, head)
    shown = key_of(window)
    entries: list[tuple[str, Optional[str], bool]] = [(i18n.t("cmpOwnPreset").format(preset=preset), None, False)]
    for version in offer.own:
        label = offer.labels.get(version, version)
        if version == head:
            entries.append((i18n.t("cmpCurrentVersion").format(version=label), None, False))
        else:
            entries.append((label, version, version != shown))
    for other, items in offer.others:
        entries.append((i18n.t("cmpOtherPreset").format(preset=other), None, False))
        for key, label in items:
            entries.append((label, key, key != shown))
    return entries


class VersionList(QFrame):
    """The list of versions, as a popup: an ordinary list with an ordinary scrollbar, its height
    bounded by `LIST_SCREEN_SHARE` of the screen; a click on an offered version shows it."""

    def __init__(self, window) -> None:
        super().__init__(window, Qt.WindowType.Popup)
        self.setProperty("class", "panel version-list")
        self._window = window
        layout = QVBoxLayout(self)
        layout.setContentsMargins(4, 4, 4, 4)
        self.list = QListWidget()
        self.list.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.list.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.list.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.list.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        for text, key, offered in picker_entries(window):
            item = QListWidgetItem(text)
            item.setData(Qt.ItemDataRole.UserRole, key)
            if key is None:
                font = item.font()
                font.setBold(True)
                item.setFont(font)
            if not offered:
                item.setFlags(Qt.ItemFlag.NoItemFlags)
            self.list.addItem(item)
        self.list.itemClicked.connect(self._picked)
        self.list.itemActivated.connect(self._picked)
        layout.addWidget(self.list)

    def bounded_height(self, screen_height: int) -> int:
        rows = sum(self.list.sizeHintForRow(i) for i in range(self.list.count()))
        frame = 2 * self.list.frameWidth() + 8
        return max(80, min(rows + frame, int(screen_height * LIST_SCREEN_SHARE)))

    def key_at(self, row: int) -> Optional[str]:
        return self.list.item(row).data(Qt.ItemDataRole.UserRole)

    def offered_at(self, row: int) -> bool:
        return bool(self.list.item(row).flags() & Qt.ItemFlag.ItemIsEnabled)

    def _picked(self, item: QListWidgetItem) -> None:
        key = item.data(Qt.ItemDataRole.UserRole)
        if key is None or not (item.flags() & Qt.ItemFlag.ItemIsEnabled):
            return
        self.close()
        show(self._window, key)


def _open_picker(window) -> None:
    popup = VersionList(window)
    anchor = getattr(window, "_dsp_more", None)
    where = anchor.mapToGlobal(QPoint(anchor.width(), anchor.height())) if anchor is not None else QPoint(0, 0)
    screen = QGuiApplication.screenAt(where) or QGuiApplication.primaryScreen()
    available = screen.availableGeometry() if screen is not None else None
    height = popup.bounded_height(available.height() if available is not None else 800)
    width = max(240, popup.list.sizeHintForColumn(0) + 40)
    popup.resize(width, height)
    left = where.x() - width
    top = where.y()
    if available is not None:
        left = max(available.left(), min(left, available.right() - width))
        top = max(available.top(), min(top, available.bottom() - height))
    popup.move(left, top)
    popup.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
    popup.show()
