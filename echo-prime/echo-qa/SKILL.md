---
name: echo-qa
description: Evidence discipline for ECHO PRIME QA - what counts as proof, the three-clean-run rule, artefact layout, and the reality check.
version: 1.0.0
license: MIT
metadata:
  hermes:
    tags: [qa, evidence, signoff, regression, reality-check]
---

# ECHO QA (load for QA, and for CR grading evidence)

"Verified" has one meaning on this team: a command or capture **you** ran on **this** build,
whose output you can show. Anything else is a claim. Distilled from the agency-agents evidence
collector / reality checker / test results analyzer lens.

## Evidence hierarchy (strongest first)

1. A command you executed in this run, with exit code and the summary line quoted.
2. A capture you produced in this run (screenshot, geometry JSON, trace) with its path.
3. A report produced by another run, with its digest, and only if you re-executed the claim.
4. A hand-off note from another role. **Never** sign-off-grade on this alone.

A test that exists is not a test that asserts the criterion. "The test is there" and "the test
would fail if the behaviour regressed" are different findings - mutate the behaviour mentally
and say which one you verified.

## Gates and how each is proven

| Gate | Proof | Failure mode to avoid |
|------|-------|----------------------|
| Unit / feature suite | full output with counts, from the project's own venv/clone | running a filtered subset that skips the class holding the assertions |
| Static syntax | `php -l`, `vue-tsc`, `eslint` on changed files | quoting a previous run's output |
| Build | `npm run build` / `vite build`, artefact hash or manifest entry | trusting a tracked bundle that was not rebuilt |
| Geometry | rendered measurement at 390px and the desktop width, `scrollWidth === clientWidth` | eyeballing a screenshot |
| Accessibility | contrast ratios computed, focus order walked, labels present | assuming a component library got it right |
| Code language | `check-code-language.ps1 -FailOnFind` on the delivered tree, count quoted | accepting "it is only one comment", or a Chinese string left in a component |
| Behaviour | the user path driven, not just the endpoint called | a green suite for a flow nothing imports |

## Three-clean-run rule

Sign-off needs **three consecutive full runs on the same build**, each re-executing every gate
itself, each with zero OPEN and zero CONDITION among the graded rows.

- Reports: `05-qa/{task-id}-report-r1.md` .. `-r3.md`; evidence per run under
  `05-qa/evidence/{task-id}-r{n}/`.
- Any failure, flake, skipped gate or unexecuted check resets the sequence to run 1.
- A run that reuses another run's screenshots, JSON or test output is not a run.
- Identical byte sizes are not proof of one copied run; different digests are not proof of
  three. Compare digests, check evidence mtimes, re-execute into a fresh directory.
- Scope ruling first: delivered rows are graded; unbuilt rows are `OPEN` scope (listed, never
  PASS, never FAIL). "Three clean runs" means zero FAIL/CONDITION among the **graded** rows.

## AC grading

One status and one evidence pointer per row:

- `IMPLEMENTED` - evidence: `tests/<file>::<test>`, a route, or a command.
- `PARTIAL` - state exactly what is missing.
- `NOT_IMPLEMENTED` - including every row whose status has no evidence.
- `NOT_APPLICABLE` - with the reason.

Grade from the product tree, not from the dev notes. A first honest matrix on a fast build has
a large NOT_IMPLEMENTED block; publish it. An all-green matrix on a young build means the rows
were renamed.

## Reality check (run this before every sign-off)

- List what was actually built: `git show --name-status <sha>`, then read the files.
- Grep for the feature the claim depends on: `grep -rn <module> <pipeline>` - empty output means
  built-but-not-wired, which is not delivered.
- Drive the user journey and capture it; cross-reference the screenshots with the criteria.
- Default to "needs work" until the evidence is overwhelming. A C+/B- first round is normal;
  an A+ on a first round usually means the rubric was too soft.

## Report shape

Build identity (commit sha, branch, time). Per criterion: status, evidence path, what you
observed. Gates run, with counts and timings. Deviations found and whether they change scope.
Residual risk and the gates this node cannot run (named as pending, never implied passed).
One line for the group chat: `[QA] {PASS|FAIL} {task-id}: {passed}/{total} criteria - {path}.`
