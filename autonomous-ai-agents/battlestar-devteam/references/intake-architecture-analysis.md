# Intake + architecture reconciliation (Leader)

Use when a product flow document and a repo URL arrive together and the ask is "start a project, understand the system".

## Order

1. `pwsh ./scripts/new-project.ps1 -Slug <slug> -Title "<repo line>"`. One slug per repo line. Run `pwsh ./scripts/validate.ps1` at the end.
2. Get the code. If the remote answers, clone it. If not, follow the blocked-access rules in SKILL.md and seed from a mirror; write the blocker into the brief with the exact 403 text and the scope needed, and name the tree you actually read. A blocker is provisional: when a replacement credential arrives, fetch the real branch, `git diff --stat <mirror-head> <upstream-main>`, and rewrite the access section (upstream SHA, which files differed) instead of bolting an "update" paragraph onto the brief.
3. Measure the tree yourself — `ls app/Domain | wc -l`, models, migrations, `grep -c '^### D-' docs/DECISIONS.md`, test declarations. Never copy counts forward from an earlier brief: they drift, and a stale number is the first thing a reviewer checks.
4. Read the rules where they live, not where the document says they live: state machines are enums with an explicit `allowedTransitions()`; gates are policies plus `final readonly` action classes in `app/Domain/<Area>/`; the role matrix is the grant table in `database/seeders/RolePermissionSeeder.php` (the `Role` enum alone tells you nothing about who may do what).
5. Hunt drift (below), write the brief, dual-write as [Leader], validate.

## Drift hunting

- The decision log is newest-wins: grep the document's own claim (a feature name, a column name, a screen name) and read the highest-numbered entries. A document's "reviewed on" date can predate the decision that deleted its rule.
- Retired rules leave fingerprints: "kept but no longer read", a column still in `$fillable` whose docblock says nothing reads it, a FormRequest that no longer accepts a field, a Vue `*.spec.js` asserting the key is absent from the payload.
- Check the UI by directory, not by assumption (`ls resources/js/Components/<Area>/`); a screen the document names usually exists under a different label.
- Map every row of a permission matrix to a real gate — module permission + policy + project reach — before accepting it. Some rows are not platform permissions at all: "merge or close the MR" is a Git-host member role that the platform only observes through its sync command.
- Hold a "rare case" checklist against the code: KIV-A/KIV-B holds, AI budget hold, client-held tickets, setup-incomplete projects, reuse of an approved fix, legitimacy screening. A short flow document under-counts where a ticket can stop.
- Check whether the retiring decision **names** the record it retires. The log may use explicit "supersedes" language in one entry and leave another retirement implicit; when it is implicit, report the naming gap as its own finding (the next reader re-derives the stale rule from the orphaned entry) and propose a one-line `Superseded by D-<n>` header on the old entry.
- Inspect branches off `main` (`git log --oneline main..refs/remotes/gl/<branch>`): an unmerged branch can carry the next decision numbers and change the exact screen the document describes — that is an owner decision (merge and renumber, or hold), not a footnote.

## Brief shape (00-brief/ only)

Header (slug, repo, sources with HEAD + date, sibling projects) → access blockers → what the document specifies, compressed → the system as built (stack, module shape, authorization model) → domain map → doc→code mapping table → findings `F1..Fn`, each naming the file that proves it → questions for the owner → a `## How to verify this brief` block of greps a reviewer can paste.

Rank findings by consequence: a rule the document states that the code no longer implements outranks a misnamed screen. Say plainly which parts of the document still hold, so the owner can answer "target or stale docs?" without opening the tree.

## Conflict register (when the ask is "list every conflict, export it in md")

A brief ranks findings; a register enumerates them. Same evidence, different shape — build it as a folder the owner can hand to a client and read in one sitting:

- `00-index.md` — severity scale defined by consequence (blocking = a card written from the doc builds the wrong thing; high = a safety or authority rule is materially different; medium = the statement is true in a different system; low = naming/citation drift), the file map, and a one-line summary per conflict.
- `01-register.md` — one table: ID | statement quote | rule quote | evidence `file:line` | severity | which side should move.
- `C-NN-<rule-slug>.md` — one file per conflict: the statement, the rule, the evidence as commands rather than transcripts, why it matters, and both resolutions (doc is stale / doc is the target).
- `90-verified-holds.md` — every statement the code *does* confirm. This is the file that makes the register credible: without it the owner reads "the doc is wrong everywhere" and dismisses the lot; with it they see a diff.

- Group conflicts that share one root cause and say so in the index; splitting a single retirement into "the rule", "the screen" and "the date" inflates the count and buries the cause. Cross-reference the symptom files to the root one.
- Name files by rule, never by date or incident; number in discovery order and rank by severity only in the index.
- Keep one canonical evidence set with the brief and change both when a verdict moves.
- A translated export goes to the translator's own dir (`10-trans-zh`), is dual-written as that role, and gets a one-line pointer from the English index — otherwise the pair drifts apart and nobody finds the translation.

## Pitfalls

- Absolutes in prose are where drift hides: "must be a project member", "nobody approves their own work", "held until two people release it". Open the function that implements each one (`seesAllProjects()`, `requiredApprovals()`, a `hasReleasedAnotherHold()` check) — the shipped rule is usually qualified (six exempt roles; approval blocked but publication allowed; one hold needing one releaser), and that qualification is the finding.
- Re-check a UI claim before repeating the document's label: button text and control presence are greppable (`grep -rn "Save & pin" resources/js`, `ls resources/js/Components/<Area>/`). "That screen no longer has the control" is the claim a reviewer tests first.
- Do not commit — leave the tree for the [Git] role unless asked.
- A hub push that 404s is the designed offline path; the CLI log + `log/hub/pending-*.json` are the record.
- Open decisions go in the reply as one direct question, not buried in a findings list.
- When asked to see a conflict, print the governing records verbatim with `file:line` — the stale rule's record, the record that retires it, and the code line that settles it. The record text is the evidence; a paraphrase reads as your opinion.
