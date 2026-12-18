# Build 474 — lootbox474: the 1,285-check master gate, the 278–474 brief, the loot box, and a git-ready (not pushed) release pack

**Folder:** `lootbox474/` · **Read-only deps:** every folder 278–473. **One authorized file outside the folder:** `harness294/MASTER_BRIEF_278_474.md`. `MASTER_BRIEF_278_410.md` and `MASTER_BRIEF_278_444.md` are untouched, and V5 checks their hashes against the pre-campaign snapshot. Nothing was committed, tagged or pushed.

| file | what it does |
|---|---|
| `LOOTBOX_474.md` | The two-page arcade summary in five boxes. |
| `scripts/audit474.py` | P0. Checks git readiness of 412–474 (sizes, binaries, `.gitignore` coverage) and name-scans every new markdown file. Writes `raw/P0_git_ready_412_474.txt` and `raw/P0_namescan.txt`. It runs no git command. |
| `scripts/manifest474.py` | Writes the SHA-256 release manifest for a v4.474 tag, `raw/E3_release_manifest_v4_474.txt`. |
| `scripts/verify474.py` | Writes `raw/verify.txt` (18/18). |
| `raw/gate474/` | E1, the master gate's records: `E2_clean_gate.txt`, `E1_inner_stdout.txt`, `P0_before.tsv`, and `gate/` with one file per suite. |
| `raw/harness.txt` | SELFTEST PASSED. |

---

## The short version

1. **E1, the master gate: 1,285/1,285 live checks across 64 suites, PASSED, in 407 s (COMPUTER-ASSISTED).**

   | tier | suites | checks |
   |---|---|---|
   | Volume 4 seven suites | 1 | 230 |
   | Key 3.0–3.3, Key 4.0, Key 5.0 (`--verify --full`) | 6 | 116 + 37 + 58 = 211 |
   | per-build verifiers 416–473 (419's referee is the Key 4.0 arena) | 57 | 844 |
   | **total** | **64** | **1,285** |

   - **Archive: 7,660 files re-hashed, 0 changed, 0 new, 0 missing, 0 new `.pyc`.**
   - Both in-copy fault injections went red, and the comparer caught both of its synthetic faults.
   - The gate wrote its records to scratch (`/tmp/gate474out`) and they were copied into `raw/gate474/` only after the after-snapshot. Writing them straight into `lootbox474/` would have shown up as a dirty archive, because the gate only exempts its own folder `readonlygate472/`.
2. **P0, the name scan: 0 hits over 34 markdown files.** That covers every `.md` in 445–474 (reports, `KEY5_SPEC.md`, the paper, this report, the loot box) plus the new brief.
3. **P0, git readiness: READY.**
   - 0 files above 95 MB.
   - 0 executables (compiled binaries live in `/tmp`).
   - Three small binary files in `tankdisp435/raw/` and `parkfree467/raw/` are `.bin` and already ignored.
   - Five small pickle/numpy data files would be tracked (`sparsetape429/raw/*.pkl`, `pairchain432/raw/*_snaps.npy`, largest 291 KB). They're data, not programs. Their exact paths are listed in case you want a text-only repo.
   - What 412–474 would add to git: 64.9 MiB after `.gitignore`.
4. **E2: `harness294/MASTER_BRIEF_278_474.md`.** It has a new title and note at the top, carries sections 0–9 of the 278–444 brief verbatim (V6), and adds a new **section 10** with:
   - one catalog line per build, 445–474;
   - the benchmark upgrade table;
   - the Audit 269 placement;
   - the executable state;
   - where each build lives.
5. **E2: `LOOTBOX_474.md`**, five boxes in about 1,170 words:
   - theorems and bosses;
   - the Key 4.0 → 5.0 seam scoreboard;
   - updated #406 / half-tube / cone / Rung 3a boards;
   - surprises and falsified hunches;
   - a launch checklist and the top 3 frontier targets.

## The three commits, ready for you (not run)

`raw/P0_git_ready_412_474.txt` has the exact blocks. Run them by hand in your clone after copying the folders over, the same way as at 411:

1. `Volume 6 Arc I: Builds 412-444 (Key 3.x, Key 4.0, the woodshop mill)`, 33 folders.
2. `Volume 6 Arc II: Builds 445-468 (Key 4.1-5.0, #406 floors, tubes, beams)`, 24 folders.
3. `Volume 6 Arc III: Builds 469-474 (kin wall, mirror sieve, clean gate, seam preprint, loot box)`, 6 folders plus `harness294/MASTER_BRIEF_278_474.md`.

The tag and push lines are there too, commented out. `raw/E3_release_manifest_v4_474.txt` has SHA-256 for the headline files and all 63 reports, plus a suggested release text.

## The bytecode audit

The before-snapshot holds **103 `.pyc` entries**. They were already on disk before this campaign started and weren't made by any build in 412–474. They sit in 64 numbered folders, all older than 412, and in one unnumbered folder. None were touched, and the gate confirms 0 new ones. Every run in this campaign used `python3 -I -B` with `PYTHONDONTWRITEBYTECODE=1`. If you want them out of the repo, `.gitignore` already excludes `*.pyc` and `__pycache__/`.

## One change to 472's script

E1 needed verifiers up to 473, and 472's gate stopped at 471. So `clean_gate472.py` gained an optional last argument, `MAXBUILD` (default 471, so 472's own record replays the same). Two related fixes:
- `verify472.py`'s refusal test now points a private copy of the gate at an empty directory. Run inside a gate copy, the old test would otherwise have started a second gate.
- Its scratch-cleanup check knows when it's running inside a copy.

Both are in 472's own folder, and the gate's exemption covers exactly that folder.

## Status tags

| claim | tag |
|---|---|
| 1,285/1,285 live checks, archive untouched | COMPUTER-ASSISTED |
| 0 eponyms in every new markdown file | COMPUTER-ASSISTED (scanner + planted control) |
| git readiness READY | MEASURED (size and content probe; no git was run) |
| everything quoted in the brief and the loot box | carries its source build's own tag |

## Run it

```
cd /mnt/project-files
python3 -I -B readonlygate472/scripts/clean_gate472.py /tmp/gate474out 473   # then copy /tmp/gate474out into lootbox474/raw/gate474/
python3 -I -B lootbox474/scripts/audit474.py
python3 -I -B lootbox474/scripts/manifest474.py
python3 -I -B lootbox474/scripts/verify474.py
```
