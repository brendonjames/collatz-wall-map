# Build 426: the all-ones adversary β = −1/2 is tame, but its children are not

**Headline.** I went straight at the in-class champion β = −1/2 = 111…1₃ and pulled it apart with exact sums up to m = 18. It turns out to be **much weaker than the ceiling**. V_m(−1/2) grows about 2.73× per trit, which is about 0.83 per trit, nowhere near 3.18809. The all-ones base itself, the "pinned spine", is the *least* dangerous point in its cylinder: it grows at exactly 2 per trit.

The danger lives one level over, in the one-trit-defect fibers. That's where this build made real progress:

1. **The defect has a clean two-branch structure (PROVED).** Missing the ridge at trit d shifts **one** of the two branches of the fiber by a third of a period, and leaves the other alone.
2. **A fast rigorous engine and a ladder.** The cell engine costs O(n·3ⁿN) instead of O(2ⁿ·3ⁿN) and is bit for bit equal to 403's. On top of it, the two-branch identity builds a (d+1)-trit cap from a d-trit table. Together they certify **T_(d+1)[exact d] < 3.18809^(d+1) for every d = 2…15** (403 stopped at 11).
3. **The depth-split theorem now covers ℓ(β) ≤ 15:** M_s(h) ≤ 0.6837·0.796676^⌊s/2⌋, which is **0.892567 per trit**, below the 0.892762 ceiling for **99.77% of units**. The global constant for large s drops to **0.0109×** 339's.
4. **The defect ratio is flat at 0.8673**, to four digits, from d = 11 to 14. A proof that it stays there for *every* d is still OPEN. With it, the global rate would reach the ceiling, but it still wouldn't go *below* it.

One measurement surprised me. On β = −1/2, the mass of the exact-depth-d group falls by **0.6273 per extra depth trit, which matches 2/3.18809 = 0.62733 to four digits** for d = 9…13. The deep groups decay at exactly the rate the ceiling predicts.

Folder: `allones426/`.

| file | what it does |
|---|---|
| `scripts/p0_426.py` | P0: depth formula for β = −1/2, exact V_m to m = 18, mass split by exact depth, the spine |
| `scripts/conv426.c` | fast rigorous cell engine (convolution form of 403's `tsup403`) |
| `scripts/run_caps426.sh` | the cap runs, d = 2…15 |
| `scripts/ladder426.c` | the two-branch ladder: the (d+1)-trit cap from the d-trit ridge table |
| `scripts/defect426.py` | the identity check, the cap table, engine lethal controls |
| `scripts/chain426.py` | 403's depth-split chain, reading 426's caps (paths changed only) |
| `scripts/e2_426.py` | three-group picture on β = −1/2 |
| `scripts/verify426.py` | writes `raw/verify.txt` |

The raw files are P0.txt/.json, E1_caps.txt, E1_ladder.txt, E1_caps_best.txt, E1_defect.txt, E2_chain.txt/.json, E2_threegroups.txt and verify.txt. The checkpoint's notes were used as the plan, and every one of them checked out.

---

## P0. β = −1/2, taken apart exactly (`raw/P0.txt`, `raw/P0.json`)

### The depth formula (PROVED, plus 2,046 checks)

For β = −1/2:

> β² − 4a⁴ = (1 − 16a⁴)/4 = (1 − 2a)(1 + 2a)(1 + 4a²)/4.

On bases a ≡ 1 (mod 3), the factors 1 − 2a and 1 + 4a² are both ≡ 2 (mod 3). So the depth is d(a) = v₃(1 + 2a), and 1 + 2a ≡ 0 (mod 3^d) exactly when a ≡ −1/2 = 11…1₃ (mod 3^d). In other words, **the depth is the length of the opening run of 1-trits of a.**
- I checked every base for m = 2…11 (2,046 bases) with 0 mismatches.
- The counts are explicit: 2^(m−1−d) bases of exact depth d < m, plus the single all-ones spine at depth m.

### V_m(−1/2), m = 1…18 (float sums of exact-reduced products)

| m | V_m(−1/2) | V_m / V_(m−1) | share of the global V_m |
|---|---|---|---|
| 10 | 9,981.76 | 2.820 | 0.7372 |
| 12 | 78,037.84 | 2.835 | 0.7854 |
| 14 | 582,720.75 | 2.761 | 0.8234 |
| 16 | 4,370,829.85 | 2.749 | — |
| 18 | 32,315,992.69 | 2.743 | — |

The shares for m = 10…14 reproduce 403's 0.737 / 0.742 / 0.785 / 0.798 / 0.823 digit for digit.

**Growth.** From m = 10 on, the step ratios sit at 2.70–2.83. That's about 0.83 per trit (√(2.74/4)), which is far below the ceiling's 3.18809 (0.8928 per trit).

Its share of the global max is still climbing at m = 14, so it may well stay the champion. But the global max grows at about the same gentle pace at these sizes (707,739 / 264,447 = 2.68 from m = 13 to 14). The ceiling is a property of the *bounds*, not of any β we can compute. (MEASURED.)

### Mass split by exact depth at m = 18

| depth | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | … | 18 (spine) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| share | .042 | .106 | .114 | .117 | .110 | .107 | .093 | .079 | .086 | .054 | .034 | .021 | .013 | … | .0038 |

The bulk sits at depths 2–7. The deep groups thin out geometrically (see E2).

### The spine (PROVED)

On a = (3^m − 1)/2 ≡ −1/2, βa⁻¹ = 1. So the spine's value is **∏ₜ |2cos(π/3ᵗ)| → 0.466275·2^m**, which matches P0 to every digit at m = 6, 10, 14 and 18. **It grows at exactly 2 per trit.**

The fiber argument gives this base a ×0.8235 whole-θ pin, but it doesn't need one: the base is harmless. What drives the champion is its *children* at depths 8…m−1.

---

## E1. The one-trit defect

### The two-branch identity (PROVED; `raw/E1_defect.txt`, 126 random-θ checks, max relative error 2.6 × 10⁻⁹)

> **F_(d+1)(θ; 2 + u·3^d) = |2cos(πθ/3)|·F_d(θ/3; 2) + |2cos(π(θ−2)/3)|·F_d((θ−2)/3 − u·3^(d−1); 2)**

*Proof.* The fiber sums over shifts μ·3ⁱ mod 3^(d+1). For i ≥ 1 these are 2·3ⁱ no matter what u is. Only the i = 0 shift carries u·3^d. Every 2·3ⁱ with i ≥ 1 is a multiple of 6, which leaves |2cos(πx/3)| unchanged. And f_(d+1)(x) = |2cos(πx/3)|·f_d(x/3). Pull out the first factor and the identity follows. ∎

**What it means.** The ridge (u = 0) adds two copies of the d-trit ridge fiber R = F_d(·; 2), which sit 2/3 apart. The defect slides the second copy a further **u·3^(d−1), a third of R's period**. The 13% loss is the cost of that slide: the two peaks stop overlapping.

So "uniform defect factor" is now a concrete statement about one function:

> **(overlap lemma, OPEN)** sup_x [a(x)R(x) + b(x)R(x − 2/3 − u·3^(d−1))] ≤ κ · sup_x [a(x)R(x) + b(x)R(x − 2/3)], with κ < 1 uniform in d.

I haven't proved it. The data says κ ≈ 0.8673.

### The fast engine (`conv426.c`)

F_n(·; μ) is the n-fold two-point convolution f ∗ ∏ᵢ(δ₀ + δ_(μ3ⁱ)). On cells, that becomes U ← U + shift(U, μ3ⁱN), applied n times to the same cell maxima ĝ that `tsup403` uses. It's the same sum over the same cells, so it gives the same bound at a cost of n·L instead of 2ⁿ·L.

**Regression, bit for bit:**
- 11,940.9354718952 (n = 8, N = 256, μ = 2);
- 12,004.6045079402 and 10,421.9440156775 (n = 8, N = 64, μ = 2 and 2185).

### The ladder (`ladder426.c`)

The identity turns a rigorous cell table of the d-trit ridge into a rigorous cap for the (d+1)-trit defect:
- x-cells of width 1/(kN) sit inside one inner cell for branch 1 and at most two for branch 2;
- each weight gets its exact max over the x-cell.

**Regression:** from the n = 8, N = 256 table, the ladder gives 33,075.02 for d = 8. The direct engine gives 33,034.00, so the ladder is 0.1% looser and on the safe side. It's what certified d = 15, where the direct run at N = 8 cells was too coarse (raw row: 116,394,897, above the ceiling, a cell-size failure and not a real one).

### The caps (COMPUTER-ASSISTED, rigorous cells; `raw/E1_caps.txt`, `raw/E1_ladder.txt`, `raw/E1_caps_best.txt`)

| d | n | N | ridge T_n(2) | T_n[exact d] | ratio | T^(1/n) | per trit | vs 3.18809ⁿ |
|---|---|---|---|---|---|---|---|---|
| 2 | 3 | 256 | 36.19 | 32.26 | 0.8913 | 3.183428 | 0.892108 | 0.9956 |
| 7 | 8 | 256 | 11,940.94 | 10,367.00 | 0.8682 | 3.176557 | 0.891145 | 0.9714 |
| 10 | 11 | 256 | 386,929.57 | 335,622.25 | 0.8674 | 3.179436 | 0.891549 | 0.9705 |
| 11 | 12 | 256 | 1,233,567.33 | 1,069,921.51 | 0.8673 | 3.180138 | 0.891647 | 0.9705 |
| **12** | 13 | 128 | 3,939,752.43 | 3,416,933.45 | 0.8673 | 3.181174 | 0.891792 | 0.9722 |
| **13** | 14 | 64 | 12,604,765.18 | 10,931,606.38 | 0.8673 | 3.182461 | 0.891973 | 0.9756 |
| **14** | 15 | 32 | 40,464,507.44 | 35,095,730.91 | 0.8673 | 3.184322 | 0.892233 | 0.9824 |
| **15** | 16 | ladder 32/k=4 | 130,335,985.70 | 113,100,388.14 | 0.8678 | 3.186702 | 0.892567 | 0.9930 |

All rows d = 2…15 are in `E1_defect.txt`. **Every one is below the ceiling.** The ratio is 0.86734 / 0.86730 / 0.86726 / 0.86732 for d = 11…14, which is flat.

The creep in the per-trit column (0.89165 → 0.89257) is partly cell slack: N halves at each new row, and the margin to the ceiling shrinks with it. The d = 15 margin is 0.7%. Going further needs either memory or the overlap lemma.

**The ridge alone is never certified**, as it must not be: T_n(2)^(1/n) = 3.3079 … 3.2147 for every row, all above 3.18809.

---

## E2. The chain and the three groups

### The depth-split chain with the new caps (`raw/E2_chain.txt`). PROVED (computer-assisted rigorous numerics)

This is 403's chain with the new caps, unchanged otherwise.

| theorem covers ℓ(β) ≤ | per trit | uncovered share of units |
|---|---|---|
| 11 (403) | 0.891647 | 1.16% |
| 12 | 0.891792 | 0.77% |
| 13 | 0.891973 | 0.51% |
| 14 | 0.892233 | 0.34% |
| **15** | **0.892567** | **0.23%** |

> **Every β with ℓ(β) ≤ 15: M_s(h) ≤ 0.6837·0.796676^⌊s/2⌋, which is 0.892567 per trit < 0.892762.**

That covers **99.77% of units**. The soundness check on data (group d = 8, exact sums) gives a max ratio of 0.277 ≤ 1.

**Global (every h).** The deep tail now starts at depth 16. For large m the global bound is **0.0109×** 339's (403 had 0.070×). The global *rate* is still 0.897791, because one cylinder still carries 339's caps.

### Three groups on β = −1/2 (`raw/E2_threegroups.txt`). MEASURED

Two-step growth per trit (√ of m → m + 2), at m = 14:

| group | growth |
|---|---|
| off-ridge (d ≤ 7) | 2.616 |
| exact depth (8 ≤ d < m) | 3.256 (falling: it gains a new depth every step) |
| spine | 2.000 |
| total | 2.739 |

**The exact-depth growth above 3.188 is influx, not a rate.** Each new m adds a new depth group. The cohort at fixed depth behaves as follows.

**Per-depth decay (m = 18):** mass(d+1)/mass(d) = 0.6274, 0.6273, 0.6273, 0.6272, 0.6267 for d = 9…13. **2/3.18809 = 0.62733.**

Each extra exact-depth trit halves the head count and multiplies the per-base mass by 4/3.18809 ≈ 1.2547. That's the ceiling rate showing up *inside* a single β, as a decay constant across depth. Beyond d = 14 the ratio drops (0.6247, 0.6168, 0.586) because those groups haven't had room to grow yet at m = 18. (MEASURED. The 4-digit match is the observation. Why it holds is HEURISTIC.)

### Does 100% of units drop to ≤ 0.892762?

- **Proved:** 99.77% (ℓ ≤ 15), at 0.892567.
- **CONDITIONAL:** if the overlap lemma holds with any κ that keeps T_(d+1)[exact d] ≤ 3.18809^(d+1) for all d, then 403's conditional argument applies. The group series Σ(2/3.18809)^d converges, and **every β gets V_m = O(3.18809^m), i.e. the global rate is 0.8927615.** That *reaches* the ceiling but doesn't beat it, because the ridge fiber's own rate tends to 3.18809 from above.
- **On the champion itself:** β = −1/2 runs at about 0.83 per trit, nowhere near the ceiling. Its deep cohorts decay at exactly 2/ceiling. So the champion isn't where the global bound loses. The loss is in the *bound* for the deep tail, which still falls back on 339's caps.

---

## Controls

| control | result |
|---|---|
| C1 engine regression | 11,940.9354718952 / 12,004.6045079402 / 10,421.9440156775 bit for bit ✓ |
| C2 flat μ = 0 | bound 65,536.000066 vs 4⁸ = 65,536 (ratio 1.000000001) ✓ |
| C3 exact ridge (lethal) | never certified: T_n(2)^(1/n) > 3.18809 on all 14 rows ✓ |
| C4 tamper | "exact depth 9" claimed with μ = 2 + 3⁹ inside a 9-trit fiber returns exactly the ridge (38,271.8729 both). The defect needs the missed trit to be inside the fiber ✓ |
| Ladder vs direct engine (d = 8) | 33,075.02 ≥ 33,034.00 (safe side, 0.1% looser) ✓ |
| Depth formula | 2,046 / 2,046 bases ✓ |
| P0 shares vs 403 | 0.7372, 0.7422, 0.7854, 0.7980, 0.8234 ✓ |
| Spine formula | exact match at m = 6, 10, 14, 18 ✓ |
| Chain soundness on data | 0.277 ≤ 1 ✓ |
| `blindspot_harness.py --selftest` | SELFTEST PASSED (`raw/verify.txt`) ✓ |

## Status ledger

| finding | tag |
|---|---|
| depth(a) = v₃(1 + 2a) = opening run of 1-trits, for β = −1/2 | PROVED |
| spine value ∏|2cos(π/3ᵗ)| ~ 0.4663·2^m | PROVED |
| two-branch identity for the one-trit defect | PROVED |
| T_(d+1)[exact d] < 3.18809^(d+1), d = 2…15 | COMPUTER-ASSISTED (rigorous cells; ladder for d = 15) |
| **ℓ(β) ≤ 15: 0.892567 per trit (99.77% of units)** | **PROVED** (computer-assisted rigorous numerics) |
| global constant ×0.0109 of 339's; global rate unchanged | PROVED |
| V_m(−1/2) grows ~2.73 per step (≈ 0.83 per trit) | MEASURED (m ≤ 18) |
| deep cohorts decay at 2/3.18809 per depth, to 4 digits | MEASURED |
| defect ratio flat at 0.8673 (d = 11…14) | MEASURED |
| overlap lemma (uniform κ) | OPEN |
| global rate = ceiling, given the lemma | CONDITIONAL |
| global rate below the ceiling | OPEN (no route here) |

## What I'd weld next

1. **The overlap lemma on its own.** It's a statement about one self-similar function R = F_d(·; 2) and its copy shifted by a third of a period. R satisfies the same two-branch identity with u = 0, so a ratio "profile" of R (its value at a third-period offset from the peak, relative to the peak) might be provable by induction on d. That would turn the CONDITIONAL line into a theorem.
2. **Use the 2/ceiling decay.** Every deep cohort of the champion decays at exactly 2/3.18809. If that's a theorem rather than a measurement, the deep tail of *every* β is a convergent geometric series, and the tail stops carrying 339's rate.
3. **Ladder deeper.** The ladder costs one d-trit table per step. Ladder over ladder (a coarser x-grid at each rung) could push d to 17 or 18 with the same memory, at a slowly growing slack.
