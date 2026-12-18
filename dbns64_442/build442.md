# Build 442 — dbns64_442: a near-sharp greedy floor, and exact w_min out to n = 62

**Harvests Build 398** (`exactdbns398/`). Read-only deps: `exactdbns398/`, `projprox365/` (greedy witnesses for the control), `reposync411/`, `harness294/`.

Scripts:
- `scripts/p0_442.py`: the exact-gap floor.
- `scripts/wmin442.c`: the exact minimum search.
- `scripts/shift442.py`: the shift-and-repair witness hunter.
- `scripts/look442.py`: the 2-step lookahead decomposer.
- `scripts/ctrl442.py`: the lethal controls.
- `scripts/verify442.py`: the verifier.

Setting, as in 365 and 398: 2ⁿ = 1 + Σ 2^a·3^b, with every term positive. w counts the terms, including the 1.

## Headline

1. **The greedy floor jumps from 0.2974·log₂m to 0.7842·log₂m (PROVED method, COMPUTER-ASSISTED constant).** It is 0.95 past 2⁶⁴ and 0.98 past 2¹²⁸. Here m is the bit size of the remainder.
   - 398's ladder used one convergent from one side. This floor uses the exact largest gap of the full point set {b·log₂3 mod 1}, which brings in both sides at once.
   - The floor is essentially **sharp**: one real greedy step from 365's witnesses sits 0.001 bits above it.
2. **w_min(2ⁿ) is exact for every n ≤ 62 (COMPUTER-ASSISTED).** The new values:

   | n | 53 | 54 | 55 | 56 | 57 | 58 | 59 | 60 | **61** | 62 | 63 | 64 |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|
   | w_min | **9** | 8 | **9** | **9** | **9** | **9** | **9** | **9** | **10** | **9** | ≥ 9 | ≥ 9 |
   | greedy | 11 | 11 | 12 | 12 | 12 | 12 | 13 | 12 | 13 | 13 | 14 | 12 |
   | 2-step lookahead | 9 | | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 11 | 11 | 10 |

   - **n = 53 is the first n that needs 9 terms.** 398 was stuck there.
   - **n = 61 needs 10 terms, but n = 62 needs only 9.** So w_min is not monotone.
   - For n = 63 and 64 the hunt was capped: they need at least 9 terms (7 units refuted), and the lookahead gives at most 11 and at most 10.
3. **Two-step lookahead moves the constant but not the slope (MEASURED).**
   - At n = 10⁵ it reaches **16.78 bits/term**, against greedy 16.00 and 398's one-step hybrid 16.03. That is 5958 terms against 6250.
   - Both curves still climb by about 1 bit per doubling of n.

## P0. The exact-gap floor (`raw/P0_floor.txt`, `.json`)

**Lemma (PROVED).**
- Let R have m = ⌊log₂R⌋. Every b ≤ B = ⌊m/log₂3⌋ can be paired with an a ≥ 0 so that 2^a·3^b ≤ R. So the values log₂(unit) mod 1 include all N = B + 1 points frac(b·log₂3).
- If g is the largest circular gap among those points, the largest unit u ≤ R has log₂u ≥ log₂R − g. So one greedy step removes at least **φ(g) = −log₂(1 − 2^(−g))** bits.

**The gap, from both sides of the approximations (PROVED structure, COMPUTER-ASSISTED check).**
- Write N = r·q_k + q_(k−1) + s, with 1 ≤ r ≤ a_(k+1) and 0 ≤ s < q_k.
- Then the largest gap is **δ_(k−1) − (r − 1)·δ_k**, where δ_j = |q_j·log₂3 − p_j|.
- This formula is the meeting point of the upper and lower approximations, which is the "two-sided ladder" the queue asked for.
- Checked against brute-force sorting for every N ≤ 3000 and 11 larger N up to 5.8·10⁵: 0 mismatches. It used 900 partial quotients at 3000 digits, and the convergent sides were confirmed by exact 3^q vs 2^p.

**Certified constants (interval by interval, 10,427 constancy pieces, worst m on each piece):**

| range of m | inf φ/log₂m | where |
|---|---|---|
| 2⁷ ≤ m < 2⁹⁹⁹ | **0.7842** | log₂m = 13.56 (the partial quotient 23) |
| ≥ 2²⁰ | 0.8238 | partial quotient 55 |
| ≥ 2⁶⁴ | **0.9497** | partial quotient 55 again |
| ≥ 2¹²⁸ | 0.9793 | partial quotient 964 at log₂m = 389 |
| ≥ 2⁵¹² | 0.9834 | partial quotient 2436 |

For comparison at sample sizes:

| m | 2²⁰ | 2⁶⁴ | 2²⁵⁶ | 2⁹⁹⁹ |
|---|---|---|---|---|
| bits per step | 18.11 | 62.80 | 255.06 | 997.6 |
| 398's ladder floor | 8.79 | 29.10 | 126.6 | 499.9 |

So the new floor is about 2.0–2.5× the old one everywhere.

**Where it loses.** The deficit log₂m − φ is at most about log₂(the local partial quotient): 4.05 bits around the quotients 55, 8.06 bits at 964, and 9.83 bits at 3308. So **the floor is log₂m − O(log a_max)**.
- If the partial quotients of log₂3 grow slower than any power of q, the per-step floor is (1 − o(1))·log₂m. That would give w(n) ≤ (1 + o(1))·n/log₂n. This is CONDITIONAL, because it rests on that growth assumption.
- Unconditionally the floor is pinned to the computed range, 0.78 up to 2⁹⁹⁹.

**Lethal control.**
- All 3119 big greedy steps of 365's witnesses (R ≥ 2⁶⁴, n ≤ 20,000) clear the new floor. The tightest is n = 1000 at 650 bits, which removed 8.906 bits against a floor of 8.905. **The bound is sharp in practice.**
- Overclaim control: pretending 4N points were available would be violated by 1540 of those steps.

## E1. Exact minima to n = 62 (`raw/E1_wmin_2_64.txt`, `raw/E1_wmin_6{2,3,4}.txt`)

**What changed in the search.**
- 398's tree is kept: terms go in non-increasing order, the largest term is at least R/k, and R ≤ k·u_max.
- The **last two terms are answered by one lookup** in a hash of every pair sum of units below 2⁶⁴ (1.0M sums). The last three are a loop plus a lookup.
- A residue table, giving the fewest unit residues that sum to R mod 2¹⁰·3⁵, prunes every node. It is a valid lower bound (max cost 4) and a modest helper.
- Tail lookups ignore the size order. That is a relaxation, so refutations stay exhaustive and every hit is a genuine witness.
- Speed: n = 49 drops from 2.0·10⁹ nodes (398) to 3.8·10⁶, about 530× fewer. n ≤ 54 takes 13 s in total.

**Results (COMPUTER-ASSISTED; every witness is exact-sum checked and has no repeated term):**
- n = 53: 7 units refuted (5.5M-node search), 8-unit witness 2⁵³ = 1 + 2²⁶3¹⁷ + 2⁴⁵3² + 2·3²⁷ + 2⁴³ + 2¹⁶3¹² + 2²⁵3⁵ + 2⁷ + 3². So **w_min = 9**, the first 9.
- n = 55..60: 7 units refuted every time, and 8-unit witnesses found. **w_min = 9 throughout.** The witnesses for 58, 59 and 60 are the same family shifted by one power of 2 each time (2^(n−8)·3⁵ + 2^(n−36)·3²⁰ + …).
- n = 61: **8 units refuted** (an exhaustive 727M-node search), 9-unit witness 2¹⁵3²⁹ + 2⁴¹3⁹ + 2²⁵3¹⁸ + 3³¹ + 2⁹3²³ + 2⁴³ + 2·3²⁶ + 2¹⁵·3 + 2. So **w_min = 10**.
- n = 62: 8-unit witness 2²⁸3²¹ + 2²3³⁷ + 2²⁹3¹⁴ + 2⁴⁴·3 + 2⁸3¹⁸ + 2²³3³ + 3¹³ + 2⁵3⁷ (349M nodes), so **w_min = 9**. One more bit, one fewer term.
- n = 63 and 64: 7 units refuted, so w_min ≥ 9. The 8-unit hunts were **capped**. That is the partial certificate. The upper bounds from the lookahead are 11 and 10.
- Shift-and-repair: rescaling each known witness by 2^s and re-solving the small remainder exactly finds nothing for 61, 63 or 64. That matches 61 being genuinely harder.
- Best exact rate so far: **62/9 = 6.89 bits/term** at n = 62, beating 398's 6.75 at n = 54.

## E2. Two-step lookahead to n = 10⁵ (`raw/E2_look.txt`, `raw/E2_look_1e5.txt`)

**Rule.** Among the 24 closest units below R, pick the one that leaves the smallest remainder *after one more greedy step*. "la2z" also pulls trailing zeros into a running multiplier. Every decomposition is exact-sum checked.

| n | greedy | la2 | la2z | la2 bits/term | gain |
|---|---|---|---|---|---|
| 1,000 | 106 | 97 | 97 | 10.31 | +0.88 |
| 5,000 | 449 | 405 | 403 | 12.41 | +1.27 |
| 10,000 | 830 | 751 | 750 | 13.33 | +1.29 |
| 20,000 | 1527 | **1400** | 1401 | 14.29 | +1.19 |
| 50,000 | 3381 | 3173 | 3173 | 15.76 | +0.97 |
| 100,000 | 6250 | **5958** | – | **16.78** | +0.78 |

- **What it means (MEASURED).** One step of lookahead buys about 1 bit per term, which is 6–9% fewer terms. Trailing-zero pulls add nothing on top, and 398 had already seen that.
- The slope is unchanged: both curves rise about 1 bit per doubling of n, the log₂m-per-step law that P0 now nearly pins down. The relative gain slowly shrinks at large n, from 1.29 at 10⁴ to 0.78 at 10⁵.
- The real distance to the optimum is still large. Lookahead gets 10 at n = 61 (exact) but 11 at n = 62, where the exact minimum is 9.

## Controls (`raw/CTRL.txt` 6/6 PASS; `raw/CTRL_harness_selftest.txt` SELFTEST PASSED)
- **C1:** the new engine reproduces all 53 archived 398 minima.
- **C2:** all 54 witnesses sum exactly, with no repeated term.
- **C3a/b:** the residue bound satisfies c[R mod M] ≤ d(R) for every R < 2¹⁶, and a doctored table is caught 15 times.
- **C4a/b:** la2 with TOP = 1 equals the greedy, and the greedy reproduces the archived 106 and 830.
- P0 controls: the gap formula matches brute force, 0 of 3119 real greedy steps fall below the floor, and the 4N overclaim is caught.

## Claim tags
| claim | tag |
|---|---|
| exact-gap floor lemma φ(g); gap formula | PROVED (formula checked against brute force) |
| inf φ/log₂m = 0.7842 on [2⁷, 2⁹⁹⁹); 0.9497 past 2⁶⁴ | COMPUTER-ASSISTED |
| floor = log₂m − O(log a_max); (1 + o(1))·n/log₂n if the quotients stay small | CONDITIONAL |
| w_min exact for n ≤ 62 (53, 55–60, 62 → 9; 61 → 10) | COMPUTER-ASSISTED |
| n = 63, 64: w_min ≥ 9 (capped hunt), ≤ 11 / ≤ 10 | COMPUTER-ASSISTED partial certificate |
| lookahead 16.78 bits/term at 10⁵; slope unchanged | MEASURED |

## Next doors
1. Finish n = 63 and 64 with the hunt split by the first term across cores. The tree at k = 8 is about 1e9 nodes, so this is hours, not days.
2. Turn "floor = log₂m − log₂a_max" into a clean theorem by bounding N·g ≤ r(a − r + 1)/a·(const). The CONDITIONAL rate then needs only a growth bound on the partial quotients of log₂3.
