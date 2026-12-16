# DevTeam mission-control dashboard

Location: `C:\Users\Admin\Documents\Default Project\battlestar-dashboard\` — deliberately outside
the repo (the working tree belongs to [Git]; a stray file becomes someone's commit). Stdlib only.

| File | Role |
|---|---|
| `core.py` | reads the repo into one state dict: `meta`, `agents`, `events`, `tasks`, `gates`, `mission` |
| `template.html` | the page: inline CSS/JS, `const DATA = /*__DATA__*/`, `const LIVE = /*__LIVE__*/` |
| `build.py` | static render → `team-dashboard.html` + `data.json` |
| `server.py` | live render on `http://127.0.0.1:7717/` (`/`, `/api/state`, `/api/health`), 3 s TTL |
| `autostart.ps1`, `register-autostart.ps1` | login start via HKCU Run `BattleStar-Dashboard` |
| `start/stop-dashboard.cmd`, `enable/disable-autostart.cmd` | operator controls |

`python build.py` for the static file (no pyyaml on this box — `core.py` carries a ~30-line
indentation parser for the agent YAML subset); `python server.py` or `start-dashboard.cmd` for the
live board. Generic mechanics — replay, palette, port traps, autostart — are in the
`local-ops-dashboard` skill; this file is the data model.

## Data sources

| What | Where | Notes |
|---|---|---|
| Agent souls | `config/agents/*.yaml` | `soul:` (name, tag, backend, mission, principles, forbidden, tone, language) + `rules:` (trigger, sla, output.artifacts) |
| Events | `projects/{slug}/log/hub/{date}_group.log` | the only feed that carries intent; see parsing pitfalls |
| Artefacts | per-role project dir (`03-dev`, `04-cr`, `05-qa`, …) | mtime + size; role→dir is NOT numeric (07-dev→03-dev, 11-git→07-git) |
| Delivery git | `C:\Users\Admin\work\mylrmp2` | branch, short HEAD, `status --porcelain` count, `rev-list --count origin/irfan_dev..HEAD` |
| Hub | `GET {hub.url}/api/health` | ok/version/uptimeSec; `/api/devices` 401 without a node token |
| Queue | `projects/{slug}/log/hub/pending-*.json` | one file per failed push; growth rate is the backlog |
| Running roles | PowerShell `Get-CimInstance Win32_Process` | filter `^(hermes\|opencode\|node)\.exe$` AND a cmdline pattern; exclude `powershell.exe` or the query self-matches and reports phantom work |

## Log parsing pitfalls

- `ISO8601 [Tag] text`; continuation lines carry no timestamp and belong to the previous event.
- Lines are **not** chronological — sort by timestamp before deriving "latest".
- Tags alternate between display tags (`Leader`, `Dev`, `CR`) and role ids (`01-leader`, `07-dev`): normalise both to the role id or half the events vanish.
- Each turn is written twice — the detailed report and a truncated `"[Tag]" task done - …` narrator line. Mark `kind=done`, strip the prefix, and collapse a duplicate when the normalised text prefix (≈48 chars) matches the same role within ~4 minutes.
- `hub_push: failed …` is one line per event and floods the feed: `kind=hub`, behind a toggle, excluded from per-agent activity.
- Files are UTF-8 written and read back as cp437: repair `ΓÇö`→`—`, `┬º`→`§`, `ΓåÆ`→`→`, `┬╖`→`·`, `ΓëÑ`→`≥`, `├ù`→`×` before display.
- The log lags the tree: a commit can exist with no log line. Compare `git log -1 --format=%cI\x1f%h\x1f%s` with the newest event and surface the commit as an observed event instead of pretending the old HEAD is current.

## Status model: facts vs judgement

Derived per build: events, `lastTs`, artefact count/list, sparkline buckets, git state, queue,
process count.

Hand-maintained in `core.py` (`OVERLAY`, `task_meta`, `stages`, `handoffs`, `gates`) and stamped
with `OVERLAY_TS`. Any role whose `lastTs > OVERLAY_TS` is rewritten to `active` with
`moved after snapshot HH:MM` and the newest event as its assignment — a curated label must never
outlive the evidence. When you refresh the overlay, move `OVERLAY_TS` to the log tail you actually
read, or every role you just curated will immediately flag as stale.

Status semantics that read correctly to this user: **active** = holds the baton, **waiting** =
someone else owes them, **blocked** = holds the baton but cannot proceed (name the missing
capability), **idle** = work complete and nothing owed, **standby** = never launched this mission.

## Mission model

- `task_meta` is a whitelist: a new `00-brief/TC-*.md` is ignored until its id is added (title,
owner and due parse from the file). Check `ls 00-brief/` before trusting the task tab.
- `stages` / `handoffs` / `gates` are hand-written per round. When the open round changes (new
card, new phase), re-cut them from the milestone events — otherwise the chain keeps narrating
the finished mission while the cards show the new one.
- A stage's `ts=None` means "in progress"; `batonAt()` returns the first such stage, so the order
of the stage list decides who is blamed for the current hold-up.
- `progress` = done stages / total stages, computed from the stage list, not from prose.

## UI shape

Baton card (holder, blocker, next move, latest hand-off line) + four KPI tiles; 12 agent cards
(avatar, tag/name/backend, status pill, assignment, why, sparkline, last-seen, artefact count)
opening a profile drawer; mission chain with animated wires; timeline scrubber/player for replay;
tabs for feed / task cards / gates. The timeline is the "see it happening" control — keep it above
the fold, not inside a tab.

## Delivery

Standalone dark palette (explicit colours — the preview frame does not reliably supply theme
vars, and a light fallback renders light-on-white). Files: quote the path, it contains spaces.
`::preview{file="..."}` plus a `MEDIA:` link; measure the page at 960 px and trim to ≤1200 px tall.

## Verify

`python build.py` prints as-of, event count, hub state, queue and one line per agent — scan for a
status you did not expect (that is how a missed hand-off surfaces). For the live board:
`curl -s http://127.0.0.1:7717/api/health` → 200 and exactly one LISTENING socket on 7717.
