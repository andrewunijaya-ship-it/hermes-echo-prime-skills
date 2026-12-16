# Hermes agent skills — echo-prime profile

Backup of the skill library used by the **ECHO PRIME** Hermes Agent profile
(`C:\Users\Admin\AppData\Local\hermes\profiles\echo-prime\skills`), snapshotted 2026-12-16.

Each top-level folder is a category; each leaf folder is one skill and contains a
`SKILL.md` (YAML frontmatter + markdown body) plus its `references/`, `scripts/`,
`templates/` or `assets/` files. Hermes loads a skill by reading its `SKILL.md` and
following the files it links.

- 55 skills, 325 files.
- Excluded from this snapshot: local runtime state (`.usage.json`, `.curator_ledger.jsonl`,
  `.curator_state`, `.bundled_manifest`, `.locks/`, `__pycache__`).

## Layout

| Category | Skills |
|---|---|
| `(root)` | `document-corpus-consolidation`, `local-ops-dashboard` |
| `apple` | `apple-notes`, `apple-reminders`, `findmy`, `imessage` |
| `autonomous-ai-agents` | `battlestar-devteam`, `claude-code`, `codex`, `computer-use`, `hermes-agent` |
| `creative` | `architecture-diagram`, `ascii-video`, `baoyu-infographic`, `claude-design`, `humanizer`, `manim-video`, `p5js`, `popular-web-designs`, `songwriting-and-ai-music` |
| `devops` | `sdlc-review` |
| `echo-prime` | `echo-delivery-roles`, `echo-design`, `echo-discipline`, `echo-engineering`, `echo-frontend-react`, `echo-frontend-vue`, `echo-qa`, `echo-stacks` |
| `email` | `email-inbox-triage`, `himalaya` |
| `media` | `youtube-content` |
| `note-taking` | `obsidian` |
| `productivity` | `document-to-action-items`, `google-workspace`, `maps`, `meeting-action-items`, `microsoft-office`, `pdf`, `product-price-monitor`, `teams-meeting-pipeline`, `weekly-review-planning` |
| `research` | `arxiv`, `competitor-news-monitor`, `grounded-citations` |
| `social-media` | `xurl` |
| `software-development` | `codebase-inspection`, `dogfood`, `github`, `requesting-code-review`, `simplify-code`, `spike`, `systematic-debugging`, `test-driven-development` |
| `web` | `blocked-page-recovery` |

## Skill index

### (root)

- **document-corpus-consolidation** — 'Use when parts must merge, or a cited layer is missing.'  
  `document-corpus-consolidation/SKILL.md`
- **local-ops-dashboard** — Build and host a live localhost ops dashboard.  
  `local-ops-dashboard/SKILL.md`

### apple

- **apple-notes** — Manage Apple Notes via memo CLI: create, search, edit.  
  `apple/apple-notes/SKILL.md`
- **apple-reminders** — Apple Reminders via remindctl: add, list, complete.  
  `apple/apple-reminders/SKILL.md`
- **findmy** — Track Apple devices/AirTags via FindMy.app on macOS.  
  `apple/findmy/SKILL.md`
- **imessage** — Send and receive iMessages/SMS via the imsg CLI on macOS.  
  `apple/imessage/SKILL.md`

### autonomous-ai-agents

- **battlestar-devteam** — 'Act as a BattleStar DevTeam hermes role on this device.'  
  `autonomous-ai-agents/battlestar-devteam/SKILL.md`
- **claude-code** — Delegate coding to Claude Code CLI (features, PRs).  
  `autonomous-ai-agents/claude-code/SKILL.md`
- **codex** — Delegate coding to OpenAI Codex CLI (features, PRs).  
  `autonomous-ai-agents/codex/SKILL.md`
- **computer-use** — Drive the desktop background-first; escalate on signal.  
  `autonomous-ai-agents/computer-use/SKILL.md`
- **hermes-agent** — Use, configure, theme, extend, and orchestrate Hermes Agent.  
  `autonomous-ai-agents/hermes-agent/SKILL.md`

### creative

- **architecture-diagram** — Dark-themed SVG architecture/cloud/infra diagrams as HTML.  
  `creative/architecture-diagram/SKILL.md`
- **ascii-video** — ASCII video: convert video/audio to colored ASCII MP4/GIF.  
  `creative/ascii-video/SKILL.md`
- **baoyu-infographic** — Infographics: 21 layouts x 21 styles (信息图, 可视化).  
  `creative/baoyu-infographic/SKILL.md`
- **claude-design** — Design one-off HTML artifacts (landing, deck, prototype).  
  `creative/claude-design/SKILL.md`
- **humanizer** — Humanize text: strip AI-isms and add real voice.  
  `creative/humanizer/SKILL.md`
- **manim-video** — Manim CE animations: 3Blue1Brown math/algo videos.  
  `creative/manim-video/SKILL.md`
- **p5js** — p5.js sketches: gen art, shaders, interactive, 3D.  
  `creative/p5js/SKILL.md`
- **popular-web-designs** — 54 real design systems (Stripe, Linear, Vercel) as HTML/CSS.  
  `creative/popular-web-designs/SKILL.md`
- **songwriting-and-ai-music** — Songwriting craft and Suno AI music prompts.  
  `creative/songwriting-and-ai-music/SKILL.md`

### devops

- **sdlc-review** — Review Kanban handoffs and route verified outcomes.  
  `devops/sdlc-review/SKILL.md`

### echo-prime

- **echo-delivery-roles** — The 266-role agency library as a lens per ECHO PRIME mask - which file to read when a role needs a deeper specialism.  
  `echo-prime/echo-delivery-roles/SKILL.md`
- **echo-design** — Design doctrine for ECHO PRIME - contrast, type, layout and motion law, the anti-slop bans, the three dials, and UX priorities 1-10.  
  `echo-prime/echo-design/SKILL.md`
- **echo-discipline** — Universal engineering discipline for ECHO PRIME roles - think before coding, smallest correct diff, complete output, scope self-check.  
  `echo-prime/echo-discipline/SKILL.md`
- **echo-engineering** — Six-module engineering doctrine for ECHO PRIME - performance, simplification, historical bugs, invariants, security/reliability, scalability, with proof bars.  
  `echo-prime/echo-engineering/SKILL.md`
- **echo-frontend-react** — React motion and component patterns for ECHO PRIME - React Bits catalogue, install paths, motion budget, and licence constraint.  
  `echo-prime/echo-frontend-react/SKILL.md`
- **echo-frontend-vue** — Vue conventions for ECHO PRIME - Ant Design Vue, the Pro admin shell, and the Vuesion Nuxt foundation, plus this node's Naive UI house stack.  
  `echo-prime/echo-frontend-vue/SKILL.md`
- **echo-qa** — Evidence discipline for ECHO PRIME QA - what counts as proof, the three-clean-run rule, artefact layout, and the reality check.  
  `echo-prime/echo-qa/SKILL.md`
- **echo-stacks** — Stack detection and the application/server stack guides for ECHO PRIME - pick the guide the evidence supports, never the one the industry implies.  
  `echo-prime/echo-stacks/SKILL.md`

### email

- **email-inbox-triage** — Triage an inbox: prioritize threads, draft replies safely.  
  `email/email-inbox-triage/SKILL.md`
- **himalaya** — Himalaya CLI: IMAP/SMTP email from terminal.  
  `email/himalaya/SKILL.md`

### media

- **youtube-content** — YouTube transcripts to summaries, threads, blogs.  
  `media/youtube-content/SKILL.md`

### note-taking

- **obsidian** — Read, search, create, and edit notes in the Obsidian vault.  
  `note-taking/obsidian/SKILL.md`

### productivity

- **document-to-action-items** — Extract cited obligations, deadlines, tasks from documents.  
  `productivity/document-to-action-items/SKILL.md`
- **google-workspace** — Gmail, Calendar, Drive, Docs, Sheets via gws CLI or Python.  
  `productivity/google-workspace/SKILL.md`
- **maps** — Geocode, POIs, routes, timezones via OpenStreetMap/OSRM.  
  `productivity/maps/SKILL.md`
- **meeting-action-items** — Turn meeting notes into cited decisions, owners, tickets.  
  `productivity/meeting-action-items/SKILL.md`
- **microsoft-office** — Create, read, and edit Word, PowerPoint, and Excel files.  
  `productivity/microsoft-office/SKILL.md`
- **pdf** — PDF files: create, read, merge, fill, OCR, edit text.  
  `productivity/pdf/SKILL.md`
- **product-price-monitor** — Watch product, flight, or listing prices; alert on target.  
  `productivity/product-price-monitor/SKILL.md`
- **teams-meeting-pipeline** — Teams meeting summaries, job replay, Graph subscriptions.  
  `productivity/teams-meeting-pipeline/SKILL.md`
- **weekly-review-planning** — Weekly reset: commitments, stalled work, next-week plan.  
  `productivity/weekly-review-planning/SKILL.md`

### research

- **arxiv** — Search arXiv papers by keyword, author, category, or ID.  
  `research/arxiv/SKILL.md`
- **competitor-news-monitor** — Watch named companies for material news; cited digests.  
  `research/competitor-news-monitor/SKILL.md`
- **grounded-citations** — Ground answers and documents in cited, verifiable sources.  
  `research/grounded-citations/SKILL.md`

### social-media

- **xurl** — X/Twitter via xurl CLI: raw post search, posting, DM, media.  
  `social-media/xurl/SKILL.md`

### software-development

- **codebase-inspection** — Inspect codebases w/ pygount: LOC, languages, ratios.  
  `software-development/codebase-inspection/SKILL.md`
- **dogfood** — Exploratory QA of web apps: find bugs, evidence, reports.  
  `software-development/dogfood/SKILL.md`
- **github** — GitHub via gh CLI: PRs, issues, reviews, repos, auth.  
  `software-development/github/SKILL.md`
- **requesting-code-review** — Pre-commit review: security scan, quality gates, auto-fix.  
  `software-development/requesting-code-review/SKILL.md`
- **simplify-code** — Parallel 4-agent cleanup of recent code changes.  
  `software-development/simplify-code/SKILL.md`
- **spike** — Throwaway experiments to validate an idea before build.  
  `software-development/spike/SKILL.md`
- **systematic-debugging** — 4-phase root cause debugging: understand bugs before fixing.  
  `software-development/systematic-debugging/SKILL.md`
- **test-driven-development** — TDD: enforce RED-GREEN-REFACTOR, tests before code.  
  `software-development/test-driven-development/SKILL.md`

### web

- **blocked-page-recovery** — Use when a fetch fails: 403/429, paywall, WAF, bot wall.  
  `web/blocked-page-recovery/SKILL.md`

## Provenance

Some skills here ship with Hermes Agent itself (MIT, © Nous Research and the
individual skill authors); the `echo-prime/` packs, `autonomous-ai-agents/battlestar-devteam`,
`local-ops-dashboard` and `devops/sdlc-review` are this device's own doctrine and were
authored for this profile. Nothing in this repository is a credential: API keys appear
only as `${ENV_VAR}` placeholders.

## Restore

```bash
git clone https://github.com/<owner>/hermes-echo-prime-skills.git
cp -r hermes-echo-prime-skills/* ~/AppData/Local/hermes/profiles/echo-prime/skills/   # or ~/.hermes/profiles/echo-prime/skills/
```
