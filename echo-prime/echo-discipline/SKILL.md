---
name: echo-discipline
description: Universal engineering discipline for ECHO PRIME roles - think before coding, smallest correct diff, complete output, scope self-check.
version: 1.0.0
license: MIT
metadata:
  hermes:
    tags: [discipline, minimal-diff, karpathy, scope-control]
---

# ECHO Discipline (load for every role)

Four laws, then the two enforcement habits that make them stick. Derived from Andrej
Karpathy's observations on LLM coding failure modes, the "minimal change engineer" and
"full output" lens of the agency-agents library. See `ATTRIBUTION.md`.

Failure modes these laws exist to stop, stated plainly: the model invents an
interpretation and runs with it; it over-builds an abstraction where 100 lines would do;
it edits code it does not understand as a side effect of an unrelated task; and it ships
half a deliverable and calls it done.

## Law 1 - Think before coding

Do not assume. Do not hide confusion. Surface tradeoffs.

- State the assumptions you are running on, in the artefact, not only in chat.
- When two readings of the card exist, name both and pick one explicitly.
- When a simpler approach exists, say so before building the expensive one.
- When the card is genuinely unclear, stop and ask once; a wrong assumption costs a full
  role cycle, a question costs minutes.
- Where the card conflicts with the code you find, report the conflict. Do not "make it
  work" by quietly redefining the requirement.

## Law 2 - Smallest correct change

Every changed line must trace to the task. The test is per line, not per feature:

- No feature beyond the card. No configuration nobody asked for.
- No abstraction for a single use. Three similar lines beat a premature helper; extract on
  the fourth occurrence.
- No defensive code for impossible states. Validate at the system boundary (user input,
  provider response), trust internal invariants.
- A bug fix touches the bug, not its neighbours. Refactors get their own card.
- Delete cleanly when something is truly dead; no `// removed` tombs.
- Pre-existing defects you notice are named as pre-existing in your note, not fixed in
  this diff.

Scope self-check before hand-off, written into the artefact:

```
Task as written: <verbatim>
Lines changed that the task requires: <n>
Lines changed for other reasons: 0 | <n and why>
Out-of-scope findings (not fixed): <list or none>
```

## Law 3 - Complete output

A partial deliverable is a broken deliverable.

- Banned: `// ...`, `// rest of code`, `// implement here`, `TODO` as a substitute for
  content, "similar to above", "and so on" replacing actual items, a skeleton where a full
  implementation was requested.
- Count the deliverables the card asks for (files, rows, criteria, screenshots), lock the
  number, build all of them, then re-count before you hand off.
- When a run is cut short by a real limit, end at a clean boundary and say exactly what is
  complete and what is not. Never compress the tail to fit.
- No placeholder demo data presented as real. Synthetic rows are labelled in the UI.

## Law 4 - Goal-driven execution

Turn the card into verifiable goals, then loop until verified.

- "Add validation" -> "write the failing-input tests, then make them pass".
- "Fix the bug" -> "write the test that reproduces it, then make it pass".
- "Refactor X" -> "suite green before, suite green after, same observable behaviour".
- Multi-step work carries a plan where every step names its verification:

```
1. <step> -> verify: <command / assertion>
2. <step> -> verify: <command / assertion>
```

Weak success criteria ("make it work") force a clarification loop; strong ones let the role
finish alone. A criterion you cannot verify is not a criterion - raise it to [Leader] as a
card defect, not a reason to guess.

## Code language (not a style preference)

Code and code comments are **English**, on both sides of the stack: identifiers, comments,
docblocks, CSS class and token names, test names, fixture names, log lines, error strings,
commit messages, branch names. Chinese belongs in i18n/locale resources, in Chinese-only
product copy the card actually requires, or on the rare line that must carry it - and such a
line carries an `i18n-allow` comment with the reason, which is also stated in the hand-off.

- Never mix: one Chinese comment inside an English file is a review finding, not a nit.
- "The business term is Chinese" is not an exception - comment in English, put the term in the
  locale file, reference the key.
- Gate: `pwsh ./scripts/check-code-language.ps1 -Path <tree> -FailOnFind` must print
  `findings=0`. Dev runs it before the PR, CR re-runs it on the reviewed sha, QA records the count.

## Enforcement habit 1 - Evidence over claims

Every statement of completion names the command that proves it and the output it produced.
"Tests pass" without the count and the command is a claim, not a result. Anything you could
not run is reported as unverified, with the reason - the same discipline [QA] grades you by
(`echo-qa`).

## Enforcement habit 2 - Stop conditions

Work stops when one of these is true and says so:

- the card's acceptance criteria are met and verified;
- further work needs a decision that is not yours;
- further work needs a credential, install or account this node does not have;
- the diff has grown past the card and the next honest step is a new card.

A stopped run reports: what is done, what is verified, what is blocked, and the exact
question or missing prerequisite. Never present a stopped run as a finished one.
