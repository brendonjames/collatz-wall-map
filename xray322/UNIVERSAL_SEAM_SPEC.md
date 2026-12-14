# The universal seam: one object, nine instances, seven walls, four pillars

*Build 322 specification. It distils Builds 278–321. Every claim carries its status tag (PROVED, COMPUTER-ASSISTED, MEASURED, CONDITIONAL, HEURISTIC, OPEN) and the build that earned it. Every formal claim that can be run in a few seconds has a check in the companion `universal_seam.py --verify` (30 checks, standard library only). The check id is given in brackets, like this: [S1].*

**What this document is, and what it isn't.** It is a common schema. Six open problems from the campaign, plus three controls, are written on one form, and that lets the 46 barriers of the campaign catalog be sorted by which part of the form they fail to use. It is **not** a reduction of the six problems to each other: nothing here proves that solving one solves another. "One universal object" means "one shape of question", and the shape is the whole payload. The headline from every milestone still stands: **no build broke the wall, and the empty cell (a pointwise statement about one aperiodic orbit) is still empty.**

Reading time is meant to be about 20 minutes: §1 is the definition, §2 the table, §3 the walls, §4 the blueprint, §5 the one-page summary.

---

## §1. The universal object: a seam between a sliver tower and a global target

### 1.1 The four parts

An **instance** is a quadruple 𝓘 = (p, β, D, 𝒯):

1. **A place p.** A prime, and the p-adic integers ℤ_p as the world where infinite digit strings live. The real line ℝ appears as the second place: every instance has a real shadow (a "tube").
2. **An expansion rule β.** A ratio p^a/q^b with gcd(p, q) = 1. The step is "strip a digit, rescale by β". For example, on ℤ₂ with β = 8/9 a number Z has digit d = Z mod 8 and moves to (9Z − d)/8. Because 9 is a unit in ℤ₂ this is a clean shift on infinite strings. **Commensurable control:** if q is a power of p (base 4 against base 2), q is *not* a unit at p and the rule degenerates.
3. **A digit set D ⊊ {0, …, p^a − 1}.** The allowed digits. The **sliver tower** is the set of residues whose first k digits all lie in D. It's a tree in which each node has p^a (or p) children and keeps |D| of them. The **Cantor set** 𝒞_{β,D} ⊂ ℤ_p is the set of infinite branches: the strings that obey the rule forever.
4. **A global target 𝒯 ⊂ ℚ**, which is a set of numbers that exist *outside* the p-adic world:
   - **Type I, a thin orbit.** 𝒯 = {qⁿ} or {2ⁿ}, so the question is whether a power lands on the Cantor set (#406, base-5 powers).
   - **Type II, a half-line opposite the hull.** 𝒯 = ℤ_{≤ −2} (or the positive integers seen through a sign flip), while the Cantor set's real hull is a bounded interval like [0, 1]. The question is whether an honest integer on the wrong side of the real line can be a p-adic Cantor point (B₃,₂ relays, the 3/2 tubes).
   - **Type III, bounded weight.** 𝒯 = numbers of binary weight ≤ w, or "every integer, graded by weight". The question is how far a bounded-weight integer can follow the tree (excursion cone, multi-bit #406).

**The seam question.** Is 𝒞_{β,D} ∩ 𝒯 finite (or empty above a known point)?

### 1.2 Why the question is hard: the two counts

Two counts run against each other at every depth k:
- **Sliver count:** the tree keeps |D|ᵏ residues out of (p^a)ᵏ. The surviving fraction shrinks like (|D|/p^a)ᵏ. That's (2/3)ᵏ for #406, (2/8)ᵏ for the relay, (2/5)ᵏ for base 5.
- **Target count:** a Type I target puts about one candidate in each residue class per period, and a Type II target puts infinitely many integers in every class.

The chance model therefore always says "finitely many, and soon". Every exact proof has to say "none at all above X", which is a pointwise statement about one infinite string. **That gap, between "the measure of the survivors goes to zero" and "no single global number survives", is the seam.** All 46 barriers in §3 are ways a tool sees only the first half.

### 1.3 The sliver towers, explicitly

| Instance | Tower | Kept per node | Counts (depth k) | Check |
|---|---|---|---|---|
| #406 (ℤ₃) | n mod 2·3^(k−1), i.e. mod 2, 6, 18, 54, 162, …, testing the bottom k trits of 2ⁿ | 2 of 3 | 1, 2, 4, 8, 16, … = 2^(k−1) classes | [S1] (PROVED, mechanics; counts COMPUTER-ASSISTED k ≤ 6) |
| base 5 (ℤ₅) | n mod 4·5^(k−1), i.e. mod 4, 20, 100, … | 2 of 5 | 2^k classes at mod 4·5ᵏ | [S2] |
| B₃,₂ relay (ℤ₂) | y mod 8ᵏ, i.e. mod 8, 64, 512, … | 2 of 8 | exactly 2ᵏ residues run k long steps | [S3] (PROVED, 305) |
| backward odd preimages | exponent words of length k | 2 of 3 | 2ᵏ of 3ᵏ words keep off 3ℤ | [S4] |
| B₅ relay (ℤ₂) | y mod 4ᵏ | 2 of 4 | 2ᵏ | [S5] |

*Premise check (P0 of Build 322).* The brief describes the ℤ₃ tower as "mod 2, 6, 18, 54". That is right for the **moduli**: 2·3^(k−1) is the period of 2 mod 3ᵏ. The **counts** at those moduli are 1, 2, 4, 8, which are not equal to the moduli. Both are recorded.

### 1.4 The digit dictionaries (PROVED; checked)

- **Relay ⟺ base-(8/9) {0,1} digits (305).** Write Z = −(y₀ + 5)/4 ∈ ℤ₂. The B₃,₂ relay from y₀ lasts exactly (number of leading base-(8/9) digits of Z in {0,1}) + 1 long steps [D1: 18,384 seeds, 0 mismatches]. So y₀ > 0 relays forever ⟺ every digit of Z is 0 or 1. Z is a negative integer ≤ −2 on the real side, so this is Type II.
- **The two ghosts (305).** Z(−5) = 0 has digits 0^∞ (the word L^∞), and Z(−9) = 1 has digits 1^∞ (the word ℓ^∞) [D2]. They are p-adic points of the Cantor set that sit on the wrong real side: negative numbers. Every barrier in §3 that a negative or rational limit can satisfy dies on these two points.
- **The critical 3/2 relay in base (2/3) (321).** Z = −(u − 1)/2 has digit d = Z mod 2, and that digit is *always* legal: the digit set is the full alphabet {0, 1} of {0, 1} [D3]. Nothing is sliced away, which is why this instance is a **control** (C2), not an open problem.
- **B₅ in base (4/5) (295/319).** Z = −(y + 1)/2, and the relay length is (leading {0,1} digits) + 1 [D4: 16,384 seeds, 0 mismatches].

---

## §2. The instance table: six open problems, three lethal controls

| Key | Instance | Place | β | Digit set (kept) | 𝒯 | Strongest standing result | Status |
|---|---|---|---|---|---|---|---|
| **I1** | #406: 2ⁿ with base-3 digits in {0,1} | ℤ₃ | 3 | {0,1} of 3 (2 of 3) | I: {2ⁿ} | only n = 0, 2, 8 for n ≤ 10¹¹ (306); weight ≥ 16 (311), co-weight ≤ D − 8 (311), run count ≥ 4 (313), A_Q ≥ 13 on counterexamples (290) | COMPUTER-ASSISTED; all n OPEN [I1] |
| **I2** | B₃,₂ infinite positive relay | ℤ₂ | 8/9 | {0,1} of 8 (2 of 8) | II: ℤ_{≤ −2} | s_min exact to m = 78; weight ≤ 49 ⇒ ≤ 78 long steps (319); s_min → ∞ ⟺ no infinite relay (293, PROVED) | COMPUTER-ASSISTED; OPEN [I2] |
| **I3** | B₃,₂ full excursion cone | ℤ₂ | four-child return tree | stay-above cone | III: every y₀ by weight | weight ≤ 25 ⇒ drop within 95 returns for every y₀ ≥ 10 (316); every start below 2³² converges (281) | COMPUTER-ASSISTED; OPEN [I3] |
| **I4** | multi-bit #406: 2ⁱ + 2ʲ (+ 2ᵏ) ∈ 𝒞₃ | ℤ₃ | 3 | {0,1} | III: binary weight 2, 3 | 9 pairs (j ≤ 10⁵), 39 triples (k ≤ 5000) (308); weights 3, 5, 7 empty for all j, weight 4 for i ≤ 300 (318); the weight-2 identity 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ has only 10, 12, 36 for all exponents (320, PROVED) | partly PROVED; weight 4 with i ≥ 301 OPEN [I4, I5] |
| **I5** | base-5 {0,1} powers of 2 | ℤ₅ | 5 | {0,1} of 5 (2 of 5) | I: {2ⁿ} | only n = 0 for n ≤ 10¹⁰ (306); run count ≤ 3 closed (313); twin 2ⁱ + 2ʲ = 5ᵃ + 5ᵇ only 6, 130 (320, PROVED with a machine-found certificate) | COMPUTER-ASSISTED; OPEN [I6] |
| **I6** | the 3/2 half tube: real x whose orbit x·(3/2)ᵗ keeps its fractional part in [0, 1/2) | ℝ (with a ℤ₂ shadow) | 3/2 (parity word of k ↦ ⌈3k/2⌉) | "no forbidden tail" | II: real survivors | every x ∈ [1, 10¹⁰) exits within 77 steps; champion 5,328,275,054 (321); one piece per cell, exactly (321) | COMPUTER-ASSISTED; OPEN [I7] |
| **C1** | base-4 powers (commensurable control) | ℤ₂ (4 not a unit) | 4 | {0,1} | I | **INFINITE**: 4ᵐ = 2^(2m) for every m | PROVED [C1] |
| **C2** | critical 3/2 odd relay, tube gap (1/3, 2/3) | ℤ₂ and ℝ | 2/3 | {0,1} of {0,1}: full alphabet | II | **INFINITE**: every odd u ≥ 3 relays forever, and ξ(u)/4 never enters the gap; real tube exactly critical (λρ = 1) | PROVED (321) [C2] |
| **C3** | ghost completions | ℤ₂ and ℤ[t] | 8/9 | {0,1} | 𝒯 enlarged to ℤ₂ or to polynomials | **INFINITE**: −5 = 0^∞ and −9 = 1^∞ relay forever; −5 + 8ᴷt runs ≥ K long steps for every t ≥ 1 | PROVED (280, 305) [C3, D2] |

### 2.1 What each control kills

A **lethal control** is an object that passes almost every local test the open instances pass, yet has an infinite intersection. Any proof idea that doesn't fail on the control is wrong.

- **C1 (commensurable base) kills arguments that never use gcd(p, q) = 1.** Powers of 4 are base-4 {0,1} strings forever. A proof of #406 that would also "prove" 4ᵐ ∉ 𝒞₄ uses nothing about 2 versus 3. The 2/3 independence (log₂3 irrational, 2 a unit mod 3) has to enter somewhere.
- **C2 (full alphabet) kills arguments that only count width.** The (1/3, 2/3) tube for 3/2 is exactly critical (λρ = 1, the same balance as the open tubes), and its width does shrink like (2/3)ᵗ [T7]. Yet every odd integer gives an eternal survivor, because the digit set is the whole alphabet: there is no slivering at all. So "critical tube ⇒ extinct" is false as a principle, and a proof that the open tubes die must use that their digit sets are *proper*.
- **C3 (ghosts and polynomials) kills arguments that never use "integer and positive".** The ghosts −5, −9 are p-adic Cantor points, and −5 + 8ᴷt is a polynomial in t that obeys the relay rule for K steps for every positive integer t. Every ordered-ring identity, every congruence, and every p-adic analytic statement holds for them, so a proof must see that a positive integer has bounded 2-adic depth (bit length) and sits on the right side of the real line.

**The controls are the specification.** The open instances live in the narrow gap left between C1, C2 and C3: coprime bases, a proper digit set, and a target that is genuinely global (positive integers, or powers).

---

## §3. Seven impossibility theorems: what the missing theory cannot be

Each theorem groups barriers from the campaign catalog (`harness294/MASTER_BRIEF_278_322.md` §2, entries 1–47). Each names a **witness**: one explicit object that satisfies every hypothesis the tool class can check and still has the "wrong" answer. Each witness runs in `universal_seam.py` [T1–T7]. The status of each theorem is the status of its weakest component; the components are listed.

### Theorem 1. Ordered-ring and algebraic-identity impossibility

**Statement.** No argument that uses only ordered-ring algebra, polynomial identities, or generating-function repackaging can close any open instance.

**Witness.** C3's polynomial runaway −5 + 8ᴷt is affine in t for K steps and satisfies every ordered-ring axiom (280, PROVED). The evaluation test f(q) ≡ 2ⁿ mod |3 − q| is f(3) = 2ⁿ renamed whenever |f(q)| ≥ |3 − q|, which every {0,1} polynomial satisfies for |q| ≥ 2 (306, PROVED). [T1]

**Catalog entries:** 1 (ordered-ring barrier), 2 (the exit lemma and cold-feed weld: the single axiom that kills the runaway is "depth ≤ size"), 10 (pigeonhole collapse: algebra reaches only periodic objects), 13 (carry-free cellular-automaton form: 5x+1 is just as local, so locality can't separate the machines), 31 (evaluation tautology, folding), 34 (generating-function restatements are tautologies; the ×2/×3 coupling is never supplied by the packaging), 36 (periodic schedules die by the exit lemma; aperiodic ones are untouched).

**What the theory must therefore contain:** the integer weld, "a nonzero integer's 2-adic depth is at most its bit length" (entry 2). That is the only axiom in the catalog that C3 violates.

### Theorem 2. Sublinear potential impossibility

**Statement.** No potential log₂y + F(state), where the state is any finite collection of digit-local quantities, can certify descent over a window shorter than a fixed fraction of log₂y. That covers B₃,₂ (window ≤ log₂y/160), the full 3x+1 map (≤ log₂y/13), and base-6 block potentials at every block length W.

**Witness.** The two-link state-collision cycle: two seeds whose exact tank triples (S₂, v₂(y + 5), v₂(y + 9)) coincide at both ends of a forced segment, so any F cancels identically and only log₂y is left, and it goes up (292, PROVED). [T2 runs it against an arbitrary F and gets KILLED_BY_GHOST_DRAIN_-5.] On the base-6 board, the carry wrap 2^W·R_m(b) = q·6^(Lm) + R_m(s) − q forces any window potential to be ×2^W-invariant, and invariance contradicts the halving seed (312, PROVED).

**Catalog entries:** 3 (fixed-window ghost potentials: every branch recharges every ghost), 5 (cross-base digit sums), 6 (linear tank potentials below one step per bit), 7 (every 1-homogeneous potential of the tank state), 14 (edge lemma: block potentials live or die on two O(1) edges), 16 (arbitrary F on B₃,₂), 21 (arbitrary F on 3x+1, Ghost −1 drain), 22 (multiplicative blindness: clean-power seeds can't do it alone), 38 (carry wrap at every W).

**Why the ghosts drive it.** Every potential death runs a seed down a ghost's drain (−5 for B₃,₂, −1 for 3x+1). A finite-state potential cannot tell an honest integer from its ghost-truncation for the first ≈ (bit length)/3 steps (entry 25). So the window has to be linear in log y, which is Pillar 4.

### Theorem 3. Single-place analytic and congruence-sieve impossibility

**Statement.** No argument that works at one place (only ℤ₃, only ℤ₂, or only primes ≥ 5) can close an open instance. Congruences in particular can never close #406 at any even weight, or at run count 3, by themselves.

**Witness.** Repeated-exponent anchors and period-shifted ghosts: copies of a true relation (n = 8: 513 = 27 − 243 + 729) with all exponents slid by a common period, plus zero pairs +3ᵉ − 3ᵉ, satisfy every congruence any finite prime set can ask (281, 302, PROVED). [T3: a 16-prime sieve coprime to 6 is fooled at weights 4, 6, 8 by anchors at n = 2, 3, 3.] Single-place analytic statements fail because 4ᵐ = K has exactly one root m̂(K) in ℤ₃ for every Cantor K ≡ 1 mod 3: there is always a fake solution at the place (296, PROVED).

**What breaks the witness:** an *exact* valuation, not a congruence. In the (193, 257) ping-pong, 193 forces 256 | c, while the exact 2-adic valuation of the same quantity is 7, so the ghost dies (302, PROVED) [T3]. See Pillar 2.

**Catalog entries:** 4 (anchor obstruction), 20 (one-place interpolation: unique fake roots in ℤ₃ and ℤ₂), 23 (tail fold and coset lens: these work only because they read *periodic channels*, and they need the 2-adic exact valuation at the anchors), 27 (sieve ghost wall, valuation ping-pong), 37 (coset lens shopped from cyclotomic pieces), 39 (run-count closure by anchored ghosts), 44 (parity pins: mod 8 and the weight's parity are the two-place information that collapses two-bit #406).

### Theorem 4. Height and approximation-exponent impossibility

**Statement.** No general bound on heights of {2,3}-unit equations that is linear in the number of terms exists, and no approximation-exponent argument applies to relays.

**Witness.** Greedy super-increasing cascades. Because log₂3 is irrational, one can keep appending terms whose sizes are forced: K = 4 gives 58 terms with a 51-bit tail, K = 6 gives 73 terms with a 237-bit tail, so Φ(w)/w → ∞ (283 → 287, PROVED; explicitly Φ(w) ≥ 3.786(w − 93) − 1) [T4]. On the relay side, the prefix ghosts g_t satisfy q_t·|y₀ − g_t| ≥ 2^{K_t}, but that is the product formula (every number obeys it, diverging 5x+1 orbits included), and the true approximation exponent is ≈ 0.054, far below anything a height barrier could grab (304, PROVED).

**Catalog entries:** 8 (superlinear oracle heights), 15 (cycle signs and convergent ghosts: −1, −5, −17, 76/5, 251/13 sit at convergents of log₃2; heights explain the ghosts but say nothing about aperiodic orbits), 29 (prefix-ghost heights = product formula).

**Contrast, so nothing gets oversold:** heights do close *fixed-gap* equations (entry 46, Build 320: once the gap 2ʲ − 3ᵇ = d is fixed, anchor relays finish it). #406's number of terms is unbounded, and that is exactly the case where Theorem 4 bites.

### Theorem 5. Density, spectral and distinctness-averaging impossibility

**Statement.** No argument that uses only distribution statistics of the Cantor set (equidistribution, character sums with absolute values taken, spectra of carry automata, distinctness of inverse units) can close an open instance. It can only bound counts.

**Witness.** The base-3 {0,1} set is uniformly equidistributed mod 8 (and mod 2ᵏ in general, 309, PROVED) [T5: class counts mod 8 at D = 14 are 2080, 2044, 2016, 2044, 2080, 2052, 2016, 2052], so no residue statistic separates 2ⁿ from typical Cantor members. The L ↔ ℓ mirror y ↦ −14 − y conjugates the two relay letters exactly (305, PROVED) [T5], so the tree's letter coin is fair by symmetry, not by arithmetic. Every absolute-value bound on the relay partition function loses the phase that separates a positive start from the ghost word, and after the shift the ghost contributes 1 at every m (315, PROVED).

**Catalog entries:** 11 (entropy restatement is stronger than #406), 26 (unit-distinctness ceiling 0.9253; proved rate 0.925936), 30 (mirror), 35 (carry spectra λ₂ = √2 fixed by the base), 41 (phase-blind bounds dead), 45 (the weight meter cannot see the 1/7 handoff starvation; cheap-child letter is a fair coin, 49.87%), 24 (exact independence of return types: the statistics are *exactly* random, so they carry no extra information).

### Theorem 6. Dense and signed-digit meter impossibility

**Statement.** Meters that read the dense side of an integer (co-weight, number of bit runs, signed-digit weight) are flat: they cannot grow along long relays.

**Witness.** The slice 2^(3m+2) − 9 has exactly 3 bit runs and a single 0-bit for every m, yet runs a relay of at least m long steps (300, PROVED; overrun m + ℓ(4·9ᵐ − 9)). [T6 checks m ≤ 79: runs = 3, co-weight = 1, relay ≥ m.] Dense integers are truncated negative integers, and their 2-adic limits are the ghosts −5 and −9, so every dense meter is pinned near the ghosts' value: ρ_min(h) = NAF_min(h) = 3 for all h, c_min(m) = 1 for m ≥ 2.

**Catalog entries:** 25 (ghost-truncation law, flat dense meters), and the dense half of 12 (co-weight s = 0 for #406 closes by hand, but the co-weight ladder needs the lens for every further rung).

*Correction recorded in Build 322:* the first draft of check T6 asserted co-weight 2; the actual co-weight of 2^(3m+2) − 9 = 1…10111 is 1. The verifier caught it and the claim is fixed.

### Theorem 7. Measure and width impossibility on critical tubes

**Statement.** No argument that tracks only the measure or width of the surviving set (supermartingales, √W concavity, width ledgers, age lattices) can prove a critical tube is empty, because width-zero survivors cost nothing.

**Witness.** Control C2. The critical 3/2 tube with gap (1/3, 2/3) keeps exactly 8 pieces on [4, 8] for 120 steps while the total width falls like (2/3)ᵗ to 1.97·10⁻²¹ [T7]. Every odd u ≥ 3 gives an eternal width-zero survivor ξ(u)/4 (321, PROVED) [C2]. Any width argument that would prove the B₃,₂ tube empty proves this one empty too, and this one isn't.

**Catalog entries:** 9 (the (4/9, 5/9) tube and the 9/8 cascade), 19 (width-neutral age lattice: the 0.111253 leak is the bill for dying, not a drift), 32 (fresh-birth pruning: it says where records are born, not that they stop), 33 (width ledgers are almost-every instruments), 40 (constant-mass windows: the slice runs a critical heavy tail P(T > t) ≈ 115/t), 43 (survivor monotonicity pins a record to 50 digits while its lifetime is open).

### 3.8 Where every catalog entry lands

| Wall / pillar | Catalog entries |
|---|---|
| Theorem 1 (algebra) | 1, 2*, 10, 13, 31, 34, 36 |
| Theorem 2 (sublinear potentials) | 3, 5, 6, 7, 14, 16, 21, 22, 38 |
| Theorem 3 (one place, sieves) | 4, 20, 23, 27, 37, 39, 44 |
| Theorem 4 (heights) | 8, 15, 29 |
| Theorem 5 (density, spectra) | 11, 24, 26, 30, 35, 41, 45 |
| Theorem 6 (dense meters) | 25, 12 (dense half) |
| Theorem 7 (width on critical tubes) | 9, 19, 32, 33, 40, 43, 47 |
| Pillar 1 (ghost-proof weight) | 18, 28, 42, 45 (equivalence half) |
| Pillar 2 (exact valuations) | 2*, 12, 27 (ping-pong half), 46 |
| Pillar 3 (ghost phase) | 41 (positive half), 30 (shift) |
| Pillar 4 (linear horizon) | 17, 24 (threshold half) |

All 46 entries of the Build 320 catalog are placed, plus entry 47, which the Build 322 master brief adds for Build 321's full-alphabet control. Entries marked * or split appear twice because they carry both a wall and the tool that survives it. Build 321's other result is instance I6 (the half tube).

---

## §4. Four pillars: what every surviving tool has in common

These are the properties shared by the tools that *did* produce unconditional results in the campaign. They are a blueprint, not a theorem: nothing says that combining them is sufficient (OPEN). What is PROVED is that each one is *necessary* against at least one control or witness above.

### Pillar 1. Ghost-proof unsigned weight monotonicity

**What it is.** Grade positive integers by binary weight S₂(y₀). Ask for the least weight that can run m steps (s_min(m)), stay above the start for m returns (e_min(m)), or hand off h times (w_hand(h)). Each is a prefix-closed tree in which every node has finitely many children.

**Why it survives the ghosts.** A bounded-weight branch that goes on forever would freeze onto one positive integer, by the finite-branching compactness argument: infinitely many nodes, finitely many children each, so there is an infinite path. Ghosts and rational ghosts have infinite weight, so they are excluded automatically. Hence:
- s_min(m) → ∞ ⟺ no infinite positive relay (293, PROVED);
- e_min(m) → ∞ ⟺ every B₃,₂ orbit converges (303, PROVED);
- w_hand(h) → ∞ ⟺ no infinite positive relay (319, PROVED).

**Standing:** s_min exact to m = 78 (s_min(78) = 48, s_min(79) ≥ 50), COMPUTER-ASSISTED (319). [P1 recomputes w_hand(1..10) = 4 4 7 8 9 10 10 11 13 14; the ghost residues weigh 3m − 1.]

**Its limit:** every weight level closes, but the cost per level grows by a fixed factor (tree growth 1.70 per level for relays, 3.55 for excursions). A weight floor that grows is the whole problem.

### Pillar 2. Exact valuation ceilings

**What it is.** Use "p^v exactly divides X" rather than "p^v divides X". A congruence is a floor, and ghosts satisfy every floor. An exact valuation is a ceiling, and a period-shifted ghost overshoots it.

**The rules every relay proof runs on** (PROVED; [P2] checks them):
- v₂(3ⁿ − 1) = 2 + v₂(n) for even n;
- v₃(2ⁿ − 1) = 1 + v₃(n) for even n;
- v₂(9ⁿ − 1) = 3 + v₂(n);
- v₅(2ⁿ − 1) = 1 + v₅(n) when 4 | n.

**Where it won:**
- the (193, 257) ping-pong (302, 313);
- the 4-prime relay 17 → 241 → 39367 → 196831 that killed the lone A_Q equation (297);
- 19 → 41 → 193 → 257 for co-weight 7 (311);
- the all-exponent weight-2 identity: 27 → 19 → 7 for a ≥ 3, and the anchor relays (16 − 9 = 7 through 7, 73) and (32 − 27 = 5 through 19, 757) for a = 2 (320, PROVED by hand) [I5];
- the base-5 twin: 41 → 13 → 61 (320) [I6].

**Its limit:** it needs a fixed anchor (a true small solution) and a fixed number of terms. #406 has neither.

### Pillar 3. Keep the ghost phase

**What it is.** Shift the problem so that the ghost sits at zero, then keep the phase. For relays, the residue of a word W of length m is r_W = (8ᵐ − 5 + Σ σ_j A_{m,j}) mod 8ᵐ with v₂(A_{m,j}) = 2 + 3j (305, PROVED) [P3 checks every word for m ≤ 7]. In this form the ghost word has weight 0, and a positive start is a nonzero subset sum.

**Why it's necessary:** every bound that takes absolute values throws away exactly this shift, and then the ghost contributes ρ⁰ = 1 at every m (315, PROVED). The measured decay Z_m(½) ≈ 0.141·(27/32)ᵐ lives entirely in the phase (MEASURED, m ≤ 20). A bounded ratio at one ρ below ρ* would give s_min(m) ≥ 0.245m − O(1) (315, CONDITIONAL).

### Pillar 4. Linear-horizon post-seam coupling

**What it is.** Any certificate must look ahead a number of steps proportional to log₂y, because for the first ≈ (bit length)/3 steps an integer is indistinguishable from its ghost truncation (Theorem 2). Past the seam, the forced aperiodic tail of the orbit has to pay back the +0.0566·log₂y bits the free low bits can buy (292, PROVED as reformulation).

**The constant.** Return types are exactly independent with probabilities 1/2, 1/4, 1/4 (299, PROVED), with log-steps −1, log₂(3/4), log₂(9/8). The largest first-passage time among 2ᴺ seeds scales as c*·N with c* = 1/(−log₂ρ) = **1.0314078199**, θ* = 3.900765 (299, HEURISTIC asymptote; [P4] recomputes it). Exhaustively on [2¹⁰, 2³⁰), pure log₂ certifies from c = 1.05, and log₂ + ψ(y mod 8) from c = 0.90 (299, COMPUTER-ASSISTED).

**Its limit:** proving that the window c*·log₂y always suffices *is* the empty cell, re-metered (292).

### 4.5 The blueprint in one sentence

A proof that closes an open instance must (1) grade by a ghost-proof weight, (2) kill shifted copies with exact valuations, (3) keep the phase that separates positive from ghost, and (4) couple a linear horizon of free bits to the forced tail. It must also fail on C1 (use gcd(p, q) = 1), fail on C2 (use that the digit set is proper), and fail on C3 (use integer and positive). **Whether such a proof exists is OPEN.**

---

## §5. Summary table

| § | Item | Content | Status | Check |
|---|---|---|---|---|
| 1 | The object | instance 𝓘 = (p, β, D, 𝒯); seam = Cantor set ∩ global target | definition | — |
| 1 | Sliver towers | 2 of 3, 2 of 5, 2 of 8, 2 of 4 per node; counts 2ᵏ (2^(k−1) at the ℤ₃ moduli 2, 6, 18, 54) | PROVED mechanics + COMPUTER-ASSISTED counts | S1–S5 |
| 1 | Digit dictionaries | relay ⟺ base-(8/9) {0,1}; ghosts 0^∞, 1^∞; 3/2 relay full alphabet; B₅ in base (4/5) | PROVED | D1–D4 |
| 2 | Open instances | #406, B₃,₂ relay, excursion cone, multi-bit #406, base-5 powers, 3/2 half tube | OPEN (finite windows COMPUTER-ASSISTED) | I1–I7 |
| 2 | Lethal controls | commensurable base 4; critical full-alphabet 3/2 relay; ghost and polynomial completions | PROVED infinite | C1–C3 |
| 3 | Theorem 1 | algebra and identities can't see integers | PROVED | T1 |
| 3 | Theorem 2 | sublinear potentials (any F) die on ghost drains | PROVED | T2 |
| 3 | Theorem 3 | one place or congruences alone are fooled by anchors | PROVED | T3 |
| 3 | Theorem 4 | {2,3} heights superlinear; relay heights = product formula | PROVED | T4 |
| 3 | Theorem 5 | statistics are exactly uniform, mirrored, phase-blind | PROVED | T5 |
| 3 | Theorem 6 | dense meters flat (3 runs, co-weight 1, relay ≥ m) | PROVED | T6 |
| 3 | Theorem 7 | width can't kill a critical tube (C2 survives) | PROVED | T7 |
| 4 | Pillar 1 | ghost-proof weight trees; s_min exact to 78 | PROVED equivalence + COMPUTER-ASSISTED table | P1 |
| 4 | Pillar 2 | exact valuation ceilings; anchor relays | PROVED | P2, I5, I6 |
| 4 | Pillar 3 | ghost phase; subset-sum residue formula | PROVED formula; decay MEASURED; floor CONDITIONAL | P3 |
| 4 | Pillar 4 | linear horizon c* = 1.0314078199 | independence PROVED; asymptote HEURISTIC | P4 |
| — | Empty cell | a pointwise statement about one aperiodic orbit | **OPEN, still empty** | — |
