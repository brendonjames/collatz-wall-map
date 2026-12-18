# Build 530: what the eighth moment is made of, and the diagonal reduced to one number

**Folder:** `eighthmoment530/` · **Read-only deps:** `highcoset489/`, `kappasum459/`, `growbundle427/`, `groupgram406/`, `reposync411/`, `harness294/` · **Verify:** `python3 -I -B eighthmoment530/scripts/verify530.py` → `raw/verify.txt`

## Two jobs from 489's leftover pile

489 left two loose ends:

1. **E2 there (never run):** the diagonal side FL of 459's split. The target is FL/√2^(k−1) ≤ C₁φ^j, through t-averaging.
2. **The eighth-moment route:** mean |J|⁸ falls at 0.771 per k, under the 0.872 threshold. What is that eighth moment actually made of?

Both got done. Each one collapsed to a cleaner object than I expected going in.

## Headline 1: the diagonal is exactly κ·2^(−j)/12

### The identity (PROVED)

The diagonal at grouping j is D = Σ_t |G_t|⁴·Q_t², where Q_t = Σ_g |S_g(t)|² is the "group energy" at row t. The first factor looks α-dependent and nasty. It isn't:

$$\sum_t |G_t|^4 = 3^{k-1}\,6^{k-1} \quad\text{exactly, for every } \alpha \text{ and } A_0.$$

**Why.** As t runs over 3^(k−1) rows, u = α·a_t mod 3^k runs over one whole class of units mod 3^k, either u ≡ 1 or u ≡ 2 mod 3, each value once. Expand each factor as |1 + e(x)|⁴ = 6 + 4e(x) + 4e(−x) + e(2x) + e(−2x). The product over s = 2..k becomes a sum of terms e(u·m/3^k), where m = Σ_s ε_s 3^(k−s) and each ε_s ∈ {−2, …, 2}.

Summing over the class u = c + 3v (v < 3^(k−1)) kills every term with 3^(k−1) ∤ m. Now |m| ≤ 3^(k−1) − 1, so only m = 0 survives. And m = 0 forces every ε_s = 0: the lowest non-zero ε would be a non-zero digit in {±1, ±2}, which isn't divisible by 3. So the class sum is 3^(k−1)·6^(k−1).

This is 489's diagonal identity, restricted to a unit class. It holds there because the class is a full set of residues for the factor 3 ⋅ (everything above it). (PROVED; verify also brute-forces k = 3..6.)

### Consequence (PROVED)

Per A0, exactly:

$$\frac{FL}{\sqrt{2^{k-1}}} = \frac{\kappa_j}{12}\,2^{-j},\qquad \kappa_j^2 = \frac{\sum_t |G_t|^4 (Q_t/2^{k-1})^2}{\sum_t |G_t|^4}.$$

All the α-dependence lives in **κ_j, the |G|⁴-weighted RMS of the normalised group energy**. If the phases inside each group of 2^j terms were random, each |S_g|²/2^j would be about 1, and κ_j ≈ 1. So the trivial part of FL already decays like 2^(−j), which means φ = ½ for free. **459's measured φ ≈ 0.62 is entirely the excess growth of κ_j**: κ_j ~ (2φ)^j ≈ 1.24^j.

That's the "energy" picture made literal. κ_j measures how much the 2^j phases inside a group lock together instead of spreading out.

### The t-averaged bound and what it delivers

Averaging over the groups, (mean of x)² ≤ mean of x² gives κ_j² ≤ M4_j, the |G|⁴-weighted mean over rows and groups of |S_g|⁴/4^j. That turns the diagonal into a pure **fourth-moment count inside each group**. Its multiset-diagonal part (b₁, b₂) = (b₃, b₄) contributes exactly 2 − 2^(−j). Everything above 2 is genuine additive coincidence among the 2^j phases.

`scripts/p0_530.py` is 459's engine, regressed bit for bit on 459's FLn (relative error < 10⁻¹⁵). It now outputs κ_j, M4_j and the unweighted RMS per (α, A0, grouping, j). `raw/E1_diag_k*.jsonl` and `raw/E1_fit.txt` cover these α:

- k = 5: **all 6561 units** α < N/2, so the true max;
- k = 6..11: 459's α lists plus 50 random each (22 at k = 11 inside the cap);
- k = 12: 3 α. Each α takes about 5 min, and the cap stopped it.

Max over α, selected rows (FLn / κ / M4):

| k | low j=1 | low j=3 | low j=6 | top j=1 | top j=3 | top j=6 |
|---|---|---|---|---|---|---|
| 5 (full) | .0977 / 1.25 / 2.07 | .0472 / **2.49** / 8.10 | — | .1055 / 1.29 / 2.02 | .0581 / **2.84** / 10.6 | — |
| 8 | .0951 / 1.21 / 1.93 | .0338 / 1.65 / 6.69 | .0135 / 5.53 / 40.8 | .0973 / 1.17 / 1.79 | .0287 / 1.60 / 5.01 | .0108 / 4.79 / 34.5 |
| 10 | .0942 / 1.19 / 1.87 | .0328 / 1.69 / 6.66 | .0088 / 3.73 / 34.5 | .0846 / 1.05 / 1.59 | .0225 / 1.23 / 2.66 | .0052 / 2.80 / 11.3 |
| 12 (3 α) | .0935 / 1.13 / 1.71 | .0254 / 1.49 / 5.21 | .0037 / 1.78 / 16.6 | .0834 / 1.00 / 1.50 | .0212 / 1.07 / 2.05 | .0030 / 1.35 / 3.28 |

Fitted per-j rates (least squares over j = 1..min(6, k−2)):

| k | φ from FLn (low/top) | φ from κ | φ the M4 bound delivers (√ρ/2) |
|---|---|---|---|
| 5 (full sweep) | 0.695 / **0.742** | 0.705 / 0.742 | 0.703 / **0.757** |
| 7 | 0.709 / **0.753** | 0.702 / 0.754 | 0.693 / 0.728 |
| 9 | 0.647 / 0.675 | 0.671 / 0.668 | 0.685 / 0.672 |
| 11 | 0.590 / 0.546 | 0.617 / 0.559 | 0.672 / 0.563 |

(MEASURED.) Three readings:

1. **The squaring step (mean² ≤ mean of squares) costs almost nothing in rate.** φ_M4 tracks φ_κ within a few percent everywhere. So the t-averaged fourth-moment count is the right object to attack: a bound M4_j ≤ C·ρ^j gives φ = √ρ/2.
2. **The full sweep at k = 5 is worse than 459's samples suggested.** The true max puts φ at 0.74–0.76 on the top grouping, against 0.60–0.62 from the samples. Small k has only j ≤ 3, so the fit is short and noisy. Still, the honest number for the worst α is higher than 459's.
3. **459's condition φ²β < 1, with β ≈ 1.86, needs φ < 0.733.** The full-sweep k = 5 top row (φ_κ 0.742, φ_M4 0.757) sits **just above** that line, and the sampled k ≥ 8 rows sit comfortably below it. Whether the condition holds for the worst α at large k is now a sharp MEASURED question. It needs full sweeps at k = 6, 7 (about 10⁵ to 10⁶ units, minutes to an hour with this engine). (OPEN)

**The t-averaged bound toward max_α FL ≤ C₁φ^j is therefore: PROVED as an identity down to κ_j. The κ_j ≤ C(2φ)^j step is OPEN, with φ measured at 0.55–0.76.** The cleanest next lemma is a count: bound the weighted fourth moment of 2^j-term digit-phase sums by C·ρ^j with ρ < 2.15.

## Headline 2: the eighth moment is spikes, not the diagonal

### The split

Expand |J|^(2p) into pairs of p-tuples from S. Call a term **pair-locked** when the second tuple is a rearrangement of the first. Then every phase cancels and the term is ∏|F(αy_i)|² ≥ 0. For each α, the total of those terms is

$$D_p(\alpha) = (p!)^2\,[z^p]\,\exp\Big(\sum_m c_m P_m(\alpha) z^m\Big),\quad P_m(\alpha) = \sum_{y\in S} |F(\alpha y)|^{2m},$$

where c_m are the coefficients of log Σ w^m/(m!)²: c = 1, −¼, 1/9, −11/192. That's the bookkeeping for "how many ways can a multiset be rearranged", squared. Each P_m is one multiplicative correlation, so one FFT each.

`scripts/e2_530.py` does k = 3..14, all α, exactly. `raw/E2_moments.txt` has the results. verify brute-forces the tuple sum at k = 3 for p = 2, 3. Pair-locked share of mean |J|^(2p) (A0 = 1; A0 = 2 is identical):

| k | p = 1 | p = 2 | p = 3 | p = 4 |
|---|---|---|---|---|
| 3 | 1.367 | 2.208 | 3.882 | 7.168 |
| 6 | 1.320 | 1.681 | 2.112 | 2.691 |
| 8 | 1.277 | 1.385 | 1.342 | 1.252 |
| 9 | 1.258 | 1.187 | 0.851 | **0.537** |
| 11 | 1.226 | 0.920 | 0.423 | 0.155 |
| 14 | 1.185 | 0.693 | 0.176 | **0.031** |

Rates per k, from k = 10 to 14:

| p | L_(2p) | pair-locked part | the rest | threshold 3^(−1/2p) |
|---|---|---|---|---|
| 1 | 0.711 | **0.70711 = 2^(−½) exactly** | | 0.577 |
| 2 | 0.730 | 0.708 | 0.773 | 0.760 |
| 4 | 0.771 | 0.709 | **0.784** | 0.872 |

### What that says

- **At small k the rest is negative.** The phases cancel, and the true moment is *below* the pair-locked mass (share > 1).
- **At k = 9 the sign flips.** From then on the rest is positive and growing. At k = 14 it is **97%** of the eighth moment.
- **The pair-locked part falls at 2^(−½) per k for every p.** That's the diagonal identity again: 0.709 is far under the 0.872 threshold. If the eighth moment were "mostly diagonal", the moment route would already be a proof.
- **The 0.771 is set by the off-diagonal part, which falls at about 0.78.** So "0.771 < 0.872" is a statement about genuine coincidences among 8-tuples, not about the diagonal. (MEASURED)

### And the off-diagonal is concentrated

| k | share of mean |J|⁸ from the top 16 α | top 0.1% | top 1% | max / RMS |
|---|---|---|---|---|---|
| 10 | 0.086 | 0.300 | 0.800 | 4.13 |
| 12 | 0.053 | 0.579 | 0.939 | 5.95 |
| 14 | 0.024 | **0.799** | **0.981** | 8.53 |

At k = 14, **0.1% of the units carry 80% of the eighth moment**. The eighth moment has stopped being an average and become a spike detector. It counts the α where J is large, which is a few thousand α out of 9.5 million.

The spikes are where the off-diagonal 8-tuples line up. So a proof of mean |J|⁸ ≤ C(0.87)^(8k)·6^(8(k−1)) is really a proof that **the spike set is small and the spikes aren't too tall**. That's a structural statement about where J concentrates, not a generic cancellation estimate. (HEURISTIC reading of MEASURED numbers)

In your terms, the moment route was supposed to be "smooth energy spread over all α". It turned out to be "energy pooled in a few hot spots". The next build should catch the hot spots and ask what they share. My guess is multiplicative structure: α near a short coset of 2 or 3, the same way 489's argmax sat on a structured α. (HEURISTIC plan)

## Claims

| Claim | Tag |
|---|---|
| Σ_t |G_t|⁴ = 3^(k−1)6^(k−1) for every α, A0 | PROVED (and checked on every record) |
| FL/√2^(k−1) = κ_j 2^(−j)/12 per A0 | PROVED (identity); checked to 10⁻⁹ |
| p0_530 reproduces 459's FLn | COMPUTER-ASSISTED |
| κ_j² ≤ M4_j (t-averaged fourth moment) | PROVED (mean² ≤ mean of squares) |
| φ from κ and from M4 at k = 5..12 (table) | MEASURED (k = 5 true max, others sampled) |
| Worst-α φ at k = 5 is 0.74–0.76, above 459's condition line 0.733 | MEASURED |
| max_α FL ≤ C₁φ^j with φ²β < 1 | OPEN |
| Pair-locked formula D_p via power sums | PROVED (identity); brute-forced at k = 3 |
| Pair-locked part falls at 2^(−½) per k (exactly for p = 1) | PROVED (p = 1) / MEASURED (p ≥ 2) |
| The eighth moment is 97% off-diagonal at k = 14, and 80% of it sits on 0.1% of α | MEASURED |
| 0.771 is the off-diagonal rate (≈ 0.78), not the diagonal (0.709) | MEASURED |
| Eighth-moment bound ⇒ ρ_k → 0 | OPEN (now known to be a spike-set statement) |

## Files

- `scripts/p0_530.py` (t-resolved diagonal), `scripts/e1fit530.py` (fits), `scripts/e2_530.py` (moment split), `scripts/verify530.py`
- `raw/E1_alpha_lists.json`, `raw/E1_diag_k5..k12.jsonl`, `raw/E1_fit.{txt,json}`, `raw/E2_moments.{txt,json}`
