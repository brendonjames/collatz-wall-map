# Build 342: polynomial fibers of the pinned pool

## Headline

The fiber-pair bound as briefed (B2: take |·| on every pair of digit strings b, b′ inside a t-fiber) is dead in base 3. At every m and every k from 2 to 7 it is *worse* than doing nothing clever. The do-nothing bound is an exact identity, E_k ≤ 2·24^(k−1), which means Λ = 24 and 0.9532 per trit. B2 never gets under it. The reason is a clean counting fight. Each trit you unfreeze doubles the strings, which is 4× the pairs. It also hands you a t-sum that is only 3× longer, and on the cross pairs that sum cancels at the square-root rate and no better. In base 3, 4·√3 > 2·3, so unfreezing loses about 2/√3 ≈ 1.155 per trit (measured: 1.13 to 1.16). In base 5 the same fight goes the other way (4·√5 < 10), and the control confirms it: B2 beats trivial in base 5.

The yes-and lever comes from a new exact lemma. Pairs with the same B₀ cancel to exactly zero inside every fiber (**same-B₀ zero lemma**, PROVED, any m ≥ 1). So you should never split the B₁-low digits into pairs. Sum them coherently first, and pay |·| only on pairs of B₀. That **B₀-block bound** bends the curve hard. At m = 1 it measures Λ ≈ 16.0–16.8 from k = 2 to 9, alternating with period 2. That is **0.891–0.898 per trit**, and the average over k = 2→9 is Λ = 16.38, or **0.8944 per trit**. This is well under the 0.9253 line (Λ = 20.09). It also sits under Build 339's proved 0.8978 and is in the same neighbourhood as the 0.8928 route ceiling. It is MEASURED through k = 9, not proved for all k. The 0.8491 line (Λ = 12) is out of reach for *any* pair-by-pair scheme, because the diagonal alone is exactly 12^k/6.

On the transfer side (E2), there is no α-by-α transfer constant below 24. The pointwise ratio E_k(α)/E_(k−1)(α mod 3^(2k−3)) peaks at 23.5–30.7 across k = 3..8. The worst α at level k sits over an *unremarkable* parent (percentile 0.22–0.87 of its level), so loud spots are born fresh, not inherited. Ratios above 20.09 do thin out fast, though: 6.2% of α at k = 3 and 0.000% at k = 8.

## What the fiber is

The pool is A ∈ P_k (units below 3^k). B = B₀ + 3^(k−1)B₁ with B₀ ∈ D_(k−1) and B₁ ∈ D_k (digits {0,1}), and N = 3^(2k−1). The phase is φ_A(B) = A⁻¹B − 3^k·2⁻¹·A⁻²B₀² mod N, and E_k(α) = Σ_A |Σ_B e(αφ_A(B)/N)|².

Cut A = A₀ + 3^m t, with A₀ a unit below 3^m and 0 ≤ t < 3^(k−m). Split B₁ into its low k−m digits and its top m digits.

## P0: premises

**P0.1 Frozen factor (PROVED, checked with 0 mismatches).** The top m digits of B₁ sit at positions r ≥ k−m. Their phase αA⁻¹·3^(k−1+r)/N only reads αA⁻¹ mod 3^m, which is αA₀⁻¹ mod 3^m = u₀. So along the whole fiber those m factors freeze to F(A₀) = Π_(s=1..m)(1 + e(u₀/3^s)), which is G_m(u₀).
- Integer check: every A, every m, all unit α for k ≤ 4 and 400 random α for k = 5, 6. That is 5.86 million digit-phase checks with 0 mismatches.
- Complex check: full sum versus F·(partial sum), every A, k = 2..5. The max error is 3.8e−12 at k = 5, which is just float noise.
- Q does not factor. |Q| varies along t in *every* fiber that has more than one t (400 of 400 at k = 5; the rest are m = k singletons).
- Sync: Build 326's Z₂ references 33.0096 / 478.133 / 5757.75 come out of the new engine to all printed digits, and all 189 E1 runs agree with the Build 339 FFT arrays to 5.6e−8 relative.

**P0.2 Polynomial phase (PROVED, exact integer check over every A₀, t and b; b-level checked for k ≤ 5).** Expand (A₀ + 3^m t)⁻¹ = A₀⁻¹ Σ (−3^m A₀⁻¹ t)^j. The A⁻¹ part keeps terms with jm < 2k−1. The pinned part 3^k A⁻² keeps terms with jm < k−1. The degree in t is:

| k | m = 1 | m = 2 | m = 3 | m = 4 | m = 5 | m = 6 |
|---|---|---|---|---|---|---|
| 4 | 6 | **3** (⌊k/2⌋) | **2** (k−1, ⌈(2k−1)/3⌉) | | | |
| 5 | 8 | **4** (⌊k/2⌋) | **2** (⌈(2k−1)/3⌉) | **2** (k−1) | | |
| 6 | 10 | 5 | **3** (⌊k/2⌋) | **2** (⌈⌉) | **2** (k−1) | |
| 7 | 12 | 6 | **4** (⌊k/2⌋) | 3 | **2** (⌈⌉) | **2** (k−1) |

The brief's claims hold. The cubic term dies at m = ⌈(2k−1)/3⌉, and the pinned part is already constant in t at m = k−1, so both named m are quadratic. The pinned part never sets the degree: the A⁻¹ part always dominates.

## E1: the fiber-pair (B2) bound

The bound is B2 = Σ_(A₀) |F|² Σ_(b,b′) |Σ_t e(α(φ_A(b) − φ_A(b′))/N)|. Exactness: with Re in place of |·| the same sum reproduces E_k to float precision in every run.

B2 / 12^k at the worst α (the sup over 6 extra random α is at most 3.6% higher):

| k | E/12^k | m=1 | m=2 | m=3 | m=4 | m=5 | m=6 | m=7 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.229 | 0.369 | **0.333** | | | | | |
| 3 | 0.277 | 0.769 | 0.703 | **0.667** | | | | |
| 4 | 0.278 | 1.793 | 1.605 | 1.404 | **1.333** | | | |
| 5 | 0.319 | 4.121 | 3.633 | 3.136 | 2.791 | **2.667** | | |
| 6 | 0.318 | 9.613 | 8.384 | 7.237 | 6.250 | 5.546 | **5.333** | |
| 7 | 0.385 | 22.25 | 19.36 | 16.68 | 14.43 | 12.46 | 11.04 | **10.67** |

The best column is always m = k, the column with no t-sum at all. Growth per k is 24.00 for m = k, 23.4–23.9 for m = k−1 and ⌈(2k−1)/3⌉, about 24–27.5 for ⌊k/2⌋, and 25.9–27.8 for m = 1, which is creeping toward Build 326's pair-by-pair 29.
- Λ_fiber is 24 (0.9532 per trit), above the 20.09 line. **MEASURED, k ≤ 7.**

**The m = k column is an exact theorem (PROVED).** When everything is frozen, B2 = Σ_A |G_k(αA⁻¹)|² · (2^(k−1))². For a unit α, A ↦ αA⁻¹ runs over all units mod 3^k. Summing |G_k(u)|² over all u mod 3^k counts pairs (x, x′) in D_k with x = x′, which gives 3^k·2^k. The non-units contribute 4·6^(k−1), because the first factor is |1+1|² = 4 and the rest is level k−1. So:

  Σ_(unit u) |G_k(u)|² = 2·6^(k−1)  and  E_k(α) ≤ 2·24^(k−1) for every unit α.

Control C6 checks this exactly with integer unit-sums, k = 1..7, all PASS. It is the "trivial" line, and it is weaker than Build 339's 0.8978, which is fine.

**Why B2 loses: the mass map** (worst α; same shape at every (k, m) tried):

| pair class | share of B2 | mean |S|/T | mean |S|/√T |
|---|---|---|---|
| b = b′ (diagonal) | always exactly 12^k/6 | 1 | √T |
| same B₀, different B₁-low | **0 exactly** | 0 | 0 |
| B₀ ≠ B₀′, v₃(B₀−B₀′) = 0 | ≈ 51% | | 0.89 |
| v₃ = 1 | ≈ 27% | | 0.90–0.96 |
| v₃ = 2 | ≈ 12% | | 0.80–0.95 |
| v₃ ≥ 3 | the rest, halving per shell | | 0.54–0.81 |

No shell is the villain. Every cross shell does square-root cancellation, with |S| ≈ 0.9√T. The values of |S|²/T are smeared over thousands of distinct values, not a few clean ones, because the B₀ coefficients don't line up with the t-period, so these are incomplete sums. Square-root behaviour is the most generic thing a sum can do, and in base 3 it isn't enough.

**The counting fight (HEURISTIC, backed by the measured ratio).** Going from m to m−1:
- Σ|F|² over the fibers shrinks by 2·3 (the unit-sum identity at level m versus m−1, spread over 3× more t),
- the pair count grows by 4,
- each pair's t-sum is 3× longer and returns about √3× more.

The net factor is 4·√3/6 = 2/√3 ≈ 1.155 per unfrozen trit (measured 1.13–1.16). To break even you would need |S| ≲ T^0.369, which is better than square-root cancellation. To reach the 20.09 line you'd need T^0.207. Neither is plausible for a pairwise scheme. In base p the factor is 4√p/(2p), and the crossover is exactly p = 4. Base 3 sits on the wrong side of the line, and base 5 sits on the right side (control C3).

## Same-B₀ zero lemma (PROVED)

**Statement.** Take p an odd prime, α a unit, any m ≥ 1, and any fiber. If b and b′ share B₀ but differ in B₁-low, then Σ_t e(α(φ(b) − φ(b′))/N) = 0 exactly.

**Mechanics.** With the same B₀, the pinned terms are identical and cancel. What's left is α·A⁻¹·(b − b′), where b − b′ = 3^(k−1+i)·(unit) with 0 ≤ i ≤ k−m−1. Expand A⁻¹ in t.
- The linear term carries a unit over the denominator 3^d, with d = k−m−i ≥ 1.
- The j-th term has denominator at most 3^(d−(j−1)m) ≤ 3^(d−1).
- Now shift t by 3^(d−1)·s. Every term of degree ≥ 2 moves by an integer, while the linear term moves by (unit)·s/3.
- Summing over s ∈ {0, 1, 2} kills it. Since T = 3^(k−m) is a multiple of 3^d, the whole t-range splits into such triples.

**Measured.** Every same-B₀ off-diagonal pair is 0 to 1e−14, including m < k/2 (k = 7, m = 3: 276,480 of 276,480 pairs), and in base 5 too.

**Consequence.** Inside a fiber, the B₀ = B₀′ block is exactly its diagonal, T·2^(k−m) per B₀. Summed over fibers, that block is 12^k/6, which recovers Build 326's PROVED block and explains it.

## E1b: the B₀-block bound (the lever that works)

Don't open the B₁-low digits into pairs. Sum them coherently: V_t(B₀) = Σ_(B₁low) W[t, B₀ + 3^(k−1)B₁low]. Then

  BLK = Σ_(A₀) |F|² Σ_(B₀,B₀′) |Σ_t V_t(B₀) conj V_t(B₀′)|  ≥  E_k(α).

Exactness: with Re in place of |·| it reproduces E_k to float precision.

BLK / 12^k at the worst α (k = 2..7):

| k | m=1 | m=2 | m=3 | m=4 | m=5 | m=6 | m=7 |
|---|---|---|---|---|---|---|---|
| 2 | **0.297** | 0.333 | | | | | |
| 3 | **0.430** | 0.513 | 0.667 | | | | |
| 4 | **0.574** | 0.726 | 0.995 | 1.333 | | | |
| 5 | **0.745** | 1.019 | 1.398 | 1.916 | 2.667 | | |
| 6 | **1.051** | 1.425 | 1.915 | 2.672 | 3.758 | 5.333 | |
| 7 | **1.473** | 2.011 | 2.737 | 3.747 | 5.245 | 7.425 | 10.667 |

Now unfreezing *helps* at every step, so m = 1 (the coarsest fiber) wins. Streamed out to k = 9 (raw/BLOCKSUP.jsonl):
- k ≤ 8: worst α plus 4–8 random α, sup reported.
- k = 9: 3 lifts of the k = 8 worst α plus 6 random α.

| k | sup BLK/12^k (m=1) | Λ = 12·ratio | per trit |
|---|---|---|---|
| 3 | 0.4301 | 17.38 | 0.9033 |
| 4 | 0.5738 | 16.01 | 0.8910 |
| 5 | 0.7500 | 15.69 | 0.8880 |
| 6 | 1.0507 | 16.81 | 0.8983 |
| 7 | 1.4734 | 16.83 | 0.8984 |
| 8 | 1.9661 | 16.01 | 0.8910 |
| 9 | 2.6262 | 16.03 | 0.8912 |

- Average k = 2→9: Λ = 16.38, which is **0.8944 per trit**. Average k = 5→9: 16.42, which is 0.8947.
- The two-step alternation (≈16.0 and ≈16.8) is the same period-2 wobble the true sup E shows (ratios 12.0 / 14.5).
- In every k ≤ 8 run, the sup of BLK sits at the worst-E α, or within 4% of it.
- Caveat on k = 9: there is no exhaustive E_9 array, so the worst α there is a sampled stand-in.
- **Tag: MEASURED for k ≤ 9 at sampled α; COMPUTER-ASSISTED as a valid upper bound at each (k, α) computed. Not a proof of the rate for all k.**

For comparison, the true sup E grows at Λ ≈ 12.91 (0.8596 per trit, k = 2→8). The block bound wastes a factor of about 1.27 per level.

The remaining waste lives in the cross B₀ pairs, the same place B2's lived. The difference is that now each "particle" is a coherent bundle of 2^(k−m) strings instead of a single string, so the 4-versus-√3 fight doesn't happen at the B₁-low level at all.

**Where this points.** Do the same trick one level down: group B₀ by its top digits, sum coherently inside each group, and pay |·| only between groups. The same-B₀ lemma has a natural big brother to look for, a "same B₀-top" partial cancellation. That is OPEN.

## E2: transfer ratio (from the Build 339 arrays, every unit α)

R_k(α) = E_k(α)/E_(k−1)(α mod 3^(2k−3)):

| k | max R | mean R | R at worst α | parent of worst: percentile | max E_k / max E_(k−1) | frac R > 20.09 |
|---|---|---|---|---|---|---|
| 3 | 23.46 | 12.61 | 22.87 | 0.22 | 14.49 | 6.2% |
| 4 | 27.78 | 12.63 | 19.56 | 0.57 | 12.04 | 4.7% |
| 5 | 30.72 | 12.55 | 22.09 | 0.60 | 13.77 | 3.5% |
| 6 | 25.48 | 12.29 | 19.47 | 0.87 | 11.97 | 0.44% |
| 7 | 29.06 | 12.20 | 28.32 | 0.47 | 14.55 | 0.09% |
| 8 | 24.42 | 12.10 | 24.00 | 0.78 | 11.08 | 0.000% |

- **MEASURED: no pointwise transfer constant below about 24 exists.** The worst single-α jump even exceeds the trivial 24 at k = 4, 5, 6, 7 and 8. A "child ≤ Λ·parent" lemma is dead.
- The mean ratio heads to 12, which is just the average size.
- The sup-to-sup ratio stays at 11–14.5.
- The worst α is *not* sitting over a loud parent. Its parent lands mid-pack (22nd to 87th percentile). Hot spots are created at their own level by a fresh alignment, not passed down a chain. That's the reason a sup-to-sup argument can still work even though a pointwise one can't.
- The violent jumps (R > 20.09) are getting rare fast: 6% → 0.000%. If a "mostly-transfer" lemma could tolerate a vanishing exceptional set, it might be alive (OPEN).

## Controls

| # | control | result |
|---|---|---|
| C1 | full digits {0,1,2} in B₁ | E/12^k ≤ 1e−28 for all α tried, k = 2..5; the frozen factor is ≤ 1e−12, so the engine reads 0. PASS |
| C2 | 3 \| α (non-primitive) | E/12^k jumps to 0.667 / 2.67 / 10.7 / 42.7 / 171 / 683 (k = 2..7); the m = k column doubles (the unit identity breaks, as it should). PASS |
| C3 | base 5, digits {0,1} | identity error ≤ 1e−10; E/20^k stays 0.23–0.32 (k = 2..4), so 20^k scaling holds; same-B₀ pairs are 0 to 1e−14; and **B2 beats trivial** (k = 4: 1.68 vs 2.40). This is the predicted sign flip. PASS |
| C4 | base 4 | engine refuses: 2⁻¹ does not exist mod 4^n. PASS |
| C5 | interval enclosure (k = 4, worst α, m = 2) | exact 5757.7521625481 and B2 33276.6409896344 are enclosed, with width 1.6e−23. PASS |
| C6 | unit-sum identity 2·6^(k−1) | integer-exact, k = 1..7. PASS |
| H | harness selftest | SELFTEST PASSED |

## Tags at a glance

- **PROVED:**
  - the frozen factor F(A₀) = G_m(u₀);
  - the t-polynomial and its degree table;
  - the same-B₀ zero lemma (any odd p, any m ≥ 1);
  - Σ_units |G_k|² = 2·6^(k−1), which gives E_k ≤ 2·24^(k−1);
  - the diagonal floor 12^k/6, so any pair-by-pair scheme has Λ ≥ 12.
- **COMPUTER-ASSISTED:** each computed B2 and BLK value is a valid upper bound at its (k, α) (float, interval-checked at k = 4).
- **MEASURED:**
  - B2 never beats trivial in base 3 (k ≤ 7), with a loss of 2/√3 per unfrozen trit;
  - the block bound gives Λ ≈ 16.4 (0.894 per trit) at k ≤ 9;
  - no pointwise transfer below about 24;
  - worst α sits over a mid-pack parent.
- **HEURISTIC:** the 4√p versus 2p crossover at p = 4.
- **OPEN:**
  - turning the block bound into an all-k rate;
  - nested blocks (grouping B₀ by its top digits);
  - a transfer lemma with a vanishing exceptional set.

## Files

- `scripts/lib342.py`: engine (fiber split, frozen factor, B2, direct E)
- `scripts/p0_342.py`: P0 checks → `raw/P0.txt`
- `scripts/e1_342.py`: B2 sweep → `raw/E1.jsonl` (189 runs)
- `scripts/diag342.py`: mass map by pair class → `raw/DIAG.txt`
- `scripts/block342.py` and `scripts/blocksup342.py`: B₀-block bound → `raw/BLOCK.jsonl` and `raw/BLOCKSUP.jsonl`
- `scripts/e2_342.py`: transfer ratio → `raw/E2.txt`
- `scripts/ctrl342.py`: controls → `raw/CTRL.txt`
