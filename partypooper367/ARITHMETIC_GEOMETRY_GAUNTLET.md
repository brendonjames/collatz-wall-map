# The Arithmetic-Geometry Gauntlet

*A 15-minute, self-contained read. What four heavy arithmetic-geometry oracles would buy us on the {2,3} seam, granted for free and with effective constants, and why they still bounce off every unbounded problem on the board. Every claim here is checked by `shtuka_gauntlet.py --verify` (20 checks, standard library only, under a second).*

Folder: `/mnt/project-files/partypooper367/`. Source builds: 364 (radical height), 365 (projective proximity), 366 (rank-2 modification bundles), plus the controls from 321, 335 and 304.

---

## 1. The board

There are four open problems, all living on the seam where powers of 2 meet powers of 3.

| problem | statement | the shape of a counterexample |
|---|---|---|
| **#406** | 2ⁿ has only the digits 0 and 1 in base 3 only for n = 0, 2, 8 | an n whose powers line up with a {0,1} base-3 pattern forever |
| **3x+1** | every positive orbit of x ↦ 3x+1, halve to odd, reaches 1 | an orbit that climbs forever, or a second cycle |
| **B₃,₂ relays** | under y ↦ (9y + 5)/8 on y ≡ 3, (9y + 9)/8 on y ≡ 7 mod 8, every positive start eventually lands on a residue with no move | an eternal positive relay |
| **3/2 half tube** | every real ξ ≥ 1 eventually leaves the tube (the fractional parts of (3/2)ᵗξ stay off the middle) | an eternal tube point |

Centred, a B₃,₂ relay is z ↦ (9z + 2σ)/8 with z = y + 7, legal only on z ≡ 2 (σ = −1) or z ≡ 6 (σ = +1) mod 8. The negative fixed points y = −5 and y = −9 (centred z = ±2) are **ghosts**: they relay forever, but they aren't positive.

**Three lethal controls** sit beside the board. A proof that does not fail on them is wrong.

| control | what it is | why it is lethal |
|---|---|---|
| **C1** (commensurable base) | 4ᵐ = 2^(2m) has base-4 digits {0, 1} forever | a proof that never uses gcd(p, q) = 1 "proves" a false statement |
| **C2** (full alphabet) | u ↦ (3u ± 1)/2, with the sign chosen to keep u odd: every odd u ≥ 3 lives forever (PROVED) | a proof that never uses the properness of the digit set (2 of 8 classes) "kills" an eternal orbit |
| **C3** (ghosts and polynomials) | −5 and −9 relay forever; −5 + 8ᴷt relays at least K steps for every t ≥ 1 | a proof that never uses "integer and positive" kills a true eternal point |

We also use the 5x+1 map: the cycles through 13 and 17 are eternal and bounded, and the orbit of 7 looks divergent.

---

## 2. The four oracles (granted for free)

| oracle | statement (effective constants, any ε > 0) |
|---|---|
| **I. Radical height** | coprime A + B = C ⟹ C ≤ K_ε·rad(ABC)^(1+ε). Equivalently, the quality q = log C / log rad(ABC) is at most 1 + ε up to finitely many exceptions. |
| **II. Curve discriminant ratio** | for the trajectory curve Y² = X(X − A)(X + B) attached to A + B = C, minimal \|Δ\| ≤ K_ε·N^(6+ε), where N is the conductor. Write σ = log\|Δ\| / log N. |
| **III. Projective proximity** | on ℙ^(w−1) with D = the w coordinate hyperplanes plus the sum hyperplane and S = {2, 3, ∞}: m_S(D, X) + h_K(X) ≤ ε·h(X) + C(w, S, ε) for every non-degenerate point (no vanishing subsum) |
| **IV. Rank-2 modification bundles** | write each relay step z ↦ (pz + d)/q as M = [[p/q, d/q], [0, 1]] acting on (z, 1) ∈ ℤ². Read anything multiplicative off the chain: the places where it is modified (its legs), the determinant valuations, integrality, the slope sign, the trajectory triples |

The arithmetic behind II: Y² = X(X − A)(X + B) has discriminant 16(ABC)². After the standard 2-adic reduction (whenever the even term has 2-adic depth at least 4) its conductor is exactly rad(ABC). So σ ≈ 2 log(ABC) / log rad(ABC), and σ ≤ 6 says roughly what q ≤ 1 says, read three times.

---

## 3. Where the oracles DO win (positive controls)

These are real closures, CONDITIONAL only on the oracle being true.

- **G1. Oracle I closes R = 1: 1 + 2^(n+1) = 3^D.** The radical of 1·2^(n+1)·3^D is 6 at every n. So 3^D ≤ K_ε·6^(1+ε), which bounds D. A fake solution with D = 1000 would have q ≈ 613. Checked: n ≤ 3000 has exactly the solutions n = 0 (1 + 2 = 3) and n = 2 (1 + 8 = 9).
- **G2. Oracle I closes a fixed gap: 2ʲ − 3ᵇ = 5.** The radical is 30 at every solution. Checked: j ≤ 3000 gives exactly 8 − 3 and 32 − 27.
- **G3. Oracle III closes every fixed dimension.** At every point whose coordinates and sum are {2,3}-units, the inequality collapses exactly: m_S(D, X) = (w + 1)·h(X) and h_K(X) = −w·h(X), so the left side is **+1·h(X)** (PROVED: every value is an S-unit, so the product formula cancels all of S). The oracle therefore reads (1 − ε)·h(X) ≤ C(w), which is a height bound at each fixed w. Checked: the identity is exact on the #406 points and on greedy points up to w = 106. With w = 3, 2ⁿ = 1 + u₁ + u₂ has its last solution at n = 8 (256 = 1 + 12 + 243).
- **G4. Oracle IV closes contraction.** For z ↦ (2z − e)/3 (det 2/3 < 1) we have |z′| − 1 ≤ (2/3)(|z| − 1), so every integral orbit reaches |z| ≤ 1 within log_{3/2}(|z₀| − 1) + 1 steps (PROVED). Checked on all 3 ≤ |z₀| ≤ 5000; 10³⁰ + 7 dies at t = 170 against a bound of 171.37.

**The pattern:** each win needs something frozen. The radical is frozen (G1, G2), the dimension is frozen (G3), or the slope is below 1 (G4). Every unbounded problem on the board has none of these.

---

## 4. The four party-pooper theorems

### Theorem A (Oracles I and II hit truth immunity and a ceiling below the walls)

*Statement.* (a) Any inequality on triples that is actually true holds along C2 and along 5x+1 forever, and those orbits never stop. So a true triple inequality cannot be the step that stops a runaway orbit (PROVED, 364).

(b) Unroll any expansive relay z ↦ (pz + d)/q, with p > q ≥ 2 coprime and bounded letters, into its exact identity pᵗz₀ + Cₜ = qᵗzₜ. Two facts follow:
- rad(ABC) divides rad(pq)·z₀·Cₜ·zₜ, so σ is at least the "squarefree" value built from the same identity (PROVED);
- that value tends to 6/(2 − κ) and the quality to 1/(2 − κ), with κ = log q / log p < 1. Both limits are **strictly below the walls** 6 and 1 (PROVED; equality CONDITIONAL on near-squarefreeness).

*Numbers (G7).* B₃,₂ gives **0.949122 / 5.6947**, C2 gives **0.730423 / 4.3825**, and the ratio 5/4 gives **0.878235 / 5.2694**. All 1042 coprime pairs with p ≤ 60 are checked.

*Witnesses.*
- **G5, the #406 splits.** Over n ≤ 64, Split 1 (1 + (2ⁿ − 1) = 2ⁿ) has mean q 0.974 and Split 3 (3^(D−1) + Rₙ = 2ⁿ) has mean q 0.958. The maxima, 1.137 and 1.273, sit at small n. Over n ≤ 250 (364), every split drifts to q → 1.
- **G6, four terms with two growing gaps.** q ≈ 0.39 (max 0.436).
- **G8, trajectories.** C2 from 3: q ≤ 0.872, σ ≤ 4.94. 5x+1 from 7: q ≤ 0.873, σ ≤ 5.22. The B₃,₂ champion: q ≤ 0.661, σ ≤ 3.33 (its 227-bit seed still dominates). 3x+1 from 71: q ≤ 0.918, σ ≤ 5.48. **One exception, recorded exactly:** 3x+1 from 27 lands on 3⁴¹·27 + C = 2⁷⁰ with **q = 1.000099**, σ = 5.976. That is above 1 by a hair and inside 1 + ε.
- **G9, {0,1}-trit non-powers.** For M_p = 3ᵖ + 1, q(1, 3ᵖ, M_p) ≤ 1 at all 39 certified primes p ≤ 199 (max 0.9981).
- **Cycles.** The only orbits that cross the walls are the eternal 5x+1 cycles 13 and 17. Both reduce to the lap triple 125 + 3 = 128 (q = 1.43, σ = 7.15). Crossing the wall flags "periodic", not "dies".

*Why it bounces.* An eternal C2 orbit and a dying B₃,₂ orbit both sit inside q < 1 and σ < 6, on the same proved curve.

### Theorem B (Oracle III hits the dimension wall)

*Statement.* Write 2ⁿ = 1 + Σ 2^(aᵢ)3^(bᵢ) by always taking the largest {2,3}-unit.
- No such decomposition has a vanishing proper subsum. A subset containing the sum term adds up to minus its complement; any other subset adds up to something positive (PROVED, one line).
- The greedy uses w(n) = o(n) terms. Pigeonhole gives ratio ladders 3ʸ/2ˣ just above 1, using only that log₂3 is irrational (PROVED, 365).
- Therefore h(X)/w → ∞ along non-degenerate points, and every valid C(w, 1/2) must have C(w, 1/2)/w → ∞. #406 would need C(w, 1/2) < 1.10·w (h ≈ 2.20 nats per term, i.e. 3.17 bits). That is impossible.

*Witnesses (G10–G13).*
- 86,726 subsets checked, 0 vanishing.
- n/w = 5.00 (n = 60), 6.25 (200), 9.43 (1000), 10.96 (4000); 365 measured 16.0 at n = 10⁵.
- The signed super-increasing cascade gives h/w = 8.81 and 12.85 bits (K = 4 and 6), above 3.786.

*Why it bounces.* The oracle is only a height bound whose constant must outgrow the dimension. #406's unknown exponent sets the dimension, so the bound never bites.

### Theorem C (Oracle IV hits the eternal twin)

*Statement.* Let TWIN be the full-alphabet map at the same ratio: z ↦ (9z + d)/8 with d ≡ −z mod 8, d ∈ {−3, …, 4}. On z ≡ 2 and z ≡ 6 it picks d = −2 and d = +2, exactly B₃,₂'s letters. Hence:
- every B₃,₂ orbit is a literal prefix of a TWIN orbit: the same zₜ, the same Cₜ, the same letters;
- TWIN orbits from z₀ ≥ 4 are eternal, integral and strictly increasing, since 9z + d ≥ 9z − 3 > 8z (PROVED, 366).

So every function of the bundle data takes the same value on a B₃,₂ prefix and on an orbit that never dies. That covers the legs {2, 3, ∞}, the determinant valuations, integrality, the slope sign, and every function of the trajectory triples (radicals, q, Δ, N, σ). Nothing built from that data can predict the death.

*Witnesses.*
- **G16.** The product of the step matrices is [[(p/q)ᵗ, Cₜ/qᵗ], [0, 1]], so sₜ ∈ ℤ² ⟺ zₜ ∈ ℤ, and end-integral forces prefix-integral.
- **G17.** C2 is integral for 200 steps from every odd u₀ = 3..31, with the same legs and det > 1 as B₃,₂.
- **G18.** The 5x+1 cycles are honest periodic bundles: 7 matrices, det 125/128, s₀ returned exactly.
- **G20.** The B₃,₂ champion (Build 319, 227 bits, 78 steps) is a prefix of TWIN, which is checked increasing to t = 300 in the grader and t = 500 in 366.

*What it misses (G19).* One step of B₃,₂ survival is the exact-valuation lattice v₂(z) = 1. Survival for k steps is 2ᵏ of 8ᵏ classes, a union of separate cosets that is not one lattice for k ≥ 2. A bundle sees one coset per letter word. The thinning by 4 per step lives in the count of words against classes, which is digit arithmetic. C2 keeps every odd class at every step.

### Theorem D (the 3/2 half tube gives height oracles nothing to grab)

*Statement.* Growth (p/q)ᴺ times tube width (q/p)ᴺ is exactly 1 at every depth (G15, PROVED). So the tube is marginal: it neither thins nor thickens. The rationals that approximate a relay, the prefix ghosts gₜ (the fixed points of the periodic prefix words, here gₜ = Cₜ/(8ᵗ − 9ᵗ)), approach their limit with exponent log(9/8)/log 9 = **0.0536** (304, PROVED rate). An approximation barrier needs an exponent near 2; exponents below 1 are free for every real number.

*Witness (G14).* On the champion, the measured μₜ runs from 0.049 to 0.104 over t = 20..60, and every ghost lies in [−2, 2].

*Why it bounces.* There is no small denominator or exceptional approximation for any height oracle to forbid.

---

## 5. Oracle versus problem (the `--audit` scorecard)

| slice / problem | I radical | II curve | III proximity | IV bundle |
|---|---|---|---|---|
| R = 1: 1 + 2^(n+1) = 3^D | **closes** (rad 6) | closes | closes (w = 2) | — |
| fixed gap 2ʲ − 3ᵇ = 5 | **closes** (rad 30) | closes | closes (w = 2) | — |
| #406 at fixed weight w | blind (q → 1) | blind | **closes** (finite C(w)) | — |
| contractive relay p < q | — | — | — | **closes** (det < 1) |
| periodic cycles (5x+1: 13, 17) | flags them (q 1.43) | flags them (σ 7.15) | — | honest periodic bundle |
| **#406 unbounded** | blind: splits at q ≈ 1 | blind | **wall**: h/w → ∞ | — |
| **3x+1 unbounded** | blind: q → ceiling < 1 | blind: σ < 6 | — | blind: same data as eternal maps |
| **B₃,₂ relays unbounded** | blind: 0.949 < 1 | blind: 5.69 < 6 | — | blind: prefix of the eternal twin |
| **3/2 half tube** | — | — | blind: exponent 0.054 | blind: C2 keeps 2 of 2 |

Every "closes" cell is a finite slice: a frozen radical, a fixed dimension, or a contraction. Every unbounded cell is blind, because the oracles read multiplicative data that the eternal controls (C2, the 9/8 twin, the ghosts, 5x+1) share exactly.

**What a proof would have to see instead.** On B₃,₂ the whole question is now one number per step: whether a positive integer can keep its 2-adic depth pinned at exactly v₂(zₜ) = 1 forever under z ↦ (9z ± 2)/8. That is an exact-valuation condition on a union of cosets. Integrality (v ≥ 0) does not express it, and neither does any multiplicative invariant of the trajectory. **OPEN.**

---

## 6. Running the grader

```
python3 -I partypooper367/shtuka_gauntlet.py --verify    # 20 checks, about 0.7 s
python3 -I partypooper367/shtuka_gauntlet.py --audit     # the scorecard above
```

- **Standard library only.** Numbers above 10¹² that need factoring ship as certificates, computed offline (`scripts/mkcerts367.py`) and packed into the file.
- **Every certificate is re-verified at run time.** The product must equal the number, and every factor must pass a strong probable-prime test to the 13 bases 2..41, which is a proof of primality below 3.3·10²⁴.
- The 49 factors above that size are strong probable primes, also confirmed offline. That makes G5, G6, G8 and G9 COMPUTER-ASSISTED with that caveat.

## 7. Corrections to the quoted constants

| quoted | correct | source |
|---|---|---|
| C2 quality 0.730419 | **0.730423** (log 3 / log 4.5) | G7 |
| C2 ratio 4.38251 | **4.382536** | G7 |
| ratio-5/4 quality 0.8783 | **0.878235** | G7 |
| ratio-5/4 ratio 5.2697 | **5.269412** | G7 |
| "every trajectory has q < 1" | false by 0.0001 once: 3x+1 from 27 at its landing step, q = 1.000099 (inside 1 + ε) | G8 |
| "Split 1 / Split 3 typically q ≤ 1.05" | true as a typical statement: mean 0.974 / 0.958, and 54 / 59 of 63 values at q ≤ 1.05; the maxima are 1.137 / 1.273 at small n | G5 |
| "the asymptotic σ is a ceiling" | it is a proved floor, and a ceiling only under near-squarefreeness | Theorem A(b) |

## 8. Audit 269 placement

| bucket | items |
|---|---|
| **A** (proved, all sizes) | G1–G4 reductions (conditional on the oracles); truth immunity; the σ floor and its limit below 6; the proximity identity; positivity ⇒ non-degenerate; w(n) = o(n); the eternal twin and the blindness corollary; criticality; the prefix-ghost rate |
| **B** (computer-assisted) | the 20 grader checks; the certificates |
| **C** (measured) | split and trajectory qualities; n/w to 10⁵; μₜ on the champion |
| **Open** | whether a positive integer keeps v₂(zₜ) = 1 forever under z ↦ (9z ± 2)/8; equivalently, every unbounded cell of §5 |
