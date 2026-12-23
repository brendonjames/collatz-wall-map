# Build 616: the K = 25 half-tube passes 61%, and the thinning keeps going

**Short version.** I resumed the weight-25 walk on 599's run list of 2,008 leftover roots, using 587's engine unchanged. In the 45-minute wall it finished **430 roots: 58,401,358,422 more weight-25 integers**. Their best survival time is **H = 256**. So **343,422,843,793 of the 557,408,600,212 weight-25 integers (61.6106%) are now walked, and their exact maximum is still the incumbent 279** (COMPUTER-ASSISTED). The other 1,578 roots are written to `raw/R3_runlist_next.txt` for 617.

The brief wanted about 700 roots on 4 uncontended threads. This run had 2 threads: the weight-54 chain of 615 held the other two for most of the wall. So it got 430 roots, at about 21 million weight-25 integers a second. At that rate, the 214 billion left need about 85 minutes on 4 threads. That's 617 and 618 together, which is the plan.

Folder: `halftubeK25_A_616/`. Read-only deps:
- `tau90halftube599/` (engine and run list)
- `reposync411/` and `harness294/`

C ran only in `/tmp/b616_w` and `/tmp/b616_verify`, both deleted. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/k25rest616.c` | Byte copy of 599's `k25rest599.c` (= 587's = 505's). |
| `scripts/p616.py` | Analysis: bookkeeping, coverage, checkpoint. |
| `scripts/verify616.py` | Verifier. |
| `raw/R2_runlist_next.txt` | 599's run list, a byte copy. |
| `raw/E2_K25_616.txt` | The run: one TASK line per finished root, a SKIPPED line per root not reached. |
| `raw/B.txt`, `raw/B.json` | Summary, with the exact coverage fraction. |
| `raw/K25_roots_done616.jsonl` | Checkpoint, one line per finished root. |
| `raw/R3_runlist_next.txt` | The 1,578 roots left. |

## How the tree works (a reminder)

Every odd integer of binary weight w + 1 hangs under one of weight w. A child is r + 2^a with a above r's top bit, and it's legal only while a stays below the parent's survival time in the 3/2 half tube. The 4,255 weight-8 integers are the roots. A root's subtree holds all the weight-25 integers that start with its eight bits. The walk is exact, five-limb integer arithmetic.

## The numbers

| | roots | weight-25 integers | best H |
|---|---|---|---|
| 536 + 587 | 1,610 | 201,590,522,396 | 279 |
| 599 | 637 | 83,430,962,975 | 269 |
| this build | 430 | 58,401,358,422 | 256 |
| **together** | **2,677 of 4,255** | **343,422,843,793 of 557,408,600,212 = 61.6106%** | **279** |

The best root here is 0 3 8 18 21 22 26 27. Its best weight-25 integer has bits

0 3 8 18 21 22 26 27 33 44 46 61 72 73 91 100 117 143 148 158 166 203 213 224 227

and survives 256 steps.

**Where the survival times land.** Of the 430 roots, 96 have an empty weight-25 layer: their subtrees die before they reach 25 bits. The other 334 sit mostly between 190 and 230. Only 6 reach 240 or more, and none gets past 256.

## The thinning trend (HEURISTIC, but it's getting louder)

Each tranche's best has dropped as the walk moves down the run list: 279, then 269, then 256. The run list goes in root order, and later roots start with wider gaps, so their subtrees run out of room sooner. If that keeps up, the last 38% won't produce anything near 279. That's still a pattern, not a proof. The only way to lock H_max(25) = 279 is to finish the walk.

## Checks (verifier, `raw/verify.txt`)

- The engine and run list are byte copies of 599's.
- Finished roots plus unreached roots are exactly the 2,008-root run list, with no root in both.
- The TASK lines add up exactly to the run's weight-25 row, and the row's maximum equals the best root's.
- Each checkpoint line equals its TASK line, and R3 is exactly the unreached roots.
- The coverage fraction is exact.
- A fresh compile re-digs the two cheapest finished roots with at least 10⁶ leaves and reproduces their TASK lines exactly.
- Three planted faults each break their check: a count nudged by one, a root on both lists, and a root dropped from both.

## Honest tag table

| claim | status |
|---|---|
| 343,422,843,793 weight-25 integers (61.6106%) top out at exactly 279 | COMPUTER-ASSISTED |
| best of this tranche: H = 256 | COMPUTER-ASSISTED |
| H_max(25) | OPEN (1,578 roots left) |
| later roots are thinner, so 279 likely stands | HEURISTIC |
