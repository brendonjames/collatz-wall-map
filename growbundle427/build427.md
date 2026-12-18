# Build 427: growing bundles do dive under √288, and the proved floor stops blocking them; the height-split proof of ρ_k → 0 breaks, and I can show exactly where

**Headline.** Three results, one per task.

1. **The P0 proof doesn't close (BREAK, documented to the line).**
   - Splitting the bundle weight |G′_t|² at the linearization height h gives an **exact identity**: J = Σ_c ω_c·I^W(αD_c). That's PROVED and checked to 2.6 × 10⁻¹⁵.
   - From it, the rigorous inequality ρ_k ≤ 2^(k−h)·κ_k, where κ_k is the worst *half-weighted* inverse sum.
   - Computed exactly to k = 12, that bound sits at **1.0–3.6**. That's useless, since the trivial bound is 1.
   - The surprise is that **κ_k on its own tracks ρ_k almost exactly** (0.614 vs 0.606 at k = 3, 0.087 vs 0.119 at k = 12). The low half of the weight already carries the whole sum. Only the ℓ¹ price 2^(k−h) of expanding the high half kills the proof.
2. **The top-grouping eigenvalue floors are certified for j = 1…7.** λ(j, j) = 0.5, 0.2538, 0.1294, 0.0660, 0.0337, 0.0172, 0.00878. The ratio per bundled trit settles at **0.5105**.
3. **Growing bundles beat √288 on every path I measured.** Fits give Λ(¼) ≈ 15.5, Λ(⅓) ≈ 15.0 and Λ(½) ≈ 14.1, all under both 16.971 (√288) and 16.757. That's **0.886 / 0.882 / 0.873 per trit**.
   - This doesn't contradict 406's no-go. That theorem covers *fixed* j. Once j grows, the proved floor itself decays like (0.5105/2)^j, so it stops blocking.
   - These are measurements on one α family, plus a short check on 406's true worst cases (k ≤ 7). They are not a theorem. What stands in the way is the off-diagonal, which grows like ≈1.9^j.

Folder: `growbundle427/`.

| file | what it does |
|---|---|
| `scripts/p0_427.py` | the height split: identity check, exact κ_k (one FFT per α class), per-k bound, the square-sum autopsy |
| `scripts/lam427.py` | λ(j, s) for j = 1…7 (406's matrices; Weyl-margin certification) |
| `scripts/cs427.py` | grouped pairing CS_r in t-chunks, so k = 12 fits in memory (k = 13 also fits, but I stopped it at the time cap). It reproduces 406's k = 8 rows to 6 digits |
| `scripts/e2_427.py` | Λ(ε) fits, path-wise Λ, floor curves, worst-case sanity check |
| `scripts/verify427.py` | writes `raw/verify.txt` |

The raw files are P0_split.txt/.json, E1_top_lambda.txt/.json, E1_grow.jsonl, E2_fit.txt and verify.txt. The 406 engine (`lib406.Dset`) and 406's sweep table are only read.

---

## P0. Splitting at the linearization height

**Setting** (406's): J(α) = Σ_t |G′_t|²·e(α a_t/3^(k+1)), with |G′_t|² = ∏_(s=2..k) |1 + e(u_t/3^s)|², u_t = α a_t mod 3^k, and ρ_k = max_α |J|/6^(k−1).

### The split (PROVED)

Take h = ⌈(k+1)/2⌉ and write A = w + 3^h z, so that a ≡ w⁻¹ − 3^h w⁻² z (mod 3^(k+1)).

- **The low factors (s = 2…h)** see u mod 3^h = α w⁻¹ only. Keep them as a weight W(t) ≥ 0 that depends on w alone.
- **The high factors (s = h+1…k)** get expanded: ∏(2 + e(x) + e(−x)) = Σ_c ω_c e(cu), with ℓ¹(ω) = 4^(k−h).
- Each term becomes e(cu)·e(αa/3^(k+1)) = e(α D_c a/3^(k+1)), where D_c = 3^(k+1)c + 1 ≡ 1 (mod 3) is a unit.

> **J(α) = Σ_c ω_c · I^W_α(α D_c)**, where I^W_α(δ) = Σ_t W(t) e(δ a_t / 3^(k+1)).

Checked on 32 random cases (k = 3…6, both A0) with max relative error 2.57 × 10⁻¹⁵.

The total weight is Σ_t W = 3^(k−h)·6^(h−1) for every α. That's PROVED: only the diagonal term survives the class sum, by the same argument as 406's 6^(k−1). It's also checked in every case. So:

> **ρ_k ≤ 2^(k−h) · κ_k**, where κ_k = max over α and unit δ of |I^W_α(δ)| / Σ W.

### The numbers (COMPUTER-ASSISTED: exact FFT over every α class mod 3^h and every unit δ)

| k | h | κ_k | 2^(k−h) κ_k (rigorous bound on ρ_k) | 406's measured ρ_k | unweighted max \|I\|/3^(k−1) |
|---|---|---|---|---|---|
| 3 | 2 | 0.6144 | 1.229 | 0.606 | 0.509 |
| 5 | 3 | 0.4192 | 1.677 | 0.409 | 0.189 |
| 7 | 4 | 0.2622 | 2.097 | 0.293 | 0.076 |
| 9 | 5 | 0.1713 | 2.740 | 0.205 | 0.025 |
| 11 | 6 | 0.1137 | 3.637 | 0.158 | 0.0091 |
| 12 | 7 | 0.0866 | 2.770 | 0.119 | 0.0052 |

All rows k = 3…12 are in `raw/P0_split.txt`.

**What breaks.** κ_k falls by about ×0.81 per k, but the price 2^(k−h) ≈ √2^k grows faster. The bound climbs, so **the height split doesn't prove ρ_k ≤ Cθ^k.** Honest verdict: **ρ_k → 0 is still OPEN.**

**The autopsy (PROVED inequality).** The square-sum inequality |Σxy| ≤ √(Σx²)·√(Σy²), applied to κ, uses two facts:
- Σ_w W² = 3^(k−h)·18^(h−1) (only the diagonal survives again);
- Σ_w |z-sum|² ≤ (3^h/P)(P² − 1)/4.

For k = 2h − 1 that gives 2^(k−h)κ ≤ 1.5·√2^(h−1), which grows (3.65 at k = 3, 162 at k = 12). The expansion's ℓ¹ cost is 2^(k−h) relative to 6^(k−h), so the weighted inverse sum would have to cancel better than 0.707^k. The square-sum inequality can only certify 0.707^h. The true κ does cancel better (×0.81 per k) but not by enough.

**The yes-and.** The interesting column is κ_k against ρ_k. **They agree to within 30% at every k.** The low half of the bundle (the factors that see only w) already makes the whole sum. The high half adds almost nothing on average, but bounding it by ℓ¹ throws a factor √2^k away. So the right target for a proof is **κ_k itself**, together with a way to bound the high factors that doesn't expand them, for example as a smooth function of z summed by parts. Unweighted inverse sums cancel like 3^(−k/2) (406's theorem). The weight W slows the cancellation from 0.58 to about 0.81 per k.

---

## E1. Eigenvalue floors for j ≤ 7 and CS along growing bundles

### λ(j, s), top grouping (`raw/E1_top_lambda.txt`). COMPUTER-ASSISTED

The certification: float eigenvalues minus 10⁻⁹, against a slack ≤ n·10⁻¹³ + n·2^j·10⁻¹⁵ by the perturbation bound. λ(j, s) bounds every r ≥ s (406, PROVED).

| j | λ(j, j) | λ(j, j+1) | λ(j, j+2) |
|---|---|---|---|
| 1 | 0.50000000 | 0.53015369 | 0.53333062 |
| 2 | 0.25383437 | 0.27707478 | 0.27954798 |
| 3 | 0.12938755 | 0.14333139 | 0.14482167 |
| 4 | 0.06602677 | 0.07370243 | 0.07452445 |
| **5** | **0.03370441** | 0.03777312 | 0.03820929 |
| **6** | **0.01720658** | 0.01932433 | 0.01955148 |
| **7** | **0.00878446** | 0.00987662 | 0.00999379 |

Rows j ≤ 4 reproduce 406 to all 8 digits. The ratio λ(j+1, j+1)/λ(j, j) = 0.5077, 0.5097, 0.5103, 0.5105, 0.5105, 0.5105, so **λ_j ≈ c·0.5105^j**. The minimizer is μ′ = 1 or one of its lifts every time.

**Consequence (PROVED from 406's floor theorem).** The floor in normalized units is FL/√2^(k−1) ≥ λ(j, j)/(6·2^j) ~ (0.5105/2)^j = 0.2553^j. Along j = εk, the floor's growth base is √288·0.2553^ε: 12.06 at ε = ¼, 10.77 at ⅓, 8.57 at ½. **The floor no longer forbids going under √288 once j grows.** This is the door 406's theorem left open, since that theorem is for fixed j.

### CS_r along j = ⌊k/4⌋, ⌊k/3⌋, ⌊(k−1)/2⌋ (`raw/E1_grow.jsonl`). MEASURED, α = 90760 and its lifts

The chunked engine reproduces 406's k = 8 values (1.230569, 1.255332, 0.884237, 0.855424) to every printed digit. Normalized CS_r/√2^(k−1), where flat means √288:

| k | j = 0 (pairing) | low ⌊k/3⌋ | top ⌊k/3⌋ | low ⌊(k−1)/2⌋ | top ⌊(k−1)/2⌋ |
|---|---|---|---|---|---|
| 6 | 0.2351 | 0.0911 | 0.1120 | 0.0911 | 0.1120 |
| 8 | 0.2439 | 0.1088 | 0.1110 | 0.0782 | 0.0756 |
| 9 | 0.2404 | 0.0666 | 0.0670 | 0.0466 | 0.0473 |
| 10 | 0.2396 | 0.0664 | 0.0662 | 0.0476 | 0.0469 |
| 11 | 0.2384 | 0.0691 | 0.0626 | 0.0347 | 0.0312 |
| 12 | 0.2365 | 0.0485 | 0.0430 | 0.0347 | 0.0301 |

The j = 0 column is 372's plain pairing. It's flat, which is √288, as 372 and 406 proved. Every bundled column falls.

---

## E2. Fitting Λ(ε) (`raw/E2_fit.txt`). MEASURED + HEURISTIC

**Model.** log(norm) = a + b·k + c·j, fit on all k ≥ 6 points (19 per grouping):

| grouping | per bundled trit | per k at fixed j | rms residual |
|---|---|---|---|
| low | ×0.6945 | ×1.0002 (base 16.973 ≈ √288 ✓) | 0.053 |
| top | ×0.6906 | ×0.9726 (base 16.51, a finite-k drift) | 0.045 |

So **Λ(ε) = √288 · e^(b + cε):**

| ε | low | top | top with the drift removed | per trit (low) |
|---|---|---|---|---|
| ¼ | **15.50** | 15.05 | 15.47 | 0.8861 |
| ⅓ | **15.03** | 14.59 | 15.00 | 0.8817 |
| ½ | **14.15** | 13.72 | 14.10 | 0.8728 |

**Path-wise, with no model** (first to last k on each path): low gives 15.53 / 14.92 / 14.38, top gives 15.09 / 14.71 / 14.14. **All six are under 16.757 and under √288.**

**Sanity check on true worst cases.** On 406's full unit sweeps (k ≤ 7), the same paths give 15.71 and 14.41 (low ⌊k/3⌋ and ⌊(k−1)/2⌋), against 15.07 and 13.82 for α = 90760 on the same short span. So the worst α sits about 4% higher but is still under √288. The ⌊k/4⌋ path is j = 1 throughout k ≤ 7, so it just shows 406's fixed-j transient (17.3).

### What this does and doesn't say

- **The direction is real.** Bundling a growing number of trits beats the √288 wall on every measured path, at about ×0.69 per bundled trit. The fixed-j no-go (406) is exactly a statement about ε = 0.
- **It's not a theorem, and it isn't free.** At j = k − 1 there's only one group, and CS_0 is the true sum itself. So growing j interpolates between the pairing bound (ε = 0) and the truth (ε = 1, about 0.81 per trit). A *proof* along j = εk needs an upper bound on the grouped off-diagonal Tr K_g²/D, which 406 measured growing like ≈1.9^j. Since the floor side now decays like 0.2553^j, the off-diagonal is the only thing left to control.
- **The fit is on one α family.** That's fine for direction and not fine for a bound.

**Which number to compare with.** Per trit = (Λ/32)^(1/6): √288 ↔ 0.89969 and 16.757 ↔ 0.897791. The measured paths sit at 0.873–0.886.

---

## Controls

| control | result |
|---|---|
| split identity | 32 checks, error 2.6 × 10⁻¹⁵ ✓ |
| Σ_t W = 3^(k−h) 6^(h−1) | exact in every case ✓ |
| unweighted inverse sums (406's P0.1) | max \|I\|/3^(k−1) = 0.509 … 0.0052, decaying like 3^(−k/2) as 406 proved ✓ |
| λ(j, s), j ≤ 4 | identical to 406 to 8 digits ✓ |
| chunked CS engine vs 406 (k = 8, α = 90760) | low2 1.230569, top2 1.255332, low3 0.884237, top3 0.855424 ✓ |
| j = 0 column | flat (0.22–0.24), i.e. √288, as proved ✓ |
| lethal: square-sum version of the split | grows (3.65 → 162), so this route *must* fail, and it does ✓ |
| `blindspot_harness.py --selftest` | SELFTEST PASSED (`raw/verify.txt`) ✓ |

## Status ledger

| finding | tag |
|---|---|
| height-split identity J = Σ ω_c I^W(αD_c); Σ W = 3^(k−h) 6^(h−1) | PROVED |
| ρ_k ≤ 2^(k−h) κ_k (rigorous), but its value is ≥ 1 for k ≤ 12 | COMPUTER-ASSISTED (no-go for this route) |
| the square-sum version grows like √2^h | PROVED |
| κ_k ≈ ρ_k (the low half carries the sum) | MEASURED |
| ρ_k ≤ Cθ^k | OPEN |
| λ(j, s) for j ≤ 7; ratio → 0.5105 | COMPUTER-ASSISTED |
| floor along j = εk decays at √288·0.2553^ε, so it no longer blocks | PROVED (from 406's floor theorem + these λ) |
| Λ(¼, ⅓, ½) ≈ 15.5 / 15.0 / 14.1 (low), all < 16.757 | MEASURED (one α family; worst-case spot check k ≤ 7) |
| a growing-bundle pairing theorem | OPEN (needs an off-diagonal bound growing slower than the floor shrinks) |

## What I'd weld next

1. **Bound κ_k directly.** It's a weighted inverse sum whose weight is a product of h − 1 cosines of α w⁻¹. One option is to treat the weight as a short frequency expansion *in w⁻¹* and the phase as a function of w⁻¹ too, which gives a two-dimensional sum over the same variable. The sizes say κ_k decays like 0.81^k, which is enough on its own, so the expansion of the high half has to go.
2. **Off-diagonal along growing j.** Tr K_g²/D ≈ 1.9^j (406). A proof that it's at most (2 − δ)^j, together with the 0.2553^j floor, would make some Λ(ε) < √288 a theorem.
3. **Worst-case α along growing paths.** The k ≤ 7 sweeps agree with α = 90760 to about 4%. A k = 8 sweep at j = 2, 3 (about 2·10⁶ units) would test that at the first size where the fixed-α data stepped down.
