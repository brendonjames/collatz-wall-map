# The Blindspot Challenge: five rungs into the empty cell

**What this is.** A graded problem set about two questions:
- **3x+1-type descent**, on the cooled machine B₃,₂ and on 3x+1;
- **Problem #406**: is 2ⁿ written with only 0s and 1s in base 3 only finitely often?

Every rung comes with what a correct answer must contain, what a wrong one usually looks like, and how to grade it. Benchmarks below are synced to Build 345. A runnable grader for rungs 1, 4 and 5 is `blindspot_harness.py` in this folder: standard library only, run `python3 -I blindspot_harness.py --selftest`.

**Ground rules for solvers.**
- State every object exactly.
- Separate what is proved from what is computed in a range, measured, or conjectured.
- Every potential and filter you propose should be run through the harness before you claim anything.

## Definitions

- **B₃,₂** carries a state s ∈ {0, 1, 2}:
  - even y ↦ (y/2, 0);
  - odd y with s < 2 ↦ ((3y+1)/2, s+1);
  - odd y with s = 2 ↦ ((y+1)/2, 0).
- **Its return map R to state 0:**
  - y/2 (y even);
  - (3y+1)/4 (y ≡ 1, 5 mod 8);
  - **L**: (9y+5)/8 (y ≡ 3 mod 8);
  - **L′**: (9y+9)/8 (y ≡ 7 mod 8).
  - L and L′ are the *long steps*. Their fixed points are the 2-adic ghosts −5 and −9.
- **A relay** is an unbroken run of long steps. A word W ∈ {L, L′}ᵐ is run exactly by y ≡ r_W (mod 8ᵐ).
- **s_min(m)** = min over W of length m of the binary weight S₂(r_W).
- **𝒞₃** is the set of integers whose base-3 digits are all 0 or 1. **wt₃(x)** is the number of nonzero base-3 digits.

---

## Rung 1: diagnose the bug (five flawed proofs)

Each argument below is false. For each one, name the exact witness family or theorem that kills it, and give one explicit integer witness.

1. **The tropical shield.** "Φ(y) = log₂y + max(αS₂(y), βv₂(y+5), γv₂(y+9)) with suitable α, β, γ > 0 decreases over every window of 2 returns, because the max absorbs both the weight surges and the tank surges."
   - *Expected kill:* the drain 2ᴺ − 5 (log₂ rises 0.1699 per L-step while v₂(y+5) falls by 3). More generally, the state-collision cycle (Build 292) kills *every* function of (S₂, v₂(y+5), v₂(y+9)) at windows below log₂y/160.
2. **The prime cover.** "The congruences 2ⁿ ≡ Σ 3^(e_i) modulo the primes 5, 7, 13, 19, 37, 73, 109, 757 have no common solution with weight 6, so wt₃(2ⁿ) ≠ 6 for all n."
   - *Expected kill:* the repeated-exponent anchors. For example 2⁸ = 1 + 3 + 9 + 81 + 81 + 81, lifted to distinct exponents e_i + i·L, matches every prime ≥ 5 (Build 281). Only the own places 2 and 3 can separate it.
3. **The one-window drain.** "On the L-run from 2ᴺ − 5, the potential log₂y + F(S₂) drops over the first window, so the drain is harmless."
   - *Expected kill:* the drain must be *chained*. One window says nothing, and the gain of 0.0566·N appears only across ⌊N/3⌋ steps (the Build 288 repair).
4. **The linear-height oracle.** "Any non-degenerate (w+1)-term {2,3}-equation has height ≤ C·w, so a weight-w solution of 2ⁿ ∈ 𝒞₃ has n = O(w)."
   - *Expected kill:* the greedy super-increasing cascade (Build 287) builds non-degenerate equations of height Φ(w) with Φ(w)/w → ∞, using only the irrationality of log₂3. The harness checks `greedy_cascade(K, N)`.
5. **The fat dust tube.** "The set of real ξ whose (9/8)ᵗ-orbit avoids (4/9, 5/9) mod 1 has positive dimension, so infinite relays are generic."
   - *Expected kill:* the tube is critical. The expected number of children times the shrink factor is exactly 1 (λρ = (9/8)(8/9)), so its dimension is 0. It is empty on [6, 32768] (COMPUTER-ASSISTED, Builds 286, 289 and 295; record extinction 226,797). Its extinction law is G(9ξ/8) = G(ξ) − 1.

**Grading.** 1 point for each correct kill with an explicit witness. 0 points for "this is unproven".

---

## Rung 2: exact seam algebra (proofs from scratch)

**(a) The borrow law.** Prove that for every base b ≥ 2 and integer v ≥ 1, S_b((b−1)v) = (b−1)·B_b(v), where B_b counts the borrows when subtracting v from b·v. Then cut the column sum off at N columns and identify the boundary term. It vanishes for every positive integer once N passes the top digit. It is stuck at 2 − b for every negative integer (an infinite tail of (b−1)s with the borrow on). For a rational ghost it cycles forever. Explain why this boundary term, not the bulk identity, is what separates integers from ghosts.

**(b) The equivalence.** Prove that s_min(m) → ∞ if and only if no positive integer runs an infinite relay.
- *Must contain:*
  - **Forward:** a fixed integer y has r_(W[1..m]) = y for 3m > bit length.
  - **Backward:** the tree {W : S₂(r_W) ≤ K} is prefix-closed and finitely branching. If it is infinite, there is an infinite path: keep stepping into an infinite subtree. Weights along a path are monotone, so the 2-adic limit has ≤ K ones and is a positive integer.

**Grading.**
- Full marks need both directions plus the monotonicity remark.
- A proof that invokes a named compactness result without checking finite branching and prefix-closure loses half.

---

## Rung 3: quantitative seam tightening

Pick one.

**(a) Equidistribution.** Improve the proved per-trit rate for primitive multiplicative character sums over 𝒞_s.
- Build 301 cleared the original target: a real (non-integer) moment-interpolation exponent r = 2.8 plus a shifted submultiplicativity lemma proves 0.925936 per trit (was 0.9306, Builds 278–279). The measured rate is 0.793, and random would be 0.707.
- The new target is any unconditional rate strictly below 0.925936 for all large s. Bounds that only use the distinctness of the units βA⁻¹ top out near 0.9253 (Build 301, E3.5), so a winning entry must use *which* units the digit-set inverses hit (e.g. a proved Σ_A|Q(A)|² ≪ 4^k in the s = 3k − 1 split gives 0.849).
- **Build 339 cleared that target: 0.897791 per trit (PROVED, rigorous cell numerics with interval cross-check), M_s ≤ 0.6602·0.806028^⌊s/2⌋.** Above a class a mod 3^j the digit-set inverses are an exact affine copy of the digit set, so V_m ≤ V_j·T_(m−j) with T submultiplicative (T₁₀ ≤ 121367.09). The route's own ceiling is about 0.89276 (HEURISTIC).
- The new target is any unconditional rate strictly below 0.89276 for all large s: the affine-fiber sup with μ = 2 pinned cannot get there, so an entry must keep the coupling between the stretch μ = βa⁻² and the outer class a (or prove the pinned 12^k hypothesis, which gives 0.849).
- Build 342 measured a route below that ceiling: pairs with the same B₀ cancel to exactly zero inside every polynomial fiber (PROVED), and summing B₁-low digits coherently before taking absolute values gives Λ ≈ 16.38, **0.8944 per trit (MEASURED, k = 2..9, not proved)**. Pairing digit strings inside a fiber is dead (it never beats the exact identity E_k ≤ 2·24^(k−1)).

**(b) The next #406 rung.** Close the next open rung with an independently checkable certificate:
- weight 20 (weights up to 18 are closed after Build 338, so wt₃ ≥ 20), or
- co-weight s = 10 (s ≤ 9 is closed after Build 338, so wt₃(2ⁿ) ≤ D − 10), or
- run count R = 5 (R = 4 is closed after Build 337: the lone two-pair ghost equation has no solution, via a depth-10 2-adic lens legalized by 2·3^(a₃−1) | a), or
- Build 341 adds a fold floor: if 2ⁿ ∈ 𝒞₃ with n > 8 and wt₃(2ⁿ) ≤ 34, then n ≡ 8 mod 2,246,166,211,421,844,227,880 (carry-drop lemma, PROVED, plus exact class tables, COMPUTER-ASSISTED), and every deep tail is empty to weight 38. A weight-20 entry may use this; it still has to close the shallow tree.
- two-bit #406 weight 4 with i ≥ 301 (Build 318 closed i ≤ 300 and weights 3, 5, 7 for every j; Build 320 closed weight 2 for every exponent by anchor relays).

A certificate is a finite list of (pattern, modulus, surviving-residue-set) rows whose coverage of all n > 8 can be re-checked by a second program.

**Grading.**
- (a) needs a complete proof with explicit constants.
- (b) needs a certificate that the harness's planted-solution and anchor controls do not break. That means `audit_406_filter` passes and no true identity is killed.

---

## Rung 4: the first unbounded aperiodic floor

Prove any one of the following *unconditionally*, with no imported oracle about linear forms in logarithms:
- s_min(m) → ∞ on B₃,₂, at any rate, even log log m;
- wt₃(2ⁿ) → ∞;
- A_Q(W₃(2ⁿ)) → ∞, the annihilator order of the base-3 digit word of 2ⁿ.

**What the record shows (do not resubmit these):**
- **Finite levels are not enough.** Weight ≤ 49 forces ≤ 78 long steps, whatever the size (Build 319; ≤ 44 ⇒ ≤ 70 in Build 293). Full excursions too: every y₀ ≥ 10 in ℕ of weight ≤ 28 drops below itself within 106 returns, whatever the size (Builds 316, 328 and 344, floor 2³²; the tree grows about 3.33× per weight, saddle 3.552, the gap being mostly a 3/(2K) barrier correction, so weight levels never add up to all of ℕ), and e_min(m) → ∞ (minimum weight to stay above the start for m returns) is equivalent to full convergence of B₃,₂ (Build 303). The same holds on 3x+1 itself (Build 329): e_min → ∞ ⟺ every positive orbit reaches 1, given a self-contained scan to 2³⁸; every x₀ ≥ 2 with binary weight ≤ 12 drops within 1242 steps, and that is sharp (Build 345: 3.0·10¹² nodes, Emax(12) = 1241); the tree grows about 23× per weight level (saddle 28.33), and explicit certified starts show Emax(K) ≥ 20,174 at K = 150 (greedy far-bit steering, about 131–136 steps per bit against the saddle's 178). Closing more weight levels is not a Rung 4 answer. Weight floor ≥ 16 (311), co-weight ≤ D − 8 (311), runs ≥ 4 (313), A_Q ≥ 13 on counterexamples (290), A_Q(W₃(2ⁿ)) ≥ 9 for n ≥ 26 (297).
- **Handoff counts are the same cell.** w_hand(h) → ∞ (least weight of a relay word with ≥ h handoffs) is equivalent to "no infinite relay" (Build 319). The cheap child's letter is a fair coin, so handoffs cost no more weight than straight steps; a handoff floor is not easier than s_min.
- **Bounded-horizon worst-case steps on the relay partition function.** "max over prefixes of the k-step subtree weight M_k(σ; ρ) is < 1" is false for every fixed k and every ρ (Build 327, PROVED): a node whose own integer keeps relaying has a free path, and Build 300's steered slice 2^(3m+2) − 9 gives free deserts of every length. Z_m(½) → 0 is carried by averaging (uniform tilted coin, about 1.73^m paths; Build 343: the ratio is exactly ¾ + (3/8)X with X ≈ 0.25 measured and 2/3 the sharp threshold), so an entry must average over prefixes or use a horizon growing with m.
- **Fixed-gap {2,3} identities close by anchor relays** (Build 320: 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ for all exponents). That works because the gap is fixed; it does not transfer to unbounded weight.
- **Potential arguments are dead below log y.** Every F(S₂, odd tanks) is dead at windows ≤ log₂y/160 on B₃,₂ (Build 292) and at windows ≤ log₂y/13 on the full 3x+1 map (Build 298).
- **Dense-side meters are flat.** Co-weight, bit-run count and signed-binary (NAF) weight cannot grow along relays: 2^(3m+2) − 9 has 3 bit-runs and NAF weight 3 for every m, and m can be steered 2-adically so that its relay has any number of handoffs (Build 300). A "runs → ∞" floor is false, not just unproved.
- **Base-6 cell sums are dead** (Build 291).
- **Height and spectral attacks are dead.** Prefix-ghost heights obey q_t·|y₀ − g_t| ≥ 2^{K_t}, but that is the product formula, satisfied by diverging 5x+1 orbits, and the approximation exponent is about 0.054 (Build 304). The relay coin has full F₂ degree and slow ±1-character decay, the same as B₅,₂, and averages over words cannot bound the best path (Build 305).
- **{0,1}-digit form (useful, not a proof).** An infinite relay from y₀ > 0 ⟺ −(y₀+5)/4 has all base-(8/9) 2-adic digits in {0,1} (Build 305). A Rung 4 entry may use this form, but must still pass the −5/−9 control: 0^∞ and 1^∞ are legal digit strings.

**Grading.** A proof must pass the lethal controls:
- it must fail for 5x+1, whose relay tree is also critical;
- it must not "prove" that −5 or −9 are impossible, because they are real 2-adic relays;
- it must not kill base 4, where 2^(2k) = 4ᵏ is a genuine infinite family.

---

## Rung 5: full closure of the empty cell

Do one of these.

**(a) The tube.** Prove that every block [A, 2A] of the critical (4/9, 5/9) tube goes extinct, uniformly enough that no real ξ survives. This rules out infinite B₃,₂ relays.

**(b) A descent certificate.** Give a genuine descent certificate for B₃,₂ at windows of order log y: a potential Φ and window W(y) ≤ C·log₂y with Φ(R^W y) < Φ(y) for **all** y ≥ y₀, with proof.

**Necessary condition for (b).**
- It must return `PASS_IN_RANGE` from `audit_b32_potential` and must not be flagged `KILLED_BY_B5_CONTROL`.
- Build 292 proved this is equivalent to a uniform post-seam contraction: every integer's forced continuation must beat the +0.0566·log₂y that its free low bits can buy.
- Build 299 scanned [2¹⁰, 2³⁰) exhaustively (pure log₂ at c = 1 fails only at 16151; log₂ + ψ(y mod 8) certifies the whole range from c = 0.90) and showed the return types are exactly independent, which forecasts the asymptotic slope c* = 1.0314. A bounded ψ cannot move that slope.

**Grading.** A complete proof only. Passing the harness is necessary, not sufficient.

---

## Harness quick reference

| Call | Returns |
|---|---|
| `audit_b32_potential(phi, window)` | `PASS_IN_RANGE`, or `KILLED_BY_<family>` with witness y, ΔΦ and Audit-269 bucket |
| `audit_b32_potential(..., profile={})` | per-family first kill (coverage map) |
| `audit_406_filter(kill)` | `PASS_SOUND_ON_CONTROLS`, `KILLED_TRUE_MEMBER`, `KILLED_BY_BASE4_CONTROL`, or `KILLED_PLANTED_SOLUTION` |
| `audit_congruence_sieve(moduli, w)` | `KILLED_BY_ANCHOR` with a lifted witness (n, exponents), `OWN_PLACE_PRESENT`, or `ODD_WEIGHT_PARITY` |
| `check_cascade(K, N)` | asserts the super-increasing {2,3} cascade |

**Witness families in Grader A:**
- **ghost drains** (−5, −9, chained);
- **recharges** (2ᴺ − 7, −10, −18, 2ʷ(2ᴺ − 5));
- **doubling gadgets** (2^(w−1)(2ᴺ + 64(4ᵏ−1)/3 + 3));
- **L′ collapses** (2^(w−1)(2ᴺ + 2ᵏ − 1));
- **2-adic approximants** of −5, −9, −1, −17, 76/5 and 251/13;
- **the Build 292 state-collision cycle**, rebuilt for the candidate's own window;
- **s_min extremal seeds** (deepest words of the weight-capped tree, including the 194-bit, weight-44, 70-step record; Build 319's 227-bit, weight-48, 78-step record is a candidate addition, not yet in the shipped grader);
- **an exhaustive range** [2¹⁰, 2¹⁶);
- **a 5x+1 false-positive control.**

---

## Sync note, Build 356

Nothing in Builds 330–356 changes a rung of this challenge from open to closed. What moved, for a reader grading a submission:

- **Finite levels.** B₃,₂: every y₀ ≥ 10 with S₂(y₀) ≤ 28 drops within 106 returns (344, COMPUTER-ASSISTED). 3x+1: every x₀ ≥ 2 with S₂(x₀) ≤ 12 drops within 1242 steps of T (345, COMPUTER-ASSISTED, with the 2³⁸ scan of 329).
- **#406 floors.** wt₃(2ⁿ) ≥ 20, wt₃(2ⁿ) ≤ D − 10, runs₁(2ⁿ) ≥ 5 for every counterexample n > 8 (337, 338, COMPUTER-ASSISTED); weight ≤ 34 forces n ≡ 8 mod 2,246,166,211,421,844,227,880 (341).
- **Rung 3a.** 0.897791 per trit (339, PROVED); coherent fiber sums measure 0.8944 (342, MEASURED).
- **Tubes.** [122224, 122225] extinct at t = 2,364,280 (332); [454000, 454001] alive at t ≥ 1,270,000 (346); 3/2 half tube empty on [1, 10¹⁷) (334).
- **New automatic rejections** (a submission that relies on any of these is graded A, dead on arrival): skew-ring structure or its cocycle as a new invariant (347, 348: ℤ_q relabelled, ω = δS, 3x+1 ≅ 5x+1); periodic-word or ghost-shadow arguments for positive integers (349: every periodic point ≤ 0, shadow 0); adelic volume or duality counts (351, 352: volume meters); mirror-symmetric statistics (354: the unique mirror is −y − (e₀ + e₁)/(p − q)); bounded-variation transfer operators on the weight potential (355: infinite-range variation, witness −1/3).
- **Executable checks.** `xray322/universal_seam.py --verify` runs 45 checks (K1–K15 cover the skew-adic arc); `skewspec356/scripts/skew_adic.py --verify` runs 35.

---

## Sync note, Build 367

Nothing in Builds 357–367 changes a rung from open to closed. New for a grader:

- **Finite levels and certificates.** Two-bit #406 is empty at trit weights 6 and 9 for every exponent (357); three bits against three trits is exactly 13, 37, 273 (359); the 3/2 half tube is empty on [1, 10¹⁸) (360); R = 4 dies on a 7-prime two-clock certificate, and R = 5 survives the E = 3840 clock through the triple half-turn until E = 13,056 (363).
- **The relay trajectory ceiling.** Unrolling any expansive relay z ↦ (pz + d)/q gives an exact identity pᵗz₀ + Cₜ = qᵗzₜ. Its radical-height quality tends to log p/log(p²/q) and its curve discriminant ratio to 6 log p/log(p²/q): **0.9491 / 5.6947 on B₃,₂**, 0.7304 / 4.3825 on C2, 0.8782 / 5.2694 at ratio 5/4. Both are below the walls 1 and 6 for every p > q, and the ratio's value is a proved floor (364, 366).
- **The non-degenerate witness barrier.** Positive {2,3}-unit decompositions 2ⁿ = 1 + Σ 2ᵃ3ᵇ have no vanishing subsum (positivity) and use w(n) = o(n) terms (PROVED; measured w ≈ n/log n, n/w = 16.0 at n = 10⁵), so any projective proximity height bound must have C(w)/w → ∞ (365).
- **New automatic rejections** (graded A, dead on arrival):
  - a radical-height or curve-conductor inequality used as the closing step for an unbounded family (364: every growing family sits at q → 1 and eternal controls satisfy the same bounds);
  - a multi-term unit-equation or proximity bound with constants linear in the number of terms (365);
  - any invariant of the rank-2 lattice modification chain: leg support, determinant valuations, integrality, slope sign, or any function of the trajectory triples (366: every B₃,₂ orbit is a prefix of an eternal full-alphabet 9/8 twin with identical data);
  - the defect meter as a lower bound (361: it has a ceiling (8/9)^m and no floor);
  - window-plus-length potentials in any base that is not a power of 2 (362).
- **Executable checks.** `partypooper367/shtuka_gauntlet.py --verify` runs 20 checks (G1–G20: the four oracles' wins and their four blind spots) and `--audit` prints the oracle-versus-problem scorecard; `threeswitch335/scripts/verify_threeswitch.py --verify` runs 50.

---

## Sync note, Build 370

Nothing in Builds 368–370 changes a rung from open to closed. New for a grader:
- **#406 floors.** Weight 20 and co-weight 10 are closed (368): a counterexample 2ⁿ, n > 8, has wt₃ ≥ 22 one-trits and at least 11 zero-trits (wt₃ ≤ D − 11). A corrected reading of 341's node map gives ≥ 38, CONDITIONAL until Build 371 audits it.
- **Rung 3a.** Global proved rate unchanged at 0.897791 (339). New proved per-class rates: 0.885149, 0.885393, 0.891439 on ℓ = 1, ℓ ≤ 6, ℓ ≤ 7 (369). A submission claiming a uniform rate below 0.89276 must handle the 256 ridge-root classes mod 3⁸, where a μ ≡ ±2 base can occur.
- **Relay front.** s_min is exact to m = 86 on B₃,₂ and m = 110 on B₅ (370). Reject any lookahead or residue-table argument for the relay tree that indexes by z mod 8^L alone: the exact table carries the depth mod 8^(L−1) too.
- **Warm constants.** At ρ_c the warm constant equals 1/(tree overcount) to 4 digits on B₃,₂ (MEASURED, 370); it is a carry deficit, not a separate phenomenon.

## Sync note, Build 376

Builds 371–376 since the 370 note:
- 371: wt₃(2ⁿ) ≥ 46 for n > 8, and co-weight ≤ D − 34 off the 2⁸ shadow ray (COMPUTER-ASSISTED).
- 372: the nested-block pairing route has ceiling 0.89969 per trit (PROVED).
- 373: no pointwise coin bound exists; TV(z mod 32) < 0.03 ⇒ d < 1/9 (PROVED reduction, MEASURED TV).
- 374: certified 3x+1 cone floors up to Emax(151) ≥ 22,259.
- 375: the window-engine rebase bug fixed at every block size; zero-parameter age-lattice model; C = 2h₀/σ².
- 376: [454000, 454001] alive at 1,740,000 (memory-bound; hull unmoved at 2,226 digits; D₀(ξ****) = −1.2774). Holdouts 975127, 736825, 916681 and 1003432 die at 1,476,946 / 996,894 / 976,254 / 553,672, all phantoms. Pooled C(t) ≈ 34 flat over t = 1k … 400k on 116,394 fresh cells.

The blind spot is unchanged: every statistic says critical, and no proof rules out one eternal ξ.

## Sync note, Build 410 (written at Build 411)

Nothing in Builds 377–410 changes a rung from open to closed. Rung 4 and Rung 5 stand exactly as written. The current targets and the new traps for a grader are below.

**Rung 3(a), equidistribution.** The global proved rate is still 0.897791 (339). New since 376:
- 98.84% of units are PROVED below 0.89276: every β with ℓ(β) ≤ 11 gets 0.891713 per trit (403 addendum). The ceiling hides in the 2¹² classes of β mod 3¹² (1.16% of units).
- The ridge cylinder never leaks: depth is frozen under lifting and the 2 × 2 transfer is diagonal (403). A "kill shot" that pins the {0,2} phase gives a constant (1/128), not a rate, so reject it.
- Grouped pairing at any fixed bundle depth j grows at exactly √288 (406, PROVED), so it cannot beat 0.89969. 372's dip below 0.8978 was a finite-k transient. Reject any entry built on it.
- New target: any unconditional rate below 0.89276 for **all** units, including the ridge classes mod 3¹².

**Rung 3(b), the next #406 rung.** Current floors and targets:
- Weight: wt₃(2ⁿ) ≥ 48 for n > 8 (405). Target: weight 48.
- Co-weight: ≤ D − 12 globally (399 addendum, coverage walk COMPLETE), and ≤ D − 41 off the 2⁸ shadow ray (405). Target: co-weight 12 on the ray.
- Run count: R = 5 is closed except the `1110010` three-pair ghost (395). The quarter-turn arrangement is immune to every 2-adic lens at any depth (PROVED), so an entry has to kill it on odd primes. 18433 kills the all-quarter-turn family at E = 4608. The full ghost at 4608 is OPEN.
- Multi-bit:
  - Two-bit weights 1–7, 9 and 11 are closed for every pair (389), and weight 8 is closed for i ≤ 5.
  - Weight 8's survivors are *lifted twins*, which no congruence on the current board separates. Separating them needs a prime whose 3-clock carries 2²², and there is none below 10¹³.
  - Four-bit weight 3 is closed: only 39, 85, 325 and 2433 (391).
- The all-padding relay lemma (193, 257) now holds for every padding k (405). An entry may cite it.

**Rung 4 and 5, what the record now shows (do not resubmit):**
- **Real-interval arguments.** At ratio 8/9 > 1/2, the two ±2 letter images overlap and cover all of [−2, 2]. Every real number has expansions, so no real-interval argument can force a relay exit (401, Real-Shadow Overlap Wall). Every exit is 8-adic.
- **Denominators.** A relay in ℤ[1/3] exists iff one exists in ℤ (393, PROVED: each step strips two 3s). Phantoms with power-of-3 denominators buy nothing.
- **Thinness meters.** Key 2-naive scores 1/4 on the lethal controls (400): B₅ is the fatter set, and it has positive cycles. The carry tax scores 4/4. The two-time operator norm scores 3/4, failing C2 (410). An entry built on a key must report its score on C1–C4 from `key2audit400/scripts/key2_scoreboard.py`.
- **Cycle-quality oracles.** A rational cycle exists for every (L, U) with 2^L > 3^U, so no inequality on the lap triple can forbid a pair. Everything an oracle buys goes through x_min < U·2^L/(3B) (396).
- **Non-integer loops.** A loop with a non-integer periodic point costs linear seed weight per lap (390), so a loop-shadowing argument must handle the integer loops (0, 1, 7, 9 on B₃,₂).
- **Coin bounds.** The 5-bit condition is a 3-bit condition (407). TV₃ < 1/18 holds from n = 13, but no frequency block of the 8-to-5-bit operator contracts, so a measured TV is not a proof.

**Executable state.** `reposync411/scripts/run_all_verifiers411.sh` runs the seven suites (this harness, universal seam, three-switch, skew-adic, gauntlet, Key 2.0, Key 2D) for **230 / 230 PASSED**.

The blind spot is unchanged: no proof rules out one eternal ξ, and no proof rules out one sparse 2ⁿ ∈ 𝒞₃.
