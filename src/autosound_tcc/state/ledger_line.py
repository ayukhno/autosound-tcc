"""The register's two layouts, and the configurations saved from it (hub #195, #198).

**Two layouts, chosen per project by one file** (hub #195, the skill's reader contract):

* old — a line per preset: `state/<preset>/v_NNN.json`, `state/<preset>/HEAD`, `registry.json`;
* new — ONE line per project: `state/versions/v_NNN.json`, numbered once, and `state/slots.json`,
  which says what each slot (preset) holds, which one is active, and the history of each.

`state/slots.json` present → the new layout. The skill's own `PresetHistory` and `Registry` read
both, and TCC's snapshot loading goes through them; what is here is the handful of places TCC
looked at the old tree by path — which presets exist, which files to watch, which versions to
offer for comparison.

**Configurations** (hub #198, SKL-052): a `v_NNN` is a full DSP state proposed at the desk, and it
may never be kept. What the tuner saves into a preset of the device he saves under a name of his
own — `SQ-1`, `FULL-v1`, `SQ-2` — and that name is what he talks about and compares. `slots.json`
carries them:

    "configs": {code: {version, slot, purpose, saved, previous: {code, version} | null,
                       history: [{version, saved}]}}
    "slots":   {slot: {..., "dsp_preset": <the preset's number in the device>}}

"Previous" is the ANCESTRY, never the number below: SQ-2 (v_006) continues SQ-1 (v_003), with
v_004 and v_005 banked for another preset in between. The skill computes it when the name is saved
and stores it; TCC reads it and does not walk the chain. A version that was never saved under a
name has its `parent` for a previous.

Reading `slots.json` is the contract; WRITING it is the skill's alone (`state.py config save`).
"""

from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path
from typing import NamedTuple, Optional

SLOTS_FILE = "slots.json"
VERSIONS_DIR = "versions"
_VER = re.compile(r"^v_(\d+)$")


def _number(version: str) -> int:
    match = _VER.match(version or "")
    return int(match.group(1)) if match else -1


def is_project_line(root) -> bool:
    """The new layout: one version line per project, `slots.json` beside it."""
    return (Path(root) / SLOTS_FILE).is_file()


def slots(root) -> dict:
    """`slots.json` as written, or `{}` — never an error: a file being rewritten reads as empty."""
    try:
        data = json.loads((Path(root) / SLOTS_FILE).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def active_slot(root) -> Optional[str]:
    """The registry's active slot, as the method's `Registry.get_active` reads it: `slots.json`'s
    `active` on the new layout, `registry.json`'s on the old. None where none is set or the file
    cannot be read now — the method then refuses no preset for it either."""
    root = Path(root)
    if is_project_line(root):
        data = slots(root)
    else:
        try:
            data = json.loads((root / "registry.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
    active = data.get("active") if isinstance(data, dict) else None
    return active if isinstance(active, str) and active else None


def presets(root) -> list[str]:
    """The presets (slots) that hold a version, in name order — on either layout."""
    root = Path(root)
    if is_project_line(root):
        entries = slots(root).get("slots") or {}
        return sorted(p for p, e in entries.items() if isinstance(e, dict) and e.get("version"))
    if not root.is_dir():
        return []
    return sorted(p.name for p in root.iterdir()
                  if p.is_dir() and not p.name.startswith(".") and any(p.glob("v_*.json")))


def version_path(root, preset: str, version: str) -> Path:
    root = Path(root)
    base = root / VERSIONS_DIR if is_project_line(root) else root / preset
    return base / f"{version}.json"


def versions(root, preset: str) -> list[str]:
    """The versions to offer beside `preset`'s, oldest first.

    On the project line that is EVERY version: a configuration's previous may have been banked
    for another slot, and the numbers are one sequence. On the old layout, the preset's own.
    """
    root = Path(root)
    folder = root / VERSIONS_DIR if is_project_line(root) else root / preset
    names = [p.stem for p in folder.glob("v_*.json") if _VER.match(p.stem)]
    return sorted(names, key=_number)


#: `_entry`'s answers, one slot per version file: `{path: ((path, st_mtime_ns, st_size), Entry)}`
#: (#172, #203, #251). A slot is replaced when its file changes: a version may gain its file
#: record after it was banked, so a version file is not assumed to be written once.
_ENTRIES: dict = {}


class SavedFile(NamedTuple):
    """A preset file saved from the DSP, as a version records it (#251): the file's name, its md5
    (what is recorded, short or full), when it was saved and when that was recorded, as «DD.MM.YYYY
    HH:MM». A field the record does not give is None."""

    name: str
    md5: Optional[str]
    saved: Optional[str]
    recorded: Optional[str]
    #: The rows the method could not compare, in its own words, where the comparison found nothing
    #: different (the Arbiter, 2026-11-22, W-14 acceptance B1): said on the mark's hover.
    unknown: tuple[str, ...] = ()


class Entry(NamedTuple):
    """What a version's own file says of it: the preset it was proposed for, the day it was made,
    whether every channel row is entered, and the saved files it records."""

    preset: Optional[str] = None
    day: Optional[str] = None
    entered: bool = False
    files: tuple[SavedFile, ...] = ()


#: A status past `proposed`: the row was entered (`applied`), and may since have been measured.
_ENTERED = ("applied", "measured")
#: Top-level dicts of a version that are not channel tiers.
_NOT_TIERS = ("channels", "preset_settings", "provenance", "roles", "banked_ear_verdicts", "virtual_eq_ptr")
_MD5 = re.compile(r"^[0-9a-fA-F]{6,32}$")
#: The one sentence the ledgers really write: `<path>.pct6 (md5 <hex>…)`, then at most «decoded
#: read-only». Anything else is prose about a file, which is no record of having read it.
_RECORD_IN_TEXT = re.compile(
    r"^\s*((?:(?!\.pct6).)+\.pct6)\s*\(md5\s+([0-9a-fA-F]{6,32})(?:…|\.\.\.)?\)"
    r"(?:\s+decoded read-only)?\s*$", re.IGNORECASE)
#: `verified_by_file` said false, in any of the spellings a ledger has.
_NOT_VERIFIED = {"false", "0", "no"}


def _day(created) -> Optional[str]:
    """`created` as the local day, `DD.MM` (#203); None when it is not a readable timestamp."""
    if not isinstance(created, str):
        return None
    try:
        moment = datetime.fromisoformat(created)
        if moment.tzinfo is not None:
            # `OverflowError` at the year-1/9999 edges, `OSError` on Windows before 1970: a day
            # that cannot be placed is no day, not a project that fails to load (#203).
            moment = moment.astimezone()
    except (ValueError, OverflowError, OSError):
        return None
    return moment.strftime("%d.%m")


def _stamp(value) -> Optional[str]:
    """An ISO timestamp, the `DDMMYYYYHHMM` the method recorded for a saved file (rc1:
    `"291020261232"`), or the `dd.MM.yyyy hh:mm` it records now (CONTRACT.md item 14, as the file
    states it; W-14 acceptance A2), as «DD.MM.YYYY HH:MM», local where it says its zone; None if it is
    none of them."""
    if not isinstance(value, str):
        return None
    try:
        moment = (datetime.strptime(value, "%d%m%Y%H%M") if re.fullmatch(r"\d{12}", value)
                  else datetime.strptime(value.strip(), "%d.%m.%Y %H:%M")
                  if re.fullmatch(r"\s*\d{2}\.\d{2}\.\d{4} \d{2}:\d{2}\s*", value)
                  else datetime.fromisoformat(value))
        if moment.tzinfo is not None:
            moment = moment.astimezone()
    except (ValueError, OverflowError, OSError):
        return None
    return moment.strftime("%d.%m.%Y %H:%M")


def _leaf(path: str) -> str:
    """A file's name without its folders: a hover shows no path, a home path least of all."""
    return re.split(r"[\\/]", path.strip())[-1]


def _file_name(record: dict) -> str:
    """The file's own name in a `source_file` record: its `name`, else the leaf of its `path`."""
    name = record.get("name") or (record["path"] if isinstance(record.get("path"), str) else "")
    return _leaf(name) if isinstance(name, str) else ""


def _file_md5(record: dict) -> Optional[str]:
    """The record's md5, lower-cased, or None where it is not one."""
    md5 = record.get("md5")
    return md5.lower() if isinstance(md5, str) and _MD5.match(md5) else None


def _saved_file(record, created) -> Optional[SavedFile]:
    """One saved-file record in either shape, or None where it is no record: a real file name and
    a real md5, or nothing.

    `provenance.file` is a sentence on today's ledgers — `presets/a.pct6 (md5 ee627ad6…) decoded
    read-only` — and the method's `source_file` (3.3) is an object of name, path, md5, saved,
    read_at, compared. A field absent stays absent."""
    if isinstance(record, str):
        found = _RECORD_IN_TEXT.match(record)
        return SavedFile(_leaf(found.group(1)), found.group(2).lower(), None, _stamp(created)) if found else None
    if not isinstance(record, dict):
        return None
    name, md5 = _file_name(record), _file_md5(record)
    if not name or md5 is None:
        return None
    return SavedFile(name, md5, _stamp(record.get("saved")),
                     _stamp(record.get("read_at")) or _stamp(created), _unknowns(record.get("compared")))


class SourceFile(NamedTuple):
    """`preset_settings.source_file` as a whole (#256), read by the same rules as the mark's
    `SavedFile`. A field the record does not hold is None."""

    name: str
    md5: Optional[str]
    saved: Optional[str]
    read_at: Optional[str]
    pctool: Optional[str]
    device: Optional[str]
    #: A comparison is on record at all (`compared` not empty).
    compared: bool
    #: What the comparison found, or empty where it found nothing or none was made.
    differences: tuple[str, ...]
    #: A field was not what the method writes (a non-string name, a `compared` that is neither a
    #: string nor a list of strings): shown as far as it reads, and a word in the log (`preset_settings`).
    malformed: bool = False


def _when(record: dict, field: str) -> Optional[str]:
    """A timestamp field as `_stamp` says it, or the words the record holds where it is none."""
    value = record.get(field)
    if not isinstance(value, str) or not value.strip():
        return None
    return _stamp(value) or value.strip()


def source_file(record) -> Optional[SourceFile]:
    """`preset_settings.source_file`, whole, or None where the record is not an object at all."""
    if not isinstance(record, dict):
        return None

    def text(field: str) -> Optional[str]:
        value = record.get(field)
        return value.strip() if isinstance(value, str) and value.strip() else None

    compared = record.get("compared")
    if isinstance(compared, str):
        differences = (compared.strip(),) if _differs(compared) else ()
    elif isinstance(compared, (list, tuple)):
        differences = tuple(str(line) for line in compared)
    else:
        differences = () if compared is None else (str(compared)[:200],)
    malformed = ((record.get("name") is not None and not isinstance(record.get("name"), str))
                 or (record.get("md5") is not None and _file_md5(record) is None)
                 or (compared is not None and not isinstance(compared, (str, list, tuple))))
    return SourceFile(_file_name(record), _file_md5(record), _when(record, "saved"),
                      _when(record, "read_at"), text("pctool"), text("device"),
                      compared not in (None, "", [], ()), differences, malformed)


#: The counts line the method puts first in a list `compared` (CONTRACT.md item 14).
_TALLY = re.compile(r"compare-file\.v1:\s*(\d+) match,\s*(\d+) differs?,\s*(\d+) unknown", re.IGNORECASE)


def tally(compared) -> Optional[tuple[int, int, int]]:
    """`(match, differs, unknown)` of a list `compared`, read off its first line, or None where it
    has no such line (rc1's lists held the differences alone)."""
    if not isinstance(compared, (list, tuple)) or not compared or not isinstance(compared[0], str):
        return None
    found = _TALLY.match(compared[0].strip())
    return tuple(int(n) for n in found.groups()) if found else None


def _unknowns(compared) -> tuple[str, ...]:
    """The method's lines for the rows it could not compare, where nothing was found different."""
    if _differs(compared) or tally(compared) is None:
        return ()
    return tuple(str(line) for line in compared[1:] if " unknown" in str(line))


def _differs(compared) -> bool:
    """A comparison on record that is no statement of no difference. The method writes the string
    `"no difference"` when every row matches, else a list: its counts first, then a line a row that
    differs and a line a row it could not compare (item 14: «an unknown row is never written as no
    difference»). Unknown rows are not a difference (the Arbiter, 2026-11-22, W-14 acceptance B1:
    on a real file there always are some, and the mark never showed); a row that differs is, and so
    is a list with no counts (rc1's held the differences alone) or one that matched nothing — a
    comparison that compared nothing checked nothing. Nothing written is nothing compared."""
    if compared in (None, "", [], ()):
        return False
    if isinstance(compared, str):
        return compared.strip().lower() != "no difference"
    counts = tally(compared)
    return (counts is None or counts[1] > 0 or counts[0] == 0
            or any(" differs:" in str(line) for line in compared[1:]))


def _not_verified(value) -> bool:
    """`verified_by_file` false in any form (`false`, `"false"`, `0`); absent says nothing."""
    if value is None:
        return False
    return not value or (isinstance(value, str) and value.strip().lower() in _NOT_VERIFIED)


def _saved_files(data: dict) -> tuple[SavedFile, ...]:
    """The saved files a version records: `provenance.file`, and `preset_settings.source_file`.
    Any negative record — not verified by file, or compared and found different — vetoes the whole
    version: a good record beside it does not undo what the ledger says."""
    created = data.get("created")
    provenance = data.get("provenance") if isinstance(data.get("provenance"), dict) else {}
    settings = data.get("preset_settings") if isinstance(data.get("preset_settings"), dict) else {}
    source = settings.get("source_file")
    if (_not_verified(provenance.get("verified_by_file"))
            or (isinstance(source, dict) and _differs(source.get("compared")))):
        return ()
    # Only an object counts as `source_file`, as the tab reads it (`source_file`): the sentence
    # form is `provenance.file`'s.
    found = (_saved_file(provenance.get("file"), created),
             _saved_file(source, created) if isinstance(source, dict) else None)
    return one_per_file(f for f in found if f is not None)


def one_per_file(files) -> tuple[SavedFile, ...]:
    """`files` with one entry for each file: the same name with the same content (an md5 and its
    short form are one) is one file, whatever the two records of it are (#266 A1). The first one
    stays, and takes from the later what it does not say itself."""
    kept: list[SavedFile] = []
    for file in files:
        for at, have in enumerate(kept):
            if have.name == file.name and same_content(have.md5, file.md5):
                kept[at] = SavedFile(have.name, have.md5 if len(have.md5 or "") >= len(file.md5 or "") else file.md5,
                                     have.saved or file.saved, have.recorded or file.recorded,
                                     have.unknown or file.unknown)
                break
        else:
            kept.append(file)
    return tuple(kept)


def preset_waiting(status) -> bool:
    """A `preset_settings.status` of the method's that has not been entered in the DSP."""
    return status in ("candidate", "proposed")


def _entered(data: dict) -> bool:
    """Every channel row entered; a version with no channels is not. Rows of the other tiers count
    where they state a status: `attest` flips every tier, and the schema's virtual rows carry none.
    A proposed trim is not entered either (`preset_settings.status`, #256)."""
    rows = data.get("channels")
    if not isinstance(rows, dict) or not rows:
        return False
    settings = data.get("preset_settings")
    if isinstance(settings, dict) and preset_waiting(settings.get("status")):
        return False
    tiers = [t for k, t in data.items() if k not in _NOT_TIERS and isinstance(t, dict)]
    stated = [r for t in tiers for r in t.values() if isinstance(r, dict) and "status" in r]
    return all(isinstance(r, dict) and r.get("status") in _ENTERED for r in [*rows.values(), *stated])


def _entry(path: Path) -> Entry:
    """What a version's own file says of it, each field empty where the file does not say, or
    cannot be read.

    Remembered per file by its path, mtime and size (#172): every reload asks this of every
    version, on the GUI thread, and each one is a whole DSP state read for a few fields."""
    try:
        stat = path.stat()
    except OSError:
        return Entry()
    key = (str(path), stat.st_mtime_ns, stat.st_size)
    held = _ENTRIES.get(key[0])
    if held is None or held[0] != key:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return Entry()
        if not isinstance(data, dict):
            data = {}
        preset = data.get("preset")
        found = Entry(preset if isinstance(preset, str) and preset else None,
                      _day(data.get("created")), _entered(data), _saved_files(data))
        held = _ENTRIES[key[0]] = (key, found)
    return held[1]


def _made_for(root, version: str) -> Optional[str]:
    """The preset a project-line version was proposed for, as its own file says."""
    return _entry(version_path(root, "", version))[0]


def created_days(root, preset: str, versions: list[str]) -> dict[str, str]:
    """`{version: "DD.MM"}` — the day each of `versions` was made, from its own file (#203).

    A version whose file has no readable `created` is left out, and so is labelled with its number
    alone. Read through `_entry`, the same reader as the preset a version was made for."""
    days = {}
    for version in versions:
        day = _entry(version_path(root, preset, version))[1]
        if day:
            days[version] = day
    return days


class Loaded(NamedTuple):
    """`slots[slot].loaded` (#251, hub #325): the method's dated claim of what a DSP preset holds.
    `since` is «DD.MM.YYYY HH:MM», as `_stamp` says it; a field that cannot be believed is no claim."""

    slot: str
    version: str
    since: str
    source: str


def _loaded_of(slot: str, entry) -> Optional[Loaded]:
    """One slot's `loaded`, or None where it is absent or malformed: no claim is unknown, not HEAD."""
    record = entry.get("loaded") if isinstance(entry, dict) else None
    if not isinstance(record, dict):
        return None
    version, since, source = record.get("version"), _stamp(record.get("since")), record.get("source")
    if (not isinstance(version, str) or not _VER.match(version) or since is None
            or not isinstance(source, str) or not source.strip()):
        return None
    return Loaded(slot, version, since, source.strip())


#: `_loaded_claims`' answer per `slots.json`: `{path: ((path, mtime, size, inode), {slot: Loaded})}`.
_CLAIMS: dict = {}


def _loaded_claims(root) -> dict[str, Loaded]:
    """`{slot: claim}` from `slots.json`, read only when the file changes (asked on the GUI thread at
    every reload, like `_entry`). The method replaces the file, so the inode says a change the clock
    could miss. A file being rewritten reads as no claims and is not remembered."""
    path = Path(root) / SLOTS_FILE
    try:
        stat = path.stat()
    except OSError:
        return {}
    key = (str(path), stat.st_mtime_ns, stat.st_size, stat.st_ino)
    held = _CLAIMS.get(key[0])
    if held is None or held[0] != key:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {}
        entries = data.get("slots") if isinstance(data, dict) else None
        found = {slot: claim for slot, entry in (entries.items() if isinstance(entries, dict) else ())
                 if (claim := _loaded_of(slot, entry)) is not None}
        held = _CLAIMS[key[0]] = (key, found)
    return held[1]


def _on_the_line(root, claim: Loaded) -> bool:
    """A claim naming a version the line does not have is no claim. Checked at each ask, not in the
    memo: a version file may come or go while `slots.json` stays as it was."""
    return version_path(root, "", claim.version).is_file()


def loaded_in_dsp(root, slot: Optional[str]) -> Optional[Loaded]:
    """What the method says is in the DSP's preset for `slot`; None when it says nothing believable."""
    claim = _loaded_claims(root).get(slot) if isinstance(slot, str) else None
    return claim if claim is not None and _on_the_line(root, claim) else None


def loaded_by_version(root) -> dict[str, tuple[Loaded, ...]]:
    """`{version: every slot's claim that it is in the DSP}`: one version may stand in two presets."""
    found: dict[str, tuple[Loaded, ...]] = {}
    for claim in _loaded_claims(root).values():
        if _on_the_line(root, claim):
            found[claim.version] = (*found.get(claim.version, ()), claim)
    return found


def same_content(one: Optional[str], other: Optional[str]) -> bool:
    """Two md5s of the same content: equal, or one the short form of the other (a ledger's text
    keeps eight characters of it)."""
    return bool(one) and bool(other) and (one.startswith(other) or other.startswith(one))


def all_saved_files(root, preset: str) -> list[SavedFile]:
    """Every saved file any version records, on either layout: what «the same content» is found in."""
    root = Path(root)
    if is_project_line(root):
        return [f for v in versions(root, preset) for f in _entry(version_path(root, preset, v)).files]
    return [f for p in sorted({*presets(root), preset}) for v in versions(root, p)
            for f in _entry(version_path(root, p, v)).files]


def checked_files(root, preset: str, version: str,
                  every: Optional[list[SavedFile]] = None) -> tuple[SavedFile, ...]:
    """The files that make `version` «checked in the DSP» (#251), its own first and then every
    other one recorded with the same md5; empty when it is not checked. Not checked: a row not
    entered, no file on record, or two records of different content.

    `every` is `all_saved_files`' answer, passed in as a list reads it once."""
    entry = _entry(version_path(root, preset, version))
    own = list(one_per_file(entry.files))
    if not entry.entered or not own:
        return ()
    md5 = own[0].md5
    if not all(same_content(f.md5, md5) for f in own):
        return ()
    others = all_saved_files(root, preset) if every is None else every
    held = {(f.name, f.md5) for f in own}
    for file in others:
        if same_content(file.md5, md5) and (file.name, file.md5) not in held:
            own.append(file)
            held.add((file.name, file.md5))
    return tuple(own)


def line_mark(root, preset: Optional[str]) -> tuple:
    """`(HEAD of preset, every version on the line)` (#249): two equal marks mean no version came
    or went and HEAD did not move, whatever else was written. HEAD is None where it cannot be read
    now (a `slots.json` being rewritten reads as empty); `moved` does not take that for a change."""
    root = Path(root)
    if is_project_line(root):
        entry = (slots(root).get("slots") or {}).get(preset)
        return (entry.get("version") if isinstance(entry, dict) else None), tuple(versions(root, preset))
    try:
        head = (root / preset / "HEAD").read_text(encoding="utf-8").strip() or None if preset else None
    except OSError:
        head = None
    return head, tuple(f"{p}/{v}" for p in presets(root) for v in versions(root, p))


def moved(before: tuple, now: tuple) -> bool:
    """Whether HEAD or the set of versions differ between two `line_mark`s."""
    return now[1] != before[1] or (now[0] is not None and now[0] != before[0])


def compare_groups(root, preset: str, current: Optional[str]) -> list[tuple[str, list[str]]]:
    """What «порівняти з» offers, newest first: `preset`'s own versions, then each other preset's
    (the Arbiter, 2026-09-25, finding 66: «порівнювати не тільки v_xxx в поточній конфігурації,
    але і з іншими конфігураціями»).

    `current` stays IN the own group now (tcc#103, finding 112) — it used to be filtered out here
    on the reasoning that a version is not compared with itself, which silently dropped the row
    «4.C-cut»'s versions were supposed to open on and read as "where did my versions go". Turning
    it into a disabled, greyed «v_002 — зараз» row is `detail_pane.fill_compare_combo`'s job, not
    this one's — it still needs `current` to know which row that is.

    On the project line `current`'s own file can name a DIFFERENT preset than the one it is
    current for — a configuration may continue another preset's (`previous_of`'s own docstring).
    It still goes in THIS preset's group, the only one `fill_compare_combo` greys, and in no
    other: under another preset's heading it would be a plain, selectable row with nothing
    marking it as the version already on screen, and without it this preset's heading could
    stand over an empty list.

    The old layout numbers each preset on its own, so another preset's `v_002` is a different
    state from this one's — the caller keys it with its preset — and is never `current`, so
    nothing is dropped there. The project line numbers once, and each version's file names the
    preset it was made for; one never made for any stays with this preset, where it was offered
    before.
    """
    root = Path(root)
    if is_project_line(root):
        every = list(reversed(versions(root, preset)))
        made_for = {v: _made_for(root, v) for v in every}
        groups = [(preset, [v for v in every if v == current or made_for[v] in (None, preset)])]
        # Named from the versions other than `current`, so a preset whose only version is the
        # one open now gets no heading over nothing.
        for other in sorted({made_for[v] for v in every
                             if v != current and made_for[v] not in (None, preset)}):
            groups.append((other, [v for v in every if made_for[v] == other and v != current]))
        return groups
    groups = [(preset, list(reversed(versions(root, preset))))]
    for other in presets(root):
        theirs = list(reversed(versions(root, other))) if other != preset else []
        if theirs:
            groups.append((other, theirs))
    return groups


def proposals_dir(root, preset: str) -> Path:
    """Where the change sheet beside a proposal lives (SCR-026): `state/proposals/` on the
    project line, `state/<preset>/proposals/` before it."""
    root = Path(root)
    return (root if is_project_line(root) else root / preset) / "proposals"


def watched_files(root, preset_names: list[str]) -> list[str]:
    """Files rewritten in place when the register moves — which only a file watch catches."""
    root = Path(root)
    if is_project_line(root):
        return [str(root / SLOTS_FILE)]
    return [str(root / p / "HEAD") for p in preset_names]


def watched_dirs(root, preset_names: list[str]) -> list[str]:
    """Directories a new version appears in."""
    root = Path(root)
    if is_project_line(root):
        return [str(root), str(root / VERSIONS_DIR)]
    return [str(root)] + [str(root / p) for p in preset_names]


# ── configurations (hub #198) ──────────────────────────────────────────────────────────────────


def configs(root) -> dict:
    """Every saved configuration: `{code: record}`; empty on the old layout or before any save."""
    found = slots(root).get("configs") if is_project_line(root) else None
    return {c: r for c, r in found.items() if isinstance(r, dict)} if isinstance(found, dict) else {}


def dsp_preset(root, slot: str) -> Optional[str]:
    """The preset's number in the device, as the tuner gave it when he saved."""
    entry = (slots(root).get("slots") or {}).get(slot) if is_project_line(root) else None
    value = entry.get("dsp_preset") if isinstance(entry, dict) else None
    return str(value) if value not in (None, "") else None


def config_of(root, version: str) -> Optional[tuple[str, dict]]:
    """The configuration that stands at `version` now, if one does."""
    standing = [(c, r) for c, r in configs(root).items() if r.get("version") == version]
    return max(standing, key=lambda cr: cr[1].get("saved") or "") if standing else None


def saved_names(root) -> dict[str, list[str]]:
    """`{version: [code, …]}` — every name each version was ever saved under."""
    out: dict[str, list[str]] = {}
    for code, rec in configs(root).items():
        for entry in rec.get("history") or [{"version": rec.get("version")}]:
            version = entry.get("version") if isinstance(entry, dict) else None
            if version and code not in out.setdefault(version, []):
                out[version].append(code)
    return out


def parent_of(root, preset: str, version: str) -> Optional[str]:
    try:
        data = json.loads(version_path(root, preset, version).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    parent = data.get("parent") if isinstance(data, dict) else None
    return parent if isinstance(parent, str) and _VER.match(parent) else None


def previous_of(root, preset: str, version: str) -> Optional[str]:
    """What «порівняти з попередньою» compares `version` with.

    A saved configuration: its stored `previous` (SQ-2 → SQ-1's v_003). Any other version: its
    `parent`. The old layout has neither, so there it is the number below in the same preset.
    """
    if not version:
        return None
    standing = config_of(root, version)
    if standing is not None:
        previous = standing[1].get("previous")
        found = previous.get("version") if isinstance(previous, dict) else None
        return found if isinstance(found, str) and _VER.match(found) else None
    if is_project_line(root):
        return parent_of(root, preset, version)
    below = [v for v in versions(root, preset) if 0 <= _number(v) < _number(version)]
    return below[-1] if below else None


def label(root, version: str, names: Optional[dict[str, list[str]]] = None,
          days: Optional[dict[str, str]] = None) -> str:
    """`v_006 · 22.09 · SQ-2` — the number, the day it was made (#203), and the names it was saved
    under. `days` is `created_days`' answer, passed in as `names` is, so a list reads each once;
    a version with no day, or no name, has none in its text."""
    names = saved_names(root) if names is None else names
    codes = names.get(version) or []
    day = (days or {}).get(version)
    return " · ".join([version] + ([day] if day else []) + ([", ".join(codes)] if codes else []))


class CompareOffer(NamedTuple):
    """What «порівняти з» offers, as plain data (#179: decided here, out of the window)."""

    own: list[str]
    default: Optional[str]
    labels: dict[str, str]
    others: list[tuple[str, list[tuple[str, str]]]]


def compare_offer(root, preset: str, current: Optional[str]) -> CompareOffer:
    """`compare_groups` named for the list: `preset`'s own versions with their `label`s, each other
    preset's as `(key, label)` keyed `SQ/v_004` (finding 66), and selected by default the PREVIOUS
    one (the Arbiter, 2026-09-23: «за замовчанням попередній») — `previous_of`, the ancestry. On
    the project line a configuration may continue another preset's, and its previous is then
    selected in that preset's group; with nothing before `current`, nothing is."""
    groups = compare_groups(root, preset, current)
    own = groups[0][1] if groups else []
    names = saved_names(root)
    own_days = created_days(root, preset, own)
    labels = {v: label(root, v, names, own_days) for v in own}
    others = []
    for p, theirs in groups[1:]:
        days = created_days(root, p, theirs)
        others.append((p, [(f"{p}/{v}", label(root, v, names, days)) for v in theirs]))
    previous = previous_of(root, preset, current)
    if previous in own:
        default = previous
    else:
        default = next((key for _p, items in others for key, _label in items
                        if previous and key.split("/", 1)[1] == previous), None)
    return CompareOffer(own, default, labels, others)
