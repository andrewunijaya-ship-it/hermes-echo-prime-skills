---
name: battlestar-devteam
description: 'Act as a BattleStar DevTeam hermes role on this device.'
version: 1.0.0
author: battlestar-devteam bot builder
license: MIT
metadata:
  hermes:
    tags: [battlestar, devteam, multi-agent, role-runner, dual-write]
---

# BattleStar DevTeam (local hermes bot)

## When to Use

- User asks the agent to act as a team role ([Leader], [Spec], [CR], [QA], [Trans-*], [Monitor]).
- User asks to issue task cards, draft specs, run reviews/QA, or dual-write a deliverable for a BattleStar project.
- User asks to commit BattleStar role output as [Git] on this device.
- Working in a battlestar-devteam clone (`C:\Users\Admin\battlestar-devteam`).

Repo: `C:\Users\Admin\battlestar-devteam` (clone of github.com/andrewngg/battlestar-devteam; the live working copy — has `.launch/`, `scripts/launch-role.ps1`, `projects/mylrmp`). A second clone exists at `C:\Users\Admin\work\battlestar-devteam`; because both are on this box, `pwd` + `ls scripts` before running a runner script instead of trusting a path from a note.
12-role delivery team; this device's Hermes bot runs the 8 hermes-backend roles. Node identity is recorded in `.install-stamp` and `config/hub.yaml` — they have disagreed (`win11-admin-hermes` vs `workforce-win11`), so quote whichever the live file holds and don't assume. Hub delivery: the hub service itself may well be up (`GET {hub.url}/api/health` returns ok/version/uptimeSec), but the message route `POST /groups/{group_id}/messages` returns 404, so every hand-off queues as `projects/{slug}/log/hub/pending-*.json` — that is the designed offline path, never a blocker. `GET /api/devices` is 401 without a node token, so never claim live per-agent registry data from the hub.

## Roles available to this bot (config/bot.yaml)

| Role | Tag | Writes only to |
|------|-----|----------------|
| 01-leader | [Leader] | projects/{slug}/00-brief/ |
| 02-spec | [Spec] | projects/{slug}/01-spec/ |
| 03-trans-ms | [Trans-MS] | projects/{slug}/08-trans-ms/ (files in Malay; hand-off notes in English) |
| 04-trans-en | [Trans-EN] | projects/{slug}/09-trans-en/ |
| 05-trans-zh | [Trans-ZH] | projects/{slug}/10-trans-zh/ (files in Chinese) |
| 08-cr | [CR] | projects/{slug}/04-cr/ |
| 09-qa | [QA] | projects/{slug}/05-qa/ |
| 12-monitor | [Monitor] | projects/{slug}/11-monitor/ |

opencode-backend roles (06-design, 07-dev, 10-devops, 11-git) do NOT run on this bot; the runner's `-AsGit` switch can perform commits as [Git] when needed.

## GitHub-facing roles (07-dev, 11-git)

- They authenticate **machine-level**, through gh's credential store, not per-role credentials: `gh auth status` + non-empty `git config --global credential.helper` (written by `gh auth setup-git`) + `git config --global user.name/user.email`. Never put a token in `config/agents/*.yaml`, the launcher, or `projects/` — role YAMLs are assembled into prompt text sent to model backends.
- Split: 07-dev opens the PR (`gh pr create`, English body); 11-git owns branches, merges, tags. team-rules gates a merge on CR approval + recorded QA pass, and forbids force-push to main.
- Role processes are children of the launcher and inherit its PATH snapshot: after installing a CLI mid-session, an already-running shell will not see the new PATH entry — prepend the directory in the launcher environment or call the binary by absolute path.
- Editing `config/agents/*.yaml`: keep the keys `scripts/validate.ps1` asserts (`name`, `tag`, `backend`, `language`, `dual_write`, `cli_log`, `hub_group`, `commit_on_write`, `artifacts`, `escalation`). `.github/workflows/ci.yml` runs the same validate on every push and PR, so a dropped key fails the PR check, not just the local run.

## Remote repos (GitHub / GitLab) and blocked access

- Classify a credential before drawing conclusions about the repo: `GET /api/v4/user` (User: Read), `GET /api/v4/projects/<urlencoded path>` (Project: Read), `GET .../repository/tree` (Repository: Read), then `git ls-remote`. GitLab answers 403 `insufficient_granular_scope` and names the permission it wants — quote that back instead of guessing. An unauthenticated 404 means **private**, never "does not exist".
- Fine-grained GitLab tokens need `Repository: Read` **and** `Code: Download` to clone; test git as well as the API, because a token that passes neither reads as "repo missing" if you only try one.
- Always pass `GIT_TERMINAL_PROMPT=0` (and `-c credential.helper=`) to `git ls-remote`/`clone` against an unknown remote: the credential prompt script has no tty here, so without it the call errors on `/dev/tty` or stalls to the timeout instead of returning the 401/403 that is the answer.
- The token goes into a URL for one command only, never into `.git/config`: clone, then `git remote set-url origin <clean url>` and confirm with `grep -ri glpat .git/config`. A token pasted into chat is a rotation event — say so in the brief and the reply. Committed credentials are the same event from the other direction: a repo shipping a live DSN, database password or FTP login in a config file must be named (file and line, never the value) in the brief, and any sandbox mounts an override instead of inheriting it.
- GitLab git-over-HTTPS accepts `https://oauth2:<token>@gitlab.com/<path>` inside the command; the `PRIVATE-TOKEN` header belongs to the REST API, not to `git`. Fetch into a throwaway namespace so the credential never lands in config and you still get every branch: `git -c credential.helper= fetch "https://oauth2:$TOK@…" '+refs/heads/*:refs/remotes/gl/*'`. With no remote named `gl`, `git checkout -B main gl/main` fails ("starting point 'gl/main' is not a branch") — use `git checkout -B main refs/remotes/gl/main`.
- When a replacement token restores access, re-verify rather than leaving the blocker standing: fetch, `git diff --stat <mirror-head> <upstream-main>`, and when nothing under the source root differs, replace the brief's access section with the upstream SHA and state that the findings hold for production.
- When the real remote is unreadable, seed the workspace from a mirror with the provenance visible: `git clone <mirror> <dir>` → `git remote rename origin github-mirror` → `git remote add origin <real url>` → `git branch -m main analysis/read-only-snapshot`. Record the assumed HEAD and that the tree is the mirror's; never present a mirror clone as the target's `main`.
- Writing back: cut work branches from the **remote trunk** (`git checkout -b <work> refs/remotes/gl/main`), not from the mirror head, and push them in one call with the same one-shot URL: `git push "https://oauth2:$TOK@…" branch_a branch_b`.
- Keep record work and demo/measurement work on **separate branches from the same trunk**, and cut a fresh branch per slice (record, then feature slice A, then C) rather than stacking them — a branch named by slice stays reviewable, a branch that accumulates D then A then C does not. A demo fixture that rides the decision branch can never be reseeded independently, and the push log cannot then show which file belongs to which intent.
- A push is not the delivery: read it back through the API — `repository/branches/<name>` for the head, `repository/files/<urlencoded path>?ref=<branch>` per file — and assert each file is **200 on its own branch and 404 on the other** before reporting the split as done.
- A seeder or fixture you could not execute (no `vendor/`, no `.env` in that clone) is reported as syntax-checked plus data-validated, **never** as working; name the one command the demo machine has to run.
- On a **shared** account a branch must say whose *work* it is, not whose *login*: namespace the team (`devteam/<type>/<task-id>-<slug>`, keeping the repo's own `feat/`·`fix/`·`chore/` segment as the second part), set the commit author to the team (`git -c user.name="SupportOS DevTeam" -c user.email=…`), and write the rule into the repo's `CONTRIBUTING.md` so other contributors do not collide. A branch named after a person is ambiguous the moment two people share the login — offer the namespace before the owner asks for it.
- Renaming or deleting a published branch is three steps plus a read-back: `git branch -m <old> <new>`, push the new name, push `--delete <old>`, then assert `repository/branches/<new>` is 200 and `<old>` is 404. A deleted branch's commits usually still resolve (`repository/commits/<sha>` 200) until the host garbage-collects; report that SHA and archive any fixture it carried outside the repo instead of calling the work lost.

## One-shot runner (preferred)

```powershell
cd C:\Users\Admin\battlestar-devteam
pwsh ./scripts/launch-role.ps1 -Role 07-dev -Project {slug} -Task "{instruction}"   # verified in this clone
pwsh ./scripts/run-hermes-role.ps1 -Role 01-leader -Project {slug} -Task "{instruction}"
pwsh ./scripts/run-hermes-role.ps1 -Role list          # available roles
pwsh ./scripts/run-hermes-role.ps1 -Role 11-git -Project {slug} -Task "commit outputs" -NoAgent -AsGit
```

The runner assembles the role prompt from `config/agents/{role}.yaml` + `config/team-rules.md`, runs ONE `hermes chat -q` process (bounded, exits when the turn finishes), then dual-writes the hand-off deterministically. No services are started. Each run takes a few minutes; use terminal timeout 600.

## Acting as a role in-session (no runner)

1. Read `config/agents/{NN}-{role}.yaml` (your soul + rules) and `config/team-rules.md` (binding).
2. Confirm the project exists: `projects/{slug}/` — if not, `pwsh ./scripts/new-project.ps1 -Slug {slug} -Title "{title}"` (Leader's job).
3. Write deliverables ONLY into your numbered subdir, English content (translators: target-language files, English hand-off notes), following the role's forbidden list. A translation of another role's artifact is written in the translator's own dir, dual-written as that role, and pointed at from the English source — the pair stays discoverable that way.
4. Dual-write when done: `pwsh ./scripts/dual-write.ps1 -Project {slug} -Role {NN-name} -Message "[{Tag}] <verb> <artifact> - <status>"` (message max 3 lines, no greetings; hub failures queue, keep going).
5. End with the status line: `[Tag] <verb> <artifact> - <one-line status>`.

## Diagnostic documents and improvement plans

A different class of input from a flow document: a metrics map, run-outcome table or infographic text layer. Treat its figures as owner data the repo cannot verify, check the arithmetic before repeating totals, and grep the design names it proposes across `main` and every fetched branch — "decided in the drawing, absent from the code and from `DECISIONS.md`" is the finding that matters most. When the ask is "how do we improve it", produce a decision-gated draft, not a backlog. Procedure, ranking rules, plan shape and the multi-language report convention: `references/diagnostic-map-to-improvement-plan.md`.

## Consolidating a multi-part corpus ("translate all and merge into one file")

A project's corpus often arrives as `Final_1..N` plus staged translations. The ask is one document, not a bundle — run the pipeline in the `document-corpus-consolidation` skill (disk-staged per-part translation, scripted assembly, per-part ID offsets, validator) instead of hand-merging.

House rules that are specific to this repo and cost real time when skipped:

- `projects/{slug}/00-brief/source/` is the **frozen** corpus: copy files in byte-identical, never edit an original to make the merge easier. `SHA256SUMS` covers only the frozen files — add derived artifacts to a separate "Derived artifacts" section in `MANIFEST.md` with bytes, sha256 and the editorial decisions; never extend the digest list with them.
- The manifest's **precedence order** outranks convenience: where an older merge is truncated or contradicts a `Final_n`, the `Final_n` wins and the older merge must be named as superseded, not silently reused.
- Claim nothing more faithful than it is. Owner-requested additions to a finished rendering (a new policy section, an emphasised executive row) go in the manifest as **not in the corpus**, and a gap filled by design is marked `RECONSTRUCTED` in the file itself.

The same corpus cites a layer it does not contain (`L1`-`L6`, `A-1`…`A-4.8`, `§2.A`…`§2.G`, `§5A.3`, `I1`…`I18`, "defined earlier"). Establish that as a finding before treating any citation as sourced: inventory the counts, grep the origin directory recorded in `MANIFEST.md`, copy the survivors into `source/base/` with verified digests, and write the `SOURCED`/`PARTIAL`/`MISSING` index — procedure: the `document-corpus-consolidation` skill, file `reference-integrity-audit.md`. Two labels in this corpus are ambiguous by design (`A-3`, `L3`); resolve them by file name, not by label.

## Reviewing a repair proposal

A draft fix from the repair pipeline (or any model) is a hypothesis, not evidence. Run these gates before reading the diff — each costs seconds, and each has failed in practice:

0. **Tree identity** — the checkout in front of you is the one the run read. Two copies of this class of repo can share a name and differ by a thousand files; compare the cited controller's line count and the presence of every file the proposal names, and when copies disagree ask the owner which one is deployed. Gates 1–3 run against the wrong copy convict an innocent patch, which is the costliest mistake in this section.

1. **Files exist** — every path the proposal names is in the pinned checkout. A cited view/template that is not there (CMS pages live in a table, not a file) means the proposal was written against another tree — or that you are holding the other tree.
2. **Context greps** — `grep -c` the exact lines the diff deletes (a rollback call, a catch header). Zero hits means the patch cannot apply and the code it "fixes" is not this code.
3. **Applies** — `git apply --check --3way <patch>`. An unappliable patch is not a fix, and the prepare step must not push a preview branch for one: a branch carrying nothing is theatre reported as `passed`.

Then the symptom test: name what the claimed defect produces and compare it with the report. A duplicate-number counter does not cause a failed submit; an uncaught throw does. A real but orthogonal bug is worth fixing separately, never as "the" fix.

Record the outcome by what happened, not by what it resembles: `patch_refused` (does not apply or lint), `cannot_reproduce`, `evidence_missing`, `no_change_needed`, `verified`. Labelling a refusal as `tests_failed` puts a false cause on the run and corrupts every funnel figure computed from it.

**Split it before shipping it.** A repair that bundles a bug fix with a business-rule change is rejected as "CR" and takes the bug fix down with it. Separate what is invisible on the success path — `\Throwable` instead of `\Exception`, roll back only while the transaction is active, guard before the dereference — and ship that now, from what changes outputs (numbering, ordering, thresholds) and route that through a change request with its own index and migration. A reviewer's terse "CR …" note is usually this judgment, badly typed.

**A wrong verdict propagates until it is corrected.** When the gates clear later, amend the spec, the CR note and every translated report that carried the false finding, and move the superseded patch to `obsolete/` with one line saying why — deleting it destroys the audit trail, leaving it in place invites someone to apply it.

Check the attachments and logs that already exist before asking the reporter for evidence or spending a model call — the discriminating fact is usually in the screenshot nobody opened. Method for inherited diagnoses: `systematic-debugging` → Phase 1 §6.

When the review turns into a fix, it ships as a CR folder (`projects/{slug}/03-dev/CR-<TICKET>/`) holding the patch, a note (why, what it deliberately omits, how to verify, rollback, what it contradicts in the earlier proposal) and any migration. The note carries the `git apply --check` result and the lint result — without those two lines a reviewer cannot tell a real patch from the proposals this gate exists to reject. Mechanics and the reproduction harness: the `systematic-debugging` skill's patch-authoring reference.

## Recording and executing what was decided

- When the owner delegates ("do as you suggest"), record each accepted default as its own numbered entry in the target repo, and have the entry say **why it exists** — that the instruction accepted the recommended defaults. Acting on a recommendation without an entry recreates the defect the plan exists to cure, at larger cost.
- Two lines sharing one decision log collide sooner or later: before writing an entry, read the log's highest number **and** any reserve another line declared, then number above the reserve and say inside the entry why the number jumps — an unexplained gap reads as a mistake. A branch that already consumed a reserved number is an owner decision (merge and renumber, or hold), never something to fix silently.
- Delegation covers recommendations, never facts. Which server, which certificate, which DNS record, which runtime version are observations about the world; keep them listed as open with an owner. Defaulting one puts a decision number on a guess.
- Before writing application code into a branch the owner may merge, confirm the repo's own gate can run on this machine (`vendor/`, a test database, the project's quality command). When it cannot, deliver the spec instead — binary acceptance criteria, file map, refusal wording, test plan — labelled **specified, not implemented**, and name the one command the machine that can run it must execute. Probe order, binary selection, vendor reuse and the exact boot sequence: `references/local-runtime.md`. A seeder or fixture in the same position is reported as syntax-checked plus data-validated, never as working.
- Keep the plan's "where the work lives" table true after every remote action — branch renamed, branch deleted, merge request deliberately held. A stale table is how a reader looks for a branch that no longer exists, or opens a request the owner asked to keep closed.

## Running the target repo on this device

- "Can I run it here?" is a probe, not an opinion: inventory the toolchain, then boot it for real — version, migrate, seed, serve and `curl` one route, one unit file, one feature file — and quote the counts you got. A green run is what turns a spec into code; an unverified "should work" is what keeps a branch waiting.
- Pick binaries by capability, not by what `PATH` resolves to: a build can report a healthy `php -v` and still lack `pdo_mysql`, and `vendor/` may demand a newer minimum than the one installed. Check the module list and the platform requirement first, then call the chosen `php.exe` and `composer.phar` by absolute Windows path — MSYS `/c/...` arguments are not translated for native binaries.
- Reuse `vendor/` when `composer.lock` is byte-identical to a working twin on the box (`sha1sum` both) instead of installing over the network; create the app and test databases the config files name before the first boot.
- Serve the clone on its own port. Whatever already answers on a familiar port is a different tree, and a 200 there proves nothing about the branch under test. Stop it with `powershell -NoProfile -Command "Stop-Process -Id <pid> -Force"` — `taskkill //PID` from git-bash mangles the switch and leaves the port listening.
- State which files ran and that the full gate (`composer quality`) is still owed; a filtered pass is not the suite.
- Sign-in is part of the probe. When the identity provider cannot be used locally, seed the account in **every** database the box serves and prove it with the real `GET /login` → `POST /login` → `302 /dashboard` flow. A password that works in tinker is not a session that works in a browser, and an account in the wrong database is the first thing to rule out — see `references/local-runtime.md` §7.

## Visualising team state (mission-control dashboard)

When the user asks who is doing what, who is blocked, or wants a board of the whole team, do not read the log and summarise in prose — run the board. Folder: `C:\Users\Admin\Documents\Default Project\battlestar-dashboard\` (stdlib only, outside the repo so [Git] never sees it). `core.py` reads the repo into state, `build.py` writes the static `team-dashboard.html` (deliver with `::preview{file=...}` + MEDIA), `server.py` serves the live board on `http://127.0.0.1:7717/` and the page polls `/api/state` every 3 s. It starts at login (HKCU Run `BattleStar-Dashboard`); `start-dashboard.cmd`, `stop-dashboard.cmd`, `enable-autostart.cmd`, `disable-autostart.cmd` sit beside it.

Facts (events, artefacts, git, hub queue, running processes) are re-read every build; status/blame is the `OVERLAY` block in `core.py`, stamped `OVERLAY_TS`. Any role whose last event is newer than that stamp is auto-flagged `active` with "moved after snapshot" so a stale label cannot pass as truth — move `OVERLAY_TS` forward when you refresh the overlay or every curated role will look stale. Read `references/team-dashboard.md` for the data model, log quirks and mission model; the generic build/serve/replay/autostart mechanics live in the `local-ops-dashboard` skill.

## Hard rules (team-rules.md)

- Project intake: an incoming project exists only after `scripts/new-project.ps1 -Slug {slug} -Title "..."` has created `projects/{slug}/` (project.yaml + 12 numbered dirs + log/cli, log/hub). Register before any brief/task card/code work; only the Leader registers; never reuse a slug or delete a project folder.
- A second repo line for a product that already has a project gets its own slug (`<product>-gitlab`, `<product>-mirror`), never a second remote inside the existing project. `scripts/validate.ps1` machine-checks every project folder (slug format, project.yaml keys and slug match, full dir set) and CI runs it.
- Cross-role reads OK, cross-role writes forbidden; the Git role commits for everyone (default: leave output in the working tree; commit via -AsGit or the [Git] role).
- Draft-only requests: "brainstorm", "give me a draft", "don't get your hands on it first" = artefacts only — no task cards, no code, no branches. Write the plan with acceptance criteria per item and a first sprint that exits on decisions, and close with the owner decisions plus a recommended default for each.
- `projects/_template` is read-only.
- Blocked > 2h: escalate to [Leader] (group post + CLI alert).
- Definition of done: acceptance met, tests green, CR approved, QA signed off, artefacts committed, final status posted.

## Verify

`pwsh ./scripts/validate.ps1` — one-shot; it must print `PASSED` (the check count grows with every rule added, so assert the PASSED line, never a number). For intake + document-vs-code analysis, follow `references/intake-architecture-analysis.md`. Never start a Hub server yourself — the configured one is at `http://192.168.1.6:7317` (`hub.url` in `config/hub.yaml`) and is already running; probe `/api/health` instead of bringing anything up.
