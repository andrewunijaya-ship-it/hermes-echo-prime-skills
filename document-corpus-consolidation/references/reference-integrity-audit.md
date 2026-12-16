# Reference-integrity audit: citations with nothing behind them

A merged or derived document often cites a layer below itself — `L1`–`L6`, `A-1`…`A-4.8`, `§2.A`…`§2.G`, `§5A.3`, invariants `I1`…`I18`, or plain "defined earlier". Those citations usually resolve to nothing on disk, because the base design lived in a conversation that was never saved. Treat that as a finding to establish, never as a gap to fill silently.

## 1. Inventory the citations

Count occurrences per family before judging severity — the count is the argument for doing the work:

```bash
python - <<'PY'
import re, collections
p = "REPORT.md"
t = open(p, encoding="utf-8").read()
for name, pat in {
    "L1..L6": r"\bL[1-6]\b",
    "A-n":    r"\bA-\d(\.\d)?\b",
    "2.A..2.G": r"\b2\.[A-G]\b",
    "5A.3":   r"§?5A\.3",
    "I1..I18": r"\bI\d{1,2}\b",
    "circular": r"defined earlier",
}.items():
    hits = re.findall(pat, t)
    print(f"{name}: {len(hits)} {sorted(set(hits))[:12]}")
PY
```

## 2. Distinguish self-reference from a source

`grep -rn` the symbol across the project tree **and** the candidate upstream roots (the corpus origin directory, `Documents/`, sibling repos). A hit inside the same document is self-reference: "defined earlier" that points at the document's own §2 is circular, and must be labelled `SELF`, not `MISSING`. A hit only inside a *truncated* older merge is not a source either.

Watch for **label collisions**: one label, two documents (`A-3` as a combined failure-mode matrix and as a job-ranking appendix; `L3` as "bus" in one doc and "bus + queue + firewall" in another). Two meanings behind one label is how a citation silently resolves to the wrong contract — record it in the index rather than picking one.

## 3. Copy the surviving sources, do not rewrite them

- `mkdir -p <source>/base`, copy **byte-identical** with a number prefix that fixes reading order (`01-six-layer-architecture.md`, `02-reference-architecture.md`, …). No reformatting, no "small fixes".
- Verify both sides: `sha256sum origin/*` vs `sha256sum base/*` — identical strings, recorded in the index. A copy nobody verified is hearsay.
- Keep them in the corpus directory next to the frozen parts, not in a scratch folder the next session will not find.
- **Check each copy for truncation before quoting.** A file that ends mid-sentence, mid-list or mid-table-row is cut, not terse: a failure matrix stopping at `| 1st ADMIT, 2nd` is the only surviving copy of that table, and the body of the document never follows. Reconstruct the missing rows from the rules in the surrounding sections and mark them `RECONSTRUCTED` — do not present a rebuilt table as the source's own.

## 4. Write the index that makes the citations resolve

`base/INDEX.md` needs, in this order:

1. **Why the folder exists** — one paragraph: the report cites a layer it does not contain.
2. **Provenance table** — copy | origin path | bytes | sha256 (identical both sides).
3. **What each file covers / does not cover** — the "does not cover" column is what stops someone citing `02` for L4 when `02` stops at L3.
4. **Coverage matrix** — reference | uses | where defined | `SOURCED` / `PARTIAL` / `MISSING`. `PARTIAL` is the honest middle: the label exists somewhere with less depth than the citation assumes (a routing table is not a router contract).
5. **Label collisions** (see §2).
6. **What a reconstruction would have to be** — split three ways: can be assembled verbatim; must be *designed* (name the field-level questions the owner has to rule on: what is compensatable, what the approval hash covers); must be written from scratch (holes in an invariant catalogue that nothing references).

## 5. Report, and never launder a reconstruction

Close with the option ladder, cheapest first: (a) mechanical assembly of what exists, verbatim; (b) assembly plus designed gaps, each marked `RECONSTRUCTED — not in the corpus`; (c) stubs that list the fields the citing document already assumes, so the citations stop dangling without pretending the design is settled.

Any content invented to fill a gap carries the marker in the file *and* in the manifest. The failure mode this reference exists to prevent: the derived document is later quoted as if it re-stated a source that never existed.

## 6. The reconstruction document itself

When the owner asks for the missing layer as a deliverable ("correct it, give me the md file"), the output is one document with the seams visible, not a pile of audit notes. Shape that works, in order:

1. **Status legend at the top** — `SOURCED` / `PARTIAL` / `RECONSTRUCTED` / `POLICY`, defined once, with an explicit instruction not to cite a `RECONSTRUCTED` section as a quotation.
2. **Corrections register first**, one row per conflict: what each source says | how this document resolves it. It is the section that earns trust — the reader sees the seams before trusting a line, and it stops you from silently picking a side.
3. **A source line per section** (`SOURCED` — `02 §3`, `01 §II L2`). Every claim traceable to a file, or the new document is just another unsourced layer.
4. **Number chapters in the citing document's own namespace** (`L1`–`L6`, `A-1`, `2.A`) so a reader jumps from citation to definition with no translation table.
5. **Resolve label collisions by folding, not by minting a label.** A duplicated `A-3` becomes a subsection of the appendix that owns it (`A-1.6`), not `A-5`: a new letter is one more dangling citation later.
6. **Coverage table near the end** — cited as | resolves to | status, including the rows that stay `RESERVED`, so a future reader knows the hole is deliberate.
7. **Open questions, each with a cheap default.** Anything not derivable from the sources becomes a numbered question with why it matters and a default if the owner does not want to decide. Inventing an answer converts a question into a false quotation; leaving it as prose means nobody rules on it.

Keep the citing document's chapter and ID numbering intact while writing it (re-read it, add nothing) and put a one-line pointer to the new file in its front matter, so the citation and the definition find each other.
