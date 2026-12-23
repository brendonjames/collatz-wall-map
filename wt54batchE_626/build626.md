# Build 626: weight-54 batch E. 400 more parents clean, and the certified total reaches 11,000

**Short version.** I picked the weight-54 chain up at sorted parent 10,500, right where 615 stopped. I used the same chain and engine (578's driver, 482's fast lifter, `-DEARLY=1`), on 2 threads because the box was shared with the cycle and τ runs. **Eight batches of 50 went through, parents 10,500..10,899, and every one clears at L = 108 with nothing below 54.** That's 400 more parent cells certified (COMPUTER-ASSISTED).

> **Certificate (COMPUTER-ASSISTED):** wt₃(2ⁿ) ≥ 54 for every n > 8 whose residue mod o₇₂ lies in one of **11,000** of the 30,465 parent cells: sorted parents 0..10,049 and 10,100..10,899.

The stubborn batch 10,050..10,099 is unchanged from 615 (49 of its 392 L = 120 classes clean). It wasn't touched here.

Folder: `wt54batchE_626/`. Read-only deps:
- `wt54batchD_615/` (the checkpoint this one continues)
- `floors54_522/raw/P0_cells_Bw52.txt` (the parent list)
- `reposync411/` and `harness294/`

C ran only in `/tmp/b626_w` and `/tmp/b626_verify`, both deleted. The old `/tmp/b626_w`, left over from 615's L = 120 push, was deleted before this build started. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/chain626.py`, `scripts/fastlift626.c`, `scripts/fast482_copy.h` | 615's chain driver and engine. |
| `raw/wt54_batchE.jsonl` | One JSON line per finished batch: parents, bounds, verdict, per-stage survivors, wall. This is the checkpoint. A restart from 10,900 picks it up. |
| `raw/E1_chain578_T54_from10500.txt` | The stage log. |
| `scripts/verify626.py` | Verifier. |

## The batches

| parents | L = 78 survivors | L = 108 classes scanned | verdict | cumulative wall |
|---|---|---|---|---|
| 10,500..10,549 | 86,356 | 8,242 | cleared | 531 s |
| 10,550..10,599 | 69,204 | 6,344 | cleared | 870 s |
| 10,600..10,649 | 43,829 | 4,330 | cleared | 1,093 s |
| 10,650..10,699 | 52,112 | 5,904 | cleared | 1,413 s |
| 10,700..10,749 | 38,553 | 3,744 | cleared | 1,618 s |
| 10,750..10,799 | 52,520 | 4,658 | cleared | 1,886 s |
| 10,800..10,849 | 70,216 | 7,211 | cleared | 2,274 s |
| 10,850..10,899 | 19,582 | 2,394 | cleared | 2,385 s |

Every cleared batch ends `L108: surv 0` with its whole minimum histogram at 54. The ninth batch was in flight when the 2,500 s deadline came, and the session's container restarted right at the wall. It left no line, so nothing about it is claimed.

## What it says (MEASURED, with a guess on top)

The L = 78 survivor count swings by a factor of four from batch to batch (19,582 to 86,356), and it drives the cost. None of these eight had a dip below 54 at L = 108. The batches that dipped (577's, 578's and 610's) all had their trouble in a single cell. That makes the dips a per-cell property, not a drift along the sorted list. (HEURISTIC) At about 300 s per batch on 2 shared threads, the remaining 19,565 parents are about 33 hours of this box.

## Checks (verifier, `raw/verify.txt`)

- **Checkpoint contiguity.** The batches start at 615's last parent + 1 and run without gaps. Every cleared batch has 0 survivors at L = 108 and a minimum histogram at 54 or above. Every verdict matches its last stage line.
- **Live.** A fresh compile re-runs the two boundary batches, 10,500 and 10,850. Their stage lines and verdicts come back identical.
- **Running total.** 10,600 + 400 = 11,000.
- **Planted faults:** a gap at the 615 seam, a faked clear with survivors left, a bound of 53 inside a clear, and a dropped middle batch. All 4 are rejected.

## Honest tag table

| claim | status |
|---|---|
| parents 10,500..10,899 certified wt₃ ≥ 54 | COMPUTER-ASSISTED |
| running total 11,000 of 30,465 parent cells | COMPUTER-ASSISTED |
| batch 10,050 as a whole; parents 10,900 onward | OPEN |
| dips are a per-cell property | HEURISTIC |
| 6/7 | not claimed |
