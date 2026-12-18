# Build 471 — d18sieve471: the mirrored legal-birth sieve, the decade-17 mirror T* record, and the first decade-18 numbers

Folder: `d18sieve471/`. Read-only deps: `birthsieve437/`, `mirrorbreak386/`, `etastar380/`, `b32cone433/`, `reposync411/`, `harness294/`. The engine was compiled to `/tmp/w471/` from `scripts/birthsieve471.c`. Every T* and T_cell quoted is exact, from integer brackets or plain fractions.

## The short version

1. **One engine now does all three tricks:** legal-birth pruning, the empty-class cut, and the mirror tube. In plain mode it reproduces 386's upper tube bit for bit on decades 1–16 (histograms, Tmax, champions, overflow lists). In legal-birth mode it gets the same Tmax and champion on all 16 decades. Its record-legal list equals brute force on [1, 10⁵] (COMPUTER-ASSISTED).
2. **The legal-birth rules flip under the mirror (PROVED).** In the lower tube the always-shadow children are k ≡ 0 mod 3. In the mirror they are **m ≡ 2 mod 3**, because the parent's mirror letter is the complement. The Φ < 3/4 glue test moves to m ≡ 0 mod 3 and runs on complemented letters. Transplanting the lower rule without flipping it is wrong 826 times below m = 4000 (lethal control L1).
3. **Decade-17 mirror T\* record = 135, exact**, at m = 79,699,774,322,057,803, i.e. **k₀ = −79,699,774,322,057,804**. That's 386's 137-cell straggler, and its T\* trails its cell depth by only 2, the smallest gap allowed. The runner-up is 131, four behind, so this is a lone spike (COMPUTER-ASSISTED).
4. **The full two-signed T\* ladder, decades 1–17**, is new on the mirror side:
   - mirror: 7, 19, 16, 29, 37, 50, 57, 57, 67, 73, 86, 91, 92, 107, 113, 121, **135**;
   - lower: 4, 11, 27, 34, 33, 41, 56, 55, 73, 72, 86, 95, 97, 103, 116, 126, 131.
   - **Best-of-two shift on T\*: 1.85 ± 0.33**, against the geometric-tail prediction 2.41 (z = −1.7). On T_cell, 433 got 2.12 ± 0.49.
   - The T\* residuals are mildly correlated across signs (+0.29, where T_cell gave +0.01).
   - So T\* is consistent with "one record process sampled twice" at under 2σ, but it leans low (MEASURED; cause HEURISTIC, below).
5. **First certified decade-18 numbers: T_cell ≥ 137 and T\* ≥ 134**, both from one mirror cell, m = 600,147,106,252,112,889 (k₀ = −600,147,106,252,112,890). We swept 14 slices of width 10¹⁵ (7 per sign, 1/900 of the decade each) in 10.3 minutes. A thin slice already ties the all-time cell record of 137 (COMPUTER-ASSISTED lower bounds).

---

## P0. The mirrored legal-birth engine (`scripts/birthsieve471.c`, `raw/P0_*`)

The engine is 437's `birthsieve437.c` with 386's switch added:
- **MIR = 1** walks positive m, steps it by m′ = (3m + (m mod 2))/2, and scores the interval with ε = 1 − (m mod 2). That is the cell of k₀ = −1 − m.
- Ceiling steps commute with bitwise complement (k_t(−1−m) = −1 − m_t). C7 checks this on real negative integers: 300 random m, 60 steps each.
- MIR = 0 is untouched 437.

**The flipped rules (PROVED).**
- **m ≡ 2 mod 3.** The parent is (2m−1)/3, which is odd, so its mirror letter is 0. Prepending a 0 scales every old tail by 2/3 and leaves them in order. The new tail at 0 can't cross before the child's tails do (it would need child tail ≥ 9/4 > 3/2). So **T(parent) = T(m) + 1 exactly**, and m is a shadow. This holds for T_cell and for T\*. (C8: every m < 4000.)
- **m ≡ 0 mod 3.** The parent is 2m/3, which is even, so its mirror letter is 1. The parent's tail at 0 is 1 + (2/3)·Φ, so the parent outlives m by one step iff **Φ₀(T−1) < 3/4 on the complemented letters**. That is 385's glue test, mirrored.
- **L1 (lethal):** using the lower tube's "m ≡ 0 mod 3 is always a shadow" in the mirror breaks the identity on 826 integers below 4000. The flip is not optional.

**Identity runs, decades 1–16.**

| check | result |
|---|---|
| MODE 0 vs 386 `E1_upper_d*` | histogram, Tmax, overflow count and champion identical on all 16 (C1) |
| MODE 1 (range-legal, LAZY, EMPTYCUT) | Tmax and champion identical on all 16 (C2) |
| MODE 2 (record-legal) vs brute force, m ≤ 99,999 | the global record lists are identical (C3) |
| decade 16 wall, MODE 0 / MODE 1 | 211.9 s / 206.9 s (1.02×; 1.40 G integers pruned) |

The speedup is what 437 predicted: the prune bites only on lone integers, and the empty cut only helps thin slices. A full decade gains almost nothing.

## E1. Decade 17, mirror side (`raw/E1_d17_mirror*.txt`, `scripts/tstar471.py`)

**Sweep.** The run covered all of [10¹⁶, 10¹⁷) in plain mode with EMPTYCUT, candidates at T_cell ≥ 118, in 988 s on 4 threads. (386 took 474 s for the same sweep; this machine is slower.) Plain mode was used on purpose: the glue drop is exact for T_cell but **not** for T\*, since a glued child's parent can die at step 0 under the infinite tail.

The run produced 239 candidates and 83 overflow cells, every one resolved exactly. The histogram and the overflow list are identical to 386's (C4).

| rank | T\* | m (k₀ = −1 − m) | T_cell |
|---|---|---|---|
| 1 | **135** | 79,699,774,322,057,803 | 137 |
| 2 | 131 | 25,161,129,681,864,775 | 133 |
| 3 | 130 | 37,741,694,522,797,163 | 132 |
| 4 | 129 | 56,612,541,784,195,745 | 131 |
| 5–7 | 128 | 84,918,812,676,293,618 / 72,118,394,967,235,147 / 45,828,808,966,819,321 | 130 / 130 / 131 |

- **Exact:** T\* ≤ T_cell − 2, and the best (135) is ≥ THR − 2 = 116. So no unprinted cell can beat it (C6).
- An independent fraction-only recomputation gives T\* = 135 and T_cell = 137 (C5).
- The decade's champion is the straggler from the overflow cells, and it beats the lower tube's 131 by four.

## E1b. The two-signed T\* ladder (`scripts/ladder471.py`, `raw/E1_ladder.txt`)

For each decade 1–16 the mirror engine was rerun with THR = (386's T_cell max) − 6, lowered until exact (every decade closed on the first try), then resolved exactly. The lower ladder is 380 + 433's.

| d | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lower T\* | 33 | 41 | 56 | 55 | 73 | 72 | 86 | 95 | 97 | 103 | 116 | 126 | 131 |
| mirror T\* | 37 | 50 | 57 | 57 | 67 | 73 | 86 | 91 | 92 | 107 | 113 | 121 | **135** |
| \|l−u\|/2 | 2.0 | 4.5 | 0.5 | 1.0 | 3.0 | 0.5 | 0.0 | 2.0 | 2.5 | 2.0 | 1.5 | 2.5 | 2.0 |

- Mean \|l−u\|/2 = **1.846 ± 0.332** (d = 5..17), against log_{4/3}2 = 2.409. That's z = −1.70.
- Slopes are 8.07 (lower) and 7.61 (mirror) per decade.
- The residual correlation is +0.29.

**Reading it (HEURISTIC).** The best-of-two shift is there and has the right sign and size, but it runs about a quarter low on T\*. Here's a plausible mechanism.

T\* = T_cell − gap, and the gap is ≥ 2 with a heavy mass right at 2 (380: 38.6% of cells). A decade's T\* champion is usually a cell whose gap is near 2, so T\* records are "cell records filtered through a small-gap coin". That filter thins the tail and shortens its scale below 1/ln(4/3). A shorter scale means a smaller best-of-two shift.

The mild residual correlation could be the same thing: in both tubes the small-gap requirement selects the same kind of word ending. Testing this needs the gap law conditioned on deep cells, per tube. That's OPEN.

## E2. Decade-18 scout (`scripts/e2_471.sh`, `scripts/e2sum_471.py`, `raw/E2_*`)

We ran 7 evenly spaced starts (1.00, 2.25, 3.50, 4.75, 6.00, 7.25, 8.50)·10¹⁷, each with width 10¹⁵, for both signs: 14 slices at about 44 s each, 10.3 min total, inside the 12-minute cap. Candidates at T_cell ≥ 116, with every overflow cell resolved exactly.

| slice start (×10¹⁵) | lower best T_cell / T\* | mirror best T_cell / T\* |
|---|---|---|
| 100 | 122 / 118 | 125 / 119 |
| 225 | 123 / 117 | 120 / 117 |
| 350 | 125 / 120 | 122 / 117 |
| 475 | **127** / **124** | 118 / 112 (T\* not exact in slice) |
| 600 | **127** / **125** | **137 / 134** |
| 725 | **128** / 123 | 117 / 111 (T\* not exact in slice) |
| 850 | 125 / 121 | 124 / 120 |

- **Certified: decade-18 T_cell ≥ 137 and T\* ≥ 134**, from m = 600,147,106,252,112,889 in the mirror (C11, recomputed independently).
- The lower tube's best is T_cell 128 and T\* 125 in these slices.
- Each slice is 1/900 of the decade, so a full decade's record should sit about log_{4/3}900 ≈ 23.6 steps above a typical slice best (~123). That suggests the decade-18 records will land around **145–150** (HEURISTIC).
- The 137/134 cell is therefore a lucky early find, not the record. In the spec's "≥ 136..142" window, 137 has already shown up.
- "T\* not exact in slice" means those two slices' bests sat below THR − 2. They are still valid lower bounds. They just aren't slice maxima.

## Claims

| Claim | Tag |
|---|---|
| Mirror legal-birth rules (m ≡ 2 mod 3 shadow; m ≡ 0 mod 3 glue on complemented Φ) | PROVED |
| Mirrored sieve = 386 on decades 1–16 (both modes); record list = brute force to 10⁵ | COMPUTER-ASSISTED |
| Decade-17 mirror T\* = 135 at k₀ = −79,699,774,322,057,804 (runner-up 131) | COMPUTER-ASSISTED, exact |
| Mirror T\* ladder d = 1..16 | COMPUTER-ASSISTED, exact |
| Best-of-two shift on T\*: 1.85 ± 0.33 vs 2.41 | MEASURED |
| Small-gap filter shortens the T\* tail scale | HEURISTIC |
| Decade 18: T_cell ≥ 137, T\* ≥ 134 | COMPUTER-ASSISTED (certified lower bounds) |
| Decade-18 records ≈ 145–150 | HEURISTIC |

## Files

| File | What |
|---|---|
| `scripts/birthsieve471.c` | 437 engine + MIR switch + mirrored legal-birth rules |
| `scripts/p0_471.sh`, `scripts/rec471.py` | identity sweeps; record-list brute force |
| `scripts/tstar471.py` | exact T\* / T_cell for both signs (integer bracket) |
| `scripts/ladder471.py` | mirror T\* ladder, two-signed fit |
| `scripts/e2_471.sh`, `scripts/e2sum_471.py` | decade-18 slices and summary |
| `scripts/verify471.py` | 12 checks + 1 lethal → `raw/verify.txt` (13/13 PASS) |
| `raw/harness.txt` | harness selftest PASSED |
