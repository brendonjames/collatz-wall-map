# Build 305: The relay coin as a Boolean function, and relays as a base-(8/9) digit problem

**Folder:** `walshcoin305/`. The script is `scripts/walshcoin305.py`, with modes P0, E1, CTRL and E2. Raw output is in `raw/P0.txt`, `raw/E1_B32.txt`, `raw/E1_B52.txt` and `raw/E2.txt`.

**Synced from:** `tubeweld293/build293.md`, `harness294/BLINDSPOT_CHALLENGE.md` (Rung 4), `excursion303/build303.md` and `wronskian304/build304.md`.

## The short version

**1. Your subset-sum formula is exactly right (PROVED).**

  r_W(σ) = (8^m − 5 + Σ σ_j·A_{m,j}) mod 8^m, with A_{m,j} = −4·8^j·9^{−(j+1)} mod 8^m and v₂(A_{m,j}) = 2 + 3j.

- I checked it against the dynamics for every one of the 2^m words, for every m ≤ 18, about 524,000 words in total.
- At m = 2 it gives 59, 27, 23, 55, four for four.
- So s_min(m) is the minimum binary weight of a modular subset sum. The dynamics are now hidden inside the carries.

**2. The base-(8/9) digit equivalence is PROVED, and it is a beautiful way to say it.**

Every 2-adic integer Z has a unique expansion Z = Σ d_j·8^j·9^{−(j+1)} with digits d_j ∈ {0, …, 7}. The digits come from a simple recursion: d = Z mod 8, then Z ← (9Z − d)/8.

**A positive integer y₀ runs an infinite B₃,₂ relay exactly when every digit of Z = −(y₀ + 5)/4 lies in {0, 1}.**

- Digit 0 is L and digit 1 is L′. Each digit means "this step is long and the next one is too", so a finite relay has length equal to the number of leading {0, 1} digits plus 1. That held on 10,000 of 10,000 random seeds.
- −5 has Z = 0, all digits 0. −9 has Z = 1, all digits 1, because Σ 8^j/9^{j+1} = 1 both in ℝ and in ℤ₂.
- So, exactly as you said, **the relay problem is a {0, 1}-digit Cantor problem**. #406 asks whether the 3-adic Cantor set of {0, 1} base-3 digits contains a power of 2 beyond 2⁸. The relay problem asks whether the 2-adic Cantor set of {0, 1} base-(8/9) digits contains a negative integer ≤ −2.
- Every *eventually periodic* digit string sums to the same rational in ℝ and in ℤ₂, and that rational lies in [0, 1]. So only a non-periodic string could ever land on a negative integer. When it did, its real sum would sit in [0, 1] while its 2-adic value was ≤ −2. This rederives the periodic-word exit lemma in one line.

**3. The coin has a hidden mirror (PROVED).** The map y ↦ −14 − y swaps L and L′, and swaps the ghosts −5 and −9 around their midpoint −7. On words it complements σ, and it sends the coin c ↦ 3 − c for every word except the two constant words 0^m and 1^m, which are exactly the ghost words.

Consequences:
- The coin counts are **exactly (N, M, M, N + 2)** for every m ≥ 2.
- The parity bias is **exactly 2^{1−m}**.
- This is checked at every m ≤ 20.
- It explains why Build 293 saw a uniform coin.

**4. The coin is maximally nonlinear but not pseudorandom (MEASURED, m ≤ 20).**
- Both coin bits have full degree m over F₂, at every m.
- The largest non-DC Walsh coefficient decays slowly and unevenly: 0.71 → 0.36 (m = 10) → 0.12 (m = 20). That is far from the 2^{−m/2} ≈ 0.001 of a bent function.
- The big coefficients sit on masks of weight 5 to 9.

**5. Rung 4 does not move.** Degree and Walsh statements are averages over all 2^m words, but s_min is a minimum over one best path. The B₅,₂ control has the same full degree and the same slow Walsh decay, and it has no mirror. **Wall: unchanged.**

---

## P0. The subset-sum formula (`raw/P0.txt`)

**Derivation (PROVED).** A relay step is 8y_{j+1} = 9y_j + c_j, with c_j = 5 + 4σ_j. So

  8^m·z_m = 9^m·r + S_W, where S_W = Σ_j (5 + 4σ_j)·9^{m−1−j}·8^j.

Split off the all-L word:

  S_W = 5(9^m − 8^m) + 4·Σ_j σ_j·9^{m−1−j}·8^j.

The canonical residue satisfies r ≡ −9^{−m}·S_W mod 8^m, which gives

  r_W ≡ −5 + 5·8^m·9^{−m} − 4·Σ_j σ_j·8^j·9^{−(j+1)} ≡ 8^m − 5 + Σ_j σ_j·A_{m,j} (mod 8^m).

The generator A_{m,j} is −4·8^j times an odd unit, so v₂(A_{m,j}) = 2 + 3j **exactly**: a triangular 2-adic basis climbing 3 bits per row.

**Checks.**
- For every m from 1 to 18 and every word, the formula, the word the residue actually runs, and 8^m·z_m = 9^m·r + S_W all agree.
- At m = 2: A = (28, 32), and the four residues are LL = 59, LL′ = 27, L′L = 23, L′L′ = 55.

**What the reformulation does and doesn't do.** It is a clean finite description:

  s_min(m) = min over σ of S₂((8^m − 5 + Σ σ_j·A_{m,j}) mod 8^m).

But "no dynamics left" is a little optimistic. Adding A_{m,j} with its triangular valuations carries upward through every higher block, and those carries are the dynamics. This is exactly the weight-capped octal tree of Build 293, written as one sum instead of a walk.

---

## E1. The coin c_m(σ) = (3 − z_m(σ)) mod 4 (`raw/E1_B32.txt`)

**How it was computed.** z_m mod 4 comes from (9^m·r + S_W) mod 2^{3m+2}. That fits in 64-bit integers for m ≤ 20, so everything below is exact over all 2^m words. The algebraic normal form comes from the exact Möbius transform over F₂, and the Walsh coefficients from an integer fast Walsh–Hadamard transform applied to i^{a·c}.

| m | counts of c = 0, 1, 2, 3 | deg f₀ (#monomials) | deg f₁ | deg 1[c=0] | DC bias a = 1 / a = 2 | max non-DC Walsh bias a = 1 / a = 2 (mask weight) |
|---|---|---|---|---|---|---|
| 2 | 1, 0, 0, 3 | 2 (3) | 2 | 2 | 0.791 / 0.5 | 0.354 / 0.5 |
| 4 | 4, 3, 3, 6 | 4 (7) | 4 | 3 | 0.198 / 0.125 | 0.538 (2) / 0.625 (3) |
| 6 | 16, 15, 15, 18 | 6 (23) | 6 | 5 | 0.049 / 0.031 | 0.487 (2) / 0.406 (3) |
| 8 | 62, 65, 65, 64 | 8 (103) | 8 | 7 | 0.012 / 0.0078 | 0.475 (2) / 0.336 (3) |
| 10 | 290, 221, 221, 292 | 10 (261) | 10 | 9 | 0.097 / 0.0020 | 0.363 (3) / 0.229 (3) |
| 12 | 1035, 1012, 1012, 1037 | 12 (2167) | 12 | 12 | 0.0083 / 0.00049 | 0.203 (4) / 0.237 (7) |
| 14 | 4097, 4094, 4094, 4099 | 14 (8555) | 14 | 14 | 0.00036 / 0.00012 | 0.184 (8) / 0.220 (5) |
| 16 | 16361, 16406, 16406, 16363 | 16 (32681) | 16 | 16 | 0.00095 / 3.1e−5 | 0.139 (7) / 0.129 (9) |
| 18 | 65540, 65531, 65531, 65542 | 18 (123189) | 18 | 17 | 5e−5 / 7.6e−6 | 0.210 (7) / 0.177 (7) |
| 20 | 262185, 262102, 262102, 262187 | 20 (517123) | 20 | 20 | 0.00011 / 1.9e−6 | 0.121 (8) / 0.050 (9) |

The a = 3 column is the complex conjugate of a = 1, so it is identical. Every m from 1 to 20 is in the raw file.

### E1.1 The mirror (PROVED; verified for every m ≤ 20)

Let μ(y) = −14 − y. Then:
- μ((9y + 5)/8) = (9·μ(y) + 9)/8, so μ turns an L step into an L′ step.
- μ maps the class 3 mod 8 onto 7 mod 8.
- μ swaps −5 and −9, which are mirror images around −7.

On canonical residues, complementing the word sends r to 8^m − 14 − r. That is a legal residue unless r > 8^m − 14. Among relay residues that only happens for 8^m − 5 (all L) and 8^m − 9 (all L′).

For every other word, z(σ̄) = −14 − z(σ) + 9^m. Since 9^m ≡ 1 mod 4, this gives **c(σ̄) = 3 − c(σ)**. The two constant words both have c = 3.

**Counts law (PROVED).** For m ≥ 2:
- #{c = 1} = #{c = 2};
- #{c = 3} = #{c = 0} + 2;
- Σ_σ (−1)^{c_m(σ)} = −2, so the parity DC bias is exactly 2^{1−m}.

The computed mirror exceptions are exactly 2 at every m from 1 to 20.

**What this means.** The "uniform to ±0.001" coin of Build 293 is not luck or pseudorandomness. It is the L ↔ L′ mirror pairing the coin values off, with the two ghost words as the only unpaired points.

The zero-cost value c = 0 is paired with c = 3, which is the most expensive pairing. So a cheap step on one word always means an expensive step on its mirror. That is a nice, sharp local fact, but it says nothing about whether one path can stay cheap forever.

### E1.2 Degree and Walsh (MEASURED)

- **Degree.** deg f₀ = deg f₁ = m at every m ≤ 20, the maximum possible. The zero-cost indicator has degree m or m − 1. No top-degree cancellation happens: the carry chain makes every coin bit depend on all σ_j jointly.
- **Walsh spectrum.** The largest non-DC coefficient falls roughly like 2^{−m/7}, but unevenly: 0.12 at m = 20, with bumps of 0.28 at m = 13 and 0.21 at m = 18. It sits on low-weight masks (weight 5 to 9).
  - So the coin is **strongly correlated with small XORs of nearby choice bits**. That fits the triangular basis: σ_j mostly affects bits near 3j, and carries reach the top only through a few neighbours.
  - It is not bent and not close to bent.
- **DC bias, a = 1.** This is |E i^c|, which the mirror does not force to zero. It decays irregularly: 0.097 at m = 10, then 0.00036 at m = 14, then 0.00011 at m = 20.

---

## E2. The base-(8/9) digit equivalence (`raw/E2.txt`)

**Theorem E2.1 (PROVED).**
- **Digits.** Every Z ∈ ℤ₂ has exactly one expansion Z = Σ_{j ≥ 0} d_j·8^j·9^{−(j+1)} with d_j ∈ {0, …, 7}. The digit is d_j = Z_j mod 8, because 9 ≡ 1 mod 8. The remainder is Z_{j+1} = (9Z_j − d_j)/8.
- **Back to the map.** Substitute y_j = −4Z_j − 5 and the recursion becomes y_{j+1} = (9y_j + 5 + 4d_j)/8.
  - d = 0 is L. Integrality forces y ≡ 3 mod 8.
  - d = 1 is L′. Integrality forces y ≡ 7 mod 8.
  - d ∈ {2, …, 7} are the "illegal" steps, which keep y ≡ 3 mod 4 artificially.
- **The equivalence.** y₀ > 0 runs an infinite relay ⟺ y₀ ≡ 3 mod 4 and every digit of −(y₀ + 5)/4 lies in {0, 1}.
  - For finite relays, length = (number of leading {0, 1} digits) + 1. That held on 10,000 of 10,000 random seeds up to 62 bits.
  - On those seeds the digit frequencies are flat: 0.124 to 0.126 each.

**Real and 2-adic twins.** A {0, 1} digit string σ has two sums:
- a real sum φ(σ) = Σ σ_j·8^j/9^{j+1}, which lies in [0, 1];
- a 2-adic sum Z(σ).

Then g_∞ = −4φ − 5 lies in [−9, −5]. That is the prefix ghost of Build 304, and ξ = y₀ − g_∞ is Build 286's tube coordinate.

**Eventually periodic strings.** Here both sums are the same rational, so Z lies in [0, 1] and y₀ = −4Z − 5 lies in [−9, −5]. Some examples:

| digits | Z | y₀ = −4Z − 5 |
|---|---|---|
| 0^∞ | 0 | −5 |
| 1^∞ | 1 | −9 |
| (01)^∞ | 8/17 | −117/17 |
| (10)^∞ | 9/17 | −121/17 |
| (001)^∞ | 64/217 | −1341/217 |
| (011)^∞ | 136/217 | −1629/217 |

These are exactly the rational relay cycles. **A positive integer can only come from a non-periodic string whose two sums disagree.**

**The two Cantor problems side by side.**

| | #406 | B₃,₂ infinite relay |
|---|---|---|
| place | 3-adic | 2-adic |
| digits | base 3, allowed {0, 1} of 3 | base 8/9, allowed {0, 1} of 8 |
| dimension of the Cantor set | log 2/log 3 = 0.631 | log 2/log 8 = 1/3 |
| target | the orbit 2ⁿ (a sequence hitting a fixed set) | the negative integers ≤ −2 (a fixed set hitting a fixed set) |
| trivial members | 2⁰, 2², 2⁸ | the ghosts 0^∞ and 1^∞ (y₀ = −5, −9) |

**HEURISTIC.** An N-bit integer has about N/3 "free" digits, each landing in {0, 1} with probability 1/4. That is Build 281's free zone and overrun again. The record for y₀ < 2²² is 9 leading {0, 1} digits, at y₀ = 3,702,551 and y₀ = 794,135.

---

## Lethal-control gauntlet

| control | outcome |
|---|---|
| **B₅,₂ coin** (`raw/E1_B52.txt`; L: (25y+5)/8, L′: (25y+1)/8) | Its ghosts are −5/17 and −1/17, whose midpoint −3/17 is not an integer, so **there is no integer mirror**. Mirror exceptions run from 2 up to all 2^m words, and the counts are uneven at small m (m = 6: 6, 0, 19, 39). Yet by m = 18 the counts are near-uniform (65542, 65522, 65541, 65539). Degree is full or one below, and the max Walsh bias is 0.055 to 0.21. **Same spectral picture as B₃,₂**, so the spectrum can't tell the maps apart. |
| 3x+1 consecutive-odd relay | There is one letter, so the "coin" is a function of zero choice bits. The tree is a single path (Build 293). Trivial. |
| 5x+1 | Same one-letter structure for its odd runs. Trivial. |
| Negative cycles / ghosts −5, −9 | These are the words 0^∞ and 1^∞: the two mirror exceptions, and the digit strings 0^∞ and 1^∞. The coin can't see that they are negative. |
| B₃ | Same as 3x+1. |
| Halving wire | Has no relay. Not applicable. |

---

## Verdict

1. **Subset-sum formula (PROVED, checked on all words for m ≤ 18).** r_W = (8^m − 5 + Σ σ_j·A_{m,j}) mod 8^m, with v₂(A_{m,j}) = 2 + 3j. So s_min(m) is a modular subset-sum weight minimum. It is Build 293's tree in closed form.
2. **Base-(8/9) Cantor equivalence (PROVED).** An infinite relay from y₀ > 0 exists ⟺ −(y₀ + 5)/4 has all digits in {0, 1} in the 2-adic base 8/9.
   - The ghosts −5 and −9 are 0^∞ and 1^∞.
   - Periodic strings only ever give rationals in [−9, −5].
   - #406 and the relay problem really are the same species: {0, 1}-digit Cantor sets at the 3-adic and 2-adic places, being asked to contain the wrong kind of number.
3. **The mirror y ↦ −14 − y (PROVED).** Coin counts are exactly (N, M, M, N + 2), and the parity bias is exactly 2^{1−m}. The exceptions are exactly the two ghost words.
4. **The coin is maximally nonlinear but not pseudorandom (MEASURED, m ≤ 20).** Max Walsh bias is 0.12 at m = 20, sitting on low-weight masks. This does not bear on Rung 4: an average over all words can't bound a minimum over one path, and B₅,₂ shows the same profile.

### Audit 269 placement

| finding | status | bucket | closure axis | empty cell? |
|---|---|---|---|---|
| subset-sum formula, v₂(A) = 2 + 3j | PROVED + COMPUTER-ASSISTED (all words, m ≤ 18) | A | 2-adic address | no |
| s_min as a modular subset-sum weight | PROVED (reformulation) | D (finite description per m) | — | no (it is 293's tree) |
| base-(8/9) {0, 1}-digit equivalence | PROVED (reformulation) | — | aperiodic | **It *is* the relay half of the empty cell, re-coded as a Cantor-set question** |
| periodic strings → rationals in [−9, −5] | PROVED | closure axis | periodic | no (it rederives the exit lemma) |
| mirror y ↦ −14 − y; counts (N, M, M, N + 2); parity bias 2^{1−m} | PROVED + verified m ≤ 20 | A | symmetry of the relay | no |
| full F₂ degree; slow, low-weight Walsh bias | MEASURED | C (killed by the B₅,₂ control) | — | no |
| digit frequencies flat; record 9 leading {0, 1} digits below 2²² | MEASURED / HEURISTIC | C | — | no |

### Standing benchmarks after 305

The numbers are unchanged:
- Excursion meter: weight ≤ 23 ⇒ drop within 85 returns.
- s_min(70) = 44.
- #406: weight ≥ 14, co-weight ≤ D − 6, A_Q ≥ 13, runs ≥ 3, none for 8 < n ≤ 10¹⁰.
- Rung 3a: 0.925936.
- c* = 1.0314.

New this build:
- **The relay problem in Cantor form.** It is now stated as "does the 2-adic base-(8/9) {0, 1} Cantor set contain a negative integer ≤ −2?", alongside #406's 3-adic Cantor form.
- **The mirror law.** y ↦ −14 − y swaps L and L′ and forces the coin counts (N, M, M, N + 2).
