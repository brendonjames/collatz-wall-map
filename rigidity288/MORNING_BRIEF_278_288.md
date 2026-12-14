# Morning brief: Builds 278–288, the 11-build scoreboard

This brief is built from `build278.md` through `build288.md` on disk. Every line gives its status tag (PROVED, COMPUTER-ASSISTED, MEASURED, OPEN) and the build that earned it. **No build in this run broke the wall.** The empty cell of Audit 269 (a pointwise forward statement about an aperiodic orbit) is still empty. What moved is the floors, a stack of doors that are now provably shut, and one honest map of where the remaining doors are.

---

## 1. Standing benchmarks: where each number started and where it is now

| Benchmark | Before 278 | After 288 | Moved by | Status |
|---|---|---|---|---|
| Collatz loop floor | 10,781,274 ups | unchanged | — | (the floor is the convergent numerator p₁₆ of log₃2: Build 283) |
| #406 count | ≤ 2N^(log₃2) | unchanged | — | PROVED |
| **#406 weight floor** (number of 1-trits in a counterexample 2ⁿ ∈ 𝒞₃, n > 8) | ≥ 4 | **≥ 12** | 280: w = 4 closed → ≥ 6; 281: w = 6 → ≥ 8; 282: w = 8 → ≥ 10; 285: w = 10 → ≥ 12; odd weights die by parity | COMPUTER-ASSISTED, each certificate re-checked by an independent engine |
| #406 weight 12 | — | 115 dead rows, 33 open leaves | 287 | partial; handed to Build 290 |
| Base-5 analogue, weight 8 | — | 17 dead rows, 2 open leaves | 287 | partial |
| **Annihilator floor on counterexamples** | — | **A_Q ≥ 11** | 284 | COMPUTER-ASSISTED |
| **Annihilator floor on 2ⁿ itself** | — | **A_Q(W₃(2ⁿ)) ≥ 8 for every n ≥ 23** (true value ≈ 0.315n, MEASURED) | 284 | COMPUTER-ASSISTED |
| **Block equidistribution (2/3)^g** | measured | **PROVED for every fixed g**, uniform while g ≤ 0.070r | 278 (≤ 0.065r), 279 (≤ 0.070r, crossover r₀ down from 85 to 51 by hand, 25 with a computer) | PROVED (honest size: proved rate 0.931/trit vs measured 0.793) |
| Odd prime bases for the Cantor-energy method | base 3 | **every odd prime base where 2 generates 1 + pℤ** | 279 | PROVED |
| B₃,₂ exhaustive scan | — | **every start below 2³² drops below itself** | 281 | COMPUTER-ASSISTED |
| B₃,₂ binge price s_min(m) | — | exact: 2, 4, 4, 6, 6, 8, 8, 9, 10, 10 (m = 1–10); 17 at m = 20; **27 at m = 40** | 285 | COMPUTER-ASSISTED |
| Weight amplification μ*_m | — | **exact: max over U ≤ 2m of S₂(3^U)** (U ≤ m on 3x+1); μ*₄₀ = 72 | 286 | PROVED |
| (12, 19) cycles | open | **no integer cycle with 19 steps and 12 ups** (all 50,388 words) | 283 | COMPUTER-ASSISTED |
| Shadow census | — | S₃(2ⁿ) ≤ 14 only for n ≤ 26; none for 27 ≤ n ≤ 300 | 287 | COMPUTER-ASSISTED |
| Real (4/9, 5/9) tube | — | **empty on ξ ∈ [6, 512]**; [512, 1024] alive at t = 4000 | 286 | COMPUTER-ASSISTED |

---

## 2. Proved barriers and no-go theorems

Each of these shuts a door for good. None of them proves descent. They tell you where *not* to dig.

| # | Theorem | Build | What it kills |
|---|---|---|---|
| 1 | **The R₀⁺ barrier.** In the ring of integer-constant polynomials, T^k(c + h) = T^k(c) + (3^u/2^k)·h. Runaways are integer orbits wearing an infinite coat. | 280 | Any proof that uses only ordered-ring axioms: R₀⁺ satisfies them and has runaways. |
| 2 | **Periodic-Word Exit Lemma + cold-feed weld.** An orbit shadows a periodic word for exactly v₂(x − x_w) letters, and a nonzero number's 2-adic depth is at most its bit length. | 280 | The R₀⁺ runaways. The weld is the missing axiom. |
| 3 | **Fixed-Window Ghost-Potential No-Go.** For any finite set of 2-adic ghost points and any real weights, no fixed-window potential certifies B₃,₂. | 281 | Every fixed-window ghost potential. |
| 4 | **Repeated-Exponent Anchor Obstruction.** Congruences at primes ≥ 5 alone can never close any even #406 weight. | 281 | Sieve-only #406 proofs. The 2- and 3-adic own places are required. |
| 5 | **Cross-Base Digit-Sum No-Go.** No log₂y + αS₂ + βS₉ + γB₉ decreases over a fixed window on B₃,₂. | 282 | Cross-base digit-sum potentials. The engine is the Digit-Sum Doubling Lemma S₂(3^c(4^k − 1)) = 2k. |
| 6 | **(b − 1) borrow law** S_b((b−1)v) = (b−1)·B_b(v), and the **#406 forbidden-borrow automaton** (growth rate exactly 2; 2ⁿ ∈ 𝒞₃ iff 2ⁿ⁻¹ splits into blocks `0` and `01…12`). | 282 | Tooling, plus an exact regular-language face of #406. |
| 7 | **Every #406 slice is non-degenerate**, and **convergent ghosts:** −1, {1,2}, −5, −17, 76/5 and 251/13 all sit at convergents or semiconvergents of log₃2. 5x+1 does the same with log₅2. | 283 | Reading the ghosts as a 3x+1 law: it's a small-denominator effect. |
| 8 | **Sublinear-Window No-Go (linear).** No log₂y + αS₂ + β₅v₂(y+5) + β₉v₂(y+9) works with windows o(log y). Tank inequality: v₂(y + c) ≤ S₂(y) + S₂(c − 1), sharp. | 285 | Every linear tank potential below Build 270's one-step-per-bit window. |
| 9 | **Nonlinear Homogeneous 4-Ray No-Go.** No continuous, 1-homogeneous F(S₂, v₂(y+5), v₂(y+9)) works with windows o(log y). Doubling and collapse force F(1,0,0) = 0, recharge forces F(1,1,0) ≤ 0, and the chained drain forces F(1,1,0) ≥ log₂(9/8)/3. | **288** | Every max-plus, min-plus, norm or cone potential of the tank state. |
| 10 | **Mixed {2,3} superlinear oracle barrier.** Non-degenerate (w+1)-term {2,3} equations can have height Φ(w) with Φ(w)/w → ∞, from the irrationality of log₂3 alone. Explicitly Φ(w) ≥ 3.786(w − 93) − 1. | 283 (heuristic) → **287 (PROVED)** | Any "general {2,3} oracle with linear height" route to #406. |
| 11 | **The (4/9, 5/9) tube.** Every infinite B₃,₂ relay gives a real ξ > 0 with {(9/8)^t·ξ/8} ∉ (4/9, 5/9) for every t. The ghosts −5, −9 are the fixed points u = ±2 of u ↦ round(9u/8). | 286 | Converts B₃,₂ relays into a real-number tube problem, and the tube is critical (dimension 0). |
| 12 | **Pigeonhole collapse lemma** (a two-ended rational recurrence on a finite alphabet forces pure periodicity) and the **deflation lemma**. | 284 | Low-complexity #406 counterexamples. |
| 13 | **Entropy reduction (and why it's circular).** H₂ + H₃ ≥ 1 − o(1) for all X would imply #406, but the minimum sits on Mersenne numbers, so the bound is *stronger* than #406. H₂ + H₃ > 0 for X ≥ 4 is PROVED. | **288** | The entropy wedge as a way *around* #406. |
| 14 | **Cyclotomic ghosts classified**, and **cycle-sign theorem for B₃,₂.** | 285, 281 | — |

---

## 3. The three sharpest open targets after Build 288

1. **Close #406 weight 12.** 33 leaves are open, and Build 287 diagnosed them. The empty pattern has 11 free terms, and the current moduli are too small to kill them. That's a capacity gap and not a hidden identity. The proposed fix is a 3-stage fiber, L = 54 → 162 → a Pierpont lens. **Payoff:** weight floor ≥ 14. **Scheduled:** Build 290.

2. **Decide the real tube past 512.** The tube is empty on [6, 512], with extinction steps 31 … 1773, but [512, 1024] still has 680 pieces at t = 4000. If it dies everywhere above some ξ₀, every infinite B₃,₂ relay would need ξ < ξ₀. That is a size bound on runaways coming from the real place alone, the first time the real tube would carry real weight. **Scheduled:** Build 289 (scaled-integer engine, pushes to 40,000 steps).

3. **B₃,₂ potentials at windows of length ≍ log y.** Builds 281, 282, 285 and 288 have now killed every fixed-window potential, every linear one and every 1-homogeneous one below log y. The only surviving regime is Build 270's: one step per bit, with a ψ on 8 residues, COMPUTER-ASSISTED on [2¹⁰, 2¹⁸). Either a proof there, or a no-go that also covers non-homogeneous F (√S₂, log terms), finishes the potential program one way or the other.

---

## 4. Audit 269 tally for 278–288

| Bucket | What landed there |
|---|---|
| **A** (meta no-gos on a tool class) | R₀⁺ barrier; fixed-window ghost no-go; cross-base digit-sum no-go; linear and homogeneous window no-gos; Φ(w)/w → ∞; anchor obstruction |
| **B** (heights) | Convergent tables, oracle floors (283) |
| **C** (reads magnitudes or statistics, killed by controls) | (2/3)^g equidistribution (278–279), string complexity (284 E3), joint entropy (288) |
| **D** (finite description or finite window) | #406 weights 4, 6, 8, 10, (12 partial); (12, 19) scan; 2³² B₃,₂ scan; s_min; shadow census; H₂ + H₃ > 0 |
| **Closure axis** (closed orbits) | Cycle-sign theorem; convergent ghosts |
| **Empty cell** | **Still empty.** Unbounded-weight 2ⁿ ∈ 𝒞₃ and "every B₃,₂ relay is finite" are the two standing aperiodic statements. |
