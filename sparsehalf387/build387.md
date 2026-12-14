# Build 387: sparse-weight extinction on the 3/2 half tube

Folder: `sparsehalf387/` (`scripts/`, `raw/`, this file). Synced from `skewgibbs355/` (E1h, CTRL), `skewduality352/` (E1.3), `halftube334/` (cell rules, `champ334.py`), `skewspec356/`, `fastcone328/` and `harness294/`. Everything is exact integer arithmetic: multi-limb C with an overflow guard, an independent Python tree, and big-integer re-verification of every champion. No floats touch the pruning.

---

## The short version

1. **The sparse-weight extinction theorem, as far as the machine reached (COMPUTER-ASSISTED, exact).**
   - **Every odd positive integer of binary weight ≤ 22, of any size whatsoever, leaves the half-open half tube within 253 steps** (252 legal digits).
   - The proof certificate is the weight-capped tree T_{≤22}^odd. It is finite, with exactly **92,901,717,181 nodes**, and it was walked in 22 minutes on 4 cores.
   - The closed tube [0, 1/2]: weight ≤ 20, within 226 steps, from 23,021,476,127 nodes.
   - All 42 champions (22 half-open, 20 closed) were re-run in plain big integers through 334's own stepper, and every one matched.

2. **Your saddle calculation is right: depth is linear in weight, not logarithmic.** s_min^odd(m) first reaches s = 1, 2, …, 22 at m = 1, 4, 10, 22, 36, 47, 66, 74, 86, 96, 114, 117, 127, 134, 150, 165, 172, 187, 203, 218, 222, 233.
   - The slope over s = 11..22 is **11.73 steps per unit of weight**. The coin model's price is 1/c* = **11.95**, where c* = 0.083687 solves H₂(c) = log₂(4/3).
   - A log₂m law misses by a factor of 1.6 in m (rms). 355's "about log₂m" was four points on the steep early part of a straight line.

3. **The tree grows by exactly 3.000 per weight level, not 3.5.**
   - R(K) = 3.000 to three decimals from K = 11 to 22, and nodes(K) = **1.9736 · 3ᴷ** at every K from 15 to 22.
   - The coin model gives exactly 3ᴷ: each new bit buys a fresh survival run with per-step survival 3/4, whose mean length is 3.
   - The factor 1.97 is a one-time bonus that the tree collects at weights 3–4.

4. **E2: the carry bias is real, but it's a low-weight transient, not a new constant.**
   - The free child outputs ε = 0 with probability 0.61 at weight 3 and 0.56 at weight 4. Then it's **0.5000 from weight ~12 on**.
   - The free and paid survival rates go 0.86/0.81 (w = 3) → **0.7500/0.7500** (w ≥ 15).
   - So the biased pole converges to 3.000, not 3.8–4.2. 355's flat Z(1/4) at m ≤ 28 came from a window still dominated by weights ≤ 8, where survival was boosted.

5. **P0.2's "critical detail" bites, and it kills one line of the brief.** T(2ᴮu) = B + T(3ᴮu) exactly, and 3ᴮu has unbounded weight. The brief's "every even 2ᴮ(1 + 2ᵃ) exits within B + 11" is **false**:
   - T(3ᴮ) alone reaches 47 at B = 967,234.
   - The records of T(3ᴮ) for B ≤ 10⁶ (4, 10, 21, 23, 25, 28, 30, 46, 47) grow like log_{4/3}B, exactly as you predicted in the same paragraph.

6. **The honest ledger line.** The flip-lemma induction turns each K into a finite computation. But "H_max(K) < ∞ for every K" is **exactly equivalent** to "no positive integer cell lives forever" (PROVED, both directions). So this is the open question, cut into an infinite ladder of finite certificates. We now hold the first 22 rungs. The C2 control shows what an infinite rung looks like: on the odd relay, 1 lives forever, so the weight-2 tree never closes.

**Premise fixes.**
- T_cell(1) is 4 as a cell depth (3 legal digits). The brief mixes the two conventions; this file states both everywhere.
- 352's K = 2, 3, 4 numbers (9, 21, 35) are legal digits.
- K = 24 would take about 3.3 h at ×3 per level. 22 was the honest stopping point.

---

## P0. Hand proofs and the equivalence (`raw/P0.txt`, `scripts/p0_387.py`)

### P0.1 K = 1 and K = 2 by hand (PROVED)

Cell rules (334): the offset interval is [A/D, B/D) with D = 2^(t+1), ε = k mod 2, A′ = max(3A − εD, 0), B′ = min(3B − εD, D) and k′ = (3k + ε)/2. The cell dies when A′ ≥ B′.

- **k₀ = 1:**
  - t = 0: k = 1, ε = 1, interval → [0, 1/4);
  - t = 1: k = 2, ε = 0, → [0, 3/8);
  - t = 2: k = 3, ε = 1, → [0, 1/16);
  - t = 3: k = 5, ε = 1, so 3·1 − 16 < 0 and the cell dies.
  - **T(1) = 4** (3 legal digits).
- **K = 2, k₀ = 1 + 2ᵃ.** By the template lemma the first a steps of k₀ equal those of 1. If a ≥ 4, k₀ ≡ 1 mod 16 and it dies at step 4 exactly like 1 (checked for a = 4..300). That leaves three integers:
  - 3 dies at step 2;
  - 5 (ε = 1, 0, 0, 0, 1, 1) dies at step 6;
  - **9** (ε = 1, 0, 1, 0, 0, 0, 0, 0, 1, 1) dies at step **10**.

  **So every odd integer of weight ≤ 2, in all of ℕ, has T ≤ 10.** ∎
- **Closed [0, 1/2]:** T_closed(1) = 6. So a ≥ 6 dies at 6. For a < 6, 1 + 2ᵃ gives 3 → 4, 5 → 9, 9 → 12, 17 → 6 and 33 → 10. **Weight ≤ 2 closed: T ≤ 12, at 9.** ∎

### P0.2 The equivalence theorem (PROVED)

**Nodes are integers.** The template lemma says the branch set after m steps depends only on k₀ mod 2ᵐ. So the node (r, m) of the odd residue tree (r odd, r < 2ᵐ, popcount ≤ K) is alive exactly when the *integer r itself* survives m steps, i.e. T(r) > m. Consequences:

- **(a) T_{≤K}^odd is finite ⟺ H_max(K) < ∞.** There are finitely many nodes per depth, so the tree is finite iff it has bounded depth. Its depth is H_max(K) − 1.
- **(b) The induction.** An odd integer of weight K is p + 2ᵃ, with p of weight K − 1 and a > topbit(p). If a ≥ T(p), then p + 2ᵃ ≡ p mod 2^T(p), so it dies at T(p). So anything that beats its parent has **a < T(p) ≤ H_max(K − 1)**, a finite list. Hence H_max(K) < ∞ follows from H_max(K − 1) < ∞, **provided each of those finitely many integers dies**. Therefore:

  **[H_max(K) < ∞ for every K] ⟺ [no positive odd integer cell lives forever] ⟺ [no positive integer cell lives forever].**

  The last step uses (c).
- **(c) Even starts.** k₀ = 2ᴮu has B zero digits, and each one maps the full cell [0, 1/2) onto [0, 3/4) ⊇ [0, 1/2). So after B steps the cell is the full cell of 3ᴮu, and **T(2ᴮu) = B + T(3ᴮu) exactly** (0 failures for B < 60 and u ∈ {1, 3, 5, 9, 265}).
  - S₂(3ᴮu) grows with B, so **no bound of the form B + H_max(S₂(u)) exists**.
  - Records of T(3ᴮ) over B ≤ 10⁶ (exact, via 3ᴮ mod 2²⁵⁶):

    | B | 0 | 2 | 66 | 642 | 1,154 | 6,082 | 28,738 | 36,802 | 967,234 |
    |---|---|---|---|---|---|---|---|---|---|
    | T(3ᴮ) | 4 | 10 | 21 | 23 | 25 | 28 | 30 | 46 | 47 |

    That tracks log_{4/3}B (47.9 at the last record).

**So the uniform statement is about odd integers only:** every odd k₀ with S₂(k₀) ≤ K has T(k₀) ≤ H_max(K), at any bit length.

---

## The engine (`scripts/sparsehalf387.c`) and its cross-checks

**Integer DFS.** Start from p = 1. For each integer, run its cell until it dies, storing the state (k_t, A_t, B_t) at every step. A child p + 2ᵃ (a from topbit + 1 to T(p) − 1) starts at step a from p's state, with 3ᵃ added to k (the flip lemma). At weight K there are no children: the integer just runs to death, which is the brief's fast-forward. It is exact by the same lemma.

**Arithmetic.** It uses 12 × 64-bit limbs, but each step touches only the limbs that the bounds k_t < 2·3ᵗ and A, B ≤ 2^(t+1) allow. There is a hard headroom guard on every step. The guard caught one real bug during development: a replayed task root needs its own limb count until 3ᵗ catches up. That was fixed and re-run, and the result is split-invariant (split 3 vs 9: identical output).

**Cross-checks (all exact):**
- **Independent Python residue tree to K = 10, both tubes.** Every node is re-checked from scratch with `champ334.run`. Node counts by weight, H by weight, least champions and the s_min steps all agree:
  - half-open 3, 9, 36, 154, 477, 1409, 4255, 13017, 38972, 116442;
  - closed 5, 21, 64, 276, 949, 3134, 9393, 28531, 86749, 260117.
- **Brute force over all 41,728 odd integers below 2⁶⁴ with popcount ≤ 4:** best T = 4, 10, 22, 36 at 1, 9, 265, 2,097,417. That's 352's table and the tree's champions.
- **355's s_min^odd:** 1, 2, 3, 4 first at m = 1, 4, 10, 22, with minimizers 5, 13, 53 ✓.

---

## E1. The tree, K = 1..22 (`raw/E1_halfopen_K22.txt`, `raw/E1_E2_halfopen_analysis.txt`)

| K | nodes of weight K | \|T_{≤K}\| | R(K) | H_max (cell) | legal | K/H_max | champion (bit positions) |
|---|---|---|---|---|---|---|---|
| 1 | 3 | 3 | — | 4 | 3 | 0.250 | {0} |
| 2 | 9 | 12 | 4.000 | 10 | 9 | 0.200 | {0, 3} = 9 |
| 3 | 36 | 48 | 4.000 | 22 | 21 | 0.136 | {0, 3, 8} = 265 |
| 4 | 154 | 202 | 4.208 | 36 | 35 | 0.111 | 2,097,417 |
| 5 | 477 | 679 | 3.361 | 47 | 46 | 0.106 | 538,968,329 |
| 6 | 1,409 | 2,088 | 3.075 | 66 | 65 | 0.091 | {0,2,4,5,24,37} |
| 8 | 13,017 | 19,360 | 3.052 | 86 | 85 | 0.093 | |
| 10 | 116,442 | 174,774 | 2.996 | 114 | 113 | 0.088 | |
| 12 | 1,050,671 | 1,574,992 | 3.004 | 127 | 126 | 0.094 | |
| 14 | 9,440,182 | 14,163,514 | 2.999 | 150 | 149 | 0.093 | |
| 16 | 84,965,800 | 127,448,847 | 3.000 | 172 | 171 | 0.093 | |
| 18 | 764,626,497 | 1,146,940,144 | 3.000 | 203 | 202 | 0.089 | |
| 20 | 6,881,563,721 | 10,322,383,529 | 3.000 | 222 | 221 | 0.090 | |
| 21 | 20,644,845,327 | 30,967,228,856 | 3.000 | 233 | 232 | 0.090 | |
| **22** | **61,934,488,325** | **92,901,717,181** | **3.000** | **253** | **252** | **0.087** | 222-bit, below |

The full table for every K is in the raw file. The K = 22 champion is

  k₀* = 3,425,943,702,219,605,769,632,406,882,485,436,424,811,088,651,220,338,989,994,929,553,461

with bits {0, 2, 4, 5, 24, 37, 61, 70, 75, 90, 93, 106, 115, 121, 126, 159, 164, 179, 201, 211, 215, 221}. Its depth is T = 253, confirmed in big ints.

**The champions are a family.** From weight 6 on, every champion starts with the same six bits {0, 2, 4, 5, 24, 37}, which is 137,455,730,741, the K = 6 champion. The champions at K = 18–22 all contain the K = 18 champion's 18 bits, and those contain the K = 15 champion's 15 bits {0, 2, 4, 5, 24, 37, 61, 70, 75, 90, 93, 106, 115, 121, 126}. Long survivors are built by adding one well-timed bit to an earlier long survivor, just as the flip lemma says they must be.

**Closed tube (`raw/E1_closed_K20.txt`):** H_max = 6, 12, 24, 38, 52, 67, 75, 90, 103, 117, 127, 129, 140, 153, 166, 174, 189, 206, 222, **226** for K = 1..20. There are 23,021,476,127 nodes, R(K) → 3.000, and the slope is 11.39 steps per weight. The closed tube adds 1 to 10 steps over the half-open one at the same K. It has the same champion integer at every K except 11 and 13.

### s_min^odd(m): linear (COMPUTER-ASSISTED to m = 252, MEASURED slope)

First depth reached by each minimum weight (half-open):

| s | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| m | 1 | 4 | 10 | 22 | 36 | 47 | 66 | 74 | 86 | 96 | 114 | 117 | 127 | 134 | 150 | 165 | 172 | 187 | 203 | 218 | 222 | 233 |

- Increments: 3, 6, 12, 14, 11, 19, 8, 12, 10, 18, 3, 10, 7, 16, 15, 7, 15, 16, 15, 4, 11. They are noisy, as records always are, but they hover around 12 and don't double.
- Least-squares slope over s = 11..22: **11.73 steps per weight**. Coin model: **11.95**.
- The model's expected-count depth m_model(K) (where C(m − 1, K − 1)(3/4)ᵐ = 1) is 238 at K = 22. The true record H − 1 = 252 sits 4–17 above it at every K, which is what an extreme of a 3ᴷ-sized population does.

**Verdict (HEURISTIC + MEASURED):** H_max(K) ≈ 11.9·K + O(log K). Linear, as your saddle says. **The log₂m guess is dead.**

---

## E2. Coin model vs the real carries (`raw/E1_E2_halfopen_analysis.txt`)

**Independent coins (exact constants).** Each node has a free child (cost 0) and a paid child (cost 1), each alive with probability 3/4. That gives:
- G(x) = (3/4)(1 + x), G(0) = 3/4, with pole x* = 1/3, so the growth is **3.000 per weight**;
- weight-K nodes at depth m: C(m − 1, K − 1)(3/4)ᵐ, which **sums to exactly 3ᴷ**;
- linear price c* = H₂⁻¹(log₂(4/3)) = **0.083687 bits per step = 11.949 steps per bit**.

**The real tree**, measured at every node of weight w:

| w | P(free child's digit is 0) | s_free | s_paid | pole (1 − s_free)/s_paid | 1/pole | steps per bit |
|---|---|---|---|---|---|---|
| 2 | 0.556 | 0.778 | 0.556 | 0.400 | 2.50 | 12.5 |
| 3 | **0.611** | **0.861** | **0.806** | 0.172 | **5.80** | 28.5 |
| 4 | 0.558 | 0.812 | 0.779 | 0.242 | 4.14 | 18.4 |
| 5 | 0.509 | 0.748 | 0.734 | 0.343 | 2.92 | 11.7 |
| 8 | 0.503 | 0.751 | 0.753 | 0.330 | 3.03 | 12.1 |
| 12 | 0.5002 | 0.7503 | 0.7496 | 0.3331 | 3.002 | 11.97 |
| 15–21 | **0.5000** | **0.7500** | **0.7500** | **0.3333** | **3.000** | **11.95** |

**Reading.** Your instinct was right that the free child prefers the safe digit 0. It does so with probability 0.61 at weight 3. But that is a **boundary layer**: low-weight integers are short, and their first ~20 steps are 1-free, low-bit dynamics. By weight 12 the free child's digit is a fair coin to four decimals, and both survival rates sit at exactly 3/4. The bias leaves one trace, which is the constant 1.9736 in nodes(K) = 1.9736·3ᴷ: weights 2–4 grew by 4.0, 4.0, 4.2 instead of 3.

**Why 355 saw Z(1/4) flat.** Over m ≤ 28 the residue tree was made almost entirely of weight ≤ 8 integers. In that layer, s_free + ρ·s_paid at ρ = 1/4 is 0.86 + 0.20 = 1.06 (w = 3) and 0.81 + 0.19 = 1.00 (w = 4), instead of 0.9375. So the plateau was real but temporary. At high weight the biased and independent predictions coincide: 1.1250, 1.0000, 0.9375 and 0.8438 at ρ = 1/2, 1/3, 1/4 and 1/8. So **Z_m(ρ) → 0 for every ρ < 1/3 is what the deep tree predicts** (HEURISTIC: the rates are measured, and the limit isn't proved).

---

## Controls (`raw/P0.txt`, `raw/CTRL_harness_selftest.txt`)

| Control | Expected | Got |
|---|---|---|
| C2 odd relay, u₀ = 3 (popcount 2) | weight-2 tree infinite | all 199 integers 1 + 2ᵃ (a < 200) and u₀ = 3 hit the 200-step cap; the induction has no finite T(parent) to stop it |
| even start 2ᴮ | T = B + T(3ᴮ) | exact (300 checks); T(3ᴮ) records to 47 at B = 967,234 |
| closed vs half-open | closed ≥ half-open | +1 … +10 steps per K; identical champion integers at 18 of 20 weights (not 11, 13) |
| Python tree, K ≤ 10, both tubes | node-for-node | identical |
| big-integer champion check | all match | 42 of 42 |
| fast-forward on/off | identical | weight-K leaves are plain runs; the NB = 12 (closed-capable) binary in half-open mode gives byte-identical output at K = 10 |
| split invariance | identical | split 3 vs 9 at K = 12 and split 4 vs 6 at K = 16: identical |
| harness selftest | pass | SELFTEST PASSED |

---

## Status ledger

| Claim | Tag |
|---|---|
| Odd weight ≤ 2: T ≤ 10 (half-open), ≤ 12 (closed), all of ℕ | PROVED (hand) |
| Tree finite ⟺ H_max(K) < ∞; [all K finite] ⟺ [no eternal integer cell] | PROVED |
| T(2ᴮu) = B + T(3ᴮu); no uniform even bound | PROVED; records of T(3ᴮ) to B = 10⁶ COMPUTER-ASSISTED |
| **Every odd integer of weight ≤ 22 dies within 253 steps (half-open); ≤ 20 within 226 (closed)** | **COMPUTER-ASSISTED** (exact tree, independent cross-checks, 42/42 champions) |
| \|T_{≤22}\| = 92,901,717,181; nodes(K) = 1.9736·3ᴷ; R(K) → 3.000 | COMPUTER-ASSISTED / MEASURED |
| s_min^odd first-reach depths for s ≤ 22; slope 11.73 vs 11.95 | COMPUTER-ASSISTED / MEASURED |
| H_max(K) ≈ 11.95 K (linear) | HEURISTIC (coin model) + MEASURED to K = 22 |
| Carry bias: p₀ 0.61 → 0.5000, survival → 3/4, 3/4 | MEASURED |
| H_max(K) < ∞ for every K | **OPEN**, and equivalent to the original question |

## Audit 269 table (Build 387)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | the flip-lemma induction; nodes = integers; the equivalence [all K bounded] ⟺ [no eternal integer cell]; the even-start law (PROVED) |
| **B** (heights and size) | sparse integers of every size up to weight 22 are bounded uniformly. This is the first statement in the archive that covers integers of **unbounded size** by a finite certificate |
| **C** (statistics) | growth exactly 3 per weight; transient carry bias; the linear price 11.95 steps per bit (MEASURED / HEURISTIC) |
| **D** (finite window) | trees to K = 22 / 20, 9.3·10¹⁰ + 2.3·10¹⁰ nodes; T(3ᴮ) to B = 10⁶ (COMPUTER-ASSISTED) |
| **Closure axis** | C2 odd relay: the same tree never closes (1 lives forever); the closed tube adds a few steps and changes nothing structural |
| **Empty cell** | **Still empty, now with 22 rungs certified.** Any eternal positive real would sit in an eternal cell whose odd core 3ᴮu has some weight K*. This build rules out K* ≤ 22. The coin model says the weight a survivor would need grows by one bit per ~12 steps, so a survivor has to be "dense" in exactly the way that the 3/4 survival rate punishes. |

## Standing benchmarks after 387

| Benchmark | Before | Now |
|---|---|---|
| s_min^odd(m) | 1, 2, 3, 4 at m = 1, 4, 10, 22 (355) | **s = 22 at m = 233**; exact to m = 252 |
| Sparse half-tube bound | K ≤ 4 inside N ≤ 40 bits (352) | **K ≤ 22, all of ℕ: T ≤ 253** (closed K ≤ 20: 226) |
| Steps per bit of weight | "~log₂m" (355) | **11.73 measured, 11.95 coin model** |
| Tree growth per weight | "~3.5" (brief) | **3.000 exactly; nodes = 1.9736·3ᴷ** |
| Even starts | "B + 11" (brief) | **B + T(3ᴮu); T(3ᴮ) reaches 47 by B ≈ 10⁶** |

## What I'd weld next

1. **Prove the 3.** The per-weight ratio is 3.000 to four digits, and the coin model's 3ᴷ is exact. The mechanism should be the 334 sieve's S(r) ~ c(3/4)ʳ restricted to one fresh bit: a child born at step a sees the residue class of its new bit evolve like a uniformly random class. If that can be made exact (a renewal argument on the class of p + 2ᵃ mod 2^(a+j)), then nodes(K)/3ᴷ → constant is a theorem, and so is the linear depth law in expectation.
2. **Grow the champion stem.** The records from K = 18 to 22 all extend one 18-bit stem. A targeted search that only extends the current champion stem by 1–3 bits could reach K = 30+ cheaply. That would give lower bounds on H_max(K) for large K and test the 11.95 slope beyond 22. Since it's not exhaustive, it gives no upper bounds.
3. **The weight of 3ᴮu for survivors.** The equivalence says an eternal cell would force an odd core of finite weight K*. For the 334/386 decade champions, compute S₂(3ᴮu) of their odd cores and plot T against weight. If every known long survivor sits at or below the 11.95·K line, the line is the honest frontier map for the empty cell.

## Files

| file | what it does |
|---|---|
| `scripts/sparsehalf387.c` | the exact weight-capped integer-tree engine (half-open; closed with -DNB=12), OpenMP, overflow guard |
| `scripts/run387.sh` | the K = 22 half-open, K = 17 and K = 20 closed runs |
| `scripts/p0_387.py` | hand-proof traces, flip-lemma checks, even starts and T(3ᴮ) to 10⁶, independent Python tree to K = 10, popcount ≤ 4 brute force, C2 control |
| `scripts/analyze387.py` | per-K tables, coin-model comparison, big-integer champion re-verification, s_min^odd, E2 bias tables |
| `raw/` | P0.txt, E1_halfopen_K22.txt, E1_closed_K17.txt, E1_closed_K20.txt, E1_E2_halfopen_analysis.txt, E1_E2_closed_analysis.txt, CTRL_harness_selftest.txt |
