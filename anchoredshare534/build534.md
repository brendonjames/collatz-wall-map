# Build 534: every birth has an anchored twin, the closed ratio comes down to one share, and 5/9 runs on a 3-state machine

**Folder:** `anchoredshare534/` · **Read-only deps:** `openpiece494/`, `resabovehalf_465/`, `widthphase439/`, `reposync411/`, `harness294/` · **Verify:** `python3 -I -B anchoredshare534/scripts/verify534.py` → `raw/verify.txt`

## Where 494 left it

On 5/4 and 9/8 every open word has one live interval. Closed and open differ only by **births**: a left end landing exactly on a half-integer d′ + ½, where the closed window keeps an isolated point and the open one drops it. 494 proved S_closed/S_open ≤ 1 + 2n/q, which grows only linearly. Making the ratio bounded needed "uniform growth" from every word, including words whose one interval is tiny and unanchored.

## P0: twin-letter anchoring (PROVED)

Your move: at a birth, swap the letter.

A word's live interval [a, b) gives a birth under letter e when (pa − e)/q = d′ + ½. Now use e′ = e + q/2 (mod q) instead. The image moves by exactly ±½ (since (q/2)/q = ½). So its left end lands on an **integer**, and the new live set is the anchored piece

  [d″, d″ + min((p/q)(b − a), ½)).

That's one line of algebra. `anchor534.py` checks it on **every birth**: 118,404 births on 5/4 to n = 13 and 231,002 on 9/8 to n = 9, with 0 failures. (PROVED + COMPUTER-ASSISTED check)

The twin map (word, e) ↦ (word, e′) is one-to-one, since e is recovered from e′. So **every birth at step t has its own private anchored open word at step t.**

## E1: does anchoring give uniform growth?

### What an anchored piece is worth

From [0, δ), the letter 0 keeps the piece anchored and stretches it by p/q per step, so after r(δ) = ⌈log(ℓ/δ)/log(p/q)⌉ steps it contains a reference piece [0, ℓ). From there 494's renewal certificate takes over (λ* = 2.0656 on 5/4, 4.00616 on 9/8, both > q/2). So

  A(δ, m) ≥ c·λ*^(m − r(δ)),

where A(δ, m) counts the surviving continuations of length m from [0, δ). (PROVED: monotonicity, relabelling and the renewal, all from 494)

Measured counts A(2^−j, 10) on 5/4: 31520, 16178, 8407, 4628, 2726, 1838, 1449, 1209 for j = 1..8. At large m they are **close to proportional to the width δ**. So a piece is worth roughly its length, as the "live length" picture predicts. Every A is ≥ (q/2)^m, the point bound.

### The reduction (PROVED)

Fix t. The twin words of the births at t are distinct, so S_open(n) ≥ Σ_{births i at t} A(δ_i, n − t). Feeding that into 494's estimate S_closed − S_open ≤ Σ_t B_t·(q/2)^(n−t) gives:

> **If, for some width ℓ₀ > 0 and share s₀ > 0, at least a fraction s₀ of the births at every step t have twin width ≥ ℓ₀, then S_closed/S_open ≤ 1 + C(ℓ₀, s₀) for all n on 5/4 and 9/8.**

The sum becomes geometric in (q/2)/λ* < 1. So c_closed/c_open < ∞ now rests on a **single share**, the fraction of births whose anchored twin is not tiny. That's narrower than 494's "uniform growth from every word". (PROVED reduction; the share condition is CONDITIONAL)

### What the share does (`raw/P0_anchor_*.txt`)

| step t | 5/4: births | share ≥ 1/16 | geo-mean width | excess X(t) | 9/8: births | share ≥ 1/16 | excess X(t) |
|---|---|---|---|---|---|---|---|
| 4 | 18 | 0.889 | 0.190 | 0.525 | 95 | 0.895 | 0.229 |
| 6 | 118 | 0.873 | 0.159 | 0.591 | 1,989 | 0.782 | 0.251 |
| 8 | 726 | 0.836 | 0.140 | 0.621 | 39,774 | 0.714 | 0.261 |
| 9 | 1,823 | 0.827 | 0.135 | 0.631 | 179,829 | **0.684** | 0.265 |
| 11 | 11,366 | 0.817 | 0.130 | 0.645 | | | |
| 13 | 71,045 | **0.807** | 0.125 | **0.653** | | | |

Here X(t) = Σ B_s(q/2)^(t−s)/S_open(t) is the exact upper bound on (S_closed − S_open)/S_open.

- **On 5/4 the share is flattening.** It drops by about 0.01 per step and by less each time. The excess X(t) has increments 0.012, 0.010, 0.008, 0.006, 0.004, which shrink about ×0.8 per step. That's consistent with X → about 0.67, so a closed-to-open ratio of about 1.67, matching 465's 1.643 at n = 14. (MEASURED)
- **On 9/8 the share falls faster** (0.89 → 0.68 in five steps), but the excess increments still shrink, by ×0.8 per step. (MEASURED)
- The **minimum** twin width collapses fast (7·10⁻⁶ on 5/4 at t = 10). So "every birth is anchored widely" is false, which is why the condition has to be a share, not a floor.

**Verdict:** c_closed/c_open < ∞ on 5/4 and 9/8 is **still CONDITIONAL**, now on "a positive share of births have twin width ≥ ℓ₀". On 5/4 the data says that share sits near 0.8 and is flattening. On 9/8 it's falling but has a long way to go. The step from CONDITIONAL to PROVED needs a lower bound on that share. The natural attack is the same relabelling trick, one level down: a birth's interval width is the width of its parent's interval times p/q, so the share is a statement about how widths are spread in the one-piece tube.

## E2: the 3-piece machine for w = 5/9 on 3/2 (`raw/E2_piece3_w5_9.txt`)

`piece3_534.py` enumerates the open tube at w = 5/9 to n = 26. For every word it records how many pieces it has and how many pieces each surviving child has. That gives a 3×3 transfer matrix by piece count (rows: parent with 1, 2, 3 pieces; columns: child with 1, 2, 3 pieces):

|  | → 1 | → 2 | → 3 |
|---|---|---|---|
| 1 piece | 1.27294 | 0.25815 | **0** |
| 2 pieces | 1.15340 | 0.49818 | 0.34841 |
| 3 pieces | **0** | **2** | **0** |

- **Stable to 1.2·10⁻³** over t = 16..25.
- **Top eigenvalue 1.66852**, against the measured growth 1.66853.
- **Stationary mix 0.7069 / 0.2424 / 0.0506**, which is 494's 70.7 / 24.2 / 5.1, with 1.3437 pieces per word.

(COMPUTER-ASSISTED, the measured matrix reproduces it)

**Three entries are exact structure, not statistics.** A 1-piece word never has a 3-piece child: one interval stretched by 3/2 crosses at most one gap. A 3-piece word always has exactly two children, and both have 2 pieces. That row is (0, 2, 0) at every depth.

The other entries are averages that settle. They depend on the hidden widths inside each state, which is why this is a mean-field 3-state model and not an exact chain. Making it exact would mean refining each state by the piece widths, and that's the next build's job.

The lethal control: a uniform ⅓-⅓-⅓ mix is not a fixed point of the matrix.

## Claims

| Claim | Tag |
|---|---|
| Twin letter e + q/2 anchors every birth's image at an integer | PROVED (checked on 349,406 births) |
| Twin map is one-to-one; S_open(n) ≥ Σ_births A(δ_i, n − t) | PROVED |
| A(δ, m) ≥ c·λ*^(m − r(δ)) via the anchored stretch and 494's renewal | PROVED |
| A positive share of births with twin width ≥ ℓ₀ ⇒ S_closed/S_open bounded | PROVED reduction |
| That share stays positive on 5/4 and 9/8 | CONDITIONAL (MEASURED 0.81 at n = 13 on 5/4, 0.68 at n = 9 on 9/8) |
| c_closed/c_open < ∞ on 5/4, 9/8 | CONDITIONAL (narrowed) |
| Excess increments shrink about ×0.8 per step; limit ratio about 1.67 on 5/4 | MEASURED |
| 3-state model reproduces growth 1.6685 and mix 70.7/24.2/5.1 | COMPUTER-ASSISTED (measured matrix) |
| Rows/entries (1→3) = 0 and (3→·) = (0, 2, 0) | PROVED structure (and exact in the enumeration) |

## Files

- `scripts/anchor534.py`, `scripts/piece3_534.py`, `scripts/verify534.py`
- `raw/P0_anchor_5_4.{txt,json}`, `raw/P0_anchor_9_8.{txt,json}`, `raw/E2_piece3_w5_9.{txt,json}`
