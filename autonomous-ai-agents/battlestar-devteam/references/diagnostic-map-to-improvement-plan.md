# Diagnostic map → improvement plan

Use when the input is a performance/diagnostic artefact (run counts, failure reasons, an infographic's text layer) and the ask is "what is this system doing / what does it actually try to achieve", or "how do we improve it and stop the failure rate".

## 1. Separate what the repo can prove from what only the owner can

- Runtime distributions (runs, outcomes, durations) are owner data. Never re-derive, silently correct, or present them as verified; verify the **shape** instead — do the buckets match the run-state enum (parked vs terminal), is each named failure reason a real enum case (`AgentFailureReason`), does the named watchdog threshold equal the config value.
- Check the arithmetic and say when it fails: totals against per-reason bullets, callout digits that read like counts. A map whose numbers do not reconcile is a finding in itself — the query behind it is missing, so the numbers cannot be re-run next quarter.
- Repo-verifiable claims are the design names. Grep each across `main` and every fetched branch (`git grep -l '<name>' $(git for-each-ref --format='%(refname)')`), then `docs/DECISIONS.md`. "Designed, decided, not built" is the highest-value finding in this class of document — and a design with no decision entry is the same defect as an unmarked retirement: it lives in a drawing, not the record.

## 2. Answering "what is it doing / what does it try to achieve"

Triangulate three sources, never the document's own copy:

1. **The gates in code** — what is enforced, in what order, on what evidence.
2. **The outcome distribution** — where runs stop is what the system actually optimises, whatever the prose says.
3. **The thresholds in decisions** — SLA minutes, approval counts, cadence. These reveal the intended economics: turnaround vs code volume, service desk vs engineering.

Write two one-sentence answers — what it is (mechanism) and what it wants (intent) — then state the gap between them in the same breath. That gap is the report; everything else is support.

## 3. Rank fault lines by runs cost

- Convert outcomes to shares with `execute_code`, not in your head: shares per outcome, **clean** completions (completed minus those that also recorded a failure), and the "needed a person" sum (waiting + takeover + rejected). "7 of 44 finished cleanly" lands harder than "27 % failed".
- Attribute each named failure to environment, proposal fidelity, or the human queue. In repair pipelines the environmental share is usually the largest and the least discussed — say so plainly, and show the one client case that demonstrates it (a five-day preview with zero model problems).

## 4. The improvement plan (draft-only)

Structure: current state → fault lines ranked → approaches with trade-offs and one recommended order → solutions each with a binary acceptance test → targets table (now vs 12 weeks) → sprint sequence whose **first sprint is decisions-only** → risks with the mitigating role → owner decisions with a recommended default each → explicit stop-doing list.

- Never propose a new gate when the existing gates are not the constraint; put that in the stop-doing list so nobody "fixes" the queue by adding friction.
- Put record discipline first when the plan depends on a decision not yet in the log — otherwise the plan is built on the drawing it is meant to cure, at larger cost.
- Every solution names an observable acceptance test ([Spec]'s rule) and the owning role. A solution without an acceptance test is a wish.
- Tell the owner which targets are unreachable if a decision goes the other way; a plan that promises the same numbers under every option is not a plan.
- The entry precedes the code: what was decided, what is still open with an owner per item, and the acceptance test that closes it. A design whose only home is the drawing it is meant to cure will be built from a drawing and reviewed against nothing.
- **Delegated approval has a shape.** "Do as you suggest" is a decision with a basis: one entry per accepted default, each opening with what the owner accepted and against which recommendation set, then the consequence and the register item it closes. Without that first sentence the entry reads as the team deciding for the owner.
- **Delegation stops at facts.** Server, certificate, DNS, runtime versions, systems the dev site cannot reach, client-owned domains — observations, not preferences. List them as open with an owner instead of choosing, or the plan ships a guess wearing a decision number.
- When the answer changes a document rather than code, deliver the replacement section as its own artefact in the document's language (a drop-in rewrite of the affected section and its table), not a description of what should change: the owner has to be able to paste it.
- Number **above** a reserved block, not inside it: read the highest existing entry and any reservation rule before assigning, and make the entry's own "Number" paragraph say why it starts where it does.
- Supersession goes in the **superseded** entry — `**Superseded by D-NNN (date).** <what no longer holds>` — because a searcher lands there first. The retiring entry naming its predecessor is not enough; that omission is exactly how a retired rule keeps being quoted as current.

## 5. The baseline fixture

A plan that names targets needs a distribution to move them from. Carry it as data, not as a screenshot of the old dashboard:

- One JSON ledger: source line, `as_of` date, one row per run with the cause text **as the owner wrote it** plus the mapped `failure_kind` from the code's own enum.
- An idempotent seeder keyed on natural keys (client slug, system slug, ticket reference, one run per ticket) so re-running updates the same rows — and remember the one-open-run slot: terminal runs carry a null open id.
- A one-command loader and a README table mapping each named cause to the code recorded, plus the shares (per outcome, clean completions, "needed a person").
- The mapping is itself a finding: a cause with no enum case lands on `other` and disappears from every per-reason count. Write that into the fixture's README — it is why the owner's totals cannot be reproduced from the product today.
- Gate the seeder to `local`/`testing` like every other demo seeder, and state in the hand-off what was verified (syntax, counts, unique keys) versus what still needs a real database.

## 6. Multi-language delivery of a report

- Canonical English in the owning role's dir ([Spec] → `01-spec/`), Malay to `08-trans-ms/`, Chinese to `10-trans-zh/`, each dual-written as its own role (`02-spec`, `03-trans-ms`, `05-trans-zh`).
- Identifiers, numbers, file paths, commit ids and decision numbers stay identical in all three; only prose is translated. Translators add no facts and never edit the source.
- Put a one-line pointer to each translation in the English source (and in a register's index) so the set stays discoverable.
- When the user asks for a report "in <language>" in chat, the chat answer must be in that language too — the file alone is not the deliverable.

## 7. Reviewing the owner's decisions

When the owner asks what their own decisions cost ("pros and cons of all my decisions"), review the decisions, not the plan — including the ones you recommended.

- One section per decision: what was chosen, what it buys, what it costs, and **the condition under which it turns out badly**. A review with no failure condition is praise.
- End with a verdict table (keep / adjust / revisit) and name the two to act on this week. Three or more "act now" items is a list nobody starts.
- Reopen your own recommendations where the evidence now points the other way (a convention you proposed that breaks the repo's existing one, a credential pattern you accepted that the owner then repeated), and say plainly which decision was yours rather than theirs.
- Ground each point in an artefact from the engagement — a SHA, a count, a conflict id — never in general engineering opinion; the owner is testing whether the review knows this system.
