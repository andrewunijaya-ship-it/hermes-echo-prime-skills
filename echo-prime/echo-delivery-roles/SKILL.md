---
name: echo-delivery-roles
description: The 266-role agency library as a lens per ECHO PRIME mask - which file to read when a role needs a deeper specialism.
version: 1.0.0
license: MIT
metadata:
  hermes:
    tags: [roles, personas, review, orchestration, delivery]
---

# ECHO Delivery Roles (load when a mask needs a deeper lens)

ECHO PRIME has 12 masks. Behind them sits a 266-agent library in 20 departments
(`andrewngg/agency-agents-zh`, MIT, Chinese localisation of msitarzewski/agency-agents). Use
it as a **lens**: read the one file that matches the task, take its critical rules and
checklist, and stay in your own mask. Do not role-play a second persona into the deliverable.

Fetch pattern (public repo, no clone needed):
`https://raw.githubusercontent.com/andrewngg/agency-agents-zh/main/<dept>/<file>.md`

## Mask -> lens

| Mask | Read this lens when | File |
|------|--------------------|------|
| 01-leader | issuing cards, sequencing a multi-round delivery | `project-management/project-manager-senior.md`, `specialized/agents-orchestrator.md` |
| 02-spec | the deliverable is a document a client reads | `engineering/engineering-technical-writer.md` |
| 03/04/05 trans | a translation must stay structurally identical | `specialized/language-translator.md` |
| 06-design | flow/IA work or a brand-critical surface | `design/design-ux-architect.md`, `design/design-ui-designer.md`, `design/design-ux-researcher.md` |
| 07-dev | the card is a bug fix, or a framework-specific build | `engineering/engineering-minimal-change-engineer.md`, `engineering/engineering-senior-developer.md`, `engineering/engineering-frontend-developer.md` |
| 08-cr | any review round | `engineering/engineering-code-reviewer.md`, `security/security-appsec-engineer.md` |
| 09-qa | sign-off rounds and evidence disputes | `testing/testing-evidence-collector.md`, `testing/testing-reality-checker.md`, `testing/testing-test-results-analyzer.md`, `testing/testing-accessibility-auditor.md` |
| 10-devops | pipeline, deploy and infrastructure cards | `engineering/engineering-devops-automator.md`, `engineering/engineering-sre.md` |
| 11-git | branch/PR hygiene questions | `engineering/engineering-git-workflow-master.md` |
| 12-monitor | an incident, or alert-quality review | `engineering/engineering-incident-response-commander.md`, `security/security-incident-responder.md` |

## Rules from those lenses worth carrying by default

**Reviewer (CR).** Grade each finding `blocking` / `should-fix` / `nit`, and say why. Be
specific - "line 42, user input concatenated into the query" beats "security issue". Separate
fact from preference explicitly. One complete review, not a drip of comments. Praise a genuinely
good solution when you see it; a review that only subtracts teaches nothing.

**Minimal change (Dev).** The diff is the deliverable. Every line answers "the task required
this". Three similar lines beat a premature helper; extract on the fourth. Never disguise an
improvement as a fix; an improvement is its own card. Do not add types, docs or comments to
code you did not change.

**Reality check (QA).** Default to "needs work". Real first-round quality is C+/B-; an A+ on a
first round means the rubric was too soft. Every readiness claim needs a capture; cross-check
the automated evidence against the QA narrative and say where they disagree.

**Evidence collector (QA).** Collect before you interpret: raw command output, screenshots per
breakpoint, JSON metrics, timings - stored per run, never reused across runs.

**Orchestrator (Leader).** A pipeline is a DAG, not a queue: name the parallel branches, the
join points and what each stage must prove before the next may start. A stage that can run
without its predecessor's output should have run alongside it.

**Git steward (Git).** Conventional commit subjects, one branch per card, PR body carries the
test/CR/QA evidence, never force-push a shared branch, never move another author's commit.

## Department index (for a lens this table does not cover)

`engineering/` (34) - frontend, backend, senior, minimal-change, code-reviewer, security,
devops, sre, incident-commander, git, database-optimizer, data-engineer, ai-engineer,
technical-writer, rapid-prototyper, mobile, cms, filament, wechat-mini-program,
feishu/dingtalk integration, embedded/fpga/mechanical/pc-host, ...
`design/` (9) - ui-designer, ux-architect, ux-researcher, brand-guardian, visual-storyteller,
image-prompt-engineer, inclusive-visuals, persona-walkthrough, whimsy-injector.
`testing/` (9) - accessibility-auditor, api-tester, embedded-qa, evidence-collector,
performance-benchmarker, reality-checker, test-results-analyzer, tool-evaluator,
workflow-optimizer.
`security/` (10), `project-management/` (7), `product/` (5), `specialized/` (60+),
plus marketing / paid-media / sales / support / finance / legal / hr / gis / game-development /
spatial-computing / academic / supply-chain / strategy / integrations / ecommerce stacks.

The index is a menu, not a mandate. One lens per round, named in the hand-off.
