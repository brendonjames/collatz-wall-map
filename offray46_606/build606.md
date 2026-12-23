# Build 606: threshold 46 on the off-ray cells, first 45 of 175 clean

**Short version:** I re-ran the off-ray cells of `offray7bit596/raw/cells175.txt` through 549's exact chain at **threshold 46**, one cell at a time. The chain is L = 72 → 78 → 48 → 54, then the extra stage L = 108 in class mode. One checkpoint is written per cell. In the 45-minute wall, **45 of the 175 cells finished, and every one of them ends NO SURVIVORS: floor ≥ 46** (COMPUTER-ASSISTED). The other 130 haven't been run yet. So the headline **wt₃(2ⁿ) ≤ D − 46 off the 2⁸ ray stays OPEN.** It needs those 130 cells plus 596's certificate on the 47 cell (≥ 48), which is already in hand. Build 607 carries on with the same driver at threshold 46 instead of starting 48. The reason is below.

No 6/7 claim. Verifier: `raw/verify.txt` (0 FAIL), with four planted faults and a live re-run of one cell from a fresh compile.

Folder: `offray46_606/`. Read-only deps:
- `floors54_c_549/` for the engine source and its header
- `offray7bit596/` for the cell list and the 47-cell certificate
- `reposync411/`, `harness294/`

C ran only in `/tmp/b606_w` (deleted before the gate). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/coweight606.c`, `scripts/cold405_copy.h` | Byte copies of 549's engine and its big-number header. |
| `scripts/run606.py` | Per-cell driver. It runs one cell, appends that cell's whole engine block to the output, and skips finished cells on restart. No new cell starts after the wall. |
| `scripts/p606.py`, `scripts/verify606.py` | Analysis and fresh-code verifier. |
| `raw/th46_175.txt` | The 45 cell blocks, each ending in its verdict and its own wall time. |
| `raw/A.txt`, `raw/A.json` | The tally. |

## What threshold 46 costs (MEASURED)

On the same 45 cells, here is how threshold 45 (596) compares with threshold 46 (this build):

| | threshold 45 | threshold 46 |
|---|---|---|
| residues reaching L = 108 | 79,137 | 231,916 |
| L = 108 classes scanned | 11,569 | 25,376 |

That makes sense. One more unit of threshold lets about three times as many (n, D) pairs through the cheap stages, and each surviving class still costs 551,853 lifts at L = 108. So a cell averaged 61 s (7 s to 235 s), and the whole 175-cell sweep is about 3 hours on this box. That's why 606 and 607 together go to threshold 46, and threshold 48 waits.

Every one of the 45 L = 108 lines reports `out 0`, with min joint over all lifts exactly 46. The bound lands right on the threshold, the same "no slack" signature 549, 577 and 578 saw.

## Honest tag table

| claim | status |
|---|---|
| 45 off-ray cells certified ≥ 46 | COMPUTER-ASSISTED |
| the other 130 cells at threshold 46 | OPEN (607 resumes) |
| wt₃(2ⁿ) ≤ D − 46 off the 2⁸ ray | OPEN |
| threshold 48 sweep | not started |
| 6/7 | not claimed |
