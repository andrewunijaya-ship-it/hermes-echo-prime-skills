# Attribution and provenance

The skill packs in `config/skills/` are **distilled**, not vendored. Each pack restates the
rules that survived contact with this team's work, in this repo's voice, and names where they
came from. No upstream source file is copied wholesale into this repo; upstream code and
binaries are never vendored into a deliverable.

Compiled 2026-12-14 by [Leader] on node `workforce-win11`.

| Source | Licence | What was taken | Where it landed |
|--------|---------|----------------|-----------------|
| `andrewngg/be-delusional` (fork of the six-module engineering framework) | see upstream repo | Six optimisation modules, six-question framework, stack detection, safeguards, 13 ecommerce + 9 server stack guide index | `echo-engineering`, `echo-stacks` |
| `andrewngg/andrej-karpathy-skills` | MIT | Think before coding, simplicity first, surgical changes, goal-driven execution | `echo-discipline` |
| `andrewngg/agency-agents-zh` (fork of msitarzewski/agency-agents) | MIT | Minimal-change engineer, code reviewer grading discipline, orchestrator DAG thinking, evidence collector, reality checker, test results analyzer, git steward, language translator, department index | `echo-discipline`, `echo-qa`, `echo-delivery-roles` |
| `andrewngg/impeccable` (fork of pbakaus/impeccable) | Apache-2.0 | Design law (contrast/type/layout/motion), absolute bans, AI-slop test at two altitudes, 23-command vocabulary, detector intent (46 deterministic rules) | `echo-design` |
| `andrewngg/taste-skill` (fork of Leonxlnx/taste-skill) | MIT | Brief inference and design read, three dials (VARIANCE/MOTION/DENSITY) with inference table, anti-default discipline, full-output enforcement | `echo-design`, `echo-discipline` |
| `andrewngg/ui-ux-pro-max-skill` (fork of nextlevelbuilder/ui-ux-pro-max-skill) | MIT | Priority-ordered UX rule table (1-10), 44px touch floor, contrast thresholds, design-system token architecture, pre-delivery checks | `echo-design` |
| `andrewngg/react-bits` (fork of DavidHDev/react-bits) | MIT + Commons Clause | Component families and their proper use, four variants, shadcn/jsrepo install path, motion budget, canvas performance rules | `echo-frontend-react` |
| `vueComponent/ant-design-vue` | MIT | Component layer conventions, ConfigProvider theming, form/table/locale practice | `echo-frontend-vue` |
| `vueComponent/ant-design-vue-pro` | MIT | Admin shell structure: layout split, permission model, multi-tab content, setting drawer, i18n tree, mock layer | `echo-frontend-vue` |
| `vuesion/vuesion` | MIT | Nuxt foundation: design-system-as-code layout, component taxonomy, quality gate set, i18n structure | `echo-frontend-vue` |

## Fetching upstream text when a pack is not enough

Only when a round genuinely needs the full upstream text, and only the single file involved:

```bash
# engineering modules and stack guides
curl -sSL https://raw.githubusercontent.com/andrewngg/be-delusional/main/be-delusional/references/01-performance-optimization.md
curl -sSL https://raw.githubusercontent.com/andrewngg/be-delusional/main/be-delusional/references/ECOMMERCE-STACKS/06-laravel-php.md

# role lens
curl -sSL https://raw.githubusercontent.com/andrewngg/agency-agents-zh/main/testing/testing-evidence-collector.md

# design
curl -sSL https://raw.githubusercontent.com/andrewngg/impeccable/main/.agents/skills/impeccable/SKILL.md
curl -sSL https://raw.githubusercontent.com/andrewngg/ui-ux-pro-max-skill/main/.claude/skills/ui-ux-pro-max/references/pro-rules.md
```

Cite the URL and the date in the artefact. Do not paste the fetched text into
`config/skills/`; summarise the rule and keep the pointer.

## Licence obligations that reach the delivery

- **Apache-2.0 (Impeccable)**: if its scripts or detector code are ever copied into a product,
  the NOTICE and licence text travel with them. Distilled rules do not trigger this; copied
  files do.
- **MIT + Commons Clause (React Bits)**: free to use inside a product; you may not sell the
  components themselves or a product whose value is substantially the components. A paid
  template built mainly from React Bits needs [Leader] approval.
- **MIT (everything else)**: attribution belongs in the repo's own NOTICE, not in a client's
  UI, unless the client's licence review asks for it.
