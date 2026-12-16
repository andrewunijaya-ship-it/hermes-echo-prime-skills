#!/usr/bin/env python3
"""Validate a merged markdown document: structure, numbering, anchors, tables.

Usage:
    python validate_merged_doc.py FILE
        [--chapter-pattern '^#{2,6}\s+(\d+)\.\s']
        [--id-pattern 'AC-(\d+)']
        [--no-cjk]
        [--max-report 20]

Checks (all cheap, all have failed in practice)
  1. code fences balanced, and no heading-like line inside a fence
  2. chapters form a contiguous 1..N sequence (group 1 of --chapter-pattern)
  3. no duplicate headings
  4. every in-document link ( - [x](#slug) ) resolves to a heading slug, GitHub rules
  5. table blocks have equal unescaped-pipe counts per row (catches `|x|` inside code spans)
  6. optional: an ID set (--id-pattern) is contiguous and duplicate-free
  7. optional: no CJK characters left in a translated document

Exit status 0 = pass, 1 = findings printed.
"""

import argparse
import re
import sys
import unicodedata


def slugify(text: str) -> str:
    t = text.lower().replace("`", "")
    t = re.sub(r"[^\w\s-]", "", t)
    return re.sub(r"\s+", "-", t.strip())


def strip_code_spans(line: str) -> str:
    return re.sub(r"`[^`]*`", "", line)


def count_unescaped_pipes(line: str) -> int:
    # remove escaped pipes, then blank out code spans before counting
    s = line.replace("\\|", "")
    s = strip_code_spans(s)
    return s.count("|")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--chapter-pattern", default=r"^#{2,6}\s+(\d+)\.\s")
    ap.add_argument("--id-pattern", default=None)
    ap.add_argument("--no-cjk", action="store_true")
    ap.add_argument("--max-report", type=int, default=20)
    args = ap.parse_args()

    text = open(args.path, encoding="utf-8").read()
    lines = text.splitlines()
    problems = []

    # 1. fences
    in_fence = False
    fences = 0
    headings_in_fence = []
    for i, ln in enumerate(lines, 1):
        if ln.lstrip().startswith("```"):
            fences += 1
            in_fence = not in_fence
            continue
        if in_fence and re.match(r"^#{1,6}\s", ln):
            headings_in_fence.append(i)
    if fences % 2:
        problems.append(f"fences unbalanced ({fences} fence markers)")
    if headings_in_fence:
        problems.append(
            f"{len(headings_in_fence)} heading-like line(s) inside fences at {headings_in_fence[:5]}"
        )

    # 2. chapters
    chap = re.compile(args.chapter_pattern)
    numbers = [int(m.group(1)) for m in (chap.match(ln) for ln in lines) if m]
    if numbers:
        expected = list(range(1, len(numbers) + 1))
        if numbers != expected:
            dup = sorted({n for n in numbers if numbers.count(n) > 1})
            problems.append(
                f"chapter numbering not contiguous 1..{len(numbers)}: "
                f"min={min(numbers)} max={max(numbers)} duplicates={dup[:5]}"
            )

    # 3. duplicate headings
    heads = [ln for ln in lines if re.match(r"^#{2,6}\s", ln)]
    dup_heads = sorted({h for h in heads if heads.count(h) > 1})
    if dup_heads:
        problems.append(f"duplicate headings: {[h[:60] for h in dup_heads[:5]]}")

    # 4. anchors
    slugs = {slugify(re.sub(r"^#{2,6}\s+", "", h)) for h in heads}
    links = re.findall(r"^\s*-\s*\[[^\]]*\]\(#([^)]+)\)\s*$", text, re.M)
    unresolved = [a for a in links if a not in slugs]
    if unresolved:
        problems.append(f"{len(unresolved)}/{len(links)} TOC link(s) do not resolve: {unresolved[:5]}")

    # 5. table blocks
    prev = 0
    for i, ln in enumerate(lines, 1):
        if ln.startswith("|"):
            n = count_unescaped_pipes(ln)
            if prev and n != prev:
                problems.append(
                    f"line {i}: table row has {n} cell separators, previous row {prev} "
                    f"(unescaped '|' inside a code span?)"
                )
            prev = n
        else:
            prev = 0

    # 6. ID set
    if args.id_pattern:
        ids = [int(m.group(1)) for m in re.finditer(args.id_pattern, text)]
        if ids:
            missing = sorted(set(range(min(ids), max(ids) + 1)) - set(ids))
            dup = sorted({n for n in ids if ids.count(n) > 1})
            if missing:
                problems.append(f"ID set gaps in {min(ids)}..{max(ids)}: {missing[:10]}")
            if dup:
                problems.append(f"duplicate IDs: {dup[:10]}")
            print(f"ids: {len(ids)} occurrences, range {min(ids)}..{max(ids)}")

    # 7. CJK residue
    if not args.no_cjk:
        cjk = [(i, ln) for i, ln in enumerate(lines, 1)
               if re.search(r"[\u4e00-\u9fff]", ln)]
        if cjk:
            problems.append(f"{len(cjk)} line(s) still contain CJK, first at line {cjk[0][0]}")

    print(f"file: {args.path}")
    print(f"lines: {len(lines)}  headings: {len(heads)}  chapters: {len(numbers)}  "
          f"toc links: {len(links)}  fences: {fences}")
    if problems:
        print(f"FAIL ({len(problems)} finding(s))")
        for p in problems[: args.max_report]:
            print("  -", p)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
