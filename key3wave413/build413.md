# Build 413: Key 3.1 (Round 2). Your fiber law is exact, and the rank-7 certificate breaks the shutout: 45 tree points certified, where Build 412 got 0. The "heartbeat" is real, but it is the tree's own ball count, which grows about ×1.5 per level, not 729/500. That puts the decay nearer ×0.81 than ×0.828

Folder: `key3wave413/` (`scripts/`, `raw/`, this file). Machines, coin rule, tilt (ρ = ½) and notation are exactly those of `key3ghost412`, `walshfive407` and `mirrorodd373`: B₃,₂ (`B32`), B₅,₂ (`B52`), and the positive-ghost control B32P. A depth-m node with image z has coin c = (3 − z) mod 4, children t = c and c + 4 with weight 2^−S₂(t), and next image step(z + tPᵐ). ν_n is the M-weighted law of the landing bits b = bits 2–4 of z + c·Pⁿ. The bar is TV₃(ν_n, U₈) < 1/18 (1/12 on B32P).

**Read-only dependencies used:** `key3ghost412/` (its exact k = 1 split in `raw/E2.json` is the cross-check for this build's engine; `lib412.py` was compared against this build's copy, without writing bytecode into that folder), `walshfive407/` and `mirrorodd373/` (the decay rates being tested), `harness294/` (self-test), `reposync411/scripts/namescan411.py`. Nothing outside `key3wave413/` was modified.

## Scripts

| Script | What it does |
|---|---|
| `tree413.c` | Full tree to depth 28 (2²⁹ − 1 nodes, about 8 s for all three machines on 4 cores). Per depth it records the tilted residue mass mod 2¹⁴ (exact, scale 2⁸⁴) and exact node counts by tilt exponent, both for the node itself and for its one-step landing atom. So Z_m(ρ) is exact for every ρ. |
| `lib413.py` | Machines and the k-step landing operator, copied from `lib412.py` (checked identical on k ≤ 4). It walks paths one at a time, so k = 7 (2²³ residues) fits in memory. It also has the tree reader, exact circulant eigenvalues in the form a + b√2, and rigorous rational bounds on √2. |
| `p0_fibercancel413.py` | P0: the fiber law checked path by path, the negative control, the exact overlap matrix A_kA_kᵀ, and the character support. Run `--gram-only` to reuse the 4-minute fiber sweep. |
| `e1_gram413.py` | E1: Z_m(½), Z_m(¼), N_eff, the collision excess C_K(m) for K = 3..14, the shot ratio, the landing-law decay fits, and the three certificates B1/B2/B3. |
| `e2_top3bit413.py` | E2: the weight-free conditional bound, the ghost fibers, and the energy gain κ(k). |
| `key3_round2.py --verify` | E3: **29/29** exact checks, plus the name scan (30/30 once this file exists). |

**Raw:** `P0.txt`, `P0.json`, `P0_fiber.json`, `E1.txt/.json`, `E2.txt/.json`, `key3_verify.txt`, `harness.txt`, `namescan.txt`.

---

## The short version

Brendon, three of your claims held up under the hammer, and two numbers had to be corrected. The corrections actually make the picture cleaner.

1. **Top-3-bit fiber cancellation: exactly right (PROVED + 3,125,773,056 path checks, 0 violations).** Write u = u_low + 2^(3k−1)·w. Then every path from u keeps the same coin sequence and the same weight as the path from u_low, and its landing bucket slides b ↦ b + P^(k−1)w mod 8. That holds for every prefix, ghosts and free words included, at every phase. Shift one bit lower and it shatters: 94% of pairs break (negative control). Both of your consequences follow: every 8-element top-bit fiber sums to zero in A_k, and the conditional bound has constant exactly 1 at every k.

2. **Rank 7, and better than you guessed (PROVED).** The overlap matrix A_kA_kᵀ (8 × 8) is an exact **circulant**. That's forced by the fiber law. So its eigenvectors are the 8 bucket characters, and its seven nonzero eigenvalues have exact form a + b√2 and come in conjugate pairs: **at most 4 distinct singular values**, not 7. Each bucket character j lives on its own private frequency lane q ≡ −j (mod 8). The lane 8 | q is dead, which is your "f̂(q) = 0 when 8 | q", confirmed. At k = 1 the spectrum is perfectly flat: **σ̃_j = 5√2/18 = 0.39284 for all seven j**, on every machine and phase.

3. **The rank-7 certificate breaks Build 412's shutout (COMPUTER-ASSISTED, exact rationals).**
   - At k = 1, the class-split certificate closes on B₃,₂ for every n ≥ 16. The pure collision-energy version (input = one number, C₅) closes for every n = 17..28.
   - Across k = 1..4 that's **23 points on B₃,₂ + 22 on B₅,₂ = 45 certified**, against 412's 0/330. B32P gets 0, as it should.
   - It comes with a closed form, PROVED:

     **TV₃(ν_n) ≤ (5/9)·√C₅ / (1 − (√19/9)·√C₅),  where C₅ = 32·‖π_n mod 32‖² − 1.**

     So **C₅(π_n) ≤ 9/1000 for all n ≥ n₀ implies Lock 5.**
   - Deeper k never helps. Each step back costs a factor of 8 in resolution, and the operator gives back only about 0.83 per step.

4. **"Shot noise of effective balls" is right, and spectacularly so (MEASURED).**
   - At 10–14 bits, C_K(m) = (2^K − 1)/N_eff(m) to within random-hash scatter on all three machines. At 14 bits the ratio sits in 0.970–1.023 for m = 16..28. The tree's residues hash like N_eff independent weighted balls.
   - That includes B32P. There the "disease" is literally **N_eff frozen at about 10** (it never exceeds 11 through m = 28), while B₃,₂ climbs to 328,586.

5. **Two numbers had to be corrected (MEASURED, exact).**
   - The ball count isn't 12,673. (729/500)²⁵ is actually 12,414.75. But the real tree's N_eff(25) is **86,517** on B₃,₂, about 7× more, because N_eff grows **×1.50–1.53 per level**, not ×1.458. So Build 412's 14-bit test had about 5.3 balls per cup, not fewer balls than cups. The 0.265 is the lumpiness of 5 balls per cup, which is still shot noise, just in a different regime.
   - The decay of TV₃ tracks the **measured** N_eff^(−½):
     - B₃,₂: ×0.8006 against ×0.8125.
     - B₅,₂: ×0.8151 against ×0.8160.
     - 10√5/27 = 0.8282 is 1–3% too slow on both.
   - The mechanism is yours. The constant comes from the real tree's coin statistics under the squared tilt, not from uniform coins.

**Where Lock 5 stands now.** It's down to one scalar inequality on the measure, C₅(π_n) ≤ 9/1000 eventually. That splits into a diagonal half (N_eff → ∞, the clean B₃,₂ vs B32P separator) and an off-diagonal half (distinct paths don't collide mod 32 more often than random). The off-diagonal half is OPEN, and it's the real wall. See the bottom.

---

## P0. The fiber law and the exact spectrum (`raw/P0.txt`, `raw/P0.json`, `raw/P0_fiber.json`)

### P0.1 Top-3-bit fiber cancellation (PROVED; checked exhaustively)

**Proof (mechanics only).**
- Add s₀ = 2^(3k−1)·w to the starting image. The coin reads bits 0–1 and the step's branch reads bit 2, so neither notices s₀ as long as 8 | s₀.
- On the same branch, step(y + s) = step(y) + P·s/8 exactly: (Py + Ps + e)/8 with 8 | s. The added t·h is the same t on both sides.
- So after j steps the offset is P^j·2^(3(k−j)−1)·w. At the last step, j = k − 1, that's 4·P^(k−1)·w: still invisible to the coin.
- The landing point therefore moves by 4P^(k−1)w, and (y + 4s) >> 2 = (y >> 2) + s, with no carry trouble. So b ↦ b + P^(k−1)w mod 8, a bijection, since P is odd.
- Coins, weights and the path set are identical, so M_k is constant on the fiber. The 8 columns of a fiber are the 8 cyclic shifts of one column. ∎

**Consequences (PROVED).**
- **(a)** Σ_w a_(u_low + 2^(3k−1)w) = 0 for every u_low. So A_k kills every function of the bottom 3k − 1 bits.
- **(b)** The weight-free conditional bound. Over one fiber, the landing law is (column of u_low) ⊛ (law of P^(k−1)w). Smoothing by a probability vector never increases distance to uniform, and convexity handles the fiber mix, so

  TV₃(ν_n) ≤ Σ μ(u_low)·TV(π(w | u_low), U₈),  where μ ∝ π_low · M_k.

  The M_k weights cancel inside each fiber, exactly as you said.

**Checks.**

| check | result |
|---|---|
| per path: same coin code, same weight, bucket b + P^(k−1)w; k = 1..6, all 29 depth phases (k ≤ 3: **every** phase h ≡ 1 mod 4), 3 machines | **0 violations / 3,125,773,056** |
| fresh recompute in the verifier (k = 1..4, 2 new phases) | 0 |
| negative control: shift by 2^(3k−2) | 30/32, 480/512, 7,680/8,192, 122,880/131,072 broken (k = 1..4) |
| fiber sums of A_k = 0, M_k constant on fibers (k = 1..4, exact integers) | ✓ |

### P0.2 The overlap matrix is circulant, so the spectrum is exact (PROVED + exact integers)

Because the 8 columns of a fiber are the 8 cyclic shifts of one column, Σ_u a_u a_uᵀ = Σ_(u_low) (cyclic autocorrelation of a_(u_low)). So **G₈ := A_kA_kᵀ is a symmetric circulant** with first row g_d = g_(8−d), Σ g_d = 0. That was checked against the full 8 × N product for k ≤ 4 (V05).

**What this means:**
- **The singular directions are the bucket characters** e(jb/8), j = 1..7. They're fixed, independent of k, machine and phase.
- **The exact eigenvalues:**
  - λ₁ = λ₇ = g₀ − g₄ + √2(g₁ − g₃)
  - λ₃ = λ₅ = g₀ − g₄ − √2(g₁ − g₃)
  - λ₂ = λ₆ = g₀ + g₄ − 2g₂
  - λ₄ = g₀ − 2g₁ + 2g₂ − 2g₃ + g₄
  - λ₀ = 0 (the all-ones direction: rank ≤ 7).
- **Rank is exactly 7** at every (machine, k, phase) tested, 468 cases. All seven eigenvalues are > 0, using a rigorous lower bound on √2 (V06).

**The k = 1 closed form (PROVED).**
- Each k = 1 column is one atom: a_u = M_u(e_b − 𝟙/8). By the fiber law, every bucket gets the same share of Σ M², so G₈ = (Σ_u M_u²/8)·(I − J/8).
- M₁ = 2^−S₂(c) takes the values 1, ½, ½, ¼ over u mod 4. So m(U) = 9/16, E[M²] = 25/64 and CV² = 19/81.
- That gives **σ̃_j² = (1 + CV²)/8 = 25/162 for all j**, so σ̃ = 5√2/18 ≈ 0.39284. That's checked as an exact rational at every phase on all three machines (V08, V09).

**σ̃₁(k), the top normalized singular value, Ã = A/(√N·m(U)) (exact a + b√2; table in decimals):**

| k | B₃,₂ worst / median / best over phases | B₅,₂ worst / median / best | B32P median |
|---|---|---|---|
| 1 | 0.393 / 0.393 / 0.393 | 0.393 / 0.393 / 0.393 | 0.393 |
| 2 | 0.420 / 0.399 / 0.382 | 0.420 / 0.399 / 0.382 | 0.367 |
| 3 | 0.421 / 0.342 / 0.280 | 0.435 / 0.352 / 0.262 | 0.328 |
| 4 | 0.396 / 0.268 / 0.226 | 0.398 / 0.311 / 0.199 | 0.269 |
| 5 | 0.393 / 0.227 / 0.174 | 0.395 / 0.253 / 0.160 | 0.211 |
| 6 (8 phases) | 0.282 / 0.189 / 0.159 | 0.363 / 0.188 / 0.141 | 0.165 |
| 7 (3 phases) | 0.159 / 0.130 / 0.118 | 0.154 / 0.149 / 0.139 | 0.137 |

**Your question: "does σ̃₁ strictly decay exponentially?"**
- **Not strictly (COMPUTER-ASSISTED).** The worst phase *rises* from k = 1 to k = 3 (0.393 → 0.421), and stays near 0.39 through k = 5 (V12).
- The median does decay, at ×0.857, 0.783, 0.845, 0.834 for k = 2→6 on B₃,₂. That's a geometric average of **about ×0.83 per k** from k = 1 to 7 (×0.85 on B₅,₂). So yes, there's a number near 0.83 here too (MEASURED).
- **But B32P's median decays at the same ×0.84.** The operator side can't tell the sick machine from the healthy one. Whatever σ̃₁'s decay is, it is *not* the heartbeat that separates B₃,₂ from B32P. That separation lives entirely in the measure (E1).
- Unlike the per-column ℓ¹ constant Λ_k (which blew up to 11.7 in 412), σ̃₁ stays bounded by about 0.44 everywhere. The pair-energy route doesn't explode.

### P0.3 Character lanes (`raw/P0.txt`, float with a 10¹⁰ gap)

Write F_j(u) = Σ_b a_u[b]·e(−jb/8). For every k ≤ 4 and every machine, F_j has cyclic frequencies **only** in the single class q ≡ −j (mod 8), and all 2^(3k−1) of them are nonzero. Class 0 is completely empty.

The smallest nonzero magnitude is 2·10⁻³ or more, against a largest "zero" of about 10⁻¹³ (V11). That's because P^(k−1) ≡ 1 mod 8 for P = 9, 25: the top-bit shift multiplies character q by e(qw/8), and the bucket shift multiplies character j by e(jw/8).

So the 2^(2+3k) input dimensions split into 8 lanes of 2^(3k−1) each. Lane 0 is invisible. In each other lane, A_k reads **one** direction.

---

## E1. Collision energy on the real tree (`raw/E1.txt`, `raw/E1.json`)

### E1.0 The effective ball count: your formula is exact, the uniform-coin rate is not

**The identity (PROVED + exact on the full trees, V13).** With word weights 2^−S and p(W) = 2^−S/Z_m(½), we have Σ p² = Z_m(¼)/Z_m(½)². So N_eff(m) := Z_m(½)²/Z_m(¼) is exactly the inverse collision probability of two independently drawn depth-m words.

**Uniform-coin arithmetic (PROVED).** Per node, the two children carry ρ^S₂(c)(1 + ρ). Averaged over a uniform coin c, that's (1 + ρ)³/4: **27/32 at ρ = ½ and 125/256 at ρ = ¼**. So the uniform-coin ball count grows by (27/32)²/(125/256) = 729/500 = 1.458 per level, as Build 373 said.

A small fix to the brief's parenthetical: Z₁(½) averages 27/32 and Z₁(¼) averages 125/256. The extra factor 2 in "(2·27/32)ᵐ" and "(2·125/256)ᵐ" would make the ratio 2.916, not 1.458.

**The real tree (MEASURED, exact rationals):**

| m | B₃,₂ N_eff | B₅,₂ N_eff | B32P N_eff | (729/500)ᵐ |
|---|---|---|---|---|
| 12 | 312 | 514 | 8.2 | 92 |
| 16 | 2,171 | 2,184 | 9.1 | 417 |
| 20 | 13,285 | 10,163 | 9.9 | 1,884 |
| 24 | 55,449 | 57,420 | 10.2 | 8,515 |
| **25** | **86,517** | **85,327** | 10.1 | **12,415** |
| 28 | 328,586 | 266,832 | 9.1 | 38,478 |

- **Growth per level, m = 14..28:** ×1.530 on B₃,₂ and ×1.490 on B₅,₂ (end-to-end, V16). Fitted: ×1.515 and ×1.502. Uniform coins say ×1.458.
- **Where the extra comes from (MEASURED, m = 14..28 geometric averages).** Z(½) tracks 27/32 per level, as 412 found: ×0.8444 on B₃,₂ and ×0.8458 on B₅,₂, against 0.84375. But Z(¼) shrinks *faster* than 125/256: ×0.466 on B₃,₂ and ×0.480 on B₅,₂, against 0.488. So the squared-weight measure sits on expensive coins more often than uniform would. My reading (HEURISTIC): the heavy paths are the ones that just went cheap, and on B₃,₂ cheap runs get followed by bills. That's the same survivor effect 412 measured on the free cone.
- **B32P freezes (V17):** N_eff < 11 at every depth. The free 7-chain has tilt 1 forever, so Z(¼) stays at about 0.021 and Z(½) at about 0.44. **That single number is the whole Lock 4/Lock 5 split.** On B₃,₂ it runs off to infinity; on B32P it never moves.

**The 12,673 correction.** (729/500)²⁵ = 12,414.75 (V14). The real tree has 86,517 effective balls at depth 25 (V15). Build 412's 14-bit test (n = 28, k = 4, so m = 25) put **about 5.3 balls per cup** into 16,384 cups, not fewer balls than cups. Your diagnosis is still right: the 0.265 is pure shot noise. For about 5 equal balls per cup, the expected ℓ¹ lumpiness is about 0.3 (HEURISTIC, standard count fluctuation), and its slow ×0.85 decay is what that small-count regime does before the ×N_eff^(−½) behavior kicks in.

### E1.1 The shot-noise law (MEASURED, exact)

**Prediction.** If π_m mod 2^K were an uncorrelated hash of the words, the expected collision excess would be exactly E[C_K] = (2^K − 1)·Σp² = (2^K − 1)/N_eff (PROVED for random hashing). So the shot ratio R_K(m) := C_K(m)·N_eff(m)/(2^K − 1) should scatter around 1, with relative spread about √(2/(2^K − 1)).

**Mean R_K over m = 16..28:**

| K | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B₃,₂ | 0.73 | 0.69 | 0.74 | 0.74 | 0.86 | 0.86 | 0.90 | 0.93 | 0.96 | 0.99 | 0.99 | 0.99 |
| B₅,₂ | 1.24 | 1.07 | 0.90 | 0.97 | 0.94 | 0.94 | 0.95 | 0.97 | 0.99 | 1.00 | 1.01 | 1.01 |
| B32P | 0.84 | 0.92 | 0.96 | 0.97 | 0.97 | 0.99 | 0.99 | 0.99 | 1.00 | 1.00 | 1.00 | 1.00 |

- **At 10–14 bits, the tree is an uncorrelated hash of N_eff balls on all three machines.** Every point at m = 16..28 lies within 4 standard deviations, worst −3.8, mean −0.3 (V19). At 14 bits it's 0.970–1.023 (V18).
- B32P obeys the same law. Its lumpiness is simply the shot noise of 10 balls.
- **A "yes, and" for your pair-cancellation idea.** On B₃,₂ the low bits (K = 3..6) run at **about 0.73× random**, over 13 consecutive levels. At K = 5 and 6 that's about 3.7 and 5.3 random-hash standard errors below 1, if the levels were independent (they aren't fully, so treat this as suggestive: MEASURED, HEURISTIC significance). Distinct B₃,₂ paths collide in the low bits *less* often than random balls would. That's genuine pair repulsion, and it isn't visible on B₅,₂.

### E1.1b The decay rate: what the 0.8 family really is (MEASURED, log-linear fits)

| quantity | B₃,₂ n = 14..28 | B₅,₂ | B32P |
|---|---|---|---|
| TV₃(ν_n) | **×0.8006** | **×0.8151** | ×0.999 |
| √E_out, E_out = 8‖ν_n − U‖² | ×0.8041 | ×0.8141 | ×0.998 |
| √C₅(π_n) | ×0.8190 | ×0.8166 | ×0.994 |
| N_eff(n)^(−½) (measured) | **×0.8125** | **×0.8160** | ×0.997 |
| √(500/729) = 10√5/27 | 0.8282 | 0.8282 | n/a |

- **Your structural claim holds.** The 8-bucket lumpiness decays like the inverse square root of the effective ball count: within 0.012 on B₃,₂ and 0.001 on B₅,₂ (V20). On B32P both are flat together.
- **The constant doesn't hold exactly.** 10√5/27 is the uniform-coin version. The real tree's balls multiply faster, so the decay is a bit faster.
- The landing law's own shot ratio, E_out·N_eff(landing)/7, averages 0.82 on B₃,₂ and 1.05 on B₅,₂ over n = 16..28. Single levels scatter from 0.4 to 3.1, which is what 7 degrees of freedom do.
- How the earlier builds line up:
  - 373's ×0.817 / ×0.820 and 407's ×0.805 sit right on the measured N_eff^(−½) rates (0.81–0.82).
  - 407's mirror-odd ×0.827 is within window noise. Windowed fits swing by ±0.05: B₃,₂ TV₃ runs ×0.78–0.80 over 14–20 and 20–28, and B₅,₂ runs ×0.80 then ×0.85–0.89.
  - 412's ×0.85 is the small-count ℓ¹ regime described above.

### E1.2 The certificates: the shutout is broken (COMPUTER-ASSISTED, exact)

For k = 1..4, the input is π_(n−k+1) mod 2^(2+3k), at the matching phase. Every comparison was done in exact rationals, with rigorous bounds on √2.
- **B1 = √2·σ̃₁·√C·m(U)/⟨π, M⟩.** This is the pairing inequality on 8 points, then the operator norm. It uses Aπ = A(π − U), which is uniform-in/uniform-out.
- **B2 = √2·σ̃₁·√C/(1 − CV(M)·√C).** The denominator is bounded by pairing too, so the **only input is one number, C**.
- **B3 = √(2 Σ_j λ_j E_j(π))/⟨π, M⟩.** This is the class split. E_j is the energy of π in lane j, computed exactly from the top-bit autocorrelation R(d) = Σ_u π(u)π(u + 2^(K−3)d). Lane 0 is charged nothing.

**Certified tree points (B1 / B2 / B3, first certified n):**

| k | B₃,₂ | B₅,₂ | B32P (bar 1/12) |
|---|---|---|---|
| 1 | 12 / 12 / **13** (n ≥ 16) | 12 / 11 / **13** (n ≥ 16) | 0 / 0 / 0 |
| 2 | 6 / 6 / 8 (n ≥ 21) | 6 / 5 / 7 (n ≥ 22) | 0 |
| 3 | 1 / 0 / 2 (n ≥ 27) | 0 / 0 / 2 (n ≥ 27) | 0 |
| 4 | 0 / 0 / 0 | 0 / 0 / 0 | 0 |
| **total B3** | **23** | **22** | **0** |

Build 412's ℓ¹ two-number certificate had 0/330. Every certificate value is at least the true TV₃ at all 330 points, and B3 ≤ B1 everywhere (V22). B2 certifies every n = 17..28 on B₃,₂ (V23).

**Slack at n = 28 (certificate ÷ truth):**

| | k = 1 | k = 2 | k = 3 | k = 4 |
|---|---|---|---|---|
| B₃,₂ | 3.1 | 10.9 | 27 | 87 |
| B₅,₂ | 2.1 | 4.8 | 16 | 42 |

**Why k = 1 wins (PROVED by the shapes, MEASURED in size).**
- Going back one more step raises the input resolution by 8×, so C grows about 8× (shot noise). It buys back one level of balls (×1.5) and a σ̃₁ factor of about 0.83.
- Net, each extra k costs roughly 8/(1.5·0.83²) ≈ 7.7× in energy. Deeper k only loses.
- The class split helps a little (B1/B3 is at most about 2), but it still charges a whole lane of 2^(3k−1) dimensions against one direction. That's exactly the rank-7 advantage the energy can't see.

**The k = 1 closed form (PROVED).** With σ̃² = 25/162 and CV² = 19/81, B2 becomes

> **TV₃(ν_n) ≤ (5/9)·√C₅(π_n) / (1 − (√19/9)·√C₅(π_n)).**

It drops below 1/18 exactly when √C₅ < 1/(10 + √19/9). In particular, **C₅ ≤ 9/1000 suffices** (V25, exact rational bounds).

The tree meets it at every n = 17..28 on B₃,₂ (V26): C₅ = 0.0102 at n = 16 and 6.9·10⁻⁵ at n = 28. Under the shot-noise law (C₅ ≈ 31/N_eff), this needs N_eff above about 3,400. That's m ≈ 17 on the data.

---

## E2. Conditional top-3-bit balance and energy contraction (`raw/E2.txt`, `raw/E2.json`)

### E2.1 The Λ = 1 bound on the tree (exact rationals)

The bound is ≥ the truth at every point (V27, the theorem, checked).

| k | B₃,₂: bound < 1/18 at | bound/TV₃ at n = 20, 28 | B₅,₂ | B32P |
|---|---|---|---|---|
| 1 | **14/29 (n ≥ 15)** | 1.5×, 2.0× | 13/29 (n ≥ 16) | 0; bound 0.50–0.55 |
| 2 | 8/28 (n ≥ 21) | 5.5×, 9.8× | 7/28 (n ≥ 22) | 0 |
| 3 | 2/27 (n ≥ 27) | 16×, 31× | 1/27 | 0 |
| 4 | 0/26 | 39×, 93× | 0/26 | 0 |

- **At k = 1 this is the best certificate on the data**, from n = 15 on B₃,₂. There it's a pure 5-bit statement: bits 2–4 of z_n are balanced given bits 0–1.
- At larger k the constant is still exactly 1, but the input starves. 2^(3k−1) fibers share N_eff balls, so each conditional law is a handful-of-balls estimate. It's the same shot-noise wall as 412, one level finer.

**Ghost fibers at n = 28 (MEASURED):**
- **B32P:** the u_low = 7 fiber holds 29.3%, 27.5%, 26.7% of the whole tree at k = 2, 3, 4. Its uniform share would be 3.1%, 0.39%, 0.05%. Inside the fiber, **w = 0 holds 97.3%, 99.9%, 100%**, so the conditional TV is 0.85–0.875 (the maximum is 7/8). That's the integer 7 sitting on its own fiber, with every top bit zero.
- **B₃,₂:** the −5 and −9 fibers hold 1.01, 0.98 (k = 2) and 1.05, 0.96 (k = 3) times their uniform share. Their conditional TVs are 0.006–0.06, which is shot-noise sized (V28).

### E2.2 Is there an L² contraction? (exact operator numbers + tree slack)

**What κ means.** κ(k) := 8σ̃₁(k)² is the exact worst-case gain from input collision excess at resolution 2^(2+3k) to output excess on the 8 buckets.

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| κ worst phase, B₃,₂ | **100/81** | 1.41 | 1.42 | 1.25 | 1.24 | 0.64 | 0.20 |
| κ worst phase, B₅,₂ | 100/81 | 1.41 | 1.51 | 1.27 | 1.25 | 1.06 | 0.19 |
| κ worst phase, B32P | 100/81 | 1.31 | 1.30 | 1.09 | 0.83 | 0.42 | 0.29 |

- **Taken at face value, the operator contracts energy (κ < 1 at every phase tested) only from k = 6 on B₃,₂, k = 5 on B32P, and k = 7 on B₅,₂** (COMPUTER-ASSISTED; k = 6 and 7 use 8 and 3 phases).
- The q ≡ 4 (mod 8) lane, j = 4 (which contains part of 407's Ker(D₁) modes), isn't special: at the depth-0 phase its gain for k ≥ 2 ranges from 0.06 to 0.75, like the others.
- **This contraction is worthless on the tree.** The chain κ(k)·C_(2+3k) against the true E_out overshoots at n = 28 by:

  | | k = 1 | k = 2 | k = 3 | k = 4 |
  |---|---|---|---|---|
  | B₃,₂ | 7.6× | 160× | 1,753× | 21,103× |
  | B₅,₂ | 3.9× | 38× | 550× | 5,396× |

- The finer input is shot-noise-loaded 8× per step, so a single-ball energy contraction can never pay for the resolution it reads. **The useful contraction lives in the measure (N_eff grows), not in the operator** (HEURISTIC summary of the above).

---

## E3. Scoreboard (`raw/key3_verify.txt`: **30/30**, 29 math and data checks plus the name scan)

| Lock | What a key must say | Key 3.1 (Round 2) | How |
|---|---|---|---|
| 1 (C1, 4/2) | bounded | ✅ | carried from Key 2.0 / 3.0 |
| 2 (C2, TWIN98, full 3/2) | bounded | ✅ | carried |
| 3 (C3, ghosts −5, −9) | unbounded | ✅ | carried; the ghost fibers sit at uniform share on the positive tree (E2.1) |
| 4 (C4, B32P, B₅, 5x + 1) | bounded | ✅ | carried. New detector: **N_eff frozen at about 10** and the 7-fiber at 27% with w = 0 at 100%. Zero certified points under every certificate. |
| 5 (B₃,₂: TV₃ < 1/18 for all n ≥ n₀) | prove it | ❌ **reduced to one scalar** | PROVED: C₅(π_n) ≤ 9/1000 for n ≥ n₀ ⟹ Lock 5. Data: holds for n = 17..28. The all-n statement is OPEN. |

## Controls

| control | result |
|---|---|
| Engine cross-check | TV₃(ν_n) from `tree413.c` equals `key3ghost412`'s exact k = 1 split for every n = 0..28 on all three machines (V21) ✓ |
| `lib413.landing` against `lib412.landing` | identical, k = 1..4, 3 phases, 3 machines ✓ |
| Negative control (one bit lower) | the fiber law breaks on 94% of pairs ✓ |
| Positive control B32P | N_eff frozen; 0 certified points; the 7-fiber caught ✓ |
| Inequality sanity | certificates ≥ truth at all 330 points; conditional bound ≥ truth at all 330 points ✓ |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** (`raw/harness.txt`) ✓ |
| `namescan411.py build413.md` | **NAME SCAN CLEAN**, 0 hits (`raw/namescan.txt`) ✓ |

## Status ledger

| Statement | Tag |
|---|---|
| Top-3-bit fiber law: same coins and weights, bucket b + P^(k−1)w; any prefix, any phase | PROVED + 3.1·10⁹ path checks, 0 violations |
| Fiber sums of A_k vanish; conditional bound with constant 1 | PROVED |
| A_kA_kᵀ is circulant; eigenvectors are the bucket characters; exact eigenvalues a + b√2 in conjugate pairs; rank exactly 7 | PROVED + exact (468 cases) |
| Each bucket character occupies one frequency lane q ≡ −j mod 8; lane 0 is empty | PROVED (lane 0) / COMPUTER-ASSISTED (lane counts, float with a 10¹⁰ gap) |
| k = 1: σ̃_j = 5√2/18 for all j; CV² = 19/81; κ(1) = 100/81 | PROVED |
| σ̃₁(k) is bounded by about 0.44, not monotone; median about ×0.83 per k on all machines, B32P included | COMPUTER-ASSISTED (exact per phase) |
| N_eff = Z(½)²/Z(¼) = 1/Σp² | PROVED + exact on the trees |
| Uniform-coin rate 729/500; (729/500)²⁵ = 12,414.75 | PROVED (arithmetic) |
| Real N_eff grows ×1.49–1.53 per level (B₃,₂, B₅,₂); N_eff(25) about 86,000; B32P frozen at about 10 | MEASURED (exact, m ≤ 28) |
| C_K = (2^K − 1)/N_eff within random scatter for K = 10..14 | MEASURED |
| B₃,₂ low bits (K = 3..6) collide at about 0.73× random | MEASURED; significance HEURISTIC |
| TV₃ decay tracks the measured N_eff^(−½), ×0.80–0.82, not 10√5/27 | MEASURED (fits) |
| 45 tree points certified (k ≤ 4); k = 1 closes for n ≥ 16 | COMPUTER-ASSISTED (exact) |
| TV₃ ≤ (5/9)√C₅/(1 − (√19/9)√C₅); C₅ ≤ 9/1000 ⟹ TV₃ < 1/18 | PROVED |
| Energy contraction κ < 1 only from k ≥ 6–7, and it is dominated by 8×-per-step input noise | COMPUTER-ASSISTED / HEURISTIC |
| **C₅(π_n) ≤ 9/1000 for all n ≥ n₀** | **OPEN, and it is now the whole of Lock 5** |

## Audit 269 placement

| Result | Tag | Bucket | Breaks the wall? |
|---|---|---|---|
| Fiber law, circulant spectrum, character lanes | PROVED | A | No: it sharpens the tools, and it explains exactly what A_k can see |
| k = 1 closed-form certificate | PROVED | A | No: it is a reduction. Lock 5 ⟸ one 5-bit collision inequality |
| Shot-noise law, N_eff separation of B₃,₂ and B32P | MEASURED | C | No, but it's the cleanest Lock 4 vs Lock 5 detector so far |
| 0.828 replaced by the measured N_eff^(−½) | MEASURED | C | No |
| Operator L² contraction at large k | COMPUTER-ASSISTED | D (no-go for "contract in the operator") | No |

## The exact remaining gap, and what I'd weld next

The whole of Lock 5 is now **C₅(π_n) ≤ 9/1000 for all n ≥ n₀**. Write C₅ as a pair sum over words: C₅ = 32·Σ_(W,W′) p(W)p(W′)·[r_W ≡ r_W′ mod 32] − 1. That splits cleanly:

1. **The diagonal, W = W′: N_eff → ∞.** This half involves no residues at all, just the two tilted totals Z(½) and Z(¼). It fails on B32P (frozen at about 10) and runs away on B₃,₂. It still needs the coin statistics *under the squared tilt*, which aren't uniform (×0.458 against 0.488). But it's a one-number transfer question, so it may be the cheapest thing on the board to attack directly.
2. **The off-diagonal, W ≠ W′: distinct paths must not collide mod 32 more than about 1/32 of the time, weight-averaged.** This is the real wall, and on B₃,₂ the data says it's *better* than random (0.73×).

   The natural weld is to **split every pair by its split depth**, the last common ancestor j levels up.
   - Pairs that split long ago should have forgotten each other by the carry scrambling, exactly as the 10–14-bit shot law suggests.
   - Pairs that split recently are a finite, explicit kernel: two siblings t = c and c + 4 from a common image, pushed j levels.

   If the "recent split" kernel has a computable collision rate and the "old split" pairs decorrelate geometrically in j, then C₅ ≤ (constant)/N_eff + (geometric tail), and Lock 5 follows from the diagonal half. That's the build I'd run next: the split-depth collision profile, exact, on all three machines.
