# Build 382: sign-sensitive block invariants of the skew character matrix

Folder: `blocksieve382/` (`scripts/`, `raw/`, this file). Synced from `skewduality352/` (build and `skewduality352.py`), `skewcarry348/` (the flip lemma ε_t = b_t ⊕ g_t, the degree table, the 3x+1 ↔ 5x+1 conjugacy), `walshcoin305/` (the relay mirror), `spectral309/` and `harness294/`.

Everything in P0 is exact: Z = 2ᴺM in int64 (all sums below 2⁵³), traces as integers, determinants by fraction-free elimination in Python integers (t ≤ 5) and mod two 31-bit primes (t ≤ 9). Only the eigenvalue comparison is floating point, and it is a check, not a source.

---

## The short version

1. **Your two-line identity is right, and it opens up into a full lifting rule (PROVED, 0 mismatches).**
   - M = H·P·H, where H is the normalized ±1-character transform and P is the permutation matrix of the chart π_N. So the trace of M is the number of fixed points of π_N and det M = sgn(π_N).
   - Every block goes further. A cycle of π_t of length ℓ either **splits** at the next bit (two cycles of length ℓ) or **doubles** (one cycle of length 2ℓ). Block t then carries the ℓ-th roots of unity for each split cycle, and the roots of z^ℓ = −1 for each doubled cycle.
   - So **Tr M⁽ᵗ⁾ = (split fixed points) − (doubled fixed points) = Fix(π_{t+1}) − Fix(π_t)**, and **det M⁽ᵗ⁾ = sgn(π_{t+1})·sgn(π_t)**.
   - Checked on 8 machines, every block t ≤ 9 (t ≤ 11 for trace on the relay): trace, determinant and the whole spectrum. **0 mismatches**; spectra agree to 3·10⁻¹⁴.

2. **The determinant is dead: it is +1 on every block from t = 3 on, for every mx+1 (PROVED).**
   - sgn(π_{t+1}) = (−1)^wt(g_t), where wt(g_t) counts the inputs that flip digit t. A pairing argument (flip bit t − 1, then track one step) gives wt(g_t) ≡ wt(g_{t−1}) mod 2 once t ≥ 3, for every odd m.
   - So sgn(π_N) freezes at −1 (from N = 2 if m ≡ 1 mod 4, from N = 3 if m ≡ 3 mod 4), and det M⁽ᵗ⁾ = +1 forever after.
   - The same proof explains 348's observation that the all-bits monomial of g_t is always present: its coefficient *is* wt(g_t) mod 2.
   - Measured +1 on every block t ≥ 3 for 3x+1, 5x+1, 7x+1 … 19x+1, the relay, B₅ and both wires. One frozen bit can't separate anything.

3. **The trace is a fixed-point tree, and it obeys a mod-4 law, not a convergence law (PROVED + MEASURED).**
   - **m ≡ 1 mod 4 (5x+1, 9x+1, 13x+1, 17x+1, the ceiling wire):** Fix(π_N) = 2 for every N, the only 2-adic fixed point is 0, and **every block from t = 1 on is traceless**. Proof in two lines: an odd x flips digit 1 because (m + 1)/2 is odd, and π(2y) = 2π(y) peels off even inputs.
   - **m ≡ 3 mod 4:** odd fixed points appear at depth 3.
     - 3x+1 grows: Fix = 254 at N = 20, holding 0, −1 and all −2ᵏ.
     - 7x+1 grows faster (350), holding −1/3 and −2/3.
     - 15x+1 and 19x+1 grow (268 and 64).
     - 11x+1 stalls at 6 with only 0 as a true 2-adic point.
   - 3x+1 sits right next to the divergent 7x+1 and 15x+1, and away from 5x+1. **So trace and fixed points separate 3x+1 from 5x+1, but it's a mod-4 bit, not convergence.**

4. **The relay's 39% is a bit-level block law times blocks that fill in, and there is no mirror sieve (PROVED + MEASURED).**
   - 9 ≡ 1 mod 8 makes M block-diagonal at **bit** level (352's lemma). Inside a digit shell of size 7·8ʲ, the bit blocks have sizes 8ʲ, 2·8ʲ and 4·8ʲ. They cover exactly **(1 + 4 + 16)/49 = 3/7 = 42.9%** of the shell.
   - Inside the bit blocks the nonzero share climbs: 0.50, 0.63, 0.66 (digit 1); 0.78, 0.76, 0.81 (digit 2); 0.88, 0.91, 0.92 (digit 3). That reproduces 352's 39.3% at digit 3 exactly, and the shell share heads to 3/7.
   - The only XOR translations that commute with any chart are the free top bit, plus the complement on the 3/2 ceiling. The mirror y ↦ −14 − y is an *additive* map: on words it acts digitwise as d ↦ 2 − d mod 8, which isn't bit-affine. It relates entries but kills none.
   - B₅: the bit blocks cover (1 + 4)/9 = 5/9 of each shell, and inside them it's **100% dense**.

5. **E2: the shift is a clean grade-raising operator, and every bijection that respects residues is grade-preserving, so the brief's "+1 mixes all blocks" is wrong (PROVED, exact to 0.0).**
   - f ↦ f∘T sends input block t **exactly** into block t + a, and equals Mᵀ·Σ₀·M, where Σ₀ just shifts word characters up a bit-slots. Difference 0.0.
   - f(x + 1) − f(x) is **block-diagonal in both bases**: zero leakage. The same goes for every XOR flip, every odometer step and the mirrors. The reason is that each of them respects residues mod 2ⁿ for all n.
   - The commutator [Σ, Δ₊₁] lands entirely in grade t + a. Its size per unit vector has a closed form: **2 − 2·P(v₂(D) > t) + 2·P(v₂(D) = t)**, with D = (T(x) + 1) − T(x + 1). That matches to 3 decimals on every block of every machine.
   - The stationary values are 2 (every parity chart: T never commutes with +1), 1 (3/2 ceiling: it commutes on odd x), 0.75 (relay) and 0.5 (B₅).
   - C1 (4/2) is the only machine where Σ *lowers* the grade. That's the collapse.

**Wall break: No.** These are the first sign-sensitive numbers in this frame, and they're exact. But the determinant is a frozen bit, and the trace is governed by m mod 4. Neither sees which integers are on which side of the barrier.

---

## P0. The permutation identities (`raw/P0_verify.txt`, `scripts/verify382.py`, `scripts/cycles382.py`)

### P0.1 M is a conjugated permutation (PROVED)

Put both bases in the same normalized ±1 transform H (symmetric, orthogonal, H² = I). The point basis carries the permutation matrix P of π_N. Then M_{A,S} = 2⁻ᴺ Σ_x ψ_A(π(x))·w_S(x) is exactly (H·Pᵀ·H)_{A,S}. A conjugated permutation keeps its trace and determinant, and sgn(π⁻¹) = sgn(π). So:

- Tr M_{≤N−1} = Fix(π_N);
- det M_{≤N−1} = sgn(π_N).

### P0.2 The lifting rule, block by block (PROVED)

The charts respect residues: π(x) mod 2ⁿ depends only on x mod 2ⁿ, for every n (bit level on the relay and B₅ because 9 ≡ 1 mod 8 and 5 ≡ 1 mod 4; checked directly on all 2²⁰ or 2²¹ points). So functions of the low t bits form a family V_t, closed under sums, that the permutation preserves. Block t is the action on V_{t+1} ⊖ V_t.

Take a cycle of π_t with length ℓ and representative x. Its two lifts at level t + 1 either form two cycles of length ℓ ("split", when π_{t+1}^ℓ(x) = x) or one of length 2ℓ ("double"). On V_{t+1} the eigenvalues are ℓ-th roots twice (split) or 2ℓ-th roots (double). Subtracting the copy already in V_t leaves:

- **split:** the ℓ-th roots of unity, which sum to 1 if ℓ = 1 and 0 otherwise, with product (−1)^(ℓ−1);
- **double:** the roots of z^ℓ = −1, which sum to −1 if ℓ = 1 and 0 otherwise, with product (−1)^ℓ.

So **Tr M⁽ᵗ⁾ = #split fixed points − #doubled fixed points**, which telescopes to Fix(π_{t+1}) − Fix(π_t). And **det M⁽ᵗ⁾ = Π_split (−1)^(ℓ−1) · Π_double (−1)^ℓ = sgn(π_{t+1})·sgn(π_t)**. ∎

A fixed point x of π_t splits exactly when g_t(x) = 0. Then both x and x + 2ᵗ are fixed, because bit t of π(x + 2ᵗb) is b ⊕ g_t(x). So the fixed points form a binary tree. The trace of block t is the number of nodes that branch minus the number that die at that level.

For q = 2ᵃ, the same rule holds bit by bit whenever p ≡ 1 mod q. Then the "a-bit generalization" is just the bit-level rule applied a times per digit.

### P0.3 The exact checks (COMPUTER-ASSISTED)

| machine | N | ZZᵀ = 4ᴺI | off-bit-block entries | trace = rule | det = rule (mod p; fraction-free ≤ 5) | spectrum = rule |
|---|---|---|---|---|---|---|
| 3/2 ceiling | 10 | yes | 0 | 10/10 | 10/10 | 10/10 |
| 3x+1 | 10 | yes | 0 | 10/10 | 10/10 | 10/10 |
| 5x+1 | 10 | yes | 0 | 10/10 | 10/10 | 10/10 |
| 7x+1 | 10 | yes | 0 | 10/10 | 10/10 | 10/10 |
| 9/8 relay | 12 | yes | 0 | 12/12 | 10/10 | 10/10 |
| 5/4 (B₅) | 10 | yes | 0 | 10/10 | 10/10 | 10/10 |
| floor wire | 10 | yes | 0 | 10/10 | 10/10 | 10/10 |
| ceiling wire | 10 | yes | 0 | 10/10 | 10/10 | 10/10 |

**Total mismatches: 0.** The largest spectrum gap is 3.2·10⁻¹⁴. The cycle data come from the full charts at N = 20, which is 1,048,576 points per machine (`raw/cyc20.json`). The lifting rule held on all 20 levels of all 8 bijective machines (`raw/cyc20.txt`, "rule mismatches 0").

### P0.4 The determinant is frozen (PROVED)

- **Step 1: sign = flip count.** Write π_{t+1}(x̄ + 2ᵗb) = π_t(x̄) + 2ᵗ(b ⊕ g_t(x̄)). That's two layers moved by π_t, which has sign sgn(π_t)² = +1, followed by wt(g_t) transpositions. So **sgn(π_{t+1}) = (−1)^wt(g_t)**.
- **Step 2: weight parity.** Pair x with x ⊕ 2^(t−1) (both below 2ᵗ). After t − 1 steps their values differ by m^U, where U counts odd steps. Push both through one more step and ask whether the parities differ:
  - **m ≡ 1 mod 4:** they differ exactly when ε_{t−1}(x) = 0. So wt(g_t) ≡ #{x : g_{t−1}(x) = 0} = 2^(t−1) − wt(g_{t−1}) ≡ wt(g_{t−1}) for t ≥ 2.
  - **m ≡ 3 mod 4:** they differ exactly when U + ε_{t−1} is odd. Summing over all words gives (t − 1)·2^(t−2) + wt(g_{t−1}) ≡ wt(g_{t−1}) for t ≥ 3.
- **So** sgn(π_N) is constant from N = 2 (m ≡ 1) or N = 3 (m ≡ 3). It equals −1 in both cases, because g₁ = b₀ when m ≡ 1, and wt(g₂) is odd when m ≡ 3. Hence **det M⁽ᵗ⁾ = +1 for every t ≥ 3**. ∎

Measured exactly on 3x+1 through 19x+1 (`raw/modfour.txt`): signs `+-------…` for m ≡ 1 and `++------…` for m ≡ 3, and det +1 on every block t ≥ 3. The 3/2 ceiling keeps sgn = +1 throughout: its complement symmetry pairs inputs so wt(g_t) is even. That is 348's "degree t − 1" in sign form. The relay and B₅ also give det +1 for every t ≥ 3.

---

## E1. Cycle anatomy (`raw/cyc20.txt`, `raw/modfour.txt`)

### E1.1 The sign-sensitive table (COMPUTER-ASSISTED)

| machine | Fix(π_N) at N = 4, 8, 12, 16, 20 | cycles at N = 20 | longest cycle at N = 20 | Tr M⁽ᵗ⁾, t = 10 … 19 |
|---|---|---|---|---|
| 3/2 ceiling | 8, 16, 16, 32, 72 | 258 | 262,144 = 2^(N−2) | 0 8 0 0 0 16 0 16 0 24 |
| 3x+1 | 10, 44, 96, 182, 254 | 9,775 | 65,536 = 2^(N−4) | 12 16 26 22 18 20 18 12 16 26 |
| 5x+1 | 2, 2, 2, 2, 2 | 763 | 131,072 = 2^(N−3) | all 0 |
| 7x+1 | 8, 34, 86, 186, 350 | 11,353 | 32,768 = 2^(N−5) | 14 18 22 26 26 26 32 40 42 50 |
| 9/8 relay | 8, 8, 32, 16, 32 | 702 | 131,072 | 8 8 0 −24 8 0 0 16 −16 16 |
| 5/4 (B₅) | 8, 12, 28, 48, 116 | 2,375 | 131,072 | 6 2 2 6 2 10 4 40 18 6 |
| floor wire | 2ᴺ | 2ᴺ | 1 | 2ᵗ (identity) |
| ceiling wire | 2 | 2^(N−1) + 1 | 2 | all 0 (negation) |
| C1 4/2 | not a bijection: image size 2 at every N | — | — | — |

det M⁽ᵗ⁾ = +1 for every t ≥ 3 on every row (P0.4).

Three things stand out.

- **Most of the space sits in a few giant cycles.** The longest cycle is a fixed fraction of all 2ᴺ points: a quarter on the ceiling ring, a sixteenth on 3x+1, an eighth on 5x+1. The cycle count grows by about ×1.39 per bit on 3x+1 and 7x+1, and ×1.17 on 5x+1. So the charts are far from the odometer (one cycle) and far from the identity.
- **3x+1 and 5x+1 really do differ here**, even though 348 showed they're conjugate as dynamics. There's no contradiction. π is the chart, the map from integers to their own parity words, and its cycle type depends on laying word space on top of input space. Conjugacy of the dynamics doesn't preserve that overlay.
- **The difference tracks m mod 4.** That's E1.2.

### E1.2 The mod-4 fixed-point law (PROVED for m ≡ 1; MEASURED for m ≡ 3)

**Your self-encoding question has a sharp answer.** A fixed point of π_∞ is a 2-adic x whose parity word *is* x.

- **m ≡ 1 mod 4: only x = 0.** For odd x, digit 1 is b₁ ⊕ ((m + 1)/2 mod 2) = b₁ ⊕ 1, so no odd x is fixed past depth 1. For even x = 2y, π(2y) = 2π(y), so x is fixed iff y is, and y is even again. You peel off twos until nothing is left. At depth N the two survivors are 0 and its top-bit twin 2^(N−1). So **Fix(π_N) = 2 for every N, and every block from t = 1 on is traceless.** Measured on m = 1, 5, 9, 13, 17 to N = 20.
- **m ≡ 3 mod 4: odd fixed points exist, and the tree can be bushy or thin.** For these m, digit 1 of an odd x is just b₁, so the first constraint is free.

  | m | Fix at N = 20 | true 2-adic fixed points found |
  |---|---|---|
  | 3 | 254 | 0, −1, −2, −4, …, −2ᵏ (−1 = 1^∞ rides odd steps forever), plus a growing cloud of non-periodic ones |
  | 7 | 350 | 0, −1/3, −2/3 (period-2 words) |
  | 11 | 6 (frozen from N = 3) | only 0 |
  | 15 | 268 | growing |
  | 19 | 64 | growing slowly |

  The "level-n nodes with a fixed descendant at level 20" count shows real branching on 3x+1: 7, 15, 29 and 60 surviving nodes at n = 4, 8, 12, 16.

**Does it link to convergence? No (MEASURED).** 3x+1 (believed to converge) groups with 7x+1 and 15x+1 (both diverge on most orbits). 5x+1 (diverges) groups with 9x+1 and the halving wire. The split is the bit (m + 1)/2 mod 2, which also shows up in the commutator and the sign proof. That's the "clean mod-4 law" the brief guessed at, and it's all there is.

### E1.3 The relay and B₅ sparsity (PROVED block law + MEASURED fill-in)

**The block law.** Since 9 ≡ 1 mod 8, digit j's low r bits are fixed by the low r bits of b_j plus the carry from below (352). So M is block-diagonal by top **bit**. A digit shell of size 7·8ʲ splits into bit blocks of sizes 8ʲ, 2·8ʲ and 4·8ʲ, which cover (1 + 4 + 16)/49 = **3/7** of the shell's entries. On B₅ (q = 4), shells of 3·4ʲ split into 4ʲ and 2·4ʲ, covering **5/9**.

**The fill-in** (nonzero share inside each bit block, `raw/P0_verify.txt`):

| relay digit j | bit 0 | bit 1 | bit 2 | shell nonzero share | 3/7 × share |
|---|---|---|---|---|---|
| 1 | 0.500 | 0.625 | 0.656 | 0.275 | |
| 2 | 0.781 | 0.763 | 0.812 | 0.343 | |
| 3 | 0.879 | 0.907 | 0.923 | **0.393** | → 0.429 |

352's "39% at t = 3" was the digit-3 shell, and this reproduces it to the third digit. The leftover zeros inside the bit blocks come from the carry bits. Within a digit, adding the carry is addition mod 8. Early on the carry is a simple function of the low digits, with a sparse ±1 spectrum. As depth grows the carry gets complicated and the spectrum fills in. **B₅ is 100% dense inside every bit block**, so its whole sparsity is the 5/9 block law.

**Why the mirror doesn't sieve (PROVED).** A symmetry pair π∘α = β∘π gives M = (H P_β H)·M·(H P_α H)ᵀ. That forces entries to zero only when H P_α H is a signed diagonal, i.e. when α is an XOR translation. Then each entry picks up a sign and the odd-sign ones die, as on the ceiling ring with α = complement.

- I searched all 2¹² − 1 translations c with π(x ⊕ c) ⊕ π(x) constant. Every machine has only the trivial top bit, and the 3/2 ceiling also has the all-ones complement.
- The relay mirror y ↦ −14 − y, which is ~y − 13, acts on words digitwise as d ↦ (2 − d) mod 8: 3 ↔ 7, 0 ↔ 2, 4 ↔ 6, with 1 and 5 fixed. It keeps bit 0 and mixes bits 1–2 with a borrow. That's additive, not XOR. So it's a genuine symmetry of M, but it relates entries without zeroing any.
- B₅'s y ↦ −4 − y is the same story.

---

## E2. Shift, odometer and XOR differences (`raw/E2.txt`, `scripts/e2_382.py`)

Everything here is exact: the products agree with direct formulas to 0.0.

### E2.1 The shift is a pure grade raise (PROVED)

On words, ψ_A(σy) = ψ_{A shifted up a}(y): dropping the first digit shifts every character index up one digit. Since π∘T = σ∘π, the operator Σf = f∘T in the input basis is **Mᵀ·Σ₀·M**. Checked on all 6 bijective machines: max difference 0.0. It sends input block t isometrically into input block t + a, with zero mass anywhere else.

### E2.2 Residue-respecting maps never leak (PROVED; correction to the brief)

If g respects residues (g(x) mod 2ⁿ depends only on x mod 2ⁿ) and is one-to-one, then f ↦ f∘g preserves every V_t and their orthogonal complements. So it is **block-diagonal in the input basis, and, since M is block-diagonal, in the word basis too**. That covers x + 1, x ⊕ 2ᵏ, multiplication by any odd number, both mirrors and the chart itself.

Measured: the largest off-grade root-sum-square mass of Δ₊₁ is **0.00** in both bases on all machines. **The brief's "arithmetic +1 mixes across all blocks" is false.** The +1 map shuffles a lot *inside* each block, but it never crosses one.

The general principle: f ↦ f∘g moves block t into blocks ≤ t + k when g eats k extra bits per output bit. The shift has k = a; everything residue-respecting has k = 0. C1 runs the other way: there T(x) = 2x, and Σ *lowers* the grade (off-grade mass 22.6), which is the collapse.

**Inside the block.** The XOR flip D_k is diagonal in the input basis. In the word basis its off-diagonal share of the root-sum-square size on the top block is 0.43–0.50 on every machine (0.34 on the relay at k = 5). So M turns a clean bit flip into a half-mixed operator. That's 352's ~30% participation seen from the operator side.

### E2.3 The commutator [Σ, Δ₊₁] (PROVED closed form + exact check)

- ΣΔ and ΔΣ both send block t to block t + a, so their commutator does too, with zero leak.
- Its size: (ΣΔ − ΔΣ)f(x) = f(T(x) + 1) − f(T(x + 1)). Average ‖C w_S‖² over the S in block t, using Σ_S w_S(u)w_S(v) = 2ᵗ·[u ≡ v mod 2ᵗ]·(−1)^(bit t of u − v). That gives

  **‖[Σ, Δ₊₁]‖² per unit vector of block t = 2 − 2·P(v₂(D) > t) + 2·P(v₂(D) = t), with D = (T(x) + 1) − T(x + 1).**

| machine | law of v₂(D) | predicted = measured, t = 0, 1, 2, …, 9 |
|---|---|---|
| 3x+1 | even x: D = −(x+1), so v₂ = 0; odd x: v₂(x+1), geometric | 2, 2, 2, … (all 2) |
| 7x+1 | same shape | all 2 |
| 5x+1 | v₂ = 0 or 1, half each | 2, **3**, 2, 2, … |
| 3/2 ceiling | D = −1 on even x; **D = 0 on odd x** | 2, 1, 1, 1, … |
| 5/4 (B₅) | 0 w.p. 1/4, D = 0 w.p. 3/4 | 1, 0.5, 0.5, … |
| 9/8 relay | 0 w.p. 3/8, D = 0 w.p. 5/8 | 1.5, 0.75, 0.75, … |

Every block matches to 3 decimals. Deep down the value is just **2·P(T(x + 1) ≠ T(x) + 1)**:
- the parity charts **never** commute with +1, so they sit at the maximum, 2;
- the rings commute with +1 on most residues: the ceiling ring on half of them, the relay on 5/8, B₅ on 3/4.

This is the spectral form of 347/348's carry story. A ring that shifts by a fixed offset mostly carries +1 straight through. A parity chart turns every +1 into a different jump.

---

## Controls (`raw/cyc20.txt`, `raw/E2.txt`, `raw/CTRL_ghosts.txt`, `raw/CTRL_harness_selftest.txt`)

| control | expected | got |
|---|---|---|
| C1 4/2 | rank collapse | chart image has size 2 at every N ≤ 16; not a bijection; Σ lowers the grade (off-grade mass 22.6) |
| floor wire ⌊x/2⌋ | M = I | π = identity: Fix = 2ᴺ, every block the identity, Tr M⁽ᵗ⁾ = 2ᵗ, det +1 |
| ceiling wire ⌈x/2⌉ | negation | π(x) = −x: Fix = 2, longest cycle 2, every block traceless, det +1 from t = 2 |
| 3/2 ceiling sieve | 50% | exactly 0.5000 nonzero on every block t ≥ 3 |
| 5x+1 vs 3x+1 | — | det identical (+1); trace differs by the mod-4 law |
| C3 ghost erasure | 2ᴺ + g looks like g | 2ᵏ − 1 (a positive integer) is fixed by π_N for every N ≤ k + v₂(3ᵏ − 1): 8, 13, 16, 22, 24, 29 for k = 4 … 24, exactly as predicted. 7x+1's −1/3 has shadows 85, 1365, 21845, 349525 fixed to depth 13–24. No finite-depth trace can tell a 2-adic fixed point from its positive shadow. |
| harness | pass | SELFTEST PASSED |

## Status ledger

| claim | tag |
|---|---|
| M = H Pᵀ H; Tr = Fix, det = sgn | PROVED |
| Split/double lifting rule for each block's spectrum, trace and det | PROVED; checked exactly, 0 mismatches |
| sgn(π_{t+1}) = (−1)^wt(g_t); det M⁽ᵗ⁾ = +1 for all t ≥ 3, all odd m | PROVED |
| Fix(π_∞) = {0} and traceless blocks for m ≡ 1 mod 4 | PROVED |
| 3x+1's fixed points include 0 and all −2ᵏ; 7x+1's include −1/3, −2/3 | PROVED (direct) |
| Fix tables to N = 20, cycle counts, longest cycles | COMPUTER-ASSISTED |
| Trace/fixed points do not track convergence | MEASURED (m = 3 … 19) |
| Bit-block law 3/7 (relay), 5/9 (B₅) | PROVED |
| Relay fill-in 0.50 → 0.92, 39.3% at digit 3 | COMPUTER-ASSISTED |
| No XOR symmetry beyond the top bit (and complement on the ceiling) | COMPUTER-ASSISTED at N = 12 |
| Additive mirrors relate entries but cannot zero them | PROVED |
| Σ = MᵀΣ₀M, grade +a exactly; residue-respecting maps grade 0 | PROVED + exact |
| Commutator closed form | PROVED + exact on every block |
| Whether 3x+1's fixed-point tree has uncountably many branches | OPEN (the surviving-node count doubles every ~4 bits) |

## Audit 269 table (Build 382)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | M is a conjugated permutation; the lifting rule; det frozen at +1 (sign = weight parity); the mod-4 fixed-point law; grade calculus (shift +a, residue-respecting maps 0); commutator closed form (all PROVED) |
| **B** (heights and size) | nothing new |
| **C** (statistics) | cycle counts and longest cycles; relay fill-in; commutation fractions 0, 1/2, 5/8, 3/4 (MEASURED / exact) |
| **D** (finite window) | full charts to N = 20 on 8 machines; exact blocks to t = 9/11; m = 1 … 19 sign and fixed-point tables (COMPUTER-ASSISTED) |
| **Closure axis** | C1 lowers the grade; floor wire = identity; ceiling wire = negation; ghosts 2ᵏ − 1 fixed to depth k + v₂(3ᵏ − 1) |
| **Empty cell** | **Still empty.** The sign-sensitive invariants are exact, but det is one frozen bit and the trace answers m mod 4. Neither sees positivity, and C3 shows no finite-depth trace can. |

## Standing benchmarks after 382

| Benchmark | Before | Now |
|---|---|---|
| Sign invariants of M | none (norms only) | **trace = fixed-point tree, det = frozen +1, spectrum = split/double rule** |
| 3x+1 vs 5x+1 | conjugate dynamics (348) | **charts differ by m mod 4: Fix 254 vs 2 at N = 20** |
| Relay sparsity | 39% unexplained | **3/7 bit-block law × fill-in; 39.3% reproduced** |
| Δ₊₁ leakage | "mixes all blocks" (brief) | **zero; grade calculus** |
| [Σ, Δ₊₁] | — | **closed form, 2·P(T(x+1) ≠ T(x)+1) deep down** |
| Wall break | No | **No** |

## What I'd weld next

1. **The 3x+1 fixed-point tree.** It's a closed set of self-encoding 2-adics: 0, −1, the −2ᵏ, and a growing cloud. Find its branching rate exactly (a transfer matrix on (carry, U mod 2) should do it) and whether it contains anything rational beyond −2ᵏ.
2. **Higher traces.** Tr(M⁽ᵗ⁾)^k counts points of period k. The same split/double rule gives a full zeta function for each chart. Compare the 3x+1 and 7x+1 zeta functions, which look alike at k = 1.
3. **Grade calculus as a tool.** Every operator built from Σ and residue-respecting maps has a grade. The drop rule "x_t < x₀" isn't residue-respecting, and measuring *its* grade leakage is the natural next sign-sensitive probe.

## Files

| file | what it does |
|---|---|
| `scripts/cycles382.py` | charts to N = 20, residue check, cycle lifting, Fix / sgn / trace / det tables |
| `scripts/verify382.py` | exact Z blocks: trace, determinant (fraction-free + mod p), spectrum vs the rule |
| `scripts/modfour382.py` | the mod-4 law for m = 1 … 19 |
| `scripts/e2_382.py` | shift / odometer / XOR / commutator matrices, grade tables, closed form |
| `scripts/ctrl382.py` | C3 ghost shadows |
| `raw/` | cyc20.json, cyc20.txt, P0_verify.txt, modfour.txt, E2.txt, CTRL_ghosts.txt, CTRL_harness_selftest.txt |
