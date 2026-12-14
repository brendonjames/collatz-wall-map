# Campaign document: Builds 278–318, the 41-build campaign

This brief is built from the reports on disk. For Builds 278–300 it carries forward `MASTER_BRIEF_278_300.md`, which was assembled from `build278.md` … `build300.md` and checked against each file. For 301–309 it reads `postnikov301/build301.md`, `carrydeficit302/build302.md`, `excursion303/build303.md`, `wronskian304/build304.md`, `walshcoin305/build305.md`, `baseswitch306/build306.md`, `lockstep307/build307.md`, `mahlerfunc308/build308.md`, `spectral309/build309.md` `clockchain310/build310.md`, `cosetsieve311/build311.md`, `carrymix312/build312.md`, `runthree313/build313.md`, `seamslice314/build314.md`, `cantor89_315/build315.md`, `tightcone316/build316.md`, `holdout317/build317.md` and `twobit318/build318.md` directly. All 41 reports are on disk (§5). It supersedes `MASTER_BRIEF_278_316.md`, `MASTER_BRIEF_278_314.md`, `MASTER_BRIEF_278_312.md`, `MASTER_BRIEF_278_310.md`, `MASTER_BRIEF_278_309.md`, `MASTER_BRIEF_278_306.md` and every earlier master brief; those are kept on disk unchanged.

Every line carries its status tag and the build that earned it.

**The headline is the same as at 288, 300, 303, 306, 309 and 310: no build broke the wall.** (Checked again at 312, 314, 316 and 318.) Audit 269's empty cell is a pointwise forward statement about an aperiodic orbit, and it is still empty. What moved:
- three #406 floors went up, and one new ceiling appeared; Build 297 then closed weight 12 outright (wt₃ ≥ 14), killed the lone A_Q equation, and pushed the co-weight ceiling to D − 6;
- the real relay tube is now empty up to 32768 (record extinction 226,797, Build 295), and the "leak" was shown to be a consequence of extinction, not its cause;
- three more potential families are provably dead;
- Builds 301–303 added: a proved Rung 3a rate of 0.925936 per trit (301), a fourth #406 axis (run count, R ≥ 3, plus the congruence-sieve ghost wall and a valuation ping-pong that breaks one ghost family, 302), and the full-excursion weight tree on B₃,₂ (weight ≤ 23 ⇒ drop within 85 returns, at any size, 303).
- Builds 304–306 added: the prefix-ghost Wronskian and an exact gcd law, with the ghost-height bound identified as the product formula and the Diophantine exponent corrected to 0.054 (304); the base-(8/9) {0,1}-Cantor form of the relay problem, putting it beside #406's 3-adic Cantor form, plus the L ↔ L′ mirror y ↦ −14 − y that explains the uniform tree coin (305); and the #406 census pushed to n ≤ 10¹¹, with base-switching evaluations and cyclotomic folding shown toothless (306).
- Builds 307–309 added: the fresh-birth pruning theorem for the tube (only the unit cells [9k+4, 9k+5] can set records) and a sweep of (32768, 262144] that left one record cell [122224, 122225] alive past t = 300,000 (307); the "3× lockstep" traced to cascade copies inside octave blocks, √W shown to be an almost-every instrument (307); multi-bit #406 catalogs and the weight-2 identity 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ closed below 10¹⁵³¹ (308); and the exact spectrum of the ×2ᵏ carry automata with uniform mod-2ᵏ equidistribution of 𝒞₃ (309).
- Build 310 closed the loop on the ghost clock: every multi-handoff relay obeys an exact ping-pong law (cofactors alternate 7, 1, 7, 1 mod 8; run k+1 has length v₂(9^(m_k)u_k ± 1)/3), each handoff survives with 2-adic probability exactly 1/7, and no eventually periodic schedule can carry a positive integer.
- Build 311 let the coset lens off the leash: co-weight s = 6 and s = 7 closed (wt₃(2ⁿ) ≤ D − 8; s = 7's last survivor was 2⁸ itself with padding zeros, killed off-anchor by the relay 19 → 41 → 193 → 257), and #406 weight 14 closed (wt₃(2ⁿ) ≥ 16) with a j mod 432 tail fold plus 86 certificates. The cyclotomic catalog's deepest 2-clock is at d = 108 (3¹⁸), not at d = 144/216/432.
- Build 312 killed pure window potentials on the base-6 board **for every W and every window radius**: the carry-wrap identity 2^W·R_m(b) = q·6^(Lm) + R_m(s) − q turns any halving seed into "Ψ is ×2^W-invariant", and invariance contradicts the same seed. Pure K1/K2/K2L/K3L are therefore dead on every machine that halves exactly; the only thing a cell count λ·D₆ can add is size, so K_rL collapses to λ·D₆, which is PROVED dead on 3x+1 and B₃,₂ and valid on the wire and the B₃ control.
- Build 313 closed #406 run count R = 3 (runs₁(2ⁿ) ≥ 4): a 31-node trit tree with the coset lens from Build 311's 41 cyclotomic primes, one fold of the all-ones ray onto b₁ mod 432, and the PROVED (193, 257) ping-pong for the lone n = 8 ray; independently re-verified; base-5 {0,1} R ≤ 3 closed as a control; R = 4 OPEN.
- Build 314 threw the other empty-cell filters at Build 300's slice 4·9ᵐ − 9: the real-tube relaxation of each slice integer is one piece of width 4/9 for every m, and running it exactly for every m ≤ 2000 gives extinction times with no trend in m but a critical heavy tail, P(T > t) ≈ 115/t (median 181 steps, 58 of 2000 still alive at t = 4000). Binary weight ≤ 44 only for m ≤ 29 (S₂/m → log₂9/2 = 1.585), full B₃,₂ convergence for every m ≤ 20,000 and the overrun records up to m = 1,384,767 (4.4 M bits). The s = 3k − 1 quadratic split's Q·G anti-correlation is real but partial: no asymptotic gain over 0.925936.
- Build 315 wrote the relay partition function Z_m(ρ) = Σ_(r∈R_m) ρ^(S₂(r)) as an exact double-product Fourier sum and proved every phase-blind (triangle) bound dead: shifting the ghost word to 0 gives T_m ≥ 1. Measured, Z_m(½) tracks its DC term (27/32)ᵐ with a steady ratio 0.141 (m ≤ 20); a bounded ratio at one ρ < ρ* would give s_min(m) ≥ 0.245m − O(1) (CONDITIONAL). A planted positive ghost makes the ratio blow up, so the constant ratio is the signature of no bounded-weight relays.
- Build 316 dropped Build 303's cone floor from 64 to 2³² (allowed by Build 281's exhaustive scan). Slopes become −1, −0.4150375, +0.1699250, +0.1699250, and the 2³² cone equals the pure cone 3^U ≥ 2^K node for node for every node with ≤ 75,234 consumed bits (PROVED by the one-sided gap of log₂3). Multi-core C exhausted weight ≤ 25: 26746599660 nodes, Emax(25) = 94; at weight 23 the tree shrank from 6.36·10⁹ to 2.43·10⁹ nodes and Emax from 84 to 79. **Every y₀ ≥ 10 in ℕ with S₂(y₀) ≤ 25 drops below itself within 95 returns** (COMPUTER-ASSISTED). The saddle min_θ Ψ(x*, θ) = 1 gives tree growth 1/x* = 3.5524196 (measured ratio climbing 3.17 → 3.31 by K = 23) and a first-moment excursion price c_e* = 0.18383 bits/return (HEURISTIC).
- Build 317 re-ran the record cell [122224, 122225] with exact sub-cell sharding (bit-identical to the old engine on [4171, 4172]): it is alive at t = 460,050 with about 22,500 pieces, and every survivor sits at one point, ξ\*\*\* = 122224.97347769538395863611086105499694769683232892… (50 digits, fixed by survivor monotonicity). The fresh-birth theorem generalizes to any critical tube (cells [pk + a, pk + a + 1]); B₅ is extinct on [4, 4096] (record 8,377) with records to 172,494 below 108,253. Record survivors wander uniformly: no ghost hugging.
- Build 318 classified two-bit #406, 2ⁱ + 2ʲ ∈ 𝒞₃, by ternary weight with a new self-contained lens engine. Odd weight forces i = 0 and every exponent ≥ 1 (PROVED); weight 4 forces i ∈ {1, 2} unless exactly two exponents are odd, and then i ≥ 3 (PROVED, mod 8). **Weights 3, 5 and 7 are empty for every j (COMPUTER-ASSISTED)**; weight 4 is exactly {40, 768, 1056, 2304} for every j whenever i ≤ 300. Open: weight 4 with two free exponents i ≥ 301 (a two-variable family; the 2-adic side alone never closes it).
- Build 300 aimed the dual pincer at "large and dense" and found that dense integers are truncated negative integers: only the ghosts −5 and −9 can make them binge, co-weight ≤ 1 closes except the single slice 2^(3m+2) − 9, and every dense-side meter (co-weight, bit-runs, NAF) is PROVED flat.

---

## 0. The campaign by type

**(A) Meta no-gos: doors closed for a whole class of tools.** Ordered-ring barrier (280); fixed-window ghost potentials (281); anchor obstruction for sieves at primes ≥ 5 (281); cross-base digit sums (282); linear / homogeneous / 4-ray potentials (285, 288); {2,3} oracle superlinear heights (283 → 287); entropy as a way around #406 (288); base-6 edge lemma and block sums (291, 298); arbitrary-F sublinear potentials on B₃,₂ (292) and on 3x+1 (298); multiplicative blindness (298); one-place interpolation (296); flat dense meters (300); unit-distinctness ceiling 0.9253 (301); congruence-sieve ghost wall (302); prefix-ghost heights = product formula (304); spectral attacks on s_min (305); evaluation tautology and folding (306); width ledgers / √W are almost-every instruments (307); generating-function repackaging (308); carry spectra fixed by the base (309); pure base-6 window potentials at every W and radius, by the carry wrap (312).

**(B) Exact equivalences: the empty cell re-metered.** Post-seam contraction ⟺ log₂ certification at window c·log y (292); s_min → ∞ ⟺ no infinite relay (293); e_min → ∞ ⟺ full B₃,₂ convergence (303); infinite relay ⟺ a negative integer ≤ −2 in the 2-adic base-(8/9) {0,1} Cantor set (305); infinite relay ⟹ a real ξ in the critical (4/9, 5/9) tube (286/289); infinite relay ⟺ an aperiodic ping-pong chain of moving 2-adic clock targets (310).

**(C) Unconditional slices closed (all n or all sizes).** #406: weight ≥ 16, co-weight ≤ D − 8, run count R ≥ 4, A_Q ≥ 9 on 2ⁿ (n ≥ 26) and ≥ 13 on counterexamples, run count R ≥ 3, census to n ≤ 10¹¹, two-bit weights 3, 5, 7 empty and weight 4 = {40, 768, 1056, 2304} for i ≤ 300 at every j (318), multi-bit catalogs (j ≤ 10⁵, k ≤ 5000), weight-2 identity below 10¹⁵³¹. B₃,₂: weight ≤ 44 ⇒ ≤ 70 long steps; weight ≤ 25 ⇒ drop within 95 returns for every y₀ ≥ 10 (316; was weight ≤ 23, 85 returns, y₀ ≥ 64 in 303); co-weight ≤ 1 except one slice; tube empty on [6, 262144] except the open record cell [122224, 122225]; every start below 2³² converges; exhaustive [2¹⁰, 2³⁰) post-seam scan.

---

## 1. Master benchmark table

| Benchmark | Before 278 | After 288 | **After 318** | Status |
|---|---|---|---|---|
| Collatz loop floor | 10,781,274 ups | unchanged | **unchanged** (the floor is the convergent numerator of log₃2, 283) | — |
| (12, 19) cycles | open | none (all 50,388 words, 283) | unchanged | COMPUTER-ASSISTED |
| #406 count | ≤ 2N^(log₃2) | unchanged | unchanged | PROVED |
| **#406 weight floor** (1-trits in a counterexample 2ⁿ ∈ 𝒞₃, n > 8) | ≥ 4 | ≥ 12 | **≥ 16: weight 14 closed (311): empty tail folded onto j mod 432 for j ≥ 21, dead on all 432 residues; 86 certificates below the tail, full coverage walk with 0 uncovered branches; the relaxed copies of 2²⁰, 2²⁴, 2²⁶ die one 2-digit past their anchors.** Weight 12 closed in 297 (j mod 144, 198 certificates) | COMPUTER-ASSISTED |
| **#406 co-weight ceiling** (wt₃(2ⁿ) vs the trit count D) | none | none | **wt₃(2ⁿ) ≤ D − 8 for n > 8** (s = 0 by hand; s ≤ 4 in 290; s = 5 in 297; **s = 6 in 121 s and s = 7 by the zero-lift coset lens at L = 144, with the lone s = 7 survivor = 2⁸ padded to D = 11, killed off-anchor by the PROVED relay 19 → 41 → 193 → 257** (311)) | PROVED (s = 0) + COMPUTER-ASSISTED |
| **Annihilator floor on counterexamples** | — | A_Q ≥ 11 | **A_Q ≥ 13** (orders 11 and 12 closed, 290); zero-gap wake-up lemma min(G+1, B+T) ≤ A_Q(1^B 0^G 1^T) ≤ B+T (302) | COMPUTER-ASSISTED + PROVED |
| **#406 run-count floor R** (blocks of 1-trits; 4th axis, independent of w, s, A_Q) | — | — | **R ≥ 4 for n > 8** (313): run identity 2ⁿ⁺¹ + 1 = Σ3^(b_r) − Σ3^(a_r) (PROVED, 302); R = 1 by hand, R = 2 by the signed sieve (302); **R = 3 closed by the coset lens (41 cyclotomic primes, stages 72 → 144 → 432), a 31-node tree, the all-ones ray folded mod 432 (all 432 residues dead), and the PROVED (193, 257) ping-pong on the n = 8 ray; independent verifier agrees; all 30 of 302's leaves settled**; base-5 {0,1}: R ≤ 3 closed (control); R = 4 OPEN | PROVED + COMPUTER-ASSISTED |
| **#406 direct scan** | n ≤ 5000 | n ≤ 5000 | **no 2ⁿ ∈ 𝒞₃ with 8 < n ≤ 10¹¹** (exact bottom-window filter mod 3³⁹, 10,236 window survivors re-checked mod 3⁴⁰⁰; record near-miss n = 56,470,544,504, 2-free for 62 bottom trits, matching ln N/ln 1.5); base 5 {0,1}: only n = 0 up to 10¹⁰ (302 → 306) | COMPUTER-ASSISTED |
| **Multi-bit #406** (binary weight 2, 3) | — | — | **2ⁱ + 2ʲ ∈ 𝒞₃: exactly 9 solutions for j ≤ 100,000, largest 2⁸ + 2¹¹; 2ⁱ + 2ʲ + 2ᵏ ∈ 𝒞₃: exactly 39 for k ≤ 5000, largest 2⁸ + 2¹⁴ + 2¹⁹; base 5: 4 pairs, 6 triples; chance model 10.1 / 34.8 vs 9 / 39 found** (308) | COMPUTER-ASSISTED. **318: by ternary weight, for ALL j: weight 1 = {3, 9}, weight 2 = {10, 12, 36} (to 10¹⁵³¹, 308), weights 3, 5, 7 empty, weight 4 = {40, 768, 1056, 2304} whenever i ≤ 300 (COMPUTER-ASSISTED, lens engine with planted controls); open: weight 4, i ≥ 301** |
| **Weight-2 identity** 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ | — | — | **i ∈ {1,2}, a = 0 or 1 + v₃(j − i) (PROVED); only 2+8, 4+8, 4+32 for all j < 10¹⁵³¹ via 2,998 exact partial quotients of log₂3; all j OPEN** (308) | PROVED + COMPUTER-ASSISTED |
| **Mod-2ᵏ equidistribution of 𝒞₃** (dual of (2/3)^g) | — | — | **count of 𝒞₃ ∩ [0, 3ᴰ) in each class mod 2ᵏ = 2^(D−k)(1 + o(1)) uniformly for 2^(k−2) ≲ D; one-period cosine product exactly 2^(1/2 − 2^(L−2)); thinning κ_k = \|𝒞₃ ∩ [0, 2ᵏ)\|/2ᵏ exactly; ×2ᵏ carry automaton has χ = x(x−2)(x²−2)∏(x^(2^(L−1)) + 2), so \|λ₂\| = √2 for every k ≥ 2** (309) | PROVED |
| **Annihilator floor on 2ⁿ** | — | A_Q(W₃(2ⁿ)) ≥ 8, n ≥ 23 | **≥ 9 for all n ≥ 26** (290 sweep; the last equation 533·2ⁿ − 7099·3ᵐ = −6865 has only (18, 9), killed by a 4-prime relay 17 → 241 → 39367 → 196831, 297) | COMPUTER-ASSISTED + PROVED certificate |
| Base-5 analogue | — | weight 8: 17 dead rows, 2 open leaves | **A_Q ≥ 9 (290); weight 8 closed by the 5-adic lens ladder, 57 primes (297)** | COMPUTER-ASSISTED |
| Block equidistribution (2/3)^g | measured | PROVED for fixed g, uniform while g ≤ 0.070r | **uniform while g ≤ 0.07532·r** (301) | PROVED |
| **Rung 3a character-sum rate** (per trit, primitive characters over 𝒞_s) | 0.9306 (278–279) | 0.9306 | **0.925936: M_s ≤ 1.294·0.857357^⌊s/2⌋, via real Hölder exponent r = 2.8 and shifted submultiplicativity, rigorous 1000-cell sup with interval cross-check; unit-distinctness routes top out at 0.9253, and route B is CONDITIONAL 0.849** (301) | PROVED (+ COMPUTER-ASSISTED sup) |
| Shadow census | — | S₃(2ⁿ) ≤ 14 only for n ≤ 26 (to 300) | unchanged | COMPUTER-ASSISTED |
| **B₃,₂ convergence scan** | — | every start below 2³² drops below itself | unchanged | COMPUTER-ASSISTED |
| B₃,₂ binge price s_min(m) | — | exact for m ≤ 40 (27 at m = 40) | **exact for m ≤ 70: s_min(70) = 44; every integer of weight ≤ 44, any size, takes ≤ 70 long steps** (293); tree grows 1.702 per weight level, matching (1+x)³/4 | COMPUTER-ASSISTED |
| **s_min → ∞ ⟺ no infinite positive relay** | — | — | **PROVED** (293): the empty cell re-metered by weight; still the only honest monotone meter (300) | PROVED |
| **Relay problem in Cantor form** | — | — | **y₀ > 0 runs an infinite B₃,₂ relay ⟺ every base-(8/9) 2-adic digit of −(y₀+5)/4 lies in {0,1}**; −5 = 0^∞, −9 = 1^∞, periodic strings give only rationals in [−9, −5]; relay residues are r_W = (8^m − 5 + Σσ_jA_{m,j}) mod 8^m with v₂(A_{m,j}) = 2 + 3j (305) | PROVED |
| **L ↔ L′ mirror** | — | — | **y ↦ −14 − y conjugates L and L′; the tree coin counts are exactly (N, M, M, N+2), parity bias 2^{1−m}; exceptions = the two ghost words** (305, verified m ≤ 20) | PROVED |
| **Prefix-ghost heights** | — | — | **S_{t+1}D_t − S_tD_{t+1} = 2^{K_t}(cD_t − dS_t); gcd(S_t, D_t) = gcd(D_t, \|y_t − y₀\|); q_t·\|y₀ − g_t\| ≥ 2^{K_t} (product formula); Diophantine exponent ≈ 0.054** (304) | PROVED |
| **Full-excursion meter e_min(m)** (least weight to stay above the start for m returns) | — | — | **e_min → ∞ ⟺ every B₃,₂ orbit ends at {1} or {7, 9}** (PROVED both ways); every y₀ ≥ 64 of weight ≤ 23 drops within 85 returns (303); **316: floor 2³², cone = pure 3^U ≥ 2^K (≤ 75,234 bits); every y₀ ≥ 10 in ℕ of weight ≤ 25, any size, drops below itself within 95 returns** (26746599660 nodes; at K = 23: 2.43·10⁹ nodes vs 6.36·10⁹, Emax 79 vs 84); saddle growth 1/x* = 3.5524 (measured 3.31 at K = 23, still climbing), c_e* = 0.1838 (HEURISTIC); ghost-proof (303) | PROVED + COMPUTER-ASSISTED |
| **Dense side: co-weight ≤ 1** | — | — | **closed for every B except 2^(3m+2) − 9 (≤ ⌊B/3⌋ + 1 steps); that slice runs m + ℓ(4·9ᵐ − 9) with overrun density exactly 3·4^−(n−1), unbounded over B, finite for all B ≤ 3·10¹⁰ + 2 (max overrun 18)** (300) | PROVED + COMPUTER-ASSISTED; slice OPEN. **314:** the real-tube relaxation of each slice integer is one piece of width 4/9 for every m, and running it exactly for every m ≤ 2000 gives extinction times with no trend in m but a critical heavy tail, P(T > t) ≈ 115/t (median 181 steps, 58 of 2000 still alive at t = 4000). S₂(4·9ᵐ − 9) ≤ 44 only for m ≤ 29; full convergence for m ≤ 20,000 and records to m = 1,384,767 |
| **Ping-pong handoff law** (310) | — | — | **internal handoffs need u_k ≡ 7, 1, 7, 1 … mod 8 and 3 \| v = v₂(9^(m_k)u_k + ε_k); then m_(k+1) = v/3, u_(k+1) = (9^(m_k)u_k + ε_k)/8^(m_(k+1)); 0 violations on all 4.2M relays below 2²⁴ and 200k random 200-bit seeds; survival per handoff 1/7 exactly (0.14285 measured), run lengths 7·8^(−q); B₅ analogue: alternation mod 4, survival 1/3; the 2³² champion is 11 runs, the m = 40 seed 17, the m = 70 record 39** | PROVED + COMPUTER-ASSISTED |
| **Ghost basin / shadow lemma** | — | — | **only −5, −9 relay forever into a ghost; 2^B − C runs −C's relay once B ≥ 3ℓ(−C) + 2; every odd C ≤ 2·10⁶ (≠ 5, 9) has a finite negative relay** (300) | PROVED + COMPUTER-ASSISTED |
| **Run-handoff floor ρ_min(h)**, NAF floor, co-weight c_min(m) | — | — | **ρ_min(h) = NAF_min(h) = 3 for every h ≥ 1, c_min(m) = 1 for m ≥ 2: flat** (explicit witnesses 2^(3m+2) − 9 to h = 25); the finite-depth table rises (trap) (300) | PROVED |
| Co-weight 2 / 3 binge excess | — | — | **≤ +4 (B ≤ 110) / ≤ +3 (B ≤ 56) over ⌊B/3⌋** (300) | MEASURED |
| Weight amplification μ*_m | — | exact: max over U ≤ 2m of S₂(3^U); μ*₄₀ = 72 | unchanged | PROVED |
| **Critical real relay tube** | — | empty on [6, 512] | **empty on [6, 262144] except the single fresh cell [122224, 122225]** (307: fresh-birth pruning, 25,485 of 25,486 cells dead by t ≤ 139,717; the holdout alive past t = 300,000, a new record ξ\*\*\*); before that, empty on [6, 32768]: [512, 4096] die near 11,870 (289); [4096, 8192], [8192, 16384], [16384, 32768] die at **226,797 / 226,791 / 226,785**, all killed by one record ξ** = 4171.5383127214… and its (9/8)⁶ images (295, exact C engine) | COMPUTER-ASSISTED. **317: the holdout is alive at t = 460,050; survivors pinned to ξ\*\*\* = 122224.973477695383958636110861054997…; generalized fresh-birth pruning [pk + a, pk + a + 1]** |
| Tube extinction law | — | — | **9/8 cascade: G(9ξ/8) = G(ξ) − 1**, so extinction drops by ≤ 11 per doubling; deep survivors ξ* = 670.823… (289), ξ** = 4171.538… (295) | PROVED |
| **Tube variance** | — | lockstep 1.08 vs 0.60 | **the 3× is cascade copies: one 9/8 slice has uncorrelated Δ_t (std₅₀ 0.50, below random phase); within a step Σ Δ² ≈ 0.84× random phase (same-piece cancellation; twins −2.6%, resonance < 1.3%); g(w) = 8w²/81 − w³/3 for w ≤ 1/9; √W concavity pays 9–36% and is blind to width-0 survivors** (307) | PROVED + MEASURED |
| **Age-lattice hazard** | — | measured 1/8 at age 1 | **exact conditional hazard to age 9 (7/56 = 1/8 at age 2); c_d = (8ᵈ − (−1)ᵈ)/(9·8ᵈ); the lattice is width-neutral (E[φ] = 0 by a mirror map); the 0.111253 leak = 1/9 + W₀/ΣS exactly for any dying block** (295) | PROVED + COMPUTER-ASSISTED |
| **B₅ / B₅,₂ / B₅,₃ phase** | — | B₅ critical (289) | **B₅ tube dies ([64,128] at 5,476); B₅ has three positive 4-cycles (125/128); B₅,₂ long relay subcritical (λρ = 1/17), drift −0.0086, converges below 2²⁰; criticality needs p − q = 1** (295); **B₅,₃ drift +0.1567 = (7/8)log₂5 − 15/8, relay λρ = 1/109, 18/50 seeds run past 10,000 bits, the rest fall into cycles through 1, 7, 13, 17** (307) | PROVED + COMPUTER-ASSISTED. **317: B₅ tube extinct on [4, 4096] (record 8,377 at [3692, 3693]); records to 172,494 in (4096, 108253], 3–4 deep holdout cells** |
| **Handoff-fuel clock** | fuel 2 + v₂(9ᵐu + 1) (281) | — | **fuel = 5 + v₂(m − m̂(u)) for u ≡ 7 mod 8, with m̂(u) ∈ ℤ₂ the 2-adic time where 9^m̂ = −1/u; constant 3 or 4 otherwise** (296) | PROVED |
| **Joint sum-entropy H₂ + H₃** | — | > 0 for X ≥ 4; exhaustive minima on Mersenne numbers; the Mersenne channel climbs to 0.99 by 3000 bits | unchanged | PROVED (> 0) / MEASURED (floor) |
| **B₃,₂ potentials below log y** | — | linear, homogeneous, cross-base dead | **every F(S₂, any odd tanks) dead at windows ≤ log₂y/160 on B₃,₂ (292), and at windows ≤ log₂y/13 on the full 3x+1 map (298, Ghost −1 drain, c₀ = 1/12.9)** | PROVED |
| **Log-length window threshold** | Build 270: survives at about one step per bit | — | **exhaustive on [2¹⁰, 2³⁰) (1.07·10⁹ seeds, C): pure log₂ fails at c = 1.00 only on y = 16151 (a re-bounce, first passage at t = 6), clean from c = 1.05; log₂ + ψ(y mod 8) certifies every seed from c = 0.90, ψ mod 64 margin +0.43 at c = 0.90; per-octave c*_win(N) = 0.78–0.93 with no upward drift. Cramér constant of the exactly independent return types: c* = 1.0314078199 (θ* = 3.9008)** (299) | COMPUTER-ASSISTED + PROVED (independence) + HEURISTIC (asymptote) |
| **Executable grader** | — | — | **`harness294/blindspot_harness.py`: 32 of 32 self-tests pass** (294; re-run at 300) | — |
| **Cell-block potentials (base 6)** | untested | untested | **Pure window potentials (any radius r, any weights) are PROVED dead at every W on every machine with an exact halving seed 2^W·x ↦ x (the wire, 3x+1, B₃,₂, B₃): the carry wrap 2^W·R_m(b) = q·6^(Lm) + R_m(s) − q forces Ψ(2^W x) = Ψ(x), then the seed gives Ψ(x) < Ψ(x)** (312). With a cell count, K_rL = λ·D₆ + Ψ needs Ψ ×2^W-invariant; invariance forces Ψ ≡ 0 modulo telescoping weights (COMPUTER-ASSISTED: r = 1, 2 for W ≤ 40; r = 3 for W ≤ 16; all W OPEN). So K_rL reduces to λ·D₆, PROVED dead on 3x+1 (seed 6ᴺ − 1) and B₃,₂ (−5 drain), valid on the wire (W ≥ 3) and B₃ (W ≥ 6). LP run-outs: K2L on 3x+1 dead W ≤ 20, on B₃,₂ dead W ≤ 20 once the theorem's own seeds (2^W·R_m(b) halving seeds plus −5/−9 drains) are in the pool; without them W = 15–20 looked alive, a pool gap the theorem predicted, K3L on 3x+1 dead W ≤ 6, every certificate re-verified exactly (312). Before: W ≤ 12 certificates and the hull hypothesis (298) | PROVED + COMPUTER-ASSISTED |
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

26. **Real-exponent Hölder and the unit-distinctness ceiling (301, PROVED).** Shifted submultiplicativity S_(a+c) ≤ S_a·S_c lets a real exponent r = 2.8 break the r = 2/r = 4 chord tie, giving 0.925936 per trit. Any bound that uses only the distinctness of the Cantor-inverse units is capped near 0.9253. It shuts the "better moments, same input" door: the next gain must use which units actually occur.

27. **The congruence-sieve ghost wall and the valuation ping-pong (302, PROVED mechanism).** Copies of a true {2,3} relation (n = 8: 513 = 27 − 243 + 729) with every exponent slid by a common period, plus +3^e − 3^e zero pairs, satisfy every congruence a finite prime set can ask, so pure sieves can never close R = 3. The exact 2-adic valuation is a *ceiling*, not a congruence: in 2⁹(2^a − 1) = 3^y(3^c − 1) it pins v₂(c) = 7, and 193 → 257 bounces between the sides until 256 | c. That breaks the one-pair ghost by hand, and it names the tool the multi-pair ghosts need.

28. **Full-convergence weight equivalence and the ghost-proof meter (303, PROVED).** With perturbed slopes at y ≥ 64 (−1, log₂(193/256), log₂(581/512), log₂(585/512)), staying above the start is a prefix-closed cone in a four-child 2-adic tree. Bounded weight forces the residues to freeze on one integer, so e_min → ∞ is exactly full convergence. Ghosts and rational ghosts have infinite weight and never enter, which is the reverse of 300's flat dense meters. It turns B₃,₂ convergence itself, not just "no infinite relay", into a monotone weight count, and closing levels gives theorems about all sizes.

29. **Prefix-ghost heights are the product formula (304, PROVED).** g_t agrees with y₀ in K_t binary digits, so q_t·|y₀ − g_t| ≥ 2^{K_t}; every positive orbit, diverging 5x+1 included, satisfies it, and once the spurious 1/D_t in the jump formula is removed the real approximation exponent is ≈ 0.054. It shuts the "heights / Roth / Liouville" door on relays: there is nothing for an approximation barrier to grab.

30. **Base-(8/9) Cantor form and the L ↔ L′ mirror (305, PROVED).** Infinite relays are exactly the negative integers ≤ −2 in the 2-adic Cantor set of {0,1} base-(8/9) digits, the 2-adic twin of #406's 3-adic Cantor set; eventually periodic digit strings only give rationals in [−9, −5]. The mirror y ↦ −14 − y pairs coin values c ↔ 3 − c except on the ghost words, which is why every average over words looks uniform. It shuts spectral attacks on s_min (full degree, slow Walsh decay, same profile on B₅,₂): averages over words can't bound the best path.

31. **Evaluation tautology and folding toothlessness (306, PROVED).** f(q) ≡ 2ⁿ mod |3 − q| is f(3) = 2ⁿ renamed unless |f(q)| < |3 − q|, which {0,1} polynomials never give for |q| ≥ 2; folded column sums mod 3^m − 1 are always solvable once m ≤ (d+1)/2 (digits {0,1,2} cover every residue), and the cyclotomic version has ~(w/3)^φ(m) candidates. It shuts the base-switching / cyclotomic door on #406.

32. **Fresh-birth pruning (307, PROVED).** If [6, B] is extinct by T, every ξ ∈ (B, 9B/8] outside the open cells (9k+4, 9k+5) dies by T − 1, because its 8/9-preimage survives step 0 and the cascade shifts its clock by one. It cuts the tube census to 1/9 of the mass and says where every future record must be born; it does not bound the tube.

33. **Width ledgers are almost-every instruments (307, PROVED).** The √W concavity term is Σ g(w_i)-sized and g vanishes exactly at integer width, so a width-0 survivor (the ghost ξ = 0, or any single surviving point) costs nothing forever; the "3× lockstep" is the cascade counting one 9/8 slice about six times. It shuts the variance/supermartingale door on the tube: it can say "almost every ξ dies", never "every ξ".

34. **Generating-function restatements (308, PROVED tautology).** M₃ ⊙ P₂ is a polynomial iff #406; the exponential Hankel matrix's finite rank is the multi-bit census in matrix form; classical Hankel determinants of 𝒞_b cannot see powers of 2 (base-4 control). It shuts Mahler-style repackaging of #406: the ×2/×3 coupling is never supplied by the packaging.

35. **Carry automata are Fourier layers (309, PROVED).** The ×2ᵏ automaton is c ↦ (c − e)·3⁻¹ mod 2ᵏ, a sum of two permutations; in characters it is a weighted cycle on each coset u·⟨3⟩ mod 2ᴸ, giving the factor x^(2^(L−1)) + 2 per layer and λ₂ = √2. It proves 𝒞₃ is uniformly equidistributed mod 2ᵏ, the exact dual of (2/3)^g, and shows why every digit statistic mixes fast: the spectrum is fixed by the base, not by any orbit. It does not reach powers of 2, which are a single thin orbit, not a density.

36. **Ping-pong handoff law and periodic-schedule death (310, PROVED).** A relay is a chain of runs on the ghosts −5 and −9; the cofactor recurrence u_(k+1) = (9^(m_k)u_k ± 1)/8^(m_(k+1)) with the 7/1 mod 8 alternation and 3 | v is forced, each handoff survives with 2-adic probability 1/7, and an eventually periodic schedule is an eventually periodic word whose fixed point lies in [−9, −5]. It re-meters the relay half of the empty cell as "an aperiodic chain of moving 2-adic clock targets hit forever" — the same statement as the base-(8/9) {0,1} Cantor form, read run by run.

37. **The coset lens off the leash (311, PROVED mechanics + COMPUTER-ASSISTED runs).** Shopping for lens primes inside the cyclotomic pieces Φ_d(3) picks each prime's 3-clock in advance (ord_G(3) = d, G ≡ 1 mod d on all 42 primes found), and the coset test 2ⁿ ∈ 2^(n₀)⟨2^M⟩ needs no lifting at all when d | L. That turned 58 minutes of lift freedom into 121 seconds and closed co-weight 6–7 and #406 weight 14. It does not open the aperiodic door: every closure is still one finite weight level, and the deepest clock found (3¹⁸ at d = 108) only says how far one prime can see.

38. **The carry-wrap theorem: pure window potentials die at every W (312, PROVED).** On the base-6 board with N = 6^L − 1, multiplying a repeated block by 2^W wraps its carry around the block exactly: 2^W·R_m(b) = q·6^(Lm) + R_m(s) − q. Feed that into any exact halving seed and the window potential must satisfy Ψ(b) ≤ Ψ(2^W b mod N); ×2^W permutes the residues, so the cycle forces equality, and letting L grow gives Ψ(2^W x) = Ψ(x) for every integer. The seed 2^W x ↦ x then demands Ψ(x) < Ψ(x). It shuts the base-6 local-energy door completely, every W and radius, and shows why 298's multiplicative blindness was never the obstacle: exact division plus block additivity is enough, no floor or remainder needed. A cell count can only add size, which is log y again.

39. **Run-count closure by anchored ghosts (313, PROVED mechanism + COMPUTER-ASSISTED).** With enough coset primes (about 30 decades of selectivity against 10^7 residue tuples), every generic residue pattern dies, and the only survivors are copies of a true smaller relation (n = 0, 2, 8) plus zero pairs. The 2-adic lens kills anchors with n₀ ≤ J − 2. An n = 8 copy dies exactly when the node's 3-adic n-class splits from 8 at trit δ and a prime with 3^δ in its 2-clock is present (`111 0^14`: dead the moment a 3⁵ prime joins). The one node that never splits, the n = 8 string itself, needs the exact-valuation ping-pong. It locks R = 3. It does not reach the aperiodic statement: unbounded R is the same as unbounded weight.

40. **Constant-mass windows in the real tube (314, PROVED reduction + COMPUTER-ASSISTED runs).** The tube relaxation of 4·9ᵐ − 9 is a single piece of width 4/9 after step 0, for every m. The cut at step t is an integer test V = (9^(m+t+1) mod 9·2^(3t+1)) − P, so the whole interval runs exactly in integer arithmetic for any m. Extinction then looks like a critical branching process started from a fixed small mass: heavy-tailed, with no trend in m. It shows the slice is not special to the real place. It is also no proof for all m, because a heavy tail has no uniform bound.

41. **Phase-blind bounds on the relay partition function are dead (315, PROVED).** Z_m(ρ) is an exact Fourier pairing of a cosine product with a (1 + ρe(·)) product. Any bound that takes absolute values loses the shift that separates a positive start from the ghost word, and after the shift the ghost contributes ρ⁰ = 1 at every m. The whole decay lives in one phase. A proof has to keep it.

42. **The cone floor is free to raise, and the cone becomes pure (316, PROVED + COMPUTER-ASSISTED).** A minimal counterexample sits above every exhaustively checked floor, so the perturbed slopes can be taken at 2³². There they are within 3.4·10⁻¹⁰ bits of the pure slopes, and the closest 3^U can come to 2^K from below (one-sided gap of log₂3) keeps the two cones identical up to 75,234 consumed bits. Tightening shrinks the tree by a constant factor (2.6× at K = 23) but leaves the growth rate in place: the saddle 1/x* = 3.552 is a property of the pure cone, so closing weight levels one at a time never reaches all of ℕ. The meter still sees every finite weight and no aperiodic orbit.

43. **Survivor monotonicity pins a record before it dies (317, PROVED).** The tube's survivor set at step t contains the one at every later step, so once all live pieces of a cell lie inside a tiny window, the eventual last survivor's digits are fixed by it. ξ\*\*\* is known to 50 digits while its lifetime is still open. Sharding by pieces is exact because the tube cuts act on one point at a time.

44. **Parity pins in two-bit #406 (318, PROVED + COMPUTER-ASSISTED).** A sum of w powers of 3 has the parity of w, and four of them are 4, 6, 0, 2 or 4 mod 8 according to how many exponents are odd. So odd weight collapses two-bit #406 to one free power (i = 0), and weight 4 does too unless two exponents are odd. With one free power the 3-adic level fixes j's class, and the mod-64 plus pinned-prime meet-in-the-middle and coset primes finish every case at level ≤ 4. The surviving hard core is genuinely two-variable: 2ⁱ(1 + 2ᵐ) = 3ᵃ(1 + 3ˣ + 3ʸ + 3ᶻ), where each side pins only the other side's valuation.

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

**Update (307).** Fresh-birth pruning swept (32768, 262144]: one cell, [122224, 122225], is a new record (alive past t = 300,000). The variance route turned out to be bookkeeping (cascade copies) and √W cannot see width-0 survivors, so the gap is again a pointwise statement.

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

**Build 302–303 update.** A fourth axis, the run count R, is independent of weight, co-weight and A_Q (1³⁰0³⁰1³⁰ clears all three old floors with R = 2). R ≤ 2 is closed, so R ≥ 3. R = 3 stalls on period-shifted ghosts of n = 8 that no congruence sieve can see. One ghost family falls to an exact-valuation ping-pong (193 → 257). Direct search finds no 2ⁿ ∈ 𝒞₃ with 8 < n ≤ 10¹⁰.

**What it doesn't do.** None of these touches the empty cell itself. Unbounded weight is the aperiodic statement, and no finite floor reaches it.

**Standing behind all three: the potential program.** Every fixed-window, linear, homogeneous, cross-base and now cell-block potential is dead. The only survivor is Build 270's one-step-per-bit window with a ψ on 8 residues, COMPUTER-ASSISTED on [2¹⁰, 2¹⁸). Build 292 closed that: every F of weight and odd tanks dies below log₂y/160. What survives is log₂ + ψ at c ≈ 1, and its validity is equivalent to uniform post-seam contraction (292). **Update (298–299).** The 3x+1 version is settled: the arbitrary-F no-go holds on the full map at windows ≤ log₂y/13. The threshold scan now covers [2¹⁰, 2³⁰) exhaustively: no upward drift of c*(N) through octave 29, log₂ + ψ(mod 8) works from c = 0.90 on that whole range, and the return types are exactly independent, which forecasts the asymptotic slope 1.0314. The forecast says pure log₂ at c = 1.00 fails again somewhere near 500-bit seeds. Turning the forecast into a theorem is the post-seam contraction statement, which is the empty cell.

---

## 4. Audit 269 tally, Builds 278–318

| Bucket | What landed there |
|---|---|
| **A** (local, digit-level, or a meta no-go on a tool class) | generalized fresh-birth pruning, survivor monotonicity (317); parity pins for two-bit #406 (318); phase-blind bound no-go T_m ≥ 1 (315); floor-raising lemma and pure-cone coincidence (316); anchored-ghost mechanism and the n = 8 ray (313); I_m integer cut test and width invariance (314); carry-wrap identity, all-W pure window no-go, K_rL → λ·D₆ reduction (312); zero-lift coset lens, cyclotomic clock law (311); ping-pong law, 1/7 starvation, periodic-schedule death, B₅ analogue (310); ×2ᵏ automaton spectrum, mod-2ᵏ equidistribution of 𝒞₃, exact κ_k (309); weight-1/2 lemmas, base-(8/9) self-similarity (308); fresh-birth pruning, exact φ moments, g(w) (307); Evaluation tautology, negabinary bijection, Hasse-at-2, box-folding toothlessness (306); subset-sum formula, mirror law (305); Wronskian, convex relay jumps, exact gcd law (304); Four-child extension law and ghost-proofness of the weight meter (303); run identity, R = 1, wake-up lemma, forward-doubling identities, one-pair ghost ping-pong, congruence-sieve ghost wall (302); real-exponent Hölder rate 0.925936 (301); Shadow lemma, seam steering and exact overrun law, flat run/NAF/co-weight meters (300); Full 3x+1 arbitrary-F no-go, multiplicative blindness, pure cell count on 3x+1, base-6 block certificates W ≤ 12 (298); One-place interpolation no-go and ghost clock (296); Arbitrary-F no-go (292); Ordered-ring barrier; ghost-potential no-go; cross-base no-go; linear and homogeneous window no-gos; Φ(w)/w → ∞; anchor obstruction; carry-free CA theorem and the edge lemma (291) |
| **B** (heights and size) | √W concavity / almost-every ledger (307); continued-fraction bound for 2ʲ ≈ 3ᵇ (308); Product-formula height bound q_t·|y₀ − g_t| ≥ 2^{K_t}, exponent 0.054 (304); Perturbed slopes at y ≥ 64 (303); Ghost basin {5, 9} via monotone negative relays (300); Convergent tables, oracle floors (283); the top-edge odometer (291, a size counter) |
| **C** (statistics and magnitudes, killed by controls) | uniform anatomy of the record survivors ξ\*, ξ\*\*, ξ\*\*\* (317); Z_m/DC ratio 0.141, B₅ and B₅,₂ ratios (315); saddle 1/x* = 3.552 and c_e* = 0.184, B₅,₂ saddle 57,753, B₅,₃ no weight price (316); I_m extinction distribution, S₂(4·9ᵐ − 9)/m, Q·G anti-correlation and quadratic Hölder table (314); Hankel ranks and determinants, Hadamard tautology (308); within-step and across-step variance decomposition of Δ_t (307); root-of-unity coset count (306); Walsh spectrum and F₂ degree of the coin (305); gcd census and CF profile of prefix ghosts (304); B₅,₂ 134-cycle slow leak, e_min/m limit (303, heuristic); S₃(2ⁿ⁺¹) = S₃(2ⁿ⁺²) census (302); worst overrun ≈ 2 + log₄M (300, heuristic); Cramér threshold 1.0314 for the post-seam window (299, heuristic asymptote); hull hypothesis for all-W block sums (298); (2/3)^g equidistribution; string complexity; joint entropy; tube leak rates (289), now shown width-neutral (295); base-6 interior statistics of 2ⁿ (291) |
| **D** (finite window or finite description) | holdout alive to 460,050, B₅ tube to 4096 (317); two-bit weights 3, 5, 7 and weight 4 for i ≤ 300 (318); Z_m for m ≤ 20 (315); 2³² excursion tree to weight 25 (316); R = 3 closure, base-5 R ≤ 3 (313); I_m tube for m ≤ 2000, 4·9ᵐ − 9 convergence for m ≤ 20,000 (314); invariance-rank checks r ≤ 3, LP run-outs K2L W ≤ 20 (312); #406 weight 14, co-weight 6–7, Φ_d(3) catalog (311); spectra of A_k for k ≤ 11 (309); multi-bit catalogs, weight-2 below 10¹⁵³¹ (308); fresh-cell sweep of (32768, 262144], record cell [122224, 122225] (307); #406 census n ≤ 10¹¹, base 5 n ≤ 10¹⁰ (306); s_min as a modular subset-sum (305); weight ≤ 23 ⇒ drop within 85 returns, e_min exact to m = 84 (303); R = 2 closed, R = 3 reduced, R = 4 probe, direct scan to 10¹⁰ (302); 1000-cell rigorous sup (301); weight ≤ 44 ⇒ ≤ 70 long steps (293); linear-window phase map (292); #406 weights 4–12 (12 closed in 297); co-weight ≤ 5; A_Q floors incl. 533·2ⁿ − 7099·3ᵐ = −6865 (297); base-5 weight 8 (297); (12, 19); the 2³² scan; s_min; shadow census; tube extinction on [6, 32768] (295); B₅ tube extinction (295); block-potential certificates for W ≤ 12 (298); exhaustive post-seam scan of [2¹⁰, 2³⁰) (299); co-weight ≤ 1 classification, 2^(3m+2) − 9 to m = 10¹⁰, co-weight 2/3 scans (300) |
| **Closure axis** | eventually periodic run schedules have fixed points in [−9, −5] (310); periodic digit strings give rationals in [−9, −5] (305); Cycle lemma: a positive cycle at or above 64 keeps the excursion tree open (303); Cycle-sign theorem; convergent ghosts; rational ghosts 76/5 and 251/13 as periodic 6-adic rows |
| **Empty cell** | **Still empty.** The two standing aperiodic statements are unbounded-weight 2ⁿ ∈ 𝒞₃ and "every B₃,₂ relay is finite". Build 300 isolated a one-parameter slice of the second: is 4·9ᵐ − 9 ever an infinite relay? Build 303 re-metered full convergence as e_min → ∞; Build 302 named the multi-pair n = 8 ghosts as the R = 3 face of the first. Build 305 put the second in the same Cantor-set language as the first: a {0,1}-digit Cantor set (2-adic, base 8/9) asked to contain a negative integer. |

*Checked against the files:* each number in §1 was read from the corresponding build report, or from `MORNING_BRIEF_278_288.md` for Builds 278–288, and matches it.

---

## 5. Where everything lives (278–318)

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
| 300 | `milestone300/` | `build300.md` (seam overrun scanner `scripts/naftree300.c`), `harness294/MASTER_BRIEF_278_300.md` |
| 301 | `postnikov301/` | `build301.md` (Hölder engine `scripts/postnikov301.py`, interval check `scripts/ivcheck301.py`) |
| 302 | `carrydeficit302/` | `build302.md` (signed run sieve `scripts/runsieve302.py`, 2-free scanner `scripts/twofree302.c`, ghost chase `scripts/ghostchase302.py`) |
| 303 | `excursion303/` | `build303.md` (four-child tree `scripts/exctree303.c`, companion `scripts/excursion303.py`); `harness294/MASTER_BRIEF_278_303.md` |
| 304 | `wronskian304/` | `build304.md` (`scripts/wronskian304.py`) |
| 305 | `walshcoin305/` | `build305.md` (`scripts/walshcoin305.py`) |
| 306 | `baseswitch306/` | `build306.md` (census scanner `scripts/census406.c`, `scripts/baseswitch306.py`); `harness294/MASTER_BRIEF_278_306.md` |
| 307 | `lockstep307/` | `build307.md` (engines `scripts/agetube307.c`, `scripts/agevar307.c`; `scripts/lockstep307.py`, `lagdecomp307.py`, `autocorr307.py`, `fresh307.sh`) |
| 308 | `mahlerfunc308/` | `build308.md` (C scanner `scripts/multibit406.c`, `scripts/mahlerfunc308.py`) |
| 309 | `spectral309/` | `build309.md` (`scripts/spectral309.py`); `harness294/MASTER_BRIEF_278_309.md` |
| 310 | `clockchain310/` | `build310.md` (`scripts/clockchain310.py`); `harness294/MASTER_BRIEF_278_310.md` |
| 311 | `cosetsieve311/` | `build311.md` (catalog `scripts/catalog311.py`, coset engine `scripts/co311.py`, tail fold `scripts/w14tail311.py`, tree `scripts/w14tree311.py`, check `scripts/verify311.py`) |
| 312 | `carrymix312/` | `build312.md` (`scripts/carrymix312.py` CYC/RANK, LP run-outs `scripts/runlp312.py`, 298 decode `scripts/p0_312.py`); `harness294/MASTER_BRIEF_278_312.md` |
| 313 | `runthree313/` | `build313.md` (lens engine `scripts/r3engine.py`, tree `scripts/runthree313.py`, verifier `scripts/verify_r3.py`, base-5 port `scripts/r5engine.py`) |
| 314 | `seamslice314/` | `build314.md` (`scripts/seamslice314.py`: P0, TUBE, S2, CONV; `scripts/qg314.py`); `harness294/MASTER_BRIEF_278_314.md` |
| 315 | `cantor89_315/` | `build315.md` (`scripts/cantor89_315.py`: P0, ZM, SHELL, CTRL) |
| 316 | `tightcone316/` | `build316.md` (multi-core tree `scripts/exctree316.c`, companion `scripts/tightcone316.py`, controls `scripts/ctrl316.py`, `scripts/sad_ctrl.py`); `harness294/MASTER_BRIEF_278_316.md` |
| 317 | `holdout317/` | `build317.md` (`scripts/shardedtube317.c`, driver `scripts/holdout317.py`, `scripts/anatomy317.py`, `scripts/locate317.py`, `scripts/freshB5.sh`) |
| 318 | `twobit318/` | `build318.md` (lens engine `scripts/lens318.py`, census `scripts/twobit318.py`, runs `scripts/real.py`, `scripts/fixedi.py`, controls `scripts/plant.py`); this file is `harness294/MASTER_BRIEF_278_318.md` |

---

## 6. Ready-to-ship status of `harness294/`

| File | State (checked in Build 318) |
|---|---|
| `blindspot_harness.py` | `python3 -I blindspot_harness.py --selftest` → **SELFTEST PASSED** (re-run in 318), standard library only |
| `BLINDSPOT_CHALLENGE.md` | **resynced to Build 303**: Rung 3a target moved to < 0.925936 (301); Rung 3b gains the R = 3 ghost-thread rung (302); Rung 4 do-not-resubmit list gains the excursion theorem and "e_min → ∞ is the empty cell" (303). Pre-303 copy in `raw/BLINDSPOT_CHALLENGE_pre303.md`, pre-300 copy in `raw/BLINDSPOT_CHALLENGE_pre300.md` |
| `MASTER_BRIEF_278_318.md` | this file; supersedes 278_316, 278_314, 278_312, 278_310, 278_294, 278_296, 278_297, 278_299, 278_300, 278_303, 278_306, 278_309 (all kept on disk unchanged) |

**State of the empty cell after 41 builds.** Still empty. Every door that a finite or local tool can open has been mapped: sublinear potentials (any F) are dead on B₃,₂ and on 3x+1; base-6 block potentials are dead window by window; the last live potential (log₂ + bounded ψ at about one return per bit) is exactly as strong as uniform post-seam contraction, and the exact independence of return types prices it at slope 1.0314. On #406, every finite floor moved (weight ≥ 14, co-weight ≤ D − 6, A_Q ≥ 9 for all n ≥ 26, A_Q ≥ 13 on counterexamples), and unbounded weight remains the aperiodic statement no finite floor reaches.

Build 300 adds the dense side: the dual pincer on "large and dense" closes co-weight ≤ 1 except one slice, proves every run/co-weight/NAF meter flat (their 2-adic limits are the ghosts), and leaves the slice "is 4·9ᵐ − 9 ever an infinite relay?" as the sharpest one-parameter face of the empty cell. The weight meter of 293 stays the only honest monotone re-metering.

Builds 301–303 add three things. A proved character-sum rate of 0.925936 per trit, with a proof that unit-distinctness alone can't pass 0.9253. A fourth #406 axis, the run count, standing at R ≥ 3, together with the discovery that congruence sieves hit a hard wall of period-shifted ghosts that only exact valuations can break. And a weight meter for *full* B₃,₂ convergence, with every sparse seed of weight ≤ 23 dropping within 85 returns at any size. The empty cell is still empty, and it now has two weight-metered faces: s_min → ∞ for relays and e_min → ∞ for full convergence.

Builds 304–306 sharpen the picture without moving the wall. Prefix-ghost heights turned out to be the product formula, with a Diophantine exponent near 0.054, so height arguments have nothing to grab. The relay half of the empty cell now has a Cantor-set form parallel to #406: negative integers in the 2-adic base-(8/9) {0,1} Cantor set. And #406 has been searched exhaustively to n ≤ 10¹¹, with near-miss depths sitting exactly on the random expectation.

Builds 307–309 close out the campaign's measure-level tools. The tube census now reaches 262,144 with a 9× pruning theorem, and it found a new record cell that is still being run out. The tube's "extra variance" was the cascade counting itself, and √W, like every width ledger, is blind to a single surviving point. The multi-bit relatives of #406 die exactly where the chance model says they should, and the weight-2 identity is closed below 10¹⁵³¹ by a continued-fraction size argument; going all the way needs a permanent lower bound on |2ʲ − 3ᵇ|. Finally, 𝒞₃ is uniformly spread over residues mod 2ᵏ, with the carry automaton's whole spectrum written down in closed form. That is the dual of (2/3)^g and explains why every digit statistic in the campaign looked random. Powers of 2 are one thin orbit, not a density, so neither equidistribution reaches them. The empty cell is still empty.

Build 310 ends the campaign where Build 296 left its sharpest thread. Every multi-handoff relay is now an exact ping-pong chain between the ghosts −5 and −9, and each handoff has to hit a moving 2-adic clock target. The cofactors must alternate 7, 1, 7, 1 mod 8, and each handoff survives with probability exactly 1/7. Periodic schedules die by the exit lemma. What's left is the same aperiodic statement as before, now read run by run: can a positive integer keep hitting moving targets forever? That is the empty cell, and it is still empty.

Builds 311–312 tighten two clamps without touching the wall. On #406 the coset lens, shopped from cyclotomic pieces, closed co-weight 6 and 7 and weight 14 in one build each, so a counterexample now needs at least 16 one-trits and at least 8 zero-trits. On the potential side, the carry-wrap theorem finishes the base-6 story: no window potential of any radius survives any W on a machine that halves exactly, and adding a cell count just buys back log y. The empty cell is still empty.

Builds 313–314 add one floor and one honest stress test. #406's run count climbs to R ≥ 4, closed by the coset lens with the single n = 8 ray handled by the exact-valuation ping-pong. Build 300's slice 4·9ᵐ − 9 survives every filter thrown at it only in the sense that none of them is uniform in m: weight grows linearly, the real tube on its constant-width window dies with a heavy-tailed clock, and every orbit we can run converges. The empty cell is still empty.

Builds 315–316 sharpen two meters without moving the wall. The relay partition function decays exactly like its DC term with a constant factor, and every bound that forgets the ghost's phase is provably dead (315). The full-excursion tree, re-floored at 2³², is now the pure cone 3^U ≥ 2^K: every y₀ ≥ 10 in ℕ of weight ≤ 25 drops within 95 returns, and the saddle law pins the tree growth at 3.552 per weight. Each weight level closes, but the cost per level grows by a fixed factor forever, so the empty cell is still empty.

Builds 317–318 push two frontiers. The tube's record cell is still alive at 460,050 steps, but its eventual champion ξ\*\*\* is already pinned to 50 digits, and its trajectory looks like pure luck. Two-bit #406 now has a weight-by-weight classification for every j at weights 3–7 (weight 4 up to i = 300), and its one open piece is the first genuinely two-variable {2,3} equation in the archive. The empty cell is still empty.
