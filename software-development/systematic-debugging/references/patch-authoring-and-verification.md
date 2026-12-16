# Authoring a patch that survives review

For the half of debugging that starts once the root cause is known: turning it into a change someone else can apply,
read and revert. Command-first; every step is cheap and every step has a failure mode that costs an hour later.

## 1. Pin the tree before you touch it

**First prove which tree this is.** Legacy projects get copied around under near-identical names, and a copy can be a
different generation of the code (a thousand files and one uncaught exception away from the deployed one). Before
auditing a claim or writing a patch, identify the copy:

```bash
wc -l <repo>/<cited path>                 # line count is a cheap fingerprint
find <repo> -name '<file the claim cites>' # a cited view that is absent = another generation
diff -rq <copy-a> <copy-b> | wc -l         # how far apart are the candidates?
```

When the copies disagree, ask the owner which one is deployed — do not pick the newer-looking name. Record the identity
(length, the file that only exists here, the SHA) in the write-up next to the patch result; that line is what makes the
verdict checkable later.

```bash
git -C <repo> rev-parse HEAD
git -C <repo> status --porcelain        # dirty tree = your diff will not be reproducible
```

Record the SHA in the write-up. A patch reviewed against "main" is unreviewable a week later; a patch reviewed against
`<sha>` is a fact.

## 2. Generate the diff; never compose it by hand

Hand-written `@@ -474,42 +474,51 @@` headers are guesses. Let git compute them:

```bash
SCRATCH=$(mktemp -d)                      # see §6: never reuse a scratch repo on Windows
mkdir -p "$SCRATCH/$(dirname <path/in/repo>)"
cp <repo>/<path/in/repo> "$SCRATCH/<path/in/repo>"
git -C "$SCRATCH" init -q
git -C "$SCRATCH" add -A && git -C "$SCRATCH" commit -qm base
# ... edit "$SCRATCH/<path/in/repo>" (see §3) ...
git -C "$SCRATCH" diff --unified=3 > /tmp/fix.patch
```

Then, in the same scratch repo:

```bash
git -C "$SCRATCH" checkout -- .        # back to the base
git -C "$SCRATCH" apply --check /tmp/fix.patch   # must be silent
git -C "$SCRATCH" apply /tmp/fix.patch
<lint command> "$SCRATCH/<path/in/repo>"
```

`git apply --check` worth its salt: it fails in milliseconds on a stale context line, which is exactly the failure a
reviewer would otherwise discover after a preview branch was built from nothing.

## 3. Exact-string edits in legacy files

- **CRLF.** Decode as UTF-8, `replace("\r\n", "\n")`, patch, then write back `replace("\n", "\r\n")`. A `\n`-only
  anchor silently matches nothing in a CRLF file.
- **Unique anchors.** Include the neighbouring block (the preceding `return`, the following `else{`). `assert s.count(old) == 1`
  before every replacement — the same six-line error block usually appears in two or three methods of the class.
- **One edit, one assert.** Five small asserted substitutions are reviewable; one regex sweep is not.
- **Recheck the shape.** Wrapping a block in `try {` … `} catch` without reindenting is legal and intentional; say so in a
  comment so the next reader does not "fix" the indentation and lose the diff.

## 4. Verify, in this order

| Order | Check | Failure it catches |
|---|---|---|
| 1 | `git apply --check` on a clean copy | stale/absent context — the fix targets another tree |
| 2 | lint (`php -l`, `py_compile`, `go vet`, `tsc --noEmit`) | syntax from a botched edit |
| 3 | reproduction before/after | the fix does not change the reported behaviour |
| 4 | the project's own suite | regressions outside the touched path |

Lint output is noisy on purpose-built-old code: a PHP 8.x `php -l` on a PHP 7 codebase prints deprecation notices for
pre-existing signatures. Judge by exit code and the `No syntax errors detected` line, not by "output was empty".

## 5. The reproduction pair is the proof

The patch is only half the deliverable; the other half is a harness that shows the same request failing before and
succeeding (or failing cleanly) after. Shape that works for a legacy web app:

```
repro/
  docker-compose.yml     app runtime + database; mount a COPY of the tree (init scripts write into it)
  config/<db>.php        override mounted read-only over the repo's config — repos often hardcode a production DSN
  fixtures/*.json        one test identity, one captured request payload
  seed.php               UPDATE an existing row (password hash, status, the field under test) — never INSERT a user
  replay.php             login -> POST the captured payload -> assert status/JSON, exit 0/1
  run.sh up|before|after|happy|logs
```

Rules that make it trustworthy:

- **Seed mutates, never creates.** The failure must reproduce on data shaped like production; fabricating a user hides
  the schema assumptions you do not know.
- **Capture the real payload** (browser network tab, HAR, log line) rather than reconstructing it from the code.
- **Assert the symptom, not "no crash":** before = the exact status/body the report shows, after = the message a user
  can act on.
- **Three named states** beat one: `bug` (guard missing), `ok` (happy path), and the branch the guard protects.
- If Docker is unavailable where you are working, say so: "lint-clean, compose parses, never executed" is an honest
  status; "verified" is not.

## 6. Platform notes that cost real time

- **Windows: git object files are read-only.** `shutil.rmtree()` on a scratch repo raises `PermissionError`; create a
  fresh directory per attempt instead of trying to clean the old one.
- Pass native binaries (`php.exe`, `git.exe`, `node.exe`) forward-slash native paths (`C:/...`), not MSYS `/c/...` —
  path translation is off for them even though `cd /c/...` works in the shell.
- Put scratch files under the agent scratch directory, not a bare `/tmp`, when a native tool must read them.

## 7. What the write-up must contain

Six headings, in this order: **why** (the defect, with file:line), **what the patch does** (numbered), **what it
deliberately does not do** (the follow-ups you refused to smuggle in), **how to verify** (the exact harness commands and
the expected before/after), **risk and rollback** (blast radius, revert command), and **reviewer note** (what this patch
contradicts in any earlier proposal, and why).
