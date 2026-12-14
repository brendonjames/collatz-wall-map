# Build 352: the ±1-character matrix of the skew chart

Folder: `skewduality352/` (`scripts/skewduality352.py`, `raw/`, this file).
Synced from disk first: `skewadic347/`, `skewcarry348/`, `adelicskew351/`, `walshcoin305/`, `spectral309/`, `cantor89_315/`, `coinmix343/` (for τ = (1 − ρ)/(1 + ρ)), `harness294/`.

**A note on the brief.** It arrived cut off in the middle of E1.2, at "(D_k f)(ξ) := (f(ξ ⊕ q^k) − f(ξ)) vs (S". I ran everything up to that point in full. For the difference operators I ran the natural three-way comparison (E2) and flagged it as partial. If the rest of the brief turns up, E2 is the part to redo.

All matrix entries are exact integers (Z = 2ᴺM). The orthogonality and block checks are exact integer or exact-in-float64 comparisons, because every sum stays below 2⁵³. Only the singular values and noise norms are floating point.

---

## The short version

1. **The matrix is better behaved than the brief predicted (PROVED + 0 failures).** M is orthogonal, as expected. But it isn't merely triangular: **it is block-diagonal**. M_{A,S} = 0 unless A and S have the *same* top index. The reason is that the prefix bijection runs both ways: input bits ≤ t determine skew digits ≤ t, and skew digits ≤ t determine input bits ≤ t. The block for top index t is a 2ᵗ × 2ᵗ orthogonal matrix, and the corners are stable from one depth to the next. Checks:
   - 3/2 ceiling, 3x+1 and 5x+1, dense to N = 11, plus 40 random rows at N = 14;
   - 9/8 relay, dense to N = 12, plus rows at N = 18;
   - 5/4 (B₅), dense to N = 12.
   All gave **0 off-block entries** and **0 orthogonality failures**. In C1 (4/2), the chart hits only 2 words, M has rank 2, and the off-block mass is everywhere.

2. **The 3/2 ceiling ring's matrix is half zeros, for a reason we already own (PROVED).** The complement involution c(x) = −1 − x flips every input bit and every skew digit. So M_{A,S} = (−1)^{|A|+|S|}M_{A,S}, and every entry with |A| + |S| odd vanishes. Measured: exactly 50.00% nonzero in every block from t = 3 on. The 3x+1 and 5x+1 blocks are 100% dense, and their largest entries shrink: max|M| = 0.18 and 0.15 at t = 10, against 0.48 on the ceiling ring.

3. **The brief's "σ₁ = 1 vs σ₁ < 1" separation comes in two readings, and only one of them is spectral.**
   - **Point reading** (both projections onto sets of points). σ₁ is exactly 0 or 1, because two coordinate projections commute. "σ₁ = 1" just means "some sparse integer survives to depth N". That's a finite search in disguise.
     - 5x+1 does keep σ₁ = 1 forever at popcount 2 (witnesses 5, 9, 17) and at popcount 3 (13, 7).
     - But so does 3x+1 at popcount 4, through x = 27.
     - The half tube keeps σ₁ = 1 to depth 35 at popcount 4.
   - **Mixed reading** (target points vs low-degree characters). This is a genuine cosine.
     - It decays on every slivered target: half tube 0.23, B₅ 0.16 and relay 0.14 at K = 1.
     - It stays high on 5x+1: 0.97 at K = 3, N = 14.
     - It equals 1 on C2.
     - Two bounds pin it from scratch: **vol ≤ σ₁² ≤ vol × (number of characters of degree ≤ K)**. And σ₁ = 1 is impossible once vol < 2⁻ᴷ.

   So the separation is real, but **it is a volume separation**. The cosine sees the same thing the 351 product space saw: the target's mass.

4. **Wall 5, located exactly.** At τ = 1 (no noise), ‖1_D′ M‖ = 1 for every non-empty target, because M is orthogonal. At τ = 1/3 (ρ = 1/2), the noise-weighted norm is just **1.0–1.3 × √vol** on every machine. It never drops meaningfully below the volume line. The ±1-character side adds no information beyond the target's size.

**Wall break: No.** The matrix is beautiful and exact. It's block-diagonal, with a parity sieve on the ceiling ring and fully mixing blocks on the parity charts. But every projection quantity it produces is pinned between √vol and √(vol·#characters). Separating a positive survivor from a ghost would need sign information at depth ∞, and every finite depth erases it (C3: −5 is 2¹⁸ − 5 at depth 18).

---

## P0. The matrix (`raw/P0.txt`)

Set-up: π(x) = Σ_t ε_t qᵗ packs the first N/a skew digits into N bits (q = 2ᵃ). Then M_{A,S} = 2⁻ᴺ Σ_x ψ_A(π(x)) w_S(x). Compute G[x, A] = ψ_A(π(x)), which is the row π(x) of the ±1 matrix, and run the fast ±1-character transform down the columns. That gives Z = 2ᴺM in integers, in N·4ᴺ operations.

### P0.1 Orthogonality (PROVED)

Composition with T is a permutation of the 2ᴺ points. The normalized characters {ψ_A} and {w_S} are orthonormal bases of the same function space, so the permutation's matrix between them is orthogonal. Checked as ZZᵀ = 4ᴺI exactly, on every machine and depth in the table below.

### P0.2 Block-diagonality (PROVED; stronger than the brief's triangularity)

Let t = max(A). ψ_A∘T depends only on skew digits ≤ t. Those depend only on input bits ≤ t, by the flip lemma's prefix bijection. So ψ_A∘T is orthogonal to every w_S with max(S) > t.

Now run the same argument backward. w_S∘T⁻¹ depends only on input bits ≤ max(S), which depend only on skew digits ≤ max(S). So it is orthogonal to every ψ_A with max(A) > max(S). Together: **M_{A,S} = 0 unless max(A) = max(S)**.

For q = 8 and q = 4 the same holds **at the level of single bits**, not just whole digits. On the relay chart, ε_t ≡ C_t + 9ᵗb_t ≡ C_t + b_t mod 8, since 9 ≡ 1 mod 8. So the low j bits of ε_t and of b_t determine each other, given the carry. B₅ works the same way, since 5 ≡ 1 mod 4. In general the bit-level blocks need p ≡ 1 mod q.

| machine | N | ZZᵀ = 4ᴺI | π one-to-one | entries off the bit blocks | corner N − a → N |
|---|---|---|---|---|---|
| 3/2 ceiling | 8, 10, 11 | yes | yes | 0 | equal |
| 3x+1 | 8, 10, 11 | yes | yes | 0 | equal |
| 5x+1 | 8, 10, 11 | yes | yes | 0 | equal |
| 9/8 relay | 6, 9, 12 | yes | yes | 0 | equal |
| 5/4 (B₅) | 8, 10, 12 | yes | yes | 0 | equal |
| C1 4/2 | 8, 10 | **no** | **no** | **254, 1022** | equal |

Rows on demand: 40 random rows at N = 14 for the three q = 2 machines and at N = 18 for the relay. Every row has norm 1 and is supported inside its own block. **0 failures.**

### P0.3 Corner stability (PROVED)

If A, S ⊆ {0..N−1}, then ψ_A∘T and w_S use only the first N bits. Doubling the range doubles the sum and the normalizer alike. Checked N → N + a on all six machines (C1 included, since this part doesn't need one-to-one-ness). So M^(∞) is a well-defined infinite block-diagonal orthogonal matrix, with one finite block per top index.

---

## E1. Anatomy and projections (`raw/E1.txt`, `raw/E1b.txt`)

### E1.1 Inside the blocks (MEASURED)

At N = 11 (12 for the relay), per block t:

| t | 3/2 ceiling: max\|M\|, nonzero share, participation | 3x+1: max\|M\|, nonzero share, participation | 5x+1: max\|M\|, nonzero share, participation |
|---|---|---|---|
| 4 | 0.750, 0.50, 2.9 / 16 | 0.625, 1.00, 6.5 / 16 | 0.625, 1.00, 6.5 / 16 |
| 6 | 0.688, 0.50, 7.9 / 64 | 0.406, 1.00, 22.3 / 64 | 0.406, 1.00, 20.5 / 64 |
| 8 | 0.484, 0.50, 25.5 / 256 | 0.258, 1.00, 81.9 / 256 | 0.242, 1.00, 83.8 / 256 |
| 10 | 0.480, 0.50, 74 / 1024 | **0.178**, 1.00, **301** / 1024 | **0.154**, 1.00, **314** / 1024 |

"Participation" counts how many entries a row is effectively spread over: 1/Σ M⁴, against the block size.

- **The parity charts mix hard.** Each row spreads over about 30% of its block, and the largest entry halves every two levels or so.
- **The ceiling ring mixes much less.** Its rows spread over about 7% of the block, and entries near 1/2 survive to t = 10.
- The relay is in between: blocks of size 7·8ᵗ, 39% nonzero at t = 3, max entry 0.40.

**Why exactly half the ceiling ring's entries vanish (PROVED).** c(x) = −1 − x is bitwise complement in ℤ₂, and it commutes with x ↦ ⌈3x/2⌉ (348). The ceiling ring's digit is x_t mod 2, so the digits of c(x) are the complements of the digits of x. Hence ψ_A(T(c x)) = (−1)^{|A|}ψ_A(T(x)) and w_S(c x) = (−1)^{|S|}w_S(x). Substituting x → c(x) in the sum gives M_{A,S} = (−1)^{|A|+|S|}M_{A,S}. So **every entry with |A| + |S| odd is zero**, which is exactly the measured 0.5000.

### E1.2 Single-digit rows

The top character degree in the input expansion of ψ_{t}, the parity of skew digit t:

| t | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | … | 13 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3/2 ceiling | 1 | 1 | 3 | 3 | 5 | 5 | 7 | 7 | … | 13 |
| 3x+1 | 1 | 1 | 3 | 4 | 5 | 6 | 7 | 8 | … | 14 |
| 5x+1 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | … | 14 |

The ceiling ring shows only odd degrees, as the parity sieve demands. The parity charts reach full degree t + 1 from t = 2 on. One caution against reading these as 348's numbers: 348's degrees were bit-level polynomial degrees over F₂ (deg g_t = t − 1 on the ceiling ring). These are ±1-character degrees, which can only be equal or larger. On the ceiling ring they are larger by the parity rounding.

### E1.3 The projection test, point reading (PROVED trivial + MEASURED)

If both projections are onto sets of points (target points D′ and integers of popcount ≤ K), they are diagonal in the same basis. So Π_D Π_K is the projection onto D′ ∩ {popcount ≤ K}, and **σ₁ is exactly 1 or 0**, with nothing in between. The brief's "σ₁ = 1 iff the intersection is non-empty" is true, but the alternative is 0, not a decaying cosine.

The data then measures how deep sparse integers survive. Below is the last N ≤ 40 at which some odd x ∈ [3, 2ᴺ) with popcount ≤ K is still in the target. I excluded x = 1, which is a cycle of both parity maps, and even x, which buy the half tube free leading zeros.

| K | half tube | 3x+1 (drop rule) | 5x+1 (drop rule) | 9/8 relay (bits) |
|---|---|---|---|---|
| 2 | 9 (x = 9) | 3 (x = 3) | **≥ 40** (x = 5) | 3 (x = 3) |
| 3 | 21 (x = 265) | 6 (x = 7) | **≥ 40** (x = 5) | 3 (x = 3) |
| 4 | 35 (x = 2097417) | **≥ 40** (x = 27) | ≥ 40 | 9 (x = 23) |
| 5 | ≥ 40 (x = 268567049) | ≥ 40 | ≥ 40 | 9 |

5x+1 holds σ₁ = 1 forever at popcount 2: 5 falls into the 13-cycle, 9 and 17 also survive, and 13 and 7 survive at popcount 3 (C4). That's the brief's prediction, confirmed. But 3x+1 also reaches ≥ 40 at popcount 4, through 27 = 11011₂, whose stopping time is 59. So this reading doesn't separate "has a positive survivor" from "has a long transient". It's the survival-depth table under another name.

### E1.4 The projection test, mixed reading (PROVED bounds + MEASURED)

The spectral version puts target points on one side and low-degree ±1 characters on the other. σ₁² is the top eigenvalue of the degree-≤K characters' Gram matrix restricted to D′. It asks how strongly a smooth function can concentrate on the target.

| machine | vol at N = 14 | σ₁, K = 1 | K = 2 | K = 3 | σ₁ trend in N (K = 1) |
|---|---|---|---|---|---|
| half tube | 0.0276 | 0.232 | 0.338 | 0.463 | 0.87 → 0.72 → 0.55 → 0.41 → 0.31 → 0.23 |
| 9/8 relay (N = 12) | 0.0039 | 0.138 | 0.259 | 0.425 | 0.50 → 0.14 |
| B₅ | 0.0078 | 0.164 | 0.260 | 0.405 | 0.87 → 0.16 |
| 3x+1 cone | 0.0448 | 0.428 | 0.632 | 0.798 | 0.78 → 0.43, slow |
| 5x+1 cone | 0.2338 | 0.776 | 0.917 | **0.973** | 0.92 → 0.78, flattening |
| C2 (all legal) | 1 | 1 | 1 | 1 | flat at 1 |

Two from-scratch bounds explain the whole table.

- **Lower: σ₁² ≥ vol.** Use the constant function.
- **Upper: σ₁² ≤ vol × #{S : |S| ≤ K}.** For f = Σ c_S w_S: ‖1_D f‖² ≤ vol·max|f|² ≤ vol·(Σ|c_S|)² ≤ vol·#S·Σc_S². Measured σ₁²/vol at N = 14, K = 1/2/3:
  - half tube: 1.9 / 4.1 / 7.8, against #S = 15 / 106 / 470;
  - 5x+1: 2.6 / 3.6 / 4.1;
  - relay (N = 12): 4.9 / 17 / 46, against #S = 13 / 79 / 299.
- **σ₁ = 1 needs vol ≥ 2⁻ᴷ.** A nonzero function of ±1-degree ≤ K is nonzero on at least 2^{N−K} points. Proof by peeling off the last coordinate: f = g + (−1)^{x_N}h with deg h ≤ K − 1. If h ≡ 0, use g on both halves. Otherwise each of the ≥ 2^{N−K} points where h ≠ 0 gives at least one of g ± h ≠ 0. So a degree-≤K function living entirely on D′ forces vol(D′) ≥ 2⁻ᴷ. That's why 5x+1 at K = 3 sits at 0.973 and not 1, even with 13 and 17 inside: their two points are far too few.

**The verdict on the separation.** In this reading σ₁ → 0 exactly when vol·N^K → 0. That holds for every slivered target, whose volume dies exponentially. It fails for 5x+1, whose cone keeps 23% of the mass, and for C2. For 3x+1 the cone volume dies slowly (about 1/√N), and σ₁ follows it down slowly. **The cosine is a volume meter with a polynomial fudge factor.** It can't see individual integers, positive or negative.

### E1.5 The noise-weighted norm, and where Wall 5 sits (MEASURED)

‖1_D′ T_τ‖, where T_τ multiplies w_S by τ^{|S|}, by power iteration with the fast transform at N = 6, 12, 18:

| machine | τ = 1/3, N = 18 | √vol, N = 18 | ratio | τ = 1 |
|---|---|---|---|---|
| half tube | 0.0976 | 0.0935 | 1.04 | 1.0000 |
| 3x+1 cone | 0.2000 | 0.1691 | 1.18 | 1.0000 |
| 5x+1 cone | 0.5177 | 0.4778 | 1.08 | 1.0000 |
| 9/8 relay | 0.0201 | 0.0156 | 1.29 | 1.0000 |
| B₅ | 0.0509 | 0.0442 | 1.15 | 1.0000 |
| C2 | 1.0000 | 1.0000 | 1.00 | 1.0000 |

At τ = 1 the norm is 1 on every machine. That's Wall 5 (entry 41) in its plainest form: an orthogonal operator, or a projection with nothing to damp, preserves norm, so a sign-blind norm sees nothing. At τ = 1/3 the noise does its job, but what it uncovers is **√vol, up to 4–29%**. The relay has the largest excess (1.29), matching 343's finding that the relay's tilt does carry a little low-degree structure. Nothing here comes near distinguishing a target with a positive survivor from one without.

---

## E2. Difference operators (partial brief) (`raw/E2.txt`)

For f = 1_D′ at depth 16 (12 for the relay), three ways to nudge a point:

- **bit:** flip input bit k, P[f(x) ≠ f(x ⊕ 2ᵏ)];
- **add:** add 2ᵏ in ℤ₂, which in skew coordinates is translation by T(2ᵏ): P[f(x) ≠ f(x + 2ᵏ)];
- **digit:** flip skew digit k on the word side.

| machine | bit (k = 0, 5, 10, 15) | add (k = 0, 5, 10, 15) | digit (k = 0, 5, 10, 15) |
|---|---|---|---|
| half tube (vol 0.0155) | .031 .031 .027 .010 | .031 .031 .027 .010 | .010 .019 .019 .010 |
| 3x+1 cone (vol 0.032) | .065 .049 .030 .015 | .065 .048 .030 .015 | .065 .031 .020 .015 |
| 5x+1 cone (vol 0.234) | .468 .117 .045 0 | .468 .119 .045 0 | .468 .091 .038 0 |
| 9/8 relay (vol 0.0039) | .0078 throughout, .002 at k = 8 | .0078, .0039 at k = 8 | **0 at k = 2, 5, 8, 11**, .0078 elsewhere |

What this shows:

1. **Adding 2ᵏ and flipping bit k are nearly the same operator.** They agree to the third decimal almost everywhere. Carries past bit k only matter on the tiny part of the target sitting right at a carry boundary.
2. **Flipping a skew digit costs less than flipping an input bit**, by up to a factor 3 on the half tube. That's expected: the target is defined by digits, so its digit boundary is its natural edge, while an input flip at bit k rewrites every digit from k upward.
3. **The relay's digit column has exact zeros at k ≡ 2 mod 3.** Bit 2 of a base-8 digit swaps 3 = 011 and 7 = 111, so that flip keeps the target exactly. That's the relay's L ↔ L′ swap seen as a single bit, the mirror symmetry from 305 in difference-operator form.

All three operators have influence ≈ 2·vol on the low bits and fade toward the top, the textbook profile of a set defined by early digits. If the missing half of the brief wanted a specific divided-difference identity, this is the data it would sit on.

---

## Controls (`raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`)

- **C1 (4/2):** the chart hits **2** of 2ᴺ words at every N. M has rank 2, and all 2ᴺ columns are nonzero (everything piles onto two rows). It is not orthogonal and not block-diagonal. Without coprimality the whole structure collapses, as it should.
- **C2 (critical odd relay, every digit legal):** σ₁ = 1.000000 (degree ≤ 2) and noise norm 1.000000 at N = 8 and 12. The full-volume target is invisible to every projection test.
- **C3 (ghost phases):** M reconstructs ψ_A(T(g)) exactly for the ghosts −5 and −9 (relay) and −1 (B₅). At depth N each ghost *is* the positive integer 2ᴺ + g (262139, 262135, 65535), whose N-bit word is the ghost's word: all 3s, all 7s, all 3s. **No finite-depth character statement can tell a ghost from a positive integer.** That's the erasure, PROVED by construction.
- **C4 (5x+1):** 13, 17, 7 and 9 survive 40 of 40 steps under the drop rule, and 11 drops at step 2. The drop test can say no.
- **Harness:** `blindspot_harness.py --selftest` → **SELFTEST PASSED**.

---

## Audit 269 table (Build 352)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | M^(N) orthogonal, **block-diagonal by top index** (bit-level when p ≡ 1 mod q), corner-stable; ceiling-ring parity sieve M_{A,S} = 0 for odd \|A\| + \|S\|; ghosts equal 2ᴺ + g at every depth (all PROVED, 0 failures) |
| **B** (heights and size) | nothing new |
| **C** (statistics) | vol ≤ σ₁² ≤ vol·#S; σ₁ = 1 impossible below vol 2⁻ᴷ (PROVED); block mixing (participation ≈ 30% on parity charts, 7% on ceiling); noise norm = 1.04–1.29·√vol (MEASURED) |
| **D** (finite window) | dense matrices to N = 11/12, rows to 14/18; sparse-integer survival table to depth 40 (COMPUTER-ASSISTED) |
| **Closure axis** | C1 collapse; C2 all norms 1; 5x+1 cosines stay near 1 |
| **Empty cell** | **Still empty.** Every projection quantity is a function of the target's volume, to within polynomial factors. Wall 5 sits exactly at τ = 1, and the noise only reveals √vol. |

## Standing benchmarks after 352

| Benchmark | Before | Now |
|---|---|---|
| Character matrix of the chart | — | **orthogonal, block-diagonal, corner-stable; exact to N = 12** |
| Ceiling-ring structure | complement involution (348) | **kills exactly half the matrix** |
| Projection separation | predicted σ₁ = 1 vs < 1 | **point reading: 0/1 finite search; mixed reading: a volume meter, vol ≤ σ₁² ≤ vol·#S** |
| Wall 5 location | entry 41 (315, 343) | **τ = 1 exactly; at τ = 1/3 norms are 1.04–1.29·√vol** |
| Ghost erasure | — | **ghost = 2ᴺ + g at every depth (C3)** |
| Wall break | No | **No** |

## What I'd weld next

- **Sign-sensitive block invariants.** Every quantity here is a norm, and norms are volume. The blocks carry signs. Take the trace of each block, or its determinant (±1), or the cycle type of the permutation it encodes, and compare the 3x+1, 5x+1 and ceiling blocks at each t. Those are the first invariants in this frame that are not blind to sign.
- **The ceiling ring's sieve, generalized.** Any involution that commutes with the chart and flips all digits halves the matrix. Hunt for more commuting symmetries on the relay (305's mirror y ↦ −14 − y is one) and count how many independent sieves each machine has. More sieves means a sparser matrix, and sparser blocks might be where a sign argument can grip.
- **Finish E2 when the rest of the brief surfaces.**
