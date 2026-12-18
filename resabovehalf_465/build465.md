# Build 465: resabovehalf_465, the resonance law above w = 1/2 and the point automaton for 5/4 and 9/8

**Read-only deps:** `widthphase439/`, `closeddrip392/`, `reposync411/`, `harness294/`. The 439 class counter was *copied* into `scripts/tube465.py` rather than imported, so nothing in 439 got touched.

## The short version

1. **The whole resonance question above 1/2 collapses to one chain per width (PROVED that a touch happens exactly when the chain says so; COMPUTER-ASSISTED 146/146 on the sweep).** Write w = m/(2^a·3^b) or not:
   - **Generic w** (denominator not of the form 2^a·3^b): closed = open at every depth. **PROVED.**
   - **Mixed w** (a ≥ 1 and b ≥ 1, like 7/12 or 11/18): closed = open at every depth. **PROVED.**
   - **Pure-3 w = m/3^b** (5/9, 14/27, 16/27, 2/3, …) resonate through the **top edge**. Run the forced forward chain r → (3r + e)/2 mod 1, picking the one letter that keeps the denominator a pure power of 3. Resonant iff the chain reaches 1/3 or 2/3 without ever leaving (0, w].
   - **Dyadic w = m/2^a** (9/16, 19/32, 41/64, …) resonate through the **bottom edge**. Every dyadic fraction has exactly one dyadic pre-image x = (2y + j)/3 mod 1. Resonant iff the backward chain from w reaches 0 while every intermediate stays inside [0, w).
2. **The spec's test widths:**

   | w | chain | prediction | engine |
   |---|---|---|---|
   | 5/9 | 5/9 → 1/3, one hop | resonant | resonant |
   | 14/27 | 14/27 → 7/9 > w, dies | non-resonant | closed = open to n = 22 |
   | 16/27 | 16/27 → 8/9 > w, dies | non-resonant | closed = open to n = 22 |
   | 17/27 | → 4/9 → 2/3 > w | non-resonant | closed = open to n = 22 |
   | 9/16 | → 3/8 → 1/4 → 1/2 → 0 | resonant (bottom) | resonant |
   | 5/8 | → 3/4 > w | non-resonant | closed = open |

   Of the three named widths, only 5/9 resonates. 14/27 and 16/27 are dead on the first hop.
3. **c_closed/c_open(5/9) = 1.6466311 ± 5·10⁻⁷ (MEASURED).** That is exact counts to n = 40 (S_open = 1,500,370,125; S_closed = 2,470,555,588) plus Aitken acceleration. It refines 439's 1.6466.
4. **The point automaton at w = 1/2 is exactly solvable (PROVED).** With p odd and q even:
   - A non-integer point has exactly q/2 surviving children, all non-integer.
   - An integer point has q/2 + 1 children, exactly one of them an integer.

   So ρ_pt = q/2 exactly: 2 on 5/4 and 4 on 9/8. The open growth is about p/2 (measured 2.52 and 4.81). **ρ_pt < open growth on both, so c_closed/c_open < ∞.** That is PROVED for the point side. It is CONDITIONAL on the open count really growing at a rate above q/2, which the data puts comfortably above (2.52 vs 2, 4.81 vs 4).

## P0: why only touches matter, and why each width has one chain

**Setup (shop version).** A class's live set is a finite union of intervals. Open uses [d, d + w); closed uses [d, d + w]. Each letter maps δ → (3δ − e)/2, and then we cut by the windows.

**Lemma A (touch-only, PROVED).** If the open and closed live sets ever disagree on "empty vs nonempty", some piece must have **touched** a window edge exactly. Proof sketch: by induction, the closed live set is the closure of the open one plus finitely many extra points. A positive-length open piece cut by [d, d + w) is nonempty in open iff it is nonempty in closed, *unless* the image of the closed piece meets the window in a single point. That happens only when the image's right end lands exactly on d (from below), or its left end lands exactly on d + w (from above). Extra points then ride along, and they matter only if they outlive the intervals.

**Lemma B (who can touch, PROVED).**
- **Left ends** are born as window lefts (integers) and then pushed by δ → (3δ − e)/2, so they are always dyadic rationals. A left-end touch needs d + w dyadic, so **w must be dyadic.**
- **Right ends** are born as window rights d + w and then pushed. A right-end touch needs (3b − e)/2 ∈ ℤ, so 3b ∈ ℤ, so frac(b) ∈ {1/3, 2/3}, and it has to be ≤ w to be live.
- Write w = m/(2^a 3^b). Pushing a right end does two things. It eats one factor of 3 from the denominator. It either keeps the 2-power at zero (for exactly one choice of letter, and only when a = 0) or raises it by one, and once a 2-power appears it never leaves. So a right end can only reach a denominator of 3 by walking the unique "pure-3" chain from w, and only if a = 0. **So mixed widths never touch, and generic widths never touch.** For a pure-3 width the chain is forced.
- **Dyadic pre-images are unique.** If y is dyadic, then x = (2y + j)/3 is dyadic for exactly one j mod 3, so x is determined mod 1. A live left end that isn't a fresh integer must have come from a live left end at exactly that pre-image. So the backward chain from w is forced too. It always passes through 1/2 just before 0. That is why no dyadic width below 1/2 can resonate through the bottom, which matches 439's "the bottom edge never adds anything" below 1/2. The edge case w = 1/2 itself goes straight to 0 and resonates; that is 392's point births.

**Lemma C (the chains really fire, PROVED).** Both letters are always available, and every intermediate chain value is inside the window. So the piece carrying that end stays alive with positive length up to the touch.

**What is left (COMPUTER-ASSISTED, not PROVED):** that every touch eventually produces a word where the extra point outlives the intervals, so that S_closed > S_open at some n. This was seen on every resonant width in the sweep. For 41/64 it arrived late, at n = 18, because its chain is 6 hops long.

### E1 sweep (`scripts/e1_465.py`, `raw/E1_classify.txt`)

- Every w = m/(2^a 3^b) in (1/2, 2/3] with denominator ≤ 256, plus 10 generic widths (three of them nudged 10⁻⁶ off resonant ones), plus 8 regression widths below 1/2 from 439.
- **146 widths in all; predictor = engine on 146/146** at N = 18.
- Resonant widths found in (1/2, 2/3]: **133/243, 5/9, 9/16, 139/243, 47/81, 19/32, 151/243, 41/64, 53/81, 2/3.** It is a sparse dust again: ten out of ~130 candidates.
- The regression widths reproduce 439 below 1/2: 13/27 and 35/81 are resonant, 4/9 is not (chain 4/9 → 2/3 > w), and 1/2 is resonant.

A fun pattern: the chains feed into each other. 47/81 → 10/27 → **5/9** → 1/3. 139/243 → 29/81 → 1/27 → 5/9 → 1/3. 53/81 → **13/27** → 2/9 → 1/3. The resonant widths form a tree whose root is the touch point 1/3, which is exactly 439's backward-from-1/3 construction. It now runs through the region above 1/2 too, with the same window test.

### The 5/9 ratio (`scripts/ratio465.py`, `raw/E1_ratio.txt`)

| n | S_open | S_closed | ratio |
|---|---|---|---|
| 30 | 8,972,477 | 14,774,126 | (439's 1.6466) |
| 36 | 193,590,820 | 318,772,151 | 1.646628445 |
| 38 | 538,941,443 | 887,437,195 | 1.646630087 |
| 40 | 1,500,370,125 | 2,470,555,588 | 1.646630753 |

- The increments shrink by a factor of about 0.59–0.77 per step, averaging near 0.67.
- Aitken values over the last 4 depths: 1.6466314 → 1.6466311, a spread of 3.4·10⁻⁷.
- **Estimate 1.6466311 ± 5·10⁻⁷ (MEASURED).** A closed-form automaton like 438's renewal formula was not reached here. The live sets at 5/9 carry two pieces, so the state space is not a single chain. That is left OPEN.
- Open growth is 1.66851.
- The point trees from integer starts grow about 1.12 per step, near 2w = 10/9. That is the mean number of surviving children for a uniformly placed point: each of the two candidate children lands in [0, w] with chance w. The predicted increment factor, point growth ÷ open growth, is ≈ 0.67–0.69, and the observed one is ≈ 0.59–0.77, so the two agree (HEURISTIC).

Other resonant drips at N = 22:
- 9/16: 1.19440, still rising slowly.
- 47/81: 1.14973.
- 2/3: 1.16761, still drifting *down* from 1.1758 at N = 18; its limit is not pinned.

## E2: the point automaton at w = 1/2 (`scripts/point465.py`, `scripts/e2_465.py`, `raw/E2_points.txt`)

**Theorem (PROVED, raw mechanics).** Fix p odd, q even, closed tube [0, 1/2]. Take a point δ (exact rational).

1. Its q candidate children (pδ − e)/q, for e = 0…q−1, have fractions forming a lattice of spacing 1/q, shifted by frac(pδ/q).
2. A closed window of length 1/2 holds q/2 + 1 lattice points if a lattice point sits on its left end 0, and q/2 otherwise. If a lattice point sat at 1/2 but none at 0, stepping down q/2 lattice spaces from 1/2 would land on 0, which is a contradiction. So the count is q/2 unless 0 is hit.
3. A lattice point at 0 means pδ ∈ ℤ. Since p is coprime to every denominator that shows up (powers of 2 and q), that means δ ∈ ℤ.
4. A child (pδ − e)/q is an integer only if pδ is an integer, so only if δ is. **Non-integer points have only non-integer descendants**, each with exactly q/2 children. An integer point has one integer child and q/2 non-integer ones.

So H(m) = (q/2)^m off the integers, and I(m) = 1 + q/2 + … + (q/2)^m on them. **ρ_pt = q/2.**

**Checks:**
- Brute enumeration from 61 exact starts each (52 non-integer + 9 integer, and so on) on 5/4, 9/8, 7/4 and 3/2: **0 mismatches.**
- The born point −1/2 (the bottom edge read with e = q/2) gives 1, 2, 4, 8, … on 5/4 and 1, 4, 16, 64, … on 9/8.
- On 3/2 it gives 1, 1, 1, …: the universal single point word of 392 falls out as the q = 2 case.

**Comparison with the open count:**

| p/q | ρ_pt | open growth (measured) | predicted increment factor q/p | observed last increment ratios | tail estimate |
|---|---|---|---|---|---|
| 5/4 | 2 | 2.520 | 0.800 | 0.70 → 0.79 | ≈ 1.658 |
| 9/8 | 4 | 4.808 | 0.889 | 0.34 → 0.75 (still climbing) | ≈ 1.30 |
| 7/4 | 2 | 3.497 | 0.571 | 0.62 → 0.55 | ≈ 1.146 |

**Why that makes the ratio finite.** The closed-only words at depth n are point-only words. Each traces back to a point born at some step t, and then rides a point tree of size ≤ I(n − t) ≈ (q/2)^(n−t). If births per step are at most a constant times S_open(t), and S_open grows at λ > q/2, then

  S_closed(n) − S_open(n) ≤ Σ_t κ·λ^t·(q/2)^(n−t) = O(λ^n).

So the ratio stays bounded, and its increments decay like (q/2)/λ = q/p when λ = p/2. The observed increment ratios are drifting toward exactly those values.

- **Tags:** ρ_pt = q/2 is PROVED. Boundedness is CONDITIONAL on λ > q/2 and on births per word being bounded; both are MEASURED. The total live length does grow at exactly p/2 per step: for each δ, exactly q/2 of the q shifts land in the half-open window, so L_(n+1) = (p/2)·L_n. Turning that into a count lower bound needs a bound on pieces per word, which is OPEN.

## Controls

- **Memo-free brute force** (no memo, no mod reduction) equals the engine for 5/9, 9/16 and 14/27, open and closed, n ≤ 11.
- **Spot recomputation** inside the verifier at n ≤ 12 for 5/9, 14/27, 16/27, 9/16, 7/12, 2/3 and 5/8.
- **Lethal control:** drop the "chain must stay inside the window" condition from the predictor. It then mislabels 35 widths (e.g. 122/243, 41/81, 124/243). The window test is load-bearing.
- **Off-resonance nudges:** 5/9 + 10⁻⁶, 9/16 − 10⁻⁶ and 2/3 − 10⁻⁶ all give closed = open.
- `scripts/verify465.py` gives **24/24 PASS** (`raw/verify.txt`). The harness selftest **PASSED** (`raw/harness.txt`).

## Claim ledger

| Claim | Tag |
|---|---|
| Closed ≠ open needs a touch (right end on an integer, left end on d + w) | PROVED |
| Generic and mixed widths never touch, so closed = open forever | PROVED |
| Pure-3 widths touch iff the forward pure-3 chain reaches 1/3 or 2/3 inside (0, w] | PROVED |
| Dyadic widths touch iff the backward chain reaches 0 inside [0, w) | PROVED |
| Every touch eventually gives S_closed > S_open | COMPUTER-ASSISTED (all 13 resonant widths seen) |
| Predictor = engine on 146 widths, N = 18 | COMPUTER-ASSISTED |
| 14/27, 16/27, 17/27 non-resonant | PROVED (chain) + checked to n = 22 |
| c_closed/c_open(5/9) = 1.6466311 ± 5·10⁻⁷ | MEASURED |
| Exact automaton or closed form for the 5/9 ratio | OPEN |
| Point automaton at w = 1/2: ρ_pt = q/2 exactly (2 on 5/4, 4 on 9/8) | PROVED |
| c_closed/c_open < ∞ on 5/4 and 9/8 | CONDITIONAL (open growth > q/2, measured 2.52 and 4.81) |
| Drip increment factor → q/p | HEURISTIC (data drifting toward it) |
| Limits 5/4 ≈ 1.658, 9/8 ≈ 1.30, 7/4 ≈ 1.146, 2/3 ≈ 1.16 | HEURISTIC |

## Files

| File | What |
|---|---|
| `scripts/tube465.py` | copy of the exact class counter |
| `scripts/predict465.py` | touch-chain predictor |
| `scripts/point465.py` | single-point survival counter |
| `scripts/e1_465.py` | sweep → `raw/E1_classify.txt` |
| `scripts/ratio465.py` | deep 5/9 + named widths → `raw/E1_ratio.txt` |
| `scripts/e2_465.py` | point automaton + drips on 5/4, 9/8, 7/4 → `raw/E2_points.txt` |
| `scripts/verify465.py` | gate → `raw/verify.txt` |
