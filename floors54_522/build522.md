# Build 522: Weight 54 is priced, not closed. 1,450 of the 30,465 cells are certified ≥ 54, including every one of the 665 weakest (bound 38–46). Every batch cleared, and the lowest L = 108 bound anywhere is exactly 54. The full run is a 6-hour job on this box. Off-ray D − 48 has a single, exact blocker

Folder: `floors54_522/` (`scripts/`, `raw/`, this file). This is the #406 single-bit weight floor, using the chain L = 72 → 48 → 54 → 78 → 108 from 405/421/452/482. 482 closed **wt₃(2ⁿ) ≥ 52 for every n > 8**. The next rung, **≥ 54**, needs every L = 72 cell with bound ≤ 52, so that's 482's 9,323 cells plus the 21,142 cells sitting at exactly 52.

**Read-only deps used:** `fast108_482/` (`chain482.py` and the `fastlift482.c` engine, compiled into `/tmp` and run unchanged), `floors50_421/` (`sweep421.c`, compiled into `/tmp`; the co-weight lifter and its archived L = 108 minima), `carryjump371/` (`cold_setup371.py`, run with `-I -B` and its output sent to `/tmp`), `floors54_452/` (the ≤ 50 cell list, for regression), `raykiller405/` (`cold405.h` for the co-weight lifter), `reposync411/`, `harness294/`. Nothing outside `floors54_522/` was written.

| file | what it is |
|---|---|
| `raw/P0_cells_Bw52.txt` | All 30,465 L = 72 cells with bound ≤ 52 (`Bw c n0`). |
| `raw/P0_sweep_hist.txt` | The full L = 72 cell histogram. |
| `raw/E1_chain482_T54_from0.txt`, `..._from130.txt`, `..._from20000.txt` | The three T = 54 chain logs, covering sorted parents 0..129, 130..1299 and 20000..20149. |
| `scripts/verify522.py` | `raw/verify.txt`. |

---

## P0: the 21,142 cells at 52 (COMPUTER-ASSISTED, exact)

I rebuilt 421's weight-only sweep and ran it at threshold 52. It took 66 s on 4 threads. It matches 421 and 452 bin for bin up to 50 (38:1, 40:4, 42:30, 44:141, 46:489, 48:1,933, 50:6,725). The new bin is **52: 21,142 cells**, so the weight-54 job has **30,465 parent cells**. The verifier recomputes the L = 72 bound of 25 random cells from scratch in Python big integers, and each one matches the sweep.

**Pricing by class count.** The chain cost is almost entirely the L = 108 class scans, at 551,853 lifts per class. On the 1,450 parents I actually ran, the dedup gave **126 L = 108 classes per parent** on average. Here's how that compares with the T = 52 run:

| | T = 52 (482) | T = 54 (this build) |
|---|---|---|
| parent cells | 9,323 | 30,465 |
| L = 108 classes per parent | 23 | **126** |
| wall per parent (4 threads) | 0.14 s | **0.72 s** |
| projected total | 21 min (done) | **≈ 6.1 h** |

Two things push the price up. First, there are 3.3× more parents. Second, raising T by 2 lets far more residues through L = 78, about 5× more classes per parent.

I also checked whether parents could share L = 108 classes with each other. That would happen only for cells with the same c and the same n mod o₇₂/73. Out of 30,465 cells, only 395 pairs qualify, so it's not worth it.

## E1: the capped slice (COMPUTER-ASSISTED)

The chain sorts parents hardest first (lowest bound first). I ran parents 0..1,299 under the 14-minute cap, plus 130 at the start (measured first), plus a 150-parent sample from the bound-52 end:

| slice | bounds | parents | result |
|---|---|---|---|
| sorted 0..1,299 | 38, 40, 42, 44, 46, and 635 of the 48s | 1,300 | **all CLEARED** |
| sorted 20,000..20,149 | 52 | 150 | **all CLEARED** |
| **total** | | **1,450 of 30,465 (4.8%)** | **0 survivors** |

**Certificate (COMPUTER-ASSISTED):** wt₃(2ⁿ) ≥ 54 for every n > 8 whose residue mod o₇₂ lies in one of these 1,450 parent cells. That includes **all 665 cells of bound 38–46**, which are the weakest cells of the whole L = 72 sweep. This has the same scope and engine as 482's ≥ 52 statement.

- **The lowest L = 108 bound anywhere is exactly 54.** That's right at the threshold, so it clears, with no slack.
- **The bound-52 cells are not easier.** They lose nothing at L = 48 or 54, because every residue keeps its 52, which is below 54. Their L = 78 stage passes about 70% of residues. So they cost the same 0.65 s each as the hard cells.
- **Remaining:** 29,015 parents (sorted 1,300..19,999 and 20,150..30,464). At the measured rate that's about 5.8 hours of 4-thread time. It's a perfectly mechanical job, `chain482.py … 54` in slices, and it would fit an unattended background session.

A regression first: the same chain at T = 52 on 482's first batch reproduces 482's archived log line for line (live in the verifier).

## E2: off-ray co-weight ≤ D − 48 (not run; the archive already names the blocker)

I didn't port the class dedup onto 421's co-weight lifter. That's because 421's own archive already answers the sharp question:

- At threshold 44, 421 recorded the **minimum joint bound after L = 108** for every one of the 176 stragglers. 175 of them sit at **53 or more**. Exactly one, **c = 531,440, t = 62,157, sits at 47**.
- That 47 is a real lift, with its joint bound computed exactly. At threshold 48 it's a survivor, whatever else happens. So **this chain (L ≤ 108) can't certify D − 48 on that cell, ever.** The best this chain could do globally is D − 47, and only if the other 175 cells also clear 47 with the band of new residues that TH = 47 admits.
- **The scope problem 452 flagged is still there.** A D − 48 statement also needs every L = 72 co-weight cell at bound 44–47, and 405's sweep never listed those.
- **The cost.** I timed the first straggler at TH = 48 on 4 threads, and it hadn't finished after 2 minutes. 421's TH = 44 run was minutes per cell. Raising the threshold multiplies the residues carried into L = 108, so the dedup port is what makes this feasible at all.

So the honest E2 result is a precise obstruction, not a certificate. One straggler cell needs a modulus beyond 108 (L = 120 or 144 are the natural ones, since both are already factored for the shadow ray) before D − 48 is even possible.

## Status ledger

| claim | tag |
|---|---|
| 21,142 L = 72 cells at bound exactly 52; 30,465 at ≤ 52 | COMPUTER-ASSISTED (exact sweep; 25 cells re-derived live) |
| wt₃(2ⁿ) ≥ 54 on 1,450 parent cells (all of bound ≤ 46, 635 of bound 48, 150 of bound 52) | COMPUTER-ASSISTED |
| lowest L = 108 bound on the slice = 54 (no slack) | COMPUTER-ASSISTED |
| full weight-54 run ≈ 6.1 h on 4 threads (126 classes/parent) | MEASURED |
| **wt₃(2ⁿ) ≥ 54 for every n > 8** | **OPEN (29,015 cells unrun)** |
| D − 48 off-ray: impossible for the L ≤ 108 chain on cell (531,440, 62,157), joint bound 47 | COMPUTER-ASSISTED (421's archived minima) |
| D − 48 | OPEN |

## Next welds

1. **Finish weight 54.** It's 29,015 parents at about 0.7 s each. Run the chain in 14-minute slices with `start` advancing, or as one 6-hour background job. Nothing about it needs thought, only CPU.
2. **One more modulus for the co-weight straggler.** Lift the single 47 cell through L = 120 or 144. If its 47 dies there, D − 47 globally is in reach, and D − 48 becomes a question about the 44–47 band of unlisted cells.
3. **The L = 108 stage is the whole bill.** Anything that kills residues between L = 78 and 108 cheaply pays for itself many times over. 452 found that L = 30, 42, 38, 45 and 49 kill nothing there, so any new candidate has to see the n mod o₁₀₈ structure.
