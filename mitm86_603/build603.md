# Build 603: a quarter of the window to y < 2^170, and the plateau cracks

**Short version: the same K0 = 68 W-chart cube join as 571, opened to W < 2^168 (y < 2^170), ran on 1,024 of its 4,096 low chunks before the build's wall. That quarter alone turned up a start with free run 85:**

**y = 324870967240229926118287643148236746999934385620759** (log2 167.796)

**It sits in the shell e = 56 ([2^165, 2^168)), so R_max(56) ≥ 85 − 56 = 29.** The flat R_max = 26 that held for the four shells e = 52..55 does not extend to a fifth: the ceiling jumps by at least 3 in one shell. Since 571 certified that nothing below 2^167 has free run 84, we get the bracket **2^167 < m_84 ≤ m_85 ≤ y** (log2 between 167 and 167.796). Whether this y is the exact m_84 and m_85 needs the other three quarters of the window, so the exact values are **OPEN**, with a resume path below.

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`), including four planted faults.

Folder: `mitm86_603/`. Read-only deps: `mitm84_571/` (its engine, driver and corner list), `reposync411/`, `harness294/`. Nothing outside this folder was written. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, C ran only in `/tmp/b603_w` (deleted before the gate), and nothing was committed.

| file | what it does |
|---|---|
| `scripts/mitm603.c` | Byte copy of `mitm571.c` (256-bit packed join, in-engine free-run filter, low-chunk ranges). Compiled in `/tmp/b603_w`. |
| `scripts/ladder603.py` | Byte copy of `ladder571.py`: checkpointed ranges, every returned corner re-checked in big integers, merge of whatever ranges finished. |
| `scripts/p603.py` | `p571.py` reworked for a partial window: chunk-restricted 571 cross-check, records as upper bounds, shell lower bounds, the deepest walk written out. |
| `scripts/verify603.py` | Fresh-code verifier with planted faults. |
| `raw/ladder168.log` | Per-range wall time, output hash and histogram; ends with the wall line. |
| `raw/scr/K68_BW168_c*_*.txt.gz` | The raw engine output of the 4 finished ranges, kept so a later build can resume with the 12 missing ranges and merge. |
| `raw/window_fr76.json.gz` | All 65,444 corners found with free run ≥ 76 (W, y, mask, free run). |
| `raw/A.txt`, `raw/A.json` | The analysis. |

---

## A0. The run (COMPUTER-ASSISTED, partial)

Same cut as 570/571: n = 201 bits, high half 2^30, low half 2^37 cut into 4,096 chunks, run as 16 ranges of 256 chunks. Only the window moved, from W < 2^165 to W < 2^168. A range now takes 559 to 677 s instead of 571's 228 s, because the window is 8 times wider and the join does more work per bucket. The engine holds about 9.8 GB, so only one range runs at a time. Four ranges (chunks 0..1023) finished in 40 minutes; the driver was stopped at the wall and then re-run with a zero wall, which only merges finished ranges and logs `WALL before range 1024..1280`.

The chunks cut the low-half masks, not the size of y, so a finished chunk set is a fair random-looking quarter of the whole window, not a smaller window. The counts show exactly that:

| free run ≥ | 68 | 70 | 72 | 74 | 76 | 78 | 80 | 82 | 83 | 84 | 85 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| found (quarter window) | 4,295,015,851 | 268,427,797 | 16,770,949 | 1,048,510 | 65,444 | 4,020 | 236 | 19 | 5 | 1 | 1 |
| one-in-four-per-step forecast 2^32 / 4^(K−68) | 4,294,967,296 | 268,435,456 | 16,777,216 | 1,048,576 | 65,536 | 4,096 | 256 | 16 | 4 | 1 | 0.25 |

The total is 2^32 times 1.0000113. One quarter of a window with 2^170 starts, thinned by 4^68: the forecast is dead on for twelve rungs. The rung at 85 is a 1-in-4 draw that came up. 0 driver re-check failures; the ghost W = 0 was met once (first range) and set aside.

## A1. Every corner re-checked (COMPUTER-ASSISTED)

All 65,444 corners with free run ≥ 76 were re-checked in big integers by the driver (window, cube membership of the mask, W-chart word, free run) and again by `p603.py` (free run of y = 4W − 5 from scratch). The verifier does the four-way check a third time with its own code, and also checks each corner's mask lands in a finished chunk.

## A2. Cross-check against 571 (COMPUTER-ASSISTED)

The chunk of a corner can be read straight off its mask: the low half is mask bits 0..36, and the chunk is the top 12 of those bits. So restrict 571's archived list (y < 2^167, free run ≥ 76) to the 1,024 finished chunks and compare: **8,250 corners there, 8,250 here, the same integers.** Two different window sizes, two different runs, one bit-for-bit agreement on the overlap.

The archived records m_79..m_83 sit in chunks too. Only m_80 = 2106999183731452544743782705174244712667483734007 falls in a finished chunk, and it is re-found. The other four are in chunks this build did not reach, and none of the found starts with free run ≥ K lies below the archived m_K, so nothing contradicts the archive.

## A3. The new rung (PROVED for the witness, OPEN for minimality)

The witness y above has free run exactly 85. That is a finite exact walk anyone can redo: the residues of y mod 8 along its 86 steps are

`73337377333777733733733733373773773337777773373773777373373337373337377373737337373372`

Every one of the first 85 is 3 or 7, so the walk stays in the y = 3 mod 4 lane for 85 steps; the 86th residue is 2, so it leaves. The walk is a plain exact computation, tagged PROVED.

Put it together with 571 (no free run 84 below 2^167, COMPUTER-ASSISTED):

* 2^167 < m_84 ≤ y and 2^167 < m_85 ≤ y, with y ≈ 2^167.796.
* The best free-run-83 start found in this quarter is the same y. The archived m_83 ≈ 2^166.33 is smaller and stands.
* No found start has free run 86, so nothing is said about m_86.

Is y the true m_84? The forecast says a full y < 2^170 window should hold about 4 starts with free run ≥ 84, and about 1 with ≥ 85. One of them is already in hand. A smaller free-run-84 start in the unsearched three quarters is quite possible: the chance that the least of about 4 random draws under 2^170 lands above 2^167.8 is not small, but neither is the chance it lands below. That is HEURISTIC; only the full window settles it.

## A4. The shell ceiling breaks (PROVED as a lower bound)

R_max(e) is the most a start in the shell [8^(e−1), 8^e) can overshoot its own size in free run. It sat at 26 for e = 52, 53, 54, 55. This build:

| e | shell | best free run found | bound |
|---|---|---|---|
| 56 | [2^165, 2^168) | 85 | **R_max(56) ≥ 29**, C(56) ≥ 85 |
| 57 | [2^168, 2^171), only up to 2^170 searched | 83 | R_max(57) ≥ 26 |

A found start is a real start, so these are honest lower bounds even on a partial window. The flat stretch was a run of shells where the best start happened to overshoot by the same amount; it was not a wall. In the one-in-four picture each shell holds about 2^(3e) / 4^K starts with free run K, so the best overshoot in a shell drifts like a random record and should wobble by a few either way from shell to shell. Four 26's in a row was the coincidence; a 29 is the wobble showing up. (Shape of the wobble: HEURISTIC.)

## OPEN, and how to resume

* The 12 missing ranges are chunks 1024..4095. Resume: compile `scripts/mitm603.c` in a fresh `/tmp/b<N>_w` with `gcc -O3 -march=native -fopenmp`, unpack `raw/scr/*.gz` into the scratch folder (the driver skips any range whose file exists), and run `ladder603.py ENGINE 168 68 76 16 SCRATCH LOG OUT` with a wall of about 7,500 s on 4 threads (about 10 minutes per range). Then rerun `p603.py`; with a complete window it prints exact m_84, m_85 and C(56), R_max(56).
* Exact m_84 and m_85: OPEN (bracketed above).
* Exact R_max(56): OPEN, at least 29.

## Gate

`verify603.py`: window accounting, four-way corner re-check, chunk-restricted 571 cross-check recounted, the archived records re-found exactly where their chunk was searched, the witness and the shell bound, the walk re-done, four planted faults (moved witness, flipped mask bit, an extra chunk claimed as finished, a dropped corner), controls C1–C4, harness selftest, name scan, hygiene. Exit gate in `raw/exitgate.txt`.
