# Build 339: The coset fiber above a Cantor inverse is a straight line. That breaks 0.9253, and the proved rate is now 0.897791 per trit

## Bottom line

1. **New proved rate (E1, PROVED with rigorous computer-assisted numerics).** For every s ≥ 2 and every 3 ∤ h,

   **M_s ≤ 0.6602 · 0.806028^⌊s/2⌋, which is 0.897791 per trit.**

   - It beats Build 301's 0.925936.
   - It also beats the **0.9253 ceiling** that Build 301 proved for any argument that only knows the Cantor inverses are distinct units.
   - It imports no black-box bound. Every number in the chain is either an exact identity or a cell-by-cell upper bound, and an independent interval-arithmetic run agrees with it.
   - It sits above the exact M_s at every s = 2…16, and it beats 301's bound at every m. At s = 200 it's 1.2·10⁻¹⁹, against 301's 1.0·10⁻¹⁴.

2. **Your Attack A was right about the gold and wrong about where it sits.** You were right that the Cantor inverses only ever land in 2^(r−1) of the 2·3^(r−1) unit classes mod 3^r. Restricting to those classes always helps. γ_r falls from 0.49 at r = 2 to 0.12 at r = 8 (P0.2).

   But with r fixed, that's a **constant**, not a rate. Build 301 had already banked it once (its 0.2425 constant). It can't move the rate, because the bound still pays for *all* 3^(m−r) lifts above each class. Here is the proof:
   - Push r up with m.
   - The top half still costs the full-group rate.
   - The recursion's fixed point is the old rate. That's the Meta No-Go you asked for, and it's PROVED.

3. **The "yes, and" that breaks it.** Above a class a mod 3^j, the Cantor inverses don't fill the lifts at random. For A = a + 3^j A′ with m ≤ 2j, the inverse is **exactly a straight line in A′**:

   A⁻¹ ≡ a⁻¹ − 3^j·a⁻²·A′ (mod 3^m)

   So the 2^(m−j) inverses above a class form an **affine copy μ·D_(m−j) + θ of the Cantor digit set itself**, with μ = βa⁻² a unit. The fiber sum is therefore a *Cantor-against-digit-product* sum, not a units sum. That gives:
   - the recursion V_m ≤ V_j · T_(m−j);
   - submultiplicativity T_(a+b) ≤ T_a·T_b.

   T_n is the worst case of Σ_(A′∈D_n) |G_n(θ − μA′)| over every real shift θ and every unit μ. The rate is T_10^(1/10) ≤ 3.22411, so the per-trit rate is √(3.22411/4) = **0.897791**.

4. **The route's own ceiling (MEASURED + HEURISTIC): 0.892762.** The worst fiber is always μ = 2 at θ = −1/2, at every level up to 10. That is rigorous at n ≤ 8, where all μ were scanned, and at n = 10 after pruning. That one family's growth converges to 3.18809263 by n = 20, which is 0.8927615 per trit. The truth for M_s is about 0.81 (V_m^(1/m) ≈ 2.62). So there is still air, and it lives in the coupling between μ = βa⁻² and the outer class a, which the sup throws away.

5. **E2, the pinned pool at k = 8.** A new transform engine computes E_k(α) for **every** α at once. It reproduces Build 326's numbers to all printed digits at k = 2…7: 326 took 10 minutes at k = 7, this takes 18 seconds. At k = 8: ****max_α E₈(α)/12^8 = 0.3557, which stays below 0.40, and it went DOWN from 0.3854 at k = 7.** The level-to-level growth is 11.08, the first time below 12. This came from all 9,565,938 units α in 16 minutes. The fixed-level bound is M₂₃ ≤ 0.03336, which is 0.863 per trit.**

   The cross-pair part is a zero-mean fluctuation. Averaged over all units α, E_k(α) is exactly 12^k/6, which is the fiber diagonal. For about 53% of α the cross part is negative (destructive). At the worst α it is positive and as large as the diagonal (O/D = 1.31 at k = 7). So the 12^k growth does **not** come from destructive interference at the worst α. It comes from the diagonal being 12^k/6 and the fluctuation staying within a bounded multiple of it.

Rung 3a: the standing record moves from 0.925936 to **0.897791**, and the 0.9253 distinctness ceiling is crossed unconditionally. Bucket C. The empty cell is untouched: this reads magnitudes, not individual powers of 2.

---

Folder: `fibercancel339/`.
- `scripts/tsup339.c` is the rigorous cell engine for T_n, with OpenMP and modes all / dump / @mu-list.
- `scripts/prune339.py` is the μ-pruning certificate.
- `scripts/certify339.py` does the identities, the exact V_m, the recursion check, the constant and the soundness check against the exact M_s.
- `scripts/ivcheck339.py` is the mpmath interval cross-check.
- `scripts/p0_339.py` covers P0.
- `scripts/pinfft339.py` is the all-α pinned-energy engine.
- `scripts/ctrl339.py` runs the controls; `scripts/lib339.py` holds shared helpers.
- `raw/` holds P0.txt, E1_Tn_rigorous.txt, tdump_n1..8.txt, E1_prune10.txt, mu10_survivors.txt, E1_T10_N256.txt, E1_certify.txt/.json, IVCHECK.txt, E2_pinned_k2_7.jsonl, E2_pinned_k8.jsonl and CTRL.txt.

A note on words. Per the project rules I don't use named inequalities. "The power-mean step at exponent q" turns Σ|x| into (count)^(1−1/q)(Σ|x|^q)^(1/q). "The L² count" is the orthogonality identity Σ_t e(xt/3^n) = 3^n·[x ≡ 0].

## Set-up (from Builds 278, 301 and 326)

The objects:
- C_s = {1 + Σ_(i=1)^(s−1) ε_i 3^i : ε_i ∈ {0, 1}}, the Cantor set.
- D_n = {Σ_(i<n) ε_i 3^i : ε_i ∈ {0, 1}}, the digit set.
- G_n(x) = Σ_(u∈D_n) e(xu/3^n), so |G_n(x)| = Π_(t=1)^n |2cos(πx/3^t)|. That product formula makes sense for any real x.
- M_s = max over primitive h of |F_s(h)|/2^(s−1).

Build 301, Step 1 (re-derived here): for s = 2m or 2m + 1,

  |F_s| ≤ 2^(s−2m) Σ_(A∈C_m) |G_m(βA⁻¹)|, with β a unit mod 3^m.

So **M_s ≤ 2·V_m/4^m**, where V_m := max over units β of Σ_(A∈C_m) |G_m(βA⁻¹)|.

## P0. Premise checks (`raw/P0.txt`)

### P0.1 (a) What pool did Build 301 use?

**All 3^m residues, non-units included.** `postnikov301.py` sets `w = np.arange(3**n)` in both Z_m and the sup H_n. So the L² constant is Z_m(2) = 6^m.

Verified exactly for m = 1…8:
- the units carry 2·6^(m−1) (a third of it);
- the single class u ≡ 1 mod 3 carries 6^(m−1) (a sixth).

301's E3.6 constant (V₁₆) already restricted the bottom 16 trits to the Cantor-inverse classes. That changed the constant from 1.294 to 0.2425 and left the rate alone. Remember that, because it is the whole story of Attack A.

### P0.1 (b) The coset-fiber identity

Your identity holds exactly. Let U_r = {A⁻¹ mod 3^r : A ∈ C_r}. Then

  Σ_(b₀∈U_r) Σ_(t<3^(m−r)) |G_m(α(b₀ + 3^r t))|² = 3^(m−r) Σ_(w∈D_(m−r)) Σ_(u_top, v_top ∈ D_r) W_r(u_top − v_top) = **6^(m−r) · Σ_(b₀∈U_r) |G_r(αb₀)|²**,

with W_r(Δ) = Σ_(b₀∈U_r) e(αb₀Δ/3^r).

The check covered 200 random (m ≤ 8, r < m, unit α). There were **0 failures** and the maximum relative error was 5·10⁻¹⁴. The Cantor sum never exceeded the coset-fiber sum.

**The w-dependence you flagged is exactly zero in the square.** The t-sum forces u ≡ v mod 3^(m−r), so u and v share their bottom trits w. Then u − v = 3^(m−r)(u_top − v_top) as integers, and w cancels with no carry. The w·t cross term lives inside G_m, not in |G_m|², so every w-block is identical. (PROVED, one line.)

### P0.2 γ_r and λ_max, r = 1…8 (sup over every unit α mod 3^r)

| r | \|U_r\| | γ_r vs unit group 2·6^(r−1) | vs 301's pool 6^r | worst α | sup λ_max(U_r) | λ_max(all units) | ratio |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 0.50000 | 0.16667 | 1 | 2.00 | 3 | 0.667 |
| 2 | 2 | 0.48995 | 0.16332 | 1 | 6.00 | 9 | 0.667 |
| 3 | 4 | 0.44844 | 0.14948 | 1 | 17.73 | 27 | 0.657 |
| 4 | 8 | 0.34151 | 0.11384 | 80 | 46.53 | 81 | 0.575 |
| 5 | 16 | 0.27168 | 0.09056 | 1 | 125.42 | 243 | 0.516 |
| 6 | 32 | 0.20922 | 0.06974 | 1 | 313.75 | 729 | 0.430 |
| 7 | 64 | 0.16105 | 0.05368 | 1 | 782.49 | 2187 | 0.358 |
| 8 | 128 | 0.12334 | 0.04111 | 1 | 1929.0 | 6561 | 0.294 |

The λ columns at r = 7 and 8 are sampled on 400 α values plus the argmax.

**Honest answer: γ_r < 1 for every r ≥ 2, and no rogue α saturates U_r.** The worst α is almost always α = 1, the dark unit, where U_r sits on its own Cantor shape. γ_r shrinks by about 0.77 per level (MEASURED). So the projection is real. The next section says why, with r fixed, it's only a constant.

## E1. The rate

### E1.0 The Meta No-Go for fixed-r coset projection (PROVED)

For any q and any fixed r, the class lemma (301 E3.6) gives

  Σ_(A∈C_m) |G_m(βA⁻¹)|^q ≤ Σ_(c∈βU_r) |G_r(c)|^q · S_(m−r)(q),

where S_n(q) = sup_θ Σ_(w mod 3^n) Π|2cos(π(w + θ)/3^t)|^q is the full shifted lift sum.
- The first factor is a constant in m, which is γ_r in disguise.
- The rate is that of S, which is 301's rate, whatever r is.

Let r grow with m as V_m ≤ V_r·S_(m−r). The fixed point of v ≤ v^(r/m)·σ^(1−r/m) is v = σ, the old rate again. **Bottom-r projection with the full top fiber can never beat 0.925936.** It isn't a rogue α that defeats it. It's the top fiber being charged as if it were all 3^(m−r) lifts.

### E1.1 The top fiber is a line (PROVED)

**Lemma 1 (affine inverse).** Let a ∈ C_j, A′ ∈ D_(m−j), A = a + 3^j A′ and m ≤ 2j. Then

  A⁻¹ ≡ a⁻¹ − 3^j a⁻² A′ (mod 3^m).

*Proof.* (a + 3^j A′)(a⁻¹ − 3^j a⁻² A′) = 1 − 3^(2j) a⁻² A′² ≡ 1, since 2j ≥ m. ∎ Checked on 3000 random cases with 0 failures.

**Lemma 2 (fiber factorisation).** Write x = βA⁻¹ mod 3^m. Let c = x mod 3^j, θ = (βa⁻¹ mod 3^m)/3^j (a real number) and μ = βa⁻² (a unit). Then

  |G_m(x)| = |G_j(c)| · f_(m−j, μ)(θ), with f_(n,μ)(θ) := Π_(s=1)^n |2cos(π(θ − μA′)/3^s)|.

*Proof.* Factors t ≤ j read only x mod 3^t, which is fixed by a. Factors t > j read (θ − μA′)/3^(t−j) by Lemma 1. The integer multiples of π that drop out don't change |cos|. ∎ Checked on 3000 random cases; the maximum relative error is 1.3·10⁻¹⁴ in exact-reduced arithmetic.

**Definition.** T_n := sup over real θ and units μ mod 3^n of Σ_(A′∈D_n) f_(n,μ)(θ).

**Recursion (PROVED).** Sum Lemma 2 over A′, bound the fiber by T_(m−j), and the outer sum by V_j:

  **V_m ≤ V_j · T_(m−j)** whenever m − j ≤ j.

**Submultiplicativity (PROVED).** Split A′ = A₁ + 3^a A₂. The bottom factors read θ − μA₁, since μ3^a A₂ shifts them by integer multiples of π. The top factors read a level-b sum at the shift (θ − μA₁)/3^a with μ mod 3^b. So **T_(a+b) ≤ T_a·T_b**.

Both checks pass: for every split with m ≤ 15 (56 checks) there are 0 violations of V_m ≤ V_j·T_(m−j). The tightest ratio is 0.98.

**Why the exponent is q = 1 (MEASURED).** I scouted q = 0.5…2:
- q = 1 (no power-mean step at all) wins.
- q = 1.25, 1.5 and 2 give 0.9017, 0.9037 and 0.9080 at n = 7.
- q < 1 is legal (Σ|x| ≤ (Σ|x|^q)^(1/q)) but blows up past 1.

In this route the fiber sum is already small enough that the plain triangle wins.

### E1.2 Rigorous T_n (`tsup339.c`, `raw/E1_Tn_rigorous.txt`)

**The cell method.** The θ axis is cut into cells of width 1/N over one period 3^n. Because μA′ is an integer, θ in cell c means θ − μA′ is exactly in cell c − μA′N. So

  sup over the cell of Σ_(A′) f ≤ Σ_(A′) ĝ[c − μA′N],

where ĝ is the per-cell maximum of the digit product:
- each factor is 2 if the cell contains a multiple of 3^s, and otherwise the larger endpoint value;
- each factor gets +10⁻¹²;
- each final sum gets ×(1 + 10⁻⁹).

All units μ are scanned; μ and −μ mirror, so only half are needed.

| n | N | T_n ≤ | T_n^(1/n) | worst μ | worst θ |
|---|---|---|---|---|---|
| 1 | 64 | 3.48023 | 3.48023 | 1 | ½ |
| 2 | 64 | 11.34652 | 3.36846 | 2 | −½ |
| 3 | 64 | 36.37844 | 3.31346 | 2 | −½ |
| 4 | 64 | 116.14548 | 3.28285 | 2 | −½ |
| 5 | 64 | 370.42191 | 3.26392 | 2 | −½ |
| 6 | 64 | 1181.05732 | 3.25121 | 2 | −½ |
| 7 | 64 | 3765.42207 | 3.24213 | 2 | −½ |
| 8 | 64 | 12004.60451 | 3.23533 | 2 | −½ (all 2187 μ) |
| **10** | **256** | **121367.09112** | **3.22411181** | **2** | **−½** (pruned, below) |

**Pruning for n = 10 (PROVED lemma, `prune339.py`).** f_(n,μ)(θ) ≤ T_a · f_(n−a, μ mod 3^(n−a))(θ) pointwise; it's the same split as submultiplicativity. The steps:
- The level-10 value f(μ = 2, θ = −½) = 121149.24 is actually attained, so any μ whose level-8 class bound times T₂ ≤ 11.3465 falls below it can't be the sup.
- Only the class ±2 mod 3^8 survives (threshold 10677.2; the next class sits at 10421.9).
- That leaves 9 values of μ mod 3^10, all scanned at N = 256.
- The rigorous value 121367.09 sits 0.18% above the attained 121149.24.

**Interval cross-check (`ivcheck339.py`, `raw/IVCHECK.txt`).**
- At n = 4, N = 32, every μ: an mpmath interval enclosure of each cell gives 116.9392161868, and the float engine gives 116.9392163040. The float engine is above, as it should be. The dense-grid lower bound is 115.3355, and the order grid ≤ interval ≤ float holds.
- At the argmax cells of n = 8 and n = 10, the interval enclosures are 12004.604496 and 121367.090993. Both are at or below the float bounds.

### E1.3 The theorem (`certify339.py`, `raw/E1_certify.txt`)

**Theorem (PROVED; computer-assisted rigorous numerics).** Let τ = T₁₀^(1/10) ≤ 3.22411181. For all s ≥ 2 and all 3 ∤ h,

  **M_s ≤ 2C·(τ/4)^⌊s/2⌋ = 0.6602 · 0.806028^⌊s/2⌋, i.e. 0.897791 per trit,** with C = 0.33008.

*Proof.*
1. M_s ≤ 2V_m/4^m (301, Step 1).
2. For m ≤ 15, V_m is exact; it's computed by a transform in discrete-log coordinates and re-summed directly at the argmax β, with a margin of 10⁻⁷.
3. For m ≥ 16, B_m := min over j ∈ [⌈m/2⌉, m−1] of B_j·T̄_(m−j), where T̄ is the best submultiplicative product of the rigorous T's.
4. For m ≥ 20 the split j = m − 10 gives B_m/τ^m ≤ B_(m−10)/τ^(m−10). So the sup of B_m/τ^m is reached below m = 20, and it equals C = 0.33008. ∎

**Soundness (the bound never dips below the truth):**

| s | exact M_s | new bound | 301 bound |
|---|---|---|---|
| 4 | 0.4087 | 0.4264 | 0.951 |
| 8 | 0.2134 | 0.2464 | 0.699 |
| 10 | 0.1334 | 0.1778 | 0.599 |
| 12 | 0.0759 | 0.1229 | 0.514 |
| 14 | 0.0493 | 0.0864 | 0.441 |
| 16 | 0.0315 | 0.0583 | 0.378 |

All 15 values s = 2…16 are sound. At s = 2 the bound is tight: 0.5 = 0.5.

Against 301's sharp constant (0.2425·0.857357^m for s ≥ 32): at m = 32 it's 9.3·10⁻⁵ vs 1.8·10⁻³; at m = 100 it's 4.1·10⁻¹¹ vs 5.0·10⁻⁸; at m = 200 it's 1.2·10⁻¹⁹ vs 1.0·10⁻¹⁴. **The new bound wins at every m.**

**Consequence (PROVED from the theorem, by 301's derivation).** The uniform block-equidistribution slope becomes g/r < −ln ρ/(ln 3 + ln ρ) = 0.10782/0.99079 = **0.10882** (it was 0.07532).

### E1.4 How far this route goes (MEASURED + HEURISTIC)

The μ = 2, θ = −½ family has growth ratios 3.2552, 3.2043, 3.1920, …, 3.1880926344, which are stable to 10 digits by n = 20. That's the ceiling of the route *if μ = 2 stays the worst unit forever*. It holds rigorously at n ≤ 8 (all μ) and at n = 10 (pruned). The ceiling is √(3.18809/4) = **0.8927615 per trit**. Pushing the rigorous n from 10 toward 20 would walk the proved rate from 0.89779 toward 0.89276.

Why μ = 2, θ = −½? μ ≡ −1 mod 3 flips the bottom digit's phase, and θ = −½ puts every factor at its |cos(π/6)| = √3/2 ridge. It's the one affine copy of D_n that hugs the ridge of the digit product at every scale at once.

The real M_s grows like V_m^(1/m) ≈ 2.62 (it was 2.6204 at m = 15 and still creeping up), which is about 0.81 per trit. The gap from 3.19 to 2.62 is the **coupling** the sup throws away: μ = βa⁻² changes with the outer class a, so the adversary can't pin μ = 2 above every class at once. That's where the next build should dig.

### What happened to E1.2 of the brief (top-r interval projection)

Not needed: E1.1 succeeded, through the affine-fiber route rather than the γ_r one. The half-interval observation (A < (3^k + 1)/2) is still true. It's a single factor of 2 in the pool, so it's a constant, by the same no-go.

## E2. The pinned pool (`pinfft339.py`, `raw/E2_pinned_*.jsonl`)

### E2.0 A faster exact engine (PROVED identity)

At v = αA⁻¹, Build 326's a-dependence collapses: c·a·v² = 3^k·2⁻¹·α·A⁻² mod N. So Q·G is one sum over B ∈ D_(2k−1), Σ_B e(αφ_A(B)/N), with φ_A(B) = A⁻¹B − 3^k 2⁻¹ A⁻² B₀².

With h_A the histogram of φ_A, **E_k(α) = Σ_A |ĥ_A(α)|² for every α at once.** That's 2·3^(k−1) transforms of length 3^(2k−1). The real-input transform covers α and −α together; that's the ±1 conjugation reduction you suggested.

### E2.1 Exact values, all α

| k (s) | max_α E/12^k | min_α E/12^k | mean over units | worst α | bound on M_s (squaring step) | time |
|---|---|---|---|---|---|---|
| 2 (5) | 0.22923 | 0.11983 | 1/6 | 8 | 0.5078 | <1 s |
| 3 (8) | 0.27670 | 0.10240 | 1/6 | 121 | 0.3417 | <1 s |
| 4 (11) | 0.27767 | 0.08945 | 1/6 | 959 | 0.2096 | <1 s |
| 5 (14) | 0.31872 | 0.09380 | 1/6 | 9761 | 0.1375 | <1 s |
| 6 (17) | 0.31789 | 0.09635 | 1/6 | 3524 | 0.0841 | 0.5 s |
| 7 (20) | 0.38537 | 0.11038 | 1/6 | 796433 | 0.0567 | 18 s |
| **8 (23)** | **0.35568** | 0.11771 | 1/6 | 90760 | **0.03336** | 982 s |

Rows k = 2…7 match 326's maxima to every printed digit: 33.009606, 478.133, 5757.75, 79306.78, 949208.5 and 13808372.39. (326's worst α values are the conjugates of these, since ±α are the same.)

**k = 8 verdict (COMPUTER-ASSISTED, all 9,565,938 units α).** The ratio came back **down**, from 0.3854 to 0.3557, so it did not jump. The growth per level now reads 14.5, 12.0, 13.8, 12.0, 14.5, **11.1**. The two-level averages (12.9, 13.2, 13.1) still sit near 13, so I would not call this a sub-12 trend yet, but the drift toward 0.40 has stopped. The fixed-level squaring bound gives M₂₃ ≤ 0.03336, which is 0.863 per trit (MEASURED at one level, not an all-s statement).

### E2.2 Fiber diagonal vs cross pairs

D_fiber keeps the pairs with u ≡ v mod 3^(k−1) (326's B₀ block). It is **exactly 12^k/6 for every α** (PROVED in 326). Everything else is O_cross = E − D_fiber.

| k | O/D at worst α | O/D at best α | fraction of α with O < 0 |
|---|---|---|---|
| 2 | +0.375 | −0.281 | 0.556 |
| 3 | +0.660 | −0.386 | 0.531 |
| 4 | +0.666 | −0.463 | 0.517 |
| 5 | +0.912 | −0.437 | 0.532 |
| 6 | +0.907 | −0.422 | 0.532 |
| 7 | +1.312 | −0.338 | 0.530 |
| 8 | +1.134 | −0.294 | 0.529 |

**The answer to "destructive or sub-dominant?" is neither, exactly.**
- The **mean over units α of E is exactly 12^k/6** at every k (MEASURED to 16 digits; it follows from the L² count over α). So O_cross has mean zero, and it's negative for slightly more than half the α.
- At the worst α it's **constructive**, and as large as the diagonal: O/D creeps 0.38 → 1.31 over k = 2…7.

So the 12^k comes from a diagonal of exactly 12^k/6 plus a zero-mean cross fluctuation whose maximum over about 3^(2k) frequencies is a slowly growing multiple of the diagonal. If O/D grows like a power of k, then 12^k survives with polynomial slack. If it grows geometrically, the rate creeps above 12. The measured ratios per level are 1.76, 1.01, 1.37, 0.99, 1.45 (alternating), and then 0.86 at k = 8. That's the honest state of the hypothesis.

## Lethal controls (`raw/CTRL.txt`)

| Control | Result |
|---|---|
| Flat-phase fiber, μ = 0 (non-unit) | T_n(μ = 0, θ = 0) = 4^n exactly at n = 4, 6, 8, so rate 1.000. The recursion reports no decay when the fiber is flat. The <1 rate uses only μ = βa⁻² being a unit, which is automatic in base 3. PASS |
| Base-4 commensurable | \|M_s^(4)\| at the 2-adic resonant α = 2^(2s−1) is 1.000000 at s = 4, 6, 8, 10, so rate 1.000. The base-4 fiber sup over all μ is exactly 4^n (n = 3, 4, 5): even μ is allowed because 2 isn't a unit mod 4^n. Restricted to odd μ it decays (3.58, 3.57, 3.55 per level). Any <1 statement needs the multiplier to be a unit; in base 3 that's gcd(2, 3) = 1. PASS |
| Flat-phase pinned pool (α = 0) | E(0) = \|P_k\|·4^(2k−1) exactly at k = 2…7, so every pair sum is positive and Σ\|S\| = E. The engine sees no cancellation when there is none. PASS |
| Interval cross-check | float ≥ interval ≥ grid at n = 4, all μ; the argmax cells at n = 8 and 10 enclose below the float bound. PASS |
| Theorem vs truth | 2B_m/4^m ≥ exact M_s at every s = 2…16. PASS |
| `blindspot_harness.py --selftest` | SELFTEST PASSED |

## Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| **M_s ≤ 0.6602·0.806028^⌊s/2⌋, 0.897791 per trit** | PROVED (computer-assisted rigorous cell numerics + interval cross-check) | C | — | No |
| Affine inverse lemma and fiber factorisation | PROVED | A (digit-level algebra) | — | No |
| V_m ≤ V_j·T_(m−j), T submultiplicative, μ-pruning lemma | PROVED | C | — | No |
| Crossing the 0.9253 distinctness ceiling | PROVED (consequence) | C (meta) | — | No |
| Slope g/r < 0.10882 | PROVED (from the theorem) | C | — | No |
| Fixed-r coset projection is constant-only | PROVED (Meta No-Go) | C (meta) | — | No |
| γ_r table, r ≤ 8 | COMPUTER-ASSISTED | C | finite window | No |
| Route ceiling 0.8927615 (μ = 2 family) | MEASURED + HEURISTIC | C | — | No |
| True V-rate ≈ 2.62, about 0.81 per trit | MEASURED | C | finite window | No |
| E_k(α) all-α engine identity | PROVED | A | — | No |
| max_α E_k/12^k at k = 8 | COMPUTER-ASSISTED | D / C | finite window | No |
| O_cross zero-mean over α, constructive at the worst α | MEASURED | C | — | No |
| 12^k hypothesis ⇒ 0.8491 | CONDITIONAL (unchanged) | C | — | No |

## Standing benchmarks after Build 339

- **Proved primitive rate:** 0.925936 → **0.897791 per trit**, below the old 0.9253 ceiling.
- **Uniform slope:** 0.07532 → **0.10882**.
- **Route ceiling (affine fiber with full sup):** about 0.89276 (HEURISTIC).
- **CONDITIONAL:** 0.8491 (pinned 12^k hypothesis), now measured to k = 8.
- **Truth:** about 0.79–0.81 per trit.

## Where this points

1. **Push the rigorous n.** Every two extra levels shave a little off: n = 12 should give about 0.8970 and n = 20 about 0.8952, creeping toward 0.89276 only slowly, since T_n^(1/n) closes its gap like 1/n. The pruning lemma keeps the μ-scan tiny, since only the class ±2 survives. The cost is the θ grid, which grows by 3 per level.
2. **Keep the coupling.** The bound replaces Σ_a |G_j(βa⁻¹)| f(θ_a, βa⁻²) by V_j·sup f. But μ_a = βa⁻² moves with a. Only the a with βa⁻² ≡ ±2 mod 3^n see the worst fiber; the others see fibers that are about 13% smaller (the second-best class at n = 8 is 10422 against 12005). A weighted recursion that remembers μ mod 3^n is a finite transfer matrix. Its top eigenvalue is a rigorous rate that sits between 0.8928 and the truth.
3. **The pinned pool.** The cross fluctuation is zero-mean. A fourth-moment count over α (Σ_α O²) is an honest L² count on the transform side, and it would bound how often O can be large. That's the natural next test for the 12^k hypothesis.
