# ECHO PRIME - Skill Load Map

Every role in this team loads skills from `config/skills/` before it works. A role that
starts editing without loading its packs is out of compliance, exactly as if it wrote into
another role's directory.

## Packs

| Pack | Path | What it is |
|------|------|------------|
| `echo-discipline` | `config/skills/echo-discipline/SKILL.md` | Universal engineering discipline: think before coding, minimal diff, full output, scope self-check |
| `echo-engineering` | `config/skills/echo-engineering/SKILL.md` | Six-module optimisation: performance, simplification, historical bugs, invariants, security/reliability, scalability |
| `echo-stacks` | `config/skills/echo-stacks/SKILL.md` | Stack detection plus the 13 application / 9 server stack guides |
| `echo-design` | `config/skills/echo-design/SKILL.md` | Design doctrine: contrast/type/layout/motion law, anti-slop bans, dials, UX priorities 1-10 |
| `echo-frontend-react` | `config/skills/echo-frontend-react/SKILL.md` | React motion and component patterns (React Bits) |
| `echo-frontend-vue` | `config/skills/echo-frontend-vue/SKILL.md` | Ant Design Vue, Ant Design Vue Pro admin shell, Vuesion Nuxt foundation |
| `echo-qa` | `config/skills/echo-qa/SKILL.md` | Evidence discipline, three-clean-run bookkeeping, reality check |
| `echo-delivery-roles` | `config/skills/echo-delivery-roles/SKILL.md` | 266-role library index, the lens each role can borrow |

## Role -> packs

| Role | Always | On demand |
|------|--------|-----------|
| 01-leader | discipline, delivery-roles | design (briefs that name UI), engineering (scope rulings on perf/security) |
| 02-spec | discipline, delivery-roles | engineering (NFR clauses), stacks (when the spec names a stack), design (UI acceptance criteria) |
| 03-trans-ms | discipline | delivery-roles (language-translator lens) |
| 04-trans-en | discipline | delivery-roles (language-translator lens) |
| 05-trans-zh | discipline | delivery-roles (language-translator lens) |
| 06-design | discipline, design | frontend-vue / frontend-react (matching the project stack), delivery-roles (ux-architect, ui-designer) |
| 07-dev | discipline, engineering, stacks | frontend-vue / frontend-react, design (when the card is a UI change), delivery-roles (minimal-change, senior-developer) |
| 08-cr | discipline, engineering, delivery-roles | design (UI diff), frontend-* (framework diff), stacks (perf claims), qa (evidence grading) |
| 09-qa | discipline, qa, engineering | design (a11y and geometry gates), stacks (perf gates), frontend-* (framework behaviour) |
| 10-devops | discipline, engineering, stacks | delivery-roles (devops-automator, sre, incident-commander) |
| 11-git | discipline | delivery-roles (git-workflow-master) |
| 12-monitor | discipline, qa | delivery-roles (sre, incident-responder), engineering (reliability signals) |

`scripts/launch-role.ps1` renders this table into the role card, so the role receives the
exact file paths to read. `config/agents/{NN}-{role}.yaml` carries the machine-readable
`skills:` block that drives it.

## Precedence (highest first)

1. `config/team-rules.md` - binding for all 12 roles, no pack may weaken it.
2. The role's own `config/agents/{NN}-{role}.yaml` soul block.
3. The task card issued by [Leader] for this round.
4. The pack named above.
5. Upstream source material listed in `ATTRIBUTION.md`.

When a pack and a card disagree, the card wins for this round and the conflict is reported
to [Leader] - never silently resolved by the executing role.

## Load budget

- Read every "Always" pack in full before the first edit.
- Read an "On demand" pack only when the card touches its subject; when it does, read it in
  full. Skimming a pack and quoting one line from it is not loading it.
- Do not load packs outside your row because they look interesting. Context spent on an
  irrelevant pack is context missing from the card.
- A pack you loaded is cited in the hand-off by name, so [CR] and [QA] can grade the same
  doctrine you built against.

## Budget for keeping this current

Packs are distilled from upstream on the dates in `ATTRIBUTION.md`. When a project needs
material a pack does not cover, extend the pack (new section, with its upstream source
named in the section) - do not paste a whole upstream repo into `config/skills/`. Vendored
copies go stale silently; a distilled rule with a source line can be re-checked.
