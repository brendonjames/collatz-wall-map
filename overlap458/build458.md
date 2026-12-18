# Build 458: the ceiling is an eigenvalue, the 0.8673 is a third-period echo, and the caps now reach d = 18

**Folder:** `overlap458/`. **Read-only deps:** `allones426/` (caps, ladder, chain), `thetaridge403/` (ℓ(β), lib403), `fibercancel339/` (the 339 chain inputs), `harness294/`, `reposync411/`.

**Scripts**

| file | what it does |
|---|---|
| `scripts/p0_458.py` | P0: the ridge operator and its top eigenvalue (power iteration plus a cell-rigorous bracket), the cohort identity, decay on β = −1/2 (brute force to m = 20, identity to m = 44), and ten other deep-ridge classes |
| `scripts/ladder458.c` | E1: multi-rung branch-and-bound ladder. Exact interval recursion through the two-branch identities down to one rigorous ridge table |
| `scripts/mkcaps458.py` | merges the 426 and 458 caps (smallest per class) into `raw/E1_caps_best.txt` |
| `scripts/chain458.py` | 426's chain with only the caps path and the output names changed |
| `scripts/e2_458.py` | E2: rigorous envelope of R_d away from its peak, exact third-period point ratios |
| `scripts/slide458.py` | E2: the slide lemma, its rigorous base, and the defect ratio from the eigenfunction |
| `scripts/verify458.py` | writes `raw/verify.txt` (18/18) |

**Raw files:**
- P0: `P0.txt/json`
- E1: `E1_caps_d8_15.txt`, `E1_caps_d16_19.txt` (d = 16, 17), `E1_caps_d18_19.txt` (d = 18; d = 19 stopped at the cap), `E1_caps_best.txt`, `E1_chain.txt/json`
- E2: `E2_profile.txt/json`, `E2_slide.txt/json`
- `verify.txt`, `harness.txt`, `namescan.txt`

## Short version

1. **3.18809 is not just a ceiling. It is the top eigenvalue of the ridge's own two-branch operator** (COMPUTER-ASSISTED).
   - The operator is L h(x) = |2cos(πx/3)| h(x/3) + |2cos(π(x−2)/3)| h((x−2)/3) on [−1, 0].
   - Its top eigenvalue is **λ = 3.188092634(4)**, with a cell-rigorous bracket of [3.1880715, 3.1881137].
   - √(λ/4) = 0.892761535, which is the 0.892762 ceiling.
   - Its eigenfunction peaks at x = −½ (the ridge peak) and is remarkably flat: min/max = 0.8247.
2. **The 2/3.18809 cohort law is now a theorem about one half-fiber** (PROVED identity + COMPUTER-ASSISTED limit).
   - For a deep-ridge β = −2ρ² and exact depth d with 2d ≥ m, the depth-d cohort is *one translate of a half ridge fiber* times a pinned product.
   - On β = −½ the translate sits at θ → 1 and the pin factor is 2cos(π/3^(d+1)) → 2. So mass(d+1)/mass(d) → 2/λ = 0.627334, flat to 6 digits (d = 22…34 at m = 44).
   - The far-end sag (0.6247, 0.6168, 0.586) is the half-fiber not yet grown up when few trits remain.
   - **Other deep-ridge classes do not follow a clean law.** Their step ratios swing from 0.04 to 2.7, and their long-run rate sits around 0.61–0.70 per depth. The "2" is the all-ones signature.
3. **Caps certified for d = 16, 17 and 18** (COMPUTER-ASSISTED, rigorous cells; table build peak 1.63 GB).
   - The new ladder recurses through the PROVED two-branch identities, using exact narrowing intervals at every rung, down to one ridge table (level 13, 64 cells per unit).
   - It certifies T_(d+1)[exact d] < 3.18809^(d+1) at ratios 0.97653 (d = 16), 0.97609 (d = 17) and 0.97663 (d = 18).
   - It also *tightens* 426's d = 13–15 caps (d = 15: 110.73M vs 113.10M).
   - **Theorem (ℓ(β) ≤ 18): 0.892206 per trit**, covering **99.93% of units** (uncovered 0.0677%). At ℓ ≤ 17: 0.892161 (99.90%). 426's old ℓ ≤ 15 line improves to 0.891977.
   - The global constant at m = 1000 drops to **2.6·10⁻³ ×** 339's (426 had 1.09·10⁻²).
4. **The 0.8673 overlap is explained** (PROVED lemma + COMPUTER-ASSISTED base + MEASURED limit).
   - Slide the ridge fiber by a third of its period and, on the attracting window, it drops by a **universal factor c₃ = 0.731901**, the same at every θ.
   - The slide ratio is a convex combination of the previous level's slide ratios. So its band can only shrink, and it does, by a factor of 0.51 per level.
   - Plug c₃ into the eigenfunction and you get κ = **0.867292**, against 426's flat 0.86726–0.86734.
   - Rigorous bases give κ ≤ 0.919 from d₀ = 2, down to κ ≤ 0.8688 from d₀ = 7.
   - What's left OPEN for a full all-d proof is a window-to-period step, listed at the end.

---

## P0: the cohort law, taken apart

### P0.1 The ceiling is an eigenvalue

426 proved the two-branch identity with u = 0:

> F_(k)(y; 2) = |2cos(πy/3)| F_(k−1)(y/3; 2) + |2cos(π(y−2)/3)| F_(k−1)((y−2)/3; 2).

So the ridge fiber at depth k is L^k applied to the constant 1, where L is the operator above. Both branches map [−1, 0] into itself (x/3 ∈ [−⅓, 0], (x−2)/3 ∈ [−1, −⅔]), and they contract by 3. That makes L a positive operator on a self-mapped interval: a little machine that eats a function, contracts it twice, weights each copy, and adds them.

Its growth per step is its top eigenvalue:

| grid nodes | λ |
|---|---|
| 2,000 | 3.1880925520 |
| 8,000 | 3.1880926292 |
| 32,000 | 3.1880926341 |
| 128,000 | 3.1880926344 |
| Richardson (error ~K⁻²) | **3.188092634399** |

**Rigorous bracket (COMPUTER-ASSISTED).**
- For any positive test function g, if Lg ≤ c·g on [−1, 0] then L^n 1 ≤ cⁿ · max g / min g. The reverse inequality gives a lower bound.
- I took g to be the piecewise-linear K = 128,000 eigenvector and bounded Lg/g on every cell, using the exact max and min of |2cos| and of g over the image cells.
- Result: **3.1880715 ≤ λ ≤ 3.1881137.**

**What this means for the whole program.**
- The "ceiling" 3.18809 that the caps keep brushing against is the natural growth rate of the ridge fiber itself.
- The ridge never certifies (its T_n^(1/n) stays above 3.18809) because T_n ≈ C·λⁿ with C ≈ 1.12 > 1, so the ratio approaches λ from above.
- Every one-trit defect cap sits at about 0.97·λⁿ, because 0.8673·1.12 ≈ 0.97.

A small footnote with teeth: the rounded constant 3.18809 is **2.6·10⁻⁶ below** λ. The caps T_(d+1)[exact d] ≈ 0.97·λ^(d+1) will cross 3.18809^(d+1) only at d ≈ 10⁴. That's irrelevant for any finite chain, but an all-d theorem should be stated against λ₊ = 3.1881137 (or any number above λ), not against the 6-digit rounding.

The eigenfunction h is maximal at x = −½, the ridge peak, and min h / max h = 0.8247. It is *flat* on the window, with h(−⅓)/h(−½) = 0.980 and h(−⅚)/h(−½) = 0.920. Remember that flatness. It's why one slide factor turns into one defect ratio (E2).

### P0.2 The cohort identity (PROVED for 2d ≥ m; checked on 120 cells, max relative error 1.1·10⁻¹²)

Take a deep-ridge class β = −2ρ², where ρ is a {0,1}-digit number mod 3^m (so ℓ(β) = m). A base a in the exact-depth-d cohort agrees with ρ on trits 0…d−1 and differs at trit d. Write a = ρ + 3^d·w. Then

> x = β·a⁻¹ = −2ρ²/(ρ + 3^d w) = −2ρ + 2·3^d·w − 2·3^(2d)·w²/ρ + …

When 2d ≥ m the quadratic term is gone mod 3^m, and the whole cohort becomes an **affine image of the {0,1}-digit set**:
- **The first d factors are pinned.** x ≡ −2ρ mod 3^d for every member, so ∏_(t≤d) |2cos(πx/3^t)| = P_d(ρ) is a constant.
- **The remaining m − d factors** run over θ_d + 2·Σ_(i≥1) e_i 3^i. That is a *half* ridge fiber: one branch of L^(m−d) applied to 1, at a single translate θ_d fixed by ρ's digits.

So mass(d) = P_d(ρ) · H_(m−d)(θ_d) exactly, where H_n(θ) = |2cos(πθ/3)| · F_(n−1)(θ/3; 2) (up to the mirror θ ↦ −θ).

### P0.3 β = −½: where 2/λ comes from

For the all-ones ρ:
- θ_d = 1 + 3^(−d) → 1;
- the pin is P_d = ∏_(t≤d) 2cos(π/3^t), whose step factor 2cos(π/3^(d+1)) → 2.

So mass(d+1)/mass(d) = 2cos(π/3^(d+1)) · H_(n−1)(θ_(d+1)) / H_n(θ_d), and the half-fiber's growth converges to λ fast:

| n | 2 | 3 | 4 | 5 | 6 | 8 | 10 | ≥ 11 |
|---|---|---|---|---|---|---|---|---|
| H_(n+1)/H_n at θ → 1 | 3.2427 | 3.2013 | 3.1913 | 3.1889 | 3.1883 | 3.18810 | 3.188093 | 3.188093 |

| run | mass(d+1)/mass(d) |
|---|---|
| m = 20, brute force | d = 10…13: 0.62735, 0.62734, 0.62733, 0.62730; then 0.62718, 0.62670, **0.62475, 0.61678, 0.58626** |
| m = 44, identity | d = 22…34: **0.627334** every step; d = 39…42: 0.626704, 0.624748, 0.616776, 0.586257 |
| 2/λ | **0.627334** |

The far-end sag is reproduced digit for digit at both m = 20 and m = 44: 0.6247, 0.6168, 0.586 are just H_n at n = 3, 2, 1, before the half-fiber has grown into its eigenvalue. **That's the full explanation of 426's four-digit coincidence** (PROVED identity, COMPUTER-ASSISTED limit):

> per-base exact-depth-d mass ∝ (pin factor 2)·(1/λ) per extra depth trit, against a head count that halves, i.e. (4/λ)^d relative to 2^(m−d).

### P0.4–P0.5 Ten other deep-ridge classes (MEASURED)

These are random {0,1}-digit ρ at m = 18 (ℓ(β) = 18 ≥ 14), and then m = 44 via the identity.

- **Per-step ratios jump all over**: 0.04 to 2.7 at m = 18 (table in `raw/P0.txt`).
- **Long-run rate** (m = 44, d = 22 → 36, so every half-fiber has n ≥ 8): 0.635, 0.623, 0.614, 0.675, 0.620, 0.663, 0.699, 0.648, 0.656 and 0.687 per depth. The mean is about 0.65.
- **The naive guess fails.** I expected "pin factor / λ", with pin = |2cos(2πu)| for the {0,1}-digit fraction u, which lies in [1, 2] and has a typical geometric mean of 1.571. It underestimates every class by 0.15–0.44 in log.
  - The reason is θ_d. For a general ρ, θ_d sits deep inside the period (its integer part carries ρ's high digits), not near the attractor [−1, 0]. So the half-fiber isn't in its eigenvalue regime, and the h-ratios don't telescope.
  - The all-ones ρ is special twice over: its pin is maximal (2) at every step, *and* its translate is parked at θ → 1.

**So the honest statement is this.** The clean cohort law 2/λ is the **spine's own law**. Other deep classes decay at a class-dependent rate (about 0.6–0.7 here) with big per-step noise. None of the ten decays slower than 0.70.

---

## E1: caps to d = 18 with a fixed-memory ladder

### The engine (`ladder458.c`)

426's ladder used one rung: a (d+1)-trit defect from a d-trit table. The memory wall was the table, 3^d·N doubles.

The new engine uses **the same identity at every level**. To bound F_k on an interval [a, b]:
- bound both weights by the exact max of |2cos| over the shrunk intervals;
- recurse on [a/3, b/3] and [(a−2)/3, (b−2)/3];
- stop at one stored level-j table and take a range max (via a two-level block pyramid).

**Why it's tight.**
- Intervals shrink by 3 at each rung, so all the deep factors are evaluated on tiny intervals.
- The only cell slack left is the table's, at level j (about 0.5% at N = 64).
- The top level is branch-and-bound. x-cells of [0, 3^d) start at width 1. A cell whose bound is below τ = 0.97·target stops. Otherwise it's bisected down to 2⁻¹⁴.
- The ridge fiber is extremely peaky: only 3·10⁻⁴ of θ sits above half the max. So almost every cell dies at width 1.

**Rigor.**
- The weights get +1·10⁻¹² each.
- Every division by 3 is widened by 10⁻⁷.
- The final value is multiplied by (1 + 10⁻⁹).
- The table is 426's engine verbatim.

**Memory.** j = 13, N = 64 means 102M cells. The peak is two arrays (1.63 GB) during the build, then one (812 MB resident during the search).

### The caps (`raw/E1_caps_*.txt`, merged in `raw/E1_caps_best.txt`)

| d | n | table | cap (u = 1) | cap (u = 2) | cap / 3.18809ⁿ | T^(1/n) | time |
|---|---|---|---|---|---|---|---|
| 11 | 12 | j = 12, N = 128 | 1,070,258 (vs 426 direct 1,069,769) | | 0.9708 | 3.18022 | 0.0 s |
| 13 | 14 | j = 12, N = 128 | 10,906,019 | 10,906,404 | 0.9733 | 3.18194 | 0.1 s |
| 14 | 15 | j = 12, N = 128 | 34,763,766 | 34,764,418 | 0.9731 | 3.18231 | 0.6 s |
| 15 | 16 | j = 12, N = 128 | **110,731,472** (426: 113,099,283) | 110,732,534 | 0.9723 | 3.18249 | 3 s |
| **16** | 17 | j = 13, N = 64 | **354,573,328** | 354,574,970 | **0.97653** | 3.18364 | 9 s |
| **17** | 18 | j = 13, N = 64 | **1,129,898,208** | 1,129,900,967 | **0.97609** | 3.18381 | 65 s |
| **18** | 19 | j = 13, N = 64 | **3,604,216,747** | 3,604,221,115 | **0.97663** | 3.18412 | 410–470 s |
| 19 | 20 | — | stopped at the cap (≈ 25 min per class) | | | | |

**Every class is certified with FAIL 0.** The ratio is flat at 0.972–0.977, exactly what P0.1 predicts (0.8673 × 1.12). The small step up at d = 16 is the coarser table (N = 64 at j = 13 instead of N = 128 at j = 12), not a trend.

**Controls.**
- Lethal: the ridge u = 0 is **never** certified (d = 11: 1,057 failing cells, ratio 1.119).
- Regression: the d = 11 cap lies between an exact point value (1,067,866) and 1.001 × 426's direct engine.
- A d = 15 re-run reproduces the archived line.

### The chain (`raw/E1_chain.txt`): 426's chain, new caps (PROVED, computer-assisted rigorous numerics)

| theorem covers ℓ(β) ≤ | per trit (426) | per trit (458) | uncovered share |
|---|---|---|---|
| 13 | 0.891973 | 0.891899 | 0.51% |
| 15 | 0.892567 | **0.891977** | 0.23% |
| 16 | — | 0.892138 | 0.15% |
| **17** | — | **0.892161** | **0.10%** |
| **18** | — | **0.892206** | **0.068%** |

> **Every β with ℓ(β) ≤ 18: V_m(β) ≤ 0.34267 · 3.184125^m, so M_s(h) ≤ 0.68534 · 0.796031^⌊s/2⌋, which is 0.892206 per trit < 0.892762. That's 99.93% of all units.**

The soundness check on data is 0.277 ≤ 1. Globally, the deep tail now starts at depth 19. The new bound is **2.617·10⁻³ ×** 339's at m = 1000, against 1.09·10⁻² in 426. The global *rate* is still 339's, carried by the single deep-tail cylinder.

---

## E2: the third-period profile, and the shape of the inductive proof

### E2.1 What R_d looks like away from its peak (`raw/E2_profile.txt`)

Here e_d(s) is the rigorous upper envelope of R_d/R_d(−½) over all x at distance ≥ s·3^d from the peak set, using cell maxima over the exact peak value.

| d | s = 1/243 … 1/4 | s = 0.30 | s → 1/3⁻ | s = 0.40 |
|---|---|---|---|---|
| 6–10 (N = 64) | 0.7371 | 0.7371 | 0.7370 | 0.4563 |
| 11–12 (N = 32) | 0.7423 | 0.7423 | 0.7422 | 0.4595 |
| 13–14 (N = 8) | 0.7708 | 0.7708 | 0.7708 | 0.4771 |

(The s = 0.5 column is an empty region and is not shown. The jumps between row groups are cell size, and inside each group the rows agree to 10⁻⁴.)

**Reading.**
- Outside a tiny core around the peak, the biggest thing R_d has is one **echo, exactly a third of a period away**, at 0.732 of the peak.
- Past a third of the period, the envelope collapses to 0.46.
- The profile is self-similar in d to four digits (E2.3 differences are 0 inside each cell-size group).

**Exact point values** (recursion, no cells):

| d | R(−½ ± 3^(d−1))/R(−½) | R(−½ − ⅔ − 3^(d−1))/R(−½) | R(−½ − ⅔)/R(−½) |
|---|---|---|---|
| 4 | 0.730539 | 0.491115 | 0.698944 |
| 8 | 0.731896 | 0.509325 | 0.697988 |
| 12 | 0.731901 | 0.510751 | 0.697984 |
| 18 | **0.731901** | 0.510853 | 0.697984 |

Notice that 0.510853/0.697984 = **0.731901** too. The third-period slide multiplies the fiber by the same number at −½ and at −½ − ⅔. That's the hunch that cracked it.

### E2.2 The slide lemma (PROVED + COMPUTER-ASSISTED base; `raw/E2_slide.txt`)

Define the slide ratio S_d(θ) = R_d(θ + s·3^(d−1)) / R_d(θ), with s = ±1.

**Lemma.** For d ≥ 2, the weights are unchanged by the slide, because |2cos(π(θ + s3^(d−1))/3)| = |2cos(πθ/3)|. So

> R_d(θ + s3^(d−1)) = a(θ)·R_(d−1)(θ/3 + s3^(d−2)) + b(θ)·R_(d−1)((θ−2)/3 + s3^(d−2)),

and therefore S_d(θ) is a **convex combination** of S_(d−1)(θ/3) and S_(d−1)((θ−2)/3), with weights a·R_(d−1)(θ/3)/R_d(θ) and b·R_(d−1)((θ−2)/3)/R_d(θ). [−1, 0] maps into itself, so sup over [−1, 0] of S_d is ≤ sup over [−1, 0] of S_(d−1), and inf ≥ inf. ∎

So the band of slide ratios on the window can only shrink, and it shrinks fast:

| d | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 16 |
|---|---|---|---|---|---|---|---|---|
| [inf, sup] S_d on [−1, 0] | [0.5, 1] | [0.6616, 0.8372] | [0.6912, 0.7814] | [0.7099, 0.7560] | [0.7260, 0.7380] | [0.7303, 0.7335] | [0.73180, 0.73201] | [0.731893, 0.731908] |

The width ratio settles at **0.5100** per level. That's the second eigenvalue of L over the first (λ₂ ≈ 1.626). The band closes on **c₃ = 0.731901 ± 7·10⁻⁶**.

**Rigorous bases** (cells, K = 400,000; interval path products):

| d₀ | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| sup S_(d₀) on [−1, 0] ≤ | 0.837212 | 0.781408 | 0.756016 | 0.743916 | 0.737960 | 0.734974 |

By the lemma, **for every d ≥ d₀ and θ ∈ [−1, 0]: R_d(θ ± 3^(d−1)) ≤ c·R_d(θ)**, with c from the table. This is the overlap lemma's engine, and it is now a theorem on the window.

### E2.3 The defect ratio is the eigenfunction with one copy turned down

The defect identity is F_(d+1)(θ; 2 + u3^d) = a·R_d(θ/3) + b·R_d((θ−2)/3 − u3^(d−1)). The second copy is exactly a third-period slide of the ridge's second copy. So on the window, pointwise,

> F_(d+1)(θ; defect) ≤ a·R_d(θ/3) + **c**·b·R_d((θ−2)/3).

Replace R_d by its eigenfunction shape and the ratio of sups becomes a number:

> κ(c) = max over [−1, 0] of [a h(θ/3) + c·b h((θ−2)/3)] / (λ·max h)

| c | κ(c) | argmax θ |
|---|---|---|
| c₃ = 0.731901 (limit) | **0.867292** | −0.45394 |
| 0.734974 (rigorous, d₀ = 7) | 0.868796 | −0.45455 |
| 0.756016 (rigorous, d₀ = 4) | 0.879104 | −0.45866 |
| 0.837212 (rigorous, d₀ = 2) | 0.919072 | −0.47363 |
| 1 (ridge, sanity) | 1.000000 | −0.50000 |

426 measured 0.86734, 0.86730, 0.86726 and 0.86732 at d = 11…14. **κ(c₃) = 0.86729.** Even the argmax matches: 403 found the defect argmax cells at θ ≈ 0.453, the mirror of −0.4539.

So the "13% loss" now has a clean mechanism. One copy of the ridge slides a third of a period. The slide lands it on the fiber's own echo, worth c₃ = 0.7319 of the original at every point. Because the eigenfunction is so flat (0.82–1), that 27% hit on one of two nearly equal copies costs 13% of the sum.

### What a full all-d proof of the overlap lemma still needs (OPEN, with the shape pinned)

1. **The window covers the sup** (MEASURED, not proved). Every certified cap's argmax sits at θ ≈ −0.454 ∈ [−1, 0], and the ridge's sits at −½. A proof needs the defect fiber outside the window to stay below its window max. The E2.1 envelope (0.46 beyond a third-period, 0.74 elsewhere) is the tool.
2. **Shape control of R_d on the window.** If α_d·h ≤ R_d ≤ β_d·h there, then κ_d ≤ κ(c)·β_d/α_d. Positivity keeps the band [α_d, β_d] from widening by more than the bracket ratio λ₊/λ₋ = 1 + 1.3·10⁻⁵ per level. With the 0.51-per-level contraction it actually shrinks.
3. Put together, these give **uniform κ ≤ 0.919 for all d ≥ 2, and κ → 0.8673**. That would turn 426's CONDITIONAL "global rate = ceiling" into a theorem. It still would *not* go below the ceiling, because the ridge itself runs at λ.

---

## Claim ledger

| claim | tag |
|---|---|
| 3.18809… is the top eigenvalue of the ridge operator L; λ = 3.188092634(4), bracket [3.1880715, 3.1881137] | COMPUTER-ASSISTED (bracket cell-rigorous) |
| Cohort identity mass(d) = P_d(ρ)·H_(m−d)(θ_d) for 2d ≥ m | PROVED (+ 120 brute-force checks) |
| β = −½: mass(d+1)/mass(d) → 2/λ; the 0.6247 / 0.6168 / 0.586 sag is small-n H | PROVED identity + COMPUTER-ASSISTED limit |
| Other deep-ridge classes: no universal cohort constant; long-run 0.61–0.70 | MEASURED |
| T_(d+1)[exact d] < 3.18809^(d+1) for d = 16, 17, 18 (both classes) | COMPUTER-ASSISTED (rigorous cells) |
| **ℓ(β) ≤ 18: 0.892206 per trit, 99.93% of units**; ℓ ≤ 17: 0.892161 | **PROVED** (computer-assisted rigorous numerics) |
| Global constant 2.6·10⁻³ × 339's at m = 1000; global rate unchanged | PROVED |
| Slide lemma (convex combination) on [−1, 0] | PROVED |
| Slide bases c ≤ 0.8372 (d₀ = 2) … 0.7350 (d₀ = 7) | COMPUTER-ASSISTED (rigorous cells) |
| c₃ = 0.731901; band contraction 0.51 per level | MEASURED |
| κ(c₃) = 0.867292 reproduces the defect ratio 0.8673 and its argmax | COMPUTER-ASSISTED / MEASURED |
| Overlap lemma for all d (window covers the sup + shape control) | OPEN (shape pinned above) |
| Global rate below the ceiling | OPEN (no route: the ridge itself runs at λ) |

## Gates

| gate | result |
|---|---|
| `verify458.py` | 18/18 PASS (`raw/verify.txt`) |
| `harness294 --selftest` | SELFTEST PASSED (`raw/harness.txt`) |
| namescan | see `raw/namescan.txt` |
| writes outside `overlap458/` | none (scratch in `/tmp/v458`; 426 / 403 / 339 read-only) |
