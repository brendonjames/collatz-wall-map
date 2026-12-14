# Master brief: Builds 278–291, the 14-build run

This brief is built from the reports on disk, `build278.md` through `build291.md`. That includes `postnikov279/build279.md`, which the brief's folder list left out but which is on disk; its results (the higher-moment energy floor 0.9306 per trit, and every odd prime base where 2 generates 1 + pℤ) are in the table. It replaces `rigidity288/MORNING_BRIEF_278_288.md`.

Every line carries its status tag and the build that earned it.

**The headline is the same as at 288: no build broke the wall.** Audit 269's empty cell is a pointwise forward statement about an aperiodic orbit, and it is still empty. What moved:
- three #406 floors went up, and one new ceiling appeared;
- the real relay tube is now empty up to 4096, and the reason is understood;
- three more potential families are provably dead.

---

## 1. Master benchmark table

| Benchmark | Before 278 | After 288 | **After 291** | Status |
|---|---|---|---|---|
| Collatz loop floor | 10,781,274 ups | unchanged | **unchanged** (the floor is the convergent numerator of log₃2, 283) | — |
| (12, 19) cycles | open | none (all 50,388 words, 283) | unchanged | COMPUTER-ASSISTED |
| #406 count | ≤ 2N^(log₃2) | unchanged | unchanged | PROVED |
| **#406 weight floor** (1-trits in a counterexample 2ⁿ ∈ 𝒞₃, n > 8) | ≥ 4 | ≥ 12 | **≥ 12; w = 12 has 141 dead rows and 7 open leaves** (290) | COMPUTER-ASSISTED |
| **#406 co-weight ceiling** (wt₃(2ⁿ) vs the trit count D) | none | none | **wt₃(2ⁿ) ≤ D − 5 for n > 8** (s = 0 by hand; s ≤ 4 by fibered sieve plus lens primes 17497 and 52489; s = 2 has only n = 8) (290) | PROVED (s = 0) + COMPUTER-ASSISTED |
| **Annihilator floor on counterexamples** | — | A_Q ≥ 11 | **A_Q ≥ 13** (orders 11 and 12 closed, 290) | COMPUTER-ASSISTED |
| **Annihilator floor on 2ⁿ** | — | A_Q(W₃(2ⁿ)) ≥ 8, n ≥ 23 | **≥ 9 for 26 ≤ n ≤ 600**. Beyond 600 it is CONDITIONAL on one equation, 533·2ⁿ − 7099·3ᵐ = −6865, which has the anchor (18, 9) (290). | COMPUTER-ASSISTED / CONDITIONAL |
| Base-5 analogue | — | weight 8: 17 dead rows, 2 open leaves | **plus A_Q ≥ 9, all 17,600 canonical triples closed** (290) | COMPUTER-ASSISTED |
| Block equidistribution (2/3)^g | measured | PROVED for fixed g, uniform while g ≤ 0.070r | unchanged | PROVED (proved rate 0.931 against measured 0.793) |
| Shadow census | — | S₃(2ⁿ) ≤ 14 only for n ≤ 26 (to 300) | unchanged | COMPUTER-ASSISTED |
| **B₃,₂ convergence scan** | — | every start below 2³² drops below itself | unchanged | COMPUTER-ASSISTED |
| B₃,₂ binge price s_min(m) | — | exact for m ≤ 10, 17 at m = 20, **27 at m = 40** | unchanged | COMPUTER-ASSISTED |
| Weight amplification μ*_m | — | exact: max over U ≤ 2m of S₂(3^U); μ*₄₀ = 72 | unchanged | PROVED |
| **Critical real relay tube** | — | empty on [6, 512] | **empty on [6, 4096]**: [512, 1024] dies at t = 11876, [1024, 2048] at 11872, [2048, 4096] at 11866; [4096, 32768] alive at the cap (289) | COMPUTER-ASSISTED |
| Tube extinction law | — | — | **9/8 cascade: G(9ξ/8) = G(ξ) − 1**, so extinction drops by ≤ 11 per doubling; deep survivor ξ* = 670.8230306209… (289) | PROVED |
| **Joint sum-entropy H₂ + H₃** | — | > 0 for X ≥ 4; exhaustive minima on Mersenne numbers; the Mersenne channel climbs to 0.99 by 3000 bits | unchanged | PROVED (> 0) / MEASURED (floor) |
| **Cell-block potentials (base 6)** | untested | untested | **pure block sums dead on every machine, wire included; blocks + cell count dead on 3x+1, 5x+1, B₃,₂ for W ≤ 8** (291) | COMPUTER-ASSISTED (exact certificates) + CONDITIONAL (all W) |
| **Wall break** | No | No | **No** | — |

---

## 2. The barrier catalog: which door each theorem locked

Two sentences each: what it says, and which way into the empty cell it shuts.

1. **The ordered-ring barrier (280, PROVED).** In the ring of integer-constant polynomials, T^k(c + h) = T^k(c) + (3^u/2^k)·h, and that ring has runaway orbits while satisfying every ordered-ring axiom. It shuts every proof that uses only ordered-ring algebra: something must see that integers have bounded 2-adic depth.

2. **The periodic-word exit lemma with the cold-feed weld (280, PROVED).** An orbit follows a periodic word for exactly v₂(x − x_w) letters, and a nonzero integer's 2-adic depth is at most its bit length. It's the one axiom that kills the polynomial runaways, and it shows that "depth ≤ size" is the weld every later attack has to use.

3. **Fixed-window ghost-potential no-go (281, PROVED).** For any finite set of 2-adic ghost points and any real weights, no fixed-window potential certifies B₃,₂, because every branch has a 2-adic preimage of every ghost (the recharge law). It shuts the door on "decorate log y with distances to the ghosts".

4. **Repeated-exponent anchor obstruction (281, PROVED).** Congruences at primes ≥ 5 can never close any even #406 weight on their own, because repeated exponents give anchor identities they can't see. That shuts the sieve-only route to #406: the 2-adic and 3-adic places have to be in the proof.

5. **Cross-base digit-sum no-go (282, PROVED).** No log₂y + αS₂ + βS₉ + γB₉ decreases over a fixed window on B₃,₂, and the digit-sum doubling lemma S₂(3^c(4^k − 1)) = 2k is what drives it. It shuts mixed-base digit-sum potentials.

6. **Sublinear-window no-go, linear (285, PROVED), and the tank inequality v₂(y + c) ≤ S₂(y) + S₂(c − 1).** No linear combination of log₂y, S₂ and the ghost tanks works with windows o(log y). It shuts every linear tank potential below the one-step-per-bit window.

7. **4-ray no-go for continuous 1-homogeneous F (288, PROVED).** Doubling and collapse force F(1,0,0) = 0, recharge forces F(1,1,0) ≤ 0, and the chained drain forces F(1,1,0) ≥ log₂(9/8)/3. That shuts every max-plus, min-plus, norm or cone potential of the tank state.

8. **Mixed {2,3} superlinear oracle barrier (283 → 287, PROVED).** Non-degenerate (w+1)-term {2,3} equations can have height Φ(w) with Φ(w)/w → ∞, and explicitly Φ(w) ≥ 3.786(w − 93) − 1. That shuts the door on a general {2,3} oracle with linear height as a route to #406.

9. **The (4/9, 5/9) tube and its 9/8 cascade (286, 289, PROVED).** Every infinite B₃,₂ relay gives a real ξ whose (9/8)-orbit avoids a fixed window, and the extinction time obeys G(9ξ/8) = G(ξ) − 1. It turns "no infinite relay" into a real-number avoidance problem of dimension zero, and it shows the deep survivors come in 9/8-chains. In the random-phase model it's a martingale, but the real tube dies faster through the 1/8 age lattice.

10. **Pigeonhole collapse and deflation lemmas (284, PROVED).** A two-ended rational recurrence on a finite alphabet is purely periodic. That shuts low-complexity #406 counterexamples and gives the annihilator floors their engine.

11. **Entropy reduction and why it is circular (288, PROVED).** H₂ + H₃ ≥ 1 − o(1) for every X would imply #406, but the minimisers are Mersenne numbers, so that bound is stronger than #406 itself. It shuts entropy as a way *around* #406. It's only a way to restate it.

12. **Co-weight s = 0 (290, PROVED).** 2^(n+1) + 1 = 3^D has only the small solutions, so 2ⁿ is never all 1s in base 3 past them. It locks the first rung of the co-weight ladder by hand. The computer then climbs to s = 4 with lens primes.

13. **Carry-free base-2q CA theorem and the q = 1 exception (291, PROVED).** For odd q ≥ 3, T_q is a radius-1 carry-free CA in base 2q, with one broadcast bit. The cooldown (x+1)/2 is q = 1 and brings long carries back. It shows "carries" were never the obstacle: 5x+1 is exactly as local, so locality can't tell the machines apart.

14. **Edge lemma for cell-block potentials (291, PROVED), with the block-sum death (COMPUTER-ASSISTED, CONDITIONAL for all W).** On the base-6 board a periodic interior can't pay for any decrease, so a block potential lives or dies on its two O(1) edges, and pure block sums die even on the halving wire. It shuts the base-6 "local energy" door. What's left once you add a cell count is size, which is log y again.

15. **Cycle-sign theorem for B₃,₂ and the convergent-ghost table (281, 283, closure axis).** The sign of a nonzero cycle is the sign of (multiplier − 1), and the ghosts −1, −5, −17, 76/5 and 251/13 all sit at convergents of log₃2. It explains why the ghosts exist without saying anything about aperiodic orbits.

---

## 3. Spotlight on the empty cell: the three sharpest open problems

Ranked by how close each sits to a genuine empty-cell statement.

### 1. The critical tube on B₃,₂ (286 / 289)

**The problem.** Prove that every real ξ above some ξ₀ eventually lands in the forbidden window, i.e. the (4/9, 5/9) tube is empty above ξ₀.

**Why it's closest.** It's a statement about the real place alone, and it would bound every infinite B₃,₂ relay by ξ < ξ₀. That's a pointwise size constraint on a would-be aperiodic orbit, which is the empty cell's own currency.

**State of play.** Empty on [6, 4096] with extinction times near 11,870, and the 9/8 cascade (PROVED) says extinction can drop by at most 11 per doubling. The real tube dies faster than the random-phase martingale:
- removed fraction 0.111253 against 1/9;
- age-1 clipping at rate 1/8;
- lockstep fluctuations of 1.08 against 0.60.

**The gap.** The leak is MEASURED, not PROVED. The open target is to prove the age-lattice leak, which would make the critical tube strictly subcritical. Builds 293 and 295 are queued on exactly this.

### 2. The joint sum-entropy gap H₂ + H₃ > log₃2 (288)

**The problem.** Prove a uniform floor H₂(X) + H₃(X) ≥ c > log₃2 for large X.

**Why it matters.** 2ⁿ ∈ 𝒞₃ has H₂ → 0 and H₃ ≤ log₃2, so any such floor kills #406. The exhaustive minimisers are Mersenne numbers and their one-bit cousins, whose base-3 entropy climbs to 0.99 by 3000 bits.

**The gap.** The bound is *stronger* than #406, so it's a target that contains #406 rather than a lemma toward it. The honest open piece is the Mersenne/power channel: proving that the base-3 blocks of 2^m − 1 or 2ⁿ have entropy bounded away from log₃2.

### 3. #406's last finite cracks: weight 12, co-weight 5–6, and the one open equation (290)

**The problem.** Close three finite gaps:
- the 7 open weight-12 leaves (the empty pattern with 11 free exponents, plus 6 shallow nodes);
- co-weight s = 5, 6;
- the lone equation 533·2ⁿ − 7099·3ᵐ = −6865 above its anchor (18, 9).

**Why it's here.** Each one is Bucket D and finite, but together they'd give clean all-n floors: wt₃ ≥ 14, wt₃ ≤ D − 7, and A_Q(W₃(2ⁿ)) ≥ 9 for all n ≥ 26, unconditionally. Build 297 is queued on all three.

**What it doesn't do.** None of these touches the empty cell itself. Unbounded weight is the aperiodic statement, and no finite floor reaches it.

**Standing behind all three: the potential program.** Every fixed-window, linear, homogeneous, cross-base and now cell-block potential is dead. The only survivor is Build 270's one-step-per-bit window with a ψ on 8 residues, COMPUTER-ASSISTED on [2¹⁰, 2¹⁸). Build 292 tests the non-homogeneous and concave potentials that could still live there.

---

## 4. Audit 269 tally, Builds 278–291

| Bucket | What landed there |
|---|---|
| **A** (local, digit-level, or a meta no-go on a tool class) | Ordered-ring barrier; ghost-potential no-go; cross-base no-go; linear and homogeneous window no-gos; Φ(w)/w → ∞; anchor obstruction; carry-free CA theorem and the edge lemma (291) |
| **B** (heights and size) | Convergent tables, oracle floors (283); the top-edge odometer (291, a size counter) |
| **C** (statistics and magnitudes, killed by controls) | (2/3)^g equidistribution; string complexity; joint entropy; tube leak rates (289); base-6 interior statistics of 2ⁿ (291) |
| **D** (finite window or finite description) | #406 weights 4–12; co-weight ≤ 4; A_Q floors; (12, 19); the 2³² scan; s_min; shadow census; tube extinction on [6, 4096]; block-potential certificates for W ≤ 8 |
| **Closure axis** | Cycle-sign theorem; convergent ghosts; rational ghosts 76/5 and 251/13 as periodic 6-adic rows |
| **Empty cell** | **Still empty.** The two standing aperiodic statements are unbounded-weight 2ⁿ ∈ 𝒞₃ and "every B₃,₂ relay is finite". |

*Checked against the files:* each number in §1 was read from the corresponding build report, or from `MORNING_BRIEF_278_288.md` for Builds 278–288, and matches it.
