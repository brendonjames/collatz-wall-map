# Build 347: the skew-(p/q)-adic number systems, built from scratch

Folder: `skewadic347/`.
- `scripts/skewadic347.py` is the whole build. It contains:
  - `SkewAdicRing(p, q, e)`, for the constant-slope rings;
  - `VarSlopeRing(m)`, for the parity chart of x ↦ x/2, (mx + 1)/2;
  - big-integer encode and decode, plus int64-vectorised versions for the exhaustive checks;
  - four modes: P0, E1, E2 and CTRL.
- Raw output (`raw/`): `P0.txt`, `E1.txt`, `E2.txt`, `CTRL.txt`, `CTRL_harness_selftest.txt`.

**Synced from disk:**
- `mahlerz321/build321.md`: the half tube, and its reduction to k ↦ ⌈3k/2⌉ with the tail-sum rule.
- `walshcoin305/build305.md`: the relay as a base-(8/9) digit problem, with ghosts −5 and −9.
- `xray322/UNIVERSAL_SEAM_SPEC.md`: place, expansion rule, digit set, target.
- `harness294/MASTER_BRIEF_278_345.md`: the latest on disk. The brief named 278_329.

**Words.**
- A *skew ring* M̂_{p/q} is the set of infinite digit strings {0, …, q−1}^ℕ. You get to it from ℤ₂ through the chart T: digit ε_t = x_t mod q, then the step x_{t+1} = S(x_t) = (p·x_t + e(ε_t))/q.
- The *offset vector* e is any choice with p·r + e(r) ≡ 0 (mod q) for every digit r.
- The *agreement length* v(ξ, η) is the first index where two strings differ.
- A *ghost* is a negative integer whose string is periodic.

The five rings, exactly as run:

| ring | p/q | offsets e(0…q−1) | what it is |
|---|---|---|---|
| M̂⁺_{3/2} | 3/2 | 0, 1 | x ↦ ⌈3x/2⌉, the half-tube integer engine of 321 |
| M̂_{3x+1} | 1/2 and 3/2 | (variable slope) | parity chart of x ↦ x/2, (3x + 1)/2 |
| M̂_{9/8} relay | 9/8 | 0, 7, 6, **5**, 4, 3, 2, **9** | B₃,₂ relay on {3, 7} (8y′ = 9y + 5 or 9y + 9), with the rest canonical |
| M̂_{5/4} | 5/4 | 0, 3, 2, 1 | B₅ relay on {1, 3} = ⌈5x/4⌉ |
| M̂_{4/2} | 4/2 | 0, 0 | commensurable control |

I also ran the ceiling version of 9/8 (e(7) = 1 instead of 9) and the 5x+1 parity chart, as side rings.

---

## The short version

1. **Your bijection theorem is right, and the proof is one line (PROVED, exhaustive check).**
   - **The flip lemma.** Add Δ·qᵗ to x₀. That adds Δ·pˢ·q^(t−s) to x_s for s ≤ t, so digits 0…t−1 don't move. Digit t then moves by pᵗ·Δ, which is nonzero mod q because p is odd.
   - **The bijection.** So x₀ mod qⁿ ↦ (ε₀, …, ε_{n−1}) is a bijection ℤ/qⁿ ↔ {0..q−1}ⁿ.
   - **The variable-slope 3x+1 chart is the same.** The shift there is 3^(U_t)·Δ, still odd.
   - **The checks found nothing wrong.** 25 million digit flips, every residue mod q⁸ (16.7 million on 9/8), 2²⁰ residues on the binary rings and 256-digit random big integers all gave 0 failures.
   - **4/2 collapses on the spot.** x₁ = 2x is always even, so there are 2 prefixes at every length, not 2ⁿ, and decoding is refused.

2. **The ring structure is real, and it's just ℤ₂ wearing different clothes (PROVED).**
   - Agreement to n skew digits ⟺ congruence mod qⁿ. Congruence mod qⁿ is an ideal, so the transported ⊕ is an exact isometry, ⊗ never stretches a distance, and the shift stretches every distance by exactly p/q in d = (q/p)^v.
   - The catch is that d depends only on v, so every metric and topological fact about M̂ is a fact about ℤ₂, relabelled.
   - The new content is the **coordinates**. The step becomes a pure shift, and the price is that addition stops being local.

3. **The shift-addition clash has an exact finite carry table on constant-slope rings, and an unbounded one on 3x+1 (PROVED).**
   - **The constant-slope identity.** S(x + y) − S(x) − S(y) = (e(ε_{x+y}) − e(ε_x) − e(ε_y))/q. Turned into strings, σ(ξ ⊕ η) = σξ ⊕ ση ⊕ T(c), with c ∈ {0, −1} on 3/2, 5/4 and ceiling 9/8, and c ∈ {0, −1, −2} on the 9/8 relay.
   - **On 3x+1 the carry is the size of the inputs.** It is −(x + y) − 1 when both inputs are odd, and x or y when exactly one is.
   - **The carry string can look harmless.** T(−1) = 1111… on 3/2, but T(−1) = 7000… on the 9/8 relay, a string that looks entirely local.

4. **Addition in skew coordinates is non-local, measured two ways (MEASURED).**
   - **Carry cascade.** Adding the carry c = −1 changes **32.8 of the first 64 digits** on 3/2, **39 of 64** on the 9/8 relay (even though T(−1) there is 7000…) and **49.6** on 5/4. In plain base q the same addition changes 1.2 to 2 digits.
   - **Influence.** Re-draw digit j of ξ and look at digit k of ξ ⊕ η. Eleven places later it still changes with probability **0.25 (3/2), 0.30 (9/8 relay) and 0.50 (3x+1)**. In the plain chart it has decayed to 0.000.

5. **The four target sets are closed subshifts of measure zero, and the positive integers are dense in every one of them (PROVED). That is Wall 3, confirmed.**
   - The prefix counts are exact: 2ⁿ of 8ⁿ (relay), 2ⁿ of 4ⁿ (5/4), ≈ c·(3/2)ⁿ of 2ⁿ (half tube), and ≈ 1.90ⁿ of 2ⁿ at n = 400 (3x+1 cone).
   - **The half tube's count grows by exactly 3/2 per digit**, so its uniform 2-adic mass decays as (3/4)ⁿ. That is 321's survival law, recovered from counting strings alone.

6. **Premise fix: the half-tube target as written (strict "< 3/2") is not closed (PROVED).** The greedy expansion of 3/2 has first tail exactly 3/2. Its truncations all sit strictly inside and converge to it. The closed subshift is the "≤" version, which is the closed tube of 321's E2.4. The two have identical prefix counts to n = 26, so they differ only on a set with no interior.

7. **The lethal controls all bite (COMPUTER-ASSISTED + PROVED).**
   - **The 3/2 odd relay is M̂⁺_{3/2} itself.** With w = (u − 1)/2 it is exactly w′ = ⌈3w/2⌉, checked on every odd |u| < 10⁴. Its target is the *whole space*, so every odd integer survives: no slivering, no wall.
   - **5x+1 shows ring + shift + ultrametric can't be enough.** Its parity ring is built identically and passes every bijection check. It has positive periodic points, 13 and 17. And x = 7 stays in the 5x+1 cone for 400 steps.
   - **The relay ghosts sit at the corners.** −5 is 3333… and −9 is 7777…. In fact *every* constant string on the 9/8 relay is an integer ghost (0, −7, −6, −5, −4, −3, −2, −9).
   - The harness selftest passes.

---

## P0. Premises

### P0.1 Foundations (PROVED; exhaustive checks in `raw/P0.txt`)

**Axiom check.** All five offset vectors satisfy p·r + e(r) ≡ 0 (mod q) for every digit r. For 4/2 that only says e is even; the axiom holds but p is not a unit mod q.

**Lemma 1 (flip lemma).** Let gcd(p, q) = 1 with q = 2^a, and let y₀ = x₀ + Δ·qᵗ with Δ ∈ {1, …, q − 1}. Then ε_s(y₀) = ε_s(x₀) for s < t, and ε_t(y₀) ≠ ε_t(x₀).
*Proof.* Induction on s ≤ t: y_s = x_s + Δ·pˢ·q^(t−s).
- For s < t, the added term is divisible by q, so the digits agree.
- Because the digits agree, the same offset e(ε_s) is used, and y_{s+1} − x_{s+1} = p·Δ·pˢ·q^(t−s)/q.
- At s = t the difference is Δ·pᵗ. Since p is odd and 0 < Δ < q, Δ·pᵗ ≢ 0 (mod q). ∎

The variable-slope chart works the same way. With the same digits, both branches multiply the difference by the same factor (1/2 or 3/2), so at step t the difference is Δ·3^(U_t), which is odd. ∎

**Theorem 1 (prefix bijection).** For every n, x₀ mod qⁿ ↦ (ε₀, …, ε_{n−1}) is a well-defined bijection ℤ/qⁿℤ → {0, …, q − 1}ⁿ.
*Proof.*
- **Well defined.** Adding m·qⁿ adds m·pˢ·q^(n−s) to x_s, which is ≡ 0 mod q for every s < n.
- **Injective.** Let x ≢ y mod qⁿ, and let t be the lowest base-q digit where they differ. Then y = x + Δqᵗ + (multiple of q^(t+1)). The multiple of q^(t+1) leaves digits 0…t unchanged, by the well-definedness step at n = t + 1. Lemma 1 then makes digit t differ.
- **Bijective.** Both sides have qⁿ elements. ∎

Passing to the limit, T: ℤ₂ → {0, …, q−1}^ℕ is a bijection. It is a homeomorphism, because "agree on n digits" ⟺ "agree mod qⁿ".

**Decoding, with no search.** The step runs backwards as x_t = (q·x_{t+1} − e(ε_t))·p⁻¹ mod q^(N−t), starting from an arbitrary x_N. It is triangular, O(N²) in bit work, and it checks itself: the result is automatically ≡ ε_t mod q. For 3x+1: x_t = 2x_{t+1} on a 0, and (2x_{t+1} − 1)·3⁻¹ on a 1.

**The commensurable collapse (4/2).** Here S(x) = 2x + e(ε)/2. Every x₁ ≡ e(ε₀)/2 (mod 2) is fixed by ε₀, so digit 1 is forced, and every later digit is forced too. Over all 2ⁿ residues there are exactly 2 distinct n-prefixes, for n = 1…12 and for e(1) = 0, 2, 4. The inverse needs 4⁻¹ mod 2, which doesn't exist. The code refuses it.

**Theorem 2 (ultrametric and shift).** Put d(ξ, η) = (q/p)^v(ξ,η) with 0 < q/p < 1.
- **Strong triangle inequality.** v(ξ, ζ) ≥ min(v(ξ, η), v(η, ζ)), so d(ξ, ζ) ≤ max(d(ξ, η), d(η, ζ)).
- **Compact, complete, totally disconnected.** M̂ is a countable product of finite sets, and every cylinder is clopen.
- **S is the shift.** T(S x) = σ(T x) by construction, so S, seen through T, is exactly σ.
- **Stretch factor p/q.** For v ≥ 1, v(σξ, ση) = v − 1, so d(σξ, ση) = (p/q)·d(ξ, η) exactly. For v = 0 the distance is 1 on both sides.

Checked: 3,000 random triples per ring, with 0 strong-triangle violations and 0 pairs where the shift's stretch differs from p/q.

**A yes-and about the metric.** The base q/p is a nice choice, because it makes the shift stretch distances by the same factor p/q as the real tube does. But d depends on (ξ, η) only through v. So every base gives the same open sets, the same isometries and the same Cauchy sequences. In ℤ₂ coordinates, v(Tx, Ty) = ⌊v₂(x − y)/a⌋. **Every topological and metric fact about M̂ is a fact about ℤ₂ with relabelled digits.** That's not a flaw. It tells you where the new information has to live: in *which* strings the targets pick out, not in the space they sit in.

### P0.2 The code (`raw/P0.txt`)

| check | 3/2⁺ | 3x+1 | 9/8 relay | 5/4 | 9/8 ceiling | 5x+1 |
|---|---|---|---|---|---|---|
| flip lemma, all x < q⁶ (2¹⁶ for q = 2), all t, all Δ | 0 / 1,048,576 | 0 / 1,048,576 | 0 / 11,010,048 | 0 / 73,728 | 0 / 11,010,048 | 0 / 1,048,576 |
| decode(encode(x)) = x mod q⁸, all x < q⁸ | 0 / 256 | 0 / 256 | 0 / 16,777,216 | 0 / 65,536 | 0 / 16,777,216 | 0 / 256 |
| distinct 8-digit words | 256 | 256 | 16,777,216 | 65,536 | 16,777,216 | 256 |
| all x < 2²⁰ (binary rings) | 0 failures | 0 | — | — | — | 0 |
| 300 random \|x\| < 10⁸⁰, 256 digits, big-int | 0 | 0 | 0 | 0 | 0 | 0 |

The "0 / N" entries count failures (the prefix disturbed, or digit t unchanged) out of N flips.

One note on the brief's offsets. The 9/8 relay values e(3) = 5 and e(7) = 9 are exactly the relay of 305 (8y′ = 9y + 5 + 4σ). They differ from the ceiling map ⌈9x/8⌉, which has e(7) = 1. Both satisfy the axiom and both give bijections. They differ in their ghosts:
- the relay's constant-7 string is −9;
- the ceiling's constant-7 string is −1.
I used the relay for everything in E2, since that's where the open problem lives.

---

## E1. The transported ring (`raw/E1.txt`)

### E1.1 Integer expansions, n ∈ [−20, 20], 32 digits

All 41 × 5 strings are in `raw/E1.txt`, each tagged with the eventual period of its integer orbit. What stands out:

- **M̂⁺_{3/2}.** Only 0 = 0000… and −1 = 1111… are periodic. Every other integer, positive or negative, has an orbit that runs off to ±∞, and its string looks like coin flips.
- **M̂_{3x+1}.** **Every one of the 41 integers is eventually periodic.**
  - The positives end in (10)^∞, the 1 ↔ 2 cycle. The length of the preperiod is the number of steps to reach 1 or 2 (13 for 18 and 19).
  - The negatives end in 1^∞ (−1), (110)^∞ (the −5 cycle) or the period-11 string of −17.
  - So the 3x+1 question in this chart reads: *is T(n) eventually periodic for every positive n?*
- **M̂_{9/8} relay.** Every negative integer from −9 to 0 *except −1* is a fixed point with a constant string: −9 = 7^∞, −7 = 1^∞, −6 = 2^∞, −5 = 3^∞, −4 = 4^∞, −3 = 5^∞, −2 = 6^∞, 0 = 0^∞. The integer −1 is 7000…, because it maps to 0 in one step.
  - *Proof:* S(x) = x ⟺ x = −e(ε), and −e(r) ≡ 9r ≡ r (mod 8). So each digit r has its own integer fixed point −e(r). ∎
- **M̂_{5/4}.** The ghosts are −1 = 3^∞ and −3 = 1^∞.

**Periodic strings are rationals (PROVED, yes-and).** Take a string of period L with U ones in the 3x+1 chart. Going once around the period gives x = (3^U·x + c)/2^L for an integer c fixed by the word, so x = c/(2^L − 3^U).
- The constant-slope rings give the same thing with p^L − q^L.
- So a periodic string is always a rational with odd denominator.
- A positive integer on a cycle would need c/(2^L − 3^U) to come out a positive integer.
- The 5x+1 control shows this does happen once 3 is replaced by 5: 13 and 17 (see Controls).

### E1.2 Ring axioms and isometry (PROVED, then checked)

**Theorem 3.** (M̂, ⊕, ⊗), with ξ ⊕ η := T(T⁻¹ξ + T⁻¹η), is a commutative ring with 0_M = T(0) and 1_M = T(1).
- **Translation is an exact isometry.** d(ξ ⊕ δ, η ⊕ δ) = d(ξ, η).
- **Multiplication never stretches a distance.**

*Proof.* The ring axioms transport through any bijection. For the isometry: v(ξ ⊕ δ, η ⊕ δ) = ⌊v₂((x + z) − (y + z))/a⌋ = v(ξ, η). For multiplication, v₂(xz − yz) = v₂(x − y) + v₂(z) ≥ v₂(x − y). ∎

The identity elements, as strings:
- 1_M = 1011000110100110… on 3/2⁺, 101010… on 3x+1, 1234567135725037… on the 9/8 relay, and 1230131033022003… on 5/4.
- 0_M = 000… everywhere.

Random checks with 64 digits and 400 quadruples per ring found 0 axiom failures, 0 non-isometric translations and 0 cases where multiplication expanded a distance.

### E1.3 The shift-addition clash (PROVED)

**In plain ℤ₂**, σ(x) = (x − ε₀)/2, so σ(x + y) − σ(x) − σ(y) = (ε₀(x) + ε₀(y) − ε₀(x + y))/2 ∈ {0, 1}. That is a one-bit carry, and T₂(1) = 1000…, a single digit.

**In a constant-slope skew ring**, the same subtraction gives

  **S(x + y) − S(x) − S(y) = c(ε_x, ε_y) := (e(ε_x + ε_y mod q) − e(ε_x) − e(ε_y))/q**,

a function of the two leading digits only. Turned into strings:

  **σ(ξ ⊕ η) = σ(ξ) ⊕ σ(η) ⊕ T(c(ε₀(ξ), ε₀(η)))**.

| ring | carry values c | strings T(c) | identity on 20,000 random pairs (\|x\|, \|y\| < 10³⁰) |
|---|---|---|---|
| 3/2⁺ | 0, −1 | 0000…, **1111…** | 0 failures |
| 9/8 relay | 0, −1, −2 | 0000…, **7000…**, **6666…** | 0 failures |
| 9/8 ceiling | 0, −1 | 0000…, **7777…** | 0 failures |
| 5/4 | 0, −1 | 0000…, **3333…** | 0 failures |

On 3/2⁺, c = −1 exactly when both leading digits are 1: e(0) − 1 − 1 = −2, and −2/2 = −1. That is your "{0, −1}, fed through T". And T(−1) is the ghost string 1^∞.

**The variable-slope 3x+1 chart has no carry table at all (PROVED).** The four parity cases give:

  S(x + y) − S(x) − S(y) = 0 (even, even); x (x even, y odd); y (x odd, y even); **−(x + y) − 1** (odd, odd).

Checked on 20,000 random pairs, with 0 failures. The correction is as big as the inputs, so σ(ξ ⊕ η) isn't a bounded perturbation of σξ ⊕ ση. Exactly as you guessed: mixing the 1/2 and 3/2 slopes breaks the affine structure, because S is affine with one slope on each parity class and the two slopes differ.

### E1.4 How non-local is ⊕? (MEASURED, 2,000 random 400-bit x per row)

**The carry cascade.** Add the carry c to a random x and count how many of the first 64 skew digits change:

| ring | c | skew digits changed of 64 | last changed index | plain base-q, same c |
|---|---|---|---|---|
| 3/2⁺ | −1 | **32.81** | 62.0 | 2.00 |
| 9/8 relay | −1 | **39.04** | 42.2 | 1.15 |
| 9/8 relay | −2 | **57.29** | 62.9 | 1.29 |
| 5/4 | −1 | **49.55** | 62.7 | 1.31 |

**Why the cascade never stops (PROVED mechanism).** Let x and y = x + c. The difference D_t = y_t − x_t obeys
- D_{t+1} = (p/q)·D_t when the digits agree, which needs D_t ≡ 0 mod q;
- D_{t+1} = (p·D_t + δe)/q with |δe| < 2q when they differ.

So |D_t| grows like (p/q)ᵗ and never returns to 0. Each step the digits differ unless D_t ≡ 0 (mod q), which happens on only a bounded fraction of steps. In plain ℤ₂ the difference stays the same integer c, and once x's digits stop carrying, the rest agree.

Note that on the 9/8 relay, T(−1) = 7000… *looks* local, but adding it still changes 39 digits. Non-locality is a property of ⊕, not of how the summand looks.

**Influence.** Re-draw digit j of ξ, keep η, and ask whether digit k of ξ ⊕ η changes (3,000 trials, 24 digits). Each cell shows the skew chart / the plain base-q chart:

| ring | k = j | j + 1 | j + 2 | j + 4 | j + 8 | j + 11 |
|---|---|---|---|---|---|---|
| 3/2⁺ (j = 8) | 1 / 1 | 0.52 / 0.50 | 0.25 / 0.24 | 0.32 / 0.066 | 0.32 / 0.005 | 0.24 / 0.001 |
| 3x+1 (j = 8) | 1 / 1 | 0.49 / 0.51 | 0.50 / 0.26 | 0.48 / 0.061 | 0.50 / 0.003 | 0.50 / 0.000 |
| 9/8 relay (j = 8) | 1 / 1 | 0.47 / 0.38 | 0.41 / 0.046 | 0.35 / 0.000 | 0.32 / 0.000 | 0.30 / 0.000 |

**Plain charts forget a perturbation geometrically (factor 1/q per digit). Skew charts never forget.** The influence of a low digit on the far digits of a sum stays flat, at 0.25–0.50. That is the exact sense in which "the shift is local, so addition isn't".

The two charts trade one locality for the other:

| chart | shift (the dynamics) | addition (the arithmetic) |
|---|---|---|
| plain ℤ₂ | non-local: S(x) = (3x + 1)/2 mixes every bit | local: one-bit carry |
| skew M̂ | local: a pure shift | non-local: influence never decays |

No chart makes both local. If one did, the problem would be a finite automaton, and the 5x+1 control below shows a finite-automaton picture has to fail somewhere.

---

## E2. The target subshifts (`raw/E2.txt`)

### E2.1 Definitions and prefix counts (PROVED for the counts' structure, exact counts COMPUTER-ASSISTED)

| target | ring | rule | n-prefix count | uniform 2-adic mass of the n-cylinder union |
|---|---|---|---|---|
| C_{8/9} | 9/8 relay | ε_t ∈ {3, 7} for all t | **2ⁿ** exactly | (1/4)ⁿ |
| C_{4/5} | 5/4 | ε_t ∈ {1, 3} | **2ⁿ** | (1/2)ⁿ |
| Z̄_{3/2} | 3/2⁺ | every tail Σ_s ε_{t+s}(2/3)ˢ ≤ 3/2 | 2, 3, 5, 8, 12, 18, 27, 40, 60, 90, 134, 201, …, 58,750 at n = 26 | ≈ (3/4)ⁿ |
| Cone_{3x+1} | 3x+1 | 3^(U_t) ≥ 2ᵗ for all t | 1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, …, 1,037,374 at n = 26 | 3.3·10⁻³ at n = 50, 1.2·10⁻⁹ at n = 400 |

- **All four sets are closed**, because each is defined by forbidding finite prefixes.
- **Three of the four are shift-invariant.** C_{8/9}, C_{4/5} and Z̄_{3/2} constrain every tail. The cone is not: it measures 3^(U_t) against 2ᵗ from the start, so dropping a leading 1 can push a string out. That is the difference between "stays above its own start" and "stays above every later point".
- **The half tube grows by exactly 3/2 per digit.** The ratio of successive counts is 1.49995 at n = 26. So the half tube's uniform 2-adic mass decays at **(3/2)/2 = 3/4 per step**, which is exactly the λρ = 3/4 survival law Build 321 found in its histogram. The string count alone reproduces the subcritical law.
- **The cone's growth rate per step is 1.875 at n = 50, 1.808 at n = 100 and 1.901 at n = 400.** It is climbing toward 2·e^(−0.0347) = 1.932. That is the large-deviation cost of keeping U_t/t ≥ log 2/log 3 = 0.631 for a fair coin, the same Λ = 0.0347 as 345's best-of-N picture.

**How the half-tube count is computed.** A word w can be extended into the closed set ⟺ w0^∞ is in it, because extensions only add mass. Build the word *backwards*: putting a digit d in front makes a new head tail r′ = d + (2/3)r and leaves all the old tails alone. So the state is a single exact rational, and the count is a walk on those states. The digit 1 is allowed ⟺ r ≤ 3/4.

### E2.2 A premise fix: the strict half-tube set isn't closed (PROVED)

The brief writes the half-tube rule with "< 3/2". That set is shift-invariant, but **it isn't closed**.
- The greedy base-3/2 expansion of 3/2 is 101000001001001010000000001000000100001000000100100101…, and its tail at 0 is exactly 3/2.
- Its later tails are all ≤ 3/2: the remainder r ↦ (3/2)(r − d) stays below 3/4 after a 1 and below 3/2 after a 0.
- Its truncations (followed by zeros) have every tail strictly below 3/2: max tail 1.4835 at 10 digits, 1.49999998 at 40, 1.499999999995 at 60. They converge to the greedy string.

So the strict set has a limit point outside it. The closed subshift is Z̄_{3/2} with "≤", which is the closed tube of 321's E2.4. The prefix counts of the two agree for n ≤ 26, so they differ only on a nowhere-dense set of strings. That set includes a few rational-looking boundary strings like this one. For "is some positive integer in it", the difference matters only if an integer sits exactly on a boundary string. I didn't search for those here (see the last item under What I'd weld next).

### E2.3 Density of the positive integers: Wall 3 (PROVED, then made concrete)

**Theorem 4.** T(ℤ_{≥1}) is dense in M̂ for every ring here, so in particular it meets every cylinder that touches each target.
*Proof.* Every residue class mod qⁿ contains positive integers, and the n-cylinders are exactly the residue classes (Theorem 1). ∎

**Consequence.** No argument that only uses open sets, closed sets and the metric of M̂ can separate the positive integers from a target D. Any open set around a point of D contains positive integers, and D, being closed with empty interior, can't be told apart from "D minus the integers". Whether a positive integer sits in D is a statement about *single points*, which the topology can't see. That is Wall 3.

**Least positive entries.** This is the smallest positive integer whose first n digits lie in the target, found by lifting residues one level at a time. It shows the density at work:

| n | C_{8/9} relay (2ⁿ residues mod 8ⁿ) | C_{4/5} (2ⁿ mod 4ⁿ) | Z̄_{3/2} | Cone_{3x+1} (x ≥ 2) |
|---|---|---|---|---|
| 4 | 219 | 23 | 4 | 7 |
| 8 | 38,651 | 325 | 4 | 27 |
| 12 | 22,180,087 | 325 | 53 | 27 |
| 16 | 3,566,845,947 | 84,093 | 53 | 27 |
| 18 | 3,566,845,947 | 244,381 | 53 | 27 |
| 22 | — | 7,570,045 | 53 | 27 |

The relay entries grow like 4ⁿ (least/4ⁿ stays between 0.02 and 2.2), and the 5/4 entries like 2ⁿ: least = qⁿ/(prefix count), up to a factor of order 1. That is the "fair coin over residues" picture.

The half tube and the cone are different. Their least entries *freeze* (53 from n = 12 on, and 27 from n = 8 on), because 53 and 27 are genuinely long runners: 53 runs 24 half-tube digits, and 27 stays in the cone for 58 steps. That is the expected behaviour of subshifts whose prefix count grows fast enough.

### E2.4 How far positive integers actually run (COMPUTER-ASSISTED, exact)

| target | range | run-length law | record ladder (x, run) |
|---|---|---|---|
| C_{8/9} relay | x ≤ 2·10⁶ | P(run ≥ n) = 4⁻ⁿ exactly: 1,500,000 / 375,000 / 93,751 / 23,438 / 5,858 … | (3, 1), (23, 3), (219, 5), (7703, 6), (14555, 7), (38651, 8), (254427, 9), **(794135, 10)** |
| C_{4/5} | x ≤ 2·10⁶ | P(run ≥ n) = 2⁻ⁿ: 1,000,000 / 500,000 / 250,000 … | … (244381, 18), (803813, 19), **(1573533, 20)** |
| Z̄_{3/2} | x ≤ 2·10⁵ | ≈ (3/4)ⁿ tail | (1, 3), (4, 11), (53, 24), (149, 28), **(8101, 38)** |
| Cone_{3x+1} | x ≤ 2·10⁶ | the cone histogram | (27, 58), (703, 80), (10087, 104), (35655, 134), (270271, 163), … **(1126015, 223)** |

- **The relay and 5/4 histograms are exact powers.** That's forced: a run of length ≥ n is a condition on x mod qⁿ, and x ≤ 2·10⁶ covers whole residue blocks.
- **The relay record ladder is the least-entry table.** 794,135 is the least positive integer with 10 relay digits.
- **The cone records are the stopping-time champions.** 27, 703, 10,087, 35,655, 270,271, …, 1,126,015 are the integers whose 3x+1 orbits take record times to drop below themselves. I checked all ten directly: each run (58, 80, 104, 134, 163, 164, 172, 175, 182, 223) is exactly the drop time minus one. The cone in skew coordinates is the stopping-time tree, as it should be.
- **The half-tube ladder is consistent with 321.** 321's interval engine found depth 77 by 10¹⁰. Here the prefix rule gives depth 38 at 8,101. These are the same object read two ways: prefix length here, real-interval survival there.

---

## Controls (`raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`)

| control | what it must show | result |
|---|---|---|
| **C1** 4/2, e(1) = 0, 2, 4 | rank collapse, no inverse | **2 distinct prefixes** at every length ≤ 12 over all 2¹⁰ residues; decode refused (4 not a unit mod 2) |
| **C2** critical 3/2 odd relay u ↦ (3u ∓ 1)/2 (keeping odd) | no slivering, so every odd integer survives | **w = (u − 1)/2 obeys w′ = ⌈3w/2⌉ exactly** (0 mismatches over odd \|u\| < 10⁴). The relay is M̂⁺_{3/2}, and its target is the *whole* space |
| C2 contrast: the all-1 subshift of M̂⁺_{3/2} | a single ghost point | x_t + 1 = (3/2)ᵗ(x₀ + 1) forces 2ᵗ \| x₀ + 1 for all t, so x₀ = −1 (PROVED; x = 2¹²k − 1 runs exactly 12 ones, checked) |
| **C3** ghosts −1, −5, −9 | ghosts sit inside their targets, positives don't | relay: −5 = 3^∞ ∈ C_{8/9}, −9 = 7^∞ ∈ C_{8/9}, −1 = 7000… ∉. 3x+1: −1 = 1^∞, −5 = (110)^∞, −9 enters the −5 cycle after 5 steps. 5/4: −3 = 1^∞, −1 = 3^∞ |
| C3 polynomial −5 + 8ᴷt | K shared digits with the ghost 3^∞; distance (8/9)ᴷ | x_K = −5 + 9ᴷt exactly (PROVED; checked K < 20, t < 30). Run length is K plus 0.30–0.38 on average, extra digits periodic in t mod 4. K = 32: 32 digits, d = 0.023 |
| **5x+1** parity ring | same bijection; positive cycles | bijection passes every P0 check. **13 = (1110000)^∞ and 17 = (1100100)^∞ are positive periodic points**. Both leave the 5-cone at step 7 (5³ < 2⁷). **7 stays in the 5-cone for 400 steps** |
| ceiling 9/8 vs relay 9/8 | same space, different ghosts | ceiling's 7^∞ is −1, relay's is −9; both bijections exact |
| `blindspot_harness.py --selftest` | pass | **SELFTEST PASSED** |

**Why the 5x+1 row is lethal.** Everything in P0 and E1 holds word for word for 5x+1: the bijection, the ultrametric, the shift, the isometric ring and the clash identity with its unbounded carry. Yet in that ring positive integers *are* periodic points (13, 17), and a positive integer *does* appear to live in the cone forever (7). So any proof built only from "M̂ is a compact ultrametric ring and S is the shift" proves false things about 5x+1. A proof for 3x+1 has to use a number: 3 < 4, or log₂3 < 2, or the cone's drift being negative. The relay version is the same: C2 shows that with 2 lifts kept out of 2 (no slivering) every integer survives. So the 2-of-8 sliver ratio of C_{8/9} is load-bearing, exactly as 321 found.

---

## Audit 269 table (Build 347)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | skew-(p/q)-adic chart: flip lemma, prefix bijection, triangular decode, ultrametric, exact shift conjugacy with constant p/q, transported ring with isometric ⊕ (PROVED); finite carry table σ(ξ ⊕ η) = σξ ⊕ ση ⊕ T(c) on constant-slope rings and unbounded carry on 3x+1 (PROVED); strict half-tube set not closed (PROVED) |
| **B** (heights and size) | none new; periodic strings are rationals c/(2^L − 3^U) (PROVED), which is the old cycle equation in new clothes |
| **C** (statistics) | carry cascade 33–57 of 64 digits, flat influence 0.25–0.50 vs geometric decay in plain charts (MEASURED); half-tube prefix growth exactly 3/2 per digit, so (3/4)ⁿ mass (COMPUTER-ASSISTED to n = 26); cone growth toward 1.932 (MEASURED to n = 400) |
| **D** (finite window) | least positive entries and record ladders for all four targets (COMPUTER-ASSISTED) |
| **Closure axis** | 4/2 collapse; 3/2 odd relay = whole space; negative ghosts are the constant strings; 5x+1 positive cycles |
| **Empty cell** | **Still empty.** The skew chart makes each target a clean closed subshift. But Wall 3 (density) is a theorem, so the question stays "does one particular point lie in a measure-zero closed set", and the topology can't answer it. |

## Standing benchmarks after 347

| Benchmark | Before | Now |
|---|---|---|
| Chart for the shift | ℤ₂ (dynamics non-local) | **skew rings M̂_{p/q}: dynamics = shift, exact bijection, triangular decode** |
| Locality trade-off | informal | **measured: skew influence flat at 0.25–0.50, plain decays as q^(−(k−j))** |
| Half-tube subcritical law | (3/4)ᵗ from a histogram (321) | **(3/2)ⁿ prefix count of 2ⁿ, exact to n = 26** |
| B₃,₂ relay least entries | — | **exact to 18 digits (3,566,845,947)** |
| Wall 3 | stated | **PROVED for all four targets** |
| Wall break | No | **No** |

## What I'd weld next

- **A carry automaton on the constant-slope rings.** Because c only takes the values {0, −1} (or {0, −1, −2}), σ(ξ ⊕ η) − σξ − ση is a fixed finite set of strings. Addition on M̂⁺_{3/2} might then be a transducer with *infinite* memory but a very regular one. Learn it digit by digit and see if it has finitely many states up to the shift. If it does, "x + 1" in skew coordinates is computable by a machine you can draw, and the half tube's integer question becomes a question about that machine's language.
- **Use the 5x+1 split as a probe.** Every candidate argument from E1 can be run on 3x+1 and 5x+1 side by side. The ones that don't tell them apart are dead on arrival, and that's a cheap filter for the next ten ideas.
- **Boundary strings of Z̄_{3/2}.** These are the strings with a tail exactly 3/2. They're the only place the strict and closed problems differ, and the greedy expansion shows they exist. Are any of them integers in the ceiling chart? A short exact search would settle it to some depth.
