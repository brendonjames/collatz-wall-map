# Build 460: the log-oracle constant is 0.2189 × the next partial quotient, and log₂3 hands us a 59,599. So C₀ > 13,044, on the positive-cycle side

**Folder:** `logoracle460/`. **Read-only deps:** `wordrad440/` (the floor Q ≥ Q_free, the 12.34 record), `twinclash424/` (5,756 convergents, the 8,228), `cyclequal396/`, `harness294/`, `reposync411/`.

**Scripts:**
- `scripts/cf460.py`: the certified continued fraction of log₂3 from D digits, plus Q_free on every convergent and every intermediate fraction.
- `scripts/report460.py`: writes P0, E1 and E2.
- `scripts/verify460.py`

**Raw:** `E1_cf26000.json` (25,384 certified quotients, every convergent record), `P0.txt`, `E1.txt`, `E2.txt`, `verify.txt` (9/9), `harness.txt`, `namescan.txt`.

## Short version

- **The convergent formula (PROVED).** On the coprime {2, 3} triple min(2^p, 3^q) + B = max(2^p, 3^q), with p/q = p_k/q_k:

  > Q_free = C/(6B·ln 6B) ≥ **(a_(k+1) + q_(k−1)/q_k) / (6 ln 2 ln 3) · (1 − 2.9/q_k)**, and it is asymptotically equal to that.

  The constant is 1/(6 ln2 ln3) = **0.2188663**. (The 0.21926 in the brief was a slightly high empirical fit. Against the exact formula the measured ratio agrees to 5·10⁻⁴ on 25,374 convergents.)
- **The parity filter (PROVED).**
  - Convergent k sits on the **2^L > 3^U side (the positive-cycle side) exactly when k is odd**, so its spike is the even-index quotient a_(k+1) = a_(2m).
  - Even k spike the 3^U > 2^L side.
  - Intermediate fractions between convergents always have U·g ≥ (a−1)/(a+2), so they stay small: **max 0.4349 over every intermediate fraction up to q ≈ 10¹³⁰⁰⁰** on both sides.
- **26,000 digits → 25,384 certified partial quotients (COMPUTER-ASSISTED).** The biggest is **a₂₁₁₅₀ = 59,599**, and it is an *even* index, so it spikes the positive-cycle side:

  > **C₀ ≥ Q_free = 13,044.40** at the convergent with q ≈ 10^10853.9, with **2^p > 3^q**.

  That beats 440's 12.34 on that side by a factor of 1,057, and the brief's 1,804 by 7×.
  - Second place goes to the other side: a₁₈₂₈₇ = 24,477, giving 5,357.4 on 3^U > 2^L.
  - **Honest correction.** The 8,228 alone gives **1,800.92, not 1,804**. The "> 1,804" claim only goes through thanks to the 59,599.
- **The metric law fits (MEASURED).** The tail fractions P(a ≥ x) match log₂(1 + 1/x) within 1–4% for x ≤ 100. The 59,599 record has a 46% chance under the law, so log₂3 looks like a perfectly ordinary number.
  - **κ = 1** therefore inherits every future record: C₀ is unbounded if the law keeps holding (HEURISTIC). Each record is a PROVED floor.
  - **κ = 1 + ε** dies: the extra factor is 2^(−ε·p), and p is about 10^10854.

---

## P0: the by-hand theorem

**Setup.** Let θ = log₂3 = [a₀; a₁, a₂, …], with convergents p_k/q_k and complete quotients α_(k+1) = [a_(k+1); a_(k+2), …]. From θ = (α_(k+1)p_k + p_(k−1))/(α_(k+1)q_k + q_(k−1)) and p_(k−1)q_k − p_k q_(k−1) = (−1)^k:

> q_kθ − p_k = (−1)^k / (α_(k+1)q_k + q_(k−1)), so g := |p_k − q_kθ| = 1/(q_k(α_(k+1) + q_(k−1)/q_k)).

g is the gap in bits: max(2^p, 3^q) / min(2^p, 3^q) = 2^g.

**The floor (440, PROVED).** Q = C/(rad·ln rad) ≥ Q_free = C/(6B ln 6B), with C/B = 1/(1 − 2^(−g)).

**Weld.** Use 1 − 2^(−g) ≤ g ln 2, and C ≤ 2^(p+g) on either side, which gives ln 6B ≤ ln 6 + (p+g) ln 2. Then use p ≤ qθ + g, g ≤ 1, and θ ln2 = ln3:

> Q_free ≥ 1/(6 g ln2 · (ln6 + (p+g) ln2)) ≥ q(α + q_(k−1)/q_k) / (6 ln2 · ln2 · (θq + 2 + log₂6)) = **(α_(k+1) + q_(k−1)/q_k)/(6 ln2 ln3) · 1/(1 + 2.9/q_k)**.

Note that α_(k+1) ≥ a_(k+1). The reverse inequality holds up to 1 + O(g + (log q)/q), so the formula is asymptotically exact.

- Checked: **0 violations** of the explicit floor on every certified convergent with q_k > 10.
- Prediction vs exact Q_free: max relative difference 5.4·10⁻⁴ for q > 1000 (the O(1/q) and log terms).

**Parity (PROVED).** p_k/q_k > θ ⟺ k odd (the convergents alternate, starting from p₀/q₀ = 1/1 < θ). And p > qθ ⟺ 2^p > 3^q. So the positive-cycle side 2^L > 3^U is fed by **odd k**, and its spike is a_(k+1) with k+1 **even**.
- Checked by the sign of p − qθ at 26,000 digits on all 25,383 convergents.
- Checked exactly (big integers, 2^p vs 3^q) for the 10 convergents with q ≤ 20,000.

**Intermediate fractions (PROVED bound + COMPUTER-ASSISTED max).**
- The fractions (p_(k−1) + r p_k)/(q_(k−1) + r q_k), 1 ≤ r < a = a_(k+1), lie on the side of convergent k−1. Their gap is g_r = (a−r)δ_k + δ_(k+1), where δ_j = |q_jθ − p_j|.
- So U·g_r ≥ r q_k (a−r) δ_k = r(a−r)/(α_(k+1) + q_(k−1)/q_k) ≥ (a−1)/(a+2) ≥ ¼, which gives Q_free ≤ 0.875·(1 + o(1)) on every intermediate.
- Measured on every intermediate of every certified convergent, the worst is **0.4349** (a = 2, r = 1, U·g = 0.503). This is the brief's "≤ 0.45": the mediants on the 2^L > 3^U side stay bounded, and **only the convergents themselves can climb**.

## E1: the harvest (`raw/E1.txt`)

**Certification.**
- θ was computed with mpmath at 26,040 digits and again at 26,540. Both give the same X = ⌊θ·10^26000⌋.
- The CFs of X/10^D and (X+1)/10^D agree for 25,385 quotients. I keep all but the last one: **25,384 certified quotients**.
- An independent 9,000-digit run reproduces the first 8,746 exactly.
- Lethal control: θ + 10⁻⁵⁰⁰⁰ departs from the certified CF at index 4,797, so the certification is doing real work.

**The biggest partial quotients:**

| index | a | side of the spike | q of that convergent | Q_free |
|---|---|---|---|---|
| **21,150** | **59,599** | **2^L > 3^U** | 10^10853.9 | **13,044.40** |
| 18,287 | 24,477 | 3^U > 2^L | 10^9387.2 | 5,357.44 |
| 4,312 | 8,228 | 2^L > 3^U | 10^2234.2 | 1,800.92 |
| 11,589 | 7,379 | 3^U > 2^L | 10^5951.8 | 1,615.11 |
| 2,764 | 4,878 | 2^L > 3^U | 10^1407.1 | 1,067.94 |
| 15,121 | 4,305 | 3^U > 2^L | 10^7779.7 | 942.49 |
| 10,520 | 3,834 | 2^L > 3^U | 10^5412.7 | 839.40 |

**The record ladder on the positive-cycle side (2^L > 3^U)**, in order of appearance:

> 0.372 → 0.753 → **12.344** (a₁₄ = 55, 440's record) → 21.98 → 211.1 → 533.3 → 724.4 → 1,067.9 → 1,800.9 (the 8,228) → **13,044.4** (the 59,599).

> **Theorem (PROVED, COMPUTER-ASSISTED certificate):** the κ = 1 factoring-free log-radical oracle C ≤ C₀·rad·ln rad on coprime {2, 3} triples needs **C₀ > 13,044**, already on the positive-cycle side 2^L > 3^U. On the other side, C₀ > 5,357.

The record was re-derived at 30,000 digits in `verify460.py`: g > 0, α = 59,599.29, Q_free = 13,044.4003.

## E2: the metric law, and why κ = 1 is doomed while κ > 1 is safe (`raw/E2.txt`)

| x | 2 | 3 | 5 | 10 | 20 | 50 | 100 | 1,000 | 10,000 |
|---|---|---|---|---|---|---|---|---|---|
| empirical P(a ≥ x) / log₂(1 + 1/x) | 0.997 | 0.993 | 0.986 | 0.986 | 0.973 | 0.965 | 0.961 | 1.09 | 0.55 (2 seen, 3.7 expected) |

- **The max (MEASURED).** Under the law, the max of 25,383 quotients exceeds 59,599 with probability 0.46. Its median is about N/(ln 2)² ≈ 52,800. There is nothing special about log₂3 here.
- **κ = 1 (HEURISTIC).** Q_free ≈ 0.2189·a_(k+1) for each convergent, and the law makes max a_n grow like n/ln 2 with no ceiling. So **no constant C₀ works for κ = 1**. Every new record pushes it up, and the next one past 59,599 is expected within a few tens of thousands more quotients.
- **κ = 1 + ε (HEURISTIC, with exact numbers).** C/(6B)^(1+ε) = Q-scale × (6B)^(−ε) ≤ (0.22 a_(k+1))·2^(−εp). At the 59,599 record that factor is 2^(−ε·10^10854). For the oracle to fail along convergents you'd need a_(k+1) ≳ 2^(εq_k). The law gives that probability as Σ_k 2^(−εq_k)/ln 2 < ∞, so only finitely many failures, and none among the 25,384 certified quotients. κ = 2 is the same story, squared.

So 440's "nothing caps it" is now quantitative. The κ = 1 constant is **exactly 0.2189 × (next partial quotient)** along the positive-cycle convergents, and log₂3's partial quotients behave like a random continued fraction.

## Claim ledger

| claim | tag |
|---|---|
| Q_free ≥ (a_(k+1) + q_(k−1)/q_k)(1 − 2.9/q_k)/(6 ln2 ln3), asymptotically equal | PROVED (+ 0 violations on 25,383 convergents) |
| odd k ⟺ 2^p > 3^q (spike from the even-index a) | PROVED (+ checked) |
| intermediates: U·g ≥ (a−1)/(a+2); measured max Q_free 0.4349 | PROVED / COMPUTER-ASSISTED |
| 25,384 certified partial quotients; max 59,599 at index 21,150 | COMPUTER-ASSISTED |
| **C₀ > 13,044 on 2^L > 3^U** (> 5,357 on the other side) | **PROVED** (computer-assisted certificate) |
| the 8,228 alone gives 1,800.92 (the brief's 1,804 was a fit artefact) | COMPUTER-ASSISTED |
| partial quotients follow log₂(1 + 1/x) | MEASURED |
| κ = 1 constant unbounded; κ = 1 + ε fine | HEURISTIC |

## Gates

| gate | result |
|---|---|
| `verify460.py` | 9/9 PASS |
| `harness294 --selftest` | SELFTEST PASSED |
| namescan | `raw/namescan.txt` |
| writes outside `logoracle460/` | none (scratch in `/tmp/v460`) |
