# Build 398: a from-scratch rate for {2,3}-unit decompositions of 2ⁿ, and exact minima

Folder: `exactdbns398/` (`scripts/`, `raw/`). Synced from `projprox365/` (greedy decomposer, its `E1_greedy.json` witnesses, used read-only as a control), `partypooper367/` (gauntlet, name scan) and `harness294/`.

Setting (as in 365): 2ⁿ = 1 + Σ 2^(aᵢ)3^(bᵢ), all terms positive. w(n) counts the terms including the 1. The greedy subtracts the largest unit u ≤ R from the remainder R = 2ⁿ − 1 at each step.

## The headline

1. **Unconditional rate for every n (PROVED, nothing imported):** w(n) ≤ (1 + o(1))·n / log₂log₂n. The only arithmetic input is |2^p − 3^q| ≥ 1.
2. **Unconditional n/log n, infinitely often (PROVED):** for the explicit scales n_r = m_r·⌈log₂m_r⌉ with m_r = 8·p_r·q_(r+1) (built from convergents of log₂3), **w(n_r) ≤ (3 + o(1))·n_r / log₂n_r**. Your "liminf needs no approximation theory" catch was exactly right, and it lands on your constant 3.
3. **Conditional n/log n for every n:** if |q·log₂3 − p| ≥ c·q^(−κ), then **w(n) ≤ (κ + 1 + o(1))·n/log₂n**.
4. **Certified at every reachable scale (COMPUTER-ASSISTED):** from 400 exact partial quotients, each greedy step on a remainder of m bits removes at least **0.297·log₂m bits for every 2⁷ ≤ m < 2^1000**. I checked this against all 3119 large greedy steps of 365's witnesses: 0 fall below the floor, with tightest slack 3.67 bits.
5. **Exact minima (COMPUTER-ASSISTED, C branch-and-bound): w_min(2ⁿ) for every n ≤ 52 and n = 54.** The greedy is optimal up to n = 11 and loses from n = 12 on. At n = 49 it uses 12 terms against the true 8. The optimum passes #406's 3.17 bits/term at **n = 16**, where the greedy needs n = 20. Beam search gives w ≤ 15 at n = 120 (8.0 bits/term), against the greedy's 20.
6. **The 2-adic/3-adic hybrid barely moves the large-n rate (MEASURED).** At n = 200 it gives 32 → 29 (2-adic) → 27 (2+3-adic). At n = 100,000 it gives 6250 → 6240 → 6257, i.e. 16.03 bits/term against 16.00. Trailing zeros are worth about 1 bit, and choosing a worse leading unit to get them costs about the same.

## P0. The rate theorem from scratch (`raw/P0_rate.*`)

### P0.1 Three elementary lemmas (PROVED)

**Lemma A (trivial height).** For integers p, q ≥ 1: |q·log₂3 − p| ≥ 2^(−p).

*Proof.* 2^p ≠ 3^q (parity), so |2^p − 3^q| ≥ 1. If 3^q > 2^p, then q·log₂3 − p = log₂(1 + (3^q − 2^p)/2^p) ≥ log₂(1 + 2^(−p)) ≥ 2^(−p), since log₂(1 + x) ≥ x on [0, 1]. If 2^p > 3^q, then p − q·log₂3 = −log₂(1 − (2^p − 3^q)/2^p) ≥ 2^(−p)/ln 2 ≥ 2^(−p). ∎

Checked for all 1 ≤ q ≤ p < 400. This is stronger than the brief's 1/(2·2^p).

**Lemma B (no monster partial quotients early).** For consecutive convergents p_r/q_r, q_(r+1) of log₂3: **q_(r+1) < 2^(p_r)**.

*Proof.* The recurrence and the determinant identity p_r·q_(r−1) − p_(r−1)·q_r = ±1 give 1/(q_r + q_(r+1)) < |q_r·log₂3 − p_r| < 1/q_(r+1). Combining the upper bound with Lemma A gives 2^(−p_r) < 1/q_(r+1). ∎

Checked on every computed convergent with p_r < 4000. This is your trivial-integrality catch, and it kills the q_r = 5, q_(r+1) = 10⁵⁰ scenario outright: q_(r+1) < 2⁸ there.

**Lemma C (the ladder).** Let p_r/q_r (r ≥ 1) be a convergent and R an integer with m = ⌊log₂R⌋ ≥ 8·p_r·q_(r+1). Then the largest unit u ≤ R satisfies **R − u < R·ln 2 / q_(r+1)**, so the greedy step removes more than log₂q_(r+1) + 0.53 bits.

*Proof.* Put θ = q_r·log₂3 − p_r.
- If θ > 0, set u_k = 2^(m − k·p_r)·3^(k·q_r). Then log₂u_k = m + kθ. We need k up to K = ⌈1/θ⌉ ≤ q_r + q_(r+1) + 1 ≤ 2q_(r+1), and K·p_r ≤ m keeps every u_k an integer. log₂u₀ = m ≤ log₂R < m + 1 ≤ log₂u_K, so some u_k sits in (R·2^(−θ), R]. Hence R − u < R(1 − 2^(−θ)) < R·θ·ln 2 < R·ln 2/q_(r+1).
- If θ < 0, use u_k = 3^(M − k·q_r)·2^(k·p_r) from the largest power of 3 ≤ R. Spanning log₂3 bits needs K ≤ 1.585(q_r + q_(r+1)) + 1 steps, and K·q_r ≤ M ≥ m/1.585 − 1 holds because 8p_r·q_(r+1) ≥ 12q_r·q_(r+1).

The greedy picks a unit at least as large as u_k. ∎

**This is the exact subtlety you flagged.** A naive pigeonhole pair can have θ so small that the ladder runs out of powers of 2 before it spans [R/2, R]. Pinning the pair to a convergent and the size to m ≥ 8·p_r·q_(r+1) makes the ladder fit by construction. No semiconvergents and no m^(1/3) are needed.

### P0.2 The rates

Define f(m) = log₂q_(r*+1) + 0.53, where r* = r*(m) is the largest r with 8p_r·q_(r+1) ≤ m. By Lemma C every greedy step on an m-bit remainder removes at least f(m) bits, and f is non-decreasing.

**Theorem 1 (unconditional, all n; PROVED).** Since r* + 1 fails, 8·p_(r*+1)·q_(r*+2) > m, and Lemma B gives q_(r*+2) < 2^(p_(r*+1)). So p_(r*+1) > log₂m − log₂log₂m − 3, and

  f(m) ≥ log₂(log₂m − log₂log₂m − 4) − 0.47.

Run the greedy down to m₀ = n/(log₂log₂n)² and finish in binary:

  **w(n) ≤ (n − m₀)/f(m₀) + m₀ + 1 = (1 + o(1))·n/log₂log₂n.**

So h(X)/w ≥ c·log log w, and any valid C(w, 1/2) ≥ c·w·log log w on positive {2,3}-unit points.

**Theorem 2 (unconditional, infinitely often; PROVED).** For every m ≥ m_r = 8p_r·q_(r+1), f(m) ≥ log₂q_(r+1) + 0.53. And m_r ≤ 16·q_(r+1)², because p_r < 2q_r < 2q_(r+1). So f ≥ ½·log₂(m_r/16) + 0.53 on every scale above m_r. Take n_r = m_r·⌈log₂m_r⌉: the greedy runs from n_r bits down to m_r bits at that rate, and the last m_r bits cost at most m_r + 1 ≈ n_r/log₂n_r terms. So

  **w(n_r) ≤ (2 + 1 + o(1))·n_r/log₂n_r.**

Hence **limsup C(w, 1/2)/(w·log w) > 0** along an explicit sequence, unconditionally. The scales checked: m_r = 32, 120, 768, 6232, 27560, 205632, … (r = 1..11 tabulated).

**Theorem 3 (CONDITIONAL on |q·log₂3 − p| ≥ c·q^(−κ)).** Then q_(r+1) < q_r^κ/c, so 16·q_(r*+1)^(κ+1)/c > m, f(m) ≥ log₂m/(κ + 1) − O(1), and **w(n) ≤ (κ + 1 + o(1))·n/log₂n**. The line between them:
- |2^p − 3^q| ≥ 1 buys n/log log n for every n, and n/log n infinitely often.
- A polynomial approximation exponent buys n/log n for every n.

### P0.3 The certified floor at every reachable scale (COMPUTER-ASSISTED)

I took 400 partial quotients of log₂3 (3000-digit arithmetic, convergent sides confirmed by exact 3^q vs 2^p for q < 20,000): [1; 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1, 4, 3, 1, 1, 15, …]. The empirical largest log q_(r+1)/log q_r is 2.32, so log₂3 behaves like κ ≈ 1.3 on everything computed.

| remainder size m (bits) | convergent used (p_r, q_r) | q_(r+1) | floor f(m), bits per step | f/log₂m |
|---|---|---|---|---|
| 2¹⁰ | (8, 5) | 12 | 4.11 | 0.41 |
| 2²⁰ | (84, 53) | 306 | 8.79 | 0.44 |
| 2³⁰ | (1054, 665) | 15601 | 14.46 | 0.48 |
| 2⁶⁴ | (357638239, 225644606) | 397573379 | 29.10 | 0.45 |
| 2¹²⁸ | ~10¹⁸ | ~10¹⁸ | 62.54 | 0.49 |
| 2⁵¹² | ~10⁷⁵ | ~10⁷⁶ | 253.8 | 0.50 |
| 2¹⁰⁰⁰ | ~10¹⁴⁹ | ~10¹⁵⁰ | 499.9 | 0.50 |

- The infimum of f(m)/log₂m over 2⁷ ≤ m < 2^1000, taken interval by interval, is **0.2974** (worst just below m = 2^9.58).
- **Lethal control:** every greedy step of 365's witnesses with R ≥ 2⁶⁴ (3119 steps, n ≤ 20,000) removes at least f(m) bits: **0 failures**, tightest slack 3.67 bits. The floor is real but conservative. Measured steps remove about 2× the floor, which is the 16 bits/term at n = 10⁵.

## E1. Exact minima (`raw/E1_wmin.txt`, `raw/E1_beam.txt`)

`wmin398.c` uses iterative deepening on d = w − 1 with terms in non-increasing order, the prune R ≤ k·u_max, the largest term ≥ R/k, and an exact table of d(R) for R < 2²⁶. A minimal sum never repeats a term, because u + u = 2u merges. So multisets are safe, and the first k that succeeds is the minimum. Every witness is sum-checked.

**The brief's odd-chain shortcut needs care.** U → (U − 3^b)/2^(v₂) assumes the rest of the decomposition is divisible by 2^(v₂). It isn't always: 3 + 1 = 4 has two odd terms. So I searched on the sums directly, not on that chain.

w_min / w_greedy for each n (2ⁿ = 1 + …):

| n | 2–11 | 12 | 15 | 16 | 20 | 29 | 33 | 40 | 42 | 47 | 49 | 50 | 54 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| w_min | = greedy | 4 | 5 | 5 | 5 | 6 | 6 | 7 | 8 | 8 | 8 | 8 | 8 |
| greedy | | 5 | 6 | 5 | 6 | 8 | 8 | 9 | 11 | 11 | 12 | 10 | 11 |

- **The greedy is optimal for n ≤ 11.** The first strict gain is at n = 12: 4096 = 1 + 27 + 1152 + 2916, against the greedy's 5.
- The gap grows: 1 term around n = 20, then 2–4 terms from n = 40, with a maximum of 4 at n = 49.
- **w_min sits at 8 for all of n = 37..54 except n = 40 (7).** Exact optimum bits per term: 3.2 at n = 16 (first above #406's 3.17), 5.7 at n = 40, **6.75 at n = 54** (greedy 4.9).
- An example witness, n = 49: 2⁴⁹ = 1 + 4·3²⁹ + 2²⁷·3¹³ + 3²⁹ + 2⁴² + 2³⁴·3⁴ + 2⁹·3¹⁶ + 2⁵·3⁴. It took 2.0·10⁹ search nodes.
- n = 53 and 55–63 exceeded the 3·10⁹-node budget at k = 7. So only d ≥ 7 is known there, and I stopped the search.

**Beam search to n = 120 (upper bounds).** Width 400 with the top 40 units per state. It matches the exact minimum on 48 of 52 values of n and is one too high on 4 (n = 20, 29, 43, 49). Upper bounds: w ≤ 8 at n = 50, w ≤ 12 at n = 80, w ≤ 14 at n = 100, **w ≤ 15 at n = 120 (8.0 bits/term against greedy 6.0)**.

## E2. Hybrid decomposers to n = 100,000 (`raw/E2_hybrid.*`)

Rule: among the 48 closest units below R, pick the one that maximises log₂R − log₂R′, with R′ = (R − u)/2^(v₂) (h2) or with the 3-part also pulled out (h23), keeping a running multiplier. Every decomposition is exact-sum checked.

| n | greedy w | h2 w | h23 w | best bits/term |
|---|---|---|---|---|
| 100 | 18 | 17 | **16** | 6.25 |
| 200 | 32 | 29 | **27** | 7.41 |
| 1,000 | 106 | 106 | 106 | 9.43 |
| 10,000 | 830 | **826** | 827 | 12.11 |
| 50,000 | 3381 | **3376** | 3377 | 14.81 |
| 100,000 | 6250 | **6240** | 6257 | **16.03** |

The greedy column reproduces 365 exactly (6, 10, 18, 59, 106, …, 6250). The hybrid wins at small n, where trailing zeros are a big share of the bits. At large n it's a wash: each step already removes about log₂m bits from the leading end, a remainder has about 1 free trailing zero on average, and trading leading closeness for it costs about the same. A real gain needs lookahead (the beam above), not one-step scoring. That is the honest answer to "how much higher than 16.00": **16.03**.

## Controls

| control | result |
|---|---|
| w = 2: 1 + u = 2ⁿ, n ≤ 200 | only n = 1, 2 ✓ |
| w = 3: n ≤ 200 | 9 solutions, max n = 8 (1 + 12 + 243) ✓ |
| w = 4: n ≤ 60 | 51 solutions, max n = 12 ✓ |
| pure distinct powers of 3 (#406 shape) | 2ⁿ with base-3 digits in {0, 1}: n = 0, 2, 8 only for n ≤ 5000 (the archive's far longer certificate not re-run) ✓ |
| C1 base 4 | 4^m is a single unit: w = 1 collapse, no information ✓ |
| subset sums on all 53 exact witnesses | 0 vanishing proper subsums ✓ |
| negative control 1 + 2 + 5 = 8 | m_S + h_K ≠ h (off by log 5) ✓ |
| greedy reproduces 365 | identical w at every n tested ✓ |
| 365 greedy steps vs the proved floor | 3119 steps, 0 below ✓ |
| `shtuka_gauntlet.py --verify` | VERIFY PASSED, 20 of 20 ✓ |
| `blindspot_harness.py --selftest` | SELFTEST PASSED (32 checks) ✓ |
| name scan | clean ✓ |

## Audit 269 placement

| result | tag | bucket |
|---|---|---|
| Lemma A \|q log₂3 − p\| ≥ 2^(−p); Lemma B q_(r+1) < 2^(p_r); Lemma C ladder | PROVED | A |
| w(n) ≤ (1 + o(1)) n/log₂log₂n for all n; C(w, 1/2) ≥ c·w·log log w | PROVED | A |
| w(n_r) ≤ (3 + o(1)) n_r/log₂n_r on explicit n_r; limsup C(w, 1/2)/(w log w) > 0 | PROVED | A |
| w(n) ≤ (κ + 1 + o(1)) n/log₂n given a polynomial approximation exponent κ | CONDITIONAL | A (conditional) |
| per-step floor ≥ 0.297·log₂m for 2⁷ ≤ m < 2^1000 | COMPUTER-ASSISTED | B |
| exact w_min(2ⁿ), n ≤ 52 and 54 | COMPUTER-ASSISTED | B |
| beam upper bounds to n = 120; hybrid rates to 10⁵ | MEASURED | C |
| exponential h/w (C(w) ≥ 2^(cw)) on positive unit points | OPEN (the brief's constructions are linear, n = 2w) | D |
| w(n) = O(n/log n) for every n, unconditionally | OPEN (needs a polynomial approximation exponent) | D |

## Status ledger

- **PROVED:** Lemmas A–C; Theorems 1 and 2. That upgrades 365's "rate OPEN/HEURISTIC" to n/log log n for all n plus n/log n infinitely often, both from scratch.
- **CONDITIONAL:** Theorem 3.
- **COMPUTER-ASSISTED:** the certified floor to 2^1000; exact minima to n = 54.
- **MEASURED:** beam and hybrid rates.
- **OPEN:** an unconditional n/log n for all n; exact w_min past 54.

## What I'd weld next

1. **A better per-step constant.** Lemma C uses one convergent ladder. Two ladders (a convergent and the next semiconvergent, one up and one down) should give R − u < R/(c·q_(r+1)·a_(r+2)), and possibly double the 0.297.
2. **Exact w_min past 54.** Add a 2-adic/3-adic lower bound to the search: the remainder's residue mod 2^k·3^j limits which units can finish it. That should crack n = 53–64 within budget.
3. **Lookahead hybrid.** Beam width 400 already beats greedy by 25% at n = 120. A cheap two-step lookahead at n = 10⁴–10⁵ would show whether the 1-bit-per-doubling slope itself moves, or only the constant.
