# Build 306: Base-switching evaluations of the #406 polynomial, and the census pushed to n ≤ 10¹¹

Folder: `baseswitch306/`
- `scripts/baseswitch306.py`: modes P0, E1, E2
- `scripts/census406.c`: the scanner
- `raw/`: P0.txt, E2.txt, E1_base3_1e11.txt, E1_base5_1e10.txt, E1_base4.txt, E1_planted.txt, and the shard outputs c3s_0…3.txt

The campaign synthesis is `harness294/MASTER_BRIEF_278_306.md`.

## The short version

**1. The exhaustive #406 census now reaches n ≤ 10¹¹ in base 3 (COMPUTER-ASSISTED, exact).**
- It was at n ≤ 5000 through Build 301 and at 10¹⁰ after Build 302.
- Method: one 64-bit doubling mod 3³⁹ per n, on 4 cores, about 8 minutes in total.
- 10,236 n survive the 39-trit window. Each was re-checked exactly mod 3⁴⁰⁰.
- **Only n = 0, 2, 8 are 2-free.**
- The deepest near-miss is **n = 56,470,544,504**. Its first 2 sits at trit **62**, right where the random estimate ln(10¹¹)/ln(3/2) ≈ 62.4 puts it.

**2. Base 5 {0,1} to n ≤ 10¹⁰.**
- Only n = 0 passes.
- The record near-miss has its first digit ≥ 2 at position 25 (n = 1,880,150,700). The random estimate is 25.1.

**3. Lethal controls pass.**
- Base 4: the filter never kills an even n, so the infinite family 4ᵏ survives.
- Every planted c·2ⁿ ∈ C₃ survives.
- n = 0, 2, 8 survive.

**4. Your tautology check is right, and it settles the evaluation idea.** f(q) ≡ 2ⁿ mod |3 − q| is just f(3) ≡ 2ⁿ under another name. It only has teeth with a size bound smaller than |3 − q|, and {0,1} polynomials never supply one once |q| ≥ 2.
- Negabinary is a clean bijection (all 2000 strings reproduced), so f(−2) can be any integer. The mod-5 condition gives nothing.
- The Hasse expansion at X = 2 is exact (asserted on 503 cases), but it is just Taylor's formula. It adds no constraint.

**5. Cyclotomic box-folding is toothless (PROVED).** For every period m ≤ (d + 1)/2, every column can hold 0, 1 or 2. Base-3 digits {0, 1, 2} reach every residue mod 3^m − 1, so the folded system is always solvable. The root-of-unity version has the same problem: the coset count is about (w/3)^φ(m), roughly 55 to 1700 candidates at the standing floor w ≥ 14.

**Wall: unchanged.** The census number jumped by a factor of 2·10⁷ over the 5000 that stood before Build 302.

---

## P0. Premise checks (`raw/P0.txt`)

**P0.1 The tautology (PROVED).** For any f ∈ ℤ[X], (3 − q) divides f(3) − f(q). This was asserted on 2000 random polynomials against every q ∈ [−12, 12].

So "f(q) ≡ 2ⁿ mod |3 − q|" carries no information beyond f(3) = 2ⁿ unless |f(q)| is known to be smaller than |3 − q|. For a {0,1} polynomial of degree ≥ 2 with |q| ≥ 2, that never happens: |f(q)| can reach Σ|q|^j. What survives:
- **q = −1:** 4 | f(−1), with |f(−1)| ≤ w. A real but weak parity-type constraint, already used in earlier builds.
- **q = 1:** 2 | w.

Exact values for the true solutions:

| n | trits | N₂ = f(2) | N₋₂ = f(−2) | f(−1) | f(−5) |
|---|---|---|---|---|---|
| 0 | 1 | 1 | 1 | 1 | 1 |
| 2 | 11 | 3 | −1 | 0 | −4 |
| 8 | 111001 | 39 | −29 | 0 | −3104 |

In every row, 4 | N₂ − N₋₂ and N₋₂ ≡ 2ⁿ mod 5.

**Negabinary.** {0,1} strings are exactly the base-(−2) expansions, so f(−2) is a bijection onto ℤ (2000 random strings reproduced). Every residue mod 5 is reachable, so the "prime 5 at q = −2" condition is empty.

**P0.1b Folding on n = 8.** Fold the trits by residue class mod m: c_r = Σ_{j ≡ r} ε_j. Then Σ c_r·3^r ≡ 256 mod 3^m − 1, and |f(ζ_m)|² = |Σ c_r·ζ^r|²:

| m | c | Σ c_r·3^r mod (3^m − 1) | \|f(ζ_m)\|² |
|---|---|---|---|
| 2 | (2, 2) | 0 | 0 |
| 3 | (1, 1, 2) | 22 | 1 |
| 4 | (1, 2, 1, 0) | 16 | 4 |
| 6 | (1, 1, 1, 0, 0, 1) | 256 | 3 |
| 12 | (1, 1, 1, 0, 0, 1, 0, …, 0) | 256 | 5.732 |

**P0.2 Hasse at X = 2 (PROVED, it is Taylor's formula).** Expanding around 2 with step 1:

  2ⁿ = f(2 + 1) = N₂ + Σ_{k ≥ 1} Σ_{j ≥ k} C(j, k)·ε_j·2^{j−k}.

Build 280's expansion at X = 1 with step 2 is Σ_k (Σ_j C(j, k)·ε_j)·2^k. Both were asserted on n = 0, 2, 8 and 500 random {0,1} polynomials.

Comparing the two:
- At X = 1, the coefficients are positive binomial digit sums weighted by 2^k.
- At X = 2, they are the binomial transform of the binary integer N₂, weighted by 1.

Neither carries a size constraint that f(3) = 2ⁿ did not already carry.

---

## E1. The census (`scripts/census406.c`, `raw/E1_*.txt`)

### E1.1 Soundness (PROVED)

For any X ≥ 1 and k ≥ 1, the k base-b digits of X mod b^k are the bottom k digits of X, padded with zeros when X < b^k. Padding zeros never create a fake digit ≥ 2. So a digit ≥ 2 in 2ⁿ mod 3³⁹ proves that 2ⁿ ∉ C₃, for every n, including small n.

The scanner keeps x = 2ⁿ mod 3³⁹ (3³⁹ < 2⁶³) and doubles it once per step. Every survivor of the 39-trit window is re-checked exactly mod 3⁴⁰⁰.

### E1.2 Base 3, every n ≤ 10¹¹ (COMPUTER-ASSISTED)

- 10,236 survivors of the 39-trit window: 2574 + 2544 + 2555 + 2563 across the four shards.
- After exact re-checking, **only n = 0, 2, 8 are 2-free.**

**Record table.** These are the n where the first 2 sits deeper than for every smaller n ≥ 9:

| n | first 2 at trit |
|---|---|
| 9 / 10 / 12 / 18 / 20 / 24 | 0 / 1 / 2 / 4 / 7 / 10 |
| 72 / 186 / 332 / 1134 | 11 / 13 / 15 / 21 |
| 25,458 / 159,140 / 249,968 | 27 / 28 / 36 |
| 9,076,914 | 42 |
| 90,062,678 | 49 |
| 301,897,878 | 55 |
| 11,865,784,200 | 56 |
| 23,525,849,868 | 57 |
| 27,460,711,206 | 59 |
| **56,470,544,504** | **62** |

The random model predicts a record depth of about ln N/ln(3/2): 45.4 at N = 10⁸, 56.8 at 10¹⁰ and 62.4 at 10¹¹. The table tracks it closely (49, 55, 62). The bottom trits of 2ⁿ show no tendency to stay 2-free longer than chance, and none to do so less.

### E1.3 Base 5 {0,1}, every n ≤ 10¹⁰

- Window of 26 digits (5²⁶ < 2⁶¹).
- The only survivor is n = 0.
- Record near-misses (n, position of the first digit ≥ 2): (9, 0), (12, 1), (20, 2), (40, 3), …, (1,174,108, 18), (30,038,808, 21), (221,819,640, 24), (1,880,150,700, 25).
- The model predicts ln(10¹⁰)/ln(5/2) = 25.1.

### E1.4 Controls

- **Base 4 (`raw/E1_base4.txt`).** Every even n survives, so the true infinite family 4ᵏ is never killed.
  - The odd n below 60 are killed, because 2ⁿ = 2·4^((n−1)/2) shows its leading digit 2 inside the window.
  - Every n ≥ 60 "survives", because 2ⁿ ≡ 0 mod 4³⁰ and the bottom window is all zeros.
  - So the filter is one-sided and sound. In a base that is a power of 2 it is simply blind, which is exactly what the control should show.
- **Planted c·2ⁿ ∈ C₃ (`raw/E1_planted.txt`).** For n ≤ 200,000, the same filter keeps:
  - c = 4087: only n = 12;
  - c = 23549: only n = 13;
  - c = 3505: only n = 12;
  - c = 2423: n = 11 and n = 13. Both are genuine, because 2423·2¹¹ < 3³⁹, so the window is the whole number.
- **True solutions.** n = 0, 2, 8 survive.

---

## E2. Cyclotomic box-folding (`raw/E2.txt`)

**E2.1 The integer box has no teeth (PROVED).** The folded system asks for c_r ∈ [0, B_r] with Σ c_r·3^r ≡ 2ⁿ mod 3^m − 1. Here B_r counts the positions j ≤ d with j ≡ r. When m ≤ (d + 1)/2, every B_r ≥ 2. The digits {0, 1, 2} in base 3 already reach every residue 0 … 3^m − 1, so the system is always solvable.

To get a feel for how loose it is, here is the number of box vectors per residue class:

| n | m | box vectors per residue |
|---|---|---|
| 100 | 12 | ≈ 10^4.4 |
| 249,968 | 12 | ≈ 10^43.7 |
| 249,968 | 36 | ≈ 10^113.9 |
| 9,076,914 | 36 | ≈ 10^170 |

When m > (d + 1)/2, some columns get B_r = 1, and the system becomes #406 itself restricted to those columns.

**E2.2 The root-of-unity version has no teeth either (congruence PROVED, count HEURISTIC).** In ℤ[ζ_m], (3 − ζ) divides f(3) − f(ζ), and the norm of (3 − ζ) is Φ_m(3). So f(ζ) lies in the coset 2ⁿ + (3 − ζ), with every conjugate of absolute value ≤ w. The expected number of such lattice points is about (π·w²)^{φ/2}·2^{φ/2}/(Φ_m(3)·√|disc|):

| m | Φ_m(3) | w = 4 | w = 14 | w = 100 |
|---|---|---|---|---|
| 3 | 13 | ~4.5 | ~55 | ~2800 |
| 4 | 10 | ~5 | ~62 | ~3100 |
| 6 | 7 | ~8 | ~102 | ~5200 |
| 12 | 73 | ~11.5 | ~1700 | ~4.5·10⁶ |

The bound only bites below w ≈ 3, where #406 is already settled by hand.

**E2.3 Near-misses.** Folded feasibility is identically 1 by E2.1, so it cannot correlate with how deep the 2-free bottom of 2ⁿ runs. There is nothing to measure.

---

## Verdict

1. **Census benchmark (COMPUTER-ASSISTED, exact):** no 2ⁿ ∈ C₃ for 8 < n ≤ 10¹¹.
   - The record near-miss is n = 56,470,544,504, 2-free for its bottom 62 trits, which is exactly the random expectation.
   - Base 5 {0,1}: nothing beyond n = 0 up to 10¹⁰.
   - The base 4, planted and true-solution controls all pass.
2. **Base-switching evaluations:** each one is f(3) = 2ⁿ under another name (PROVED tautology). Hasse at 2 is Taylor's formula. Negabinary makes f(−2) unconstrained.
3. **Cyclotomic box-folding is toothless** for every m ≤ (d + 1)/2 (PROVED by digit covering). The root-of-unity norm only bites below w ≈ 3 (HEURISTIC count).

### Audit 269 placement

| finding | status | bucket | closure axis | empty cell? |
|---|---|---|---|---|
| f(q) ≡ 2ⁿ mod \|3 − q\| is a tautology without a size bound | PROVED | A (meta no-go) | — | no |
| negabinary bijection, so f(−2) is free | PROVED | A | — | no |
| Hasse at 2 = Taylor; no new constraint | PROVED | A | — | no |
| box-folding toothless for m ≤ (d + 1)/2 | PROVED | A (meta no-go) | — | no |
| root-of-unity count ~ (w/3)^φ(m) | HEURISTIC | C | — | no |
| census n ≤ 10¹¹ (base 3), records track ln N/ln 1.5 | COMPUTER-ASSISTED + MEASURED | D | finite | no |
| base-5 census n ≤ 10¹⁰; base-4 and planted controls | COMPUTER-ASSISTED | D / control | finite | no |

### Standing benchmarks after 306

- **#406:**
  - weight ≥ 14
  - co-weight ≤ D − 6
  - A_Q ≥ 13 on counterexamples
  - runs ≥ 3
  - **no counterexample for 8 < n ≤ 10¹¹** (new)
- **Excursion meter:** weight ≤ 23 ⇒ drop within 85 returns.
- **s_min(70) = 44.**
- **Rung 3a:** 0.925936.
- **c\* = 1.0314.**
- **Wall break:** no.
