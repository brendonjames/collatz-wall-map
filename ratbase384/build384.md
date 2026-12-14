# Build 384: the finite base-3/2 digit expansion

Folder: `ratbase384/` (`scripts/ratbase384.py`, `raw/`, this file). Synced from `adelicskew351/`, `skewadic347/`, `halftube334/` and `harness294/`. Everything is exact integer or rational arithmetic.

---

## The short version

1. **Your three theorems hold, and the spine turns out to be the ruler of the whole system (PROVED, 0 failures on N ≤ 200,000).**
   - Every N ≥ 1 has exactly one finite expansion, and **every positive integer starts with the digit 2**.
   - The integers with no internal 2 are exactly the unit-seed ⌈3k/2⌉ spine 1, 2, 3, 5, 8, 12, 18, 27, 41, … After the leading 2, their digits are the spine's own parity word 1011000110100110…
   - New: **the spine values are exactly the smallest integer of each length.** k_{L−1}(1) is the first integer with L digits, just as 10…0 is in base ten.

2. **One premise slip, and it changes the E2 answer. Length *is* monotone.** 9 is 21200, five digits, not "2121". The four-digit string 2121 has value 13/2, which isn't an integer. The length of N is the number of times N ↦ ⌊2N/3⌋ runs before reaching 0. That map never decreases, so length can't either (PROVED; 0 decreases to 200,000).

3. **So the level count has a closed form.** Length L is the block [k_{L−1}(1), k_L(1)). Then **C(L) = k_L(1) − k_{L−1}(1)**, and

   **C(L)/(3/2)^L → K(1)·(1 − 2/3) = K(1)/3 = 0.540756834…**

   That's neither 1, nor 1/K(1), nor c_open. It's the spine constant scaled by the fraction of new values per level. Checked against brute tree enumeration to L = 35. The same law, K_{p/q}·(1 − q/p), holds on 5/2, 5/4 and 7/4.

4. **The {0, 1} question has your answer: 1, 2 and 8, and nothing else to t = 30,000 (COMPUTER-ASSISTED).**
   - Powers of 2 on the spine: t = 0, 1, 4, which are 1, 2 and 8. Nothing else up to t = 30,000, where k_t(1) has 17,551 bits.
   - Equivalently, 2ⁿ has a single 2-digit (the leading one) exactly for n = 0, 1, 3, checked to n ≤ 2,000.
   - The base-3 twin (2ⁿ with ternary digits in {0, 1}) gives n = 0, 2, 8 up to 5,000.
   - Inside 2ⁿ, the digits 0/1/2 occur at 0.3333 / 0.3338 / 0.3329. The share of 2s averages 0.33344 ± 0.014.

5. **K(1) = 1.62227050288476731595695098289932411306610556231303743218544338737843399972748447638361653983323341100723…**, certified to 122 digits. The floor law k_t(1) = ⌊K(1)·(3/2)^t⌋ is PROVED for every t. **k_t(1) mod M is never eventually periodic, for any M ≥ 2** (PROVED): mod 3 is literally the parity word, since k_{t+1} ≡ 2ε_t mod 3.

---

## P0. The expansion (`raw/P0.txt`)

**The rule.** For an integer p/q base with p > q ≥ 1 and gcd(p, q) = 1, set d = qN mod p and N′ = (qN − d)/p. Then N′ = ⌊qN/p⌋ ≤ (q/p)N < N, so the process stops, and N = (1/q)·Σ dᵢ(p/q)ⁱ.

**Uniqueness (PROVED).** Given N, the digit d is forced by d ≡ qN mod p with 0 ≤ d < p. Then N′ is forced too.

**Leading digit (PROVED).** The last step has N′ = 0, so qN_last = d < p. That means N_last ≤ ⌊(p−1)/q⌋ and the leading digit is q·N_last. The allowed leading digits are the multiples of q below p:
- 3/2 → {2};
- 5/2 → {2, 4};
- 5/4 → {4};
- 4/2 → {2}.

Measured, with 0 exceptions: all 200,000 integers lead with 2 in base 3/2. In base 5/2, 57,159 lead with 2 and 42,841 with 4, up to 10⁵.

**Spine collapse (PROVED).** Read top-down from N_{L−1} = 1. If an internal digit d < q, then qN_i = pN_{i+1} + d forces d ≡ −pN_{i+1} mod q, so it is unique. That gives **N_i = ⌈pN_{i+1}/q⌉**. In base 3/2 the spine is the ⌈3k/2⌉ orbit of 1, and its digits are d_{L−2−t} = k_t mod 2 = ε_t(1). Conversely, every spine value has only internal digits < q, because the forward digit equals the one we chose. Checked on all four bases: 0 failures.

| N | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base 3/2 | 2 | 21 | 210 | 212 | 2101 | 2120 | 2122 | 21011 | **21200** | 21202 | 21221 | 210110 |

**Lengths are monotone (PROVED; premise correction).** len(N) = the number of steps of f(N) = ⌊qN/p⌋ to reach 0. f never decreases, so f^L(N) ≤ f^L(M) whenever N ≤ M. Measured: 0 decreases up to 200,000 on all four bases. 8, 9, 10 and 11 all have length 5. The brief's "9 = 2121" isn't a valid expansion: (1/2)(1 + 2·1.5 + 2.25 + 2·3.375) = 6.5.

**The spine is the ruler (PROVED).** Let A_L be the first integer of length L + 1. It is the least N with f^L(N) ≥ 1, which gives A_L = ⌈3A_{L−1}/2⌉ with A_0 = 1. **So A_L = k_L(1).** The minimal integers of each length are exactly the {0, 1}-spine: 1, 2, 3, 5, 8, 12, … Checked for every length up to 200,000.

So your "collapse of ℕ onto one orbit" has a sharper reading: the integers that avoid internal 2s are the **front edge** of every level, the base-3/2 versions of 1, 10, 100, 1000 in base ten.

---

## E1. The spine (`raw/E1.txt`, `raw/E1b.txt`)

### E1.1 Powers of 2 and light values (COMPUTER-ASSISTED)

- **k_t(1) = 2ⁿ only at (t, n) = (0, 0), (1, 1), (4, 3)** for t ≤ 30,000. The last value checked has 17,551 bits.
- **Binary weight ≤ 10 occurs 41 times, all at t ≤ 41.** Examples: weight 1 at t = 0, 1, 4; weight 2 at t = 2, 3, 5, 6; weight 3 at t = 8, 11, 25. Past t = 41 the weight never drops to 10 again. It grows like half the bit length, as random bits would.
- The spine's parity word has 1-density 0.50295 on t ≤ 30,000, and no period ≤ 2,000 on t ∈ [10,000, 30,000].

### E1.2 K(1) and the floor law (PROVED + COMPUTER-ASSISTED)

Each step raises k_t(2/3)ᵗ by ε_t·(1/2)(2/3)^(t+1). So K(1) − k_t(2/3)ᵗ = Σ_{s≥t} ε_s(1/2)(2/3)^(s+1), which lies in [0, (2/3)ᵗ).
- The gap is strictly below (2/3)ᵗ, because ε can't be 1 forever: that word belongs to −1.
- The gap is above 0, because ε can't be 0 forever: the orbit grows.

So **k_t(1) = ⌊K(1)·(3/2)ᵗ⌋ for every t ≥ 0** (also checked for t < 600). At t = 700 the bracket has width (2/3)⁷⁰⁰, which gives:

**K(1) = 1.62227050288476731595695098289932411306610556231303743218544338737843399972748447638361653983323341100723017878160212168340** (122 certified digits). That matches the brief's 1.62227050288.

### E1.3 No residue pattern, ever (PROVED)

- **Mod 3.** k_{t+1} = (3k_t + ε_t)/2 gives 2k_{t+1} ≡ ε_t mod 3, so **k_{t+1} mod 3 = 2ε_t mod 3**. Checked for all t < 30,000. The residue mod 3 *is* the parity word.
- **Why the parity word never repeats.** If ε were eventually periodic, some k_s would be a positive integer whose word is W^∞. Under the half-tube chart, the 2-adic point with word W^∞ is the ghost −C_W/(3^L − 2^L) ≤ 0 (351/334), and words fix points uniquely. Contradiction.
- **Any odd M ≥ 3.** k_{t+1} ≡ 2⁻¹(3k_t + ε_t) mod M. If k_t mod M were eventually periodic, ε_t ≡ 2k_{t+1} − 3k_t would be too, and 0 and 1 are different mod M. Contradiction.
- **Even M.** Here k_t mod 2 = ε_t directly.

So no modulus sees a repeating pattern on the spine. ∎

### E1.4 The 2-count of 2ⁿ (COMPUTER-ASSISTED + MEASURED)

| n | length | 2-digits | share |
|---|---|---|---|
| 10 | 16 | 6 | 0.375 |
| 100 | 170 | 49 | 0.288 |
| 500 | 854 | 312 | 0.365 |
| 1000 | 1709 | 559 | 0.327 |
| 2000 | 3418 | 1129 | 0.330 |

- wt₂(2ⁿ) = 1 (only the leading 2) **exactly for n ∈ {0, 1, 3}**, n ≤ 2,000. That's the spine result read from the other side.
- Over n = 100 … 2,000 the share is 0.33344 ± 0.0142, and all three digits appear at 1/3. The internal digits of 2ⁿ look like fair three-sided dice.

**Base-3 comparison:** 2ⁿ with ternary digits in {0, 1} occurs for n = 0, 2, 8 only, n ≤ 5,000. Both questions ask whether a power of 2 can sit on a sparse digit set, and both stop after three small hits. In base 3/2 it's one thin orbit of growth 3/2 against powers of 2. In base 3 it's a set of density (2/3)^(digits) against powers of 2. The heuristics are the same: the expected number of further hits is a geometric tail, already tiny.

---

## E2. Level sizes (`raw/E2.txt`)

The brief's tree is right: even nodes get 2 children ({0, 2}), odd nodes get 1, so C_{L+1} = C_L + E_L. Because lengths are monotone, level L is the block [k_{L−1}, k_L), and

**C(L) = k_L(1) − k_{L−1}(1) = ⌊K(3/2)^L⌋ − ⌊K(3/2)^(L−1)⌋**, so **C(L)/(3/2)^L → K(1)/3 = 0.540756834295**.

C(L) for L = 1 … 32 is 1, 1, 2, 3, 4, 6, 9, 14, 21, 31, 47, 70, 105, 158, 237, 355, 533, 799, 1199, 1798, 2697, 4046, 6069, 9103, 13655, 20482, 30723, 46085, 69127, 103691, 155536, 233304.

| base | tree = block law, checked to L = | K_{p/q} | predicted limit K(1 − q/p) | C(L)/(p/q)^L at L = 10, 20, 32, 60 |
|---|---|---|---|---|
| 3/2 | 35 | 1.622270502885 | **0.540756834295** | 0.53759, 0.54071, 0.540756683, 0.540756834 |
| 5/2 | 15 | 1.283256053122 | 0.769953631873 | 0.76997, 0.769953633, 0.769953632, 0.769953632 |
| 5/4 | 40 | 2.687230582701 | 0.537446116540 | 0.53687, 0.54187, 0.53717, 0.537446186 |
| 7/4 | 25 | 1.439698316333 | 0.617013564143 | 0.61621, 0.617012581, 0.617013563, 0.617013564 |

The even share of each level sits at 0.5000 (L = 20 … 32), so the average branching is exactly 3/2.

**Against c_open = 1.551045…: no relation.** Both count trees with growth 3/2, but they're different trees with different edges.
- The half tube's edge is the greedy 3/2 digits of 1: 1010000010010…
- The base-3/2 level's edge is the spine's parity word: 1011000110100…

The two constants come from different series (1/((1−z)zD′(z)) vs K/3), and their ratio is 2.868…, nothing simple. Your title's "prefix bijection with S_open" doesn't exist: the levels here are intervals of integers, while the half tube's levels are residue classes cut by a lexicographic edge.

---

## Controls (`raw/P0.txt`, `raw/E2.txt`, `raw/CTRL_harness_selftest.txt`)

| control | expected | got |
|---|---|---|
| C1 base 4/2 | ordinary binary, digits doubled | the digit is always 0 or 2 (d = 2N mod 4); lead 2; lengths monotone; spine ⌈4k/2⌉ = 2k gives 2ⁿ = 2 0 0 … 0, with **zero internal nonzero digits forever**; 2^(L−1) integers per level |
| base 5/2 | two leading digits | {2, 4}; spine law and block law hold; limit 0.76995 |
| base 5/4 | one leading digit 4 | holds; limit 0.53745 (slow, wobbling convergence from the 5/4 ratio) |
| base 7/4 | extra case | holds; limit 0.61701 |
| base-3 {0, 1} powers of 2 | 1, 4, 256 | n = 0, 2, 8 (n ≤ 5,000) |
| harness | pass | SELFTEST PASSED |

## Status ledger

| claim | tag |
|---|---|
| Unique finite expansion in base p/q; leading digits = multiples of q below p | PROVED (0 failures, four bases) |
| Internal digits < q ⇔ on the ⌈pk/q⌉ spine; digits = parity word | PROVED (0 failures) |
| Length is monotone; first integer of length L + 1 is k_L(1) | PROVED (corrects the brief) |
| C(L) = k_L − k_{L−1}; C(L)/(3/2)^L → K(1)/3 | PROVED (tree check to L = 35) |
| k_t = ⌊K(3/2)ᵗ⌋ for all t | PROVED |
| K(1) to 122 digits | COMPUTER-ASSISTED |
| k_t(1) mod M not eventually periodic for every M ≥ 2 | PROVED |
| Powers of 2 on the spine: only 1, 2, 8 (t ≤ 30,000) | COMPUTER-ASSISTED; "never again" is OPEN |
| wt₂(2ⁿ) = 1 only for n = 0, 1, 3 (n ≤ 2,000); 2-share → 1/3 | COMPUTER-ASSISTED / MEASURED |

## Audit 269 table (Build 384)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | uniqueness, leading-digit law, spine collapse, monotone length, spine = minimal integers, floor law, mod-M aperiodicity (PROVED) |
| **B** (heights and size) | the "1, 2, 8 only" question is a height-vs-sparsity question of the same kind as the base-3 powers of 2: OPEN, no new lever |
| **C** (statistics) | internal digits of 2ⁿ uniform on {0, 1, 2}; even share 1/2 per level (MEASURED) |
| **D** (finite window) | exhaustive N ≤ 200,000; spine to t = 30,000; K(1) to 122 digits; level counts to L = 35 (COMPUTER-ASSISTED) |
| **Closure axis** | base 4/2 collapses to binary with 2ⁿ = 2 0 … 0 forever; 5/2, 5/4, 7/4 follow the same block law |
| **Empty cell** | Untouched. This build is a counting system, and the half tube's survivors don't show up in it. The spine (minimal integers) has a different parity word from the half tube's edge word. |

## Standing benchmarks after 384

| Benchmark | Before | Now |
|---|---|---|
| Base-3/2 expansion | — | unique, leads with 2, monotone length |
| Integers with no internal 2 | — | **exactly the spine = smallest integer of each length** |
| Level constant | — | **K(1)/3 = 0.540756834295** (general K(1 − q/p)) |
| K(1) | 1.62227050288 (11 digits) | **122 certified digits** |
| Powers of 2 with no internal 2 | — | **1, 2, 8** (t ≤ 30,000) |

## What I'd weld next

1. **The "1, 2, 8" question as a race.** The spine hits a power of 2 exactly when ⌊K(3/2)ᵗ⌋ = 2ⁿ, which needs the fractional part of t·log₂(3/2) + log₂K to sit within about 2^(−n)·(3/2)ᵗ of an integer. Measure how close the near misses get. If they follow the usual 1/t density, the expected number of further hits is finite and small, which is the same shape as the base-3 question.
2. **The spine's parity word vs the edge word.** Both are greedy-type words of base 3/2. One is ⌈3k/2⌉ from 1, the other is the greedy digits of 1. Find the exact map between them, if any. It would connect the integer levels here to the half tube's renewal.
3. **Digit statistics along the spine itself.** Every spine value's base-3/2 digits are its own past parities, which makes it a self-describing sequence. Test whether those parities pass the same 1/3-per-digit check that 2ⁿ does.

## Files

| file | what it does |
|---|---|
| `scripts/ratbase384.py` | modes P0 (exhaustive checks, four bases), E1 (spine, K(1), residues), E1b (2-count of 2ⁿ, base-3 twin), E2 (level counts) |
| `raw/` | P0.txt, E1.txt, E1b.txt, E2.txt, CTRL_harness_selftest.txt |
