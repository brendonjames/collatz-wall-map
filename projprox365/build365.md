# Build 365: The dimension wall for multi-term proximity inequalities

Folder: `projprox365/`. Scripts in `scripts/`, raw outputs in `raw/`.

Names used here:
- the **multi-term projective proximity inequality**: finitely many non-degenerate solutions of a unit equation, with a height bound C(w, S, ε);
- the **two-term approximation-exponent bound**;
- the **divisor-proximity height inequality on projective varieties**: m_S(D, X) + h_K(X) ≤ ε·h(X) + C.

---

## The short version

**The identity is exact (PROVED, checked with 0 errors).** At every point X = [X₀ : … : X_(w−1)] whose coordinates are positive {2,3}-units summing to a {2,3}-unit:
- m_S(D, X) = (w + 1)·h(X);
- h_K(X) = −w·h(X);
- so **m_S(D, X) + h_K(X) = +1·h(X)**, identically.

D here is the w coordinate hyperplanes plus the sum hyperplane, and S = {2, 3, ∞}. I checked this with exact log bookkeeping (every log is an exact combination of log 2 and log 3) on:
- the true #406 points n = 0, 2, 8;
- greedy witnesses up to n = 10,000 (w = 830).

A negative control, 1 + 2 + 5 = 8, breaks the identity as it should, because 5 is not an S-unit. So the inequality reads (1 − ε)·h(X) ≤ C(w, ε). It is a pure height bound whose whole strength sits in how C grows with w.

**C(w, ε) must grow faster than any linear function of w (PROVED, elementary).** Positive {2,3}-unit decompositions

  2ⁿ = 1 + Σ 2^(aᵢ) 3^(bᵢ)

have **no vanishing proper subsum at all**, by one line of positivity. Taking the largest {2,3}-unit at each step, they use only **w(n) = o(n)** terms. That o(n) is proved from scratch using nothing but the irrationality of log₂3. So the height per dimension, h(X)/w, goes to infinity, and any bound with C(w) ≤ c·w fails for every c.

**Measured rate:** n/w(n) = 3.33 bits per term at n = 20, 9.43 at n = 1,000, 12.05 at n = 10,000, 14.79 at n = 50,000, and 16.00 at n = 100,000. That is about +1 bit per doubling of n, so w ≈ n/log n. #406 needs only h/w ≈ 2.20, that is n/w ≈ 3.17. **The positive witnesses pass that at n = 20** and leave it far behind.

**Fixed dimension behaves (control).** With w = 3, every positive solution 1 + u + v = 2ⁿ with n ≤ 200 has n ≤ 8; the largest is 256 = 1 + 12 + 243. With w = 4 and n ≤ 90, the largest is n = 12, at 4096 = 1 + 27 + 1152 + 2916. Heights stop early, as the inequality predicts at fixed w. Degenerate sums (2ⁿ + 3ᵉ − 3ᵉ) and common-factor families (4ᵐ = 3·4^(m−1) + 4^(m−1), which is always the point [3 : 1 : 4]) behave exactly as expected.

**Yes, and:** this is Build 287's Φ(w)/w → ∞ again, in a stronger and simpler form.
- 287 needed signs and a cascade.
- Here every term is positive, so non-degeneracy is free, and the points sit at the same {2,3} places as #406's.
- The divisor-proximity inequality on (ℙ^(w−1), D) sees only that the coordinates are S-units. It cannot tell 3ᵉ from 2ᵃ3ᵇ. So it cannot be the tool that forbids #406's aspect ratio.

---

## P0. The inequality, term by term (`raw/P0_identities.txt`, `raw/E1_verify.txt`)

Take X with coordinates Xᵢ = 2^(aᵢ)3^(bᵢ) > 0, X₀ = 1, and Σ Xᵢ = 2ⁿ. Use max-norms; every hyperplane in D has coefficients 0 or 1, so ‖H‖_v = 1.

1. **Norms.**
   - ‖X‖_2 = max |Xᵢ|_2 = 1, because X₀ = 1 is a 2-adic unit and nothing beats 1.
   - Likewise ‖X‖_3 = 1.
   - ‖X‖_∞ = max Xᵢ.
   - Outside S every coordinate is a unit, so ‖X‖_v = 1 there.
   - So **h(X) = log max Xᵢ.**
2. **Proximity.** m_S(D, X) = Σ_(v∈S) Σ_(H∈D) log(‖X‖_v/|H(X)|_v). The values H(X) are the w coordinates and the sum 2ⁿ, all S-units. By the product formula, Σ_(v∈S) log |H(X)|_v = 0 for each of them. So **m_S(D, X) = (w + 1)·Σ_(v∈S) log ‖X‖_v = (w + 1)·h(X).**
3. **Canonical height.** K of ℙ^(w−1) is O(−w), so **h_K(X) = −w·h(X).**
4. **Sum: m_S + h_K = +1·h(X)** exactly.

Checked exactly on:
- n = 0 (w = 1);
- n = 2 (1 + 3 = 4);
- n = 8 (1 + 3 + 9 + 243 = 256);
- the greedy witnesses at n = 10, 20, 30, 50, 60, 80, 100, 500, 2,000 and 10,000.

0 errors. The negative control 1 + 2 + 5 = 8 fails the identity, so the check really does depend on the S-unit property.

**What this says.** (1 − ε)·h(X) ≤ C(w, ε) is all the inequality can say about these points.
- At fixed w that is a real bound.
- On #406, h ≈ 2.20·w, so a contradiction needs C(w, 1/2) < 1.10·w, at least on the non-exceptional points.

The next section shows no such C exists.

---

## E1. Positive witnesses with h/w → ∞

### E1.1 Positivity kills every vanishing subsum (PROVED, one line)

If all Xᵢ > 0 and Σ Xᵢ = X_Σ, look at any proper nonempty subset of {X₀, …, X_(w−1), −X_Σ}.
- If it doesn't contain −X_Σ, its sum is > 0.
- If it does contain −X_Σ, it misses some Xⱼ > 0, so its sum is ≤ X_Σ − Xⱼ − X_Σ < 0.

∎ Brute-force check over all 2^(w+1) − 2 subsets for the witnesses with w ≤ 18 (up to 524,286 subsets): **0 vanishing subsums** (`raw/E1_verify.txt`). And gcd = 1 automatically, because X₀ = 1.

### E1.2 The greedy takes o(n) terms (PROVED from scratch)

**Lemma.** For every δ > 0 there is N_δ such that every R ≥ N_δ has a {2,3}-unit u with R/(1 + δ) < u ≤ R.

*Proof.*
1. log₂3 is irrational, because 2ˣ = 3ʸ is impossible for x, y > 0 (one side is even).
2. So the fractional parts of k·log₂3 are all distinct, and by pigeonhole two of them lie within ε of each other. That gives integers x, y > 0 with |y·log₂3 − x| < ε.
3. So one of ρ = 3ʸ/2ˣ or ρ = 2ˣ/3ʸ lies in (1, 2^ε). Choose ε so that 2^ε < 1 + δ.
4. *If ρ = 3ʸ/2ˣ:* let 2ᵐ be the largest power of 2 that is ≤ R, so 2ᵐ > R/2. The numbers u_k = 2^(m − kx)·3^(ky) are integers as long as kx ≤ m. They climb by the factor ρ < 1 + δ, and to cross from R/2 up to R they need at most k ≈ ln 2/ln ρ steps. So once m ≥ x·⌈ln 2/ln ρ⌉, some u_k lands in (R/(1 + δ), R].
5. *If ρ = 2ˣ/3ʸ:* the same argument starting from the largest power of 3 that is ≤ R (which is > R/3), with u_k = 3^(m − ky)·2^(kx). ∎

**Consequence.**
- The greedy step R ↦ R − u leaves R − u < R·δ/(1 + δ) < δR. Once R ≥ N_δ, each term removes at least log₂(1/δ) bits.
- Below N_δ, the leftover is finished in at most O(log N_δ) terms (binary digits are {2,3}-units).
- So w(n) ≤ n/log₂(1/δ) + O_δ(1) for every δ, that is, **w(n) = o(n)**.
- The terms are strictly decreasing: u > R/2, so R − u < u.

**So h(X)/w → ∞ along explicit non-degenerate points (PROVED).** Every bound C(w, 1/2) on non-degenerate S-unit points must therefore satisfy C(w, 1/2)/w → ∞. In particular it can't be < 1.10·w, which is what #406 would need. (The lemma proves no rate. The rate below is MEASURED.)

### E1.3 Measured (`raw/E1_greedy.txt`, `.json`)

| n | w(n) | n/w (bits per term) | h(X)/w |
|---|---|---|---|
| 10 | 4 | 2.50 | 1.73 |
| 20 | 6 | **3.33** (past #406's 3.17) | 2.31 |
| 50 | 10 | 5.00 | 3.47 |
| 100 | 18 | 5.56 | 3.85 |
| 500 | 59 | 8.47 | 5.87 |
| 1,000 | 106 | 9.43 | 6.54 |
| 2,000 | 196 | 10.20 | 7.07 |
| 5,000 | 449 | 11.14 | 7.72 |
| 10,000 | 830 | 12.05 | 8.35 |
| 20,000 | 1,527 | 13.10 | 9.08 |
| 50,000 | 3,381 | **14.79** | **10.25** |
| 100,000 | 6,250 | **16.00** | **11.09** |

About +1 bit per term for each doubling of n, which is w ≈ n/log n, matching the "double-base" intuition in the brief (HEURISTIC rate). The greedy picks the largest unit it finds by ranking a dozen candidates per step, then verifies exactly. It may not always find the true largest, but every identity is asserted exactly, so the witnesses are exact either way.

### E1.4 Convergents (brief's idea), checked

Big partial quotients of log₂3 give one-term jumps of many bits. For example 2⁸ = 3⁵ + 13 shaves 4.3 bits in a single term. They are a special case of the lemma: they are exactly the ρ's very close to 1. The greedy uses them automatically whenever they're available.

---

## E2. The proximity audit on mixed coordinates, and the exponent recap

**Mixed coordinates change nothing (PROVED, checked).**
- With Xᵢ = 2^(aᵢ)3^(bᵢ), it is X₀ = 1 that keeps ‖X‖_2 = ‖X‖_3 = 1.
- Every H(X) is still an S-unit.
- So m_S = (w + 1)h and m_S + h_K = +h, exactly as for pure powers of 3. Verified on every greedy witness listed in P0.

The pair (ℙ^(w−1), D) only reads the S-unit property of the coordinates. A pure #406 point [1 : 3^e₁ : …] and a mixed greedy point [1 : 2^a₁3^b₁ : …] are the same kind of object to it. The mixed ones exist at every aspect ratio, so the inequality can't exclude #406's.

**Approximation exponents (recap, nothing new measured):**

| object | exponent | threshold of the two-term bound | source |
|---|---|---|---|
| B₃,₂ prefix ghosts | ≈ 0.054 | 2 | Build 304 (MEASURED) |
| 3/2 half-tube partial sums | 1.000 (pᴺ·q⁻ᴺ·(q/p)ᴺ = 1 exactly) | 2 | criticality identity (PROVED) |
| C2 (3, 2) and 3x+1 prefix ghosts | the same product-formula shape as 304 | 2 | not re-measured this build |

All of them sit below 2, so the two-term bound has nothing to grab, as Build 304 already found.

---

## Controls (`raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`)

| control | expectation | result |
|---|---|---|
| w = 2: 1 + u = 2ⁿ | finite | only 2 and 4 (n ≤ 200) ✓ |
| w = 3 fixed: 1 + u + v = 2ⁿ, n ≤ 200 | heights stop early | 9 solutions, max n = 8 (1 + 12 + 243) ✓ |
| w = 4 fixed, n ≤ 90 | heights stop early | 51 solutions, max n = 12 (1 + 27 + 1152 + 2916) ✓ |
| degenerate 2ⁿ + 3ᵉ − 3ᵉ = 2ⁿ | unbounded, but excluded by the hypothesis | yes: non-degeneracy is what bounds heights ✓ |
| C1, base 4: 4ᵐ = 3·4^(m−1) + 4^(m−1) | infinitely many, but one projective point | always [3 : 1 : 4] after removing the common factor ✓ |
| negative control 1 + 2 + 5 = 8 | the identity must fail off S-units | fails ✓ |
| all-subsets brute force, w ≤ 18 | 0 vanishing subsums | 0 ✓ |
| `blindspot_harness.py --selftest` (includes 287's signed cascades) | passes | SELFTEST PASSED ✓ |

## Audit 269 placement

| bucket | items |
|---|---|
| **A** (proved, all w) | the identity m_S + h_K = +h on {2,3}-unit points; positivity ⇒ non-degenerate; the greedy lemma w(n) = o(n); hence C(w)/w → ∞ for any valid bound |
| **C** (measured) | w(n) to n = 100,000; fixed-w windows |
| **Open** | the exact rate of w(n) (≈ n/log n measured); whether the general divisor inequality's unspecified exceptional set could swallow these points (for the unit-equation version the exceptional set is exactly the vanishing-subsum locus, which positivity avoids) |

## Status ledger

| claim | tag |
|---|---|
| m_S(D, X) = (w + 1)h(X), h_K = −w·h, sum = +h, at every {2,3}-unit point | PROVED; COMPUTER-ASSISTED check, 0 errors |
| positive unit sums have no vanishing proper subsum | PROVED |
| greedy decomposition uses w(n) = o(n) terms; h/w → ∞ | PROVED (elementary) |
| any height bound for non-degenerate {2,3}-unit points has C(w)/w → ∞; none linear in w can close #406 | PROVED |
| w(n): n/w = 3.33 at 20 … 14.79 at 50,000 | MEASURED |
| fixed w = 3, 4: heights stop at n = 8, 12 in the windows checked | COMPUTER-ASSISTED (finite windows) |

## Files

- Scripts: `p0_365.py` (exact log bookkeeping and the identity check), `witness365.py` (greedy positive decompositions), `verify365.py` (subset brute force, identity on witnesses, negative control), `ctrl365.py`.
- Raw: `P0_identities.txt`, `E1_greedy.txt` + `.json`, `E1_greedy_run.log`, `E1_verify.txt`, `CTRL.txt`, `CTRL_harness_selftest.txt`.
