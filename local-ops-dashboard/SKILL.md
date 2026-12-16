---
name: local-ops-dashboard
description: Build and host a live localhost ops dashboard.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [dashboard, localhost, monitoring, replay, autostart]
---

# Local ops dashboards

Class of work: a single-page board over local state (an agent team, a pipeline, a repo, a
service fleet) that shows who is doing what right now, replays how it got there, and can be
served on localhost and started at login.

## When to use

- "Visualise who is handling what / who is blocked / who is thinking" over agent or job state.
- "Make it a localhost version", "make it live / interactive", "auto-start it with Windows".
- Extending a board already built this way (see `battlestar-devteam` for one instance).

## Architecture that works

```
core.py        read the source of truth -> one JSON-serialisable dict (no web code)
template.html  single page, inline CSS/JS, data slot: const DATA = /*__DATA__*/
build.py       inject JSON -> static file (file:// and chat preview)
server.py      stdlib ThreadingHTTPServer: / (live=true) + /api/state, TTL cache
autostart.ps1  login launcher (references/windows-autostart.md)
```

Keep it stdlib-only: the box may have no pyyaml/requests, and a dashboard that needs pip is a
dashboard that breaks after an upgrade. Small hand-rolled parsers are fine for fixed shapes.

## Procedure

1. Enumerate the facts that exist on disk: events/logs, artefacts with mtimes, git state (branch,
   HEAD, dirty, ahead), health endpoints, queue files, running processes. Facts only — no prose.
2. Build `core.py` returning `{meta, agents, events, tasks, gates, mission}`. Timestamps ISO with
   offset; every list sorted; every derived value computed in code, never eyeballed.
3. Render a single page with the whole state embedded. No CDN, no external fonts — it must work
   from `file://` inside the chat preview and from a bare browser.
4. Add `server.py` + `/api/state` for live mode; poll from the page every 3–4 s.
5. Verify with commands, not screenshots alone: `/api/health` 200, exactly one LISTENING socket,
   second start exits cleanly, page contains the live flag.
6. Add login autostart only after the server is proven (see the reference).

## Facts vs judgement (the rule that keeps it honest)

- Facts are re-read on every build; status/blame is a curated overlay written by a human/model.
- Stamp the overlay with the log position it was written against (`OVERLAY_TS`) and, for any
  entity that moved after it, override the label with something like `active / moved after
  snapshot <time>` and the newest event text. A stale "standby" on a role that just delivered is
  worse than an admitted unknown.
- Derive the baton cursor from timestamps (first stage whose timestamp is in the future), never
  from prose in the log.
- Surface the as-of time and a snapshot-vs-live badge in the UI.

## Live updates without flicker

- Poll `/api/state` and re-render only when a STABLE content hash changes: sha1 over
  `{asOf, event count, per-agent lastTs/status/artefact count, queue, git head/dirty}`.
  Comparing a `generated` timestamp re-renders every poll and the page visibly churns.
- Cache the rebuild (TTL 2–3 s) and cache slow probes (process scans, `git`) for ~15 s.
- Keep a `?v`-free, no-store fetch; the server sends `Cache-Control: no-store`.

## Replay

- `baton at T` = first stage whose timestamp > T; `done` = timestamp ≤ T. That replays the
  hand-off without inventing history.
- Disable entrance animations while scrubbing/playing — `body.replay .ac { animation: none
  !important }`. Entrance animations with `animation-fill-mode: both` restart on every re-render
  and leave the cards at opacity 0 for the whole replay.
- Throttle replay repaints to ~7 fps and accumulate elapsed time between paints; a full re-render
  per animation frame is wasted work.
- Scrub range = first event → as-of; play speed as "mission-minutes per second" (1×, 4×, 16×)
  is easier to reason about than wall-clock multipliers.

## Serving from a windowless process

- Bind `0.0.0.0` when the board should be reachable on the LAN (`DASHBOARD_HOST` env override), and log every URL at start-up: `127.0.0.1`, each non-loopback IPv4, and the tailnet address if present. Derive the LAN IP with a UDP `connect(("8.8.8.8", 80))` (no packet sent) rather than parsing `ipconfig`.
- **Windows Firewall allows inbound per program, bound to the exe path.** Pick the interpreter that already has an inbound allow rule (`Get-NetFirewallRule` + `Get-NetFirewallApplicationFilter`) — a venv `pythonw.exe` with no rule is blocked silently, especially when the Wi-Fi profile is *Public*. Check `Get-NetConnectionProfile` and state the profile in the README.
- Adding a port rule (`New-NetFirewallRule ... -RemoteAddress LocalSubnet`) needs elevation; if it fails with *Access is denied*, hand the user the exact command instead of pretending LAN access works.
- `Shell.Run` from `wscript` **cannot start a WindowsApps execution alias** (a Store-installed `pwsh.exe`): it returns error 70 "Permission denied" and the launcher dies silently, so autostart works when you test it from a console and fails at logon. Point the VBS at real binaries only (`%ProgramFiles%\PowerShell\7\pwsh.exe`, then `System32\WindowsPowerShell\v1.0\powershell.exe`) and log `Run` errors to the launcher log.
- `ThreadingHTTPServer` defaults to `allow_reuse_address = 1`; on Windows SO_REUSEADDR lets a
  SECOND process bind the same port silently, splitting requests between old and new code. Set
  `allow_reuse_address = False` and make the launcher check the port first.
- `pythonw` has no stdout: `print()` raises `AttributeError` and kills the process immediately
  after its first log line. Guard with `if sys.stdout is not None`, or redirect stdout/stderr.
- Log to files (`server.log`, `server.err.log`) — a hidden process has no console to show a
  traceback, so the failure mode is silence.
- Subprocess probes from a windowless server need `creationflags=CREATE_NO_WINDOW` or a console
  window flashes every probe interval.

## Static service-inventory page ("what is listening, and where do I click")

A sibling of the board, not a replacement: `scan.py` snapshots every `LISTENING` TCP socket into
`services.json` and injects it into `template.html` -> `index.html`. No server, no API, opens from
`file://`; the page re-probes its own up/down dots in the browser.

- Inventory pass: `netstat -ano -p tcp` -> port -> {binds, pids}; one PowerShell
  `Get-CimInstance Win32_Process -Filter "ProcessId=n or ..."` for name + command line; then one
  raw-socket `GET /` per port for status line, `Server`, `<title>`.
- `http: true` must mean **a parsed status line**, not "the socket answered". MySQL's handshake
  banner and WSD's binary probe connect fine and return garbage; treating them as HTTP makes the
  page fetch them and paint false red dots.
- Live dots: `fetch(url, {mode:'no-cors'})` works from `file://` -> `http://127.0.0.1` and resolves
  for any answer including 502 (reachable) while a refused connection rejects (down). Only probe
  endpoints with a real HTTP status; everything else is labelled "tcp" with the scan-time status.
- Curated `REGISTRY` keyed by port carries name/desc/`cat`/`lan`/`via`/`scheme`/`note`. An unknown
  port must not disappear: label it from process + command line (`derive()`, e.g. `hermes_cli.main`
  -> "Hermes gateway · internal", `http.server` -> "ad-hoc http.server") and put it in a compact
  table so RPC/ephemeral sockets do not clutter the cards.
- A curated dead entry keeps its card (that is why you opened the page); an uncurated non-HTTP one
  goes in the table. Never demote a curated app to the table because it happens to be down.
- Host picker (loopback / LAN / tailnet) rewrites links: LAN-bound -> `<lan-ip>:port`; loopback-only
  with a proxy port in `via` -> `<lan-ip>:<proxy>` + "via proxy" chip; otherwise plain text +
  "loopback only". Probe always against `127.0.0.1` so switching hosts never fakes a red dot.
- `scheme != http` (mysql, rpc, pac) must be a non-clickable card: a `mysql://` href and the
  `no answer at scan` note both read as failures.
- System table: `table-layout:fixed` + per-column widths + `nowrap`/ellipsis, or long
  `dynamic RPC` / cmdline cells wrap into three-line rows and the board looks broken.
- Ephemeral sockets (agent/chrome child ports) change every scan — expected churn, not a bug; say
  so in the README so a differing port list between two scans is not read as instability.

## Exposure hygiene (do this before saying "reachable")

- **A dashboard that shows agent sessions, tool output or file paths is loopback-only. Never publish
  it through the LAN proxy** — not even to make a phone link work. Check the proxy `ROUTES` for a
  route that points at the agent dashboard port and remove it; a stale upstream port (502) is not
  protection, the next person repointing it publishes the board.
- After any proxy/route change, prove it from the outside: `curl` the loopback, LAN and tailnet
  address of both the public port and the origin. Loopback answers 200 while LAN/tailnet answer
  `000` (refused) is the only acceptable result for an agent surface. Also check
  `netsh interface portproxy show all` and `tailscale serve/funnel status` for a second relay.
- A nav/inventory page may legitimately bind `0.0.0.0`, but then keep it a *static* page + a
  port-availability endpoint: no reverse proxying, no credentials. Say what it reveals (ports,
  paths, PIDs, a localhost port oracle) so the owner can judge it.
- Removing a proxy route is not enough: the `REGISTRY` `via=<port>` hint and the description keep
  advertising the dead route. `grep -c <old-port> index.html` must be 0, not just "not listening".
- Give the probe a longer timeout than the app's worst response (a board that rebuilds its state
  per request answers in ~1.2 s and a 2.5 s probe paints it red at random).

## Presentation rules

- **Standalone page ⇒ own palette.** Do not build on host CSS variables with light fallbacks: in
  the desktop preview frame they may not be injected at all, and the result is light text on a
  white page. Set explicit background, text, muted, border and accent colours; the preview frame
  supplies the font and page margins only.
- Dark board, one accent hue per entity, status expressed as colour + label + dot (never colour
  alone), numeric columns tabular.
- The inline preview frame caps at ~1200 px tall: measure section heights and trim card/panel
  sizes until `document.documentElement.scrollHeight ≤ 1200` at 960 px wide; put long feeds in an
  internally scrolling panel.
- Density beats whitespace: 12–16 px text, 8 px gaps, but keep one clear hierarchy (entity tag →
  assignment → why → telemetry).
- Verify at 960 px and 700 px, and exercise the drawer, filters, tabs and replay before delivery.

## Pitfalls

- `write_file` refuses to overwrite a file this session has not fully read; either `patch` it or
  move it aside (`mv x.legacy`) and write the new version — do not fight the guard.
- Two listeners on one port after restarts are usually stale instances, not a code bug: kill by
  matching the script name, then start once and confirm a single socket.
- Derived status drifts within minutes on an active system: rebuild before answering "what is
  happening now", and trust the newest events over the last build's labels.

## Re-curating the judgement layer

- Rebuild the curated overlay from the log tail **after** `OVERLAY_TS`: read every non-`hub_push` line since that timestamp, then read the artefacts the lines name (QA report, CR review file, task card) — the log gives the shape, the artefact gives the numbers you should quote.
- Bump `OVERLAY_TS` past the last event and assert afterwards that **no agent carries `moved after snapshot`**; if one does, the overlay is still stale.
- Task cards: several files can share one `TC-nnn` prefix (card + closure-verification + amendments). Dedupe by id or the list shows the same card twice.
- Keep the mission chain on the live card, not the famous one: when the team moves from code rounds to translations, the chain's stages, the baton and the progress all belong to the new card.
- Re-check derived facts while you are there: PR state (a fast-forwarded branch can leave the PR `MERGED`/superseded), the tracking branch head, and the queue count in the hub gate.

## Identity that survives a rename

- A board that hardcodes its team name, hub group or node id lies the day the profile is renamed. Read them: `config/hub.yaml` (`display_name`, `group_id`, `node.identity`) and the live profile directory (`%LOCALAPPDATA%/hermes/profiles`, env override `HERMES_PROFILE`). Only the repo path stays a constant.
- Keep the renamed-away value out of the *judgement* strings too: an overlay note that says "0 commits" is stale the moment work starts. Put numbers on the derived card, keep prose about intent in the overlay.
- After a role/agent renumbering, regenerating from `config/agents/*.yaml` is enough — but the per-project output dirs (`03-dev`, `05-qa`, …) keep the old numbers, so keep an explicit id→dir map and never assume id and directory agree.

## Live-task progress ("how far is the actual task?")

- Model the live card as steps with a state each (`done / review / designed / blocked / queued`) and one **evidence path per step**, re-read on every build. A step whose file is gone must print `not on disk`, never keep the label.
- Publish the weighting rule next to the bar (`built = 1 · designed or awaiting owner = ½ · blocked = 0`) and the unweighted counts beside it (`0/7 built · 2 awaiting owner · 2 blocked`). A weighted percentage with no stated rule reads as invention.
- The drawer is the proof surface: stamp the snapshot the states were written against, plus branch, commits ahead of the delivery branch, untracked count and artefact mtimes. That is what lets the owner check the bar instead of trusting it.
- Point the mission chain at the live round and push the previous round into the round strip; otherwise a finished round keeps showing 100% while a new task sits at 0 and the board reads as "done".

## Rounds and stage honesty

- A team that repeats the same prompt re-runs the same pipeline, so a single linear chain keeps resetting to "1 of 6" and reads as if the project went backwards. Model **rounds**: keep the chain as the current pass and render a strip of past rounds (done / open / current), each clickable to drop the timeline into replay at its start.
- Never paint a not-yet-started stage as `active`. Derive the class from the owning agent's real status: `queued` (outlined, "next") unless that role has actually spoken recently, `active` only when it has. The small label must agree with the colour.
- Show both progress numbers — `1/6 stages` for the current pass and `4/8 cards closed` for the project — otherwise a new round looks like a regression.

## Demo mode

- A presenter toggle, not a second renderer: reuse the replay engine. Start at `T0` with a fast speed (16x), and on reaching `T1` hold the last frame for ~1.5 s before handing over to the next project, then loop.
- Give the user an escape hatch: dragging the slider, jumping to live, clicking a round pill or picking a project must stop the demo, otherwise the board fights them for control.
- Keep the flag in the URL (`?demo=1`) so a demo link is shareable, and on the static build make the hand-over a navigation between per-project files.
- Anchor rounds to the delivered pass, not the replay: repeated prompts will otherwise reset progress, and the demo will replay the churn as if it were the mission.

## Multiple projects

- Discover, don't hardcode: scan `projects/*` (any dir with a brief or log dir) plus extra roots from a `projects.json` and a `DASHBOARD_PROJECT_ROOTS` env var; key everything by slug and cache **per project** in the server.
- Keep the hand-curated model for the one project you really know, and add a generic builder that derives the same JSON shape from that project's own log (status from last hand-off + age, tasks from `00-brief/*.md`, gates from the last CR/QA/Git word, chain from which roles spoke). A second project must render with zero extra work.
- Derive agent freshness from the **wall clock**, not the log tail — otherwise a project whose log stopped hours ago shows everyone as `active` because each event is "newest".
- Mark a stage with no hand-off that sits behind a completed one as `skipped` (dashed), and make the baton search ignore skipped stages; a linear pipeline against a project that jumped Brief→Spec→Git otherwise reports Design as "next".
- Precedence for the selected project: `?p=<slug>` query > `localStorage` > default. Replace the URL on switch so links are shareable, and drive the switch through a real `<select>` change event so it is testable.
- Static fallback: emit one HTML per project (`team-dashboard.<slug>.html`); without a server the switcher navigates between files instead of fetching.

## Text encoding (mojibake)

- `σ£¿` instead of `在` means **UTF-8 bytes decoded as CP437** (the OEM console code page). Diagnose with `xxd`: if the file holds `cf 83 c2 a3` for one character, the damage is already on disk, not in your reader.
- Cause is almost always a launcher: PowerShell 5.1 captures a native child's stdout with `[Console]::OutputEncoding` (437 when a console is attached), then writes the mangled string as UTF-8.
- Fix the **writer**: set `[Console]::OutputEncoding` and `$OutputEncoding` to a BOM-less UTF-8 encoding before the first native call, *and* run a repair pass at the single choke point that writes the log — console CP can be inherited from the parent, so the encoding assignment alone is not a guarantee.
- Repair is lossless (`encode('cp437').decode('utf-8')`) but must run **per contiguous CP437 run**: one correctly decoded character in the same line (an em dash) makes a whole-string round-trip fail. Strip `U+FFFD` — it marks a character truncated mid-sequence by a fixed-width log cut.
- Prove it with a round-trip unit test in both hosts: `GetEncoding(437).GetString(UTF8.GetBytes($orig))` → repair → assert equality, plus an ASCII string that must pass through untouched.

## Autostart

See `references/windows-autostart.md` for the login-launcher recipe, the PowerShell quoting and
encoding traps, and the verification that proves a silent start actually worked.

Chain it through `wscript.exe` so no console can ever appear: HKCU Run → `wscript.exe //B //Nologo
launcher.vbs` → `pwsh -WindowStyle Hidden -File autostart.ps1` → `pythonw server.py`. `wscript` is
a GUI-subsystem host and `//B` suppresses error dialogs, so log every branch to files; a silent
failure with no log entry is otherwise indistinguishable from a launch that never happened.
