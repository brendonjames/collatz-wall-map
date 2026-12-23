# Build 619: the mirror tube into decade 17, a third of the way: every cell dies, and the record jumps to 133

**Short version.** I ran 588's exact negative half-tube engine, byte for byte, across negative decade 17 in nine checkpointed slices of 10¹⁶ cells each, on 4 threads. **Slices 1, 2 and 3 finished**: every ξ ∈ [−4·10¹⁶, −10¹⁶) leaves the negative tube, with 0 overflow cells. That's 3·10¹⁶ cells and 69.2 billion tree nodes, all closed (COMPUTER-ASSISTED). The record is **133 steps**, at cell 25,161,129,681,864,775, so ξ ∈ [−25,161,129,681,864,776, −25,161,129,681,864,775).

Slices 4..9, the other two-thirds of the decade, are **OPEN**. The run hit its 55-minute wall 171 s into slice 4, and the restart picks up there.

Folder: `mirror17_619/`. Read-only deps:
- `halftubedec18_588/` (engine `sievedz588.c`, brute walker `brute588.py`, decades 1–16)
- `reposync411/` and `harness294/`

C ran only in `/tmp/b619_w` and `/tmp/b619_verify`, both deleted. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/sievedz619.c`, `scripts/brute619.py` | 588's engine and independent Fraction walker, byte copies. |
| `scripts/run619.sh` | The sliced driver. A slice counts as done only once its champion line is written, and a restart skips done slices. |
| `scripts/p619.py` | Summary script. |
| `scripts/verify619.py` | Verifier. |
| `raw/E3_neg_d17.txt` | One block per finished slice: range, Tmax, overflow, nodes, histogram, champion. |
| `raw/E3_neg_d17.log` | Slice timings and the wall. |
| `raw/D17.txt`, `raw/D17.json` | Summary. |

## The slices

| slice (cells) | Tmax | champion cell | tree nodes | wall |
|---|---|---|---|---|
| 1·10¹⁶ .. 2·10¹⁶ − 1 | 129 | 12,596,273,867,927,130 | 19,189,079,581 | 582 s |
| 2·10¹⁶ .. 3·10¹⁶ − 1 | **133** | 25,161,129,681,864,775 | 21,273,545,290 | 1,005 s |
| 3·10¹⁶ .. 4·10¹⁶ − 1 | 132 | 37,741,694,522,797,163 | 28,783,545,729 | 1,542 s |

The wall times grew because the five cycle slices of 624 were sharing the four cores from slice 2 on. The node counts are the honest cost.

## What the jump says (MEASURED, with a guess on top)

The negative records climbed about 7 per decade through decade 16: 110, 115, 124. Decade 17 already reaches 133 in its first third, a step of 9 over decade 16. That's in line with the positive tube, which had 137 at decade 16. So the mirror doesn't lag the original tube in the long run; it just carries its records on different branches. A clean guess is that the full decade 17 ends around 133–136. (HEURISTIC; slices 4..9 decide it.)

588 priced the whole decade at about 4.5·10¹⁰ nodes. The first three slices alone cost 6.9·10¹⁰. Two things drive that. Each slice pays again for the shared top of the residue tree, and deeper cells need deeper trees before classes split into single integers. A full decade at this rate is about 2.2·10¹¹ nodes, roughly 100 minutes on 4 uncontended threads. That's the price of closing it.

## Checks (verifier, `raw/verify.txt`)

- The engine and walker are byte copies of 588's.
- Slice bookkeeping:
  - slices in order from 10¹⁶, each exactly 10¹⁶ cells;
  - half-open mode and 0 overflow;
  - each histogram sums exactly to its cell count;
  - Tmax equals the top histogram entry, and the champion lies inside its slice.
- `D17.json` matches the slices.
- A fresh compile reproduces 588's negative decades 1..8 line for line.
- The independent Fraction walk of cells K = 1..1,500 gives the engine's death histogram entry for entry.
- **The record cell itself, walked in exact Fractions, dies at exactly T = 133.**
- Planted faults: a histogram one cell short, an overflow cell, a Tmax that disagrees with its histogram, and a slice starting one cell late. Each is rejected.

## Honest tag table

| claim | status |
|---|---|
| every ξ ∈ [−4·10¹⁶, −10¹⁶) leaves the negative half tube; record 133 | COMPUTER-ASSISTED |
| negative decade 17, slices 4..9 (ξ ∈ (−10¹⁷, −4·10¹⁶]) | OPEN |
| the mirror's records keep pace with the positive tube | HEURISTIC |
