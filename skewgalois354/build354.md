# Build 354: the mirrors of the skew rings, and why no symmetry can see positivity

Folder: `skewgalois354/` (`scripts/skewgalois354.py`, `raw/`, this file).
Synced from disk first: `dual32_353/`, `skewduality352/` (the brief's `skewseam352/` doesn't exist), `walshcoin305/` (the −14 − y mirror), `blindspot280/`, `xray322/UNIVERSAL_SEAM_SPEC.md`, `harness294/`.
Everything is exact fractions and integers.

---

## The short version

1. **The ghost-midpoint mirror is the only nontrivial affine symmetry, on every two-digit ring (PROVED + searched).** The proof takes three lines. Suppose M(y) = ay + b carries branch i to branch π(i). Then a·e_i + q·b = p·b + e_{π(i)}.
   - π = identity forces a = 1, b = 0.
   - π = swap forces **a = −1, b = −(e₀ + e₁)/(p − q)**.
   - The branch classes then line up automatically.

   On all five rings:
   - B₃,₂: −14 − y;
   - ceiling ring: −1 − k;
   - odd relay: −u;
   - B₅: −4 − y;
   - B₅,₂: −6/17 − y, which does **not** send integers to integers.

   Each one swaps the two ghosts and intertwines on 979–4,000 test points with 0 failures. A brute-force search over integer pairs (a, b) with |a|, |b| ≤ 60 finds **exactly** these, plus the identity.

2. **Rigidity (PROVED + COMPUTER-ASSISTED).**
   - A never-stretching bijection that commutes with the shift has its output digit 0 depending only on input digit 0. Shift-commutation then makes it digitwise, so it's the identity or the flip.
   - For general sliding rules with windows up to 4 (65,536 rules), I asked for two things: a bijection on every periodic set with period ≤ 12, and a first input symbol that can be read back from a finite stretch of output. **Only identity and flip pass, at every window size.** The plain shifts pass the first test and fail the second, which is why the second test is there.

3. **Your flip identity is exact, and it doubles the half-tube question rather than halving it.** ε_t(−1 − k) = 1 − ε_t(k) held on [−20000, 20000] with 0 failures, so δ_t(−1 − k) = 1 − δ_t(k). Negative integers in the lower half tube are exactly positive integers in the upper half tube.
   - I censused every integer with |k| < 2²⁶.
   - **Negatives do at least as well as positives:** best depth **61 at k = −2,747,123**, against 59 at 60983717 for positives.
   - The depth histograms match: 267 vs 271 at depth 40, and 16 vs 17 at depth 49.
   - So the upper tube is the half tube's statistical twin. "Only 0 lies in the tube" is open on both sides, with the same 2.41-per-bit record law.

4. **The difference-ring no-go is a theorem with real witnesses (PROVED).** Every identity of the difference ring holds at every 2-adic point. I checked four of them, 40 steps each, on 8 points: 0 failures.

   Every periodic word is realized by a rational point, so no identity can exclude a positive cycle without also excluding these, all verified exactly:
   - −1 (word 1), −5 (110), **−17 (11110111000)**, 1/5, 23/5, 76/5 (00111) and 251/13 (11101100) on 3x+1;
   - 13, 17 and 1 on 5x+1.

   The mirror itself fails too: it sends every positive integer to a negative one, with infinite binary weight. On B₃,₂ it pairs the 388 positive 4-step relays in [1, 99986] with exactly 388 negative ones.

**Premise fixes.**
- −17's parity word is **11110111000** (U = 7), not 11101101000.
- The difference-ring step is σ(x) = ((1 + 2e₀)x + e₀)/2. The brief's ((2 + e₀)x + e₀)/2 gives σ(4) = 4 instead of 2.
- 3x+1 and 5x+1 have **no** affine mirror at all. Their two branches have different slopes, so a·x/2 + b = (m(ax + b) + 1)/2 forces a = 0. x ↦ −x conjugates 3x+1 to 3x − 1 (0 failures on [−5000, 5000]); it isn't a self-symmetry.

**Wall break: No.** The symmetry group is as small as it can be (ℤ/2), and its one nontrivial element swaps positive with negative. Any argument that respects the symmetry must treat y and −14 − y alike, and the negative side genuinely has survivors (the ghosts, and the 388 mirrored relays).

---

## P0. Classification (`raw/P0.txt`)

### P0.1 Affine mirrors (PROVED)

Branch i acts on its residue class r_i = −e_i·p⁻¹ mod q by f_i(y) = (py + e_i)/q. For M(y) = ay + b we need M(f_i(y)) = f_{π(i)}(M(y)):

  a(py + e_i)/q + b = (p(ay + b) + e_{π(i)})/q ⟺ a·e_i + q·b = p·b + e_{π(i)} ⟺ (q − p)b = e_{π(i)} − a·e_i.

- **π = id:** (q − p)b = e_i(1 − a) for i = 0 and 1. Since e₀ ≠ e₁, this needs a = 1, and then b = 0.
- **π = swap:** subtracting the two equations gives e₁ − e₀ = a(e₀ − e₁), so a = −1 and b = (e₀ + e₁)/(q − p). The classes match automatically: −r₀ + b ≡ e₀p⁻¹ + b, and (q − p)b = e₀ + e₁ gives b ≡ −(e₀ + e₁)p⁻¹, so −r₀ + b ≡ −e₁p⁻¹ = r₁.

| ring | p/q, e | mirror | ghosts swapped | test points / failures | integers → integers |
|---|---|---|---|---|---|
| B₃,₂ | 9/8, {5, 9} | −14 − y | −5 ↔ −9 | 979 / 0 | yes |
| ceiling | 3/2, {0, 1} | −1 − k | 0 ↔ −1 | 4000 / 0 | yes |
| odd relay | 3/2, {−1, +1} | −u | 1 ↔ −1 | 2053 / 0 | yes |
| B₅ | 5/4, {1, 3} | −4 − y | −1 ↔ −3 | 1973 / 0 | yes |
| B₅,₂ | 25/8, {1, 5} | −6/17 − y | −1/17 ↔ −5/17 | 1033 / 0 | **no** |

The brute-force search over integers |a|, |b| ≤ 60 and both branch permutations, on 300 random points per ring, returns exactly {(1, 0, keep), (−1, b*, swap)} on the four integer rings.

### P0.2 Rigidity (PROVED; COMPUTER-ASSISTED for windows ≤ 4)

**Never-stretching case (PROVED, 3 lines).** If Φ never stretches, sequences that agree in digit 0 have images that agree in digit 0, so Φ(x)₀ = φ(x₀). Commuting with the shift gives Φ(x)_t = Φ(σᵗx)₀ = φ(x_t). Bijectivity makes φ a permutation of {0, 1}, so **Φ is the identity or the flip**. On the rings, the flip is exactly the mirror M.

**General sliding rules.** Φ(x)_t = φ(x_t..x_{t+w−1}). A rule survives if:
- it is a bijection on every Fix(σᴾ), P ≤ 12; and
- for some n ≤ 10, the image of every input word of length n + w − 1 determines that word's first symbol.

| window | rules | surviving |
|---|---|---|
| 1 | 4 | identity, flip |
| 2 | 16 | identity, flip |
| 3 | 256 | identity, flip |
| 4 | 65,536 | identity, flip |

Without the second test, the plain shift σ and its flipped version survive, giving 4, 6 and 16 rules at windows 2, 3 and 4. That's because σ permutes each periodic set but is 2-to-1 on infinite sequences.

---

## E1. The flip and the half tube (`raw/E1.txt`)

### E1.1 The identity (PROVED + 0 failures)

On the ceiling ring, M(k) = −1 − k is bitwise complement in ℤ₂, and it commutes with ⌈3k/2⌉ (348). So ε_t(−1 − k) = 1 − ε_t(k). Plugging into δ_t = (1/3)Σ_s ε_{t+s}(2/3)ˢ, and using (1/3)Σ(2/3)ˢ = 1, gives **δ_t(−1 − k) = 1 − δ_t(k)**. Checked on k ∈ [−20000, 20000] for 64 digits: 0 failures.

Consequences:
- k ≥ 1 sits in the lower tube (every tail < 3/2) for N steps ⟺ −1 − k ≤ −2 sits in the upper tube (every tail > 3/2, with completion 1^∞) for N steps.
- On the real side, {(3/2)ᵗξ} ∈ (1/2, 1) for all t ⟺ {(3/2)ᵗ(−ξ)} ∈ (0, 1/2) for all t. The cell of −ξ is −1 − ⌊ξ⌋. So the brief's equivalence holds: positive upper-tube reals ↔ negative lower-tube cells. This is PROVED given 321/349's cell-to-word dictionary.

### E1.2 Positives vs negatives, every integer with |k| < 2²⁶ (COMPUTER-ASSISTED)

I enumerated the 58,750 legal residues mod 2²⁶. A residue r gives the positive integer r and the negative integer r − 2²⁶. Then I rang each one down exactly until it died.

| | best depth | at k | count at depth ≥ 40 / 45 / 50 / 55 |
|---|---|---|---|
| positives (lower tube) | 59 | 60983717 | 1027 / 215 / 42 / 9 |
| negatives (lower tube) = positives' upper tube | **61** | **−2,747,123** | 976 / 226 / 50 / 16 |

Best depth by octave of |k|:

| o (\|k\| ∈ [2^{o−1}, 2^o)) | 16 | 18 | 20 | 22 | 23 | 24 | 26 |
|---|---|---|---|---|---|---|---|
| positives | 35 | 38 | 46 | 46 | 54 | 58 | 59 |
| negatives | 39 | 43 | 51 | **61** | 59 | 58 | 57 |

(Depth here counts legal digits, so it's 321's cell depth minus 1.)

**Verdict.** The negative side is not emptier than the positive side. It's the same 2.41-per-bit law with its own lucky records, and −2,747,123 beats every positive cell below 2²⁶. Asking "is 0 the only integer anywhere in the tube?" doesn't add leverage. It **doubles** the open question, one copy per sign, and the mirror swaps the copies.

---

## E2. The difference-ring no-go (`raw/E2.txt`)

### E2.1 The witnesses (all exact)

| map | start | period | parity word | U | 2ᴸ − mᵁ | periodic point of the word |
|---|---|---|---|---|---|---|
| 3x+1 | −1 | 1 | 1 | 1 | −1 | −1 ✓ |
| 3x+1 | −5 | 3 | 110 | 2 | −1 | −5 ✓ |
| 3x+1 | −17 | 11 | **11110111000** | 7 | −139 | −17 ✓ |
| 3x+1 | 76/5 | 5 | 00111 | 3 | 5 | 76/5 ✓ |
| 3x+1 | 251/13 | 8 | 11101100 | 5 | 13 | 251/13 ✓ |
| 3x+1 | 1/5, 23/5 | 3, 5 | 100, 11010 | 1, 3 | 5 | ✓ |
| 5x+1 | 13 | 7 | 1110000 | 3 | 3 | 13 ✓ |
| 5x+1 | 17 | 7 | 1100100 | 3 | 3 | 17 ✓ |
| 5x+1 | 1 | 5 | 11000 | 2 | 7 | 1 ✓ |

### E2.2 The meta no-go (PROVED)

The difference ring ℚ[x, e₀, e₁, …] has e_t² = e_t, σ(e_t) = e_{t+1}, and **σ(x) = ((1 + 2e₀)x + e₀)/2**. Any identity in it is a polynomial statement that becomes true at **every** point once you substitute a 2-adic number x and its parity sequence, because that's what the ring describes. I checked the step law, e₀² = e₀, e₀ = x mod 2, and the L-step unrolling 2ᴸσᴸ(x) = 3^{U_L}x + C_L for L = 1..40, on −1, −5, −17, 76/5, 251/13, 27, 97 and 7/3: **0 failures**.

Every periodic parity word W has a rational periodic point x(W) = C_W/(2ᴸ − 3ᵁ). So any identity-based argument that excluded positive cycles would have to exclude a word without excluding its rational point, and the identity can't tell the difference. The table above shows such points occur with both signs and with fractional values.

### E2.3 The mirror never preserves positivity (PROVED)

Every mirror has b ≤ 0 and slope −1, so M(ℤ_{>0}) ⊂ (−∞, 0). On the four integer rings, M(y) for y ≥ 1 is a negative integer and so has a 1^∞ tail, which means **infinite binary weight**. "Finite weight" picks out ℤ_{≥0}, and the mirror throws that set entirely onto the other side (the brief's infinite-weight mirror theorem, two lines).

On B₃,₂, the relay word of −14 − y is the flipped relay word of y, of the same length, for all y ∈ [−200000, 200000]: 0 failures out of 400,001. There are exactly **388** positive y ∈ [1, 99986] and **388** negative y ∈ [−100000, −15] relaying 4 steps, paired one-to-one. A symmetry-respecting argument would have to kill those negative relays too, and the negative side contains true eternal relays (−5, −9).

---

## Controls (`raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`)

- **C1 (base 4, 4/2):** 4 has no inverse mod 2, so both branches sit on the same class and "which branch" is undefined. There's no two-digit shift for a mirror to act on.
- **C2 (odd relay, −u):** this intertwines with 0 failures and swaps +1 ↔ −1. +1 is a positive survivor and −1 is a negative one, so the mirror is sign-blind by construction.
- **C3 (ghosts):** −5 ↔ −9, 0 ↔ −1, −1 ↔ −3, −1/17 ↔ −5/17, all exact.
- **C4 (rational ghost):** −9/19 has word 100100…, and its mirror −10/19 has 011011…, the exact complement.
- **5x+1 cycles 13 and 17:** verified in E2.1. Their ring has no affine mirror (variable slope).
- **Harness:** `blindspot_harness.py --selftest` → **SELFTEST PASSED**. The harness's own APPROX_−17/1, APPROX_76/5 and APPROX_251/13 witness families are the same points as E2.1.

---

## Audit 269 table (Build 354)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | affine mirrors classified, unique nontrivial (a, b) = (−1, −(e₀ + e₁)/(p − q)); rigidity of never-stretching shift-commuting bijections; no affine mirror for variable-slope maps; flip identity δ(−1 − k) = 1 − δ(k); difference-ring identities hold at every 2-adic point (all PROVED) |
| **B** (heights and size) | the mirror maps ℤ_{>0} into ℤ_{<0} (infinite binary weight); B₅,₂'s mirror leaves ℤ |
| **C** (statistics) | positive and negative half-tube depths have matching tails (1027 vs 976 at ≥ 40, 42 vs 50 at ≥ 50) |
| **D** (finite window) | windows ≤ 4 rule search; \|k\| < 2²⁶ two-sided census, negative record 61 at −2,747,123 (COMPUTER-ASSISTED) |
| **Closure axis** | C1 no shift to mirror; C2 sign-blind; ghosts swapped exactly |
| **Empty cell** | **Still empty**, and now visibly two-sided: the half-tube question for negatives is the upper-tube question for positives, with the same record law. |

## Standing benchmarks after 354

| Benchmark | Before | Now |
|---|---|---|
| Symmetries of two-digit rings | the −14 − y mirror (305) | **ℤ/2 exactly: identity + ghost-midpoint mirror, five rings** |
| Shift-commuting bijections of {0,1}^ℕ | — | **identity, flip (PROVED never-stretching; windows ≤ 4 searched)** |
| −17's parity word | 11101101000 (brief) | **11110111000** |
| Half tube on negatives | — | **same law; record 61 at −2,747,123 (\|k\| < 2²⁶)** |
| Difference-ring arguments | — | **dead by theorem: hold at every rational cycle point** |
| Wall break | No | **No** |

## What I'd weld next

- **Break the mirror on purpose.** The one structure the mirror doesn't preserve is the order (y > 0). Build a quantity that is mirror-*odd*: it changes sign under −14 − y, like y + 7 does. Ask what the relay does to it per step. Anything that tracks y + 7 through the dynamics is by definition not symmetry-blind. The real shadow Ξ = z₀ + τ₀ from 335 is exactly such a quantity, so the natural next step is to combine it with the 2-adic word.
- **The negative half-tube champion.** −2,747,123 reaches depth 61. Its mirror 2,747,122 is an upper-tube champion. Check whether the upper and lower champions share structure, for example long runs of 1s mirroring long runs of 0s, which would mean the record mechanism is the same object seen in the mirror.
