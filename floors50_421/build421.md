# Build 421 — weight 50 falls, and one fat modulus does all the work

**Results:**
- **Weight floor:** wt₃(2ⁿ) ≥ 50 for every n > 8 (COMPUTER-ASSISTED, cold engine). Every cell with a joint bound below 50 dies at L = 108, and the lowest surviving bound anywhere among those cells is **56**.
- **Weight 52:** not certified. 6,725 cells of the L = 72 map sit at exactly 50 and were never lifted.
- **Off-ray co-weight:** pushed from D − 41 to **D − 44** on all 176 cells (COMPUTER-ASSISTED).

**The surprise.** The brief's route was L = 60, then 90, then 108. It turns out L = 108 alone is the right tool:
- Its lift factor over 371's modulus is only 551,853, smaller than L = 90's 38 million.
- A 108-trit residue has a mean digit sum near 108, so a cell needs to be about 7 standard deviations unlucky to stay below 50.
- L = 60 and 90 were never needed.

## P0 (`scripts/p0_421.py` → `raw/P0.txt`, PROVED / exact)

| L | o_L | exact order check | v₂(3^L − 1) |
|---|---|---|---|
| 60 | 441,727,494,120 | ✓ | 4 |
| 78 | 27,032,094,180 | ✓ | 3 |
| 90 | 1,209,119,645,349,000 | ✓ | 3 |
| 96 | 3,505,315,462,889,817,600 | ✓ | 7 |
| 108 | 30,769,400,156,463,619,560 = 2³·3¹⁸·5·7·13·19·37·41·757 | ✓ | 4 |
| 120 | 195,851,919,820,989,518,578,800 | ✓ | 5 |

- **Order checks:** 2^o ≡ 1 and 2^(o/p) ≢ 1 for every prime p | o, with plain `pow` on the odd part.
- **Lift factors over 371's modulus (39,790,525,525,565,592,960):** L = 60 → 525,041; L = 90 → 38,437,025; L = 108 → 551,853.
- **Planted control at L = 108:** 3,000 random numbers with only {0, 1} trits. The carry-drop bound never exceeded the true weight (0 violations, 1,363 equalities).
- **Regression of 405's cold path:** re-running 371's stage 2 (77,725 residues × 22,607 lifts) reproduces 405's histogram bin for bin (46:830, 48:3328, 50:10627, …, 62:3).
- **The weight-only L = 72 sweep** (`scripts/sweep421.c`, new, 90 s) reproduces 371's cell histogram exactly: 38:1, 40:4, 42:30, 44:141, 46:489, 48:1933, 50:6725, ….

## E1 — the weight floor

**Coverage first.** 405's "floor 48" lifted only the cells whose L = 72 bound was at most 46. To certify 50, *every* L = 72 cell with bound ≤ 48 has to go through the whole chain. That is 2,598 cells: 665 old ones plus 1,933 at exactly 48, which 371 and 405 never touched.

**Pipeline** (405's cold lifter `coldlift405.c`, read-only, threshold T = 50; `raw/E1_pipeline_T50.txt`):

| stage | input | lifts each | per-residue minimum | left below 50 |
|---|---|---|---|---|
| L = 48 | 2,598 cells (mod o₇₂) | 32 | 38 … 52 | 18,761 |
| L = 54 | 18,761 | 779 | 38 … 50 | 899,425 |
| L = 78 | 899,425 | 22,607 (2.03·10¹⁰ cells, 7 min) | 46:830, 48:44,033, 50:104,417, … | 44,863 |
| **L = 108** | 44,863 | 551,853 (2.48·10¹⁰ cells, 15.6 min) | **56:7, 58:34, 60:145, …, 80:2** | **0** |

**So wt₃(2ⁿ) ≥ 50 for every n > 8 (COMPUTER-ASSISTED).** All L = 72 cells with bound ≥ 50 are already at 50 or more, because the bounds come only in even values.

**The 405 sub-path as a cross-check** (`raw/E1_regression_405path.txt`). The 4,158 stage-2 cells below 50 and the 12,202 cells at 50–51 each go through L = 108 on their own. Neither leaves a survivor below 52. The minima are 56 and 58.

**Why 52 isn't certified.** The 6,725 L = 72 cells at exactly 50 would need the same chain:
- about 2.6× the L = 78 work (around 20 minutes);
- then L = 108 on whatever is left below 52.

It is plainly within reach, since every cell that did reach L = 108 came out at 56 or higher (HEURISTIC), but it is outside this build's cap.

## E2 — off-ray co-weight (`scripts/coweight421.c`, new; uses 405's `cold405.h` read-only)

**The brief's plan didn't work.** It was to lift the 176 cells still below 44 after L = 78 through L = 60 and 90 (D mod 9360). Tested on the first cell:

| stage | lifts left below 44 |
|---|---|
| L = 78 | 1 |
| L = 48 | 6,232 |
| L = 60 | **2,013,767** |

The joint bound is a minimum over D, and L = 60's 120 clock positions almost always leave one D below 44. L = 90 on top would have meant about 10¹¹ lifts per cell.

**What works is L = 108, again.**
- **Chain:** L = 72 → 78 → (48, 54) → 108, with the D-period at lcm(144, 156, 96, 108, 216) = 11,232. L = 108 adds nothing to the D-clock, so it stays at 11,232.
- **First cell:** 6,232 → 391 lifts left after L = 54 → **0 after L = 108**, minimum joint bound 57.

**Run on all 176 cells (`raw/E2_coweight108.txt`): 176 of 176 have floor ≥ 44.**
- **Per-cell minimum after L = 108:** one cell at 47, three at 53, then 54 … 61 and up. The bulk sits at 57–61.
- **Restart:** the run was interrupted once by an environment restart and resumed without redoing finished cells.

**So wt₃(2ⁿ) ≤ D − 44 for every n > 8 off the 2⁸ ray (COMPUTER-ASSISTED).**

The single cell at 47 is the weakest point. It could probably be pushed to D − 46 by raising the threshold on that cell alone. That run wasn't done.

## Controls

| control | result |
|---|---|
| 405 regression (stage 2 histogram) | identical, bin for bin ✓ |
| 371 L = 72 cell histogram | identical, bin for bin ✓ |
| exact orders o_L, 6 moduli | ✓ |
| planted {0,1} numbers at L = 108 | 0 overshoots ✓ |
| co-weight lifter vs 405 on the L = 78 stage | per-cell minimum after L = 78 matches 405's stragglers file on 176/176 cells ✓ |
| harness selftest | PASSED ✓ |

## Ledger

| claim | tag |
|---|---|
| wt₃(2ⁿ) ≥ 50, n > 8 | COMPUTER-ASSISTED |
| wt₃(2ⁿ) ≥ 52 | OPEN (6,725 cells at 50 not lifted) |
| off-ray co-weight: wt₃ ≤ D − 44 | COMPUTER-ASSISTED |
| L = 60 and 90 are the wrong moduli for co-weight (min-over-D leak) | MEASURED |
| L = 108 is the cheapest strong modulus for both maps | MEASURED |
