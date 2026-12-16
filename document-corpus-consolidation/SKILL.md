---
name: document-corpus-consolidation
description: 'Use when parts must merge, or a cited layer is missing.'
version: 1.0.0
author: hermes (battlestar-devteam profile)
license: MIT
metadata:
  hermes:
    tags: [markdown, translation, merge, renumbering, provenance, manifest]
---

# Consolidating a multi-part document corpus

## When to use

- A corpus arrives as N parts (`Final_1..N`, `part-01.md`, chapter files, staged translations) and the ask is "translate all and merge into one file", "make it one document", "consolidate these".
- A document cites sections/layers/appendices it does not contain ("the base doc", `§2.A`, `L4`, `A-4.3`) and the reader needs them resolvable.
- An owner asks to add a point to an already-numbered finished document.

## Procedure

1. **Inventory before writing.** Sizes and line counts of every part, heading list per part, and the project's own conventions: a `MANIFEST`/`README` freeze note, a precedence order (which part wins on conflict), existing partial merges (they are usually truncated — say so, do not inherit them). `wc -lc *.md` + `grep -nE '^#{1,3} '` first, or the structure decisions below are guesses.
2. **Fix the target structure on paper first**, then assemble mechanically: one H1, part separators, where the single TOC goes, chapter numbering scheme, and the renumbering offsets for any sequential ID set (acceptance criteria, requirements). Write the offsets down; they become assertions later.
3. **Translate in parallel only with disk staging.** One child per part, each writing `_merge/en_partN.md` and verifying its own output (`CJK == 0`, heading count, line count vs source). Children that write into the file system survive a child dying; children that return text do not.
4. **Verify the children yourself.** `tail -3` each part, list its headings, compare line count with the source. A child can leave a truncated file and still report `complete: true`. Continue a truncated part by **appending from the exact cut point** — never regenerate a part that is 60% good.
5. **Assemble with a script** (see `scripts/validate_merged_doc.py` for the check pass; write a small assembler for the build): drop each part's H1 and local TOC block, demote headings one level, inject the part header, emit one unified TOC, renumber the ID tables with per-part offsets.
6. **Do editorial passes after assembly**, never before: dangling "shall I continue…" questions become forward pointers, part openers lose "continues report.md", "End of report" becomes "End of Part I". A re-run of the assembler overwrites the file, so any hand edit made first is lost.
7. **Validate, including against the sources.** `python scripts/validate_merged_doc.py <file>` plus a per-part table-row diff (output rows vs source rows). A table-row shortfall means dropped content; explain every diff before shipping. Run it on **authored** documents too, not only on assemblies: on a document written from scratch it caught a leftover CJK string, a heading-shaped YAML comment inside a fence, and a TOC that had been silently duplicated — none of which a read-through noticed.
8. **Register the derived artifact** where the project keeps provenance: path, bytes, sha256, what it is, the editorial decisions, and every addition that is **not** in the corpus. If the project has a frozen digest list, leave it alone — derived files get their own section.

## Adding to a finished numbered document

Do not open a new chapter for one new point: a chapter insert renumbers everything after it and invalidates every `§n` citation and every sequential ID. Add a **subsection under the most relevant existing chapter** plus a one-line row in the executive summary and a cross-reference row where the rule collides with an existing one (e.g. a budget rule into the team that owns budgets). State the trade-off to the owner instead of silently renumbering for them, and offer the additive variant when they want more prominence: new sequential IDs (the next numbers in the existing ID set) rather than a new chapter.

## Pitfalls

- **Demote headings fence-aware.** Lines starting `##` inside a fenced block are code comments (bash, YAML); demoting them corrupts the sample. Track fence state in the assembler and assert zero heading-like lines inside fences afterwards. In an authored document the same shape is a false positive to fix rather than delete: `# orchestrator/scoring/profiles/default.yaml` reads as an H1 inside the fence — merge it onto the key (`scoring:   # orchestrator/prof…`) instead of dropping the path.
- **Escape `|` inside code spans in table cells.** GFM splits cells on an unescaped pipe even inside backticks, so `` `mean(|x|)` `` silently adds columns and breaks the whole table's alignment. Rewrite as `\|`; detect by comparing unescaped-pipe counts per row within a table block.
- **Slugify like the renderer.** GitHub keeps underscores, strips backticks and punctuation, turns spaces into hyphens. A hand-rolled slugifier that strips `_` turns `team_review` links into 404s that look fine in the source. Resolve every TOC link against the heading set before shipping.
- **It does not collapse repeated hyphens.** `3. L1 — Object store` slugs to `3-l1--object-store` (the em dash leaves two spaces); a slugifier that collapses whitespace emits `3-l1-object-store`, every check passes, and the rendered link still dies. Prefer `: ` over `—` in any heading you link to, so no anchor depends on dash collapsing.
- **Rebuild a bounded block by heading, not by blank line.** When regenerating a TOC (or any block that ends at the next heading), scan forward to the next `#` heading; stopping at the first blank line leaves the old list in place and doubles it. Assert `len(links) == len(chapters)` afterwards — the validator prints both counts.
- **Leave meta sections unnumbered.** A front-matter chapter called `0. Corrections` fails a contiguous `1..N` check and invites `§0` citations nothing in the corpus uses; give it a bare title instead of renumbering eighteen chapters to hide an off-by-one.
- **Assert the numbering.** Contiguous chapters, contiguous ID ranges, no duplicates — check with a script; a duplicated `AC-31` is invisible until somebody cites it in a review.
- **Conversational provenance leaks.** Parts written as chat supplements carry "shall I continue with…", "continues report.md", "end of report". Left in, the merged file reads like a transcript. Replace with forward pointers; keep the real advice blocks.
- **Faithfulness claims are load-bearing.** A merged rendering is cited as if it were the source. Mark owner-requested additions and any reconstruction in the manifest, or a later reader will treat invented policy as quoted policy.
- **Write long files in chunks.** A 200 KB markdown file is assembled by write_file chunk → `cat chunk >> target`, not by one oversized write; a single 60k-token write truncates.
- **Two documents can share one label.** Before treating a citation as sourced, check that the label is unique in the corpus (`A-3` as a failure-mode matrix and as the ranking appendix); resolve by naming the file, not the label.

## Supporting files

- `scripts/validate_merged_doc.py` — structure/numbering/anchor/table/CJK validator; run it after assembly and after every editorial pass.
- `references/reference-integrity-audit.md` — what to do when the merged document cites layers, sections or invariants that exist nowhere on disk; how to build the SOURCED/PARTIAL/MISSING coverage index, copy upstream sources with verified digests, and the shape of the reconstruction document to produce when the owner asks for the missing layer itself.
