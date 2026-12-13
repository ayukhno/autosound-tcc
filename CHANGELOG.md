# Changelog

What changed in Autosound TCC, the desktop app for the
[autosound-tuning](https://github.com/ayukhno/autosound-tuning-skill) method. The app's update
button follows the tags below, so a version here is what somebody actually receives when they press
it. A fresh install takes the same tags: the paired method's installer (`install.sh` and
`install.ps1` at v3.3.0) asks for TCC's newest release by its tag and checks the tag's signature
first; a tag that does not check is not installed, and the method is installed without the app. Only
when the installer cannot read TCC's releases at all — no network, or no tags yet — does it fall
back to `main`, and it says so: that copy has no signature to check.

Between tags, what has landed is written under `## [Unreleased]` at the top. In the commit a release
is cut from, that heading is renamed to `## [vX.Y.Z] — date · title`, with its `Paired with method`
line. The heading is written by hand; `make ship` only checks it. A `### Breaking` section marks a
change the user must act on, and such a change is not a patch. A candidate, `beta-vX.Y.Z-rcN`, is
tagged from the Unreleased notes with `make ship CANDIDATE=vX.Y.Z` and reaches only a beta channel.

## [v1.3.3] — 2026-12-13 · the JL Audio VX700/5 and its `.vx5proj` presets, one DSP header line with a ⋯ menu, the method at v3.3.4

Paired with method `a0034c39049309cbd6488c3463fec1e0448ed239` — the tag on that commit is **`v3.3.4`**.

The wave W-15.

### Added

- **The JL Audio VX700/5** (hub #352, tcc#278): in the new project's DSP list, and «Check settings» and «Save as a new
  version» read its `.vx5proj`. A file that holds several presets asks which one to read, once, and the save banks
  the same one; the comparison names it. A name the method refuses is shown as its refusal, not asked again.

### Changed

- **The DSP section's header is one line, `▾ DSP ● v_004 ⋯`** (findings 206, 202; tcc#279): «Check settings…»,
  «Show version…» and «Saved in the DSP…» are in one `⋯` menu at the line's end. The version list is a popup capped at
  half the screen with an ordinary scrollbar. A version looked at leaves a grey strip under the line that names its
  preset and version, with the orange «← Back to the current one» under it; the header names HEAD only.
- **The method is v3.3.4** (from v3.3.3): the JL Audio profile and the `.vx5proj` reader above; the guide's method
  links point at that tag.

### Fixed

- **Service files are no unsaved change** (findings 207, 203; tcc#280): `.sessions.log` and the like no longer turn
  the project's GitHub block amber or count in «Unsaved changes»; the hover still names them as never sent.
- **«Save as a new version» only on the DSP's active slot** (finding 201, tcc#281): on another preset the method
  always refused it; the comparison now says why in the button's place and names the step to take.

## [v1.3.2] — 2026-11-22 · «Check settings» against the DSP's saved file, a new version from it, the Mosconi PICO 6/8-2, the method at v3.3.3

Paired with method `a7966a0bc468abdfcf7a5ef907633571d35bda8d` — the tag on that commit is **`v3.3.3`**.

The wave W-14.

### Added

- **«Перевірити налаштування» (Check settings) in the DSP section** (tcc#272): sets the version on screen against a
  preset file the DSP program saved — a Helix `.pct6` or a Mosconi PICO 6/8-2 `.PR15` — row by row: parameter,
  journal, file, result, sound first, an unknown never shown as a match. The method reads the file (`compare-file`);
  TCC writes nothing to it or beside it. The method's warning comes with every answer, in Ukrainian where the window
  speaks it, and a model the method was not checked on says so above the table. Which DSPs have the button is the
  method's own list of the files it reads (`readers.json`), so a reader the method adds later shows with no new TCC;
  a copy of the method older than v3.3.3 lists none, and the button stays off there with the reason.
- **«Зберегти як нову версію» (Save as a new version)** (tcc#273): where the comparison found differences, one click
  banks the file's values as a new version through the method's `propose --from-file`, under its writer lock, and
  lists what it kept, did not take and took short. TCC does not start the save when the journal's HEAD or the file
  changed since the comparison.
- **The Mosconi PICO 6/8-2** in the new project's DSP list (tcc#271), with its «checked in the DSP» mark once a
  `.PR15` is on record (the method's `attest --from-file`).

### Changed

- **The Send button stands off with its reason** (tcc#265) when there is nothing to send or the project has no remote,
  instead of not being there.
- **The method is v3.3.3** (from v3.3.1): the Mosconi profile and the two file readers the buttons above use; the
  guide's method links point at that tag.

### Fixed

- **Four findings of W-12's acceptance** (tcc#266): a saved file is listed once in the mark's hover; looking at
  another slot, the strip's mark no longer wraps and cuts the «Show version…» button; a session started from the
  command line says the method-link message in words, with its hash, not as a raw key; after a cancelled project
  switch the header reads the project the window shows.

- **«Checked in the DSP» shows after the method's own record of the file** (tcc#272, found at acceptance): a
  comparison that found nothing different counts, and the hover says how many values the method could not compare.
  Before, any value the method could not compare hid the mark, and on a real file there always is one, so the mark
  never showed for a Mosconi. The file's save time is read in the form the method writes it now.

### Tests and CI

- **One process per test file in CI, and a time limit per test** (tcc#275): a test that hangs fails by name instead
  of stopping its shard; Linux no longer passes when it fails. The method's own self-tests and installers check run
  in one `method` job, only when `vendor/`, `scripts/` or a dependency file changed.
- **A test no longer inherits an earlier test's running workers** (tcc#268).

## [v1.3.1] — 2026-11-10 · the Resonalyze import reads the current Resonalyze's projects (format 13)

Paired with method `8ae9095e41e1342b97c8926513387ced3b8c56f9` — the tag on that commit is **`v3.3.1`**.

### Fixed

- **The Resonalyze import takes a project saved by the current Resonalyze** (hub #341): the import window reads `.vc`
  files through the method's reader, and the method's v3.3.1 teaches it the formats 11–13. Before, such a project was
  refused by its version number. A channel that carries a FIR stage is refused by name, not read wrong.

## [v1.3.0] — 2026-11-09 · any version of any slot read-only, the preset's settings, «in the DSP now», saving to GitHub in the open, the MCP key kept per project, the method at v3.3.0

Paired with method `c92978a60c3583e3540eb8e1e4537d7a4b2f0d9b` — the method's signed candidate `beta-v3.3.0-rc2`: the
train tags that commit **`v3.3.0`**.

The wave W-12, the joint minor with the method (TCC v1.3.0 with the method's v3.3.0).

### Added

- **Any version of any slot, read-only** (tcc#249): «Show version…» above the DSP tree, a «not the current one» mark
  and one way back. Sessions, saving and what a session is told stay on the current version.
- **«Checked in the DSP» and «in the DSP now»** (tcc#251): a green mark on a version every channel of which was entered and
  whose save file is on record (a Helix only, for now), with the file, md5 and time on hover; and the method's dated
  record of what is in the processor, per slot. With no record TCC claims nothing.
- **A «Preset» tab and a tree section** (tcc#256): input levels, RealCenter, Dynamic Bass, SubXpander, RTC, BT, the
  Conductor and the file a version was read from. What is not recorded is grey, and says so. A proposal that only
  changes the trim no longer reads as entered.
- **Saving to GitHub, in the open** (tcc#235): the panel follows git live, names the files and commits behind its
  numbers, colours by severity, and has a «Send» that says what will go and asks before each send.
- **A plan step's note** (tcc#248): what to do, what to expect, what to change if heard otherwise, and the Arbiter's
  answer beside what was expected.
- **The nine hand-held points' order as a picture** (tcc#259), beside the round's points column.
- **The plan and focus panels fold to their headers** (tcc#243), and it is remembered.
- **Four font looks** beside the theme switch (tcc#237): Regular, Light, Rounded, Typewriter.
- **The refusal banner can be selected and copied** (tcc#245), the whole text on demand.
- **Codex's row says when a newer version is out** and that TCC holds its own pinned copy (tcc#254), and names a fixed
  folder a terminal can use, `codex/current` (tcc#253). TCC does not touch PATH. A new version comes with a TCC release.

### Changed

- **The MCP key is kept per project** (tcc#247), in the git-ignored `.tcc/`, so a TCC restart no longer costs a terminal
  session a 401. «Reset the MCP key» is in Settings. Where git would carry the file, the key lasts one run and the status
  line says so.
- **Control mode's bottom bar** keeps only the terminal session's name, «Buy me a coffee» and «Message the developer»
  (tcc#236).
- **A changed INV** stays blue and bold like any change, and carries an orange frame so the inversion still catches the eye
  (tcc#250).

### Fixed

- **The method link leaves git** (tcc#255): a link tracked by a project's git broke a clone on a second Mac. TCC takes it
  out in one commit of its own, holding only that link and `.gitignore`, with no push and nothing during a merge, rebase,
  cherry-pick, revert or bisect.
- **Plan and Captures pick up a process state that appears after the project opened** (tcc#246), and «Refresh» re-reads it.
- **Three flaw kinds no longer show a raw key** (tcc#244).
- **After TCC installs Codex** the row no longer offers to install it again (tcc#252).
- **A stranger's text is data** (tcc#260): one rule for sessions working in this repository.
- **The flaky project-header test** is fixed, not quarantined (tcc#233), and the installers test on Linux rides the pin
  (tcc#257).

## [v1.2.1] — 2026-10-25 · README says the app is released

Paired with method `a9952206468573743d2083b73c4b7e7f9d10dc6d` — the tag on that commit is **`v3.2.0`**.

A README-only patch: the app's code is v1.2.0's.

### Fixed

- **README no longer says the app is not released** (hub #305). Its note said «not released yet» above an install
  line for v1.2.0, the Latest release. It now says the app is released, and what is still unproven: every part of
  a tune has been driven from the window, in pieces, but not one full tune from start to finish.

## [v1.2.0] — 2026-10-21 · rounds on the method's level base, its lock and REW's states said as they are, the main AI checked at the pick, optional captures no gap, the guide matched to the screen, every line in four languages, the method at v3.2.0

Paired with method `a9952206468573743d2083b73c4b7e7f9d10dc6d` — the tag on that commit is **`v3.2.0`**.

The wave W-11: the last wave before a freeze — bugs, hygiene and small clear improvements, ending with the joint
minor release with the method (TCC v1.2.0 with the method's v3.2.0). After it, only fixes for what users report.
The method moves to its W-11 candidate: levels from different rounds brought to one base, an optional level control
on a series round where a combo holds an active channel, unplanned and optional captures judged as what they are,
and a capture check that judges one REW.

### Added

- **The main AI's model is checked when you pick it** (tcc#222), as the AI Critic's already was: beside the
  picker, «on this login» in green, «not on this login» in red, or «not checked» with the reason. Claude asks your
  own `claude` for its login and model list; Codex asks Codex once; omp cannot be checked without starting a
  session and says so honestly.
- **Something moves while the model thinks** (tcc#223): the activity line reads «⟳ thinking · m:ss…» for the
  whole open turn when no tool is running, and a tool takes the line over and hands it back. Before, a long think
  without a tool looked like a stalled window. The model's thinking text is never shown.
- **REW's state is told in three, not two** (tcc#219): the REW dot, the measurement panel, the capture check and
  the AI's tool answers tell «REW is not running» from «REW answered with an error» and from «REW's address is
  no address», and say which. A capture REW could not read is no longer shown as one to retake, and the curve
  window greys a row as «not in REW» only when REW really holds no such title.
- **The method's refusals reach the screen with its repair** (tcc#219): an unreadable `process-state.json` is
  said with the method's own reason and what to do, in the strip, the plan panel and the AI's answer — the plan
  panel no longer says «No plan yet» over it. A phase move the method refused, or one that did not finish (and
  may have been entered), reaches the strip, each said as what it was. A red intake gate names the file and the
  repair.
- **Rounds on one level base** (tcc#220, with the method's v3.2.0): when REW's SPL calibration changes between
  rounds, the round card says it in the method's own numbers — the base round, how far REW's calibration moved, and
  the shift the method applies to bring the round to the base — and the level control's verdict (a chain change:
  the gain knob or the mic). TCC no longer reads REW's calibration itself for such a project; one bound to an older
  method keeps the earlier warning. The curve window still draws levels as REW shows them.
- **An optional capture is not a gap** (tcc#220): an optional capture nobody took, and the round's level control,
  read «optional» on the card, out of the count of what is still waiting and the import window's ticks; a level
  control that failed counts nowhere, as the method says. With a method before v3.2.0, which still counts them,
  the card waits on them as before.

### Changed

- **TCC takes the method's write lock instead of its own** (tcc#218): since the method's v3.1.3 every method
  writer locks the project itself; TCC no longer takes its own cross-process lock around them, keeps only its
  in-app lock (which still keeps two of TCC's own writes apart, also on a folder the system cannot lock, such as
  a shared VM folder), and no longer makes `process/` ahead of the method. A write that meets another one says
  «busy, nothing written, try again» everywhere — the profile, the save dialog, the car, the AI's answers —
  instead of «timed out» or a generic error.
- **An import and a capture check work in the round they were started for** (tcc#218): a capture TCC imports
  goes into the round its own `capture-start` opened, even if a session opens another one a moment later; a
  check whose round has moved on says nothing rather than judging the new round's captures.
- **The user guide matches the screen** (tcc#230): the quick guide, the reference and the house-curve page use
  the labels the app shows today — the menu, the diagnostics tabs, Control mode, the Git backup button, the
  curve window — and describe the REW dot's states, the main AI check and the dialog's activity line.
- **This release's new lines are in Ukrainian, Polish and German** too: the REW dot's states, the main AI check,
  the «busy» and «cannot be read» messages.

- **The reviewer TCC recommends under Google Cloud's ADC is Gemini 3.8 Flash (Medium)** (tcc#232, with the method's
  v3.2.0): the High tier stays silent for minutes under ADC. A pick of High is kept, marked with a caution and no
  longer recommended. A review waits as long as the method itself does — its one-line check first, then a time that
  grows with what it sends, and the `AUTOSOUND_CLI_TIMEOUT` written in critic-env — so the method's own «no answer»
  and its advice reach the screen instead of TCC cutting it off at ten minutes.

### Fixed

- **A capture check REW's list moved under is not «REW is not running»** (the method's v3.2.0, skill #183): the
  method stops a check whose takes landed, were renamed or deleted while it read REW, records nothing and exits as
  it does for REW down. The strip said «Start REW» to somebody whose REW was answering; it now says the list changed
  while it was read, and to check again. The AI's answer names it `rew_state: changed`.
- **«Fresh» started a fresh conversation only on Codex and omp** (tcc#221): on the Claude route it continued the
  old one. It now starts fresh on every route; resume still resumes.
- **The Monitor, the diagnostics' sessions tab and «Open terminal» could read another project** (tcc#224) after
  a project switch whose close was cancelled: each now reads its own window's project.
- **TCC re-read the project twice after its own reviewer pick** (tcc#225).
- **The developer's switch skipped an update's pins** (tcc#227; developers only): it now skips the signature
  check and nothing else, and the update window no longer claims a signature it did not check.

### Release tooling

- **A candidate that carries its release is checked as the release** (tcc#226, hub #246): the version, the
  `## [vY]` heading, the `Paired with method` line naming the method's coming tag (and refusing one already
  published on another commit), and the wave's pool items — so the joint release can be tagged on that very
  commit.

## [v1.1.4] — 2026-10-15 · Codex inside TCC, a gate that asks about what cannot be undone, updates held to the tested set, the delay bank per series, the method at v3.1.4

Paired with method `71a56cf331f6ee9cf5fb869a93b6381a78067b22` — the tag on that commit is **`v3.1.4`**.

The wave W-10 · v1.1.4: real use and earlier waves' leftovers, reviewed group by group and once more as a
whole branch. Codex comes in as an AI inside TCC, and the safety gate asks about more of what cannot be undone.

The method moves to v3.1.4 (tcc#200), its W-10: a capture round matches its titles by the series key, each
sweep is judged over its own range, and Codex finds the method through the project's `AGENTS.md`. TCC's
suite ran against the method's candidate before its release (hub #283). The guide's method links follow it.

### Added

- **Codex as an AI inside TCC** (tcc#181): pick a Codex model in the session's picker, with your own Codex
  account. TCC uses a Codex already installed, or ⚙ Settings → «Install Codex» puts in its own copy from
  OpenAI's official package — a pinned version, checked before it is used, no admin rights. «Sign in to Codex»
  opens the browser. Inside TCC your own Codex extras (plugins, hooks and the like) are off, and its approvals
  follow TCC's own confirmation setting, as Claude and omp do. A Codex too old for TCC says so in the picker,
  and the Updates tab has a Codex row. macOS and Windows from the first build.
- **«Open terminal» is a submenu** (tcc#180): Terminal, Claude, Codex, Antigravity, OMP. Codex there starts
  with TCC's tools and otherwise your own Codex settings.
- **The Updates tab says whether a signature was checked** (tcc#195): under each installed version, whether
  its release's signature checks out, does not, or could not be checked and why; the update window says the
  check it made before installing.
- **A change of REW's level calibration between rounds is named** (tcc#198): the capture card and the strip
  say the jump against the last round («+16.65 dB (103.35 → 120.0)»), and a round with mixed offsets says so.
  Nothing is corrected yet: bringing rounds to a common base is the method's next step (hub #285).
- **«Ask again about what I ticked»** (tcc#181): the last line of the «Ask about» menu takes back the
  project's «don't ask again» ticks; its tip names what is ticked. Before, only editing `.tcc/tcc-project.json`
  could.

### Changed

- **The safety gate asks more often under «auto» and with a «don't ask again» tick** (tcc#181), on every route —
  Claude, omp and Codex. A tick never lets through what cannot be undone: it still asks, and that question
  offers no tick. Under «auto» a delete outside the project (and outside the method's copy) asks — one file,
  such as `rm /tmp/one.txt`, as well as `rm -rf ~/Documents` or `rm ~/*` — and so does a delete whose target
  the line does not spell. One file inside the project is deleted without a question, by a command or by
  Codex's own file change. PowerShell's disk, registry, shutdown and kill-all commands ask as their bash twins
  do; its plain reads (`Get-Content`, `Select-String`, `ConvertFrom-Json` and the like) do not. Nothing to
  do: you will simply see a confirmation where there was none.
- **Every menu line that opens a submenu is bold**, on every level.
- **An update installs the versions TCC was tested with** (tcc#194): from a v1.1.4 tag on, the update and
  the README's install line hold every dependency to the release's tested set instead of the newest ones. A
  release that gives no such set says so. The update into v1.1.4 itself still runs v1.1.3's code, unpinned.
- **The model pickers show what is really there** (tcc#196, tcc#182): the Claude list is read from your own
  Claude Code, so Sonnet 5.5 is in it, and the Codex list from your Codex; a list that could not be read says
  why. A switch you accept lands in the selector. A reviewer on an API with no key is offered the signed-in
  agy model, and a region refusal names the model and what agy offers.
- **A sweep is judged over its own range by the method itself** (tcc#200, hub #247): from v3.1.4 the method
  reads the range REW holds for a sweep, so the import window, the capture card and the method's step check
  read one verdict. TCC's own patch for it (tcc#149) is gone, and with it the card's «usable over its own
  range» note: a band-limited sweep the method passes is plainly done.
- **A capture typed under another spelling of a listed name is that capture** (tcc#200, hub #269): `w-R_01
  (sw)` taken is the `w-R_1 (sw)` the round asked for — one row on both cards, under the list's name, as
  the method, the agent and the close count it. A rename within one name in the import window asks the
  round nothing; the method would refuse it as «corrected to itself».

### Fixed

- **The confirmation bar on Windows** (tcc#181): it speaks the window's language, names PowerShell as
  PowerShell, and shows Codex's line as it runs, not as quoted for the shell.
- **An update on Windows waits while something runs from TCC's folder**: a Codex terminal opened from TCC
  holds TCC's Python, and uv could not replace it («Access is denied») and left TCC broken. The Updates tab
  and the update window now name what runs and ask to close it; uv does not start until then.
- **omp 18.x starts again** (tcc#165): its new tool refusal is read and retried, and an omp login no longer
  draws a missing-key warning.
- **Codex's own refusal is said in its words** (tcc#182), not as a list of models both refused.
- **The delay bank keeps each series' own readings** (tcc#197): a series switched to and back shows its own
  delays again, and a change not yet saved is banked under the series it was made in. Going back to v1.1.3
  stays safe: it reads the latest reading as before.
- **A capture round gets `under` and `level` through to the method** (tcc#199), with the method's refusals
  in its own words; a take the round did not plan gets a verdict on the live card too.
- **The plan panel**: a done step's box is a green tick, not an orange square (tcc#166); a long step name is
  cut short with a «?» that shows the whole of it (tcc#167).
- **«Compare with» shows the day each version was made** beside its number (tcc#203).
- **The import window** (tcc#204): rows follow the zoom, no frame around a clicked cell, a red ✕ to turn down
  a «≈» proposal, and Refresh on the card marks REW's rows and replaces what REW holds; its buttons stay off
  on a past series.
- **A method note on the strip is a warning, not an error** (tcc#205).
- **A cancelled project switch never writes into the other project** (tcc#206): the window, its measurement
  panel and the curve window keep reading and writing the project they show. A confirmation that could not
  be shown is said as that, not taken as your «no», on every route.
- **The curve window keeps what you set** (tcc#208, tcc#209): a theme switch keeps your level line, a new
  selection keeps its bank notes, a driver whose bank entry cannot be read stays on screen, and Clear asks
  for its series. The live card lists what the history does, an unasked take included.
- **Smaller leftovers** (tcc#206, tcc#207, tcc#208, tcc#209): the server's own lines reach the log, an omp
  restart checks the new choice before handing over, and the release tooling (tcc#201, tcc#202) is quicker
  and steadier.
- **A capture REW holds under two spellings asks for a rename, not a re-take** (tcc#200): the card's row and
  the strip name both titles and say to keep one — rename or delete the other in REW.
- **A gh that does not answer is said as that** (tcc#200): «Back up to GitHub» said «gh is not signed in»
  when `gh auth status` gave no answer in 30 s; it now says gh did not answer, and to try again.
- **Codex reads the method's `AGENTS.md` in a project made before it was seeded** (tcc#200, skill #149):
  before Codex starts — in TCC or in a terminal — TCC asks the method's `agents-setup` to write it when the
  project has none. A refusal is said, and Codex starts all the same.
- **A review worked by hand on the clipboard is recorded against its package** (tcc#200): the journal's
  reviewer record names the package the method compiled, so the answer brought back completes that round.
- **A rename in the import window never marks the round's good capture wrong** (tcc#200's review): a take
  found by its series key is asked to be superseded only when it is the capture renamed — the uuid its
  verdict pins, or the spelling it was typed as.

### A project on a copy of the method older than v3.1.4

A project may run another copy of the method (tcc#169), and v3.1.0 to v3.1.3 stay allowed. TCC reads
such a project by that copy's rules, read from its text: its rounds match titles as typed, a rename of a
take to another spelling is sent to the round as before, and Codex gets no `AGENTS.md` (said once). The
strip says once per project that the copy is older than v3.1.4 — its capture rounds match titles as typed
and it calls band-limited sweeps «truncated» — and the way out: update that copy, or link the project's
`.claude/skills/autosound-tuning` to TCC's copy (⚙ Project diagnostics offers «Re-link to TCC's copy»
for a copy TCC refuses).

### What v3.1.4's Upgrading notes ask of TCC

- **The installers' consistency check under TCC's tests** (`USERPROFILE` set to a bare folder): v3.1.4's
  `module-path-pwsh` case accepts a profile with no Documents folder, so the test needs nothing; the
  Windows CI run of this branch confirms it.
- **Nothing to do** for the rest: `predict.py` (exits 69 and 70) and `rew_tool.py` (exit 70) are not run
  by TCC; TCC does not read the install receipt, so its 12th field `codex_link` changes nothing; the
  reviewer record's «already recorded … nothing added» comes back as its output and is logged; TCC reads
  the glossary leniently and does not show `Glossary.shape_problem`; titles in the old letter-before-the-
  series form are refused by the method's grammar and show on the card as «not parsed»; the seeded
  `CLAUDE.md` feedback sentence is the method's; the reviewer CLIs' closed stdin needs nothing of TCC.

## [v1.1.3] — 2026-10-13 · one method per project, waits with a deadline, stores that never read broken as empty, the method's answers on screen, a delay bank that never writes over what it could not read, the method at v3.1.3

Paired with method `fd4e08b6a14f276a0e94288651c2d8f7cf85165d` — the tag on that commit is **`v3.1.3`**.

The wave W-9 · v1.1.3, the audit's second wave (`docs/PLAN-AUDIT-2026-10.md` §2: G3 to G10 and G13's second
step; `docs/PLAN-W-9.md`), reviewed group by group and once more as a whole branch. The method moves to v3.1.3 (tcc#178), its own first two
audit waves: REW down and REW answering an error are told apart, every filter write is read back, a file nobody
can read stops the step instead of reading as empty, and the method's writers take a lock of their own. TCC's
suite ran against the method's candidate before its release. The guide's method links follow it.

### Fixed

- **A project runs the method copy it is linked to, or is refused with the reason** (tcc#169): every write TCC
  made to the plan and the journal — and the car, the DSP profile, the config, the backup, the contract check
  and the intake form — ran TCC's own copy of the method whatever the project's
  `.claude/skills/autosound-tuning` linked, while an omp session ran the link. Now all of them, and the SDK, omp
  and terminal sessions, run the one copy the project is bound to, and a flag that copy does not know is refused
  instead of being read as a title. A link TCC cannot trust is refused before anything runs, with a sentence
  naming it and what to do: a copy kept inside the project, a link to a folder that is not on this machine (a
  project shared between a Mac and a VM), a folder that is not the method, or a method newer than this TCC. The
  SDK session, handed the word «None» as its method when TCC's copy had no plugin folder, says why it cannot
  start. A project with no link, or with the link TCC made on this machine, runs as before.
- **A write waits seconds for another, not minutes** (tcc#171): a write queued behind a long capture check
  waited for all of it — the window froze, and a quit could hang behind a queue of writes — while the import's
  renames took no turn at all. Every write takes its turn now, waits at most 5 s from the window and 60 s
  elsewhere, then answers «busy: another write to this project is still running — nothing was written, try
  again». At quit, a session close still busy after 5 s is dropped and logged.
- **The import's renames and the handoff check say what the method answered** (tcc#169): a rename the method
  refused, or one that crashed, was counted as done — the round kept the old title as taken while the store and
  the ledger took the new one, and the status said «The round now has the new title». Now «done» is only what
  the method changed; a refusal is said in the import's status, and a batch that stops halfway keeps what went
  through and names the rest. A failed retry without the round's list no longer reports «recorded as unplanned»
  for a round that never opened. A handoff check that crashed, timed out or found its copy refused said
  «Update the method»; it says what happened now — for an installed or approved copy too old for this TCC, to
  update that copy or re-link the project to TCC's copy.
- **The update press refuses a method newer than this TCC** (tcc#170): it installed any signed method release;
  one whose contract this TCC does not know — or whose contract file it cannot read — is refused now with «this
  method is newer than this TCC — update TCC first», and the button stays off. A release that could not be read
  says «could not read the release — try again».
- **A failure inside the method is not taken for an older method** (tcc#170): a curve read that raised a
  `TypeError` inside the method was quietly repeated at REW's own view; the error is said now. A capture verdict
  that raised dropped out of the import window with nothing logged; its row says «could not judge: <error>», the
  log has the traceback, and an Apply that waited keeps the window open once to show it.
- **The update press reads tags and signatures right** (tcc#174): a stray tag such as `v1.2.0-wip` outranked the
  newest release and the press refused it as a bad signature; only release-shaped tags count now, for TCC and
  for the method. A signing helper in git's settings (1Password's), or a git that answers in another language,
  made a good release read as a bad signature; the check always runs `ssh-keygen` now and reads git's English. A
  check that could not run, and a listing with no release in it, are said as what they are.
- **Every install hint is the whole install command, for the release that is running** (tcc#174): the window's
  refusal when the GUI cannot load and the missing-scipy sentence asked for `[gui]` alone, the missing-SDK
  message for `[claude]` alone, and the macOS app's «not installed» alert had no git address and no Python
  version — it could not have worked. All four give the installer's own command now, pinned to the running
  release's tag, and the README's by-hand install line names its tag.
- **A settings file TCC cannot read is set aside and said, never written over** (tcc#173): a damaged
  `tcc-project.json`, or one TCC could not open, read as empty, and the next change wrote it back holding one
  field — model choices, ticks, delays and import answers gone, nothing said. Now a damaged file is moved aside
  beside it as `tcc-project.json.corrupt-<date-time>` with its bytes, one TCC cannot open is left alone, either
  is said on the strip, and a write lands whole or not at all. The import store and `sessions.json` follow the
  same rule, and the signal log skips a line that is not UTF-8 and keeps the rest. A Save says «on disk» only
  when it wrote, and says why when it did not.
- **A gate the settings file cannot give is the strictest** (tcc#173): with `tcc-project.json` unreadable, the
  session's gate fell back to the machine's — looser than the car was set. A file broken by hand or by a sync
  tool was set aside and read as a fresh one, with the same result. TCC asks before every write now, a running
  session included, and says so — until the file reads again, or, for a file set aside as broken, until a gate
  is picked, across restarts. A gate or an effort
  picked while the file cannot be written holds until TCC is closed, says so, and lands at the next Save that
  can write.
- **`.mcp.json` keeps the other servers, and one TCC no longer removes another's entry** (tcc#173): a
  `.mcp.json` TCC could not read was replaced by TCC's entry alone, losing the person's other MCP servers, and
  quitting one TCC took out the entry of another still serving the same folder. Now a damaged file is set aside
  into the project's `.tcc/` and said, an unreadable one is left alone, a quit removes only its own entry, and
  an omp session refused over the file names it.
- **The terminal route cannot hang on macOS's Automation question** (tcc#172): `osascript` had no time limit,
  and the «may TCC control Terminal?» prompt could hold it for good. It is cut at 30 s now, with a sentence that
  names the app and says to allow it in System Settings → Privacy & Security → Automation.
- **A reload asks git twice, and choices that are not about git ask it nothing** (tcc#172): a reload started six
  to nine git children, and picking a reviewer, a generator, an effort or a gate, or switching the language,
  paid the same. A reload starts two now, and those five none at the pick itself. The reviewer's log, the
  ledger's version files and the stale-channel check are read again only when their files change, and a journal
  that could not be read is said, not shown as nothing stale. *Corrected 2026-10-14:* «none» is half of it — a
  pick that is saved into the project's file (the reviewer's is) is seen by the folder watcher, and its reload
  about a second later asks git twice, like any reload. Found by `main`'s whole-suite Windows run on the release
  commit; tcc#202.
- **The new-project dialog's seed note waits for the typing to stop** (tcc#172): every keystroke in the
  seed-source field, every tick and every seat or profile choice ran a whole seed on the window's thread — six
  to eight git children, and a question to GitHub where git has no identity. One runs 250 ms after the last
  change now, and an unchanged note is not seeded again.
- **A half-written plan file does not blank the plan** (tcc#176): a `process-state.json` caught mid-write read
  as an empty process, and the plan blanked to seven empty phases. The plan keeps what it showed and goes on
  watching the file; the agent's `report_phase` and `get_tcc_state` say «process-state.json could not be read»,
  with why, instead of «no active phase».
- **`write_rew_filters` says what failed** (tcc#176): it ran on the MCP server's own loop, and a title REW does
  not hold, or REW down, came back as a bare tool error. It runs off the loop now and answers `applied: false`
  with the method's words or «REW: <message>», and its description tells the agent what v3.1.2 does: REW keeps
  the slots a write does not name, a gain key is refused, and the filters are read back before saying that
  nothing changed.
- **The DSP profiles are the method's library** (tcc#175): the new-project picker read TCC's own older Helix
  file, so the method's richer Helix was never offered and its Musway could not be picked. It lists the method's
  library now — Helix, Musway, then «Add new» — and a library that could not be read is said, never «no match».
- **A superseded capture is not done** (tcc#175): a typo superseded by its right title still counted as taken —
  on both measurement cards, in the Done button, in the capture-ready signal and its count, and in the series
  the capture card names (a superseded `w-L_70` named series 70). TCC reads a round by the method's own rule
  now: a superseded row is not taken, a take clears its skip, a closed round is read as it closed, and both
  cards wait for exactly what the method's outstanding list holds, whatever spelling was taken.
- **A capture check that did not run says so** (tcc#175): when TCC's own capture check was busy, refused, timed
  out or found REW down, its answer vanished — the strip read only the lines it could parse. The strip is built
  from the verdicts the method recorded now; a check that did not run says why, with «Check again», and the line
  goes once its cause ends. The check runs over the round it was started for or not at all: one that waited for
  the project while the session opened the next round recorded the old round's capture as the new one's — a
  series-1 capture on series 2's card, Done lit. A title REW holds twice is no longer taken «as it is» and shown
  green; by the method it is unusable until it is renamed. The import's own captures and their protection go
  to the round the import was for, or nowhere: with the session opening the next round meanwhile, they were
  recorded into it as unplanned, and the protection line called that «a defect in TCC». One line says what was
  not recorded and why.
- **The curve window never banks over delays it could not read** (tcc#177): with the delay bank unreadable as
  the curves loaded, every driver was drawn at 0, and once the file was fixed the next delay step wrote those
  zeros — and empty all-pass filters — over every banked driver on screen. Where the method's filter maths
  cannot run, a banked all-pass was erased by the next step on another driver. Now nothing is banked until the
  bank reads, the drivers are put back from it then, a filter this machine cannot draw is kept and said, and an
  unreadable bank reads «?» with the reason — not «Delays read (0)» — on the curve window's own line as well as
  on the strip it covers. A bank broken by hand or by a sync tool is set aside, and the window's line names the
  copy the readings went to until the next step starts a fresh bank.
- **A write from a terminal no longer saves over TCC's** (tcc#178): the method run by hand, or by an agent in a
  terminal, took no lock, so a write it made while TCC wrote saved the plan it had loaded over TCC's step. From
  v3.1.3 the method locks its own writes. TCC waits for that lock at most a quarter of a write's time limit (5 s
  for most writes), and a write that still meets it answers «busy» in the method's words: nothing written, try
  again — except a capture round's close, which takes the lock three times and, stopped after the first, names
  what already landed. The close now has the capture check's time limit, since it reads REW as the check does. A
  write that landed without the lock (a shared folder on Windows) and a capture plan the method could not write
  are said on the strip, once each per run.
- **A git set to ask for ultimate trust no longer refuses a good release** (tcc#178): with `gpg.minTrustLevel`
  at `ultimate` in git's settings, the update press read a release the method's installers accept as a bad
  signature. The check holds the level at `fully`, as the installers do.
- **The curve window does one write and one draw per step** (tcc#177): one delay step with seven traces wrote
  the delay bank seven times, loaded it nine times and drew the readout up to nine times; now once each. A
  marker move draws once, and in hx mode a move or a re-draw no longer leaves a second set of crossing dots. A
  note about curves goes when the curves go. The main window starts without loading the plotting library,
  about 0.15 s sooner.

### Changed

- **Diagnostics names the method copy a project runs, and offers the fixes** (tcc#169): «This project runs the
  method at <path>, not TCC's own» when it does; for a refused copy, the reason with «Approve on this machine»
  (only for a copy outside the project) and «Re-link to TCC's copy», which keeps what was there under the
  project's `.tcc/method-aside/`. Neither is pressed by Enter, and an approval stays on this machine — it never
  travels with the project. A link names a folder on one machine, so a project folder used from both a Mac and a
  VM asks for «Re-link to TCC's copy» each time it moves to the other one.
- **The car is written by the method's own `set-car`** (tcc#169): the agent's `save_car` wrote `project.json`
  with TCC's code; the method writes it now, so a blank generation or body, or a body the method does not list,
  is refused with the method's sentence and `project.json` is left as it was. The other tools keep answering
  while the method starts.
- **A report on the strip stays until it is closed** (tcc#173): an error or a store set aside was written over
  by the next line — at launch within the same second, by the plan's own lines. A report stands until its ✕ now,
  later lines wait behind it with «+1 more», and a report made before the window opened reaches it when it does.
- **TCC is tried against the newest method every night** (tcc#170, tcc#178): a nightly run of TCC's tests on the
  newest method tag shows within a day a method release that would break TCC, and the names TCC reads from the
  method — the method's contract 1 — are held by a test on TCC's side too.
- **Two more decisions leave the main window** (tcc#179): the capture series a project is at, and what the
  compare offers, are plain functions tested without a window. The wave took `main_window.py` from 6270 to 6190
  lines.

## [v1.1.2] — 2026-10-07 · boundaries that say what happened, the session told what is on screen, the menu as data, the method at v3.1.1

Paired with method `e8dabf7145dea459a9f3c591c0828c9dbeb51669` — the tag on that commit is **`v3.1.1`**.

The wave W-8 · v1.1.2, the audit's first wave (`docs/PLAN-AUDIT-2026-10.md` §2: G1, G2 and G13's first step
with its three seams), reviewed group by group and once more as a whole branch. The method stays at v3.1.1.

### Fixed

- **The session is told the preset and the edit mode that are on screen** (tcc#151): with two presets it was
  told none, and an override left by another project was reported as if it were shown. A theme switch is told
  too.
- **An agent's write re-reads the project once, not the whole ↻** (tcc#152): a burst of writes is one re-read
  after it settles, with no REW ping, no model refresh and no update question per write. A write that lands
  while the close question is up is re-read after Cancel, and a quit asked during a save closes the window
  when the save lands — both used to leave the window ignoring the session's writes.
- **A long answer streams without freezing the window** (tcc#153): it is redrawn about fifteen times a second,
  not once per word, and the last words are drawn before a tool call, a question, a notice or the turn's end.
- **A dead MCP server is said, not handed to the next session** (tcc#156): a session is refused with the
  reason, and the installation report names it too. An omp session is refused while `.mcp.json` could not be
  written — omp reaches TCC only through that file — and the strip no longer says it is unaffected. A quit
  no longer stops halfway on a `.mcp.json` holding a cut emoji.
- **A confirmation that failed or was given up on says so** (tcc#157): a failure is logged with the command
  and stays a denial; a request withdrawn before an answer — its ten minutes ran out, or its session ended —
  is taken off the screen and said as not run, so an Allow pressed later is no longer recorded as «Arbiter
  allowed» for a write REW never got.
- **The turn after omp stopped says so instead of waiting** (tcc#154), with omp's exit code and its last
  lines; when it is TCC that stopped reading omp, that is what is said — including on a frame of a shape it
  does not know, which an omp update can send and which killed the reader silently.
- **An SDK result that ended in error is said** (tcc#155) with the API's own text («API Error: 529
  overloaded», never «error: success»); a Stop is not reported as an error.
- **The reviewer's and the updater's child processes are bounded on Windows** (tcc#158); a reviewer that
  timed out says what it last printed — a sign-in prompt, usually.
- **A file of the wrong shape is said, not read as green** (tcc#159): a contract report TCC cannot read is an
  error, not «OK — nothing to fix»; a `.gitignore` that is not UTF-8 is left alone and a `.mcp.json` with a
  cut emoji is written, instead of either stopping the MCP server's advertisement.
- **Copying a car refuses a source it cannot read** (tcc#163): a folder TCC may not open, or a source that
  fails, said the copy was fine and created an empty project; «Copy» with no source named is refused too.
  The source's own notes stay when what it holds is not a project.
- **A notice keeps what is in angle brackets**: a model name such as `<google/gemini-x>` vanished from the
  chat line.

### Changed

- **The main menu is data** (tcc#161): one registry of its lines and one renderer, so a feature adds its
  lines without touching the window — the car package's «Save the car…» is the first that will. The menu
  says what is wrong with its lines in the log, and one bad feature cannot stop the window from opening.
- **Strings live beside their feature** (tcc#162), the new-project dialog's first; every key the UI names
  is checked to exist.
- **Copying a car goes through a source** (tcc#163): a folder today, a car package next, with no code in the
  dialog for it.
- **`main_window.py` may not grow** (tcc#160): a ratchet on its lines and on the windows the tests build.
  The wave took it from 6506 to 6270 lines.

## [v1.1.1] — 2026-10-03 · drop-downs that read in the dark, a sweep judged over its own range, the card with the import window, the method at v3.1.1

Paired with method `e8dabf7145dea459a9f3c591c0828c9dbeb51669` — the tag on that commit is **`v3.1.1`**.

The wave W-7 · v1.1.1, the patch after v1.1.0. The method moves to its v3.1.1, which changes no method
code (the TCC pin in `install-tcc`, the session note in a submodule); the guide's method links follow it.

### Fixed

- **Every drop-down box reads in the dark theme** (tcc#145, finding 143): the closed field, the editable
  field, the placeholder and the open list take the theme's own colours, and the open list is as wide as
  its rows — the reviewer key's provider list reads whole.
- **A TCC candidate's row names the candidate's version** (tcc#146, finding 150): «TCC 1.1.1
  (beta-v1.1.1-rc1) — newer than the latest release …», not the package's unbumped number.
- **A hand tick on a red row says it takes the capture as it is** (tcc#147, finding 149): the row's
  choice moves to «Take it as it is» and an orange line says the check calls it unusable; unticking
  moves it back to «Re-take».
- **The capture check reads a sweep over its own range** (tcc#148, finding 146). A sub's or a tweeter's
  sweep is judged over the range REW says it was taken with, so a band-limited sweep is no longer
  «truncated»; where REW holds no range, truncation is not judged. A title of the wrong kind is said —
  `(sw)` on an RTA, `(rta)` on a sweep, a tweeter's title on a sweep that peaks below 200 Hz, a sub's on
  one that peaks above 2 kHz — with what to rename or re-take.
- **The capture card agrees with the import window** (tcc#149). A capture the window judged usable over
  its own range reads green on the card («usable over its own range») and stays out of the UNUSABLE
  strip, and a title clash taken as it is reads «taken as it is» — until the method's own check reads a
  sweep's range (hub #247), when this goes.

Known in v1.1.1: the method's own step check still counts such a capture unusable until it reads the
sweep's range; captures imported before v1.1.1 have no window verdict and stay red on the card; an Apply
pressed twice before the check finishes records no window verdict.

## [v1.1.0] — 2026-10-03 · capture quality at import, agy through Google Cloud's ADC, the reviewer's route for every session, the method at v3.1.0

Paired with method `705ab3e63c08912f8942c8369b439cda4259bdf3` — the tag on that commit is **`v3.1.0`**.

The wave W-6 · v1.1.0, one wave with the method's W-6 · v3.1.0: TCC v1.1.0 pins the method's v3.1.0
and is released the same day. **Update both** — TCC's Updates tab offers the method's update beside
its own; a TCC v1.1.0 next to an older method reads channels by their literal names, as that method
does.

### Added

- **agy through Google Cloud's ADC** (tcc#135, hub #235). For an account Google's AI Studio gives no
  key — or on Google Cloud's free trial, whose credit pays for Gemini on Vertex AI — agy signs in
  with Application Default Credentials. TCC takes the method's one switch for it,
  `AGY_ADC_AUTH=true` in the machine's critic-env, for its own reading of agy's models too, so a TCC
  started from the Dock sees agy's list; the diagnostics name which sign-in agy will use (ADC with
  its account and project, agy's own account, or none, with the way out); and under ADC the
  reviewer the method names there, Gemini 3.8 Flash (High), is recommended rather than marked «not
  recommended».
- **A warning when REW holds two measurements under one name** (tcc#94). The import window and the
  measurement card name the title(s) and say to rename or delete the extra one in REW; the curve
  window says the same instead of «REW is not holding this measurement». Nothing is renamed or
  blocked: the curves and the method cannot tell which one to take, so the name has to be made
  one again in REW.
- **Capture quality at import, while the microphone is in hand** (tcc#21). The import window checks the
  sweeps you tick with the method's own capture verdict — a sweep that never completed: silent, flat,
  truncated or unreadable — on its own thread, and marks an unusable one red with the method's reason on
  hover. You choose: «Re-take» (the default: it is not taken, and the round keeps waiting for that name,
  so a re-take under it opens ticked once the unusable one is deleted in REW) or «Take it as it is» (taken, and not asked about again for that
  capture). Import is never blocked. Noise and distortion stay REW's to report. After an import, the
  round's check now looks only at what was taken: a sweep left for a re-take no longer reads «taken,
  unusable», and a good one nobody ticked no longer turns green. «Take it as it is» is TCC's answer only:
  the method keeps its own verdict — the card reads «unusable» and the method's step counts the capture as
  such. Tell the session if you want it to count; if the method still refuses, that is its call (the
  Arbiter, 2026-10-03).
- **A turning wheel while a new reviewer pick is checked** (tcc#140, finding 142). For the minute
  the check takes, the footer says «… · checking…» beside the «!» instead of the previous
  reviewer's red line, and the «!» claims a fallback only when the reviewer asked for this pick
  answered as another model.

### Changed

- **The method at v3.1.0** (tcc#134, hub #233, #236, #237). TCC binds a DSP ledger row to its
  channel through the method's own map, one rule for both (`w_L` ↔ `w-L`). A session TCC starts —
  in the app or in a terminal — is told the footer's reviewer route as well as its model, so its own
  run of the method no longer goes to the API on a stored key whatever the footer says; this closes
  the gap v0.1.46 named. The Updates tab now knows the newest agy and the newest native Claude Code,
  so their rows read «up to date» or the newer version.
- **The Updates tab remembers what an update learned** (tcc#138, finding 140). After «Update» or
  «Update all» a tool reads «already the newest» across Re-check while its version stays the same
  (for up to 12 hours), and the receipt shows the move the row saw («2.1.286 → 2.1.287»). A tool
  whose source cannot name its newest version says so plainly instead of inviting an update.
- **The reviewer-key window** (tcc#136, findings 137, 138). Its rows keep their height when the copy
  line appears, the window shrinks back when it goes, and places are joined with «and» («Delete the
  key from the secure store and the Windows environment variables?»).

### Fixed

- **No update offers a move back** (finding 144). With the method at a candidate newer than its latest
  release (3.1.0 against 3.0.66), the Updates tab offered «a newer one is out: 3.0.66», and the press would
  have rolled the method back. Versions are now compared as numbers: an install ahead of the newest release
  reads «newer than the latest release (a candidate)», with no update offered, and the method's and TCC's
  update presses refuse an older target before they touch anything.
- **«Back up to GitHub» counts its two steps** (finding 145): «(0/2)», then «(1/2)» with a line that says
  the next press makes the private copy on GitHub, then it hides.
- **The card follows the import window's choice** (finding 147). A capture taken «as it is» reads green
  («taken as it is»), a title left on «Re-take» reads yellow until a new sweep comes in, and an import into
  a round that had closed opens a new one instead of being refused by the method.
- **The terminal session gets the reviewer's route on Windows** (finding 148): the `cmd` line no longer
  arrives with broken quotes, in Windows Terminal and in a plain console, so the model, the route and the
  hint reach the session intact.
- **Hover after a switch to another app and back** (tcc#137, finding 139). The widget that was under
  the mouse no longer keeps its hover look, and hover works at once on return, in every window.
- **A test suite that cannot carry state across tests** (tcc#141): the MCP tool calls a test leaves
  running are drained before the next one, and a finished test's window stops its own catalogue read
  and reviewer probe.

Known in v1.1.0 (W-7's pool): every drop-down box in the dark theme is a light grey field with pale words (finding 143); the capture check reads a band-limited sweep, such as a sub's, as «truncated» — «Take it as it is» takes it (finding 146).

## [v0.1.46] — 2026-10-02 · omp, agy, gh and Claude Code updated from TCC, the footer's reviewer is the one that runs, a «don't ask» that stops asking, the guides one click away, the reviewer key deleted in one place, the method at v3.0.66

Paired with method `fd89466e782f10f579543dcd38a276719bc20251` — the tag on that commit is **`v3.0.66`**.

The wave W-5, collected with the Arbiter on the Mac and on the Windows VM and built on his OK, issue by issue.
It is one wave on two products: the method was tagged first, and this release pins its tag. What he meets first:
the diagnostics window has an «Updates» tab, where omp, agy, gh and Claude Code show their versions and update
beside TCC and the method; the reviewer picked in the footer is the reviewer that runs, whatever a `critic-env`
file pins; «Don't ask at all (auto)» no longer stops on read-only commands, and a fourth choice asks about nothing;
a bold «Guides» submenu and a «?» after the header's target curve open the guides; and the reviewer-key window
deletes a copy of the key left in a shell profile or in the Windows environment. Then, on his word, the wave took
in everything deferred to the next one (tcc#126–#132), so that no tail goes into v1.1.0: the method at v3.0.66,
«Delete the key» in the reviewer-key window, a permission gate that knows many more ways to lose a disk, hints
that say only what is true, check boxes that show in the dark theme, and a TCC that exits when its window closes.

### Added

- **Updates for omp, agy, gh and Claude Code, on a tab of their own** (tcc#98, finding 107, hub #219). The
  diagnostics window has a new second tab, «Updates», with TCC's and the method's update rows, the beta box, and a
  row for each of these tools that is installed: the version here, the one its source offers («unknown» when the
  source cannot tell), an «Update» button per tool and «Update all». The rows come from the method's own
  `upkeep.py`; a tool that does not update keeps its row and says why. While a session runs in TCC, the omp and
  Claude Code buttons (and «Update all» when it would take them along) are off, and an orange line gives the way
  out: restart TCC and update before you start a session. A problem report carries the tools section whichever
  tab is on screen. The Installation tab keeps the report box, now at the tab's full height.
- **A fourth choice under Settings → Ask about: «Don't ask at all, not even about the irreversible»** (tcc#115,
  finding 123). Nothing from the session's tools asks, not even a delete or an overwrite outside the project; each
  such command is written into the dialog as a line, «Let through without asking: …». TCC's own DSP and REW writes
  still ask, inside the tool.
- **An ASK door to the reviewer** (tcc#116, finding 124). The session can put a plain question to the reviewer,
  with no review package and no tuning contract, through the model and route picked in the footer. The answer
  shows in the dialog as «ASK · <model>» and is filed as `process/reviews/<time>-ask.md`; it is not recorded as a
  review. The session's prompt names this door, and TCC tells the session it is open even in a fresh project,
  where a review is not ready yet.
- **The guides one click away** (tcc#120, finding 134). Help's single «User guide» entry is now a bold
  «📖 Guides» submenu: the quick guide, the full guide and the target-curve guide, each at the version you have
  installed. A small «?» after the target curve's name in the header opens the method's guide to target curves.
- **«Delete the copy of VAR» in the reviewer-key window** (tcc#112, finding 127, hub #230). When the key is in the
  secure store and the same variable is still set in a shell profile or in the Windows environment, a button for
  each such variable deletes that copy; it asks first, and «Keep» is the default. After a save the window asks
  the same question itself. The stored key stays, and nothing else is moved or stored: the window runs the
  method's `key move-shell <provider> --drop`.
- **«Delete the key» in the reviewer-key window** (tcc#127, finding 136). One button removes the provider's key
  from the secure store and from every copy the window can reach (a shell profile, the Windows environment); the
  question names each place first. The line after it says what is left: «No copy is left: … nothing is charged»
  only when that is true, and otherwise where the copy still is. To bring the key back, paste it and save.

### Changed

- **«Don't ask at all (auto)» asks only about what cannot be undone, on both routes** (tcc#115, finding 123). It
  stopped on read-only commands, because any `$( … )`, backtick or loop counted as irreversible. TCC now reads a
  command the way the shell does (quotes, `;`, `&&` and new lines, `$( … )` and backticks, loop and `if` bodies,
  heredocs, `bash -c` scripts) and judges each part. Let through: reads, edits and writes inside the project,
  also when they are built from substitutions and loops; `2>/dev/null` and its kind no longer count as a write.
  Still asked: a delete or an overwrite outside the project, also when it comes through `xargs` or as a script
  piped into `sh` or `source`, and a command TCC cannot read through (a command named by a variable, a delete
  whose target is a variable, a `case` or a function). The question says why: «A command that cannot be undone».
  On an omp session auto now asks about these too; before, it asked about nothing there.
- **Flash can be picked as the reviewer** (tcc#118, finding 129). Its row in the reviewer picker is enabled and
  marked «not recommended», with the method's reason on hover, and the footer keeps a soft warning. The choice is
  the tuner's.
- **The feedback form's «From» is optional** (tcc#121, finding 135, hub #228). Its hint says it is only for
  someone who wants an answer: email, Telegram or phone. A report the form answered but did not take now says the
  form may have changed and to update TCC (Menu → Diagnostics and updates), with your text on the clipboard; a
  network failure keeps its old words (hub #231).
- **The method at v3.0.65** (tcc#112, hub #225, #227, #230, #231). The feedback form is English, so TCC sends the
  method's English choice words; TCC's own labels stay in your language. A session the method reopened after
  closing it (`session-reopen`) is open again for TCC, and quitting asks to save. A driver's Fs copied in from
  another project is now a warning before the sweep, printed by the method to the session. The reviewer-key window
  works on the method's new `key move-shell`; with an installed method older than v3.0.65 it offers no delete and
  says to update the method first, which the updater does.
- **The method at v3.0.66** (tcc#126, hub #232). The old `D_` prefix is refused again (a channel is
  `<driver type>-<variant>`, e.g. `sr-LH`, `sw-r2`); a ledger row the method banks under the hyphen (`w-L`) binds
  to its channel written `w_L`. The handoff box and the diagnostics name a stale CONTINUE block, as the method
  warns of it, and say where the block and the ledger stand. A stale channel is cleared only by a capture that
  names it as a whole code, read as the method reads evidence (a typed `w_L`, a bracketed code, a « + » list).
  An in-app «Update the method» is read by TCC at once, whole; if it cannot be, TCC keeps the old one and says to
  restart.
- **A reviewer TCC runs for a login pick never goes through the API** (tcc#127): a CLI, agy, codex or Claude SDK
  pick runs as the method's `--via cli`, so a stored key no longer takes it to the API, and its child gets no
  vendor key. A session that runs the method itself still reads the stored key until the method's own route
  setting lands; deleting the key covers that too.
- **The permission gate knows more ways to lose a disk** (tcc#128). Its shell reading is a module of its own, and
  it now asks about: a whole mounted disk (`/Volumes/…`, `/mnt/…`, `/media/…`) and `/root`; a relative climb out of
  the project (`rm -rf ../..`); PowerShell's `Remove-Item -Recurse` and its aliases on a wide target; `cmd /c`
  with `rd /s` behind `if exist`; a `cd` or `pushd` to a wide or unknown folder before a recursive delete
  (`cd "$dir" && rm -rf *`); a home the line sets (`HOME=/ …`, `${HOME:=…}`) or spells another way
  (`//Users`); a bracket glob that bash widens (`/[^x]tc`); an interpreter option whose value comes from another
  command's output. A pipe into `rm` or `chmod -R` asks; `ls … | grep … | xargs chmod 755` on a narrow listing
  does not. Still not judged: cmd's redirect targets and `for /f` strings.
- **Check boxes wear the radios' ring** (tcc#131): in the dark theme on Windows they were invisible. Every check
  box, in dialogs and in list rows, is a grey ring that is an orange square when ticked, in both themes; a disabled
  one is grey. A disabled «Send» and «Cancel» in the feedback window look disabled.
- **Orange buttons say their words in white** (tcc#122): «Message the developer», «Send →» and every other orange
  button, in both themes, on an orange a step darker so that white reads at 4.5:1 or better.
- **One radio ring that reads in both themes** (tcc#122): in the dark theme the unselected radios were invisible on
  Windows. The ring now shows on every surface, and a chosen radio is an orange disc.
- **The light theme's blue reads at 4.5:1 or better as text** (tcc#122), on every panel and bubble.
- **Polish and German for every new and changed string** of this release (90 keys), translated by the Advisor.

### Fixed

- **The reviewer picked in the footer is the one that runs** (tcc#113, finding 130, hub #226). A model or provider
  pinned in the machine's or the project's `critic-env` outranked the pick: «API · gemini-3.1-pro-preview» ran as
  `gpt-5.6-terra`. TCC now passes the pick by the method's `--model` (an older method gets the variable it got
  before). A pin the run set aside is named in the footer, «pinned in a file, set aside», with the variable, value
  and file on hover, and in what TCC tells the session. Advice to choose another model points to the footer, not
  to a `critic-env` line that no longer decides. A review that answered no longer carries a false «the reviewer
  CLI refused the model» hint (the set-aside line was read as one), and the note about a rejected API key comes
  only from the method's own line that says so.
- **A review package passed by its relative path reaches the reviewer as that file** (tcc#119, finding 133). The
  path TCC prints under a failed call (`process/reviews/…-critic-package.md`, relative to the project) went to the
  reviewer as text. It is read from the project now, and a path that names no file is refused by name.
- **The import form's likely typo goes to the closest missing name** (tcc#114, finding 122), not to the first close
  row in REW's order, and a capture of another series (`sw_B1` for `sw_3`) is no longer offered as a typo. The
  strip's notice offers the same fix as the form.
- **Windows: a taskbar pin made from the Desktop shortcut is one button with TCC's window** (tcc#111, finding 121).
  After the window is shown, TCC finds its own pins that lack its app id and stamps them; a start with nothing to
  repair runs nothing.
- **The reviewer-key window on Windows** (tcc#117, findings 125–128). A key set in the Windows environment
  variables is named as such, not as «line None»; a focused button no longer cuts its words; saving a key lifts
  the API rows' old refusals in the reviewer picker. While the method's key command runs (on Windows the
  environment write takes about five seconds), the window shows the wait cursor and «Saving…» or «Removing…»
  instead of freezing.
- **`--install-desktop` under the Windows installer** (tcc#124, hub #229). One install said the shortcuts were not
  created; the cause is not proven yet. TCC now hands the installer its lines before it ends, writes the exit it
  chose to `tcc.log`, and gives up on the shortcut stamp after 60 s instead of hanging the install. The method's
  installer prints the app's exit code when the shortcuts fail.
- **The title's «update available» follows what TCC learns** (tcc#112): after an update, on Re-check, and on the
  header's ↻ and Menu → Re-read this project from disk, which now ask GitHub again. It used to stay until TCC
  restarted.
- **«Compare with» marks a version the method refuses** (tcc#122): greyed, «can't be read», down to a «?» where
  the box is narrow; the version itself is never cut, and the words are on hover. It compared with nothing before,
  and said nothing.
- **The footer's model pickers** (tcc#122, finding 132): a name that does not fit is cut with «…», «just now» is in
  your language, a full-screen footer gives the pickers its spare width («API · gemini-3.1-pr…» beside an empty gap
  reads whole now), and on Windows the language and effort boxes show EN, DE and «x-high» whole instead of «…».
- **The theme switch shows the wait cursor and takes no second click** (tcc#122) until the new theme is on; on
  Windows it takes a second or two. Project params' «Theme» row follows the switch.
- **Smaller edges** (tcc#122): the DSP tree's second line recolours on a theme switch; control mode's corner
  labels follow a language switch, and the switch keeps the window on its screen; the copy-a-car note says what
  travels on one line, the Fs its last part; `(imp)` columns have their label; an unplanned take whose name the
  grammar cannot read shows in an open round, marked «not parsed»; the tier dot judges a change as the rows do;
  the signature line and «how long ago» are in your language; a horizontal scroll bar is TCC's own thin one.
- **Failure paths that broke or hung** (tcc#123): a crossover TCC cannot read shows «?» with the ledger's value on
  hover instead of taking its row down; the updater's check stops on a silent git and never waits for a password
  prompt, and its temp folder is removed when it ends; an OpenSSH too old to check a signature is named as such,
  not as git.
- **Hints that say only what is true** (tcc#129). Only a bare 401 is read as a rejected key, for Anthropic and
  OpenAI (a 403 is mostly a region or a VPN), and the note names the variable. The key window asks the method
  whether it can delete a copy once per opening, and a method that did not answer is not called too old. An
  older method that refuses an empty feedback sender is named, with where to update it. The footer's tip goes
  with the text it is about, and a refused pick keeps its line after a session writes the process state.
- **A problem report carries the tools as they are** (tcc#130): not the versions from before an update, and a
  tools check slower than the report says «did not answer in time (15 s)», not «not asked yet»; Re-check asks a
  stuck one again.
- **TCC exits when its window closes, also after a hung tool** (tcc#132). A tools check or the shortcut stamp's
  compiler that hangs is killed with its whole process tree on its timeout, and nothing waits for it after. The
  reference links the method's target-curve guide at the tag TCC ships with, not at `main`.

## [v0.1.45] — 2026-09-30 · signed tags and a verified updater, the skill updated through its own upkeep, control mode in a small window, the method at v3.0.64

Paired with method `6d6a9877672092c62808e665c178f28f947eb7a4` — the tag on that commit is
**`v3.0.64`**, the method's first signed tag.

The wave W-4, collected with the Arbiter on the Mac and on Windows and built on his OK, issue by issue.
What he meets first: TCC's release tags are signed, and the update button checks a release's signature
before it installs anything — TCC's own and the method's; «Оновити Скіл» works on a clone with local
changes (the changes are kept as a patch and, only on his word, sent to the skill) and moves the method's
libraries with it; control mode's header keeps its words in half a screen; and the DSP tree marks every
value that differs from «порівняти з», not only EQ.

### Added

- **TCC's release tags are signed, and the updater verifies them** (tcc#102, hub #83 HUB-032). `make ship`
  tags with `git tag -s` and checks its own tag against `allowed_signers` before anything is pushed; a tag
  that does not verify is deleted and nothing leaves the machine. Before «Оновити ТСС» installs a release,
  TCC fetches that tag, verifies it against the author's key (a constant in TCC, never a file from the
  tag), and only then writes the install step; the install step checks once more, right before `uv`,
  that the tag still points at the commit that was verified. Tags before v0.1.45 predate signing and
  update with a line that says so. A git too old to check a signature says so instead of calling the
  signature bad.
- **The method is updated through its own `upkeep.py`** (tcc#91 SKL-056, hub #221 SKL-059). «Оновити
  Скіл» fetches the new release, verifies its signature, and runs that release's `upkeep.py`: a clone with
  local changes names the changed files and keeps them as a patch before the update (sent to the skill as
  an issue only if you say so), the clone moves to the new tag (so `describe` works), and numpy, scipy and
  matplotlib move with it. Clones older than the script update too.
- **Time on the dialog's messages** (tcc#100, finding 110): each message shows when it was said, faintly,
  beside who said it. A card redrawn from disk shows no time rather than a wrong one.
- **The drivers' Fs travel with a new project copied from another** (tcc#93, F-068, hub #185), behind
  their own box, ticked by default — impedance is hard to measure twice.

### Changed

- **The update window shows only your lines** (hub #221): what to do now, then the result — no typed
  command above them, on the Mac and on Windows.
- **The method at v3.0.64** (tcc#95): the first signed method tag. A state file whose name and content
  disagree is now refused by the method; TCC says so in your language, with the method's own sentence
  and repair command under it (tcc#50's warning, kept).

### Fixed

- **Control mode opens on the right half of its screen, full height** (tcc#110, finding 118): the window's
  frame, not its client area, is placed there, on the screen the window is on; a maximised window is made normal
  first and comes back maximised on leaving.
- **Both windows' minimum widths hold their tables** (tcc#106, tcc#107, findings 114 and 115): the output table
  sizes each column to its content (measured bold, so a «порівняти з» pick never moves them), and the full window's
  and control mode's minimum widths are measured from what the table and the pane's head need — capped at two
  thirds of the screen for the full window and at half for control mode — so «3500 LR4» reads whole at the
  minimum where the screen allows. A window whose minimum grows is kept on its screen.
- **The DSP tree's changed values are bold as well as blue** (tcc#108, finding 116).
- **«У фокусі зараз» sorts a capture the method's grammar refuses by its method tag** (tcc#109, finding 117),
  where the grammar would read it, not by its name's last word — a `(rta)` capture with a note after it is RTA.
- **The detail pane's head keeps its words** (tcc#96, findings 105 and 119): the title gives way first, then the
  compare labels (whole or hidden), then the tabs (down to their first letter, never nothing); the compare box and
  «закрити» keep their floors; over an EQ the actions shorten to their glyph with the words in the hover.
- **Control mode's header in a small window** (tcc#96, finding 105): tab labels and buttons shorten with
  «…» instead of being cut mid-word; «порівняти з» and «інша конфігурація» are shown whole or not at all,
  and when they hide, the compare box itself names the configuration («3.S-shelf · v_002») and its hover
  says the rest; a long configuration name no longer pushes the window past half the screen.
- **«Порівняти з» lists the open configuration's own versions under their own heading** (tcc#103,
  finding 112), with the current version shown greyed as «— зараз»; another configuration keeps its own
  current version in the list.
- **The DSP tree marks every changed value** (tcc#104, finding 113): HP, LP, gain, delay and polarity are
  marked against «порівняти з» on every tier, from the same rule the tables use, and a changed delay shows
  on the output line.
- **«У фокусі зараз» lists an RTA capture as RTA** (tcc#101, finding 111): a capture is sorted by the
  method its name parses to, not by its name's last word, so `L m+tw_55 (rta) inv` is no longer a sweep.
- **The omp models dialog before omp is set up** (tcc#99, finding 108) says what to do — omp is not set
  up yet, press «Налаштувати omp…» — with omp's own words behind «деталі»; an omp that is not installed
  keeps its install line.
- **An omp session starts again when omp refuses a tool of TCC's list** (tcc#97, findings 106 and 109).
  With a model that reads images itself, and with every model on omp 18, omp refuses `inspect_image`,
  and TCC starts it once more without it (tcc#87). Two things broke that path. The first omp's
  end-of-process mark stayed in the event queue, so the opening turn ended with nothing and the dialog
  sat on «Запускаю OMP · …» while omp worked. And omp 18 prints a stack after its refusal, so the last
  lines TCC read were all stack frames: no retry, and «omp exited before reporting ready» followed by
  five `at …` lines. The retry now starts with an empty queue, and stack frames and source excerpts are
  kept out of what TCC reads and shows of omp's errors. Checked with omp 18.3.5.

## [v0.1.44] — 2026-09-27 · omp as a full route, the reviewer checked before a session, control mode's DSP tables, the method at v3.0.63

Paired with method `680c078ab6016492d1719242a0480d058a1dbb0a` — the tag on that commit is
**`v3.0.63`**.

The wave W-3, collected with the Arbiter on the Mac and on Windows, and built item by item on his OK
(`docs/W-3-LESSONS.md` has what it taught). What he meets first: omp is a full route — a session
through omp starts, reads its tools and survives a long review, and a reviewer picked through omp is
called through omp and nothing else; the reviewer is asked the moment it is picked, so a dead or
exhausted model is red before any session, not in the middle of one; control mode's DSP tables are
one navigation with the EQ, status dots and «порівняти з» across configurations; and every model on
screen says which way it runs.

### Added

- **A user guide with screenshots, in English.** [TCC in eight screens](docs/guide/QUICK-GUIDE.md)
  is a short tour of the window; [the full reference](docs/guide/REFERENCE.md) covers every panel,
  dialog and button. The screenshots come from a real project, its notes translated into English.
- **Help → 📖 User guide.** Opens the guide on GitHub at the version you have installed, since the
  guide is not part of the installed package and its screens change between versions.
- **A guide to the house curve in TCC.** [The house curve in TCC](docs/guide/HOUSE-CURVE.md): where
  the window shows the target curve, how it opens the method's target-curve tool, and the tool's
  buttons, with screenshots.
- **The reviewer through the key: «API · gemini-pro-latest», «API · gemini-3.1-pro-preview».**
  Gemini Pro through your own API key is its own row and goes only that way (tcc#74).
- **The reviewer is checked when it is picked.** Once at launch and at once after a new pick, a short
  live call colours the picker: grey not known yet, green answered, red refused with the route's own
  words. A model its route does not serve is red now, where it read as ready. The status beside the
  picker names the check that just answered (tcc#74, #82).
- **«⚙ Налаштування»** — TCC's technical settings in one submenu, the EQ card's field order first; it
  sits at the end of the Tools section, in bold (tcc#67, #79, #81).
- **Control mode's DSP tables** — one navigation between the tables and the EQ and back, a status dot
  on each tree group and tab, «порівняти з» across configurations; the EQ band card numbers its DSP
  band, colours its type and shows bypass; tier pickers in the EQ header and band counts in the
  pickers, table and tree; the compared version's EQ row under the current one, with new / changed /
  removed marks, and the compared bands as coloured dots in the tree (tcc#51–#55).
- **Capture rounds from the method's plan.** Taking measurements in without a session opens the
  round with the list the method gives (`capture-start <N> --plan`), and the session's
  `start_capture` does the same when it is given no list (tcc#77, hub #214).

### Changed

- **The method moves to v3.0.63**: a capture round carries its own columns and is read against REW
  when it closes, a step's name leads with its id, and the reviewer script calls through omp
  (tcc#68, hub #216).
- **Every model says its route** — the picker, «Параметри проєкту» («OMP · Claude Opus 5») and the
  dialog's bubbles («GENERATOR · OMP · CLAUDE OPUS 5») (tcc#75, #80).
- **An OMP reviewer goes through omp only.** omp's full selector is sent, never cut to a bare name
  for another route; a refusal is omp's own, and nothing suggests retrying through a key. The
  generator's own model is greyed as a reviewer — it reviews nothing and hung through omp. Flash
  models are marked «не для рецензента» (tcc#74, #85).
- **Colours mean one thing each**: the reviewer's «!» is yellow for a warning (same vendor, Flash),
  red when the pick cannot review; a reviewer that answered is green in the list; the picker keeps
  its state colour under the mouse (tcc#82, #86).
- **TCC's own lines in the dialog are «SYSTEM · TCC»**; «ledger» is kept for a banked change and the
  journal's closing report. The project folder's own hooks are not announced any more; a folder that
  grants tools without asking, or a settings file nobody can read, is an orange warning (tcc#75, #80).
- **The title and the diagnostics name the project's own method** when its link holds another
  version than yours: «skill 3.0.63 · project 3.0.61» (tcc#83).
- **The SDK model list** is Anthropic's current one (Opus 5.5, Fable 5.1) and says how old it is
  (tcc#64).

### Fixed

- **omp sessions**: a session that did not start (a TypeError on `language`); a turn that hung inside
  TCC's own tools (the frame reader died on omp's long frames); a newer omp (17.4) that refused
  TCC's tool list over a tool it dropped — started again with the tools it names; a long review cut
  after omp's 30 s tool timeout — omp now waits as long as a review may take (tcc#56, #72, #85, #87).
- **Quitting** with a hung omp session or while REW is being pinged no longer aborts (tcc#63, #73).
- **The terminal «Налаштувати omp…» opens** in front of TCC — a hover tip had pulled TCC back over it,
  and with a Parallels VM running «Terminal» named the VM's Windows Terminal; it is addressed by its
  bundle id now, and a refusal carries osascript's own words (tcc#71).
- **Hover tips hide** when you switch to another app, and when the mouse has left their control
  (tcc#78).
- **Windows**: a project gets its skill link as a junction when a symlink is refused (no Developer
  Mode), so a session runs with the method; entering control mode no longer flashes small windows;
  «порівняти з» lists the versions (tcc#88, #62, #66). To pin TCC to the taskbar, pin it from its
  running window — a pin made from the desktop shortcut is a second button (TODO F-087).
- **«In focus now»** reads the open round, not the phase plan, and a next round is not shown done
  (tcc#60); the curve window says REW is offline instead of waiting for the timeout (tcc#61); the
  omp models window draws its check boxes in both themes and is wide enough (tcc#70); a state file
  whose `version` field names another version is said in the DSP header (tcc#50); the key screen,
  the theme button and the faint grey read right in both languages and themes (tcc#65); the
  reviewer's reply has its own bubble (tcc#59); the reviewer picker's colours and the project params
  follow the pick at once (tcc#57, #58).

## [v0.1.43] — 2026-09-23 · the intake form, control mode, the reviewer key in the Keychain, the method at v3.0.60

Paired with method `03ba97cda8f9767c417d18305187065409bc64c4` — the tag on that commit is
**`v3.0.60`**.

The wave W-2, planned and reviewed with the Arbiter item by item (`docs/DECISIONS-W-2.md`). What
he meets first: a new project starts on the method's intake FORM instead of an interview; a
session running in a terminal gets its own window layout, «Режим контролю», with zones that
resize; the reviewer's API key is entered in TCC and kept in the Keychain rather than in a shell
profile; and the method moves to v3.0.60 — one version line per project, with configurations saved
into the DSP under their own names and compared with the one they continue. The capture card
scrolls its list while the picker stays put, a wrong capture title is fixed in the import form
instead of refused, a curve that is not there is yellow (red is for one that failed), and the
window says whether the tune's history is kept and backed up.

### Added

- **The intake is a form.** Project menu → «Інтейк…» opens the method's own intake page in your
  browser, in the interface language; a new project opens on it straight away. Save writes the
  project files and the window follows. When phase 0 has everything it needs, the status line
  offers to start the session — one click, never automatic (hub `#194`).
- **Copying a project asks for the seat.** Driver, passenger, both, all, rear left or right — no
  default, in the method's own words, with the source's seat named beside it, because another seat
  is why a copy exists (hub `#193`).
- **Control mode, for a session running in a terminal.** One header button switches the window:
  TCC takes the right half of the screen and the terminal the left; on top, «Моніторинг» (the
  session's journal as it happens, «Готово» and «Прослухати»), the virtual and output tables and
  the EQ, level, delay and phase views; below, the left and right panels side by side. Both
  borders drag, and stay where you leave them; the mode is remembered per project (F-069).

- **«Ключ рецензента…» in the menu** (hub #197): where each provider's reviewer key is used from —
  the OS keystore, the `critic-env` file, the environment, or nowhere — never the key itself; a
  hidden field that hands a new key to the method over stdin; and, for a key still exported from a
  shell profile, its file and line and the method's own move, opened in a terminal where it asks
  first. Reachability now asks the method, so a key kept only in the Keychain is not called
  unreachable. With a method older than its key commands, everything reads the file as before.

- **Saved configurations by their names** (hub #198): «Збережено в DSP…» in the DSP header
  records that the shown version went into a device preset under a name (`SQ-2`), a slot, a
  preset number and a purpose — through the method, which finds the configuration it continues.
  The header then reads `SQ-2 · v_006`; «порівняти з» lists every version with the names it was
  saved under, and compares by default with the configuration this one continues, never merely
  the number below.

- **Whether the tune's history is kept and backed up is on screen.** The Project params header
  carries a dot and a word even when folded: red when git does not run or the folder is not a
  repository, yellow when there is no backup or commits are not pushed, green when it is backed up
  — with the next command on hover. The rows inside name the branch, the changes and the backup.
  «Зробити репозиторій» and «Копія на GitHub» run the method's own commands; the GitHub one is
  shown whole and runs only on yes.

- **A session running in a terminal is named in the footer** (TEST-FINDINGS 41): «⌁ у терміналі:
  agy · <model>», from the MCP handshake and the model the session names for itself in
  `get_tcc_state`, beside the picker that keeps saying what TCC would start.

- **At a phase's end, the next phase is offered in a clean session** (hub #201): TCC asks the
  method's `handoff` whether everything the next session needs is on disk, shows what is missing
  if anything is, and otherwise starts the clean session with its first message on the clipboard.

- **A capture under a wrong title is fixed, not refused** (the Arbiter's A17): the REW import form
  fills the New name it found — the round's spelling (`sw_1` for `sw_01`) or the closest name for a
  likely typo — and leaves the row unticked, marked `≈`, for a conscious tick; the strip points to
  it while a round is open. A title the round had already taken is superseded in it afterwards.
  Red now means a curve that is there and failed the check; a curve that is not there is yellow.

### Changed

- **The register's per-project layout is read** (hub #195): `state/versions/` and
  `state/slots.json`, which the method uses for every new project from v3.0.60, beside the old
  per-preset tree, chosen per project. The method is vendored at its tag **`v3.0.60`** (`03ba97c`).
- **Each card in the right column scrolls on its own.** The capture list scrolls, up and down and
  sideways, while the picker, its buttons and the legend stay where they are; the plan card has
  its own scroll; the border between the two cards moves and is remembered. Capture names are
  whole again: a panel too narrow for every column scrolls the columns instead of cutting names.
- **The vocabulary the method settled is the window's.** A capture series `_N` is never called a
  DSP configuration; what the ledger banks is a *configuration (version v_NNN)*, fixed in a
  *preset*; the Ukrainian, Polish and German windows say *register of configurations* where they
  said *ledger*.
- **The DSP section names the configuration in the processor** — `v_007` in its header with a
  dot, yellow while any channel is only proposed, green once all of it is entered — and the
  channel tables can be compared with another version, the previous one by default, the changed
  cells marked (F-070).
- **The capture card**: protection sits in the picker's row, the legend is one word per status on
  one line, the status line is above the row in blue, and **Готово** hands the round's captures to
  the AI — as a signal, so a session in a terminal gets it too (TEST-FINDINGS 31).
- **The REW import form opens with the round's names filled in**, its columns can be dragged, and
  "Select all / Clear selection" sit at its foot (TEST-FINDINGS 28).
- **The capture order** moves a selection of rows as one block, is saved when you say so — the
  hint had promised that since July and nothing wrote it — and can be copied between SW and RTA
  (TEST-FINDINGS 34).
- **A running tool call and the whole turn show how long they have been going** (TEST-FINDINGS 5).
- **The "Agent commands" question comes first** in its dialog, in three short sentences
  (TEST-FINDINGS 1).

### Removed

- **The conversational DSP-profile interview at "New project".** The form asks it, and for a
  processor the method has no profile for, the form's own page does. A terminal AI chosen at
  "New project" now starts from the offer after the form, told the intake is already filled.

### Fixed

- **The update row says what went wrong instead of blaming GitHub.** On a Mac whose only `git`
  was a broken Xcode shim, the row read "could not reach GitHub" while GitHub was fine and the
  real error sat two lines lower in the same dialog. A failed probe now reads `probe_failed` with
  git's own words, and every way the probe can fail — git missing, git refusing, a repository that
  answered with no matching tag — leaves a line in the log (TEST-FINDINGS 40).
- **The protective filter a curve was measured through shows on its row.** It was drawn as a
  10 px glyph nobody could see; it is a small mark with the short legs now — `HP100`,
  `HP1k · LP3.5k` — and the full wording on hover (TEST-FINDINGS 30).
- **A sweep listed under RTA is no longer called `(sw) (rta)`**, and an RTA row no longer trails
  a cut-off "this check does not apply" (TEST-FINDINGS 30).
- **The set picker lists rounds**, with the live task apart from the past ones and the series on
  the hover; «серія 1» no longer stands in for a round (TEST-FINDINGS 33).
- **With a round open, the protection dialog offers output channels only**, as it already did
  with none (TEST-FINDINGS 22).
- **Closing "edit project parameters" says what happened** — a signal to the session — instead of
  printing a made-up fix with another car's channel names (F-076).
- **Sixteen unusable captures are one line, not half the window.** The count and the first
  reason, "show all" for the list (TEST-FINDINGS 29). Any long message in the status strip now
  scrolls inside three lines, every warning has a ✕ that stays in view, and warnings are red —
  the style rule meant for them had never matched.


## [v0.1.42] — 2026-09-20 · the curve window stops lying and stops dying, the method at v3.0.59

Paired with method `cf8d7d37d1a0f1b0f14c746cb945d53b594f91a6` — the tag on that commit is
**`v3.0.59`**.

The wave the Arbiter tested on a VW Passat B8 / Helix DSP Ultra S. Most of it is the curve window:
it showed one set of curves under another set's name, and it died three different ways while he
worked in it. Everything below was found by running the thing, not by reading it.

### Added

- **A plan step shows the facts it closes.** A step read `Закрити відкриті поля: project.json (8)
  і dsp_profile.json (5)` and meant nothing to anybody: thirteen facts named nowhere, in the one
  artefact the Arbiter acts on. The step now carries them, and a chip beside it opens the list —
  with the ones the project still has open marked apart from the ones already answered.

- **A capture round can say which project its measurements came from.** `_N` numbers one
  project's series, and the method refuses another project's number without knowing where it came
  from. That is not an edge case: every tune after the first on the same car starts from the
  earlier one's captures. The series question now asks both, and the round records the origin.

- **A closed round's protective record can be corrected, as a correction.** The record most likely
  to be wrong belongs to a pass already read — on a live project, a nine-position series filed as
  "no protective filter" on all ten channels while the sweeps plainly show the roll-off. Opened on
  a closed round, the Protection dialog says so, asks why, and files an amendment. The only way
  before was to open a NEW round on the same version and close it saying nothing was measured in
  it.

- **A tab for taking the conversations with the AI off this machine.** Diagnostics → "AI history"
  lists the project's sessions — when each ran, how big it is, which phase it belonged to — with the
  newest ticked; you tick the rest, name the file and say which folder. It shows the choice, not the
  transcripts: nobody reads a session in a dialog, and the two questions that matter are which ones
  and where. Each session can be its own Markdown file inside one zip (the default) or all of them
  one document; a single ticked session is always just the file. The name starts from the project
  and the DAYS being saved — `EPY-Sep2026-sessions-2026-09-18_2026-09-19.zip` — because a file named
  for today says nothing about a conversation from last week. The spinner and button that used to do
  this on the Log tab are gone: a choice of which sessions cannot be made by a number.

### Changed

- **A pull request now runs four shards per platform instead of the whole suite** — ubuntu, windows
  and macOS, each a separate runner with a quarter of the test FILES, run serially. The wait goes
  from about 21 minutes to about 5, and the whole serial run moves to the push to `main`, where
  nobody is watching: fewer tests per process is exactly what can hide the Linux abort and the
  native Windows crash those long jobs exist to catch. The release gate is unmoved and still reads
  the `main` run — which now means the tag waits for it, about twenty minutes after the merge
  rather than nothing. Measured before it was built: the suite is uniform volume, and deleting the
  forty slowest tests on Windows would have saved five of the twenty-one minutes (hub `#181`).

### Fixed

- **The app no longer dies while you work in the curve window.** Two crashes reached the Arbiter,
  with different causes, both ours. A worker fetching curves could be left with nothing holding it and
  destroy itself while still running, which aborts the process — that is now structurally
  impossible rather than guarded at each of the six places that could do it. And a 0 Hz bin
  reached the sum overlay as minus infinity and went straight into Qt's painter, which is what
  killed the app when a curve was dragged.

- **Choosing a capture set changes what is drawn, not just what may be chosen.** Picking a set
  narrowed the list and left the plot, the chips and the report on the previous set — so the
  window drew one pass under another's name and then asked REW for titles the chosen set does not
  contain. The selection now follows the set, keeping the same channels.

- **A read that fails takes the old curves off the plot.** When REW could not answer for a single
  title in the selection, the status line said so and nine curves from the previous selection
  stayed on screen with the legend naming them. A reading taken off that screen was taken off the
  wrong drivers.

- **A measurement REW is not holding is marked, and failures are red.** The window offers what the
  project has taken in as well as what REW is showing, so a round from another session can be
  browsed — and its titles looked exactly like the ones that work. Those rows are now greyed with
  the reason on hover, and a failed read is red instead of faint grey. A partial failure used to
  be dropped silently; it is named too.

- **A long confirmation no longer pushes Allow and Deny out of sight, and the whole question sits on
  the attention colour.** The command was already bounded and scrolled; the TITLE was not, so a
  request whose title wrapped over several lines moved the buttons down by exactly those lines, and
  on a short window they went past its edge — the turn then waited for an answer nobody could give.
  Title and command now scroll together in one block, bounded by twelve lines AND by half the
  panel's height, so the answer keeps its place whatever arrives. The tint itself was never drawn
  in the app at all: Qt paints a stylesheet background on a plain widget only when told to, unless
  that widget is a window — so the colour showed in a test and not where it was needed. It is told
  now, and the scrolled block is transparent on top of it, so the whole question is on the tint.

- **A gate set to "don't ask at all" no longer stops for backticks inside quotes.** Markdown spells
  code in backticks, so a `printf` writing a README with a table in it — `'| ``target-curves/`` |
  цільові криві |'` — read as a command substitution to a check that did not look at quoting, and
  was put in front of the Arbiter as "a command you cannot undo". The check now follows the shell's
  own rule: inside single quotes a backtick and a `$(` are characters. Everything outside them
  still asks, unterminated quoting is still unreadable and still dangerous, and `rm -rf /` is
  untouched. Same shape as the `|` inside `grep "a\|b"` fixed on 2026-09-11.

- **A release can no longer be tagged against a method that was never published.** Three checks
  already compared the pinned method with the checkout and with the CHANGELOG, and all three could
  agree on a commit of the method's `main` that has no version at all — which would reach a user as
  "updated to" something nobody can name or go back to. `make ship` now asks the method's own remote
  whether a published tag points at the pinned commit, and refuses by name when none does. It costs
  nothing today: the last six tags all pin a tagged method commit (hub `#182`).

### Changed

- **The method is pinned at `v3.0.59`** (cf8d7d3), 37 commits on from `v3.0.58`. Its new gates
  refuse three things this window could previously write: a capture round at a ledger version with
  no snapshot on disk, a protective record for a channel the round never captured, and a series
  number belonging to another project. Each refusal names the way out. The protective record also
  carries WHO answered now — a person, or this window filling in a channel it captured — and a
  bulk "no filter" is read as a question rather than as an answer.

## [v0.1.41] — 2026-09-18 · a report with no GitHub account, a footer that fits a narrow window, the method at v3.0.58

Paired with method `66f6bdf05d900e6f6058efd8ee8e0040027251a8` — the tag on that commit is
**`v3.0.58`**.

### Added

- **A report without a GitHub account** — "Message the developer" and "Report a problem" in
  Diagnostics can send a report straight to the developer's form, from the window, with no browser
  and no sign-in. It asks who you are (remembered for next time), whether it is a problem, a wish or
  feedback, and for a problem how far it stops your tuning; each goes to its own column of the
  developer's sheet, with the versions the app ran on. Bold, italic and lists travel as Markdown.
  What goes with your words is on screen before Send. "Sent" is said only when the form confirms it; if it does not, the whole report is
  left on the clipboard. Text only: pictures still go through GitHub. The GitHub route keeps its
  issue form, now with your words already in it (TODO F-042).

### Changed

- **The method is pinned at `v3.0.58`** (66f6bdf). Two of its changes are answers to this window's
  own ticket (hub SCR-057): the gate's `FORM_*` names are now pinned by the method's own selftest as
  a surface another repository reads, so a rename breaks there rather than here — where it would
  have been silent, the form route simply vanishing from this window with GitHub left as the only
  way to send a report — and `FORM_LABELS` exports the form's question names as data, which is the
  last place the sheet's column names still existed twice. This release does not read the labels
  yet; it stops keeping its own copy of the rest. For a tuning session rather than the window:
  a wish is now read as a WHOLE configuration and not only at its junction, so a wish costs one more
  engine pass and the report carries `full_variants`; the phase documents say plainly what Phase 1
  does on a machine with no engine; and an install can fetch the desk engine from the tag's own
  release instead of needing the .NET SDK (all `v3.0.58`). Before it, at `v3.0.57` and `v3.0.56`:
  Phase 1's crossovers and delays come from Resonalyze's engines behind the method's own wrapper;
  EQ is proposed in two parts, the coarse per-driver bands before the delays; above 1 kHz a
  mid↔tweeter joint whose two witnesses disagree comes back UNVERIFIED with both candidates instead
  of being answered; a crossover candidate is also judged by how much its group delay swings across
  the junction; and a session can send a finding to the developer's form with no GitHub account.
  `doctor` says where the reviewer's key came from and what answered its live call, and `_N` numbers
  the measurement series rather than the DSP state (`v3.0.55`). TCC calls none of the new tools:
  Phase 1's engine needs the .NET SDK or a prebuilt engine, and it is the method's session that runs
  it, not the window.
- **The form's address and its questions are the METHOD's, and TCC refers to them** (the user's
  decision, 2026-09-17). A session without `gh` writes to the same sheet through
  `rew_tool/gates/side_effect.py`, so the form is one fact with one owner: the window reads the
  address, the five question ids, the words each choice is answered with, and the rule for when a
  report counts as sent from there instead of keeping a copy beside it. Both copies agreed the day
  they were written; the cost of two is a question id that moves in one of them and a column in the
  sheet quietly filled by the other. Where no method is installed the form route is not offered at
  all — the window's GitHub route and its clipboard are what is left, and nothing invents an address.
- **The method's Windows PATH fix does not arrive through the update button.** `install.ps1` in
  `v3.0.55` puts `~\.local\bin` ahead of the Store's `python3` shortcut in the user PATH; TCC's
  button only moves the method's checkout to the newest tag, so a Windows machine where a new
  window runs the wrong `python3` needs the method's installer run once more.

### Fixed

- **Bold and italic reach the form as formatting on every machine, not just most of them** —
  what a person marks in the editor is now read off the editor's own formats. Qt's own Markdown
  writer decides emphasis from the font it RESOLVED rather than from the format that was set, so on
  a machine whose font database answered "no bold face" for the app's font the same report arrived
  as plain text with the marks silently dropped. Lists and paragraphs travel as before.
- **A narrow window no longer pushes the footer's buttons off its right edge** — the two model
  pickers give up width, down to a few characters, before the row asks for more than the window
  has, and keep their full size when there is room. Nothing in the footer used to shrink, so its
  whole width was the window's minimum: on a 1280 px screen the window came out wider than the
  screen, with "Buy me a coffee" and "Message the developer" past the edge. The reviewer's status
  beside the pickers now shows its whole text when there is room (TODO F-045).
- **...and the two buttons at its right end give up their words before the row gives up the
  window** — "Buy me a coffee" and "Message the developer" come down to their ☕ and 💬 when the
  row is squeezed, with the full text in a hover and, as before, in the main menu's help section.
  The pickers alone were not enough: seven of the footer's ten controls asked for their whole text
  and would give up none of it, so on Windows, whose UI text is wider, a window asked to be 1280 px
  still came out 1454 and the buttons still sat past the edge. The footer now comes down to 779 px
  where it used to stop at 1052 (TODO F-060).
- **A label no longer loses its last letters in the room it asked for** — a text 177.08 px wide
  asked for 177, and the eliding, which counts fractions of a pixel, cut it: the reviewer's status
  read "Критик: ще не викликав…" with space beside it, and 86 of 804 short English and Ukrainian
  texts were cut the same way at their own width (TODO F-045).
- **A copied flaw row keeps its doubt** — "Copy row" and "Copy hint" on a hypothesis now carry
  "not settled", and on a row that never stated its status "status not stated", as the row shows;
  the pasted text used to read as a verdict (TODO F-034).
- **Protection that did not reach the round is said, not reported as recorded** — after writing
  protection, from the import window or from Protection, TCC reads the round back. A channel the
  round does not hold is named as a TCC defect with the way to report it, and the Protection
  dialog stays open instead of closing as if it went through (TODO F-049).

## [v0.1.40] — 2026-09-17 · import from REW names from the round's list, blue for what REW holds, the method at v3.0.54

Paired with method `92084cde90afbeef865a0f3de61d95372b6198ef` — the tag on that commit is
**`v3.0.54`**.

### Added

- **A beta channel for TCC's own updates.** Diagnostics → Installation has a checkbox under the
  update rows: "Beta channel: also offer TCC release candidates". Ticked, the TCC row also offers
  `beta-vX.Y.Z-rcN` tags, in the hub's order (a release above its own candidates), and the button
  installs the one on offer. An installed candidate reads as up to date by its commit, whatever
  version its metadata carries. Unticked by default; an app installed from a `beta-v*` tag opens
  ticked until the box is used. The method keeps following released tags on both channels.
- **A candidate build says which one it is**: `0.1.38 (beta-v0.2.0-rc1)` on the update row and in
  the installation block.
- **The import window's new name is a list** of the names the round still waits for, without the
  ones other rows already took; a name nobody planned can still be typed (F-056).
- **A driver's Fs carried in from another project says so** in the DSP tree's tooltip and in
  Diagnostics — a warning; what goes into the DSP is the tuner's call (hub #154).
- **A name typed in the import window that is outside the naming grammar says why**, in the method's
  own words, under the table — without refusing it (hub #153).
- **An impedance sweep (`w-L (imp)`) shows on the capture card** with the series on screen: it has
  no series number, and which series it sits with does not matter (hub #153).
- **Diagnostics → Log saves the project's newest agent sessions into one readable file**: who said
  what, each tool call on one line, a tool's output cut to its first lines, and per session the
  phase, the Arbiter's turns, the model's words and the tool calls (TODO F-054).

### Changed

- **Whether a REW capture can be checked is the method's answer now** (#20): `rew_api.is_swept`,
  from REW's notes, instead of TCC's own reading of the listing. A capture that cannot be told apart
  is checked rather than skipped. A method older than `v3.0.47` leaves every row checked.
- **A capture REW holds but nobody took in is blue, not yellow** — "it is there, import it". Green
  stays for what was taken in. An old round opened with the ledger version (`v_001`) now counts for
  the series its titles carry (`_49`).
- **The series `_N` is no longer taken from the ledger version.** It comes from the open round, then
  the plan, then the highest series among the rounds; with none of them the capture card says the
  series is not known yet (hub #153).
- **The import row's protective filters are entered with the Protection form's fields** — type,
  slope, frequency and the LR24 button, for the high-pass and the low-pass — from one cell that says
  what is in the chain (F-056). It used to be two typed frequencies with LR24 implied.
- **The method is pinned at `v3.0.54`** (92084cd): one reader for measurement titles (a clarification
  after the method and `(imp)` are in the grammar), a reviewer that exits 4 when it has no answer, THD
  flaw rows in percent, facts carried in from another project marked as inherited (all `v3.0.53`);
  junctions read from the impulse, and every REW reader naming its smoothing (`v3.0.54`).
- **The curve window reads every measurement at 1/48, whatever REW's view is set to** — the curves
  and the sum under them. It read each view as it was, so two drivers at 1/6 and 1/24 were summed
  as they stood (hub #155).

### Fixed

- **A new capture round no longer starts out finished** (#38, #39). A round that asks for a capture
  an earlier round already took now waits for it to be taken again in this round. Before, it
  borrowed the earlier take: the import window said the round expected nothing and offered no
  names, and an empty round read green. A capture the new round does not ask for still counts.
- **The advice for a reviewer refused a permission by agy names what agy asked for** (#36): an
  allow-rule under `permissions.allow`, for the tool it named, and the clipboard step as the route
  that works meanwhile. It used to name `trustedWorkspaces`, which changed nothing when followed,
  and then offered `toolPermission: always-proceed` for every folder.
- **The acoustic flaw map says "7 of 8 shown" in its header** when it withholds tuning-plan rows
  (#37). The line saying so was inside a section that opens collapsed, under the rows, and was
  missed.
- **A renamed channel's earlier captures find its protective record**: a title's channel is the
  grammar's current code (hub #153).
- **The Protection form offers output channels only** when no round is open — not the virtual
  channels, which are not measured through a protective filter (TEST-FINDINGS 22).
- **An RTA capture is no longer shown as "taken, unusable"** — the capture check does not apply to it,
  and the method says so since `v3.0.53`. It reads as taken, and TCC stops re-checking it
  (hub #154).
- **A reviewer with no answer says why** — the method exits 4 since `v3.0.53`, and TCC shows its
  reasons and the package for the clipboard step instead of "the Critic failed" with the package
  lines as the reason (hub #154).
- **A distortion spike recorded in percent stays on the flaw map** and reads "THD 2.6 %"; it used to
  vanish when its level was null. A level tilt between a pair has its own label (hub #154).
- **Diagnostics name skipped captures with their reasons**, apart from the missing ones, and a round
  keyed by a ledger version reads `v_001`, not `vv_001`. Facts carried in from another project, and
  sources that no longer exist, are listed (hub #154).
- **Quitting after a session closed itself in order no longer asks "Save before closing?"** — the
  close TCC hears marks the session saved, and anything written after it takes the mark back
  (TEST-FINDINGS 26).
- **A long command no longer pushes Allow and Deny off the window** — the command scrolls inside the
  permission block (TEST-FINDINGS 24).
- **The README's install section says what the installer does since the method's `v3.0.54`**: `gh`
  and `omp` only when asked for (`--github`, `--with-omp`), not by default (hub #155).

## [v0.1.39] — 2026-09-14 · models are re-read on every start, and one that cannot run is red with the reason

Paired with method `bc6423ee505b9940c87fdb6cb476888b17245348` — the tag on that commit is
**`v3.0.52`**.

### Changed

- **Models are re-read on every start.** A CLI installed since the last start — codex, or a new agy
  model — is on the list the next time TCC opens. On Windows the reading happens inside the first
  console window (`Autosound TCC: reading models...`), waiting up to 8 seconds.
- **A model that cannot run is red, with one word for why** — not installed, sign in, region,
  refused, not checked. The reviewer footer says it in one short phrase, and the agent sees the same
  reason in `get_tcc_state`. The reload button re-checks and forgets earlier refusals.
- **The chosen reviewer is probed at session start** with one short question, so a model refused
  for this region is red before the first review. The probe runs in a throwaway folder — nothing
  lands in the project — and when the method's reviewer falls back to the clipboard, TCC puts back
  what was on the clipboard before.
- **The first console window on Windows is one short English line**, so the eye can catch it.
- **The queue row's button says what it does: "Interrupt and send".** Pressing it ends the running
  turn; a message left in the queue goes out when the turn ends.
- **Right-clicking a message's text offers "Copy all", with "Copy selected" above it when text is
  selected**, instead of Qt's "Copy / Select All".
- **A reviewer refused for this region** ("not supported in the selected location") is answered with
  "pick a different Critic model in the footer — ↻ will not help", not with the advice for a drifted
  model name.
- **The method is pinned at `v3.0.52`** (bc6423e). A commit-msg hook from `v3.0.50` on refuses
  commit messages in Cyrillic; it is installed per checkout with
  `python3 vendor/autosound-tuning-skill/scripts/commit-lang.py --install-hook .`.

### Fixed

- **A project whose `.gitignore` or `.mcp.json` cannot be written no longer stops TCC's MCP
  server.** The refusal was meant to go to the log, but through a function that does not exist, so
  it came out as an error instead.
- **Every step TCC records says so when the project's method is too old for it** — which command
  is missing and the method version that has it — instead of passing the method's usage text to the
  model, which read it as a broken ritual (#26). Only closing a session did this before, and it named
  v3.0.47 where the command has been there since v3.0.43.

## [v0.1.38] — 2026-09-13 · the Windows crash that killed CI runs was ours: how a widget leaves a panel

Paired with method `4c89fdc7527ac8d6fb5a80ca526613d585800e06` — the tag on that commit is
**`v3.0.49`**, the same method as v0.1.37.

The suite at the release: 1891 passed, 1 skipped.

### Fixed

- **Removing a widget from a panel could take the whole app down on Windows.** A widget still
  inside a layout was unparented with `setParent(None)`; Qt then deleted the layout's item for it
  in C++, while PySide kept a Python wrapper for that item in its address table. The next Qt object
  built at the same address was handed the stale wrapper, and the process died with an access
  violation in `SignalManager::retrieveMetaObject`. That is how the Windows CI suite crashed in
  about one run in three since its very first run (#19) — and the same code removes rows in seven
  panels of the app, clearing the chat when an agent attaches among them. A widget now leaves its
  layout first. Measured on the Windows runner: full suite ×10, 7 crashes → 0;
  `test_dialog_live.py` ×20, 11 → 0; a 150-cycle stress under cdb, a crash on the first attempt →
  none in 1500 cycles. macOS never showed it. Clearing a 500-message transcript still takes 24 ms.

### Tests and CI

- Tests no longer start real console keepers — daemon threads with a twelve-hour budget — on
  Windows; two of them sat in every crash dump of the previous release day.
- Two tests that checked the machine rather than a property: "this machine has an agent CLI"
  (removed; the property is covered by its own test) and a detached-thread test that asserted on a
  process-wide set another test had written to (it now checks its own thread).
- Manual CI inputs for the next native crash on Windows: `native_debug` (the suite under cdb,
  native stacks of every thread), `page_heap`, and `stale_check` (a walk of PySide's wrapper table
  after every test).

## [v0.1.37] — 2026-09-11 · everything that was "checked" and still wrong: a colour never drawn, a guard counting the wrong thing, a language nobody was told

Paired with method `4c89fdc7527ac8d6fb5a80ca526613d585800e06` — the tag on that commit is
**`v3.0.49`**, and it answers a ticket filed from here the same evening: hub `SKL-032`, the
Critic and the Advisor merged into one role.

The suite at the release: 1889 passed, 1 skipped.

Eleven findings collected from the Arbiter's own testing, in their words, and worked in waves —
what unblocks them first, not what is worst. The pattern under most of them is one thing: a check
that was SATISFIED while the thing it guarded was broken.

### Fixed

- **"Don't ask" asked anyway, about a command that changes nothing.** The gate put
  `grep -n "A\|B" file | head -25` in front of the Arbiter as "a command you cannot undo", in a
  mode they had set to never ask. Commands were split on `;|&` by regex, ignoring quotes — so the
  `|` inside a grep pattern cut the line mid-quote, `shlex` refused the fragments, and
  "unparseable is not safe" fired. Every alternation was affected: `grep "a\|b"`, `awk -F'|'`,
  even `echo "a|b"`. A dialog that fires on those is what teaches somebody to click through
  without reading, which is worse protection than asking nothing.

- **The permission bar had no attention colour at all — and neither did seven other things.**
  `mix()` takes a percentage; eight calls passed `0.10`…`0.45`, meaning a tenth of one percent.
  Computed, the bar was `rgb(255, 255, 255)` on light and the panel colour on dark. So the orange
  background asked for on 2026-09-11 was never drawn, the bar read as an ordinary panel, the
  Arbiter did not see the question, and a five-minute wait for their answer looked like the
  application had hung. What else went missing with it was not decoration: `chan-toggle-on` /
  `-wait` / `-late` are the CHANNEL'S STATE, and all three drew as a plain button.

- **A dropped connection left the session looking ready.** `API Error: The response stopped
  arriving` arrives as ordinary assistant text, so nothing marks the turn as failed: the next
  message goes nowhere and the window says nothing. The Arbiter hit it twice and found the way out
  by quitting TCC. The turn now names what happened and which control fixes it.

- **The interface, the project and the question in Ukrainian; the answer in English.** The
  language was in `get_tcc_state` and nowhere else — the model could learn it by ASKING, and the
  first turn answers before it has asked. A fact available on request is not an instruction. The
  interview route had carried the rule since `tcc#8`; the tuning session never got it.

- **Button labels clipped for the third time.** `Поза проєктом` rendered as `Іоза проєктом`. The
  guard for this existed and was satisfied: labels are capped at 26 characters and that one is 13.
  Counting characters cannot catch it — what clips is rendered width, a font and a platform and a
  language. The remedy was already in this codebase, dated: the quit dialog met the same thing on
  2026-08-19 and calls `adjustSize()`. The permission dialog never did.

- **An installed, logged-in `agy` was invisible while `codex`, which was not installed, was
  advertised.** Refusing to ask on Windows removed a console flash and cost the route entirely.
  Asked once per machine now, written to disk, never again unless ↻ — and the same change turned
  four red CI tests green, tests that had been saying exactly this for two days.

- **`GEMINI_ADVISOR_MODEL` is no longer written** (hub `SKL-032`). Two model variables for two
  tasks is what made thirteen reviewer calls come back as clipboard packages with `model: null`:
  TCC set the critic's, the advisor door looked for its own. Upstream merged the roles in
  `v3.0.49`; the test that pinned the old contract was inverted with it rather than deleted.

- **Windows CI, red since at least 2026-09-07 with nobody watching.** Of eight failures, none was
  a product defect: four were the `agy` route above, and four were tests asserting the developer's
  machine — `XDG_CONFIG_HOME` and `APPDATA` assumed unset, a directory named with a `"` that
  Windows forbids, 102 rows assumed to overflow a column, and a log directory resolved through
  `HOME` when Windows uses `LOCALAPPDATA`. `HOME` was enough only because nothing else is set
  here. The isolation fixture now closes every door, once, instead of ten tests closing one each.

### Changed

- **A failure names the one thing to do about it.** The reviewer's own words were already carried
  out; they only help somebody who knows where that CLI keeps its settings, and nobody did — a
  session on the machine advised `--dangerously-skip-permissions`. The path was read out of the
  binary: `~/.gemini/antigravity-cli/settings.json`, with `trustedWorkspaces` and `toolPermission`.

- **The clipboard answer stopped reporting the wrong end of its own string** (TCC-003). It took
  the last six lines of stderr, and in that mode those are always the banner the script prints on
  its way out. The reason sits directly above it and was pushed off the end every time.

- **`cliRouteNotAsked` removed rather than left switched off.** It described behaviour that no
  longer exists, in four languages, after the `agy` route came back.

### Removed

- The dead "route nobody asked" branch and its four translations.

## [v0.1.36] — 2026-09-11 · the flash was never a subprocess, and every watcher that polled said it was gone

Paired with method `c4c8e08344c6c78d76abd4aa00359376c3bd9fbf` — the tag on that commit is
**`v3.0.48`**, and one of its two commits answers a ticket filed from here: `TCC-009`, the
`Upgrading` flag now reads the shape of the note rather than looking for a colon.

The suite at the release: 1874 passed, 1 skipped (1653 at `v0.1.35`).

A day of TCC-006, most of it spent measuring the wrong thing. Windows flashed on screen once per
MCP call and twice at startup, and every instrument built to catch them **polled the desktop** —
`EnumWindows` from PowerShell, and TCC's own watch at 150 ms. The window lives about 60 ms. All of
them reported clean, repeatedly, while the Arbiter watched it happen. One of those logs carries
`proc=Idle`: a window whose process had already died before the poll got round to naming it.

What finally named it was an event filter inside our own process — `QEvent.Show` is delivered on
our thread, so the Python stack that created the window is still on the stack when it is logged.

### Fixed

- **The flash on every MCP call was TCC's own Qt window.** `_PhaseRow.__init__` built its steps
  container with no parent and then called `setHidden(collapsed)`. A widget with no parent IS a
  top-level window, so for an expanded phase that call put a real 200×728 window titled
  `Autosound TCC` on the desktop for about 60 ms — once per phase, on every rebuild, which is once
  per MCP call. It took the foreground on the way past, which is why it was impossible to ignore.

  Measured after: **0 visible windows across three MCP calls**, by event hook and by eye. The
  regression test builds the panel under the same event filter and fails if anything reaches the
  desktop — checked by putting the bug back, because a test that has never failed proves nothing.

- **Thirteen places cleared a layout by unparenting a VISIBLE widget** (`setParent(None)` before
  `deleteLater()`), each one a top-level window for the instant before deletion. One named helper
  now hides first (`ui/tcc/discard.py`). An outside review argued for dropping `setParent(None)`
  entirely; the suite refuted that in one run — it also detaches from the parent's child list, and
  immediately, which `deleteLater()` does not.

- **`agy models` ran on every window activation**, so every alt-tab and every closing dialog
  opened a console window nothing can hide. Four automatic paths reached that catalogue. Under
  Windows it is now asked only by the ↻ button.

- **`omp models --json` ran on the GUI thread**, twice per activation, with a 20-second timeout —
  a window that freezes on an ordinary alt-tab. It is asked once per process now, off the GUI
  thread, and only when the Arbiter has actually marked an omp model.

- **`claude auth status` ran on every activation** while its own docstring said "once, and remember
  the answer" — nothing checked what it remembered. `None` is a real answer here, so remembering
  only the answer meant asking forever.

- **The catalogue refresh started while the window was closing.** Dialogs hand activation back on
  their way out, `changeEvent` answered that by starting probes, and the app exited underneath
  them: `QThread: Destroyed while thread is still running`.

- **`GetStdHandle` and `GetFileAttributesW` were called without declared ctypes types.** The first
  truncated a 64-bit handle; the second made its own error branch unreachable, so a file that
  could not be READ reported back as hidden. Same class as the handle fixed in `v0.1.35`.

- **The startup console wrote its line into nothing.** A GUI process has no standard handles and
  `AllocConsole` does not redirect them, so the console appeared, held its moment and was blank —
  the unexplained black rectangle the message exists to prevent. It opens `CONOUT$` now.

- **The clipboard answer reported the wrong end of its own string** (TCC-003). It took the last
  six lines of the reviewer's stderr, and in that mode those are always the same six: the banner
  the script prints on its way out ("open any AI chat and press Ctrl+V"). The reason is printed
  directly above it and was pushed off the end every time — thirteen calls in a row said
  `mode: clipboard` with nothing to act on. The first call after the fix named the cause in one
  line, and it was not TCC's: the reviewer CLI wants a permission entry it has no settings file
  for, and an invalid `GEMINI_API_KEY` is tried first and spends the time before falling back.

- **TCC sent the reviewer's model but not its binary** (TCC-002). The project said
  `critic: agy:…`, the machine exported `GEMINI_BIN=gemini`, and the reviewer script reads the env
  var first — so ten calls went to a CLI nobody picked, down a path Google has closed, and came
  back as clipboard packages with `model: null`. The Arbiter's pick outranks the inherited name
  now, and the call says in the log which binary it went out with.

- **Hot paths that did far more than their trigger deserved**: a bubble re-measured the whole
  transcript on every resize pixel; the new-project note ran a real project seed per keystroke;
  three spin boxes redrew a 262 144-point plot per character typed; the splitter rewrote its INI
  per mouse-move; the process watcher rebuilt the capture grid once per write rather than per
  commit, which is what wiped a panel mid-test.

### Changed

- **A console TCC is forced to make is now shown on purpose**, long enough to read, and hides
  itself. It is going to be seen either way — `SW_HIDE` at creation is ignored on Windows 11 — so
  a legible line saying what is starting beats a black rectangle. The Arbiter's call.

- **`AUTOSOUND_TCC_WINDOW_TRACE=1`** logs a Python stack whenever a stray top-level window is
  shown. Off by default; it is what found this one.

- **`AUTOSOUND_TCC_FLASH_PROBE`** runs a chosen program three times before the main window and
  twice after, so a person can COUNT. Also the Arbiter's idea, and a better instrument than either
  watcher: an eye counting to three has none of the blind spots a poll has.

- **A failure now names the one thing to do about it.** The reviewer's own words are precise
  enough to act on, but only to somebody who already knows where that CLI keeps its settings —
  and nobody did: a session on the machine looked in `~/.agy` and `%APPDATA%\agy`, found nothing,
  and advised `--dangerously-skip-permissions`. The path was read out of the binary instead:
  `~/.gemini/antigravity-cli/settings.json`. Three answers TCC can now give by name — the project
  is not in `trustedWorkspaces`; `GEMINI_API_KEY` is set and rejected and is tried FIRST, so every
  call pays for it before falling back; the CLI refused the model it was given. Anything it does
  not recognise degrades to the CLI's own words rather than to a confident instruction about the
  wrong thing.

### Known, and not ours to fix

- **The reviewer CLI opens a terminal of its own when it needs to ask permission.** It is the only
  window left on a Windows session, and it is `agy` asking, not TCC spawning: a prompt needs a
  terminal to be typed into. Configuring the CLI's permissions settles it.

### Disproven, and removed rather than left switched off

- Borrowing a console from a child started with `CREATE_NO_WINDOW` and joining it with
  `AttachConsole`. It has no window and so cannot flash, which was the appeal. Measured on the
  machine that has the problem: it removed neither flash. A hypothesis nobody can see is a
  hypothesis nobody can retest.

## [v0.1.35] — 2026-09-07 · the pin caught up six tags, and the first thing it moved was the owner's own words

Paired with method `dcf5a68cb7318be575ca39a1fd181c62893b340c` — the tag on that commit is
**`v3.0.46`**. The previous release said catching up was next on the list; this is it, six tags in
one step (`v3.0.41` … `v3.0.46`).

The suite at the release: 1653 passed, 1 skipped, 354 s. Moving the pin alone took it from 1650 to
1652 — the method's own selftests are parameterised over its modules and it grew some — and the
owner's-line test below is the third. Nothing the method reworded broke a test here: the refusal
texts the diagnostics show are nowhere pinned word for word.

### Fixed

- **The owner's panel showed the method's vocabulary instead of the owner's words on every map
  written by a method newer than `v3.0.42`.** The line is called `symptom` there, capped at 200
  characters, and the schema separately forbids backfilling it from `why`. Both keys are read now,
  `symptom` first, so a map written before the rename does not lose the old one.

  The suite could not have seen this: every fixture wrote `plain`, because the same head wrote the
  fixture and the reader. What caught it was the pin, not a test — the lesson from that day is in
  `TESTING.md`.

### Changed

- **The pin moved from `v3.0.40` to `v3.0.46`**, and two of the six tags answer questions this app
  had filed upstream:
  - `v3.0.46` — a file valid only on the machine that wrote it no longer kills the check, and there
    is a repair path for the encoding (this closed hub#74, which had been filed against a fault
    already fixed upstream — the submodule was what was being read, not the source);
  - `v3.0.45` — two answers about protection, OFF by default, citing TCC-005 in the docstring
    itself (hub#71);
  - `v3.0.41`…`v3.0.44` — phase control became a filter, the loss-sum port, the stop as an event,
    the schema reaching the cars, and the residual carrying its band, mask and grid.

## [v0.1.34] — 2026-09-06 · what cut the two side columns was a path and a subtitle

Paired with method `dbf3f1ef8aded57210b6b4ee2121e854ceeed7e7` — the tag on that commit is
**`v3.0.40`**. The pin does not move in this release; it is behind upstream (`v3.0.46`), and
catching up is the next thing on the list.

Both fixes came from one full-window screenshot of `v0.1.33` and one measurement on a copy of the
project it showed.

### Fixed

- **The left column was cut through every row — car, DSP, mic, source — at one vertical line.**
  A side column has a fixed width and, deliberately, no horizontal scrollbar, so the column is
  laid out at the width of its widest child and only the first 260 px are visible. The widest
  child was the ledger refusal shown in the DSP section: the method's new wording names two Windows
  paths, a path has no space in it, and to a word-wrapping label a path is one word — 361 px of
  minimum width at 100 %, more at 110 % on Windows fonts. That label no longer sets the column's
  width, and paths are given somewhere to wrap. The plan's step names got the same rule, since
  the same mine was under them.

- **The right column was cut at the window's edge — the capture card's dot and second button with
  it.** The widest thing there was the card's header row: title, subtitle, "REW" and a dot, in
  which the subtitle was a plain label that gives up nothing. It elides now, and the widest row in
  the column went from 330 px to 272 at 110 %.

### Changed

- **A card's subtitle gives ground before the column does** — the same rule the left column's
  keys have followed since the panels first grew past the screen.
## [v0.1.33] — 2026-09-06 · the server was up all along, and the legend was what cut the card

Paired with method `dbf3f1ef8aded57210b6b4ee2121e854ceeed7e7` — the tag on that commit is
**`v3.0.40`**. The pin does not move.

Everything here came out of the first live run of `v0.1.32` on Windows, within the hour.

### Fixed

- **The MCP server was reported as "did not start" while it was serving — and the session then ran
  with no tools at all.** What actually failed was writing `.mcp.json`, a file that exists to
  advertise the server to a CLI started in the project folder; the window's own session connects by
  port and token and never reads it. That write now says so and steps aside instead of taking the
  server down with it.

  The refusal underneath it was `PermissionError`, and it was **not about permissions**: the file
  carried Windows' HIDDEN attribute, and `open(..., "w")` truncates through `CREATE_ALWAYS`, which
  Windows refuses on a hidden file unless the caller repeats the attribute. The error says nothing
  about hiding, so it read as a rights problem for three hours. The config is written through a
  temporary file and a rename now — a rename has no such rule, it is atomic (a half-written
  `.mcp.json` is a CLI that cannot parse its own configuration), and the hidden attribute is put
  back afterwards: whoever hid the file did not ask to have it unhidden.

- **The capture card no longer runs off the edge of the panel.** Measured on a real project: the
  card wanted 369 px in a column that had 249, and 345 of those were the legend — four items in a
  row that could not shrink by a pixel. The names had been taught to give ground the day before;
  the legend had not. It wraps now, and the card asks for 209.

- **A window blinking at startup.** The splash was hidden and shown again around the project gate,
  and the gate only opens when no project is remembered — so on every ordinary launch that was a
  window flashing off and on for nothing.

### Changed

- **The wrapping row layout is one implementation, shared** by the curve window's chips and the
  capture card's legend. Moving it turned up a fault of its own: asked how wide it would *like* to
  be, it answered with the narrowest it could *survive* — so a parent that reads the hint as a
  preference handed it that width and got every item on a line of its own.

## [v0.1.32] — 2026-09-06 · green means taken, and a curve can be read without its protective filter

Paired with method `dbf3f1ef8aded57210b6b4ee2121e854ceeed7e7` — the tag on that commit is
**`v3.0.40`**. The pin does not move; everything below is this side of the boundary.

Almost all of it comes from one live run on a real project: eleven things watched going wrong in
an afternoon, and every one of them is named where it is fixed.

### Added

- **The read window ticks the measurements it recognises, by NAME.** It used to tick the last few
  unprocessed rows, which is a guess about position — and the measurements a round is waiting for
  are not always the newest ones. Now a row whose title already answers to a name the round asks
  for opens ticked, wherever it sits in the list, and the window scrolls to it. **Two graphs under
  one name tick neither**: which of them came out is yours to say, and both are marked and named
  under the table instead. The list also shows REW's own number for each row — for finding it in
  REW's window, and for nothing else: it is the index of a view, and a filter renumbers it.

- **Taking measurements in IS the pass now.** A capture round could only ever be opened by a
  session through its tools, so a tuner working alone took measurements the ledger never heard of
  — and the first thing that writes about the pass refused: "no capture round is open", over seven
  green rows. Applying the read opens the round, records each capture under the name REW has for
  it after any rename, and writes the protective record, all off the window's thread.

- **A curve can be drawn with the protective filter taken back out.** The apparatus was there and
  called by nothing: a phase-0 solo swept behind a protective high-pass was read with the filter
  still in it, and you cannot see that in the picture — a protective `LR4 @100` and a designed one
  are the same filter, and at a junction three times away it is tens of degrees. The curve window
  has a switch, and its default is the round's own: a phase-0 read wants the filter out, a
  verification of a finished tune wants it in.

- **Each capture row says whether it was measured behind a protective filter**, with the frequency
  and the slope on the hover. Past passes too — the journal fold did not carry that record at all
  until now.

- **The car is on the panel.** A project records the cabin it is about, and nothing ever showed it
  back: the panel described the processor, the amps, the microphone and the source, and never said
  which car any of it is installed in. And when the body is missing it now SAYS so, in the same
  accent as an unanswered intake question — a blank row is exactly how that loss stays silent.

- **Something on screen while the app starts.** A second and a half of imports, then a window
  build; after an update, longer still, because the tool environment was rewritten and nothing is
  byte-compiled yet. All of it used to happen behind an empty screen.

### Changed

- **Green means TAKEN.** It used to mean "REW is showing a title like that right now", so opening
  the read window over another build's REW session turned a whole checklist green before anything
  was taken. What REW holds decides what can be offered; only a record of taking decides what is
  done — and "taken" is the whole record: the read window's own store AND every pass the ledger
  has at this series, including passes that were closed. Checked against a real project before
  this went out: a closed pass holding fourteen verified captures had read as fourteen rows still
  waiting, because only the open pass was consulted and the titles were compared as raw strings
  (`tw-L_01 (sw)` against the checklist's `tw-L_1 (sw)`).

- **The protection record has two states, not three.** An empty row says there was no protective
  filter, which is an answer — the analysis reads that curve as measured. The "not recorded"
  choice is gone from the window, and every channel of a pass is written. Whether the method keeps
  a third state on its side is a question standing with it, not something this window guesses at.

- **The read window opens at 80% of the main window, and the curve window opens full screen.**
  Both used to state a size in pixels and look at nothing.

- **The REW dot answers for now rather than for the session.** It was probed once per launch, so
  REW started after TCC stayed red until the app was restarted — while the diagnostics panel, one
  section over, was reporting REW reachable. It is re-asked when you press ↻, when diagnostics
  run, when you come back to the window, and on a slow timer while you are in it; a failed read
  puts it out.

- **The channel-tier summary moved to System params**, beside the car, the processor and the amps.
  It had been in "project parameters" on the argument that it is not part of the DSP ledger —
  true, and not the same claim as "not part of the rig".

- **"Have we built on this cabin before?" now says where it looked.** The answer is bounded by the
  projects TCC has been opened on — there is no registry and nothing scans the disk — and an empty
  answer was being read as "no prior material" when it meant "none among these". A folder inside a
  project also counts as that project now: that is how the previous build on the very same cabin
  answered "none".

- **The onboarding window runs on the same thread implementation as the main dialog**, and honours
  the same font setting, sizing and scrolling. It had its own copy of everything, and the copy was
  missing the parts that matter when a session dies.

### Fixed

- **The capture card no longer runs off the right edge of the panel.** Its two buttons were
  outside the visible area and a whole column with them. Names shorten with the full one on the
  hover, the columns share the width, and the panel starts wider.

- **`LR24` reached the tuner as `.R24`.** The button's width was a number; it is measured from the
  text now, like the two that learned this before it.

- **Two pieces of one onboarding turn glued into one sentence** — `existing profile.Перевірив:`.
  A turn interrupted by a tool call arrives in parts, and nothing put a break between them.

- **An onboarding session that died left the window saying "thinking" forever**, with the input
  disabled and nothing in the log. The shared thread reports its own end whatever the reason, and
  closing the window now winds a running turn down instead of expiring a wait.

- **The onboarding interview logs its tool calls.** The log wrapper covered the server the
  external CLI talks to and not the one the window's own interview drives — the half a new owner
  meets first was the half with no record at all.

- **The interview's language rule moved into its system prompt**, so an English sentence stops
  appearing above a Ukrainian answer.

- **A flaw row that never stated its status looked exactly like one that said "confirmed".** The
  reading has not changed (that default is the method's), but silence is now visible as silence.

- **Console windows on Windows.** The one module that spawned without the app's own quiet flags
  now uses them, and the agent's CLI is given a single hidden console for the `python`, `git` and
  `gh` it runs to inherit rather than each opening its own. **The second half is unverified**: it
  is written from documented behaviour and has run on nothing but a Mac, where none of it applies
  — so it has a switch. `AUTOSOUND_TCC_AGENT_CONSOLE=0` puts the old behaviour back, because the
  way this can fail (a console that is shown instead of hidden, for the whole session) is worse
  than the blinking it replaces, and nobody should have to wait for a build to stop it.

## [v0.1.31] — 2026-09-03 · what the owner sees, and what a report can carry

Paired with method `dbf3f1ef8aded57210b6b4ee2121e854ceeed7e7` — the tag on that commit is
**`v3.0.40`**. The pin moves for the first time since v0.1.25, four tags at once, and three of the
changes below only exist because it did.

### Added

- **A problem report can carry screenshots.** Add them, and every one is shown before anything
  leaves the machine: a 220×140 thumbnail, a click to open it full size, and an × on each picture
  on its own. That step is the whole feature, not decoration around the upload — it is the only
  place in either half that ever sees what is in the frame, and a shot of a DSP window carries a
  file path with somebody's name in it, the car, an installer's branding. What goes to a public
  repository does not come back.

  So consent is not a checkbox: what travels is what was still on screen when Send was pressed.
  A file the app cannot draw does not travel at all and says so — if it cannot be shown it cannot
  be checked. If an upload stops half-way, nothing is posted, but the number already published is
  named rather than swallowed with the error.

- **"Has this cabin been described before?" is now a question the interview asks, not one it has
  to remember.** Two tools: one answers with the method's page for EXACTLY this body (or a clean
  "no" — a platform sibling is a different car and is never even mentioned), our own earlier
  builds on that body with how much measured material each holds, and — kept separate — projects
  that never recorded a body at all. That third answer matters: a project that cannot say what it
  is is not a project on something else, and reporting it as "none" is how material goes missing
  quietly. The other tool records the car as four parts — make, model, generation, body — because
  without the body this project answers "no body recorded" for the rest of its life. The year
  describes one car and classifies nothing: a generation already IS the span of years whose
  acoustics count as the same.

### Changed

- **"Car audio analysis" shows the owner what will still be true after the tune.** It sits beside
  "project parameters" and "system parameters", so it answers the same question they do — what
  this car IS. Cuts and crossover points are the tuner's working plan and will not exist when the
  work is done; on one real map that was 8 rows of 18, standing at the same weight as two that ask
  the owner for money. What is hidden is counted, not silently dropped.

- **The new-project window says what will actually travel, instead of what the source holds.**
  It asks the seeder with exactly the flags the button will use and shows the answer — including
  how many flaw-map rows and open questions the "carry the findings" tick would bring, which used
  to be ticked blind, and a line saying their evidence names captures that live in the OTHER
  project. With the method's new split, picking a different processor leaves the channel grid
  behind, and the window now says so before the click rather than after.

### Fixed

- **The flaw row no longer cuts the number it is read for.** It showed `32 Hz · −4....` with a
  status reading `не підтвер`: three items competed on one line, and the value's size policy means
  the layout reserves nothing for it — about 53 px of the 222 the panel has. The status moved to
  the second line, where it fits whole and leaves the value ~134.

## [v0.1.30] — 2026-09-02 · the protective filter goes on the row it belongs to

Paired with method `70a4fa704b7971c17525e8f54798a52276c1e984` — the tag on that commit is
**`v3.0.36`**. The method has not moved since v0.1.25; everything below is TCC's own.

### Added

- **Two more columns in the import list — HP Hz and LP Hz — and a frequency typed there is the
  whole statement.** It means an `LR24`, because nearly every protective filter in a measuring
  chain is one; anyone who ran something else opens **Protection**, where both dropdowns live and
  the `LR24` button now sits beside them. No sub-form, no cell that opens an editor: the name and
  the chain are on the same row as the measurement they describe.

  The record is kept per CHANNEL, not per row — the same channel captured with two methods is two
  rows and one signal path. Two rows that agree collapse into one record; two that disagree stop
  Apply and name the channel, because a chain described two ways is a question for a person.
  Leaving the cells empty writes nothing, which means "read this curve as measured" and is not a
  claim that the chain was empty.

### Changed

- **The card's "Protection" button is now the review.** Entering a filter happens in the import
  list; this opens over the channels of the open capture round — falling back to the whole rig when
  no round is open, which is where somebody goes to read what a past pass recorded.

## [v0.1.29] — 2026-09-02 · reading REW becomes a choice instead of a flood

Paired with method `70a4fa704b7971c17525e8f54798a52276c1e984` — the tag on that commit is
**`v3.0.36`**. The method has not moved since v0.1.25; everything below is TCC's own.

### Added

- **⤓ now opens a list of REW's measurements and asks which of them come in.** It used to fold
  every title REW held into the capture card: on the run that produced this change, 102 titles —
  16 expected and 86 appended as "additional" rows — a card 1864 px tall, most of it another car's
  library, inside a card called "IN FOCUS NOW". Nothing enters the round without a tick now.

  The list opens on as many measurements as the round is waiting for, oldest of that batch first,
  with **+10 earlier** to reach further back one portion at a time and a **unprocessed only** box
  that hides what this project has already taken in. What was taken in is remembered per project,
  so the checklist no longer empties itself when REW is closed — or filtered.

- **Names are given in that same list.** A **new name** column, and **Give names**, which asks the
  same two questions the old ⇅ button did (which capture method, in what order do you sweep) and
  then fills downwards from the row you are standing on. Nothing is sent until Apply, and a batch
  that would leave REW holding one name twice is refused before it goes.

- **An `LR24` button** on each protective leg. Two dropdowns stay for whoever needs them, but
  nearly every protective filter is an LR24, and choosing it twice per channel was a toll on the
  ordinary path. It also fixes a real trap: the skill's writer refuses a leg with a frequency and
  no type or slope, so "type 80 and press Record" used to be a refusal.

### Changed

- **Renames address a measurement by its `uuid`, and look up REW's ordinal at the moment of the
  call.** Measured on a live REW on 2026-09-02: the same measurement is number 1 with a filter on
  and number 18 with it off, and dragging a row by hand exchanges two ordinals while every uuid,
  title and date stays put. The old flow picked "the N highest ordinals" as the newest batch —
  which, with a filter switched on in REW, is a rename landing on somebody else's curve.

- **The order of the list is capture time, not REW's.** Also measured: rows captured at 13:25 were
  served after rows captured at 20:11. Where a date cannot be read — it is a display string
  formatted by REW's own locale, not a timestamp — the list keeps REW's order and says so instead
  of sorting around it.

- **"Listening" moved from the capture card into the message composer**, beside the attach button,
  and appears only in phase 4 — the ear's phase. The capture card is about sweeps.

- **What a protective record means, corrected.** TCC read "no record" as an unanswered question and
  refused to correct anything for it. That was TCC's reading, not the method's, and it was wrong at
  the root: it treated the record as a description of the measuring chain. There is nearly always
  something in that chain — the DSP's own working crossovers, which belong there — so "no record"
  cannot mean "nothing was in it". The record is an instruction: empty, read the curve as measured;
  filled, take these out first. The method already says exactly that.

### Fixed

- **The preset never resolved on a new project**, so the DSP panel and the target curve stayed
  blank for the whole session and only came back when the project was reopened. The directory watch
  that exists to catch the first `v_001.json` was switched off by the very condition it exists for:
  `state/` does not exist until that file is written. Reported as autosound-tcc#3.

- **The right-hand column could not be scrolled** — measured at 1864 px of content in a 778 px
  column, with the plan card squeezed to 62 px above it. One scroll for the whole column now, and a
  floor under the plan card (`docs/TODO.md`, F-040).

### Known

- **The protective column is not in the import list yet.** Its two settled halves shipped (the
  reading above, and the `LR24` button); the column itself waits on a decision about how the cell
  is edited and how a row resolves to a channel before it has been named
  (`docs/CAPTURE-IMPORT-PLAN.md`, step 3).

- **A filter switched on in REW's own window changes what its API answers** — 17, then 85, then 102
  measurements from one file — and a filtered answer is renumbered with no gaps, so nothing in it
  reveals what is hidden. The import list says what it is showing rather than claiming to show
  everything, and counts the measurements this project has taken in that REW is not showing.
  Recorded for the method's own reference doc as `autosound-hub#50`.

- **"Update TCC" flashes two console windows on Windows** (F-043), and **a pin made from the desktop
  shortcut does not merge with the running window** (F-044). Both unchanged from v0.1.28; the
  launcher now logs which door it took, so the next occurrence is readable from `tcc.log`.

## [v0.1.28] — 2026-09-02 · a project written in Ukrainian stops blanking its own panels

Paired with method `70a4fa704b7971c17525e8f54798a52276c1e984` — the tag on that commit is
**`v3.0.36`**. The method has not moved since v0.1.25; everything below is TCC's own.

### Fixed

- **The DSP panel and the target curve went blank on any project whose `project.json` contains a
  character outside the machine's legacy code page — in practice, every project written in
  Ukrainian.** One line read that file with `Path.read_text()` and no encoding, so it decoded with
  the MACHINE's locale encoding; on a Windows box that is its ANSI code page, and Cyrillic channel
  descriptions raised `UnicodeDecodeError` inside a function whose own docstring promises it never
  fails. The exception took `load_project_view` down with it, which is why two visibly unrelated
  panels emptied at once and arrived as two separate complaints. Reported with a full
  reproduction, autosound-tcc#4.

  Every machine here decodes that file correctly, because macOS's locale encoding IS UTF-8 — which
  is exactly how the line survived review. There is now a test that walks the whole source tree and
  fails on any text read or write that does not name its encoding: it found three more (two writing
  the macOS bundle, one opening the process lock), none of which had bitten yet.

- **"Protection" did nothing on raw measurements — the state the button exists for.** The channel
  list came from the loaded ledger view alone, and phase 0 is before any ledger, so the list was
  empty and the dialog was never built. The only sign was a line in the status strip under the
  header, while the button is at the bottom of the right column. Channels now come from
  `project.json` as well, which names them from intake onwards, and a refusal is answered next to
  the click. The same fix stops channels without a ledger row being silently left out of a dialog
  that asks about the measuring rig.

- **The right-hand column could not be scrolled.** A round of 102 captures made a card 1864 px tall
  inside a 778 px column with nothing to scroll it: the bottom of the list was off the screen, not
  merely below the fold, and the plan card above it was squeezed to 62 px. One scroll for the whole
  column now, which is what the left column already had, and a floor under the plan card.

- **The onboarding interview showed nothing until a turn was over, and a finished interview could
  vanish.** Text is streamed into the window as it arrives, a written profile is announced in the
  conversation rather than only in the status line, and the window renders the model's Markdown
  instead of printing it — a question's answer options no longer arrive glued into one paragraph,
  and the answer box takes more than one line. It also speaks the language the rest of the app is
  set to.

- **`save_profile_field` reached the model with an empty description.** Its instructions were
  written as an f-string under the `def`, which Python does not keep as a docstring, so the model
  never saw "one field per call — don't batch everything to the end", the shape of a `groups`
  entry, or the field vocabulary. That is why an interview could end in a profile full of nulls.

- **The number fields under the curve plot no longer have the steppers drawn over their text.**
  `0.000 ms` showed as `0.000`, `250.0 Hz` as `250.0 H` and `0.70` as `0.7` on Windows: the widths
  were constants measured on macOS, where the arrows are narrower. They are now asked of the style
  that is actually drawing them, and re-asked on every zoom.

- **A turn that produced nothing now ends.** When omp gave up on a model it could not reach — a
  quota exhausted mid-turn, ten retries, "this turn produced nothing" — no end-of-turn frame
  followed, so the window kept saying it was thinking and a queued message kept promising to go
  "the moment this turn ends". Nothing was going to make that true except the Send-now button.

### Added

- **The curve window scales its Y axis.** `Y−` and `Y+` beside the existing zoom, which only ever
  moved the frequency axis; `D` and `A` hand the scale back to the fitter. A 1.5 dB dip in a view
  auto-scaled to the loudest thing on screen is a few pixels tall, and no amount of horizontal zoom
  makes it taller.

- **A log that says what happened.** The level and the rotation were configured all along; the
  calls were missing, so a completed interview left no trace at all. Every MCP tool call and its
  answer, the onboarding window's turns, and which terminal the updater opened are now recorded at
  INFO — the last one because a console window that blinks cannot be screenshotted.

- **The bug-report form says a screenshot can be dragged into it**, in the window before the form
  opens and in the form itself, and it now names which repository takes reports about the app and
  which takes reports about the tuning method.

### Known

- **"Update TCC" flashes two console windows on Windows** (`docs/TODO.md`, F-043). The fallback
  path opens two by construction — the shell's own and the one it starts — but both were reported
  as disappearing, which that does not explain. Nothing is changed until the log line added here
  says which path ran.

- **A pin made from the DESKTOP SHORTCUT does not merge with the running window** (`docs/TODO.md`,
  F-044). Two taskbar icons appear and the older one starts a second copy of TCC; pinning from the
  live window is unaffected. The shortcut's `AppUserModel.ID` is written by a PowerShell step that
  is allowed to fail quietly, and nothing today reports whether it did. Reported on 2026-09-02,
  after this release's code was written; unfixed here.

- **A console window still blinks once at startup**, and on 2026-09-02 a terminal window was
  reported blinking with it. The first is unchanged from v0.1.26; the second is not explained by
  anything that runs at startup, which is why the launcher now logs the door it takes.

## [v0.1.27] — 2026-09-01 · the taskbar pin is given something to relaunch

Paired with method `70a4fa704b7971c17525e8f54798a52276c1e984` — the tag on that commit is
**`v3.0.36`**. The method has not moved since v0.1.25; everything below is TCC's own.

### Fixed

- **Pinning the running window should now make a pin that is ours and that starts the app.**
  v0.1.26 listed this as a known fault: `Pin to taskbar` on the live window produced a shortcut
  called `Python` which, once the app was closed, did nothing at all when clicked — silently. The
  cause was never the icon. Windows builds a pin of a live window from that window's own relaunch
  properties, and finding none it falls back to the process image, `pythonw.exe`; the pin was
  starting a bare interpreter with no script, and the interpreter was exiting immediately, which
  is what "nothing happens" looked like from outside. The window now carries the three properties
  that answer the question Windows is actually asking — which command to relaunch, which name to
  show, which icon to draw.

  It also no longer rides on the shortcut stamping having worked. That step is allowed to fail
  quietly: the PowerShell it needs has every right not to compile on a given machine, and when it
  did fail the install still looked complete while the pin stayed Python's.

  **Confirmed on Windows on 2026-09-01, the day after release.** The pin made from the live window
  starts the app and is labelled `Autosound TCC`. Pinning from the DESKTOP SHORTCUT, below, is a
  different route and is still unmeasured. The paragraph that follows is how this shipped, and is
  left standing rather than rewritten: it was true when the tag was cut.

  **Not confirmed on Windows yet, and that is said here rather than left to be discovered.** The
  machine this was written on cannot execute the path at all. The code is written against the
  documented API contract, and the half that can be checked anywhere — the property identifiers
  and the exact strings that go into them — is under test on every platform. The first real
  measurement is the next Windows session. If the pin still says `Python` after this release, then
  this did not fix it, and that is worth saying rather than working around.

### Known

- **A console window still blinks once at startup.** Unchanged from v0.1.26 and not fixed here.
  The leading suspect is the startup update check: it runs `git ls-remote`, and the
  `git-remote-https` that git spawns in turn is not covered by the flag that hides the child.
  Nothing is wrong with the app when it appears, and nothing is lost by ignoring it.

- ~~**Pinning from the DESKTOP SHORTCUT is a different route, and it has never been measured.**~~
  **Measured on 2026-09-01, the day after release: it works too**, from the Desktop shortcut and
  from the Start Menu. Listed here as unknown when the tag was cut, and struck through rather than
  deleted so the release note still says what was known at the time.

### Also

Nothing in the app. Every check that needs a Windows machine is now one list meant to be executed
in one sitting (`docs/TODO.md`, "Windows-сеанс") instead of lines scattered across three trees.
The sitting is somebody's afternoon, and asking for it three times is three chances to get none.

## [v0.1.26] — 2026-08-29 · the method's commit moves to where it is evidence, and two Windows faults are named

Paired with method `70a4fa704b7971c17525e8f54798a52276c1e984` — the tag on that commit is
**`v3.0.36`**. The method has not moved since v0.1.25; everything below is TCC's own.

### Changed

- **The method's commit is shown in one place now — the installation report — and that is a
  narrowing, not a reversal.** v0.1.25 put it in three: the title bar, the update row, and the
  report. Two of the three turned out to be uncomfortable to read. In the window title it looked
  like `TCC 0.1.25 · skill 3.0.37 (757e2a344385)`, and that title is the one line a person reads
  without being asked to; the same brackets rode along on the update row. The identifier is not
  being taken away, it is being kept where it does its work: the report is what somebody pastes
  into a chat when the question is "which method was that", and it carries the whole forty
  characters, above the version. What an update is decided by has not changed either — the
  comparison behind the button still runs on the commit, never on the version string, which is
  what v0.1.25 was really about.

  The cost, said here rather than found later: when a release is cut without the method's manifest
  being bumped, the update row now says a newer build exists without saying which one. The button
  still offers it, and the report still names both commits.

### Known

Both are on Windows, both are found and written down, neither is fixed in this release.

- **"Pin to taskbar" on a running window makes a shortcut named Python that silently does nothing
  when clicked.** Windows builds the pin from the running window's own relaunch properties, and
  those are not set, so it falls back to the process image — `pythonw.exe`. The desktop shortcut
  the installer writes is stamped correctly and works; it is pinning the LIVE window that produces
  the dead one. Until it is fixed, pin the installed shortcut rather than the open window.

- **A console window blinks once at startup.** It is not one of the two consoles the app opens on
  purpose (the update window and the terminal launcher). The leading suspect is the startup update
  check: it runs `git ls-remote`, and the `git-remote-https` that git spawns in turn is not
  covered by the flag that hides the child. Nothing is wrong with the app when it appears, and
  nothing is lost by ignoring it.

### Also

Release machinery, none of it visible in the app. `make ship` no longer keeps its own copy of the
hub's tag rule: the channel checks — clean tree, published HEAD, the tag free on the remote, and
the rule itself — are asked of `hub/scripts/release-preflight.py`, so one copy of that rule now
serves both this repository and the method's. The path to that carrier is anchored to ship's own
file rather than to a home directory, after a folder rename above the trees pointed it at nothing
and ship fell before its first check; nine cases hold the shape it has to keep. `uv.lock` travels
with the version bump instead of being left a release behind. And the measurement behind
`docs/ARCHITECTURE-NOTES.md` §8 moved out of a scratch directory into `spike/`, so the numbers
that section states can be reproduced by whoever doubts them.

### Upgrading

Nothing to do, and nothing to expect: the app itself is unchanged apart from the two lines above.
The method's pin does not move — still `v3.0.36`, the same commit as v0.1.25 and v0.1.24.

## [v0.1.25] — 2026-08-27 · the app says which method it was running, and the interview stops seeing your machine

Paired with method `70a4fa704b7971c17525e8f54798a52276c1e984` — the tag on that commit is
**`v3.0.36`**. The commit comes first now, and that is the point of half this release: a version
number is a signature, a commit is an identifier, and only one of them can be checked.

### Added

- **Every screenshot now says which method it was taken against.** The title bar carries the
  method's commit in brackets beside its version, the installation report carries the whole
  forty characters, and the update row shows it too. Before this, the app told you `skill 3.0.36`
  and nothing else — and that number is kept by hand, so it could not say what the app was
  actually running. In the method's own repository the two already disagree.

### Fixed

- **The update check compares commits, not version strings.** It used to compare the number in
  the method's manifest against the newest release tag, which answers "are these two numbers
  different" when the question is "is this checkout the one the tag names". A release cut without
  the manifest being bumped read as up to date forever. The version stays on the row, because
  that is what a person quotes.

- **The DSP-profile interview no longer inherits your machine.** The onboarding agent runs on your
  own Claude Code, and it was picking up whatever that had: settings files, hooks, the working
  directory the app happened to be started from, and every MCP server you have connected — 39 of
  them on the machine this was found on, including mail, calendar and drive tools. None of them
  could be called, but they were in the agent's context, and none of that was ever intended: the
  interview asks about your DSP and writes one file in your project. Its boundary is now stated
  outright — no built-in tools, the project directory, no settings files, only its own five tools
  — instead of holding by accident.

### Changed

- The interview refuses at once, by name, if the project folder it was given does not exist,
  rather than failing later inside the SDK with a path it did not choose.

### Also

Two decisions were analysed and written down rather than left to be re-proposed: the vendored
method stays a submodule, and there will be no signed `.pkg` or `.exe`. Code signing costs money
on both platforms, and an unsigned installer is worse than the script it would replace —
Gatekeeper and SmartScreen both warn on it, `curl | bash` and `irm | iex` warn on nothing. The
reasons and the numbers are in `docs/ARCHITECTURE-NOTES.md` §8 and §9. The empty `packaging/`
directories are gone with the second of those.

Releases are cut by `make ship` from now on: it works out the next patch from the remote, refuses
unless this file already names it, checks that the line above matches the method actually checked
out, and only then bumps, tests, commits, tags and pushes. It is a dry run unless asked otherwise.

### Upgrading

Nothing to do. The method's pin does not move — still `v3.0.36`, the same commit as v0.1.24.

## [v0.1.24] — 2026-08-27 · the app can take its own shortcuts back out, and four labels stop speaking the wrong language

Paired with method **`v3.0.36`**.

### Added

- **`autosound-tcc --uninstall-desktop`** — removes what `--install-desktop` made: the macOS
  bundle, its Desktop alias, the Windows shortcuts. Only what is recognisably ours; a file of
  yours under the same name is left alone and said so. It prints the paths it removed, one per
  line, so the installer that calls it can show you what went and an uninstall stops being a
  promise. Running it twice is fine — the second time there is nothing to do and it says nothing.

### Fixed

- **Four labels kept the language the window was opened in.** The effort picker's title, the
  reviewer's status before the first review, the left panel's "no DSP yet", and the EQ copy
  button: each is written when something happens rather than when the language changes, so each
  held its first language until that something happened again. If your window always opens in
  Ukrainian, they simply looked untranslated. Reported with a screenshot; the whole family went
  with it, and a check now walks every label in the window after each switch.

### Changed

- **Effort levels stay `high · x-high · max` in every language.** They were briefly translated,
  which was wrong: they name a setting of the model route, like a model name.

### Upgrading

Nothing to do. The pin moves from method `v3.0.35` to **`v3.0.36`**; nothing in the twelve modules
this app calls changed across that range, checked file by file rather than taken on report.

Two things the method now writes that you may see in this app: rows in the project's flaw list
marked `hypothesis` (proposed from the solos, not confirmed), and a ledger version whose snapshot
says it came from a **transcription** of the DSP's screens rather than from a measurement. Both are
existing fields; this release does not yet render either differently from a confirmed one.

## [v0.1.23] — 2026-08-26 · the pin stops being silent, and our copy of the installer's constants is checked against the installer

Paired with method **`v3.0.35`**. Three items that were open for four days, one of which turned out
to have been finished on the day it was written down.

### Added

- **Diagnostics says when the method has released a version this app is not built against.** The
  pin itself is deliberate and stays — a live link to the method's `main` would hand the app a line
  that is unstable on purpose, and a red suite would stop saying whose change broke it. What was
  missing is that nobody SAID the pin had fallen behind. No button: moving a pin is a decision, not
  a repair with one outcome, so the row names the command and stops.

  It reads the tags this checkout already has and never asks the network, so an OK answer here is a
  LOCAL one — and the row says so rather than implying the internet was consulted.

### Changed

- **`--install-desktop` names every path it creates**, one per line, including the Desktop alias —
  which used to be described ("and an alias on the Desktop") rather than named. The installer that
  calls this command echoes those lines to you, and a path nothing printed is a path nothing can
  remove later.

### Fixed

- **Our copy of the installer's four constants is now checked against the installer itself.** The
  method's release-tag glob is written in four places: its three installers and this app. Its own
  checker kept its three in step; ours was the copy nobody checked, and "identical on purpose"
  meant somebody had typed it twice. It is read from the method's own `--print` output rather than
  from its source, so a rename on their side fails our suite instead of drifting past it.

### Upgrading

Nothing to do. The pin moves from method `v3.0.33` to **`v3.0.35`**; nothing in the twelve modules
this app calls changed in form or behaviour across that range — `dsp_profile` gained a function and
a subcommand, which is additive, and that was verified here rather than taken on report.

## [v0.1.22] — 2026-08-26 · released with the method, and three silent failures caught before the car

Seventeen commits, and the release that pairs with **method `v3.0.33`** — the pin is exactly that
tag, not a commit near it. Two of the three defects below broke nothing visibly: they took a
number, or a whole panel, off the screen and said nothing, which is the failure this app keeps
learning to hunt.

### Added

- **The app speaks four languages** — Polish and German beside English and Ukrainian. One list
  decides what the window offers, so a language cannot sit in the table and be invisible in the
  menu, and a test holds the four in step: same keys, same `{placeholders}`, same paragraph breaks.
- **The listening panel.** A tree of tracks on the right; open a track, open a characteristic, and
  the two finished sentences stand under it — one for right, one for wrong. Click one and it lands
  in the box on the left as a line you rewrite freely. The tick and the text are both kept and
  neither stands for the other: the pair goes to the method's journal, your wording goes with it.
  Nothing here knows what is playing, on purpose — the route says what comes next, the clicks say
  what happened.
- **The target curve travels to the tool.** Clicking it in the header opens the visualiser with
  the curve IN the link, so the page draws the project's own curve instead of a tool that has
  never heard of it.
- **Six tooltips** that say what the button does, in the words you used for it.

### Changed

- **The header's target curve reads the live pointer**, not the version stamped into a ledger
  snapshot — the curve you are EQing against now, not the one an old snapshot was designed for.
- **The message beside the target curve is one clause**, and only when it has something checkable
  to say. It used to fire on every click of every project with a curve of its own, with three
  clauses of our internal business and a contingency plan phrased as homework.
- **The DSP's rate is read through the method's accessor**, under either of its two names. The
  method renamed `sample_rate_hz` to `dsp_processing_rate_hz` because the old name never said
  WHICH rate it is — the processor's, not the capture's — and both are read forever.
- **The System-params REW row names the endpoint it actually reaches.** It printed `4735` beside
  the reachability dot; with `REW_API_URL` pointing REW at another host the dot would have been
  right and the label beside it wrong.

### Fixed

- **Closing the curve window while REW was answering could kill the app** (`SIGABRT`, mid-session,
  with a crash report). It waited four seconds for its own fetch and then closed anyway; Qt aborts
  the process when a running thread is destroyed. The window now asks the fetch to stop, waits
  briefly, and hands one that is still busy to the shutdown path instead of destroying it. The same
  half-guard in the measurement panel — the one open during a capture — went with it.
- **Every group of curves came back empty** after the method added positions and controls to a
  measurement's identity: this app built the lookup key by hand while filling the map through the
  method's own function, so nothing matched and every driver was reported as one REW does not
  hold. Both sides go through that function now.
- **The curve reached the visualiser double-encoded** — the fragment was already percent-encoded
  and Qt encoded it again, so the page decoded once, found the literal characters and drew nothing.

### Upgrading

**This release pairs with method `v3.0.33`.** Install or update both; the app is pinned to that
exact tag. The previous release rode a commit fifteen past `v3.0.19`.

- **Measurement names understand two new tokens** (method `v3.0.31`): a POSITION — `p1`…`p9` around
  the head, `x0` at the tripod — and a CONTROL, `m-L_49ctl` / `_49rep` or `-ctl1` / `-ctl3`. Titles
  carrying them now parse and keep their version and method. A group sum still takes only the
  driver's PLAIN sweep: a capture at one point of the ellipsoid, or a drift reference, is a
  measurement OF the driver and not the driver's own curve.
- **`REW_API_URL` points the app at a REW that is not on this machine.** An unreachable address
  fails per call — a red dot — rather than at startup.
- **If you exported a set with `resonalyze_ir --process` before method `v3.0.28`**, check it: a
  round keyed by a ledger version could not be found and `protectiveHighPass: null` was written for
  channels that WERE protected, which reads downstream as "no filter". Re-export, or pass `--hpf`.
  Three commands now refuse a missing round by name instead of proceeding through it.
- Nothing in this release writes to a DSP, and nothing in it touches REW's state.

## [v0.1.21] — 2026-08-23 · an evening of his corrections, and two features that arrived with the method

Twenty-three commits, every one of them work he drove in the session window, and most of them
answers to something he read on screen and said was wrong.

### Added

- **Protective filters, recorded per channel.** A driver swept behind a protective high-pass
  carries that filter's phase far past its corner, and nothing downstream can tell: a protective
  `LR4 @100` and a designed `LR4 @100` are the same filter. The method measured one junction at
  −49° with the protection in the chain and +3° with it out. A **button**, not a checkbox — you
  enter what was in the signal path and "this round was captured with protection" is derived from
  that, so no tick can drift from the filters it claims to describe. Three answers per channel:
  filters · "no protection" (an ANSWER) · not recorded (a QUESTION, and the correction refuses it
  rather than treating it as clean). The dialog collects and does not validate: the method's gate
  refuses a half-given filter and its words are what you read.
- **Copy a channel's EQ bank in the format its processor takes** — in the EQ header, named after
  the channel, and on the right-click of any channel in the tree. The formats live in the method;
  this app formats nothing. The clipboard message says which format it was, how many bands of the
  bank were written (a fixed-size bank is a FORM — its empty rows overwrite whatever those slots
  held), and what the format could not carry, with the reason.
- **Gain · Delay · Phase tabs**: one control, every channel, both tiers, in two columns side by
  side. The per-tier table answers what a tier is set to; the question somebody has about a delay
  is how they compare across the rig.
- **Right-click a value to copy it** — no menu, with a tip saying what was copied. A crossover
  copies its frequency alone, because the filter type is a dropdown in the DSP's software and does
  not paste. No leading `+` on a gain, no degree sign on a phase, no units anywhere.
- **The rig draws before the first ledger snapshot**: a project that has been described (or copied
  from another car) shows every channel in its tier, with the values arriving when tuning starts.

### Changed

- **The Resonalyze import moved to Tools and says what it takes** — settings, not a session. Its
  green **"Send to be banked"** writes the rows and the request into the AI dialog's composer,
  where you read them before they go: a first ledger snapshot when the project has none, a
  proposal when it does. The window still writes nothing itself.
- The import's verdict grew the state it was missing: **`blocked` is only ever about values the
  DSP refused**, so on a project with no profile it was false — and the window read that as the
  clear path. Four verdicts now, and the rows are offered only when they are bound AND unrefused.
- **The `☰ Menu` button**, the project name beside it as plain text, and the menu itself rebuilt
  on a language switch (it used to keep the language it was born in).
- **"Copy the car…"** is its own act in the menu, with a hint saying what travels.

### Fixed

- **The reviewer that was never called.** `call_critic` returned a clipboard package twice with
  nothing to act on, while the same package run by hand came back with a full review. The
  reachability check fell back to Google for a vendor it could not name, so a Kimi model reported
  **reachable** and was handed to the Gemini CLI. Fixed at the promise, the explanation and a
  footer note before the call.
- **A model picked in the new-project dialog was dropped** when copying a car skipped the
  interview — and when it was carried, it was written in the wrong vocabulary, so the window met
  its own setting as a retired model.
- **A renamed channel drew twice** in the rig: a channel answers to several names and the
  de-duplication was per name.
- **A quit that looked like a hang**: the wait counts out loud now, and closing again mid-save
  asks before throwing the turn away instead of going silently through.
- The `?` in the EQ view no longer explains itself with a note from a design conversation
  ("MUSWAY's edge over Helix"), and the alias check no longer paints a red dot over a name repair.

## [v0.1.20] — 2026-08-23 · a button that says Menu, and a name that is just a name

All four from the user, on the v0.1.19 menu.

### Changed

- **The header is two things now: `☰ Menu` and the project's name.** They used to be one control
  — a dropdown whose label was the project — which made the menu look like a project picker and
  the name look like something to press. The name is plain text with the full path on hover.
- **"Thanks" and "Write to the developer" are back in the footer**, and stay in the menu as well.
  Moving them out was my reasoning and the buttons are his: saying thank you and reporting a bug
  are the two things somebody does on impulse, and an impulse does not open a menu.
- **"Copy the car…" is its own line** in the menu's project section, opening the new-project
  dialog with the copying already chosen — starting from a car somebody has already described is
  a different intent from starting from nothing. Its hint says what actually travels: the car,
  the equipment and the installation — make, drivers per channel, amps, mic, the DSP and its
  profile, the naming glossary — and that what was MEASURED in the other project stays there
  unless you ask for it.
- **"Configure models" says OMP**, because that is what the list is: everything except Claude
  runs through OMP, so what you mark there is what OMP may reach for.
- **"Open project folder" has a hint somebody can act on.** The old one said "an empty folder is
  a valid new project — the intake fills it. Switching folders needs TCC opened again", which
  packed two unrelated facts around a word ("intake") that means nothing outside this repository.

## [v0.1.19] — 2026-08-23 · the ⌂ button is the main menu now

### Changed

- **Everything the window can do is in one menu, in five sections.** "Let us make this the main
  menu and gather everything there logically" — until now the same vocabulary was spread over a
  header, a footer, a button in the left column and two popups, so somebody looking for a thing
  had four places to look and no way to know which. The menu now carries: **Project** (open, new,
  import from Resonalyze, re-read from disk) · **Session and models** (start a session, terminal,
  save what the model knows, fresh session, configure models, what to ask about) · **Appearance**
  (theme, language, text size) · **Tools** (diagnostics and updates, target-curve tool) · **Help
  and support** (write to the developer, GitHub Sponsors, the Monobank jar).

  Three controls left the chrome for it, and none of them was a thing you press ten times an
  hour: the Resonalyze import button above the DSP tree, and the coffee and feedback buttons in
  the footer. Everything you do press often — refresh, diagnostics, zoom, theme, language, preset,
  models, session, terminal — keeps its own button as well.

- The menu is **rebuilt when the language changes**, which it never was: a menu item's label is
  set once at construction, so it used to keep the language it was born in while the rest of the
  window switched around it. That also makes the language check marks show the choice just made.

## [v0.1.18] — 2026-08-23 · the second door, in the state that needs it most

### Fixed

- **"Import from Resonalyze…" is visible before there is a ledger.** It sat in the DSP section and
  appeared only when the DSP tree did — that is, only for a project with a banked ledger. But the
  moment this button exists FOR is a project seeded an hour ago, with facts and a profile and no
  tuning yet, and somebody else's plan in hand. It was hidden in exactly that state. The dialog
  needs only `project.json` and `dsp_profile.json`, and says plainly when it has neither, so the
  button no longer waits for a tree.

  Same class as v0.1.17's missing menu item, found the same way: by opening the window on a
  freshly seeded project and looking for the button instead of assuming it was there.

## [v0.1.17] — 2026-08-23 · the new-project dialog had no door

### Fixed

- **"New project…" is back in the ⌂ menu.** The dialog behind it is the only path to the
  DSP-profile interview and, since v0.1.16, to seeding a project from an existing one — and its
  button in the left column had been hidden ever since "which project" moved into that menu,
  which never gained the matching item. So half of v0.1.16 shipped with no way to reach it. Found
  by the user asking where the new features were, which is the honest way to find a missing door.

### Changed

- The bundled **Helix profile carries the union of the PC-Tool modes**, not either one of them:
  the EQ frequency step is 0.01 Hz and the Q range 0.5–50, a pair that appears on no single
  screen. The user's rule — record the full range everywhere, because it can be entered by hand.
  Which way to be wrong is the point: a profile that passes a Q of 30 sends a tuner to switch
  mode at the PC-Tool screen, and they learn something; a profile that refuses what the hardware
  accepts means a valid tune is never tried and nobody finds out why. The import window says so
  now — legs are not "accepted by this DSP", they are "refused by no stated limit", which answers
  for the hardware and not for the mode you are in.
- **A DSP tier whose controls nobody has enumerated** (`groups[].fields: null`, new in the
  method's schema) no longer crashes the project view, and is not silently read as a tier with no
  controls: the params table says "controls not enumerated yet" where a channel with nothing set
  says "—". The two are a different sentence, and the method's own to-do list is derived from
  exactly these tokens.
- Vendored method pinned to the tag **v3.0.18**.

## [v0.1.16] — 2026-08-23 · a project can start from another one, and a plan can arrive from outside

Two features that answer the same complaint from opposite sides — a project that begins as a
blank interrogation — plus the Windows icon fix from the same morning.

### Added

- **Seed a new project from an existing one.** Pick a folder that already has a `project.json`
  and the installation comes over: the car, the source, the DSP, the amps, the mic, the hardware
  controls, every channel with its driver, the naming glossary, the presets, `dsp_profile.json`,
  and both prose files marked at the top as inherited. "Each next project demands a full
  description — and that should not have to be done" — and it is worst when the tune arrives from
  outside, since whoever wrote that plan has none of your system parameters and never will.

  What does not travel is the point: the measured findings (`acoustics.flaws`, `_open_questions`)
  are offered and OFF, because their evidence names measurements that exist only in the project
  they came from; `project_rev` restarts at 1; of `paths` only `measurements_repo` follows,
  because it addresses the car rather than the tune. It is an allowlist, so a project's `state/`,
  `process/`, `journal/` and ledger snapshots are not excluded by a rule somebody has to maintain
  — they are never reached.

  Seeding from the same DSP skips the capability interview: there is nothing left to ask about a
  processor already described in the folder. Pick a different DSP and the profile stays behind
  while everything else still travels. The status line says what was inherited, and how many
  facts in the inherited profile nobody has confirmed yet.

- **Import a Resonalyze virtual-DSP session.** Somebody tunes in Resonalyze's virtual crossover,
  sends the session file, and this reads it into the ledger's own vocabulary — per channel:
  crossovers, gain, delay, polarity, PEQ — then checks every value against what your processor
  can actually be given.

  It refuses rather than rounds. The sample this was built on asks for **LR48 on four legs**; a
  Helix DSP Ultra S offers LR at 12/24/36, so those eight edges are shown refused at the value
  that was asked for. A tune that looks imported and is not the one that was sent would be the
  worst possible outcome.

  Three more things it shows rather than smooths over: a limit your DSP profile does not state is
  "not checked", never a pass, rolled up once at the bottom; a dormant crossover edge (the file
  keeps values on the edge the crossover kind does not use) is greyed and labelled, so nobody
  reads a subsonic filter that was never set; and the stereo scene offset is context, not a value
  to enter — it is already inside each leg's own gain and delay. Legs that match a channel bind
  themselves; the ones that do not get a picker rather than a guess.

  No write path. Banking rows is the method's gate, which validates against the ledger head and
  produces the settings sheet somebody enters by hand; the window offers the rows on the
  clipboard, and only when nothing is blocked.

### Fixed

- **The taskbar drew Python's icon beside our window on Windows**, and a pinned shortcut plus a
  running window made two buttons — one of which did not start the app. The window's own icon was
  right all along; what was Python's was the process's identity. A uv trampoline starts the
  interpreter as a child, so the process that owns the window is `pythonw.exe`, and Windows takes
  the application from it. The app now claims an explicit AppUserModelID before the window
  exists, and the same id is stamped into each `.lnk`, which is what makes a pinned shortcut and
  the running window one button. On Windows the window icon is now the `.ico` with its seven
  drawn sizes rather than a 1024-pixel `.png` squeezed into a title bar.

  Testing this after an update needs one extra step: an already-pinned shortcut is a separate copy
  Windows keeps outside `--install-desktop`'s reach, so unpin it, start from the Desktop icon, and
  pin it again.

### Changed

- The bundled **Helix DSP Ultra S profile** states four limits it never did: the channel-gain
  range (−30…+5 dB, and deliberately not the EQ band's −30…+12 — they are different controls),
  the 20.82 ms delay ceiling, the EQ frequency range and the crossover corner range. On a real
  session that moves 53 checks from "not checked" to checked, and refuses nothing that was
  passing. The channel-gain STEP stays an open question, because nobody has verified it and a
  guessed hardware limit is enforced code.
- The vendored method moves to **v3.0.17+**: it now carries the Resonalyze converter and the
  project seeding, both with their own CLIs, so everything this release adds through the window
  is available in a terminal too.

## [v0.1.15] — 2026-08-22 · two things Windows saw that no test could

Both found by running the method's installer test in a Windows VM — one by the plan's own opening
command, one by watching the screen.

### Fixed

- **A console window blinked in front of the app.** Three times in one session on Windows 11:
  before the main window, again after it, and once more on opening the version panel. Every
  `subprocess` call in this app already asked for no window; the ones that cannot are the
  GRANDCHILDREN — the agent CLI runs the method's own `python3` and `git`, and a console program
  started by a console-less parent is given a console of its own. So "no console window" is the
  process's default now rather than a keyword each call site has to remember, and the one caller
  whose purpose IS a visible window — the terminal launcher — asks for it out loud.
- **`--version` started the app instead of printing a version.** There was no such flag, and the
  parser that lets Qt take its own flags off the same line swallowed it in silence, so asking the
  app its version launched it, MCP server and all. It prints and exits now, before the toolkit is
  even imported. An installer asks this before deciding whether to replace us, and a bound port is
  a bad answer.

### Changed

- The vendored method moves to **v3.0.17**, and two of its contracts changed under us. Flaw-map
  rows are no longer guaranteed a frequency: a new class of finding is a property of TIME
  (`energy_lag`, `ringing`, `decay_asymmetry`) and carries `t_ms` instead of a level — those rows
  were being dropped silently, so the panel drew a map with a class missing and said nothing. And
  the REW cross-check is now the verdict of the open capture round rather than of the ledger's
  head, with two new keys: the round it is about, and duplicate measurement titles — which the
  diagnostics line now puts first, because this app addresses a measurement by its title.

## [v0.1.14] — 2026-08-22 · the method's crossover maths, and a gate that was green because it was blind

No new surface: this release is the method underneath the app being corrected, and the test that
should have caught it being made able to see.

### Changed

- **The vendored method moves to v3.0.16**, which fixes a real defect in its crossover maths. Below
  about 250 Hz, a steep BW or BE filter was drawn from a transfer function that had lost its own
  answer to floating point: BW42 at 80 Hz came out at −33.11 dB where the family defines −3.010,
  BE36 at 40 Hz at +10.15. Verified here by loading the old and the new module side by side rather
  than taken on report; worst error across the hardware grid, 30.10 dB.
  **What this does and does not mean for what you saw in TCC.** The app never draws a crossover
  curve itself — it asks the method only for all-pass responses (`apf1`/`apf2`) — so no window here
  was showing those numbers. What the defect reached is the method's own recommendations: a
  crossover chosen for a steep low joint was fitted against a curve that did not describe the
  hardware, and delays or polarities settled on such a joint are worth re-deriving. **LR is
  untouched at any order** — 0.0000 dB, because that path designs a half-order Butterworth and
  squares it, so it never reaches the conditioning cliff. A rig on LR crossovers, which is what
  this one uses, has nothing to re-derive.

### Fixed

- **The gate that runs the method's own selftests was blind to half of them.** It kept a
  hand-written list of twelve modules with a completeness test beside it — and that test matched
  the quoted string `"selftest"`, which finds the modules taking the command positionally and none
  of the thirteen taking `--selftest`. Eleven of the method's modules had never been run here while
  a green test said the list was complete, and one of them was `xover_select` — the module that
  picks the crossovers the release above got wrong. The list is discovered now, by the same rule
  the method's own runner applies: 12 modules become 25, plus the installer-consistency check. The
  completeness test is a canary holding the two properties that actually broke — discovery reaches
  the subpackages, and it sees both command styles — because either failure otherwise looks exactly
  like success.

### Also

- A fresh install now takes TCC by release tag and lets the app build its own bundle: the method
  merged both requests (SCR-054, SCR-056) the evening v0.1.13 shipped and released them as v3.0.16,
  and its installer is served from `main`, so it took effect immediately. The "Known" note under
  v0.1.13 carries the same correction.
- Two cautions that come with that, both the method's to close and neither an emergency: the
  Windows half of those installer changes has not been run yet (there is no PowerShell on the
  machine they were written on — a Parallels pass is planned), and there is no fallback for an
  installed TCC older than v0.1.13, which has no `--install-desktop` to call. Such an install keeps
  working; it just gets no new shortcut.

## [v0.1.13] — 2026-08-22 · the app can install itself, and the left column scrolls straight

### Added

- **`autosound-tcc --install-desktop`.** The app now builds its own double-clickable entry point:
  an `Autosound TCC.app` in `~/Applications` with an alias on the Desktop, or — on Windows — the
  two `Autosound TCC.lnk` shortcuts, Desktop and Start Menu. Both point at the INSTALLED launcher,
  so `uv tool upgrade` moves the shortcut with it. This existed before, in the method's installer,
  as a 138-line script that opened our package to build our bundle — and once, on a clean M1, did
  not find itself. The installer can now call one command instead of carrying a builder for
  somebody else's app; until it does, the old script stays as the fallback.

### Fixed

- **The left column scrolled past the end of itself.** At the bottom of the panel the rows looked
  sliced and the space under them scrolled into nothing — 196px of it, measured. The DSP tree was
  a scroll area with its scrolling turned off, sitting inside the column's scroll, and a widget
  like that answers its parent with a size hint instead of the height it draws — and never says
  when it changes. So folding a group did not reach the column either: 66px of room handed to a
  tree that needed 886. The tree is a plain widget now; the column scrolls exactly its rows, and
  folding a group gives the room back.
- A channel's second line (`HP 100 LR4 · LP OFF · +0.0dB`) is elided rather than wrapped, so a
  narrow panel keeps one line per channel instead of rows that double in height.

### Changed

- The vendored method moves to **v3.0.12** — `align_delay_polarity`'s near-tie rule now spans both
  polarities (an exact draw settles by convention rather than float noise), and the pin stands on a
  release tag again rather than between two. Note for anyone comparing: `v3.0.12` was force-moved
  on 2026-08-22, so the same number means different code before and after.

### Known

- A FRESH install still takes `main` rather than this tag, and still builds the bundle with the
  method's own script — both halves live in the installer, which is in the method's repository.
  Both requests are filed (SCR-054 for the tag, SCR-056 for the builder); this release is the
  precondition the second one was waiting for.
  **Resolved the same evening** (added 2026-08-22, after this release): the method merged both
  (`5216b92`), and because its installer is served from `main` it took effect immediately — a
  fresh install now asks for TCC's newest tag and calls `--install-desktop`. Left above as it was
  written rather than edited away: it was true when this shipped, and what closed it is the point.

## [v0.1.12] — 2026-08-22 · the update button follows releases

The first release that behaves the way this file now describes: what the app offers you is a
release, not whatever happened to be on `main` an hour ago.

### Fixed

- **"Update" meant "take whatever is on `main`".** Both the button and the installer asked for the
  repository with no ref, and the version in the panel was read from `pyproject.toml` AT THAT
  COMMIT — so it looked like a release and was not one. Anyone pressing update got unfinished work
  with no way to tell from the row. The button now pins the tag it offers (`git+…@vX.Y.Z`) and the
  check compares the installed version against the newest `v*` tag. A build ahead of the releases
  reads as up to date rather than being told to update backwards — somebody working on `main` is
  ahead on purpose.
- A test helper wrote a glossary into the REAL project directory when imported outside pytest —
  which is how seven test channels landed in a live project twice on 2026-08-21. The helper now
  refuses to write anywhere but a temporary folder and says why, and the fixture that substitutes
  the project directory asserts the substitution actually took. Setting a variable is not the same
  as the redirection working.

### Known

- A FRESH install still takes `main`, because the installer lives in the method's repository and
  has not moved with this. Until it does, a new install can be newer than the release this button
  offers. Named here rather than left to be discovered.

## [v0.1.11] — 2026-08-21 · the field-fix round

Two intakes in one evening of real use, twenty-two items, none of them found by a test. The app
now delivers what the Arbiter clicks, survives being quit mid-turn, and reads as one column
instead of four boxes fighting for height.

### Fixed

- **A click in the app could sit unread for seven minutes.** Signals reached the model only when it
  happened to ask for them, and asking EMPTIED the queue — read and not acted on meant gone.
  Delivery is peek + ack: every turn carries the open queue, each answered signal records what
  became of it (`applied` / `refused` / `superseded`) in `.tcc/signals.jsonl`, and a click made
  while nobody is talking now starts its own turn rather than waiting for something unrelated to be
  said. The channel row shows "waiting…" with a counter; a second click on the same target state
  refreshes that instead of queueing a duplicate.
- **Quitting while the model was working aborted the app.** Answering "save" left the window hanging
  on a turn that had three minutes to finish, and the teardown then destroyed Qt around a running
  worker — a guaranteed `qFatal`, not bad luck. An exit that cannot tidy up now leaves without
  tidying up: better an unswept process than a crash report handed to somebody whose work was
  already saved.
- **Arriving text decided where the reader was looking.** The transcript no longer jumps while
  history is being read; a "↓ New below · N" row appears instead, and clicking it goes to where the
  new messages start.
- A request typed before the session started went nowhere and the first message vanished with it.
- A command did not take effect until the Arbiter happened to write something else.
- The left column now scrolls as one canvas — the DSP section used to be squeezed into whatever
  height was left and scrolled inside itself.
- The round picker was clipped by a banner that never fit; the banner is gone for the live session
  too, and the field's width is measured from the style rather than guessed.
- The composer grows when multi-line text is pasted into it.
- The parameter table listed disabled channels, and `Channels` / `Virtual channels` were left in
  English.
- The Arbiter's colour read as an alarm; the open questions were drawn as muted grey and could not
  be copied. Both now say what they are.
- A copied message keeps its table.
- Automatic flaws appeared only after a restart; the tree came back clipped after a reload
  (a regression from the scroll fix, kept as a test).

### Added

- The curve window lists capture rounds and filters by them, so a set visible in the capture panel
  is selectable on the plot. Picking ONE of two identically named captures is still not possible —
  that is the next step, and it stays inside TCC.
- Every number that means a version now says which axis it belongs to — series/config, or pass.

## [v0.1.10] — 2026-08-19 · up to date is the answer, when it is

### Fixed

- **A row on the newest release still explained why its button was off** — "the method 3.0.8 — a
  submodule of a checkout — update it with git" — which answers "why can I not update" at a moment
  when nothing needs updating. Up to date now wins over every caveat; the caveat comes back the
  moment there IS something the app may not install itself.
- The beta-report form says out loud that a path carries your computer's user name, since the
  repository is public.

## [v0.1.9] — 2026-08-19 · what the update buttons must not touch

### Fixed

- **"Update the method" offered to move a git SUBMODULE.** A submodule is detached and clean —
  exactly what an installed release looks like — so all three existing guards passed it, and the
  button would have checked a release tag out inside somebody's working repository and left the
  parent's pin modified. Found by the question "what happens if I press this on my own machine?",
  which was a better test than the three that were written. It now refuses and names the
  repository the submodule belongs to.
- **The diagnostics gear stood a head above the reload button beside it.** A larger font grows a
  QPushButton, so the glyph and the box moved together; the box is now pinned to the neighbour's
  size in code, on every theme and zoom change, and only the glyph is larger.

### Changed

- **A newer build of the same version says WHEN**: "a newer build is out, from 2026-08-19" instead
  of a commit hash. One anonymous API call, made only when there is something newer — an up-to-date
  machine asks nothing.

## [v0.1.8] — 2026-08-19 · no hashes in a sentence meant for a person

### Fixed

- **`TCC 0.1.7 · 0ef59ea — up to date`** put a commit hash in front of somebody who has no use for
  one (user: "незрозумілі цифри та букви"). The hash exists to tell two builds of the same version
  apart, which is a bug-report job — and it is already in the installation block below. The row now
  carries version numbers only, and when the two numbers are the same it says *a newer build of the
  same version is out* in words rather than showing the hashes that differ.

## [v0.1.7] — 2026-08-19 · in the reader's language, and legible

### Fixed

- **The update rows explained themselves in English inside a Ukrainian window.** `core/updates.py`
  is Qt-free and language-free, and it was composing sentences — so "running from a source
  checkout" arrived untranslated. It now returns a reason KEY and its data (a branch name, git's
  own words); the panel writes the sentence.
- **A disabled default button kept its accent ring** — "Update TCC" sat greyed with a live-looking
  orange outline over a row that said there was nothing to update. Qt holds both states at once and
  the accent won by coming later in the sheet.
- **A source checkout reported `TCC 0.0.1`** in its title bar from a tree at 0.1.6: the metadata in
  the virtualenv is whatever was installed once, long ago. For a checkout the version now comes
  from the checkout's own `pyproject.toml`; an installed build still reports its metadata, which
  there IS the build.

### Changed

- **The title bar says when something newer exists** — asked once in the background at startup, and
  silent both when offline and when up to date. The versions are already there; this is the line a
  person reads without being asked to.
- **The diagnostics gear is twice the size** of its neighbours. It is the button you hunt for when
  something is wrong.

## [v0.1.6] — 2026-08-19 · the update row compares like with like

### Fixed

- **"TCC 0.1.4 — a newer one is out: 64c72c43eccd"** put a version number on one side and a commit
  hash on the other, which is two different kinds of thing in one sentence (user's screenshot).
  Both sides now name both: `0.1.4 · 489b1be` against `0.1.5 · 64c72c4`. The remote version is read
  from `pyproject.toml` **at that commit**, not from the branch, so the number and the hash beside
  it describe the same build. When it cannot be read the commit alone still says it.

### Changed

- **"Report a problem" moved to the dialog's bottom row**, visible from any tab, and composes the
  report on the spot when the Installation tab was never opened.
- **The diagnostics button is a gear in the app's accent orange**, not `⚕` — it is the button
  somebody goes looking for when something is wrong.

### Verified, not assumed

- `uv tool install --upgrade` on a git URL **does** pick up new commits when the version number has
  not changed — measured here by pushing a commit without a bump and watching the upgrade go
  `0.1.5 (7900359) → 0.1.5 (64c72c4)`. So the installer's line is right as it stands, and the
  update row is correct to compare commits rather than versions.

## [v0.1.5] — 2026-08-19 · one inbox for the beta

### Added

- **"Report a problem", beside Copy in the Installation tab.** It opens the repository's beta-report
  form with the installation block already in its field — versions, where each piece came from,
  which tools answer. That is the half of a bug report nobody can assemble by hand, and the half
  that decides whether the report can be answered at all. The log is not sent this way (four
  hundred lines do not fit in a URL): its tab has a Copy button and the form has a field waiting.
- **A beta-report issue form** in both repositories, with a config that points each kind of problem
  at the right one — the window here, the method there.

### Fixed

- **The feedback modal could swallow a report in silence.** Its default destination was the Google
  Form, whose URL has been empty for some time: pressing Send copied the text to the clipboard,
  opened nothing, and closed the dialog as though it had been sent. With no form configured there
  is now one destination and no question — GitHub.

## [v0.1.4] — 2026-08-19 · the update waits for the app to close

### Fixed

- **"Update TCC" left the install unable to start.** The button opened a terminal and told the
  person to close TCC first; the command ran immediately anyway. `uv` replaced the package, then
  failed to clear the old `Scripts` directory — Windows will not delete a running executable —
  and ended in `Access is denied (os error 5)` after reporting the new version as installed. What
  was left did not start (user, Windows 11). The window now WAITS for TCC's own process to
  disappear (`Wait-Process` on Windows, `kill -0` elsewhere) and runs `uv` after it, so the swap
  happens on a machine where nothing holds the files. Recovery from the half-swapped state is
  `uv tool uninstall autosound-tcc` followed by a plain install.
- **"Re-check" now re-asks about updates too**, and does so even while the slower tool probes are
  still running — the rows go back to "checking" and their buttons off, rather than a stale offer
  standing over an open question. After a successful method update the row keeps what it just
  said, because that sentence is the receipt for the press.

## [v0.1.3] — 2026-08-19 · the method's version, on the machines that have one

### Fixed

- **The skill's version was missing everywhere it was promised** — the title bar said `(TCC 0.1.2)`
  with nothing beside it, the Installation tab said `The method ? — not a git checkout`, and the
  update row could not offer anything (user's screenshot, Windows 11). On an INSTALLED machine the
  skill is reached through a link the installer made — a symlink on macOS, a junction on Windows —
  and the manifest was looked for two levels up from the link, which is `~/.claude`: no manifest,
  no git. A developer's checkout is a real path, so it worked here and hid the bug on every machine
  that matters. `vendor_loader.skill_repo_root()` now follows the link and then looks for the
  marker instead of counting levels, and both readers go through it.

## [v0.1.2] — 2026-08-19 · updating from inside the window

### Added

- **"Update TCC" and "Update the method", in the Installation tab** (`core/updates.py`), with the
  answer to "is there a newer one" beside each. The two halves install differently, so they update
  differently. The method is a shallow checkout parked on a release tag: TCC fetches the newest
  `v3.*` and checks it out itself, the way the installer does, in about a second — and refuses on
  any checkout that is on a branch or has uncommitted changes, because that is somebody's own work,
  not an installed release. TCC's own update is handed to a terminal the person can watch: it
  cannot replace the files of the process doing the asking — on Windows the running `.exe` and its
  loaded DLLs are locked and `uv` would fail halfway — so the window says the one thing that
  matters, close TCC first. TCC is compared by **commit**, not version: it installs from the
  default branch, so a build three days of fixes behind still calls itself 0.1.1.
- "Could not ask GitHub" is a state of its own, and never reads as "up to date".

### Fixed

- **Buttons nobody had given a class to came out grey-on-grey in the dark theme** and read as
  disabled — the omp catalogue dialog's Ok/Cancel/"Configure omp…" (a QDialogButtonBox, so the
  message-box rule never reached it) and the `models…` button in the model strip (user's
  screenshot). The platform draws a light button while this sheet has already told its children to
  use light text. There is now a base rule for the type, so the next unclassed button is right by
  default instead of by being noticed.

## [v0.1.1] — 2026-08-19 · what the first Windows tester found

A day of the beta being used on a machine we cannot see. Every item here is something that made
the app harder to report on, or a claim of ours that turned out to be wrong.

### Fixed

- **A terminal window jumped in front of the app at every AI session** (Windows). It is the Agent
  SDK's own `claude` process: it is started through `anyio.open_process` with no creation flags, so
  Windows gives a console program started by a windowed app a console — piping its input and output
  does not prevent that, only `CREATE_NO_WINDOW` does. TCC does not own that call, so the default is
  moved underneath it once at startup (`core/child.py`). Two more children had been missed: the omp
  session, which is driven through its own stdin, and the project panel's `git`. `subprocess` itself
  is deliberately untouched — the terminal launcher opens a window because somebody asked for one.
- **The REW indicator now says which REW has an API.** The one thing on screen at the moment it
  fails: the API is in REW's beta builds only, and the release version (V5.31.3) has no API tab at
  all — which is what a web search hands you.

### Added

- **Both versions in the title bar** — `(TCC 0.1.1 · skill 3.0.7)`, from the same reader the
  Installation tab uses. The title bar is in every screenshot anybody sends.
- **A Logs tab in the repair window, with a copy button.** The end of the log file and the path it
  came from, re-read every time the tab is opened, and the path travels with the copied text — a log
  with no filename is one nobody can ask about again.

## [v0.1.0] — 2026-08-19 · the beta the first outside tester gets

Forty-five commits since v0.0.4, and most of them are one line of work: **the curve window stopped
being a viewer and became the place a change is decided before it is typed into the DSP.** Beside
that, the app installs and runs from scratch on a clean Mac and on Windows 11.

Still a beta, and the README says so: what it has not had is a full tune driven end to end from
the window. The method in a terminal is the proven path.

### Added

- **The predicted sum of N drivers** (`core/curve_sum.py`). The complex sum of every plotted
  measurement, with each driver's proposed delay, gain, polarity and all-pass applied — so a guess
  costs nothing and only the accepted one is typed in and re-swept. It carries its own precondition
  everywhere it is shown: all inputs must be sweeps from one DSP config version (`_N`), a mixed set
  is labelled as a sum of two different cars rather than drawn quietly, and the one assumption no
  measurement can settle — that the operator set a shared time offset that day — is printed with
  every result.
- **An all-pass per driver, APF1 and APF2** (`core/allpass.py`, SCR-050). Dialled on the driver the
  radio has chosen and applied to the measured trace: the phase rotates around `f0`, the level does
  not move, and the predicted sum answers while the number is being typed. The filter comes from
  the skill's own `dsp_math` through `vendor_loader` — never a second copy here, because two
  implementations of one filter is how a front-end and a method start disagreeing about what a
  proposal means.
- **The delay bank carries the all-pass beside the delay.** A filter dialled on one driver comes
  back with it wherever it is next plotted, is counted once per driver on the button, and leaves
  in the same sentence — with its own caveat: simulated on the sweeps in hand, never verified by a
  summation sweep.
- **As many curves as the tuner names, with the glossary's own groups** (`core/curve_groups.py`):
  the woofers, a whole side, sub+woofers. One visible selection as a chip row — the Advisor's rule,
  after two ways of choosing had come to disagree — with groups and `_N` as a fill shortcut.
- **A strip under the impulse and the phase** carrying the sum, with each driver drawn thin beneath
  it and a draggable boundary that is remembered.
- **A way to omp's own setup from the model screen**, opened in the user's terminal, with the
  catalogue re-read when they come back.

### Changed

- **Markers are a constant pair**, whatever is plotted, and read as a table: each marker's position
  and what every trace is doing there, then the deltas — with the row in the marker's colour and the
  column in the trace's.
- **Delays are proposed as differences.** A set dragged onto a common arrival used to be sent as
  +10.690 / +10.670 / +10.000; only the differences were ever measured, so the set is normalised on
  the way out and names the driver it is stated from.
- **Every route is prefixed in every picker** — SDK, AGY, CODEX, OMP — including the opening screen,
  which used to print a bare name for anything that was not the SDK.
- **A route whose CLI is missing is greyed and says what it needs**, instead of being absent: an
  option that is not in the list reads as one that does not exist.

### Fixed

- **Two pyqtgraph segfaults**, both measured rather than guessed: one at construction (an empty
  menu) and one at teardown (0 crashes in 40 runs against 4 in 40).
- **A frequency axis that ran to 10^308 Hz**, from two causes — `updateLogMode` ending in a bare
  `enableAutoRange`, and `setXLink` being two-way and aligning by screen geometry.
- **The opening screen offered the generator's list as the critic**, so the reviewer this method is
  built around — a model from a different vendor — could not be chosen on the screen that asks for
  it. It also now warms the CLI catalogue that list is built from, which on a fresh machine is
  empty until something asks.

## [v0.0.4] and earlier

Not tracked here. The window itself, the DSP tree, the plan and measurement panels, the AI dialog,
the MCP server and the two adapters were built before this file existed; `git log` is the record.
