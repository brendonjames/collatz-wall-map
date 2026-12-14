# Build 309: the ×2ᵏ carry automata, exact thinning constants, and mod-2ᵏ equidistribution of 𝒞₃

Folder: `spectral309/`. The script is `scripts/spectral309.py`, with modes `P0`, `E1` and `CTRL`. Outputs are in `raw/`. The campaign synthesis is `harness294/MASTER_BRIEF_278_309.md`.

## The short version

1. **The whole spectrum of A_k is in closed form, for every k (PROVED):**

   **det(xI − A_k) = x·(x − 2)·(x² − 2)·(x⁴ + 2)·(x⁸ + 2)···(x^(2^(k−1)) + 2).**

   - Exact sympy factorizations confirm it for k = 1…6. numpy spectra for k ≤ 11 show exactly one eigenvalue on |z| = 2 and |λ₂| = √2.
   - **So |λ₂| = √2 for every k ≥ 2, and the gap ratio is 1/√2 per trit, independent of k.**
   - The reason is the nicest thing in this build. **The carry state is the running residue mod 2ᵏ in disguise.** Each factor x^(2^(L−1)) + 2 is one "Fourier layer", the characters of exact order 2ᴸ.
2. **The thinning constants are exact and simple (PROVED):**

   **κ_k = |𝒞₃ ∩ [0, 2ᵏ)| / 2ᵏ.**

   - That gives 1, 3/4, 1/2, 1/2, 3/8, 1/4, 1/4, 39/256, 1/8, 7/64, 1/16, 1/16 for k = 1…12.
   - Your (0.7742)ᵏ is the right *trend*. The exact value carries the "mantissa wobble" you predicted, and it explains why k = 3 and k = 4 give the same 1035 ≈ 1039: 𝒞₃ ∩ [0, 8) and 𝒞₃ ∩ [0, 16) both have density exactly 1/2.
3. **Your one-page theorem holds, with an exact closed form for the cosine product (PROVED).**
   - Over one period of 3ʲ mod 2ᴸ (L ≥ 3), ∏|cos(π·u·3ʲ/2ᴸ)| = **2^(1/2 − 2^(L−2))** for every odd u. Your L = 3 value 2^(−3/2) and L = 4 value 2^(−7/2) are the first two cases.
   - So 𝒞₃ ∩ [0, 3ᴰ) puts 2^(D−k)(1 + o(1)) elements in **every** class mod 2ᵏ, uniformly while 2^(k−2) is somewhat below D. This is the exact dual of Build 278's (2/3)^g theorem.
   - **The base-4 control dies exactly as you predicted:** κ⁽⁴⁾ = 1 for every k.
4. **One relabeling.** Build 282's counts 2047, 1551, 1035, 1039, 771, 516 are k = **1…6**, not 0…5. 2047 = 2¹¹ − 1 is doubling, which is a bijection onto even {0,1}-strings.

---

## P0. Premise checks (`raw/P0.txt`)

### P0.1 The automaton against Build 282

A_k has carry states c ∈ [0, 2ᵏ). Reading the input digit d ∈ {0, 1, 2}, we compute 2ᵏ·d + c = 3c′ + e and keep the edge only if e ∈ {0, 1}. At the end, the carry is flushed by requiring c itself to lie in 𝒞₃. This is the same convention as `borrowlaw282/scripts/e2_282.py`: count 1 ≤ v < 3¹¹.

| k | automaton | brute force | Build 282 |
|---|---|---|---|
| 1 | 2047 | 2047 | 2047 |
| 2 | 1551 | 1551 | 1551 |
| 3 | 1035 | 1035 | 1035 |
| 4 | 1039 | 1039 | 1039 |
| 5 | 771 | 771 | 771 |
| 6 | 516 | 516 | 516 |

All six agree exactly.

### P0.2 Cosine products over one period (50-digit check, `raw/P0.txt`)

| L | period of 3ʲ mod 2ᴸ | ∏ over one period | closed form |
|---|---|---|---|
| 2 | 2 | 0.5 | 2⁻¹ (the period covers all odd residues) |
| 3 | 2 | 0.35355… | 2^(−3/2) |
| 4 | 4 | 0.088388… | 2^(−7/2) |
| 5 | 8 | 0.0055243… | 2^(−15/2) |
| 6–10 | 16…256 | … | 2^(1/2 − 2^(L−2)), matching to 40 digits |

Base 5 gives the same products: 5 also generates an index-2 subgroup of the odd residues mod 2ᴸ. The one exception is L = 2, where 5 ≡ 1 mod 4, so the period is 1 and the product is 2^(−1/2).

**Proof of the closed form (PROVED).**
- Over *all* odd x mod 2ᴸ, |cos(πx/2ᴸ)| = |sin(π(2^(L−1) − x)/2ᴸ)|, and 2^(L−1) − x runs over the odd residues again.
- The product of sin(πy/N) over 0 < y < N is N/2^(N−1). Dividing out the even y (that is, N/2 in place of N) leaves ∏_odd = 2·2^(−2^(L−1)) = 2^(1 − 2^(L−1)).
- For L ≥ 3, the powers of 3 form half of the odd residues (the classes ≡ 1, 3 mod 8). Its two cosets u·⟨3⟩ are swapped by x ↦ −x, which doesn't change |cos|. So each coset carries exactly the square root: **2^(1/2 − 2^(L−2))**. ∎

**Base 4 (PROVED).** 4ʲ ≡ 0 mod 2ᴸ once 2j ≥ L, so those factors are |cos(0)| = 1. No decay, so no equidistribution.

---

## E1. Spectrum, thinning, equidistribution (`raw/E1.txt`, `raw/CTRL.txt`)

### E1.1 The characteristic polynomials (exact, sympy)

| k | states | det(xI − A_k) |
|---|---|---|
| 1 | 2 | x(x − 2) |
| 2 | 4 | x(x − 2)(x² − 2) |
| 3 | 8 | x(x − 2)(x² − 2)(x⁴ + 2) |
| 4 | 16 | … · (x⁸ + 2) |
| 5 | 32 | … · (x¹⁶ + 2) |
| 6 | 64 | … · (x³² + 2) |

- **It does not factor into linear terms over ℤ.** Only the eigenvalues 2, 0 and ±√2 are "nice". The other layers sit on the circles |λ| = 2^(1/2^(L−1)) (the 2^(L−1)-th roots of −2), which approach 1 as L grows.
- numpy (MEASURED) for k = 1…11: ρ = 2.000000000000, exactly one eigenvalue on |z| = 2, |λ₂| = 1.414213562373, and exactly one zero eigenvalue every time.

**Why (PROVED for every k).**
1. **Carry = residue.** After reading the bottom D digits v_D of v, the output so far is out_D = 2ᵏ·v_D − c·3ᴰ, and it lies in 𝒞₃ ∩ [0, 3ᴰ). Reducing mod 2ᵏ gives **c ≡ −out_D·3^(−D) mod 2ᵏ**, and 0 ≤ c < 2ᵏ, so the carry *is* the output's residue, read through 3^(−D).
2. **The transitions are c ↦ (c − e)·3⁻¹ mod 2ᵏ** for e ∈ {0, 1}. The input digit is forced: d = (3c′ + e − c)/2ᵏ is an integer in [0, 2], because 3c′ + e − c ∈ (−2ᵏ, 3·2ᵏ) and is divisible by 2ᵏ. So A_k = P₀ + P₁, a sum of two permutation matrices.
3. **In the character basis**, ψ_r(c) = e(rc/2ᵏ), the matrix acts as ψ_r ↦ (1 + e(−3⁻¹r/2ᵏ))·ψ_(3⁻¹r). So it moves characters around the orbits r ↦ 3⁻¹r and multiplies by (1 + e(·)) at each step.
   - On an orbit of length ℓ, the eigenvalues are the ℓ-th roots of the product of the weights.
   - r = 0 gives x − 2.
   - r = 2^(k−1) (order 2) gives x − (1 + e(1/2)) = x.
   - Order 4: one orbit {1, 3} with weights (1 + i)(1 − i) = 2, giving x² − 2.
   - Order 2ᴸ, L ≥ 3: two orbits of length 2^(L−2) whose weight products are conjugate. Each has modulus √2 (the closed form above times 2^(2^(L−2))), and their real part is 0. So they give (x^ℓ − i√2)(x^ℓ + i√2) = **x^(2^(L−1)) + 2**. ∎

So the "spectral gap of the carry chain" is the Fourier decay of 𝒞₃ mod 2ᵏ, layer by layer. It depends only on the base: 3 generates the same half of the odd classes at every level. It doesn't depend on any digit pattern, which is exactly why every digit statistic in Builds 282–305 relaxed to random so fast.

### E1.2 Thinning constants (PROVED formula, COMPUTER-ASSISTED convergence check)

**Theorem.** κ_k := lim N_k(D)/2ᴰ = |𝒞₃ ∩ [0, 2ᵏ)|/2ᵏ.

*Proof.*
- Write m = 2ᵏ·v < 2ᵏ·3ᴰ, with m ∈ 𝒞₃, as m = h·3ᴰ + ℓ, where ℓ ∈ 𝒞₃ ∩ [0, 3ᴰ) and h ∈ 𝒞₃ ∩ [0, 2ᵏ).
- 2ᵏ | m means ℓ ≡ −h·3ᴰ mod 2ᵏ. For each h, E1.3 says the number of such ℓ is 2^(D−k)(1 + o(1)).
- Sum over the |𝒞₃ ∩ [0, 2ᵏ)| choices of h. ∎

| k | κ_k exact | N_k(D)/2ᴰ at D = 11 / 20 / 30 / 40 | (0.7742)ᵏ |
|---|---|---|---|
| 1 | 1 | 0.9995 / 1.0000 / 1.0000 / 1.0000 | 0.774 |
| 2 | 3/4 | 0.7573 / 0.7505 / 0.7500 / 0.7500 | 0.600 |
| 3 | 1/2 | 0.5054 / 0.5005 / 0.5000 / 0.5000 | 0.464 |
| 4 | 1/2 | 0.5073 / 0.5002 / 0.5000 / 0.5000 | 0.359 |
| 5 | 3/8 | 0.3765 / 0.3751 / 0.3750 / 0.3750 | 0.278 |
| 6 | 1/4 | 0.2520 / 0.2501 / 0.2500 / 0.2500 | 0.215 |
| 7 | 1/4 | 0.2480 / 0.2501 / 0.2500 / 0.2500 | 0.167 |
| 8 | 39/256 | 0.1465 / 0.1524 / 0.1523 / 0.15234 | 0.129 |
| 9 | 1/8 | 0.1226 / 0.1250 / 0.1250 / 0.1250 | 0.100 |
| 10 | 7/64 | 0.1123 / 0.1095 / 0.1094 / 0.1094 | 0.077 |
| 11 | 1/16 | 0.0571 / 0.0626 / 0.0625 / 0.0625 | 0.060 |
| 12 | 1/16 | 0.0532 / 0.0624 / 0.0625 / 0.0625 | 0.046 |

- At D = 40, every k ≤ 12 sits within 5·10⁻⁷ of κ_k.
- The approach goes like (√2/2)ᴰ = 2^(−D/2), as λ₂ predicts. For example, at k = 2 the error drops from 7·10⁻³ to 5·10⁻⁴ between D = 11 and D = 20.
- log₂κ_k / k → log₃2 − 1 = −0.36907. It measures −0.3604 at k = 40 and −0.3671 at k = 200 (digit DP). So κ_k ≍ 2^(−k(1 − log₃2)): your (0.7742)ᵏ, up to the bounded wobble of |𝒞₃ ∩ [0, 2ᵏ)| against 2^(k·log₃2).

### E1.3 Theorem: uniform mod-2ᵏ equidistribution of 𝒞₃ (PROVED)

Let S_D(a) = #{m ∈ 𝒞₃ ∩ [0, 3ᴰ) : m ≡ a mod 2ᵏ}. Then

  |S_D(a) − 2^(D−k)| ≤ 2ᴰ · max over 2 ≤ L ≤ k of 2^((1/2 − 2^(L−2))·⌊D/2^(L−2)⌋).

*Proof.*
1. Expand in characters: S_D(a) = 2⁻ᵏ Σ_r e(−ra/2ᵏ)·Σ_m e(rm/2ᵏ).
2. Because 𝒞₃ ∩ [0, 3ᴰ) = {Σ ε_j 3ʲ}, the inner sum factors: Σ_m e(rm/2ᵏ) = ∏_(j<D) (1 + e(r·3ʲ/2ᵏ)). Its modulus is 2ᴰ·∏|cos(π·r·3ʲ/2ᵏ)|.
3. **r = 0** gives the main term 2^(D−k).
4. **r of order 2** gives exactly 0, because the j = 0 factor is cos(π/2). That's why parity splits exactly in half.
5. **r of order 2ᴸ, L ≥ 2:** write r/2ᵏ = u/2ᴸ with u odd. The factors repeat with period 2^(L−2) (period 2 when L = 2), and each full period contributes the closed form 2^(1/2 − 2^(L−2)), or 1/2 for L = 2. Every leftover factor is ≤ 1.
6. Average the 2ᵏ − 1 error terms. ∎

**What it covers.**
- Per trit, layer L decays like 2^(−1 + 2^(1−L)). That is close to the full 1/2, but the per-period bonus only arrives after 2^(L−2) trits.
- So the error relative to 2^(D−k) goes to 0 as soon as D·(1 − 2^(1−k)) exceeds k + 2^(k−2). That means uniformly for k up to about log₂D.
- An exact count for D = 10 and 14 with k ≤ 8 sits under the bound in every case. For example, at D = 14, k = 5, the maximum deviation is 10 against 2ᴰ/2ᵏ = 512.

**The duality with Build 278:**
- **278:** powers of 2 spread evenly over trit blocks mod 3^g. That's (2/3)^g, uniform for g ≤ 0.075r.
- **309:** {0,1}-ternary numbers spread evenly mod 2ᵏ, uniform for k ≲ log₂D.
- 309's range is much shorter (log D, not linear in D). That's because 3 generates only half the odd classes mod 2ᴸ, so a character of order 2ᴸ only feels one cosine per 2^(L−2) trits.

### Controls (`raw/CTRL.txt`)

| control | result |
|---|---|
| **Base 4** | N_k/2ᴰ = 1 − 2⁻ᴰ for **every** k = 1…8. An element of 𝒞₄ is divisible by 2ᵏ iff its bottom ⌈k/2⌉ digits are 0, which has probability 2^(−⌈k/2⌉), not 2^(−k). That exactly cancels the extra room below 2ᵏ·4ᴰ. **κ⁽⁴⁾ = 1 forever**, as you predicted. The Fourier factors are frozen at 1. |
| **Base 5** | N_k(10)/2¹⁰ = 0.999, 0.483, 0.483, 0.240, 0.245, 0.121, 0.081, 0.064, tracking |𝒞₅ ∩ [0, 2ᵏ)|/2ᵏ = 1, 1/2, 1/2, 1/4, 1/4, 1/8, 5/64, 1/16. Same theorem, since 5 is odd with an index-2 orbit. |
| **#406 itself** | powers of 2 are one orbit, not a density. Equidistribution of 𝒞₃ mod 2ᵏ says 2ᵏ | m for about 2⁻ᵏ of 𝒞₃, which is exactly what the k = n slice (v = 1) of the automaton reads. It cannot see whether the single point 2ⁿ is in 𝒞₃. |
| **Ghosts −5, −9** | not in this build's frame. A_k counts nonnegative {0,1}-strings. |

---

## E2. Campaign synthesis

`harness294/MASTER_BRIEF_278_309.md` is written and checked against the files.
- All 32 report files from `build278.md` to `build308.md`, plus this one, are confirmed on disk.
- New benchmark rows: multi-bit #406, the weight-2 identity, mod-2ᵏ equidistribution, tube variance, B₅,₃, and the tube frontier at 262,144 with the open record cell.
- New barrier entries 32–35, a tally update, and the folder index through 309.
- `blindspot_harness.py --selftest` was re-run: **SELFTEST PASSED**.

---

## Audit 269 placement

| finding | tag | bucket | closure axis | touches the empty cell? |
|---|---|---|---|---|
| det(xI − A_k) = x(x−2)(x²−2)∏_(L=3..k)(x^(2^(L−1)) + 2); \|λ₂\| = √2 for all k ≥ 2 | PROVED (all k), sympy-exact k ≤ 6, numpy k ≤ 11 | A | digit-level mixing | No |
| Carry state = output residue mod 2ᵏ through 3^(−D) | PROVED | A | — | No |
| κ_k = \|𝒞₃ ∩ [0, 2ᵏ)\|/2ᵏ; log₂κ_k/k → log₃2 − 1 | PROVED | A | — | No |
| One-period cosine product = 2^(1/2 − 2^(L−2)) | PROVED | A | — | No |
| Uniform mod-2ᵏ equidistribution of 𝒞₃ for k ≲ log₂D | PROVED | A/C (density statement) | dual of (2/3)^g | No: 2ⁿ is a single orbit, not a density |
| Base-4 κ = 1, base-5 analogue | PROVED / COMPUTER-ASSISTED | control | — | — |
| MASTER_BRIEF_278_309 | — | — | — | — |

## Standing benchmarks after 309

- 𝒞₃ is equidistributed mod 2ᵏ (PROVED, uniform for k ≲ log₂D), and 2ⁿ is equidistributed in trit blocks mod 3^g (278/301). Both of #406's two densities are now under control, and #406 itself, a single orbit meeting a single Cantor set, is untouched.
- The ×2ᵏ carry automaton has its full spectrum in closed form, with gap ratio 1/√2 per trit for every k.
- Build 307's record cell [122224, 122225] was still being run out when this build closed.
