# Build 549: the lone 47 won't break. It survives L = 108, 60 and 90 at threshold 48. Meanwhile an early-exit engine, regressed exactly, pushes weight 54 to 2,550 parent cells

Folder: `floors54_c_549/`. Contents: `scripts/`, `raw/` and this file.

**Read-only deps used:** `floors54_522/` (the 30,465 parent cells and its three chain logs), `fast108_482/` (`fastlift482.c`, `fast482.h`, `chain482.py`), `floors50_421/` (`coweight421.c` and its `E2_coweight108.txt`), `raykiller405/` (`cold405.h`), `cyclotail341/` (`lib341.py`, for the exact orders o_L), `reposync411/`, `harness294/`. Binaries were compiled in `/tmp`. Nothing outside this folder was written.

| file | what it is |
|---|---|
| `scripts/fastlift549.c` | 482's lift engine with an early-exit digit sum (EARLY = 0 restores 482's arithmetic exactly). |
| `scripts/fast482_copy.h`, `scripts/cold405_copy.h` | Byte-for-byte copies of the archived headers. |
| `scripts/chain549.py` | 482's chain driver with its own work directory and log names. |
| `scripts/regress549.py` | Batch-by-batch comparison against 522's archived logs. |
| `scripts/coweight549.c` | 421's co-weight lifter plus extra moduli in any order, a class-sharing mode and a capped digit sum. |
| `scripts/verify549.py` | 17 checks. Writes `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`. |

---

## P0: the lone 47 cell

**Where it comes from.** For powers 2ⁿ off the 2⁸ shadow ray, 421 bounded the co-weight (how many trits are *not* 1) cell by cell. For each n-cell and each position D of the top trit it takes the best bound from several moduli 3^L − 1, and the cell's floor is the minimum over the lifts and over D. All 176 straggler cells cleared 44. After L = 108, 175 of them sat at 53 or more, and one cell, (c, t) = (531,440, 62,157), sat at **47**. That one cell is the reason D − 48 off the ray is out of reach.

**The queue's plan: L = 120 and 144.** Those moduli are exactly factored (lib341), but the lift is the problem. A residue known mod M after L = 108 has to be split into F = lcm(M, o_L)/M pieces:

| next modulus | lifts per residue after L = 108 |
|---|---|
| L = 120 | 5,542,648,395,519,895 ≈ 5.5·10¹⁵ |
| L = 144 | 3,163,455,044,349,872 ≈ 3.2·10¹⁵ |

At our engine's rate that's on the order of a million core-years. So the route as written is shut. (COMPUTER-ASSISTED pricing, exact)

**What I did instead.** I took the whole chain to threshold 48 and asked which (n, D) pairs actually carry the 47.

1. **Regression.** `coweight549.c` at threshold 44 reproduces 421's line for this cell exactly: 0 survivors, minimum 47. (COMPUTER-ASSISTED)
2. **Class sharing.** The L = 108 bound depends on n only through n mod o₁₀₈. Residues that agree mod G = gcd(M, o₁₀₈) have lifts that run through the *same* 551,853 classes. So each class is scanned once, and residues are only looked at when some bound in the class drops under the threshold. At threshold 48 that turns **118,558 residues into 6,916 classes**. On a test with survivors, class mode and the per-residue mode give identical residue and D-pair counts at every stage. (COMPUTER-ASSISTED)
3. **Capped digit sum.** The bound is 13 − wt(K) + S₃(V), and S₃ is summed from the low chunk up. Once the partial sum reaches the threshold the answer is decided, so the rest is skipped. Survivors stay exact.

**Results at threshold 48:**

| stage | residues in | residues out | D-pairs | min joint |
|---|---|---|---|---|
| L = 108 (class mode) | 118,558 | **14** | 18 | 47 |
| L = 60 (525,041 lifts each) | 14 | 909,104 | 1,348,704 | — |
| L = 90 (59,225 lifts each, class mode) | 909,104 | **924** | 1,188 | **47** |

So **the 47 survives L = 108, 60 and 90 together.** After L = 90 the modulus is at 120 bits, and every next useful modulus overflows the 128-bit residue arithmetic: L = 66 needs 9.1 million more lifts, L = 120 needs 2.1 billion. (COMPUTER-ASSISTED)

**The small moduli are useless here.** L = 24, 26, 27, 36, 39 cost nothing (F = 1) and prune nothing. L = 30, 28, 22 lift and prune nothing either. L = 49 takes 14 residues × 1,421 lifts to 19,711 survivors; that kept almost all of them, and the run after it was killed for memory at L = 45. The reason is simple: an L-trit bound can't be much more than L + 13 − wt(K), and for L ≤ 52 that usually sits below 48.

**Reading it (HEURISTIC).** A minimum that sits at exactly 47 through three independent large moduli doesn't look like a random dip. It looks like a structural low point of this cell, a D position where the 2-adic shape of n forces the upper trits to agree with something sparse. If that's right, **D − 48 off the ray may simply be false on this cell**, and the honest target is D − 47. That's the next question: find the actual (n, D) pairs among the 924 and look at what they share.

## E1: the early-exit engine and the weight-54 push

**The shortcut.** We only care whether a lift has S₃(y) < 54. The digit sum is peeled off in base-3³⁶ chunks from the low end, and every chunk adds something ≥ 0. So as soon as wt(K) + partial ≥ T, the lift is certainly not a survivor and the remaining chunks are skipped. Survivors are exact; the per-residue minimum is exact below T and reported as T above it.

**Regression against 522, batch by batch:**

- parents 0..269 (27 batches, archived): survivors identical at every stage of every batch; min-hist identical below 54 and identical above 54 once 522's values are capped at 54. (COMPUTER-ASSISTED)
- verify549 reruns parents 0..9 live with both builds: EARLY = 0 matches 522 exactly, min-hist included; EARLY = 1 matches up to the cap.

**The push.** One run from parent 1,300 with batches of 50, a 55-minute wall budget and 4 threads, on a box that was also running three other builds the whole time:

- **22 batches, parents 1,300..2,399 (1,100 parents), every one CLEARED: 0 survivors at L = 108.** All of them are bound-48 cells, the band right after 522's weakest 665. (COMPUTER-ASSISTED)
- Wall time 3,373 s against a 3,300 s deadline (the deadline is checked between batches, so the last batch finished past it).
- Every batch's L = 108 stage left **0 survivors**, and its min-hist sits entirely at 54 or above: on this band, the deep lift clears with no slack to spare, just as 522 saw.
- The log keeps one line per batch plus each stage's survivor count and min-hist: `raw/E1_chain549_T54_from1300.txt`.

**Profiling, honestly (MEASURED).** On a quiet box 522 ran at 0.72 s per parent. Here the push ran at 3.07 s per parent, because three other builds shared the four cores for the whole hour. So this log doesn't measure the early exit's speedup; the regression shows it's exact, and the per-lift saving is the skipped top chunk on most L = 108 lifts.

> **Certificate (COMPUTER-ASSISTED):** wt₃(2ⁿ) ≥ 54 for every n > 8 whose residue mod o₇₂ lies in one of 2,550 parent cells: 522's 1,450 (sorted parents 0..1,299 and 20,000..20,149) plus the 1,100 here (sorted parents 1,300..2,399). **wt₃(2ⁿ) ≥ 54 for every n > 8 stays OPEN** with 27,915 parents unrun.

## Claim tags

| claim | tag |
|---|---|
| Early exit is exact (survivors identical, min-hist identical below T) | COMPUTER-ASSISTED |
| wt₃ ≥ 54 on 2,550 parent cells | COMPUTER-ASSISTED |
| wt₃(2ⁿ) ≥ 54 for every n > 8 | OPEN |
| L = 120 / 144 lifts priced at 5.5·10¹⁵ / 3.2·10¹⁵ per residue | COMPUTER-ASSISTED |
| The 47 survives L = 108, 60, 90 at threshold 48 (924 residues) | COMPUTER-ASSISTED |
| Off-ray co-weight below D − 47 | OPEN |
| The 47 is structural, so D − 48 may be false on this cell | HEURISTIC |
