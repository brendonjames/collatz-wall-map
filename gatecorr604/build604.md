# Build 604: aligned windows vs sliding windows, and the ghost pair (Lock 5a)

**Short version.** I welded 572's exponential-phase expansion to 573's exact 2-adic spacing and got three exact statements and one honest measurement.

- **The aligned-window identity (PROVED).** Cut Z/8^t into the 8^(t−m) aligned blocks of length 8^m. The sum of the squared survivor counts over the blocks equals (number of blocks) × (the sliding-window second moment), plus an explicit sum over pairs of *different* frequencies that agree mod 8^(t−m). Those off-diagonal "aliased" terms are the whole difference between aligned and sliding windows.
- **The valuation weld (PROVED).** Two corners that share r ≥ m leading switches differ by 8^r times an odd number (573), so they're at least 8^m apart. They never land in one aligned block, and they get zero weight in the sliding kernel too. In frequency language: two aliased frequencies see identical factors for every switch j ≥ m. **So the off-diagonal terms only read the first m switches.**
- **The ghost-pair law (PROVED, and sharp on the data).** The two ghosts W = −1 and W = 0 (the negative fixed points y = −9 and y = −5) sit next to each other on the circle, one at the end of the last block and one at the start of the first. If every other pair of corners is at least 8^m apart, they're the only pair either kernel sees, and the difference is exactly **−2(1 − 8^(−m))**. That's **all** the aligned-vs-sliding difference at every scale 8^m up to the second-smallest gap g2(t). For t = 3..14, the law holds at every m with 8^m ≤ g2(t), and it breaks at exactly the next m, every time.
- **Above that scale, the off-diagonal terms have no fixed sign (COMPUTER-ASSISTED, exact).** Aligned Var/mean is sometimes below the sliding value and sometimes above it: 1.48 vs 1.20 at (t, m) = (13, 10), but 0.650 vs 0.732 at (14, 12). B52 behaves the same way and reaches 7.7. So "aligned windows are sub-random" is not a theorem. Below g2 the only effect is the ghost pair, and above it the effect has no settled sign.

No 6/7 claim. Lock 5a is still OPEN. Verifier: see `raw/verify.txt` (0 FAIL).

Folder: `gatecorr604/`. Read-only deps: `roundedgate572/` (the phase-sum identity, the B52 cube rule), `pairblock573/` (the valuation law, the ghost-pair gap), `realblock564/`, `reposync411/`, `harness294/`, `milestone600/`. Nothing outside this folder was written. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`; no C was needed. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/p604.py` | Everything: exact pair tables split by 2-adic valuation (numpy int64, exact integer sums), the frequency-form check, the aligned/sliding tables for B₃,₂ (t ≤ 14), B52 (t ≤ 9) and TWIN98, and the ghost-pair law. Writes `raw/A.txt`, `raw/B.txt`, `raw/A.json`. |
| `scripts/verify604.py` | Fresh-code verifier: builds the corners by running the tests, plain Python pair loops for t ≤ 8, planted faults. |

---

## A1. The identity (PROVED)

Write q = 8^t, C_t for the 2^t corners (W mod q that pass t tests), N = 8^m with m < t, J = q/N blocks, and N_k for the number of corners in block k = [kN, (k + 1)N). With Ĉ(h) = Σ_(a∈C_t) e(−ha/q) and S_N(h) = Σ_(u<N) e(hu/q):

  **Σ_k N_k² = J·E_X[N(X)²] + (J/q²)·Σ_(h ≠ h′, h ≡ h′ mod J) Ĉ(h)·conj Ĉ(h′)·S_N(h)·conj S_N(h′)**

Here E_X[N(X)²] is the second moment of a window of length N with a uniformly random start, which is 572's quantity. Proof: expand N_k by finite orthogonality, then sum over k. The sum over k of e((h − h′)k/J) is J when h ≡ h′ mod J and 0 otherwise. The diagonal h = h′ is J times 572's sliding second moment. The rest is the off-diagonal piece. In pair form, the same statement reads

  **Σ_k N_k² − J·E_X[N²] = Σ_(a ≠ b) ( [a, b in one block] − (1 − |a − b|_q / N)₊ ).**

I checked the frequency form in floating point at five small (t, m) (worst error 5.9·10⁻¹²). The pair form was checked exactly, with integers, everywhere.

## A2. The valuation weld (PROVED)

573 proved v₂(a − b) = 3r exactly when the switch words of a and b agree on r leading switches. If r ≥ m, then a ≡ b mod 8^m, so a and b sit at the same offset in two *different* blocks. They're also at circular distance at least 8^m, so the sliding kernel (1 − d/N)₊ gives them 0 as well. **Pairs sharing m or more leading switches are invisible to both kernels.** The exact tables confirm a contribution of exactly 0 from those pairs at every (t, m), on B₃,₂, B52 and TWIN98.

The frequency side says the same thing. If h′ = h + cJ, then (h′ − h)·g_j/q = c·g_j/8^m, and that's an integer for every j ≥ m because v₂(g_j) = 3j. So the factors (1 + e(−h·g_j/q)) for j ≥ m are identical at h and h′, and the aliased terms differ only in the first m factors of the product.

## B. The ghost-pair law (PROVED; exact check t = 3..14)

The ghosts W = q − 1 and W = 0 are both corners at every t, at distance 1. The aligned kernel never sees them together, since one is the last point of the last block and the other the first point of the first. The sliding kernel gives each ordered pair 1 − 1/N. So if every *other* pair of corners is at least N apart, then

  **Σ_k N_k² − J·E_X[N²] = −2(1 − 8^(−m)) exactly.**

The condition is 8^m ≤ g2(t), where g2 is 573's second gap. On the exact tables:

| t | g2(t) | law holds for m ≤ | first m where off ≠ the ghost value |
|---|---|---|---|
| 4 | 56 | 1 | 2 |
| 8 | 3,192 | 3 | 4 |
| 10 | 41,983 | 5 | 6 |
| 12 | 96,136 | 5 | 6 |
| 13 | 683,633 | 6 | 7 |
| 14 | 683,633 | 6 | 7 |

(All of t = 3..14 are in `raw/B.txt`.) The law always breaks at exactly the next m. So at every scale below the second gap, **aligned windows differ from sliding windows by the ghost pair and nothing else.** The two negative eternal orbits are what sets aligned windows apart at those scales.

## C. Above the second gap (COMPUTER-ASSISTED, exact)

Aligned Var/mean against sliding Var/mean on B₃,₂ (the full table is in `raw/A.txt`):

| t | m = 7 | m = 8 | m = 9 | m = 10 | m = 11 | m = 12 |
|---|---|---|---|---|---|---|
| 12 | 1.059 / 1.082 | 1.252 / 1.223 | 0.977 / 0.978 | 0.241 / 0.164 | 0.083 / 0.061 | |
| 13 | 1.002 / 1.005 | 1.017 / 1.009 | 0.901 / 0.906 | **1.480 / 1.199** | 0.343 / 0.299 | 0.050 / 0.012 |
| 14 | 1.000 / 1.003 | 0.995 / 0.997 | 0.889 / 0.910 | 1.177 / 1.092 | 0.737 / 0.733 | **0.650 / 0.732** |

Split by shared-switch count r, the off-diagonal piece at (t, m) = (14, 10) is +705.6 (r = 0), −337.4 (r = 1), −25.1 (r = 2), +457.1 (r = 3), +226.1, +232.1 and +144.2 (r = 4..6), for a total of +1,402.6 corner pairs. Neighbouring pieces have both signs. B52 shows the same mixed picture, with aligned Var/mean up to 7.66 (t = 6, m = 5). TWIN98, where every residue survives, has off = 0 and zero variance everywhere. That's what a machine-blind identity has to do.

## Where it broke

The hope was that the 2-adic spacing would force aligned windows to be systematically sub-random. It forces something exact but much smaller. Below the second gap, the only aligned-vs-sliding difference is the ghost pair, worth exactly −2(1 − 8^(−m)) pairs. Above it, the aliased phase terms come in with both signs, and the data shows both outcomes. The useful by-product is the frequency weld: aliased terms only read the first m switches. That's a finite, explicit object at each m, and it's the natural place to look for a bound.

## Honest tag table

| claim | status |
|---|---|
| aligned-window identity (frequency and pair forms) | PROVED (+ exact pair check, float check of the frequency form) |
| pairs sharing ≥ m switches are invisible to both kernels; aliased terms read only the first m switches | PROVED (+ exact check) |
| ghost-pair law: off = −2(1 − 8^(−m)) whenever 8^m ≤ g2(t) | PROVED (+ exact check t = 3..14) |
| the law breaks at exactly the next m for every t = 3..14 | COMPUTER-ASSISTED |
| aligned Var/mean vs sliding Var/mean, B₃,₂ t ≤ 14, B52 t ≤ 9 | COMPUTER-ASSISTED (exact) |
| aligned windows sub-random for every (t, m) | FALSE (13, 10): 1.48 vs 1.20 |
| audit along the K ≤ 84 record ladder | not done: the exact pair tables stop at t = 14 (16,384 corners) |
| Lock 5a | OPEN |
| 6/7 | not claimed |
