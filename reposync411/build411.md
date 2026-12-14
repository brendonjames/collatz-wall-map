# Build 411: Volume 5 goes to the repository. 132 build reports, a 230 / 230 verifier gate, a prose-hygiene sweep, and four chaptered commits

Folder: `reposync411/` (`scripts/`, `raw/`, this file).

**Scripts:**

| Script | What it does |
|---|---|
| `scripts/p0_git_audit411.py` | Git state, plus a walk of the tree for compiled binaries (ELF / Mach-O magic bytes, `.o`, `.so`, `.dylib`, `.dSYM`), caches, and files above 25 / 45 / 95 MB. |
| `scripts/namescan411.py` | 367's name scanner, copied and widened (see E1). |
| `scripts/run_all_verifiers411.sh` | The seven-suite gate. Run from the repository root; it writes nothing and leaves no bytecode. |

**Raw:**
- `raw/P0_large_files.txt`: the large-file and binary audit.
- `raw/E1_hygiene_scan.txt`: the scan log.
- `raw/E1_build383_patch.diff` and `raw/E1_build383_prepatch.md`: the 383 patch and the pre-patch copy, kept for audit.
- `raw/E2_verifier_gate.txt`: the gate run.
- `raw/E4_commits.txt`: the commit log and pack size.

## The short version

1. **The repository was never a mirror of the build folders.** Before this build, `brendonjames/collatz-wall-map` held only `README.md` and the four volume PDFs (HEAD `c36ab1e`). The "Build 277" state was the README text and `vol4-frontier-seam-audit.pdf`, not 277 committed folders.
   - So this release is the first time any build folder enters the repository.
   - Because the README already called Builds 273–277 "Volume 4", Builds 278–411 are published as **Volume 5**. That label is the owner's call.
2. **P0: nothing near the size limits, one binary, 45 caches.**
   - The staged tree is 3,142 files and 87.7 MB. No file is above 25 MB, so nothing crosses the 45 MB warning or the 95 MB hard line.
   - Exactly one compiled executable was found: `multibinge358/scripts/cb358.bin` (ELF). It is excluded by `.gitignore` and stays on disk.
   - 45 `__pycache__/` folders, all excluded and none deleted.
   - The whole project folder (all builds, not just this push) has one file above 25 MB: `deeplean202/raw/long_K34.txt`, at 29.3 MB. It is outside Volume 5 and not pushed.
3. **E1: 0 violations on every new or synced document.** The 383 patch replaced 8 occurrences, not the 5 the brief counted (see E1). Pre-379 hits are logged read-only.
4. **E2: 230 / 230 PASSED, 0 failing suites, about 13 s.** It passes both in the project folder and inside the repository copy, which holds only Builds 278–411. So the gate is self-contained: it needs no pre-278 folder.
5. **E3:**
   - `harness294/MASTER_BRIEF_278_410.md` is new. Sections 0–7 are carried from `MASTER_BRIEF_278_388.md`, which is unchanged; §8 is new and covers 389–410.
   - `harness294/BLINDSPOT_CHALLENGE.md` gains a Build 410 sync note.
   - The root `README.md` moves from Build 277 to Volume 5.
6. **E4:** four chaptered commits, each checked for 0 tracked binaries and 0 files above 95 MB before it was made. The log and the push status are in `raw/E4_commits.txt`.

## P0. Git state, large-file audit, `.gitignore` armor

**Git state (before Build 411).**
- Branch `main`, up to date with `origin/main`.
- Five most recent commits: `c36ab1e`, `6017438`, `0e74e44` (README edits), `89b1082` (Volume 4 PDF upload) and `99c005a`.
- Remote `origin` = `https://github.com/brendonjames/collatz-wall-map`.
- The full history is 21 commits, all web-UI uploads of the README and the PDFs.

**Staging.** The 132 build folders 278–410 were copied from the project folder into the clone, along with `reposync411/`. Build 404 has no folder: the number was never used, and no report from 405 to 410 mentions it.

**Audit result (`raw/P0_large_files.txt`).**

| Check | Count |
|---|---|
| files > 25 MB | 0 |
| files > 45 MB (warning) | 0 |
| files > 95 MB (hard stop) | 0 |
| compiled executables | 1 (`multibinge358/scripts/cb358.bin`, ELF, 62,936 bytes) |
| `__pycache__/` folders | 45 |

**`.gitignore` (new, root).** It excludes:
- `__pycache__/`, `*.pyc` and `*.pyo`;
- `*.o`, `*.so`, `*.dylib`, `*.dSYM/`, `*.bin`, `*.out` and `a.out`;
- the extensionless name `multibinge358/scripts/cb358`, in case it is ever rebuilt without the suffix;
- `.DS_Store`, `*.swp` and `*~`.

Nothing that holds source, documents or data is ignored. That covers `.c`, `.h`, `.py`, `.sh`, `.md`, `.json`, `.jsonl`, `.txt`, `.log`, `.err`, `.diff`, `.gz`, `.lines`, `.time` and `.ck`. No dump above 95 MB exists, so no regenerable-dump exclusion was needed.

**Regenerating the excluded binary.** `cb358.bin` carries the format strings of `cone_binges358.c`, and both 358 engines use OpenMP:

```
gcc -O2 -fopenmp -o multibinge358/scripts/cb358.bin multibinge358/scripts/cone_binges358.c -lm
```

Both `cone_binges358.c` and `cone_binges358_b5.c` compile cleanly with that line (checked in this build). A plain `-pthread` build fails to link, because the sources call `omp_get_max_threads`.

## E1. Prose-hygiene gate

**The scanner (`scripts/namescan411.py`).** It is 367's scanner plus the following:
- **New case-insensitive stems:** the seven names on the brief's list that 367 lacked, `poisson`, `schwarz`, `feller`, `galton`, `kloosterman`, `tauberian` and `cuntz`.
- **Already present in 367's list:** `cauchy`, `markov`, `frobenius`, `holder` and `hilbert`.
- **New whole-word, case-sensitive stems:** `Ore`, `Lie` and `Watson`. Their lower-case forms ("more", "lie", "believe") are ordinary English, so a stem match would flood the log.
- **One new strip rule.** Markdown link targets `](…)` are dropped before scanning, like backticks. The README links `vol1-collatz-shop-log.pdf`, which is a file name and not prose.

**The 383 patch.** The brief counted 5 occurrences; the file had 8, on 7 lines. All 8 now read as mechanics:
- the three `super-…` forms (lines 26 and 142, twice on 142) become "over-dispersed";
- the five `near-…` / `nearly …` forms (lines 30, 152, 154, 230 and 259) become "near-unit-dispersion" or "near-unit dispersion (E[Z²] ≈ 1)".

No number changed, and no raw file was touched. The diff is `raw/E1_build383_patch.diff`, and the file now has 0 hits under the widened scanner.

**Scan results (`raw/E1_hygiene_scan.txt`).**

| Set | Files | Hits |
|---|---|---|
| `build379.md` … `build410.md` (no 404) | 31 | **0** |
| `KEY2_SPEC.md`, `SKEWRING_KEY2D_SPEC.md` | 2 | **0** |
| New / updated: `build411.md`, `MASTER_BRIEF_278_410.md`, `BLINDSPOT_CHALLENGE.md`, `README.md`, patched `build383.md` | 5 | **0** |
| Legacy, read-only: `build278.md` … `build378.md` | 101 | 220 hits in 39 files (logged, not edited) |

The legacy hits are mostly names that the 367 list already carried: the tube point name (66), the stat-mech weight (26), the problem's own name (24), and the frequency-transform names (27). The brief keeps old archive files untouched, so they stay as they are. They are listed in full in the scan log for a future pass.

## E2. The 230 / 230 verifier gate

```
harness294/blindspot_harness.py --selftest                 32/32   0.7s  OK
xray322/universal_seam.py --verify                         45/45   2.6s  OK
threeswitch335/scripts/verify_threeswitch.py --verify      50/50   2.7s  OK
skewspec356/scripts/skew_adic.py --verify                  35/35   1.5s  OK
partypooper367/shtuka_gauntlet.py --verify                 20/20   0.5s  OK
key2audit400/scripts/key2_scoreboard.py --verify           24/24   4.1s  OK
skewring410/scripts/skewring_key2d.py --verify             24/24   0.8s  OK
GATE: 230 / 230 PASSED, failing suites: 0        (13.1 s wall, Python 3.13)
```

Every suite exits 0 and prints its own total, with one exception: the blindspot harness's `--selftest` prints `SELFTEST PASSED` and no count. For that suite the gate counts its `[ok]` lines (32), requires the `SELFTEST PASSED` line, and requires no `[fail]` line.

The gate runs with `PYTHONDONTWRITEBYTECODE=1` and leaves no new cache. It ran a second time inside the repository clone, after staging, and gave the same 230 / 230.

## E3. Brief, challenge, landing page

- **`harness294/MASTER_BRIEF_278_410.md`.** The new §8 holds:
  - one catalog entry per build, 389–410;
  - a benchmark-upgrade table;
  - the Audit 269 placement of every build;
  - the executable state.

  Both addenda are folded in. One is 399's co-weight 11 tree, whose coverage walk is COMPLETE, so wt₃(2ⁿ) ≤ D − 12. The other is 403's d = 11 cap, so 98.84% of units are below 0.89276.
- **`harness294/BLINDSPOT_CHALLENGE.md`.** A Build 410 sync note gives the current Rung 3 targets and the new do-not-resubmit list for Rungs 4–5:
  - the Overlap Wall;
  - the ℤ[1/3] countdown;
  - the key scores;
  - the cycle-oracle size link;
  - the loop tax;
  - the 3-bit chink.
- **`README.md`.** It now covers:
  - the five-volume map;
  - the trophy table;
  - the no-go wall and key-evolution tables;
  - the one-command gate;
  - the repository layout.

  The inherited prose was rewritten in mechanics-only terms. The two problems are named by what they ask, and the Volume 3–4 blurbs are rephrased. The old landing page broke off mid-sentence ("Builds 265 & 2"); the loop-length line is completed from the reports as Builds 265 & 268.

## E4. Chaptered commits

| Commit | Contents |
|---|---|
| 1 | Volume 5 Arc I, Builds 278–335: foundations, sparse cones, the (4/9, 5/9) and 3/2 tubes, the universal seam and three-switch specs; plus `.gitignore` |
| 2 | Arc II, 336–367: all-base window potentials, skew-adic v1 (347–356), Rung 3a 0.8978, the arithmetic-geometry gauntlet (364–367) |
| 3 | Arc III, 368–398: carry jump, age renewal, the 379–388 skew and sparse-half arc, four-bit weight 3, 70-digit c_closed, gauntlet closures 394–398 |
| 4 | Arc IV, 399–411: co-weight 11, Key 2.0 + spec, the Overlap Wall, wt ≥ 48, TV₃, headroom, neighbour packing, Key 2D + spec, the new master brief and challenge sync, the README, `reposync411/` |

`harness294/` is created in commit 1 with its pre-411 contents. The two harness files changed by this build (`MASTER_BRIEF_278_410.md`, `BLINDSPOT_CHALLENGE.md`) land in commit 4, and `discrepancy383/` lands already patched in commit 3.

Before each commit, `git diff --cached` was checked for 0 binaries and 0 files above 95 MB. No history was rewritten and nothing was force-pushed.

## Controls

- **Harness selftest:** inside the gate, 32 / 32.
- **Name scan:** clean on every new or synced document.
- **Raw data:** no raw file was deleted or edited. The only edit outside `reposync411/` and the three authorized harness / root files is the prose patch to `build383.md`.
