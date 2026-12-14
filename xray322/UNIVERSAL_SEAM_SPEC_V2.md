# The universal seam, V2: one object, eleven instances, seven walls, four pillars, and the skew-adic form

*Build 356 specification (V2). It distils Builds 278–355; the Build 322 text is kept, and V2 adds §1.5 (the skew-adic and carry-transducer form), an updated §2 table, §3.9 (the skew-adic arc against the walls), the catalog placement of entries 48–80, §4.6 (what the arc adds to each pillar) and new §5 rows. Every claim carries its status tag (PROVED, COMPUTER-ASSISTED, MEASURED, CONDITIONAL, HEURISTIC, OPEN) and the build that earned it. Every formal claim that can be run in a few seconds has a check in the companion `universal_seam.py --verify` (45 checks, standard library only, about 3 s), given in brackets like this: [S1]. A second, arc-only verifier is `skewspec356/scripts/skew_adic.py --verify` (35 checks); its ids are written skew_adic A1 … L5. The Build 322 version is unchanged on disk as `UNIVERSAL_SEAM_SPEC.md`.*

**What this document is, and what it isn't.** It is a common schema. Six open problems from the campaign, plus three controls, are written on one form, and that lets the 46 barriers of the campaign catalog be sorted by which part of the form they fail to use. It is **not** a reduction of the six problems to each other: nothing here proves that solving one solves another. "One universal object" means "one shape of question", and the shape is the whole payload. The headline from every milestone still stands: **no build broke the wall, and the empty cell (a pointwise statement about one aperiodic orbit) is still empty.**

Reading time is meant to be about 20 minutes: §1 is the definition, §2 the table, §3 the walls, §4 the blueprint, §5 the one-page summary.

---

## §1. The universal object: a seam between a sliver tower and a global target

### 1.1 The four parts

An **instance** is a quadruple 𝓘 = (p, β, D, 𝒯):

1. **A place p.** A prime, and the p-adic integers ℤ_p as the world where infinite digit strings live. The real line ℝ appears as the second place: every instance has a real shadow (a "tube").
2. **An expansion rule β.** A ratio p^a/q^b with gcd(p, q) = 1. The step is "strip a digit, rescale by β". For example, on ℤ₂ with β = 8/9 a number Z has digit d = Z mod 8 and moves to (9Z − d)/8. Because 9 is a unit in ℤ₂ this is a clean shift on infinite strings. **Commensurable control:** if q is a power of p (base 4 against base 2), q is *not* a unit at p and the rule degenerates.
3. **A digit set D ⊊ {0, …, p^a − 1}.** The allowed digits. The **sliver tower** is the set of residues whose first k digits all lie in D. It's a tree in which each node has p^a (or p) children and keeps |D| of them. The **limit set** 𝒞_{β,D} ⊂ ℤ_p is the set of infinite branches: the strings that obey the rule forever.
4. **A global target 𝒯 ⊂ ℚ**, which is a set of numbers that exist *outside* the p-adic world:
   - **Type I, a thin orbit.** 𝒯 = {qⁿ} or {2ⁿ}, so the question is whether a power lands on the limit set (#406, base-5 powers).
   - **Type II, a half-line opposite the hull.** 𝒯 = ℤ_{≤ −2} (or the positive integers seen through a sign flip), while the limit set's real hull is a bounded interval like [0, 1]. The question is whether an honest integer on the wrong side of the real line can be a p-adic limit-set point (B₃,₂ relays, the 3/2 tubes).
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
- **The two ghosts (305).** Z(−5) = 0 has digits 0^∞ (the word L^∞), and Z(−9) = 1 has digits 1^∞ (the word ℓ^∞) [D2]. They are p-adic points of the limit set that sit on the wrong real side: negative numbers. Every barrier in §3 that a negative or rational limit can satisfy dies on these two points.
- **The critical 3/2 relay in base (2/3) (321).** Z = −(u − 1)/2 has digit d = Z mod 2, and that digit is *always* legal: the digit set is the full alphabet {0, 1} of {0, 1} [D3]. Nothing is sliced away, which is why this instance is a **control** (C2), not an open problem.
- **B₅ in base (4/5) (295/319).** Z = −(y + 1)/2, and the relay length is (leading {0,1} digits) + 1 [D4: 16,384 seeds, 0 mismatches].

---

### 1.5 The skew-adic and carry-transducer formulation (Builds 347–355; new in V2)

Builds 347–355 rebuilt every instance as one machine. It doesn't change any question. It changes the coordinates the question is asked in, and the coordinates turned out to be where the arc's permanent theorems live.

**The chart.** Fix a place q and a ratio p/q with gcd(p, q) = 1. Pick offsets e(0), …, e(q − 1) with p·r + e(r) ≡ 0 mod q for every digit r. A q-adic integer x₀ is read as the digit string

  ε_t = x_t mod q,  x_{t+1} = (p·x_t + e(ε_t))/q.

The set of all strings is the **skew ring** M̂_{p/q}. The map T_{p/q}: ℤ_q → M̂_{p/q} is the **carry transducer**: it eats the input digits of x₀ in order and emits ε_t.

1. **The transducer is triangular and bijective (PROVED, 347).** Adding Δ·qᵗ to x₀ leaves ε₀ … ε_{t−1} alone and moves ε_t by pᵗΔ, a unit mod q. So x₀ mod qⁿ ↔ (ε₀, …, ε_{n−1}) is a bijection at every n, the inverse is computed by triangular lifting, and ring operations carried across by T satisfy every axiom. The variable-slope 3x+1 chart is the same, with shift 3^(U_t)·Δ [K1; skew_adic A1–A5].
2. **It is ℤ_q in new clothes (PROVED, 347).** Agreement to n skew digits is exactly congruence mod qⁿ. Every metric or topological fact about M̂ is a fact about ℤ_q, relabelled. What's new is that the step becomes a pure shift, and the price is that addition stops being local [skew_adic A4].
3. **Every output digit is "own input digit plus a function of the past" (PROVED form; COMPUTER-ASSISTED degrees, 348/353).** ε_t = b_t ⊕ P_t(b₀, …, b_{t−1}). The function P_t has full degree t on 3x+1 and 5x+1, degree t − 1 on the ceiling 3/2 ring (the complement x ↦ −1 − x pairs inputs), and 0 on the commensurable 4/2 control. The 3-adic twin on #406 is the 2, 6, 18, 54 odometer: d_k = unit·a_{k−1} + g_k with g_k of full F₃ degree [K4, K8]. Full degree is cheap, though: the plain ceiling halving already has it, because its digits are the bits of −x (348) [skew_adic B2].
4. **Each instance is a zero-input ringdown problem (definition; 350).** A positive integer is a finite input tape followed by zeros. Once the tape is used up, the transducer keeps running on its own carry, C_t = Sᵗ(x₀ mod qᵗ), and the instance asks whether that ringdown can stay inside the target subshift forever. A record seed is a tape that buys a long ringdown; the record law κ = log(seed growth)/log(1/ρ) is 0.5 on the relay, 1 on B₅ and 1.409 on the half tube (MEASURED, 350).
5. **The double-convergent series (PROVED, 349–351).** On the ceiling 3/2 ring, k₀ + (1/3)Σ_{s<T} ε_s(2/3)ˢ = (2/3)ᵀ·k_T exactly. So the single series S(α) = (1/3)Σ ε_s(2/3)ˢ converges in **both** places: in ℝ to K(k₀) − k₀, the offset of the only possible eternal survivor of the cell, and in ℤ₂ to −k₀. The same holds for every coprime (p, q), because |q/p| < 1 in ℝ and in ℤ_q while the product of all its absolute values is 1 (the criticality identity) [K5, K6]. On a periodic word both limits are the same rational, so every ghost's real shadow is exactly 0 (349) [K2, K5]. On a positive integer the two limits are K(k₀) − k₀ and −k₀, so the defect Δ = (real sum) − (2-adic sum) is K(k₀) ≥ k₀ > 0. On every ghost it is 0. That gap is the only thing the series knows that the ghosts don't.
6. **The mirror and the bridge (PROVED, 335/354).** Each two-letter relay has exactly one affine letter-swapping symmetry, M(y) = −y − (e₀ + e₁)/(p − q): −14 − y on B₃,₂, −1 − k on the ceiling ring, −4 − y on B₅. It sends every positive integer to an integer of infinite binary weight [K9]. Centring at the mirror's fixed point (z = y + 7 on B₃,₂) turns the relay into z ↦ (9z ± 2)/8, whose real shadow lands exactly in the (4/9, 5/9) tube, edge for edge [K15].

**How each instance reads in this form.**

| Key | Ring | Input tape | Target subshift | Check |
|---|---|---|---|---|
| I1 | 3-adic exponent odometer 2, 6, 18, 54 (353) | n | every trit of 2ⁿ in {0,1} | K8 |
| I2 | M̂_{9/8} relay ring on digits {3, 7} | y₀ | relay digits forever | K9, K15 |
| I3 / I7 | variable-slope parity chart (B₃,₂ returns; 3x+1) | y₀ / x₀ | stay above the start | K13 |
| I6 | ceiling ring M̂⁺_{3/2} | k₀ | admissible words (no forbidden factor) | K1, K3, K12 |
| C1 | 4/2 ring | — | collapses: 2 prefixes at every length | K4, K6 |
| C2 | critical 3/2 relay | odd u | full alphabet, never slivers | K15 |
| C3 | any ring, periodic words | ghosts | rationals ≤ 0 with real shadow 0 | K2, K5 |

**What the formulation does not do.** It is a change of coordinates, not a reduction: nothing in Builds 347–355 proves one instance equivalent to another, and every wall of §3 reappears in skew form (§3.9). The empty cell is the same pointwise statement about one aperiodic ringdown. **OPEN.**

---

## §2. The instance table: seven open problems, four lethal controls

**Standing results through Build 355 (V2).** I7 and C4 are new rows.

| Key | Instance | Place | β | Digit set (kept) | 𝒯 | Strongest standing result (through Build 355) | Status |
|---|---|---|---|---|---|---|---|
| **I1** | #406: 2ⁿ with base-3 digits in {0,1} | ℤ₃ | 3 | {0,1} of 3 (2 of 3) | I: {2ⁿ} | only n = 0, 2, 8 for n ≤ 10¹¹ (306); **weight ≥ 20** (338), **co-weight ≤ D − 10** (338), **run count ≥ 5** (337), A_Q ≥ 13 on counterexamples (290); weight ≤ 34 forces n ≡ 8 mod 2,246,166,211,421,844,227,880 (341); in skew form the exponent is a 2, 6, 18, 54 odometer whose new trit is a unit times the new exponent digit plus a full-degree function of the past (353) | COMPUTER-ASSISTED; all n OPEN [I1, K8] |
| **I2** | B₃,₂ infinite positive relay | ℤ₂ | 8/9 | {0,1} of 8 (2 of 8) | II: ℤ_{≤ −2} | s_min exact to m = 78; weight ≤ 49 ⇒ ≤ 78 long steps (319); s_min → ∞ ⟺ no infinite relay (293, PROVED); the ρ = ½ ratio is ¾ + (3/8)·X_m with X ≈ 0.25 measured, threshold 2/3 (343); its unique affine mirror is y ↦ −14 − y (354) | COMPUTER-ASSISTED; OPEN [I2, K9] |
| **I3** | B₃,₂ full excursion cone | ℤ₂ | four-child return tree | stay-above cone | III: every y₀ by weight | **weight ≤ 28 ⇒ drop within 106 returns for every y₀ ≥ 10** (344); every start below 2³² converges (281) | COMPUTER-ASSISTED; OPEN [I3] |
| **I4** | multi-bit #406: 2ⁱ + 2ʲ (+ 2ᵏ) ∈ 𝒞₃ | ℤ₃ | 3 | {0,1} | III: binary weight 2, 3 | two-bit weight 4 is exactly {40, 768, 1056, 2304} for every exponent pair (331); three bits against two trits only 28, 82, 84, 324 (333); weight-2 identity only 10, 12, 36 (320, PROVED) | partly PROVED; two-bit weight 6 with i ≥ 301 and weight 9 OPEN [I4, I5] |
| **I5** | base-5 {0,1} powers of 2 | ℤ₅ | 5 | {0,1} of 5 (2 of 5) | I: {2ⁿ} | only n = 0 for n ≤ 10¹⁰ (306); run count ≤ 4 closed (324); twin 2ⁱ + 2ʲ = 5ᵃ + 5ᵇ only 6, 130 (320, PROVED) | COMPUTER-ASSISTED; OPEN [I6] |
| **I6** | the 3/2 half tube: real x with x·(3/2)ᵗ keeping its fractional part in [0, 1/2) | ℝ (with a ℤ₂ shadow) | 3/2 (skew word of k ↦ ⌈3k/2⌉) | admissible words (minimal forbidden 11, 10101, 1010ᵏ1 for k = 2, 3, 4) | II: real survivors | **every ξ ∈ [1, 10¹⁷) leaves** (record 137; closed tube 139 below 10¹⁶) (334); the only candidate in a cell is K(k₀) = k₀ + (1/3)Σε_t(2/3)ᵗ (349); live classes S(n) ≈ 1.5510·(3/2)ⁿ (334, 351); negative side record depth 61 at −2,747,123 (354); s_min^odd = 1, 2, 3, 4 first at m = 1, 4, 10, 22 (355) | COMPUTER-ASSISTED; OPEN [I7, K3, K12] |
| **I7** (new in V2) | the 3x+1 excursion cone, on the real map T | ℤ₂ | variable slope 1/2, 3/2 | stay-above cone | III: every x₀ by weight | every 2 ≤ x₀ < 2³⁸ drops (329); **weight ≤ 12 ⇒ drop within 1242 steps of T, for every x₀ ≥ 2** (345); e_min → ∞ ⟺ every positive orbit reaches 1 (329, PROVED given the scan) | COMPUTER-ASSISTED; OPEN [K13] |
| **C1** | base-4 powers (commensurable control) | ℤ₂ (4 not a unit) | 4 | {0,1} | I | **INFINITE**: 4ᵐ = 2^(2m) for every m; the 4/2 skew ring collapses to 2 prefixes per length | PROVED [C1, K4, K6, K14] |
| **C2** | critical 3/2 odd relay, tube gap (1/3, 2/3) | ℤ₂ and ℝ | 2/3 | {0,1} of {0,1}: full alphabet | II | **INFINITE**: every odd u ≥ 3 relays forever, and ξ(u)/4 never enters the gap; real tube exactly critical (λρ = 1) | PROVED (321) [C2, K15] |
| **C3** | ghost completions | ℤ₂ and ℤ[t] | 8/9 | {0,1} | 𝒯 enlarged to ℤ₂ or to polynomials | **INFINITE**: −5 = 0^∞ and −9 = 1^∞ relay forever; −5 + 8ᴷt runs ≥ K long steps; every periodic skew word is a rational ≤ 0 whose real shadow is exactly 0 | PROVED (280, 305, 349) [C3, D2, K2, K5] |
| **C4** (new in V2) | 5x+1 positive cycles 13, 17 | ℤ₂ | variable slope 1/2, 5/2 | stay-above cone | III | **cycles**: 5³/2⁷ < 1, so the pure cone drops them at step 7 but the floor cone at Y₀ ≤ 13 keeps them; also satisfies every difference-ring identity | PROVED (329, 354) [K10, K13] |

<details><summary>The Build 322 table, as it stood</summary>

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

</details>

### 2.1 What each control kills

A **lethal control** is an object that passes almost every local test the open instances pass, yet has an infinite intersection. Any proof idea that doesn't fail on the control is wrong.

- **C1 (commensurable base) kills arguments that never use gcd(p, q) = 1.** Powers of 4 are base-4 {0,1} strings forever. A proof of #406 that would also "prove" 4ᵐ ∉ 𝒞₄ uses nothing about 2 versus 3. The 2/3 independence (log₂3 irrational, 2 a unit mod 3) has to enter somewhere.
- **C2 (full alphabet) kills arguments that only count width.** The (1/3, 2/3) tube for 3/2 is exactly critical (λρ = 1, the same balance as the open tubes), and its width does shrink like (2/3)ᵗ [T7]. Yet every odd integer gives an eternal survivor, because the digit set is the whole alphabet: there is no slivering at all. So "critical tube ⇒ extinct" is false as a principle, and a proof that the open tubes die must use that their digit sets are *proper*.
- **C3 (ghosts and polynomials) kills arguments that never use "integer and positive".** The ghosts −5, −9 are p-adic limit-set points, and −5 + 8ᴷt is a polynomial in t that obeys the relay rule for K steps for every positive integer t. Every ordered-ring identity, every congruence, and every p-adic analytic statement holds for them, so a proof must see that a positive integer has bounded 2-adic depth (bit length) and sits on the right side of the real line.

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

**Witness.** Repeated-exponent anchors and period-shifted ghosts: copies of a true relation (n = 8: 513 = 27 − 243 + 729) with all exponents slid by a common period, plus zero pairs +3ᵉ − 3ᵉ, satisfy every congruence any finite prime set can ask (281, 302, PROVED). [T3: a 16-prime sieve coprime to 6 is fooled at weights 4, 6, 8 by anchors at n = 2, 3, 3.] Single-place analytic statements fail because 4ᵐ = K has exactly one root m̂(K) in ℤ₃ for every limit-set K ≡ 1 mod 3: there is always a fake solution at the place (296, PROVED).

**What breaks the witness:** an *exact* valuation, not a congruence. In the (193, 257) ping-pong, 193 forces 256 | c, while the exact 2-adic valuation of the same quantity is 7, so the ghost dies (302, PROVED) [T3]. See Pillar 2.

**Catalog entries:** 4 (anchor obstruction), 20 (one-place interpolation: unique fake roots in ℤ₃ and ℤ₂), 23 (tail fold and coset lens: these work only because they read *periodic channels*, and they need the 2-adic exact valuation at the anchors), 27 (sieve ghost wall, valuation ping-pong), 37 (coset lens shopped from cyclotomic pieces), 39 (run-count closure by anchored ghosts), 44 (parity pins: mod 8 and the weight's parity are the two-place information that collapses two-bit #406).

### Theorem 4. Height and approximation-exponent impossibility

**Statement.** No general bound on heights of {2,3}-unit equations that is linear in the number of terms exists, and no approximation-exponent argument applies to relays.

**Witness.** Greedy super-increasing cascades. Because log₂3 is irrational, one can keep appending terms whose sizes are forced: K = 4 gives 58 terms with a 51-bit tail, K = 6 gives 73 terms with a 237-bit tail, so Φ(w)/w → ∞ (283 → 287, PROVED; explicitly Φ(w) ≥ 3.786(w − 93) − 1) [T4]. On the relay side, the prefix ghosts g_t satisfy q_t·|y₀ − g_t| ≥ 2^{K_t}, but that is the product formula (every number obeys it, diverging 5x+1 orbits included), and the true approximation exponent is ≈ 0.054, far below anything a height barrier could grab (304, PROVED).

**Catalog entries:** 8 (superlinear oracle heights), 15 (cycle signs and convergent ghosts: −1, −5, −17, 76/5, 251/13 sit at convergents of log₃2; heights explain the ghosts but say nothing about aperiodic orbits), 29 (prefix-ghost heights = product formula).

**Contrast, so nothing gets oversold:** heights do close *fixed-gap* equations (entry 46, Build 320: once the gap 2ʲ − 3ᵇ = d is fixed, anchor relays finish it). #406's number of terms is unbounded, and that is exactly the case where Theorem 4 bites.

### Theorem 5. Density, spectral and distinctness-averaging impossibility

**Statement.** No argument that uses only distribution statistics of the limit set (equidistribution, character sums with absolute values taken, spectra of carry automata, distinctness of inverse units) can close an open instance. It can only bound counts.

**Witness.** The base-3 {0,1} set is uniformly equidistributed mod 8 (and mod 2ᵏ in general, 309, PROVED) [T5: class counts mod 8 at D = 14 are 2080, 2044, 2016, 2044, 2080, 2052, 2016, 2052], so no residue statistic separates 2ⁿ from typical limit-set members. The L ↔ ℓ mirror y ↦ −14 − y conjugates the two relay letters exactly (305, PROVED) [T5], so the tree's letter coin is fair by symmetry, not by arithmetic. Every absolute-value bound on the relay partition function loses the phase that separates a positive start from the ghost word, and after the shift the ghost contributes 1 at every m (315, PROVED).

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


**V2 extension: entries 48–80 (Builds 323–355).** The master brief numbers them in build order (`harness294/MASTER_BRIEF_278_356.md` §2). They land as follows; nothing needed a new wall.

| Wall / pillar | Entries 48–70 (323–345) | Entries 71–80 (346–355) |
|---|---|---|
| Theorem 1 (algebra) | — | 72 (347), 73 (348), 79 (354, identity half) |
| Theorem 2 (sublinear potentials) | 48 (323), 61 (336) | — |
| Theorem 3 (one place, sieves) | 49 (324), 63 (338, scaling half) | 72 (347, subshift density), 78 (353) |
| Theorem 4 (heights) | — | 76 (351) |
| Theorem 5 (density, spectra) | 51 (326), 52 (327), 64 (339), 65 (340), 67 (342) | 77 (352), 79 (354, mirror half), 80 (355) |
| Theorem 6 (dense / cheap meters) | — | 80 (355, even cores) |
| Theorem 7 (width on critical tubes) | 55 (330), 59 (334), 60 (335) | 71 (346), 75 (350, record law) |
| Pillar 1 (ghost-proof weight) | 53 (328), 54 (329), 57 (332) | 79 (354, infinite-weight mirror), 80 (355, s_min^odd) |
| Pillar 2 (exact valuations) | 50 (325), 56 (331), 58 (333), 62 (337), 63 (338), 66 (341) | 78 (353, odometer) |
| Pillar 3 (ghost phase) | 68 (343) | 74 (349, ghost shadows are 0) |
| Pillar 4 (linear horizon) | 69 (344), 70 (345) | 75 (350) |

### 3.9 The skew-adic arc graded against the seven walls (Builds 346–355; new in V2)

Every candidate tool the arc built on the skew rings was run into the walls above. Each one hit a wall that was already on the map. That is the arc's main negative result: **the new coordinates did not open a new door (PROVED for each listed tool, by its witness)**.

| Tool tried on M̂_{p/q} | What stopped it | Wall | Witness | Check |
|---|---|---|---|---|
| Transported ring structure (⊕, ⊗) as a source of new invariants | it is ℤ_q relabelled; agreement = congruence | 1 (algebra) | ring axioms carried by T; metric depends only on agreement length (347) | K1, A4 |
| Shift-defect cocycle ω(x, y) = S(x + y) − S(x) − S(y) | ω = δS is a coboundary in every ring, and 3x+1 and 5x+1 are conjugate on ℤ₂ by an isometry, so no invariant of (ℤ₂, +, S, ω) separates them (348) | 1 (algebra) | 5x+1's cycles 13, 17 are images of the 3x+1 rationals 19/101, 31/101 (348) | K10, K13 |
| Difference-ring identities in ℚ[x, e₀, e₁, …] with σ(x) = ((1 + 2e₀)x + e₀)/2 | every identity holds at every 2-adic point, so it holds on the negative cycles too | 1 (algebra) | −1, −5, −17 (11110111000), 76/5 (00111), 251/13 (11101100) on 3x+1; 13, 17 on 5x+1 (354) | K10, F3, F5 |
| Target subshifts as closed sets | closed, measure zero, and the positive integers are dense in each | 3 (one place) | prefix density of ℤ_{≥1} in every cylinder (347) | K1 |
| 3-adic mirror ring M̂_{2/3} alone | the contracting side sees only {0, −1} among integers; the #406 odometer is triangular with a linear top digit, so every digit is steerable | 3 (one place) | {0,1}-digit integers are exactly {0, −1} (353) | K8, E2 |
| Adelic lattice / product of places | criticality p^N·q^(−N)·(q/p)^N = 1: heights balance exactly, the lattice has covolume 1 and the cell count tracks the volume (351) | 4 (heights) | product formula on (3,2), (9,8), (5,4); C1 diverges 2-adically | K6 |
| Character / duality test on the ring (352) | the σ₁ statistic is a volume meter, vol ≤ σ₁² ≤ vol·#S; noise ≈ 1.04–1.29·√vol at τ = 1/3 | 5 (density, spectra) | orthogonal block-diagonal character matrix (352) | — |
| Mirror-symmetric statistics | the unique mirror −14 − y (−1 − k, −4 − y) swaps letters exactly; negatives do as well as positives (record 61 at −2,747,123 vs 59) | 5 (density, spectra) | mirror rigidity: only identity and flip (354) | K9, F1 |
| Transfer operator on the binary-weight potential | the potential has infinite-range variation, so bounded-variation operator theory has no hypothesis to stand on; the bulk decays at 27/32 and λ₁ ≈ 0.847, but the worst case is sup Lᵏ1 = max M_k, dead by 327 | 5 (density, spectra) | −1/3 has skew word 1 0^∞ and bits 1010… (355) | K11, G1, G3 |
| Even-core weight meters | 2^B has weight 1 and rides the zero word for B steps; even cores reduce to odd cores, and only s_min^odd can climb | 6 (dense / cheap meters) | depth(2^B) = B + depth(3^B) (355) | K12, D5 |
| Width and renewal on the real tubes | the piece count grows exactly as fast as the width (ρ = λ(1 − g)) and the mean piece sits on the split line q/p², so width alone cannot see extinction (346) | 7 (width) | C2 locks at 4 and 1 pieces with W/N = 1/3 (346); full alphabet never slivers (321) | K15, L1 |
| Transducer degree as a hardness meter | full degree is cheap: the ceiling halving has it | 7 / 5 | g_t = OR(b₀…b_{t−1}) (348) | K4, B2 |

**Catalog placement of the arc.** The master brief's entries 71–80 (Builds 346–355) land as: Wall 1 ← 347, 348, 354 (identity half); Wall 3 ← 347 (subshift density), 353; Wall 4 ← 351; Wall 5 ← 352, 354 (mirror half), 355; Wall 6 ← 355 (even cores); Wall 7 ← 346, 350 (record law). Pillar halves are in §4.6.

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


### 4.6 What the skew-adic arc adds to each pillar (new in V2)

The arc's positive content is four mechanisms, one per pillar. None of them is a proof of anything open; each is a structural fact that a working proof would have to respect.

| Pillar | Skew-adic mechanism | Status | Check |
|---|---|---|---|
| **1. Ghost-proof weight** | Finite binary weight S₂ < ∞ breaks the mirror: M(y) = −14 − y sends every positive integer to infinite weight, so a weight meter is the one statistic the mirror can't symmetrize. The half-tube version is s_min^odd(m) = 1, 2, 3, 4 first at m = 1, 4, 10, 22 (MEASURED), and s_min^odd → ∞ ⟹ no positive survivor (PROVED). | PROVED mechanism; growth MEASURED | K9, K12, G2 |
| **2. Exact valuation ceilings** | The 3-adic triangular lifting of the #406 odometer: raising the new exponent digit multiplies 2ⁿ by (1 + c·3ᵏ)ˢ, so the new trit moves linearly with a unit coefficient (PROVED, 353). The carry-drop lemma (341) is the same mechanism folded mod 3^L − 1. | PROVED | K8, E4 |
| **3. Keep the ghost phase** | Physical carry space keeps the shift: the double series gives defect Δ = K(k₀) > 0 on every positive integer and exactly 0 on every periodic ghost, and the real shadow of the centred relay lands edge for edge in the tube. | PROVED | K5, K15, D3 |
| **4. Linear horizon** | The transducer's top-degree term forces a linear ringdown horizon: a tape of n digits buys a ringdown of about κ·n steps before the carry alone decides (record law κ = 0.5, 1, 1.409, MEASURED, 350); the #406 odometer buys about 2.71 trits per tape trit (353). | form PROVED; rates MEASURED | K4 |

---

## §5. Summary table

| § | Item | Content | Status | Check |
|---|---|---|---|---|
| 1 | The object | instance 𝓘 = (p, β, D, 𝒯); seam = limit set ∩ global target | definition | — |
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
| 1.5 | Skew-adic form | every instance = zero-input ringdown of a coprime triangular carry transducer T_{p/q}: ℤ_q → M̂_{p/q}, plus the series S(α) converging in ℝ × ℤ_q | PROVED (form); a change of coordinates, not a reduction | K1–K8 |
| 1.5 | Transducer degree | ε_t = b_t ⊕ P_t; deg P_t = t (3x+1), t − 1 (ceiling 3/2), 0 (4/2); #406 odometer degrees 2, 3, 5, 7 | PROVED form + COMPUTER-ASSISTED degrees | K4, K8 |
| 1.5 | Double series and ghosts | (1/3)Σε(2/3)ˢ → K(k₀) − k₀ in ℝ, → −k₀ in ℤ₂; every periodic ghost shadows ξ = 0 | PROVED | K2, K5 |
| 2 | I7, C4 (new) | 3x+1 excursion cone (weight ≤ 12 ⇒ drop within 1242 steps); 5x+1 cycles 13, 17 as the cone's lethal control | COMPUTER-ASSISTED / PROVED | K13 |
| 3.9 | Skew-adic tools vs walls | 12 tools, each stopped by an existing wall (1, 3, 4, 5, 6, 7) | PROVED by witness | K1, K6, K9–K12, K14, K15 |
| 4.6 | Skew-adic pillar mechanisms | infinite-weight mirror (1); linear top odometer digit (2); defect Δ = K(k₀) > 0 vs 0 on ghosts (3); top-degree ringdown horizon (4) | PROVED mechanisms; rates MEASURED | K4, K5, K8, K9, K12, K15 |
| — | Verifier | `universal_seam.py --verify`: 45 of 45 checks, about 3 s, standard library only | — | S1–P4, K1–K15 |
| — | Empty cell | a pointwise statement about one aperiodic orbit (in skew form: one aperiodic ringdown) | **OPEN, still empty** | — |
