# Build 348: inside the skew chart. Degree laws, carry waves, and the cocycle that can't tell 3 from 5

Folder: `skewcarry348/`.
- `scripts/skewcarry348.py` has five modes: P0, E1a, E1b, E2 and CTRL. It imports Build 347's `skewadic347.py` for the rings and the encode/decode.
- Raw output (`raw/`): `P0.txt`, `E1a.txt`, `E1b.txt`, `E2.txt`, `CTRL.txt`, `CTRL_harness_selftest.txt`.

**Synced from disk:**
- `skewadic347/` (the rings, build and script);
- `walshcoin305/build305.md` (full F₂ degree of the relay coin, and the L ↔ L′ mirror);
- `carrymix312/build312.md` (carry wrap; window potentials dead);
- `collatzcone329/build329.md` (record seeds K = 4…11);
- `collatzjump345/raw/beam_far64.txt` (beam champions K = 4…150);
- `harness294/`.

**Words.**
- The *normal form* of a bit-valued function is its unique expression as a XOR of AND-monomials over F₂. Its degree is the size of the largest monomial.
- A *carry wave* is the string difference T(x + 2ᵏ) XOR T(x).
- The *shift defect* is ω(x, y) = S(x + y) − S(x) − S(y).
- A wave *dies* when the two orbits meet (x_t = y_t), after which the strings agree forever.

---

## The short version

1. **Every skew digit is "own bit plus a function of the bits below" (PROVED), and that function has essentially full degree (COMPUTER-ASSISTED).** By the flip lemma, ε_t = b_t ⊕ g_t(b₀, …, b_{t−1}). Exact normal forms for t = 0…16:
   - **3x+1 and 5x+1:** deg g_t = **t**, the maximum. The all-bits monomial b₀⋯b_{t−1} is present for every t ≥ 2. I checked this top coefficient directly out to t = 24.
   - **Ceiling 3/2 ring:** deg g_t = **t − 1**, exactly one short, at every t ≥ 2. *Proof:* the complement x ↦ −1 − x commutes with ⌈3x/2⌉, and it pairs up the inputs without fixed points, so the top coefficient is always 0. ∎
   - **Monomial counts** sit near 2^(t−1), half of all possible: 32,747 (3/2), 32,761 (3x+1), 32,933 (5x+1) at t = 16.
   - **B₃,₂ relay:** the three bits of ε_t have degrees 3t − 1, 3t, 3t + 1 out of 3t + 3 inputs.
   - **Control, 4/2:** ε_t = 0 for every t ≥ 1, so the degree is 0. The brief guessed ≤ 2.

2. **Full degree is cheap. Even the halving wire has it (PROVED).** The ceiling halving x ↦ ⌈x/2⌉ multiplies by nothing, yet its digits are the bits of −x, so g_t = OR(b₀…b_{t−1}). That has degree t and 2ᵗ − 1 monomials. So "×3 carry chains reach maximal degree" is true, but degree can't be what makes 3x+1 hard: plain negation already maxes it out.

3. **Carry waves: in most rings they never die. In 3x+1 they die about half the time (MEASURED + PROVED).** Add 2ᵏ and watch the strings.
   - **Waves that never die.** In the 3/2, 5/4 and ceiling-9/8 rings the step is one-to-one on the integers, so two different integers can never meet. The wave is **permanent** (PROVED), and it settles at a density of exactly 1 − 1/q: 0.50, 0.75 and 0.875.
   - **3x+1 waves die.** For x < 2¹⁶ they die within 64 digits **51% of the time** at k = 0 and 23% at k = 8. For sparse 100-bit seeds, 18% die within 200 digits. The step is two-to-one exactly on y ≡ 2 mod 3, so orbits can merge.
   - **5x+1 waves almost never die:** 0.7%, 0.1% and 0.05% in the same tests.
   - **The B₃,₂ relay** sits in between. Its offset e(7) = 9 makes 8m + 7 and 8m + 8 collide, so a flip at digit 0 dies 33% of the time. Adding 2ᵏ with k ≥ 1 never dies (PROVED: once |D| ≥ 2 it stays ≥ 2).

4. **Sparse flips don't help you stay inside a target (MEASURED).**
   - **Half tube, depth 20.** Single and double flips stay inside at about the rate a random residue with the same low digits does, and often less: 1-flip 0.045 vs a baseline of 0.127 at k = 12.
   - **B₃,₂ relay.** Every flip that hits a digit with an odd or 2-mod-4 change leaves the set, 0 out of all. Only a change of ±4 (3 ↔ 7) can survive. One structural bonus: a +4 wave rides forever between the two ghosts, −9 + 4 = −5.

5. **The record seeds converge in the skew metric, and the limit is an infinite-weight point of the cone (PROVED for nested chains; MEASURED trend for the champions).**
   - **Distances between consecutive champions.** In the 329/345 census, the distance from x_K to x_{K+1} is (2/3)^v, with v = 39, 39, **2**, 339, 440, 440, 501, 950. The K = 6 → 7 core switch from 27 to 71 is a big jump (v = 2).
   - **The beam champions.** Over K = 5…150, the running minimum of v climbs to 18,445.
   - **Nested chains.** My one-bit-at-a-time greedy chains from 27 and from 71 (40 bits each, lives 3,073 and 2,713) put every new bit at or before the parent's exit. So the chain settles toward a limit, and its limit lies in the cone forever with infinitely many 1-bits. It is a 2-adic integer, **not** a natural number.

6. **The cocycle audit ends in a clean no-go (PROVED).**
   - **ω is a coboundary.** ω = δS, the coboundary of S itself, so it is cohomologically trivial in *every* ring. The relation holds on 5,000 of 5,000 triples, in integers and in string coordinates.
   - **The balance identity is universal.** (2^L − p^U)·x₀ = Σ p^(U−u_{t+1})·2ᵗ·e_t holds for every periodic word in every ring. Checked on all 15 test cycles, including 5x+1's 13 and 17 (2⁷ − 5³ = 3).
   - **The two dynamics are conjugate.** As dynamical systems on ℤ₂, 3x+1 and 5x+1 are *conjugate by an isometry*, h = T₅⁻¹∘T₃. It sends 3x+1's cycle {1, 2} to 5x+1's {−1, −2}, and 5x+1's 13 and 17 come from the 3x+1 rationals 19/101 and 31/101.
   - **So** no invariant built from (ℤ₂, +, S, ω) plus gcd(p, q) = 1 can separate them. The difference lives only in which of those rational points are integers, which is a divisibility fact.

7. **The cycle census agrees (COMPUTER-ASSISTED).** I checked all 8.4 million periodic words of length ≤ 22, solving x₀ = N(w)/(2^L − m^U).
   - **3x+1:** the only positive integer cycle is {1, 2}; the negative ones are −1, −5 and −17.
   - **5x+1:** positive cycles {1, 3, 8, 4, 2}, {13, …} and {17, …}; negative {−1, −2}.
   - Every hit was re-verified by running the map.

---

## P0. Normal forms of the skew digits (`raw/P0.txt`)

### P0.1 The structure (PROVED)

**Lemma (own bit plus lower junk).** For q = 2 and odd p, ε_t(x) = b_t ⊕ g_t(b₀, …, b_{t−1}).
*Proof.*
- ε_t depends only on x mod 2^(t+1). That's the bijection theorem of 347.
- Flipping b_t flips ε_t, by the flip lemma: the shift is pᵗ, or 3^(U_t), which is odd.
- So ε_t ⊕ b_t doesn't depend on b_t. ∎

Checked: for all three binary rings, g_t never depends on b_t (0 of 17 rows). In the 4/2 control it does (rows t ≥ 1). That's the commensurable collapse showing up in bit-level form: there, ε_t is constant.

**Top coefficient = parity of a count.** For any function f on t bits, the coefficient of b₀⋯b_{t−1} in its normal form is the XOR of all 2ᵗ truth-table values. So deg g_t = t ⟺ #{x < 2ᵗ : S^t(x) odd} is odd.

### P0.2 The degree table (COMPUTER-ASSISTED, exact transforms on 2¹⁷-entry tables)

| t | 3/2⁺ deg / #mono | 3x+1 deg / #mono | 5x+1 deg / #mono | ceiling wire | floor wire | 4/2 |
|---|---|---|---|---|---|---|
| 2 | 1 / 3 | 2 / 3 | 2 / 3 | 2 / 4 | 1 / 1 | 0 / 0 |
| 4 | 3 / 9 | 4 / 9 | 4 / 7 | 4 / 16 | 1 / 1 | 0 / 0 |
| 8 | 7 / 135 | 8 / 133 | 8 / 125 | 8 / 256 | 1 / 1 | 0 / 0 |
| 12 | 11 / 2,087 | 12 / 2,071 | 12 / 2,109 | — | 1 / 1 | 0 / 0 |
| 16 | 15 / 32,747 | 16 / 32,761 | 16 / 32,933 | — | 1 / 1 | 0 / 0 |

(Degree and monomial count of ε_t itself. The b_t monomial adds 1 to the count of g_t.)

**The 3/2⁺ law, deg = t − 1 (PROVED).**
- **The complement commutes with the step.** Write c(x) = −1 − x. Then ⌈3c(x)/2⌉ = c(⌈3x/2⌉) for every integer x. For x even, −1 − x is odd and (3(−1−x) + 1)/2 = −1 − 3x/2. For x odd, ⌈(−3 − 3x)/2⌉ = (−3 − 3x + 1)/2 = −1 − (3x + 1)/2.
- **On residues the complement keeps the parity of S^t.** On [0, 2ᵗ) the complement is x ↦ 2ᵗ − 1 − x = c(x) + 2ᵗ. Then S^t(2ᵗ − 1 − x) = S^t(c(x)) + 3ᵗ = −1 − S^t(x) + 3ᵗ, which has the same parity as S^t(x).
- **So the odd count is even.** The map is an involution with no fixed points (2ᵗ − 1 is odd), so it pairs off the x with S^t(x) odd. That count is even, and the top coefficient is 0. ∎

The data says the degree is then exactly t − 1, the next monomial down, at every t ≤ 16.

**The 3x+1 and 5x+1 law, deg = t (COMPUTER-ASSISTED to t = 24).** #{x < 2ᵗ : T^t(x) odd} is odd for every 2 ≤ t ≤ 24 on 3x+1, and every 1 ≤ t ≤ 24 on 5x+1. I don't have a proof. The complement trick fails, because T(−1 − x) isn't −1 − T(x). It would need an involution with exactly one fixed point. That's OPEN, and a nice small target.

**The halving wires (PROVED).**
- **Floor wire** x ↦ ⌊x/2⌋: ε_t = b_t, degree 1.
- **Ceiling wire** x ↦ ⌈x/2⌉ = −⌊−x/2⌋: x_t = −⌊−x/2ᵗ⌋, so ε_t is bit t of −x = (~x) + 1. That bit is b_t ⊕ OR(b₀, …, b_{t−1}), whose normal form is the XOR of all 2ᵗ − 1 nonempty products. The table shows 2ᵗ monomials for ε_t, matching exactly.

So a map with **no multiplication at all** has full degree and *more* monomials than 3x+1. **bit-level degree is a measure of carry length, not of arithmetic difficulty.** This is the same lesson as 305's coin, where the 5/2 control matched the 9/8 relay's full degree.

**The B₃,₂ relay and 5/4 (`raw/P0.txt`, P0.2).**
- **Relay.** The three bits of ε_t have degrees (3t − 1, 3t, 3t + 1) out of 3t + 3 inputs, for t = 1…5 (14, 15, 16 at t = 5).
- **Ceiling 9/8.** One more each: (3t, 3t + 1, 3t + 2).
- **5/4.** (2t, 2t + 1) out of 2t + 2.
- The all-inputs monomial never appears. That is forced: ε_t = (digit_t(x) + G(lower)) mod q, and the top input bit only enters linearly.

---

## E1. Carry waves (`raw/E1a.txt`, `raw/E1b.txt`)

### E1.1 The wave profile: P(digit k + s differs) after adding 2ᵏ

| ring | k | s = 0 | 1 | 2 | 4 | 8 | 16 | 32 | 63 | differing of 64 | wave died |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3/2⁺ | 0 | 1 | .500 | .750 | .438 | .527 | .508 | .499 | .498 | 32.9 | **0 / 65,536** |
| 3/2⁺ | 8 | 1 | .500 | .750 | .438 | .410 | .507 | .505 | .497 | 32.6 | 0 / 65,536 |
| 3x+1 | 0 | 1 | .500 | .750 | .562 | .387 | .320 | .295 | .277 | 21.0 | **33,275 / 65,536** |
| 3x+1 | 8 | 1 | .500 | .500 | .507 | .514 | .489 | .478 | .460 | 31.0 | 15,173 / 65,536 |
| 5x+1 | 0 | 1 | .500 | .750 | .438 | .559 | .512 | .501 | .496 | 32.9 | 452 / 65,536 |
| 5x+1 | 8 | 1 | .500 | .500 | .540 | .506 | .502 | .499 | .499 | 32.6 | 79 / 65,536 |
| 9/8 relay | digit 0 | 1 | .872 | .796 | .721 | .663 | .599 | .583 | .580 | 39.3 | 2,733 / 8,192 |
| 9/8 relay | digit 3 | 1 | 1 | 1 | .682 | .855 | .875 | .871 | .873 | 56.2 | **0 / 8,192** |
| 9/8 ceiling | digit 0 | 1 | 1 | 1 | 1 | .991 | .932 | .880 | .880 | 58.2 | 0 / 8,192 |
| 5/4 | digit 0 | 1 | 1 | 1 | .857 | .801 | .754 | .747 | .746 | 49.5 | 0 / 8,192 |
| 4/2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.0 | — |
| floor wire | 0 | 1 | .500 | .250 | .062 | .004 | 0 | 0 | 0 | 2.0 | 65,536 / 65,536 |

Sparse 100-bit seeds (5 random bits, random k < 100, 200 digits after the flip, 2,000 trials). Mean differing digits / waves that died:
- 3/2⁺: 100.6 / 0
- 3x+1: 92.8 / **353**
- 5x+1: 100.2 / 1
- 9/8 relay: 175.2 / 1
- 5/4: 150.4 / 0

**What the profile says.**
- **Where waves never die, the wave becomes fresh randomness.** The profile flattens at exactly 1 − 1/q (0.50, 0.75, 0.875) within about 10 digits. The two strings become independent coin flips.
- **Where they can die, the wave thins out instead.** The 3x+1 profile at k = 0 drifts down to 0.28, because half the waves die.
- **The plain chart is the opposite.** In the floor wire, which is plain binary, the wave dies like 2^(−s), the ordinary carry.

**Why waves are permanent in the constant-slope rings (PROVED).** Let D_t = y_t − x_t.
- *3/2⁺:* the step ⌈3x/2⌉ is strictly increasing on ℤ, so D_t ≠ 0 forever. If the digits agreed from some point on, D would multiply by 3/2 forever and need to be divisible by every power of 2, which is impossible. So the strings differ infinitely often.
- *5/4 and ceiling 9/8:* the same argument works, because the ceiling maps are strictly increasing.
- *9/8 relay:* D_{t+1} = (9D_t + δe)/8 with |δe| ≤ 9. Once |D| ≥ 2, |D′| ≥ (18 − 9)/8 > 1, so |D′| ≥ 2 forever. A wave can only die if it starts at |D| = 1, which means adding 2⁰: 8m + 7 and 8m + 8 both go to 9m + 9.
- *3x+1:* T(2y) = T((2y − 1)/3) = y whenever y ≡ 2 mod 3, so orbits merge. For 5x+1 the merge needs y ≡ 3 mod 5 *and* the two orbits to land there together. Since 5x+1 orbits mostly run off upward, that's rare.

**So in the skew chart, 3x+1 is the one where sparse perturbations get absorbed.** That's the integer-merging structure behind its convergence, seen as waves dying. 5x+1, which has divergent orbits, barely absorbs anything.

### E1.2 Can sparse flips keep you inside a target? (MEASURED)

**Half tube, depth 20** (5,157 residues; 300 sampled, flips ±2ᵏ, and ±2ᵏ ± 2ʲ with j > k). Baseline = P(a random residue agreeing on the first k digits stays inside):

| lowest flip k | 0 | 4 | 8 | 12 | 16 | 18 |
|---|---|---|---|---|---|---|
| baseline | 0.005 | 0.012 | 0.041 | 0.127 | 0.395 | 0.643 |
| 1 flip | 0.000 | 0.010 | 0.070 | 0.045 | 0.348 | 0.453 |
| 2 flips | 0.003 | 0.007 | 0.046 | 0.081 | 0.287 | 0.453 |

Two flips do no better than one, and both track or undercut random. **No cancellation effect.**

**B₃,₂ relay, depth 7** (all 128 relay residues):
- **A flip whose lowest bit is 3j or 3j + 1 never stays inside: 0 of all.** It changes digit j by an odd number or by 2 mod 4, and 3 ± (odd or 2) ∉ {3, 7}.
- **A flip at bit 3j + 2** (change 4: 3 ↔ 7) can stay inside. At digit 0, 1.6% do, against 0.006% for random. At digit 5, 50% do, against 6%.
- **The mechanism (PROVED).** A +4 on a 7-digit gives D′ = (36 + 5 − 9)/8 = 4, and a −4 on a 3-digit gives D′ = −4. So the ±4 wave regenerates itself for as long as the digits stay constant. The extreme case is −9 + 4 = −5, ghost to ghost forever. That's the 305 mirror (y ↦ −14 − y) seen as a wave.

### E1.3 The record seeds in the skew metric (`raw/E1b.txt`)

**Census champions (329 and 345).** By the flip lemma, the first differing parity digit equals the lowest differing bit, checked for every pair (agree: True).

| K → K + 1 | bits that change | v | d = (2/3)^v | lives |
|---|---|---|---|---|
| 4 → 5 | {39} | 39 | 1.4·10⁻⁷ | 58 → 136 |
| 5 → 6 | {39, 45, 49} | 39 | 1.4·10⁻⁷ | 136 → 213 |
| 6 → 7 | core 27 → 71, plus far bits | **2** | 0.44 | 213 → 364 |
| 7 → 8 | {339} | 339 | 2.0·10⁻⁶⁰ | 364 → 551 |
| 8 → 9 | {440} | 440 | 3.3·10⁻⁷⁸ | 551 → 633 |
| 9 → 10 | {440, 530, 592} | 440 | 3.3·10⁻⁷⁸ | 633 → 817 |
| 10 → 11 | {501, 509, 518, 530, 592} | 501 | 6.0·10⁻⁸⁹ | 817 → 1009 |
| 11 → 12 | {950} | 950 | 5.2·10⁻¹⁶⁸ | 1009 → 1241 |

**The 345 beam champions, K = 5…150.**
- The v values bounce around: re-routings drop back to 775, 3,506 and so on.
- But the *running minimum of all later v* climbs: 2 (K ≤ 7), 409, 775 (K = 13–20), 3,148 (K = 30), 5,447 (K = 50), 11,298 (K = 100), **18,445 (K = 150)**.
- In an ultrametric space a sequence settles toward a limit exactly when consecutive distances go to 0. These numbers are consistent with that, but a finite list can't prove it (HEURISTIC).

**Nested chains: the clean version (PROVED + COMPUTER-ASSISTED).**

*Lemma.* Suppose y_{K+1} = y_K + 2^(k_{K+1}), where bit k_{K+1} of y_K is 0, and life(y_{K+1}) > life(y_K), for every K. Then:
1. k_{K+1} ≤ life(y_K). A bit beyond the exit leaves the exit unchanged.
2. (y_K) settles (consecutive terms agree on ever longer prefixes), with d(y_K, y_{K+1}) = (2/3)^(k_{K+1}).
3. The limit z lies in the cone forever.
4. z has infinitely many 1-bits, so z ∉ ℕ.

*Proof.*
- (1) is the flip lemma: digits 0…k−1 are unchanged, and the exit is decided by digits up to life + 1.
- (2): the k's are distinct (each one sets a bit that was 0, and bits are never cleared), so only finitely many of them lie below any bound, and k_K → ∞. In an ultrametric, consecutive distances going to 0 is enough.
- (3): for any t, pick K with k_{K+1} > t. Then z agrees with y_K on the first k_{K+1} > t digits, and t ≤ life(y_K) by (1), so z's length-t prefix is a cone prefix.
- (4): each step adds a new 1-bit. ∎

Greedy runs, adding one bit at a time where it lengthens the life most:
- **From 27:** 40 bits, life **3,073**. The last step added bit 2,989, at distance (2/3)^2989 = 10^(−526).
- **From 71:** 40 bits, life **2,713**.

Every new bit sat at or before its parent's exit, and the final lives were re-verified from scratch. The greedy chains climb at about 75–85 steps per bit, against the beam's 131. The beam pays for the extra length by not being nested, which is exactly the re-routing visible in its v sequence.

**What the limit is.** The limit of a nested chain is a 2-adic integer that stays above itself forever. Infinitely many such points exist (−1 is the trivial one). The champions are walking toward points like that, through finite-weight approximations. The question is whether any finite-weight point is ever reached, and the metric can't see that, because finite weight isn't a closed condition (Wall 3 again).

---

## E2. The cocycle and the 5x+1 test (`raw/E2.txt`)

### E2.1 ω is a coboundary (PROVED)

ω(x, y) = S(x + y) − S(x) − S(y) is the coboundary δS of the 1-cochain S. So for *any* map S at all:

  ω(x, y) + ω(x + y, z) = S(x+y+z) − S(x) − S(y) − S(z) = ω(x, y + z) + ω(y, z).

Checked on 5,000 integer triples and on 300 triples in string coordinates (60 digits, with ⊕ and ⊖ transported). 0 failures in 3/2⁺, 5/4, the 9/8 relay, 3x+1 and 5x+1.

The defect values:
- **Constant-slope rings:** a finite table, {−1, 0} for 3/2⁺ and 5/4, {−2, −1, 0} for the relay.
- **Variable slope m:** 0 (even, even); ((m − 1)/2)·x (x even, y odd); ((m − 1)/2)·y (x odd, y even); −((m − 1)/2)(x + y) − 1 (odd, odd). 0 failures in 20,000 per ring.
- So 3x+1 and 5x+1 have the *same* defect shape, differing by the scalar (m − 1)/2 = 1 vs 2.

### E2.2 The periodic balance identity (PROVED, then checked)

Unrolling q·x_{t+1} = (slope)·x_t + e_t over one period gives

  **(q^L − P)·x₀ = Σ_{t<L} (product of the slopes after step t)·qᵗ·e_t**,

with P the product of all slopes. That is p^U for the variable-slope rings and p^L for constant slope. Proof: induction on L, one line per step.

| ring | x₀ | L | word | q^L − P | both sides |
|---|---|---|---|---|---|
| 3x+1 | −1 | 1 | 1 | −1 | 1 = 1 |
| 3x+1 | −5 | 3 | 110 | −1 | 5 = 5 |
| 3x+1 | −17 | 11 | 11110111000 | −139 | 2363 = 2363 |
| 3x+1 | 19/5 (76/5's minimum) | 5 | 11100 | 5 | 19 = 19 |
| 3x+1 | 76/5 | 5 | 00111 | 5 | 76 = 76 |
| 3x+1 | 251/13 | 8 | 11101100 | 13 | 251 = 251 |
| 3x+1 | 1 | 2 | 10 | 1 | 1 = 1 |
| 3/2⁺ | −9/19 | 3 | 100 | −19 | 9 = 9 |
| 5x+1 | **13** | 7 | 1110000 | **3** | 39 = 39 |
| 5x+1 | **17** | 7 | 1100100 | **3** | 51 = 51 |
| 5x+1 | 1 | 5 | 11000 | 7 | 7 = 7 |
| 9/8 relay | −5, −9 | 1 | 3, 7 | −1 | 5, 9 |
| 5/4 | −3 | 1 | 1 | −1 | 3 = 3 |

**This identity holds for every periodic word in every ring.** It turns each word into one rational, x₀ = N(w)/(q^L − P). Whether that rational is an integer is a divisibility question about two numbers built from the word. It isn't a structural question.

### E2.3 The cycle census, L ≤ 22 (COMPUTER-ASSISTED)

Every word of length 1…22 (8,388,606 per ring): solve x₀ = N(w)/(2^L − m^U), keep the integer solutions with primitive words, and re-run the map on each.

| ring | words with 2^L > m^U | integer solutions | positive cycles | negative cycles |
|---|---|---|---|---|
| 3x+1 | 7,286,512 | 18 (all verified) | **{1, 2} only** | −1, −5 (L = 3), −17 (L = 11) |
| 5x+1 | 2,368,164 | 22 (all verified) | **{1, 3, 8, 4, 2}, {13, 33, 83, 208, 104, 52, 26}, {17, 43, 108, 54, 27, 68, 34}** | {−1, −2} |

3x+1 has *three times as many* words with a positive denominator, about 7.3 million against 2.4 million, and still only the trivial positive cycle. So "a positive denominator exists" is nowhere near enough. Divisibility does all the work.

### E2.4 The conjugacy that ends the audit (PROVED)

Let h = T₅⁻¹ ∘ T₃: ℤ₂ → ℤ₂. That means: read x's 3x+1 parity string, then find the 2-adic integer with that same string under 5x+1.
- **h is an isometry of ℤ₂**, because both charts preserve agreement length.
- **h conjugates the dynamics:** h∘S₃ = S₅∘h (0 failures on 2,000 random x mod 2⁶³).
- **h is not additive:** h(x) + h(y) ≠ h(x + y) on 2,000 of 2,000 pairs.

Where h sends the special points:
- h(1) = **−1** and h(2) = **−2**. 3x+1's positive cycle becomes 5x+1's negative cycle.
- h(−1) = −1/3, the 5x+1 point whose string is all ones.
- h⁻¹(13) = **19/101**, h⁻¹(17) = **31/101** and h⁻¹(1) = **5/23**. 5x+1's positive integer cycles come from positive *non-integer* rationals of 3x+1.

**The skew-cocycle no-go lemma (PROVED).** Let I be any quantity computed from the structure (ℤ₂, S, the ultrametric), from the string coordinates, from the cocycle ω up to coboundaries, and from the balance identity as a formal identity on words. Then I takes the same value on corresponding objects of 3x+1 and 5x+1.

*Proof.*
- The dynamics and metric correspond under h.
- ω is a coboundary in both rings, so its class is 0 in both.
- The balance identity is the same formal identity on words in both.

So if I ruled out positive integer cycles for 3x+1, the same I would rule them out for 5x+1, where 13 and 17 exist. ∎

**What's left is the single thing h doesn't preserve: which points of ℤ₂ are positive integers.** In balance-identity terms, it's whether (2^L − 3^U) divides N(w) with a positive quotient. And 2^L − 3^U can't be small the way 2⁷ − 5³ = 3 is. That's a statement about how well log₂3 can be approximated by fractions U/L, which is arithmetic, not structure. That is the "Bucket B" side of the campaign, and it's where any cycle argument has to go.

---

## Controls (`raw/CTRL.txt`, plus rows in P0, E1 and E2)

| control | what it must show | result |
|---|---|---|
| **C1** 4/2, S(x) = 2x | carry-free; no bit-level growth; wave stops at once | defect 0 on 5,000 of 5,000 pairs (S additive, ω ≡ 0); ε_t = 0 for t ≥ 1 (degree 0); wave = 1 digit |
| **halving wire, floor** | plain binary: degree 1, ordinary carry | ε_t = b_t; defect ∈ {0, 1}; wave profile 2^(−s); every wave dies (65,536 of 65,536) |
| **halving wire, ceiling** | full degree with no multiplication | ε_t = b_t ⊕ OR(lower bits): degree t, 2ᵗ monomials (PROVED); defect ∈ {−1, 0} |
| **5x+1 cycles 13, 17** | same structure as 3x+1, positive cycles exist | balance 39 = 39 and 51 = 51 with 2⁷ − 5³ = 3; full degree t; ω a coboundary; conjugate to 3x+1 by h |
| **ghosts −1, −5, −17** | periodic strings, balance exact | 1^∞, (110)^∞, (11110111000)^∞; balance exact (denominators −1, −1, −139) |
| **rational ghosts 76/5, 251/13, −9/19** | balance with nonzero denominator | 76 = 76, 251 = 251, 9 = 9 |
| **B₅ (5/4)** | constant slope: permanent waves, finite defect, coboundary | waves never die (0 of 8,192), profile → 0.75; defect {−1, 0}; cocycle relation 0 failures |
| `blindspot_harness.py --selftest` | pass | **SELFTEST PASSED** |

## Audit 269 table (Build 348)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | ε_t = b_t ⊕ g_t(lower bits); top coefficient = parity of the odd count; deg = t − 1 on 3/2⁺ by the complement involution; ceiling wire = OR, full degree with no multiplication; permanence of carry waves on one-to-one rings; nested-chain limits lie in the cone with infinite weight; ω = δS; universal balance identity; isometric conjugacy h between 3x+1 and 5x+1; the skew-cocycle no-go lemma (all PROVED) |
| **B** (heights and size) | the no-go hands cycles to B: whether 2^L − 3^U divides N(w), which is controlled by how small 2^L − 3^U can be. Nothing new proved there |
| **C** (statistics) | degree t on 3x+1/5x+1 to t = 24 (COMPUTER-ASSISTED); monomial counts ≈ 2^(t−1); wave density 1 − 1/q; 3x+1 waves die 51% / 23% / 18%, 5x+1 0.7% / 0.1% / 0.05%; flips do no better than random at staying in a target (MEASURED) |
| **D** (finite window) | cycle census to L = 22 on both maps; greedy nested chains to weight 40 (COMPUTER-ASSISTED) |
| **Closure axis** | 4/2 carry-free; floor wire = plain binary; ghosts and rational ghosts on the balance identity |
| **Empty cell** | **Still empty.** The no-go lemma says the skew-chart structure, its cocycle and its normal forms can't see the difference between 3x+1 and 5x+1. The difference is arithmetic. |

## Standing benchmarks after 348

| Benchmark | Before | Now |
|---|---|---|
| F₂ degree of skew digits | 305: relay coin full degree to m = 20 | **every skew digit: deg t (3x+1, 5x+1, to t = 24), t − 1 (3/2⁺, PROVED)**; ceiling wire also full |
| Carry waves | 347: non-local addition | **permanent on one-to-one rings (PROVED); 3x+1 absorbs 18–51%** |
| Record seeds | lives to K = 150 (345) | **skew-metric settling trend: running min v = 18,445 at K = 150; nested chains provably converge to infinite-weight cone points** |
| Cohomological routes | untested | **dead: ω = δS, and 3x+1 ≅ 5x+1 isometrically (PROVED)** |
| Positive cycles, L ≤ 22 | — | **3x+1: only {1, 2}; 5x+1: three** |
| Wall break | No | **No** |

## What I'd weld next

- **The odd-count parity on 3x+1.** #{x < 2ᵗ : T^t(x) odd} is odd for every t from 2 to 24. Find the involution with one fixed point that proves it. It's a self-contained puzzle, and the 3/2⁺ complement proof shows what shape the answer probably takes.
- **Wave death as a measure of convergence.** On 3x+1, the chance that a perturbation is absorbed is the skew-chart shadow of orbits merging. Measure it as a function of the bit k and the starting size, and compare with 5x+1, where it's near 0. If absorption probability → 1 for some family, that's a new kind of statement.
- **Push the no-go into Bucket B on purpose.** The h-conjugacy shows that only *which points are integers* matters. A next build could tabulate, for each periodic word, the 2-adic distance from N(w)/(2^L − 3^U) to the nearest positive integer, and see how close 3x+1 ever comes compared with 5x+1. That puts a number on the only thing left that separates them.
