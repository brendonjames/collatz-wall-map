# Build 596: the lone 47 is dead, the off-ray ceiling reaches D − 45, and seven-bit weight 3 is not closed (here's the exact bill)

**Short version.**

- **Part B, the headline.** I resumed 576's L = 120 kill on the 98 classes it hadn't reached. I used its own engine, unchanged, and re-ran one of 576's finished classes first as a regression, which matched to the digit. **All 98 died. Together with 576's 34, every one of the 132 classes is dead: 0 survivors in 278,694,268,908 lifts, and every value has B_120 ≥ 48.** The 924 residues that carried the 47 all sit in those classes, so **the lone 47 cell now clears 48** (COMPUTER-ASSISTED).
- **The catch, and the fix.** Killing the 47 doesn't move the off-ray ceiling by itself. 576 expected it to reach D − 48, but that reading of 421's table was too generous. 421 ran the other 175 off-ray cells at **threshold 44**, so a lift it dropped early is only known to be ≥ 44. Its "per-cell minimum after L = 108" (one at 47, three at 53, …) is a minimum over the lifts that *reached* L = 108, not over the whole cell. So I re-ran those 175 cells through the same chain at **threshold 45**, with 549's engine. **All 175 came back NO SURVIVORS at threshold 45. With the 47 cell now at ≥ 48, the off-ray ceiling moves from D − 44 to D − 45: wt₃(2ⁿ) ≤ D − 45 for every n > 8 off the 2⁸ shadow ray** (COMPUTER-ASSISTED).
- **Part A, the honest part.** The brief says seven-bit weight 3 is at the finish line with "18 solutions, matching 506". Neither half of that holds up. The solution set isn't 18. A fresh census over every trit triple with exponents up to 60 finds **57** seven-bit sums of three powers of 3. That's 18 with a = 0 and **39 with a ≥ 1**, which matches 528's census exactly. And the a ≥ 1 branch is far from closed: stages A (550) and B (581) are dead, but **stages C, D, E and F have never been run**. That's 136 + 680 + 2,380 + 6,188 slices. 581 priced C, D and E at about 3.4 h, 1.5 h and 5 h on this box, which is well past this build's budget. So no closure is claimed. The ledger below is exact, and it's what a closure run would have to finish.
- **8-bit stage C ghost.** It isn't attacked here. 582 already showed the cheap teeth are blind to it, and its deep-2 killer needs a 2³⁰ × 2³⁰ join per state. Nothing in this build's budget changes that. It stays OPEN.

No 6/7 claim. Verifier: see `raw/verify.txt` (0 FAIL).

Folder: `offray7bit596/`. Read-only deps: `offray47_576/` (engine `offray576.c` + `cold405_copy.h`, compiled straight from that folder into `/tmp`; `classes120.txt`, `open120.txt`, `kill120.txt`, `surv90.txt.gz`), `floors54_c_549/` (`coweight549.c`, the threshold-48 chain of the 47 cell), `floors50_421/` (the 176 off-ray cells and their threshold-44 run), `sevenbitw3_528/` (census), `sevenbit_241_550/`, `sevenbitw3_581/`, `eightbitw3_582/`, `sixbitclose_506/`, `reposync411/`, `harness294/`. Nothing outside this folder was written. C ran only in `/tmp/b596_w`, `/tmp/b596_verify` and `/tmp/b596_verify45` (all deleted). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/p596.py` | Part A (fresh census, ledger) and Part B (kill bookkeeping, cover, the threshold-45 run, the off-ray ledger). Writes `raw/A.*`, `raw/B.*`. |
| `scripts/verify596.py` | Fresh-code verifier: census from scratch, the cover, a Python spot check of B_120, live re-runs (one L = 120 class, one threshold-45 cell) from fresh compiles, planted faults, and the standard tail. |
| `raw/kill120_regress.txt` | 576's class 832431350654 re-run with 576's build (capped digit sum, `-DEARLY=1`). |
| `raw/kill120_regress_uncapped.txt` | The same class with the plain digit sum. |
| `raw/kill120_resume_uncapped_part.txt` | The first 3 of the 98 open classes, run with the plain digit sum (see B1). |
| `raw/kill120_resume.txt` | The other 95, with 576's capped build. One CLASS line per class, flushed as it finishes. |
| `raw/cells175.txt`, `raw/th45_175.txt` | The 175 off-ray cells other than the 47 (421's list) and their threshold-45 chain, one result line per cell. |

---

## Part B. Killing the lone 47

### B1. The engine and the regression (COMPUTER-ASSISTED)

The bound is 421's. For each modulus 3^L − 1 and each upper-zero offset e,

  B_L(e) = (13 − wt K) + S₃(Q_e − (2ⁿ − K) mod 3^L − 1),

where S₃ is the ternary digit sum. A pair (n, D) survives only if every B_L < 48. In KILL mode, one class c₀ mod G = gcd(Mod, o_120) = 92,762,773,765,200 has F = o_120/G = **2,111,320,219** lifts. Each lift is scored at the class's listed offsets. A class is dead when none of them has B_120 < 48.

576 compiled the engine with `-DEARLY=1`. That's 549's capped digit sum: it stops adding trits once the bound is decided. It prints min(bound, 48) and runs about 40% faster, and the survivor counts are exact either way. My first launch left that flag off, and the regression class came back with "least bound 63" where 576 had recorded 48. That isn't a disagreement. 63 is the exact minimum, and 48 is the capped one. I kept the three classes that had finished uncapped (their exact minima are 61, 63 and 65), recompiled with 576's flag, and re-ran the regression class. It came back **0 survivors, least bound 48, 2,111,320,219 values**, identical to 576's line.

### B2. The run (COMPUTER-ASSISTED)

| | classes | lifts | survivors | least B_120 | wall |
|---|---|---|---|---|---|
| 576 | 34 | 71,784,887,446 | 0 | ≥ 48 | 25 min |
| this build | 98 | 206,909,381,462 | 0 | ≥ 48 | 2 h 43 min (9,797 s; on cores shared with the threshold-45 run and Build 598) |
| **together** | **132 / 132** | **278,694,268,908** | **0** | **≥ 48** | |

Every class of `classes120.txt` is now finished exactly once, and the resume ran exactly 576's `open120.txt` list, in order. All 924 survivors of the 549/576 chain lie in those 132 classes mod G. The verifier re-scores random lifts in classes finished here in fresh Python big integers (all ≥ 48), and re-runs one class live from a fresh compile.

### B3. What it means for the off-ray ceiling (COMPUTER-ASSISTED)

The off-ray ceiling is a minimum over 176 cells. A cell's floor is certified at threshold T when the whole chain (L = 72 → 78 → 48 → 54 → 108, plus whatever extra moduli it needs) is run at T and leaves no lift with every bound below T. A lift dropped at a stage is only known to be at least T. So the threshold is the certificate, not the minimum the log prints.

- **The 47 cell.** 549 ran its chain at threshold 48. Everything it dropped is ≥ 48. The 924 survivors sat at exactly 47, and the kill above takes every one of them to B_120 ≥ 48. **So this cell's floor is now ≥ 48.**
- **The other 175 cells.** 421 ran them at threshold 44 only, so before this build each was certified ≥ 44 and no more. The minima its log prints after L = 108 (53, 54, …) are taken over lifts that reached L = 108, so they don't certify anything above 44. This build re-ran all 175 at **threshold 45**: same chain (L = 72 → 78 → 48 → 54, then the extra stage L = 108), 549's `coweight549.c` in class mode with the capped digit sum, 2 threads, 42 minutes in total. **Every one of the 175 ends "NO SURVIVORS: floor ≥ 45"**, and the summary line reads `CELLS 175  FLOOR over cells (capped at TH = 45): 45`. The verifier checks that the list is exactly 421's 176 cells minus the 47 cell, that every cell ran at threshold 45 and ended clean, and it re-runs one cell (1,023,542 / 30,580) live from a fresh compile.

**So the ceiling is min(45 over the 175 cells, ≥ 48 on the 47 cell) = 45: wt₃(2ⁿ) ≤ D − 45 for every n > 8 off the 2⁸ shadow ray (COMPUTER-ASSISTED).** One step up from 421's D − 44. The kill is what made the 47 cell stop being the weakest link; the threshold-45 sweep is what lifted everyone else past 44.

The brief expected "D − 44 to D − 45". That's what the honest step is. The 47 was never what held the ceiling below 45. It was what held it below 48, once the other cells get there.

**The next moves are priced.** One threshold-48 chain took 164 s on 2 shared threads (cell 1,023,542 / 30,580; it came out ≥ 48), and threshold 46 took 34 s. So the 175 cells at threshold 46 are about 1.5 hours on this box, and at 48 about 3–4 hours. With the 47 cell already ≥ 48, finishing those runs would give D − 46, then D − 48. Both are OPEN.

## Part A. Seven-bit weight 3: the audit

### A1. The solution set is 57, not 18 (COMPUTER-ASSISTED, from scratch)

The equation is 1 + 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c, with seven distinct bits and 0 ≤ a ≤ b ≤ c.

I walked every trit triple with c ≤ 60 and kept the sums with exactly seven 1-bits. There are no pins and no sieve, just popcounts, and the verifier repeats it to c = 63. That gives **57 solutions: 18 with a = 0 and 39 with a ≥ 1**. The largest is 4,785,165 = 3² + 3⁷ + 3¹⁴, with top bit 2²². The list equals 528's census file value for value.

So "18 solutions across ℕ⁹" mixes up two numbers. 18 is the size of the **a = 0 branch**, which 550 closed completely. 506's gold-standard certificate is for **six-bit** weight 3, and its count is 22. A full seven-bit closure would have to land on exactly 57.

### A2. The ledger (exact, from the archived reports)

| branch / stage | free bits | slices | status | where |
|---|---|---|---|---|
| a = 0, stages A–E and the box | — | — | **CLOSED**: exactly the 18 census values | 550 |
| a ≥ 1, stage A | six ≥ 18 | 1 | dead | 550 |
| a ≥ 1, stage B | five ≥ 18, f ≤ 17 | 17 | dead | 581 |
| a ≥ 1, stage C | four ≥ 18, f < g ≤ 17 | 136 | **OPEN, never run** | — |
| a ≥ 1, stage D | three | 680 | OPEN | — |
| a ≥ 1, stage E | two | 2,380 | OPEN | — |
| a ≥ 1, stage F | one | 6,188 | OPEN | — |
| a ≥ 1, box (every bit ≤ 17) | none | — | inside the k ≤ 220 census: 39 values | 528 |

So what's proved for a ≥ 1 is still 581's statement: **any solution has its two lowest free bits at 17 or below.** That's COMPUTER-ASSISTED.

### A3. Why stage C wasn't run here

Each stage-C slice is a full 536,887,296-cell sieve pass at roughly 1.5–3 minutes on this box (581 measured 3 minutes a slice at stage B). That's 3.4–7 hours for 136 slices, and the queue gave this build under an hour. The L = 120 kill was the finishable job, so it got the cores. Two things carry forward from 581 for whoever runs stage C:
- The shadow ghosts of 177,153 = 3 + 3 + 3¹¹ will turn up again, split one more time. 286,721 killed them at stage B because its 2-clock reaches 2⁷. It belongs in the sieve as a fixed tooth before stage C starts.
- The census has no a ≥ 1 solution with more than 2 bits ≥ 18. Stages C–F should therefore come back empty apart from ghosts, which is a strong lethal control on the run itself.

### A4. The eight-bit ghost (582)

The single surviving family in eight-bit stage C (a = 0, slice {2, 10, 16}) is a shadow of 2² + 2¹⁰ + 2¹⁶ + 2¹⁹ + 2²² = 3⁷ + 3¹⁴. Its trits are shifted by multiples of 2¹⁶, and no lock with a 3-clock of 2-part ≤ 2¹⁶ can see that shift. The primes that can see it have 2-clocks around 2²⁰·15, which means 32,768 lifts per free bit and a 2³⁰ × 2³⁰ join per state. I didn't find a cheaper prime in the budget, so it stays OPEN, exactly as 582 left it.

## Honest tag table

| claim | status |
|---|---|
| 576's class re-run: 0 survivors, least bound 48 (capped), 63 (uncapped) | COMPUTER-ASSISTED |
| 98 open classes at L = 120: 0 survivors, every B_120 ≥ 48 | COMPUTER-ASSISTED |
| all 132 classes dead, so the 47 cell clears 48 | COMPUTER-ASSISTED |
| 421's other 175 cells were certified at threshold 44 only | read from 421's log (every line says floor ≥ 44) |
| the other 175 cells at threshold 45: all NO SURVIVORS, so off-ray ceiling D − 45 | COMPUTER-ASSISTED |
| off-ray D − 46 and D − 48 (the 175 cells at thresholds 46, 48) | OPEN (priced at about 1.5 h and 3–4 h) |
| seven-bit weight 3 has exactly 57 solutions with trit exponents ≤ 60 (18 + 39) | COMPUTER-ASSISTED (fresh census) |
| seven-bit weight 3, a = 0 branch closed at 18 | COMPUTER-ASSISTED (550) |
| seven-bit weight 3, a ≥ 1 stages C–F | OPEN (never run) |
| seven-bit weight 3 closed across ℕ⁹ | **not claimed** |
| eight-bit weight 3 stage C ghost family | OPEN |
| 6/7 | not claimed |
