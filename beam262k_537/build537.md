# Build 537: the beam twice as wide finds exactly the same top seed. Width is saturated at K = 150, 15 mid-ladder floors are new, and the B₃,₂ cone at B = 67 is exact with Tmax = 61

Folder: `beam262k_537/`. Contents: `scripts/`, `raw/` and this file.

**Read-only deps used:**

- `streambeam497/`: `cbeam497.c` (copied into `scripts/cbeam537.c`), `tree497.c` (copied unchanged into `scripts/tree537.c`), its W = 131,072 run, and its B = 33..66 table;
- `diversebeam468/`, `cbeam431/`, `lineage408/`, `foresight374/`: earlier beam runs and BEST floor files, for the envelope; `cbeam431/raw/rep1024.txt` is the replica target;
- `collatzjump345/`: `verify345.py`, run read-only with `-I -B`;
- `reposync411/`, `harness294/`.

Nothing outside `beam262k_537/` was written. Binaries were compiled to `/tmp/w536` and `/tmp/w537`. Python ran as `python3 -I -B` with bytecode writing off.

| file | what it does |
|---|---|
| `scripts/cbeam537.c` | 497's streaming beam plus **pool-free bounded top-W selection**. Each thread scores children into a 4,096-slot local buffer. A flush drops everything worse than the current W-th best (THR) in the exact (score, L1, x) order. When the global buffer passes W + threads·4,096, it is sorted exactly and cut to W. The candidate pool never exists. |
| `scripts/tree537.c` | 497's exact cone engine, unchanged: `tree B threads D capsec [first_task]`. |
| `scripts/floors537.py` | The envelope of every earlier floor (17 files), the new floors, and the per-doubling table. |
| `scripts/e2_537.py` | Combines the B = 67 head and tail runs and sets them against the record equation. |
| `scripts/verify537.py` | 19 checks. Writes `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`. |

---

## The short version

1. **Pool-free selection is exact.** At W = 1,024 the new engine reproduces 431's beam on all 146 levels, L and seed bits alike, both stored and live (COMPUTER-ASSISTED). Selection memory is now (W + 4·4,096) candidates instead of the whole pool. The run at W = 262,144 peaked at **1,066 MB**. That is under twice 497's 852 MB at half the width, but it **does not meet the 950 MB target**. What's left is the parents' exact big-integer states, not the selection. The run took 1,848 s, over the 14–18 minute guideline. It was the one beam run, and it ran beside other work.

2. **The plateau test: three doublings, and the last one bought nothing.**

   | width | L(150) | slope K = 50..150 | 100..150 | 125..150 |
   |---|---|---|---|---|
   | 32,768 (431) | 23,203 | 160.8 | 161.4 | 159.6 |
   | 65,536 (468) | 23,264 | 160.8 | 162.2 | 161.1 |
   | 131,072 (497) | 23,379 | 161.8 | 160.8 | 161.2 |
   | **262,144 (537)** | **23,379** | 161.8 | 160.8 | 161.2 |

   The gains in L(150) per doubling are **61, 115, 0**. From K = 136 to K = 150 the wider beam holds *the very same seeds* as 497. It is never below 497 at any K (COMPUTER-ASSISTED). The late slope sits at 161 ± 1 on every window. So yes, flat across three doublings, and in the strongest form: the champion lineage at the top is a fixed point of the width. Read loosely, the beam's *score* has found its favourite family, and extra width only explores the tail of that ranking.

3. **15 new floors, K = 28..135, all certified.** The wider beam does beat the old envelope in the middle of the ladder, by +4 to +119 steps (the +119 is at K = 114). `verify345.py` walks every one in exact integers: **ALL OK** on all 15 (COMPUTER-ASSISTED). At 10 levels the wider beam is below the best earlier floor, set by one of the earlier runs in the envelope. Those floors stand.

4. **The cone at B = 67 is exact: Tmax(67) = 61.** It ran as a head run capped at 900 s, which skipped 340,638 of the 1,128,448 frontier tasks, plus a tail run from task 787,810 = tasks − skipped, which finished in 380 s. Together they cover 153,572,091,086 nodes in 1,280 s (COMPUTER-ASSISTED). The champion is still 61,454,877,920,834,717,463, B = 66's own seed. The record equation predicts T\*(67) = **60.26**, so the gap is **+0.74**. The mean gap over every exact box B = 33..67 is −0.026 (MEASURED). Node growth from 66 to 67 was 1.593×, a bit above 497's 1.518 price.

## How the selection works, in shop terms

Before: every parent spat out all of its children into one giant pool, then the pool was sorted and cut to W. At W = 262,144 that pool is about 38 million candidates.

Now: each thread keeps a small bucket. When the bucket fills, it pours into a shared trough, but only the candidates better than the trough's current "W-th best" line get in. When the trough overflows, it's sorted exactly, cut to W, and the line moves up. The line only ever rises, so nothing that would have made the final top W is ever thrown away. That's why the W = 1,024 replica is bit-exact.

## The checks (`scripts/verify537.py`, 19/19)

- Both engines compile into a temp dir.
- **P0.** The W = 1,024 replica matches 431 on all 146 levels, both stored and live (the live run takes seconds).
- **E1.**
  - The run reaches K = 150 with L(150) = 23,379.
  - RSS is under 2 × 852 MB, and the 950 MB target is reported as not met.
  - The run is never below 497, and its seeds match 497's from K = 136.
  - The doubling gains are 61, 115, 0.
  - The three late slopes are within 161 ± 1.
  - The 15 floors are ALL OK in verify345.
  - Three floors are re-walked independently.
  - Lethal: seed + 2 fails the walk.
- **E2.**
  - Head + tail coverage is exact.
  - Every champion walks to its Tmax in an independent Python walk.
  - The B = 67 row is written.
  - Brute force over every X < 2¹⁸ equals the engine.
  - Lethal: loosening the cone rule by one bit changes the record.
- Harness self-test, name scan, and no `.pyc`.

## Claims

| claim | tag |
|---|---|
| Pool-free selection = 431's beam at W = 1,024, all 146 levels | COMPUTER-ASSISTED |
| W = 262,144: L(150) = 23,379; same seeds as W = 131,072 from K = 136 | COMPUTER-ASSISTED |
| Gains per doubling 61, 115, 0; late slope 161 ± 1 | MEASURED |
| 15 new Emax floors K = 28..135 (gains +4 to +119) | COMPUTER-ASSISTED |
| 950 MB memory target | NOT MET (1,066 MB) |
| Tmax(67) = 61, exact (head + tail), 153,572,091,086 nodes | COMPUTER-ASSISTED |
| Tmax − T\* = +0.74 at B = 67; mean −0.026 over B = 33..67 | MEASURED |
| Width is saturated for this score at K = 150 | HEURISTIC (one more doubling showed no change) |

## Where it could go next

Width is done as a lever for this score. The next gain has to come from the score itself, for example a lineage-aware term that rewards seeds whose descendants spread, not just whose own life is long. The cone census at B = 68 is priced at about 2.4·10¹¹ nodes, roughly 33 minutes on 4 threads as head + tail.
