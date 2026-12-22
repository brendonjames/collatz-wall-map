# Build 546: the hot leaf (3, [3]) won't crack in one sitting. The checkpointed tree driver is built and regressed, and the leaf stays OPEN

Folder: `coweight12close_546/`. Contents: `scripts/`, `raw/` and this file.

**Read-only deps used:** `coweight12c_524/` (its node engine `leaves524.py` and the compiled join, imported with bytecode off), plus everything 524 itself imports, `reposync411/` and `harness294/`. Nothing outside this folder was written.

| file | what it does |
|---|---|
| `scripts/tree546.py` | The checkpointed split-tree driver. It appends every finished node to `raw/<tag>.jsonl` the moment it returns, and a restart never searches a finished node again. |
| `scripts/verify546.py` | 8 checks. Writes `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`. |
| `raw/reg_10_45.jsonl`, `raw/reg_10_45.log` | Regression run on node (10, [4, 5]) and its resume. |
| `raw/tree3_s12.log` | The (3, [3]) attempt, including the line recording that I stopped it. |

---

## What happened, straight

The queue wanted the three hot leaves (3, [3]), (2, [2]) and (1, [1]) at co-weight 12, each one split bit by bit until every terminal node is dead. I started with (3, [3]), the coolest of the three.

**Its root node never came back.** I started it at 23:54:54 UTC with a 4,200 s deadline. The deadline is only checked between nodes, and the root is one node, so the deadline never got a chance to fire. I stopped it by hand at 01:31 UTC, after about 5,800 s of wall time, with **0 nodes finished**. The core was shared with up to eleven other threads for most of that time, so the honest statement is this: the root needs **more than about 1.6 hours of one shared core**, and I don't know how much more. (MEASURED, lower bound only)

**For scale:** 524's hardest finished node, the root of (4, [4]), took 335 s. Moving down one bit, from leaf 4 to leaf 3, costs at least a factor of 17.

## Why the hot leaves are hot (HEURISTIC)

Every single-zero leaf (j, [j]) carries the same 11 free zeros, split 6 + 5 across the two sides of the join. So the base join has the same shape at j = 3 as at j = 4. What changes is how much of n the leaf pins:

- the target for the leaf is fixed mod 3^(j+1);
- so the n-classes the base sees are fixed mod a discrete log of that size;
- one bit lower means a 3× coarser pin, so more base hits fall through to the slow Python descent.

That matches what we saw: at leaf 4 the descent got 5,013 base rows and 6481 killed 4,882 of them; at leaf 3 the descent is still chewing. If you want to rebuild the leaf engine, the place to dig is that descent. The C join is not the bottleneck; at (10, [4, 5]) it is 28.7 s of 34.4 s, but at the hot leaves the rows multiply after the join.

## The driver works, and it's regressed

- **Node (10, [4, 5]) through the 546 driver** gives exactly 524's archived record: dead, base 1,464, 64 classes, kills {6481: 1,394, 282429005041: 12,400,290}. verify546 also recomputes it live. (COMPUTER-ASSISTED)
- **Resume:** run the same tag again and the log says "resumed 1 finished nodes", then nothing is searched. (COMPUTER-ASSISTED)

So when someone gives the hot leaves a long unattended run, a restart costs nothing that already finished. That's the one thing this build actually delivers.

## Next move

Give (3, [3]) a dedicated, uncontended multi-hour slot with the driver as it stands. Better still, first port the row descent to C; it's where the leaf-3 time goes. Leaves (2, [2]) and (1, [1]) are strictly hotter and were not started.

## Claim tags

| claim | tag |
|---|---|
| Driver reproduces 524's node (10, [4, 5]) exactly, live and archived | COMPUTER-ASSISTED |
| Checkpoint/resume never repeats a finished node | COMPUTER-ASSISTED |
| Root of (3, [3]) needs more than about 5,800 s of one shared core | MEASURED (lower bound) |
| Why the hot leaves are hot (coarser n pin, so more rows into the descent) | HEURISTIC |
| Co-weight 12 leaves (3, [3]), (2, [2]), (1, [1]) | **OPEN** |
| Global wt₃(2ⁿ) ≤ D − 13 | **OPEN** (needs all three hot leaves) |
