# Milestone 300 campaign document: Builds 278–300, the 23-build campaign

This brief is built from the reports on disk, `build278.md` through `build300.md` (all 23 present; checked by listing every folder in §5). It replaces `MASTER_BRIEF_278_299.md`, `MASTER_BRIEF_278_297.md`, `MASTER_BRIEF_278_296.md` and `MASTER_BRIEF_278_294.md` (kept on disk unchanged). That includes `postnikov279/build279.md`, which the brief's folder list left out but which is on disk; its results (the higher-moment energy floor 0.9306 per trit, and every odd prime base where 2 generates 1 + pℤ) are in the table. It replaces `rigidity288/MORNING_BRIEF_278_288.md` and `base6_291/MASTER_BRIEF_278_291.md`.

Every line carries its status tag and the build that earned it.

**The headline is the same as at 288: no build broke the wall.** Audit 269's empty cell is a pointwise forward statement about an aperiodic orbit, and it is still empty. What moved:
- three #406 floors went up, and one new ceiling appeared; Build 297 then closed weight 12 outright (wt₃ ≥ 14), killed the lone A_Q equation, and pushed the co-weight ceiling to D − 6;
- the real relay tube is now empty up to 32768 (record extinction 226,797, Build 295), and the "leak" was shown to be a consequence of extinction, not its cause;
- three more potential families are provably dead;
- Build 300 aimed the dual pincer at "large and dense" and found that dense integers are truncated negative integers: only the ghosts −5 and −9 can make them binge, co-weight ≤ 1 closes except the single slice 2^(3m+2) − 9, and every dense-side meter (co-weight, bit-runs, NAF) is PROVED flat.

---

## 1. Master benchmark table

| Benchmark | Before 278 | After 288 | **After 300** | Status |
|---|---|---|---|---|
| Collatz loop floor | 10,781,274 ups | unchanged | **unchanged** (the floor is the convergent numerator of log₃2, 283) | — |
| (12, 19) cycles | open | none (all 50,388 words, 283) | unchanged | COMPUTER-ASSISTED |
| #406 count | ≤ 2N^(log₃2) | unchanged | unchanged | PROVED |
| **#406 weight floor** (1-trits in a counterexample 2ⁿ ∈ 𝒞₃, n > 8) | ≥ 4 | ≥ 12 | **≥ 14: weight 12 closed, full coverage walk with 0 uncovered branches** (297; empty tail folded onto j mod 144, anchor shadows of 2¹⁸ and 2²⁴ killed by the coset lens) | COMPUTER-ASSISTED |
| **#406 co-weight ceiling** (wt₃(2ⁿ) vs the trit count D) | none | none | **wt₃(2ⁿ) ≤ D − 6 for n > 8** (s = 0 by hand; s ≤ 4 in 290; s = 5 in 297; s = 6 OPEN on budget) | PROVED (s = 0) + COMPUTER-ASSISTED |
| **Annihilator floor on counterexamples** | — | A_Q ≥ 11 | **A_Q ≥ 13** (orders 11 and 12 closed, 290) | COMPUTER-ASSISTED |
| **Annihilator floor on 2ⁿ** | — | A_Q(W₃(2ⁿ)) ≥ 8, n ≥ 23 | **≥ 9 for all n ≥ 26** (290 sweep; the last equation 533·2ⁿ − 7099·3ᵐ = −6865 has only (18, 9), killed by a 4-prime relay 17 → 241 → 39367 → 196831, 297) | COMPUTER-ASSISTED + PROVED certificate |
| Base-5 analogue | — | weight 8: 17 dead rows, 2 open leaves | **A_Q ≥ 9 (290); weight 8 closed by the 5-adic lens ladder, 57 primes (297)** | COMPUTER-ASSISTED |
| Block equidistribution (2/3)^g | measured | PROVED for fixed g, uniform while g ≤ 0.070r | unchanged | PROVED (proved rate 0.931 against measured 0.793) |
| Shadow census | — | S₃(2ⁿ) ≤ 14 only for n ≤ 26 (to 300) | unchanged | COMPUTER-ASSISTED |
| **B₃,₂ convergence scan** | — | every start below 2³² drops below itself | unchanged | COMPUTER-ASSISTED |
| B₃,₂ binge price s_min(m) | — | exact for m ≤ 40 (27 at m = 40) | **exact for m ≤ 70: s_min(70) = 44; every integer of weight ≤ 44, any size, takes ≤ 70 long steps** (293); tree grows 1.702 per weight level, matching (1+x)³/4 | COMPUTER-ASSISTED |
| **s_min → ∞ ⟺ no infinite positive relay** | — | — | **PROVED** (293): the empty cell re-metered by weight; still the only honest monotone meter (300) | PROVED |
| **Dense side: co-weight ≤ 1** | — | — | **closed for every B except 2^(3m+2) − 9 (≤ ⌊B/3⌋ + 1 steps); that slice runs m + ℓ(4·9ᵐ − 9) with overrun density exactly 3·4^−(n−1), unbounded over B, finite for all B ≤ 3·10¹⁰ + 2 (max overrun 18)** (300) | PROVED + COMPUTER-ASSISTED; slice OPEN |
| **Ghost basin / shadow lemma** | — | — | **only −5, −9 relay forever into a ghost; 2^B − C runs −C's relay once B ≥ 3ℓ(−C) + 2; every odd C ≤ 2·10⁶ (≠ 5, 9) has a finite negative relay** (300) | PROVED + COMPUTER-ASSISTED |
| **Run-handoff floor ρ_min(h)**, NAF floor, co-weight c_min(m) | — | — | **ρ_min(h) = NAF_min(h) = 3 for every h ≥ 1, c_min(m) = 1 for m ≥ 2: flat** (explicit witnesses 2^(3m+2) − 9 to h = 25); the finite-depth table rises (trap) (300) | PROVED |
| Co-weight 2 / 3 binge excess | — | — | **≤ +4 (B ≤ 110) / ≤ +3 (B ≤ 56) over ⌊B/3⌋** (300) | MEASURED |
| Weight amplification μ*_m | — | exact: max over U ≤ 2m of S₂(3^U); μ*₄₀ = 72 | unchanged | PROVED |
| **Critical real relay tube** | — | empty on [6, 512] | **empty on [6, 32768]**: [512, 4096] die near 11,870 (289); [4096, 8192], [8192, 16384], [16384, 32768] die at **226,797 / 226,791 / 226,785**, all killed by one record ξ** = 4171.5383127214… and its (9/8)⁶ images (295, exact C engine) | COMPUTER-ASSISTED |
| Tube extinction law | — | — | **9/8 cascade: G(9ξ/8) = G(ξ) − 1**, so extinction drops by ≤ 11 per doubling; deep survivors ξ* = 670.823… (289), ξ** = 4171.538… (295) | PROVED |
| **Age-lattice hazard** | — | measured 1/8 at age 1 | **exact conditional hazard to age 9 (7/56 = 1/8 at age 2); c_d = (8ᵈ − (−1)ᵈ)/(9·8ᵈ); the lattice is width-neutral (E[φ] = 0 by a mirror map); the 0.111253 leak = 1/9 + W₀/ΣS exactly for any dying block** (295) | PROVED + COMPUTER-ASSISTED |
| **B₅ / B₅,₂ phase** | — | B₅ critical (289) | **B₅ tube dies ([64,128] at 5,476); B₅ has three positive 4-cycles (125/128); B₅,₂ long relay subcritical (λρ = 1/17), drift −0.0086, converges below 2²⁰; criticality needs p − q = 1** (295) | PROVED + COMPUTER-ASSISTED |
| **Handoff-fuel clock** | fuel 2 + v₂(9ᵐu + 1) (281) | — | **fuel = 5 + v₂(m − m̂(u)) for u ≡ 7 mod 8, with m̂(u) ∈ ℤ₂ the 2-adic time where 9^m̂ = −1/u; constant 3 or 4 otherwise** (296) | PROVED |
| **Joint sum-entropy H₂ + H₃** | — | > 0 for X ≥ 4; exhaustive minima on Mersenne numbers; the Mersenne channel climbs to 0.99 by 3000 bits | unchanged | PROVED (> 0) / MEASURED (floor) |
| **B₃,₂ potentials below log y** | — | linear, homogeneous, cross-base dead | **every F(S₂, any odd tanks) dead at windows ≤ log₂y/160 on B₃,₂ (292), and at windows ≤ log₂y/13 on the full 3x+1 map (298, Ghost −1 drain, c₀ = 1/12.9)** | PROVED |
| **Log-length window threshold** | Build 270: survives at about one step per bit | — | **exhaustive on [2¹⁰, 2³⁰) (1.07·10⁹ seeds, C): pure log₂ fails at c = 1.00 only on y = 16151 (a re-bounce, first passage at t = 6), clean from c = 1.05; log₂ + ψ(y mod 8) certifies every seed from c = 0.90, ψ mod 64 margin +0.43 at c = 0.90; per-octave c*_win(N) = 0.78–0.93 with no upward drift. Cramér constant of the exactly independent return types: c* = 1.0314078199 (θ* = 3.9008)** (299) | COMPUTER-ASSISTED + PROVED (independence) + HEURISTIC (asymptote) |
| **Executable grader** | — | — | **`harness294/blindspot_harness.py`: 32 of 32 self-tests pass** (294; re-run at 300) | — |
| **Cell-block potentials (base 6)** | untested | untested | **pure K1/K2 dead on the wire and K2L dead on 3x+1 and B₃,₂ for every W ≤ 12, each with an exact re-verified certificate (298); pure cell count dead on 3x+1 at every W (298); all-W pure no-go CONDITIONAL on the hull hypothesis, weaker than 291's uniformity** | COMPUTER-ASSISTED + PROVED + CONDITIONAL |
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

16. **Arbitrary-F sublinear-window no-go (292, PROVED).** For any function F of (S₂, v₂(y+c₁), …, v₂(y+c_r)) with odd c_i, and any window ≤ log₂y/160, log₂y + F fails on B₃,₂, through a two-link cycle whose endpoints share their exact tank triples, so F cancels identically. That shuts the whole sublinear door, and it leaves only potentials that read size itself, at windows of order log y.

17. **Post-seam equivalence (292, PROVED as reformulation).** Pure log₂ certifies at window c·log₂y exactly when every integer's forced continuation beats the +0.0566·log₂y its free low bits can buy. It shows the last potential regime *is* the empty cell with a ruler.

18. **Weight equivalence (293, PROVED).** s_min(m) → ∞ iff no positive integer runs an infinite relay. The proof walks a prefix-closed tree that branches in two. It turns the relay question into a monotone count that can be closed weight level by weight level. Weight 44 is closed, and any growing floor is the whole problem.

19. **Width-neutral age lattice and the leak-as-bill identity (295, PROVED).** The width a piece loses is s/9 + φ(R) − φ(L) for an explicit sawtooth φ, and a mirror map on birth cells makes E[φ | age] = 0 at every age, so the excess clip rates are width-neutral and removed/stretched − 1/9 equals W₀/ΣS for any block that dies. It shuts the door on "the lattice leak makes the tube subcritical": the drift is exactly zero, and only variance or correlation is left.

20. **One-place interpolation no-go and the ghost clock (296, PROVED).** For every Cantor K ≡ 1 mod 3 the equation 4^m = K has exactly one root m̂(K) in ℤ₃, and for most prefixes the last exponent of 1 + Σ3^(aᵢ) = 2ⁿ has exactly one root in ℤ₂; the same valuation calculus gives the B₃,₂ handoff fuel 5 + v₂(m − m̂(u)). It shuts every single-place power-series argument on #406: roots always exist, and only the two places plus size together separate n = 8 from the ghosts.

21. **Full 3x+1 arbitrary-F no-go (298, PROVED).** For any F of (S₂, any finite set of odd tanks) and any window ≤ log₂y/13, log₂y + F fails on the 3x+1 map, through the same two-link cycle run on the Ghost −1 drain (+0.585 bits per odd step) with a ×3 weight-shifter stack (inert 3(4ʳ−1), doubling (4ᵏ−1)/3, odd inert 7, collapse (2^(2j+1)+1)/3). It closes the sublinear potential door on the real map, not just the B₃,₂ model.

22. **Multiplicative blindness (298, PROVED).** v₂(y) − v₃(y) is unchanged by ×6, rises under ×2^W and falls under ×3^W and ×9^W, so it satisfies every inequality that spaced copies, zero shifts and periodic rows can generate. Any all-W kill of base-6 block potentials must use seeds where ±1, floors or carries mix blocks; clean-power constructions can't do it alone.

23. **Tail fold and coset lens (297, PROVED mechanics + COMPUTER-ASSISTED runs).** A lens that reads a depth j only through periodic channels certifies a whole infinite leaf family with one run per residue of j, and any prime G | 3¹⁴⁴ − 1 tests "2ⁿ in its allowed coset" by one power check, whatever the shape of its 2-clock. Together they closed #406 weight 12 and killed the 2¹⁸ and 2²⁴ anchor shadows that sieves of 3-smooth clocks cannot see.

24. **Exact independence of B₃,₂ return types and the Cramér threshold (299, PROVED independence + HEURISTIC asymptote).** Consecutive return types (halve, short, long) are exactly independent with probabilities 1/2, 1/4, 1/4, because each return consumes fresh low bits. In that walk the largest first-passage time among 2ᴺ seeds scales as N/(−log₂ρ) = 1.0314·N, so the last potential door (log₂ + bounded ψ at window c·log₂y) is forecast to need c ≥ 1.0314 asymptotically; bounded ψ cannot move that slope.

25. **Ghost-truncation law and flat dense meters (300, PROVED).** Negative relays strictly decrease, so only −5 and −9 relay forever into a ghost, and 2^B − C copies the finite relay of −C once B ≥ 3ℓ(−C) + 2; the one seam that survives, 4·9ᵐ − 9, sweeps the whole class 27 mod 32 as m runs over ℤ₂, so its overrun is steerable and exactly geometric (3·4^−(n−1)). It shuts every dense-side meter: co-weight, bit-runs and NAF weight stay at 3 along relays with any number of handoffs, because their 2-adic limits can be the negative ghost −9, which the weight meter of 293 can never reach.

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

**Update (295).** The tube is now empty on [6, 32768], with record extinction 226,797. The age-lattice "leak" turned out to be width-neutral (PROVED): the 0.111253 is the bill for dying, not a drift. **The gap is now a variance statement:** prove that the collective swings of Σφ (lockstep, about 3× the independent variance) force extinction above some ξ₀.

### 2. The joint sum-entropy gap H₂ + H₃ > log₃2 (288)

**The problem.** Prove a uniform floor H₂(X) + H₃(X) ≥ c > log₃2 for large X.

**Why it matters.** 2ⁿ ∈ 𝒞₃ has H₂ → 0 and H₃ ≤ log₃2, so any such floor kills #406. The exhaustive minimisers are Mersenne numbers and their one-bit cousins, whose base-3 entropy climbs to 0.99 by 3000 bits.

**The gap.** The bound is *stronger* than #406, so it's a target that contains #406 rather than a lemma toward it. The honest open piece is the Mersenne/power channel: proving that the base-3 blocks of 2^m − 1 or 2ⁿ have entropy bounded away from log₃2.

### 3. #406's last finite cracks: weight 12, co-weight 5–6, and the one open equation (290 → mostly closed in 297)

**The problem.** Close three finite gaps:
- the 7 open weight-12 leaves (the empty pattern with 11 free exponents, plus 6 shallow nodes);
- co-weight s = 5, 6;
- the lone equation 533·2ⁿ − 7099·3ᵐ = −6865 above its anchor (18, 9).

**Why it's here.** Each one is Bucket D and finite, but together they'd give clean all-n floors.

**Build 297 update.** Two of three are done. The equation dies to a 4-prime relay (PROVED certificate), so A_Q(W₃(2ⁿ)) ≥ 9 for all n ≥ 26. Weight 12 is closed (wt₃ ≥ 14). Co-weight reached s = 5 (D − 6); s = 6 is still OPEN. New tools: the tail fold (an infinite leaf family read by the lens only through j mod 144) and the coset lens (any prime factor of 3¹⁴⁴ − 1, whatever its 2-clock, tested by one power check).

**What it doesn't do.** None of these touches the empty cell itself. Unbounded weight is the aperiodic statement, and no finite floor reaches it.

**Standing behind all three: the potential program.** Every fixed-window, linear, homogeneous, cross-base and now cell-block potential is dead. The only survivor is Build 270's one-step-per-bit window with a ψ on 8 residues, COMPUTER-ASSISTED on [2¹⁰, 2¹⁸). Build 292 closed that: every F of weight and odd tanks dies below log₂y/160. What survives is log₂ + ψ at c ≈ 1, and its validity is equivalent to uniform post-seam contraction (292). **Update (298–299).** The 3x+1 version is settled: the arbitrary-F no-go holds on the full map at windows ≤ log₂y/13. The threshold scan now covers [2¹⁰, 2³⁰) exhaustively: no upward drift of c*(N) through octave 29, log₂ + ψ(mod 8) works from c = 0.90 on that whole range, and the return types are exactly independent, which forecasts the asymptotic slope 1.0314. The forecast says pure log₂ at c = 1.00 fails again somewhere near 500-bit seeds. Turning the forecast into a theorem is the post-seam contraction statement, which is the empty cell.

---

## 4. Audit 269 tally, Builds 278–300

| Bucket | What landed there |
|---|---|
| **A** (local, digit-level, or a meta no-go on a tool class) | Shadow lemma, seam steering and exact overrun law, flat run/NAF/co-weight meters (300); Full 3x+1 arbitrary-F no-go, multiplicative blindness, pure cell count on 3x+1, base-6 block certificates W ≤ 12 (298); One-place interpolation no-go and ghost clock (296); Arbitrary-F no-go (292); Ordered-ring barrier; ghost-potential no-go; cross-base no-go; linear and homogeneous window no-gos; Φ(w)/w → ∞; anchor obstruction; carry-free CA theorem and the edge lemma (291) |
| **B** (heights and size) | Ghost basin {5, 9} via monotone negative relays (300); Convergent tables, oracle floors (283); the top-edge odometer (291, a size counter) |
| **C** (statistics and magnitudes, killed by controls) | worst overrun ≈ 2 + log₄M (300, heuristic); Cramér threshold 1.0314 for the post-seam window (299, heuristic asymptote); hull hypothesis for all-W block sums (298); (2/3)^g equidistribution; string complexity; joint entropy; tube leak rates (289), now shown width-neutral (295); base-6 interior statistics of 2ⁿ (291) |
| **D** (finite window or finite description) | weight ≤ 44 ⇒ ≤ 70 long steps (293); linear-window phase map (292); #406 weights 4–12 (12 closed in 297); co-weight ≤ 5; A_Q floors incl. 533·2ⁿ − 7099·3ᵐ = −6865 (297); base-5 weight 8 (297); (12, 19); the 2³² scan; s_min; shadow census; tube extinction on [6, 32768] (295); B₅ tube extinction (295); block-potential certificates for W ≤ 12 (298); exhaustive post-seam scan of [2¹⁰, 2³⁰) (299); co-weight ≤ 1 classification, 2^(3m+2) − 9 to m = 10¹⁰, co-weight 2/3 scans (300) |
| **Closure axis** | Cycle-sign theorem; convergent ghosts; rational ghosts 76/5 and 251/13 as periodic 6-adic rows |
| **Empty cell** | **Still empty.** The two standing aperiodic statements are unbounded-weight 2ⁿ ∈ 𝒞₃ and "every B₃,₂ relay is finite". Build 300 isolated a one-parameter slice of the second: is 4·9ᵐ − 9 ever an infinite relay? |

*Checked against the files:* each number in §1 was read from the corresponding build report, or from `MORNING_BRIEF_278_288.md` for Builds 278–288, and matches it.

---

## 5. Where everything lives (278–300)

| Build | Folder | Report |
|---|---|---|
| 278 | `coldfeed278/` | `build278.md` |
| 279 | `postnikov279/` | `build279.md` |
| 280 | `blindspot280/` | `build280.md` |
| 281 | `emptycell281/` | `build281.md` |
| 282 | `borrowlaw282/` | `build282.md` |
| 283 | `ostrowski283/` | `build283.md` |
| 284 | `complexity284/` | `build284.md` |
| 285 | `logwindow285/` | `build285.md` |
| 286 | `mahler286/` | `build286.md` |
| 287 | `lens287/` | `build287.md` |
| 288 | `rigidity288/` | `build288.md`, `MORNING_BRIEF_278_288.md` |
| 289 | `criticaltube289/` | `build289.md` |
| 290 | `dualsqueeze290/` | `build290.md` |
| 291 | `base6_291/` | `build291.md`, `MASTER_BRIEF_278_291.md` |
| 292 | `nonhomog292/` | `build292.md` |
| 293 | `tubeweld293/` | `build293.md` (tree engine `scripts/smintree293.c`) |
| 294 | `harness294/` | `build294.md`, `blindspot_harness.py`, `BLINDSPOT_CHALLENGE.md`, this file |
| 295 | `supermart295/` | `build295.md` (C lazy-age engine `scripts/agetube295.c`) |
| 296 | `padicsml296/` | `build296.md` |
| 297 | `closure297/` | `build297.md` (coset lens `scripts/kill297.py`, tail fold `scripts/tail297*.py`) |
| 298 | `fullcollatz298/` | `build298.md` (E2 cutting-plane certificate engine in `scripts/fullcollatz298.py`) |
| 299 | `postseam299/` | `build299.md` (C octave scanner `scripts/postseam299.c`) |
| 300 | `milestone300/` | `build300.md` (seam overrun scanner `scripts/naftree300.c`); this file is `harness294/MASTER_BRIEF_278_300.md` |

---

## 6. Ready-to-ship status of `harness294/`

| File | State (checked in Build 300) |
|---|---|
| `blindspot_harness.py` | `python3 -I blindspot_harness.py --selftest` → **SELFTEST PASSED** (32 checks), standard library only |
| `BLINDSPOT_CHALLENGE.md` | **resynced to Build 300**: tube empty on [6, 32768] (295), weight floor 14 and next rungs weight 14 / co-weight s = 6 (297), the 3x+1 no-go at log₂y/13 (298), the 299 scan and 1.0314 slope, and "dense-side meters are flat" (300) added to the do-not-resubmit list; pre-300 copy in `raw/BLINDSPOT_CHALLENGE_pre300.md` |
| `MASTER_BRIEF_278_300.md` | this file; supersedes 278_294, 278_296, 278_297, 278_299 (all kept on disk unchanged) |

**Final state of the empty cell after 23 builds.** Still empty. Every door that a finite or local tool can open has been mapped: sublinear potentials (any F) are dead on B₃,₂ and on 3x+1; base-6 block potentials are dead window by window; the last live potential (log₂ + bounded ψ at about one return per bit) is exactly as strong as uniform post-seam contraction, and the exact independence of return types prices it at slope 1.0314. On #406, every finite floor moved (weight ≥ 14, co-weight ≤ D − 6, A_Q ≥ 9 for all n ≥ 26, A_Q ≥ 13 on counterexamples), and unbounded weight remains the aperiodic statement no finite floor reaches.

Build 300 adds the dense side: the dual pincer on "large and dense" closes co-weight ≤ 1 except one slice, proves every run/co-weight/NAF meter flat (their 2-adic limits are the ghosts), and leaves the slice "is 4·9ᵐ − 9 ever an infinite relay?" as the sharpest one-parameter face of the empty cell. The weight meter of 293 stays the only honest monotone re-metering.
