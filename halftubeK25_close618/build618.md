# Build 618: the K = 25 half-tube is CLOSED. Every one of the 557,408,600,212 weight-25 integers is walked, and the maximum is exactly 279

**Short version.** I dug the last 946 roots, 617's whole leftover list, on 4 threads with 587's engine, unchanged. **All 946 finished inside the wall** (3,128 s of 3,300 s): **127,575,987,218 more weight-25 integers**, best survival time **264**.

Putting together every tranche (536, 587, 599, 616, 617 and this build), **all 4,255 weight-8 roots are dug, each exactly once**. Their weight-25 layers add up to **557,408,600,212 = 100.0000%** of the tree. So:

> **H_max(25) = 279, across all of ℕ (COMPUTER-ASSISTED).** No odd integer of binary weight 25 survives the 3/2 half tube for more than 279 steps, and 279 is reached. The record integer, found by 536 and never beaten, has bits
> 0 2 4 5 24 37 61 70 75 90 93 106 115 121 126 159 164 179 201 211 213 216 218 222 273.

The verifier rebuilds this cover from the six builds' own run files:
- every root appears exactly once;
- the set of roots is exactly the 4,255-root universe (536's finished roots plus 587's exact rest list);
- the TASK lines add up to the exact weight-25 total;
- the maximum over the whole tree is 279.

Folder: `halftubeK25_close618/`. Read-only deps:
- `halftubeK25_B_617/` (engine, run list)
- for the whole-tree cover: `halfk25stem_536/`, `halftubeK25_587/`, `tau90halftube599/`, `halftubeK25_A_616/`
- `reposync411/` and `harness294/`

C ran only in `/tmp/b618_w` and `/tmp/b618_verify`, both deleted. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/k25rest618.c` | Byte copy of 617's engine (= 616 = 599 = 587 = 505). |
| `scripts/p618.py` | Analysis script. |
| `scripts/verify618.py` | Verifier, with the whole-tree cover check. |
| `raw/R4_runlist_next.txt` | 617's leftover list, a byte copy. |
| `raw/E2_K25_618.txt` | The run. |
| `raw/B.txt`, `raw/B.json` | Summary and exact coverage. |
| `raw/K25_roots_done618.jsonl` | Checkpoint. |
| `raw/R5_runlist_next.txt` | Empty: nothing left. |

## The whole walk

| build | roots | weight-25 integers | best H |
|---|---|---|---|
| 536 + 587 | 1,610 | 201,590,522,396 | **279** |
| 599 | 637 | 83,430,962,975 | 269 |
| 616 | 430 | 58,401,358,422 | 256 |
| 617 | 632 | 86,409,769,201 | 262 |
| this build | 946 | 127,575,987,218 | 264 |
| **all** | **4,255 of 4,255** | **557,408,600,212 (100%)** | **279** |

The best root of this last tranche is 0 3 9 17 31 35 38 47. Its best weight-25 integer has bits

0 3 9 17 31 35 38 47 61 78 79 91 94 127 137 139 152 154 159 183 203 218 226 235 242

and survives 264 steps.

Of the 946 roots, 218 have an empty weight-25 layer. The rest pile up between 200 and 230, the same hump every tranche showed, with 25 reaching 240 or more.

## What the closure says (and the picture behind it)

The tranche bests, in run-list order, were 279, 269, 256, 262 and 264. The record came from the very first stretch of roots and nothing got within 15 of it afterward. Those early roots have their first few bits packed tight (0 2 4 5 …). Every later root starts with a wider gap, and a wider gap early costs survival steps that the remaining 17 bits can't buy back. Now that's not a guess any more: the whole tree is walked.

## Checks (verifier, `raw/verify.txt`)

- The engine and run list are byte copies of 617's.
- All 946 roots finished, none unreached.
- The TASK lines add up exactly to the weight-25 row.
- The checkpoint lines equal the TASK lines.
- Coverage is 100% exactly.
- **The whole-tree cover** across 536 + 587 + 599 + 616 + 617 + 618: 4,255 distinct roots, 0 duplicates, equal to the universe, total exactly 557,408,600,212, maximum 279.
- A fresh compile re-digs the two cheapest finished roots with at least 10⁶ leaves and gets them back exactly.
- Three planted faults each break their check.

## Next

K = 26 would be the next rung. The tree grows by about 3× per bit, so a full walk is about 1.67 trillion integers, roughly 9 hours on 4 threads at this box's pace. Probing its top stems for a first incumbent wasn't reached in this build. OPEN.

## Honest tag table

| claim | status |
|---|---|
| H_max(25) = 279 over every odd integer of binary weight 25 | COMPUTER-ASSISTED (complete exact walk) |
| best of this tranche: H = 264 | COMPUTER-ASSISTED |
| K = 26 | OPEN |
