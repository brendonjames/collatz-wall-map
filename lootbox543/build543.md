# Build 543: the loot box for 505–543. A 240,000-character campaign brief, thirty-nine reports in one bundle, a two-page loot box, and a git-ready audit with nothing committed

Folder: `lootbox543/`. Contents: `scripts/`, `raw/`, `LOOTBOX_543.md`, `WRITEUPS_505_543.md` and this file.

**Read-only deps used:** every folder 278–542 (reports, verifier summaries and the gate record), `harness294/MASTER_BRIEF_278_504.md` (carried forward verbatim), `lootbox504/` (its four scripts as templates), `reposync411/`, `harness294/`.

**The one authorized write outside this folder** is `harness294/MASTER_BRIEF_278_543.md`. Every earlier brief is untouched, and V1 checks that against the 542 gate's snapshot hashes. No `git` command was run. There's no `.git` in the project, and the commit commands are printed for you, not executed.

| file | what it does |
|---|---|
| `scripts/brief543.py` | Writes the new brief: 278–504 verbatim (sections 0–11), then section 12 from `raw/sec12_template.md`. The gate totals, the verifier counts and the B = 67 census are filled from the archive, never typed. |
| `scripts/writeups543.py` | Bundles every report 505–543 verbatim, in order, into `WRITEUPS_505_543.md`. |
| `scripts/audit543.py` | P0: git readiness of 505–543, the name scan of every new `.md`/`.tex` plus the brief, and the SHA-256 manifest for a Zenodo v3 upload. |
| `scripts/verify543.py` | 18 checks. Writes `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`. |
| `LOOTBOX_543.md` | Five boxes, about 900 words. |

---

## What's in the box

1. **`harness294/MASTER_BRIEF_278_543.md`.** Sections 0–11 are carried forward byte for byte. The new section 12 has:
   - one catalog line per build 505–543, each with its verifier count;
   - a 16-row benchmark-upgrade table;
   - the Audit 269 placement;
   - the executable state;
   - the where-table.

   The headline sentence is the honest one: no build broke the wall. 507's own section 12 (505–507) is superseded by this one, and its file is kept unchanged.

2. **`WRITEUPS_505_543.md`.** All 39 reports, 505 through 543, verbatim and in order. None is absent: 507 and 511–513 are in the archive and are included.

3. **`LOOTBOX_543.md`.** Five boxes:
   - new theorems and closures;
   - the Key 6.0 → 7.0 scoreboard;
   - the #406 / half-tube / cone / beam benchmarks;
   - surprises (the beam that doubled and gained nothing, the ladder that wasn't sparse, the supercritical lineage);
   - the Zenodo v3 note with the top three frontier targets.

4. **P0 audit (`raw/P0_git_ready_505_543.txt`).** 39 folders, 1,191 files, 207.0 MiB. There are 0 files above 95 MB, 0 `.pyc` and 0 stray executables, so the verdict is **READY**. Five release artefacts would be tracked: 507's PDF and its four supplement zips, 182.2 MB together and each under 95 MB. They're listed with optional `.gitignore` lines; Git LFS or leaving them out is your call. Three chaptered `git add` / `git commit` blocks (Arc I 505–521, Arc II 522–539, Arc III 540–543 plus the brief) are printed for you to run by hand.

5. **Name scan (`raw/P0_namescan.txt`).** 52 files (every `.md` and `.tex` in 505–543, `raw/` excluded, plus the new brief): **NAME SCAN CLEAN**. The first pass flagged one common English word for an unfilled slot in two of my reports, because the scanner reads a surname inside it. I reworded both. No eponym was involved, and nothing in 505–540 by earlier builds was touched.

6. **Manifest (`raw/E3_zenodo_v3_manifest.txt`).** SHA-256 of 14 headline files (the v3 paper and its `.md`, v2, both referees, the atlas and its checker, the gate, the brief, this loot box and the write-ups, the scanner and the harness) plus all 39 reports 505–543. It names the author and both DOIs. Nothing was uploaded.

## Checks (`scripts/verify543.py`, 18/18)

| id | what |
|---|---|
| V1 | every earlier brief byte-identical to its 542-snapshot hash |
| V2 | 278–504 carried verbatim |
| V3–V4 | 39 catalog entries in order; the where-table folders exist |
| V5 | the gate numbers are the gate's own, with no unfilled marker left |
| V6 | every catalog entry quotes its build's own all-PASS verifier count |
| V7–V8 | five boxes in order; at most 1,300 words; the gate total quoted |
| V9–V10 | name scan clean; planted eponyms caught |
| V11 | git audit READY; no `.git` |
| V12–V13 | the manifest re-hashes clean; a flipped hex digit fails |
| V14 | write-ups verbatim, in order |
| V15 | the only new file in `harness294/` since the gate is the authorized brief |
| V16–V18 | harness self-test, CLI name scan, no bytecode |

## Claims

| claim | tag |
|---|---|
| The brief carries 278–504 verbatim, and section 12 reads every number off the archive | COMPUTER-ASSISTED (V2, V5, V6) |
| 505–543 is git-ready: no stray executable, no file above 95 MB, no bytecode | COMPUTER-ASSISTED |
| Name scan clean across every new `.md`/`.tex` and the brief | COMPUTER-ASSISTED |
| Nothing committed, pushed or uploaded | by construction |
