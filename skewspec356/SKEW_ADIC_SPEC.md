# The skew-adic number systems: a one-page specification (Builds 347–356)

*Build 356. Every statement carries its tag and the build that earned it. Check ids refer to `xray322/universal_seam.py --verify` (K1–K15) and to `skewspec356/scripts/skew_adic.py --verify` (A1–L5). Both are standard library only and run in a few seconds.*

## 1. The object

Fix a place q, a ratio p/q with gcd(p, q) = 1, and offsets e(0), …, e(q − 1) with p·r + e(r) ≡ 0 mod q. Read a q-adic integer x₀ as

  ε_t = x_t mod q,  x_{t+1} = (p·x_t + e(ε_t))/q.

The strings form the **skew ring** M̂_{p/q}, and x₀ ↦ (ε_t) is the **carry transducer** T_{p/q}.

| Ring | p/q | offsets | what it is |
|---|---|---|---|
| ceiling ring M̂⁺_{3/2} | 3/2 | 0, 1 | x ↦ ⌈3x/2⌉, the half-tube integer engine |
| 3x+1 chart | 1/2 and 3/2 | variable slope | parity word of x/2, (3x + 1)/2 |
| relay ring M̂_{9/8} | 9/8 | 0, 7, 6, 5, 4, 3, 2, 9 | B₃,₂ relay on the digits {3, 7} |
| B₅ ring M̂_{5/4} | 5/4 | 0, 3, 2, 1 | B₅ relay on {1, 3} |
| 3-adic mirror M̂_{2/3} | 2/3 on ℤ₃ | τ = 2x mod 3, x ↦ (2x − τ)/3 | the ceiling ring run backward |
| control 4/2 | 4/2 | 0, 0 | commensurable: collapses |

## 2. Structure theorems

1. **Flip lemma and bijection (PROVED, 347).** Adding Δqᵗ fixes ε₀..ε_{t−1} and moves ε_t by pᵗΔ. So ℤ/qⁿ ↔ {0..q−1}ⁿ is a bijection with a triangular inverse, also on the variable-slope 3x+1 chart. The 4/2 ring has 2 prefixes per length. [K1, A1, A2, A3, A5]
2. **Same space, new coordinates (PROVED, 347).** n-digit agreement ⟺ congruence mod qⁿ. The transported ring satisfies every axiom, ⊕ is an isometry, and the shift stretches by exactly p/q. Every metric fact is a ℤ_q fact. [K1, A4]
3. **Normal form (PROVED form, COMPUTER-ASSISTED degrees, 348).** ε_t = b_t ⊕ P_t(b₀..b_{t−1}). deg P_t = t on 3x+1 and 5x+1 (t ≥ 2), t − 1 on the ceiling ring (the complement x ↦ −1 − x pairs inputs), 0 on 4/2. The ceiling halving already has full degree, so degree is not hardness. [K4, B1, B2]
4. **Cocycle no-go (PROVED, 348).** ω(x, y) = S(x + y) − S(x) − S(y) = δS is a coboundary in every ring, and 3x+1 and 5x+1 are conjugate on ℤ₂ by an isometry. [K10]
5. **Periodic points (PROVED, 349).** Periodic ⟹ rational, x(W) = N/(q^K − P); sign x(W) = sign(q^K − P); every constant-slope periodic point lies in [−e_max/(p − q), 0]: [−1, 0], [−9, 0], [−3, 0]. The converse fails: 1, 2, 7, 1/3, 5/7 are aperiodic in the ceiling ring. Example: (100)^∞ = −9/19. [K2, C1, C2]
6. **Ghost shadows are zero (PROVED, 349).** On the ceiling ring, x(W) + δ(W) = 0 with δ(W) = (1/3)Σε_t(2/3)ᵗ. [K5]
7. **The double series (PROVED, 349–351).** k₀ + (1/3)Σ_{s<T}ε_s(2/3)ˢ = (2/3)ᵀk_T exactly, so the series tends to K(k₀) − k₀ in ℝ and to −k₀ in ℤ₂. The only possible eternal half-tube point of the cell [k₀, k₀ + 1) is K(k₀). [K3, K5, D3]
8. **Criticality (PROVED, 351/352).** |q/p| < 1 in ℝ and in ℤ_q, and the product of all absolute values of (q/p)ᴺ is 1. C1 = (4, 2) has |1/2|₂ = 2 and diverges. [K6]
9. **Ringdown = orbit (PROVED, 350).** C_t = Sᵗ(x₀ mod qᵗ); after a finite tape the transducer runs on its carry alone. Record law κ = 0.5 / 1 / 1.409 on relay / B₅ / half tube (MEASURED).
10. **The 3-adic mirror (PROVED, 353).** Integers with every mirror digit in {0,1} are exactly {0, −1}. The ceiling ring's periodic point x(W) has word W^∞ in ℤ₂ and (reversed W)^∞ in ℤ₃. The #406 exponent n = r₀ + 2Σa_j3ʲ is a triangular odometer whose new trit is unit·a_{k−1} + g_k with g_k of full F₃ degree (degrees COMPUTER-ASSISTED to k = 8). [K8, E1–E4]
11. **Mirrors (PROVED, 354).** The unique affine letter swap is M(y) = −y − (e₀ + e₁)/(p − q): −14 − y on B₃,₂, −1 − k on the ceiling ring, −4 − y on B₅; B₅,₂ gets −6/17 − y, which leaves ℤ. Only identity and flip are rigid. 3x+1 has none. M sends every positive integer to infinite binary weight. [K9, F1, F2, F4]
12. **Difference ring (PROVED, 354).** In ℚ[x, e₀, e₁, …] with σ(x) = ((1 + 2e₀)x + e₀)/2, every identity holds at every 2-adic point, including the cycles −1, −5, −17 (11110111000), 76/5 (00111), 251/13 (11101100) and the 5x+1 cycles 13, 17. [K10, F3, F5]
13. **Weight potential (PROVED, 355).** Infinite-range variation: −1/3 has skew word 1 0^∞ and bits 1010…. sup Lᵏ1 = max M_k (dead by 327). Even cores 2ᴮ ride B free zeros, so s_min^odd → ∞ ⟹ no positive survivor. [K11, K12, G1–G3]

## 3. The half tube in skew form

A cell [k₀, k₀ + 1) survives t steps iff every tail of its skew word satisfies (1/3)Σ_{s≥t}ε_s(2/3)^(s−t) < 1/2 (PROVED, 334/349). Minimal forbidden words to length 8 are 11, 10101, 101001, 1010001, 10100001 (COMPUTER-ASSISTED) [K3, D1]. Live classes S(n) ≈ 1.5510·(3/2)ⁿ (MEASURED; exact to n = 39 in 351) [D2]. Every ξ ∈ [1, 10¹⁷) leaves (334, COMPUTER-ASSISTED). s_min^odd(m) = 1, 2, 3, 4 first at m = 1, 4, 10, 22 (MEASURED) [K12, G2]. Negative side: record depth 61 at −2,747,123 (354).

## 4. Lethal controls, as run

| Control | Result | Check |
|---|---|---|
| C1, 4/2 and base 4 | 2 prefixes per length; 4ᵐ ∈ {0,1}-digit set for every m; window sums survive at rank 0 | A3, L3, K14 |
| C2, critical 3/2 relay | full alphabet; every odd u ≥ 3 relays forever | L1, K15 |
| C3, ghosts and completions | −5 = L^∞, −9 = l^∞; −5 + 8ᴷt runs ≥ K steps; ghosts shadow 0 | L2, K2, K5 |
| 5x+1 cycles 13, 17 | 5³ < 2⁷: pure cone drops them at step 7, floor cone keeps them | L4, K13 |
| B₅ | 2ᵐ of 4ᵐ residues relay m steps; positive 4-cycles | L5, C4 |

## 5. What this does not do

The skew form is a change of coordinates, not a reduction. Every new tool built on it (cocycles, lattices, duality, mirrors, transfer operators) was stopped by one of the seven walls of `xray322/UNIVERSAL_SEAM_SPEC_V2.md` §3 (graded in §3.9 there). Whether some positive integer's ringdown stays in its target forever is **OPEN** for every open instance.
