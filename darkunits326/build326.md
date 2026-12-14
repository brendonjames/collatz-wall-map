# Build 326: Pinning the top half on Route B. The pinned pool is real, the 12^k growth is real, and the proof is not there yet

Folder: `darkunits326/`.
- `scripts/pinned326.c`: the exact pool engine, max over all units α.
- `scripts/gram326.py`: the pair structure.
- `scripts/kloost326.py`: the stationary-phase lemma and the completion count.
- `scripts/controls326.py`, `scripts/ivcheck326.py`.
- Raw output: `raw/`.

A note on words. Per the project rules I don't use the usual labels:
- "power-mean step at exponent r" is the inequality that turns Σ_A |H| into (count)^(1−1/r)·(Σ|H|^r)^(1/r);
- "the squaring step" is that step at r = 2;
- "inverse sums" are sums of e((h x + c x⁻¹ + …)/N) over units x.

---

## The short version

**1. Your pinning observation is right (PROVED, one line).** For an honest integer A ∈ [1, 3^k), the bottom half v₀ = αA⁻¹ mod 3^k fixes A, and A fixes all 2k − 1 trits of v_A. So completing the Cantor set only to the integers P_k = {1 ≤ A < 3^k, 3 ∤ A} gives a pool of 2·3^(k−1) pinned units instead of 314's 2·3^(2k−2). It's 3^(k−1) times smaller.

The dark-unit test works as you said: v₀ = 1 happens only at A = α mod 3^k, and only if that residue is in C_k. Better still, **for k ≥ 5 the worst α has no dark unit at all** (its α mod 3^k isn't in C_k). The extremal configuration isn't driven by darkness once k is moderate.

**2. The pinned pool really grows like about 12^k (MEASURED, exact to k = 7, max over all units α).**

| k | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| max_α Z_pinned(2) / 12^k | 0.229 | 0.277 | 0.278 | 0.319 | 0.318 | 0.385 |
| growth per level | — | 14.5 | 12.0 | 13.8 | 12.0 | 14.5 |

- The growth averages about 13 per level, nowhere near your 20.09 threshold.
- The fixed-level square-root bound it gives on M_(3k−1) is 0.5078, 0.3417, 0.2096, 0.1375, 0.0841, 0.0567. That is about **0.866 per trit**, with marginal rates 0.85–0.88.

**3. The proof in E2 doesn't go through, and the reason is exact.**
- The 3-adic stationary-phase lemma is true and elementary (PROVED below): |K| ≤ 2·3^(k+j) on shell j, and K vanishes off that shell.
- But the completion count drops a factor 3^k. After completing the interval [1, 3^k) mod 3^(2k−1), each pair costs about 3^(k−1/2)·log, not O(1).
- That is the size of the trivial bound: at k = 4, the completed bound on one pair is 53.6 against a trivial bound of 54.
- The interval has length 3^k, and the modulus is 3^(2k−1). That puts it exactly at the square-root threshold, where completing buys nothing.

**4. A sharper obstruction (MEASURED).** Even perfect square-root cancellation pair by pair can't do it.
- The pair sums S(B, B′) have rms ≈ 0.82·3^(k/2) in **every** valuation shell j (no bottleneck shell, and no good shell either).
- So any bound that treats pairs separately is at least Σ_pairs |S|, which grows like 29^k (measured 12^k × 0.76, 1.86, 4.63, 11.2, 26.6, 62.4).
- 29 is above 20.09, so pair-by-pair bounds are dead below 0.9253.
- The true Z ≈ 12^k comes from cancellation **between** pairs.

**5. One exact piece of the brief's diagonal claim (PROVED, corrected).** The B₀ = B₀′ block of Z_pinned(2) is **exactly 12^k/6** for every α and every k. It's not 4·12^(k−1). Your orthogonality is right except on pairs B₁, B₁′ that differ only in their top digit. There the complete unit sum mod 3^k is −3^(k−1), not 0, and that halves the block.

**Verdict.** Rung 3a stays at **0.925936 (PROVED)**. Route B with the pinned pool is now **CONDITIONAL 0.8491** on a cleaner hypothesis: max_α Σ_(A∈P_k) |Q·G|² ≤ C·12^k. The hypothesis is now about an honest interval, not a Cantor set, and it's measured true to k = 7. The proof is OPEN, and E2 says exactly what any proof has to do: beat square-root size on inverse sums **at** the square-root length, and use cancellation across pairs.

---

## P0. Premise checks

### P0.1 The pools, exact for k = 2..7 (`raw/P0_1_pools.txt`, `.json`, `raw/engine_out/`)

`pinned326.c` sweeps every unit α mod 3^(2k−1). At k = 7 that's 1,062,882 values of α, 4 cores, about 10 min. For each α it computes H_a(v) = |Q_a(v)|·|G_k(v)| on all units, then:
- the triangle over C_k;
- the power-mean bound at r over C_k (exact), over P_k (pinned) and over all units (314);
- Z_pinned(2) = Σ_(A∈P_k) H².

The triangle column reproduces 301 and 314: 0.3648, 0.2264, 0.1206, 0.0607.

| k (s) | triangle over C_k (per trit) | μ_∞ | Z_pinned(2) | / 12^k | mean_(P_k) \|Q\|² / 2^(k−1) |
|---|---|---|---|---|---|
| 2 (5) | 0.3648 (0.817) | 0.4667 | 33.0 | 0.229 | 1.42 |
| 3 (8) | 0.2264 (0.831) | 0.3533 | 478.1 | 0.277 | 1.34 |
| 4 (11) | 0.1206 (0.825) | 0.3131 | 5757.8 | 0.278 | 1.34 |
| 5 (14) | 0.0607 (0.819) | 0.2724 | 79306.8 | 0.319 | 1.33 |
| 6 (17) | 0.0286 (0.811) | 0.2236 | 949208.5 | 0.318 | 1.23 |
| 7 (20) | **0.0143 (0.809)** | 0.2158 | 13808372 | 0.385 | 1.14 |

**Power-mean bounds on M_(3k−1)** (pinned pool; per trit in brackets; Cantor pool / all units for comparison at k = 7):

| r | k = 2 | 3 | 4 | 5 | 6 | 7 | k = 7: Cantor / all units |
|---|---|---|---|---|---|---|---|
| 2 | 0.508 (0.873) | 0.342 (0.874) | 0.210 (0.868) | 0.138 (0.868) | 0.084 (0.865) | **0.057 (0.866)** | 0.033 / 1.007 |
| 2.8 | 0.466 (0.858) | 0.321 (0.868) | 0.203 (0.865) | 0.145 (0.871) | 0.090 (0.868) | 0.069 (0.875) | 0.053 / 0.370 |
| 4 | 0.444 (0.850) | 0.315 (0.866) | 0.212 (0.869) | 0.166 (0.880) | 0.106 (0.877) | 0.093 (0.888) | 0.079 / 0.207 |
| ∞ | 0.467 | 0.353 | 0.313 | 0.272 | 0.224 | 0.216 (0.926) | same |

**Marginal per-trit rates** (X(k)/X(k−1))^(1/3):

| | 2→3 | 3→4 | 4→5 | 5→6 | 6→7 |
|---|---|---|---|---|---|
| triangle | 0.853 | 0.811 | 0.796 | 0.778 | 0.794 |
| pinned, r = 2 | 0.876 | 0.850 | 0.869 | 0.849 | 0.877 |
| pinned, r = 2.8 | 0.883 | 0.858 | 0.895 | 0.851 | 0.918 |
| all units, r = 2.8 (314) | 0.963 | 0.976 | 0.963 | 0.972 | 0.964 |

So pinning recovers almost everything the all-unit completion threw away. At r = 2, the all-unit pool is useless (above 1 at k = 7), and the pinned pool is at 0.057. The best pinned exponent is r = 2, not 2.8: the pool is now small enough that the plain squaring step wins.

**Interval re-check** (`raw/IVCHECK.txt`, `mpmath.iv`, 30 digits):
- Z_pinned(2) at k = 2, α = 19 is in [33.00960632325197, …]. The engine says 33.009606.
- The triangle at k = 3, α = 163 is in [0.2263913354988645…]. The engine says 0.2263913341, a relative gap of 6·10⁻⁹ from storing H as float32.

The fixed-level numbers are therefore good to about 10⁻⁷ relative. They are COMPUTER-ASSISTED bounds on M_s at s = 5, 8, …, 20 only. **No all-s statement follows from them.**

### P0.2 The dark unit, done properly (PROVED)

If αA⁻¹ ≡ 1 mod 3^k with 1 ≤ A < 3^k, then A ≡ α mod 3^k, so A = α₀ := α mod 3^k (as an integer). So:
- v₀ = 1 occurs for at most one A, and only if α₀ ∈ C_k;
- for that A, the top half is w = (αα₀⁻¹ − 1)/3^k mod 3^(k−1), fixed by α₁ = ⌊α/3^k⌋;
- for every other A ∈ C_k, v₀ = α₀A⁻¹ mod 3^k ≠ 1.

What the engine shows at the argmax of the triangle:

| k | worst α | α mod 3^k | in C_k? |
|---|---|---|---|
| 2 | 19 | 1 | yes (dark) |
| 3 | 163 | 1 | yes (dark) |
| 4 | 1216 | 1 | yes (dark) |
| 5 | 15038 | 215 | **no** |
| 6 | 142073 | 647 | **no** |

From k = 5 on, the worst α has no dark unit at all. The extremal triangle comes from many moderately large terms, not one resonant one. That's the "scrambled top halves" you predicted, seen directly.

---

## E1. Pinned vs Cantor vs all units

The three pools at the same exponent (r = 2.8 shown above, r = 2 below), k = 7:

| pool | size | bound on M₂₀ |
|---|---|---|
| Cantor C₇ (exact power-mean) | 64 | 0.0327 (r = 2) |
| pinned P₇ | 1458 | 0.0567 (r = 2) |
| all units (314) | 1,062,882 | 1.007 (r = 2) |
| triangle (no power mean) | — | 0.0143 |

**Way 1 (a block bound that beats 0.9250):** not available. The pinned pool has no product structure in k. Q_a is a quadratic sum over D_(k−1), not a digit product. And A ∈ [1, 3^k) is archimedean: its top half is fixed by the product A·(A⁻¹ mod 3^k)/3^k. So there's no analogue of 301's shifted lemma S_(a+c) ≤ S_a·S_c. The fixed-level numbers can't be chained.

**Way 2 (the L² mean of Q on the pinned pool):** max_α mean_(P_k) |Q|²/2^(k−1) = 1.42, 1.34, 1.34, 1.33, 1.23, 1.14. That's bounded and even drifting down, which is square-root behaviour on average (MEASURED). It feeds the same CONDITIONAL as before.

---

## E2. Stationary phase, the completion count, and where the argument breaks

### E2.1 The lemma (PROVED, `raw/E2_kloost.txt` checks it)

Let N = 3^(2k−1) and K(h, c₁, c₂) = Σ over units x mod N of e((h x + c₁ x⁻¹ + 3^k c₂ x⁻²)/N). If j = v₃(c₁) < k − 1, then **K = 0 unless v₃(h) = j, and |K| ≤ 2·3^(k+j)**.

*Proof.*
1. Write x = x₀ + 3^k y, with x₀ a unit in [0, 3^k) and y ∈ [0, 3^(k−1)).
2. Then x⁻¹ ≡ x₀⁻¹ − 3^k y x₀⁻² (mod N), because the product is 1 − 3^(2k)y²x₀⁻² ≡ 1. Also 3^k x⁻² ≡ 3^k x₀⁻² (mod N), since the correction carries 3^(2k).
3. So the phase is (h x₀ + c₁ x₀⁻¹ + 3^k c₂ x₀⁻²)/N + y(h − c₁x₀⁻²)/3^(k−1).
4. The y-sum is a complete linear sum mod 3^(k−1). It equals 3^(k−1) if h ≡ c₁x₀⁻² (mod 3^(k−1)), and 0 otherwise.
5. With v₃(c₁) = j < k − 1, that congruence needs v₃(h) = j and x₀² ≡ (c₁/3^j)/(h/3^j) mod 3^(k−1−j). A unit has at most 2 square roots mod 3^(k−1−j), and they lift to at most 2·3^(j+1) units x₀ mod 3^k.
6. So |K| ≤ 3^(k−1)·2·3^(j+1) = 2·3^(k+j). ∎

Check: 132 random triples at k = 2..4. K = 0 in all 29 cases with v₃(h) ≠ j. Every other case has |K| ≤ 0.577·2·3^(k+j).

### E2.2 The completion count, done honestly

For any phase f that depends on A mod N:

  Σ_(A∈P_k) e(f(A)/N) = Σ_h c_h K_f(h), with c_h = N⁻¹ Σ_(1≤A<3^k) e(−hA/N).

The coefficients satisfy |c_h| ≤ min(3^k/N, 1/(2N‖h/N‖)). On shell j (h = 3^j h′), Σ|c_h| ≤ 3^(−j)(1 + log 3^(2k−1−j)). The lemma gives |K| ≤ 2·3^(k+j) there. Multiply and sum over the k − 1 shells:

  |S| ≤ Σ_j 3^(−j)·O(k)·2·3^(k+j) = **O(k²)·3^k.**

- **The shell factors 3^(−j) and 3^(+j) cancel exactly**, as you asked. No shell builds up.
- **But the level they cancel at is 3^k.** That is the trivial bound (#P_k = 2·3^(k−1)) times O(k²). Completing an interval of length 3^k against a modulus 3^(2k−1) sits exactly on the square-root line, so it gains nothing.
- **Measured at k = 4 for one off-diagonal pair:** |S| = 3.55, the trivial bound is 54, and the completed bound Σ_h|c_h||K(h)| is **53.6**.

**Where the brief's count slipped.** It took 3^(k−1) harmonics, each of size 3^(k−1/2), divided by 3^(2k−1). But for |h| ≲ N/3^k the coefficient is |c_h| ≈ 3^k/N, not 1/N. The missing factor 3^k turns "O(1) per pair" into "about 3^(k−1/2) per pair". With 16^k/4 pairs that's Z ≲ 16^k·3^k, which is useless (above 1 per trit).

### E2.3 What the pairs actually do (`raw/E2_pairs.txt`, `gram326.py`, at the maximizing α)

Z_pinned(2) = Σ over pairs (B, B′) in D_(2k−1)² of S(B, B′), with S(B, B′) = Σ_(A∈P_k) e(φ_A(B) − φ_A(B′)).

| k | Z/12^k | B₀ = B₀′ block / 12^k | B = B′ diagonal / 12^k | Σ_pairs \|S\| / 12^k | rms \|S\| off-diag / 3^(k/2) |
|---|---|---|---|---|---|
| 2 | 0.229 | **0.1667** | 0.3333 | 0.76 | 0.865 |
| 3 | 0.277 | **0.1667** | 0.3333 | 1.86 | 0.792 |
| 4 | 0.278 | **0.1667** | 0.3333 | 4.63 | 0.815 |
| 5 | 0.319 | **0.1667** | 0.3333 | 11.16 | 0.820 |
| 6 | 0.318 | **0.1667** | 0.3333 | 26.63 | 0.828 |
| 7 | 0.385 | **0.1667** | 0.3333 | 62.38 | 0.828 |

The two codes agree: Z/12^k from the Gram matrix equals the C engine's value at every k.

- **The B₀-block is exactly 12^k/6 (PROVED).** On B₀ = B₀′ the Q-phases cancel, and Σ_(A∈P_k) |G_k(αA⁻¹)|² = 2^(k−1)·Σ over units u mod 3^k of |G_k(u)|², because A runs over every unit mod 3^k exactly once. By orthogonality that unit sum is Σ over (B₁, B₁′) of c(B₁ − B₁′), where c(m) = Σ over units u mod 3^k of e(mu/3^k). This is 2·3^(k−1) at m = 0, 0 if v₃(m) < k − 1, and −3^(k−1) if v₃(m) = k − 1. The pairs with v₃(m) = k − 1 are the 2^k ordered pairs that differ only in the top digit. So the unit sum is 2^k·2·3^(k−1) − 2^k·3^(k−1) = 2^k·3^(k−1), and the block is 2^(k−1)·2^k·3^(k−1) = 12^k/6.
- **Every shell looks the same.** For B₀ ≠ B₀′, sorted by j = v₃(B − B′), the rms of |S| is the same in every shell: 38.1, 38.3, 38.2, 38.2, 38.2, 38.0 at k = 7, j = 0..5. The pair sums have **square-root size** (≈ 0.82·3^(k/2)) everywhere, with no exceptional shell.
- **So pair-by-pair bounds are dead.** Σ_pairs |S| grows by ×2.45, 2.48, 2.41, 2.39, 2.34 relative to 12^k, which is about **29^k** (heading for 16·√3 ≈ 27.7). Any argument that bounds Z by Σ|S| is stuck above 20.09: about 0.976 per trit even with perfect per-pair cancellation.
- **The true Z sits at about 12^k/3.** The off-block part Z − 12^k/6 is 0.06, 0.11, 0.11, 0.15, 0.15, 0.22 times 12^k. That needs signed cancellation across 16^k pairs, the way a random-sign sum does (√(16^k)·3^(k/2) ≈ 6.9^k).

### E2.4 The honest statement

**CONDITIONAL theorem (the same arithmetic as 301, cleaner hypothesis).** Suppose max_α Σ_(A∈P_k) |Q_a(αA⁻¹) G_k(αA⁻¹)|² ≤ C·Λ^k for all k. Then the squaring step gives M_(3k−1) ≤ √(2^(k−1)·C·Λ^k)/2^(3k−2), which is per trit (2Λ/64)^(1/6)·(1 + o(1)):

| Λ | per trit |
|---|---|
| 12 | (3/8)^(1/6) = **0.8491** |
| 13 (measured average growth) | 0.8605 |
| 16 | 2^(−1/6) = 0.8909 |
| 20.09 | 0.9253 (the ceiling of distinctness-only bounds) |

To turn that into all s you also need the other two residues of s mod 3. The same split with a top block one or two trits longer should handle them, changing constants but not the rate. That step is HEURISTIC; I haven't written it out. Either way, the rate only carries once the hypothesis holds for all k.

**Status:**
- The hypothesis is MEASURED true for k ≤ 7, with Λ around 12–14.5.
- It is OPEN for all k.
- **Rung 3a stays at 0.925936.**

---

## Lethal controls (`raw/CTRL.txt`)

| Control | What it tests | Result |
|---|---|---|
| Full digits {0,1,2} | Orthogonality: F = 0 for primitive χ | triangle = **0.0000** at k = 2, 3; every G_k vanishes on units, so every pool bound is 0, as it must be |
| Non-primitive (3 \| α) | The bound must not claim decay where there is none | triangle 0.4264, 0.2830 at k = 2, 3, larger than the unit case; at α = 0 (the trivial character) H = 2^(2k−1) and the triangle is exactly 1 = M |
| Base 5, digits {0,1} | Does the pinned growth depend on p? | Z_pinned(2) = 0.474·20^k, 0.436·20^k at k = 2, 3: the pinned diagonal scale is (4p)^k in base p, so base 3's 12^k is the p = 3 case of one rule |
| Base 4 | Needs 2 to be a unit | **The quadratic split itself fails.** χ(1 + p^k y) needs the −y²/2 term, and 2 is not invertible mod 4^n. Route B is a p-odd tool, which is the coprime switch from the 322 spec |
| Float vs interval | Soundness | mpmath.iv agrees to 6·10⁻⁹ relative at k = 2, 3 |
| Gram vs C engine | Two independent codes | Z/12^k identical at every k ≤ 7 |

---

## Status ledger

| Finding | Status |
|---|---|
| Pinning: A ∈ [1, 3^k) fixes v_A in all 2k − 1 trits; the pinned pool has 2·3^(k−1) units | PROVED |
| Dark unit only at A = α mod 3^k ∈ C_k; for k ≥ 5 the extremal α has none | PROVED + COMPUTER-ASSISTED |
| Exact pools k ≤ 7: Z_pinned(2)/12^k ≤ 0.385, growth ≈ 13 per level | COMPUTER-ASSISTED (fixed k) + MEASURED (trend) |
| Fixed-level bounds M₂₀ ≤ 0.0143 (triangle), 0.0567 (pinned squaring step) | COMPUTER-ASSISTED |
| 3-adic stationary-phase lemma \|K\| ≤ 2·3^(k+j), zero off shell | PROVED |
| Completion of [1, 3^k) mod 3^(2k−1) gains nothing (exact square-root threshold) | PROVED (count) + MEASURED (53.6 vs 54) |
| B₀ = B₀′ block = 12^k/6 exactly | PROVED |
| Pair sums: square-root size in every shell; Σ\|S\| ≈ 29^k, so pair-by-pair bounds can't pass 0.9253 | MEASURED |
| Z_pinned(2) ≤ C·12^k for all k ⇒ 0.8491 per trit | CONDITIONAL |
| Rung 3a below 0.925936 | **OPEN** |

## Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Pinned pool (interval, not Cantor) and the dark-unit rule | PROVED | A | — | No |
| Stationary-phase lemma and the completion-gains-nothing count | PROVED | A (method no-go at the square-root line) | — | No |
| Pair-by-pair ceiling ≈ 29^k | MEASURED | C | — | No |
| Z_pinned(2) ≈ 12^k to k = 7 | COMPUTER-ASSISTED + MEASURED | D / C | finite window | No |
| 0.8491 from the pinned hypothesis | CONDITIONAL | C | — | No |
| Rung 3a below 0.9253 | OPEN | — | — | No |

## Standing benchmarks after Build 326

| Benchmark | Before | After 326 |
|---|---|---|
| Rung 3a proved rate | 0.925936 (301) | **unchanged** |
| Distinctness-only ceiling | 0.92529 (301) | unchanged (HEURISTIC) |
| Route B CONDITIONAL | 0.8491 on a Cantor-inverse hypothesis (301) | **0.8491 on an interval hypothesis, measured true to k = 7** |
| Block-equidistribution slope g/r | < 0.07532 (301) | unchanged |
| Fixed-level M_s | exact to s = 16 (301) | **triangle bounds to s = 20: M₂₀ ≤ 0.0143** |

## Where this points

- **The target is now one clean inequality.** max_α Σ over units A < 3^k of |Q·G|² ≪ 12^k. It's a mean square over an honest interval, at the square-root length for the modulus 3^(2k−1).
- **What a proof needs.** The data say it must use cancellation *between* pairs (B, B′), not inside each pair.
- **One handle that respects the interval.** Write the interval as A = A₀ + 3^m t with A₀ < 3^m and t < 3^(k−m). Then A⁻¹ expands 3-adically as a polynomial in t with coefficients divisible by 3^(mi). Each slice is a short polynomial sum with 3-adically shrinking coefficients, which is the kind of sum the 3-adic structure can actually bite on. That's my pick for the next attempt on this rung.
