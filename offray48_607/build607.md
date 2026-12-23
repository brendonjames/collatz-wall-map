# Build 607: all 175 off-ray cells clean at threshold 46, so the off-ray ceiling moves to D − 46

**Short version: I picked up the threshold-46 sweep right where 606 stopped and ran the other 130 cells through the same exact chain, one checkpoint per cell. Every one of them ends NO SURVIVORS: floor ≥ 46. Together with 606's 45, all 175 cells of `cells175.txt` are clean at threshold 46. 596 already certified the 47 cell at ≥ 48. So:**

> **wt₃(2ⁿ) ≤ D − 46 for every n > 8 off the 2⁸ shadow ray** (COMPUTER-ASSISTED). That's one rung above 596's D − 45.

The brief for this build was threshold 48. That didn't happen. Threshold 46 alone costs about three times what threshold 45 did (606 measured it). So the honest plan was to finish 46 first, and that's what this build did. It ran long: 6,380 s of engine time over two runs (one 55-minute wall, then a resume), and it closes the rung in one place. Threshold 48 is **not started**, so D − 47 and D − 48 stay OPEN.

No 6/7 claim. Verifier: `raw/verify.txt` (0 FAIL), with four planted faults and a live re-run of one of this build's cells from a fresh compile.

Folder: `offray48_607/` (the queue's name; what it closes is threshold 46). Read-only deps:
- `offray46_606/` for the first 45 cells and the driver
- `floors54_c_549/` for the engine
- `offray7bit596/` for the cell list and the 47 cell
- `reposync411/`, `harness294/`

C ran only in `/tmp/b607_w` (deleted before the gate). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/coweight607.c`, `scripts/cold405_copy.h` | Byte copies of 549's engine and header. |
| `scripts/run607.py` | Byte copy of `run606.py`. |
| `scripts/p607.py`, `scripts/verify607.py` | Analysis and verifier. They read 606's file and this build's together. |
| `raw/cells_todo46.txt` | The 130 cells 606 didn't reach. That's exactly `cells175.txt` minus 606's, and the verifier checks it. |
| `raw/th46_resume.txt` | The 130 cell blocks, each with its own wall time. |
| `raw/A.txt`, `raw/A.json` | The tally and the conclusion. |

## The certificate, piece by piece

For each cell (c, t), the chain lifts n through the moduli L = 72, 78, 48, 54. Then the extra stage L = 108 runs in class mode: 551,853 lifts per class. At each stage it keeps only the (n, D) pairs whose joint co-weight bound is still below the threshold. A cell is certified ≥ 46 when nothing survives the last stage.

All 175 L = 108 lines read `out 0`. The least joint bound over all lifts is **exactly 46 in every one of the 175 cells**. Not 47, not 50: the bound lands right on the threshold every time. That same "no slack" signature showed up at 45, 52 and 54. The L = 108 sieve seems to cut at whatever line you draw and not one unit higher. If that pattern holds, threshold 47 will cost about as much again, and it will probably also come back clean with no slack. (HEURISTIC)

Per-cell cost in this build ran from 4.8 s to 250 s, 49 s on average. 606 and 607 together spent about 2.5 hours on the full sweep.

## Ladder so far

| off-ray ceiling | status | where |
|---|---|---|
| D − 44 | COMPUTER-ASSISTED | 421 |
| D − 45 | COMPUTER-ASSISTED | 596 |
| **D − 46** | **COMPUTER-ASSISTED** | **606 + 607** |
| D − 47, D − 48 | OPEN (needs all 175 cells at threshold 47 / 48; the 47 cell is already ≥ 48) | |

## Honest tag table

| claim | status |
|---|---|
| all 175 off-ray cells certified ≥ 46 | COMPUTER-ASSISTED |
| wt₃(2ⁿ) ≤ D − 46 for n > 8 off the 2⁸ ray | COMPUTER-ASSISTED |
| the L = 108 minimum sits exactly on the threshold in every cell | MEASURED |
| threshold 47 / 48 will also come back clean | HEURISTIC |
| D − 48 | OPEN |
| 6/7 | not claimed |
