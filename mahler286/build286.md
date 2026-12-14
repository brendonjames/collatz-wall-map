# Build 286: Binge-weight saturation, carry cancellation, and the (9/8)ᵗ fractional-part tube on B₃,₂

**Bottom line.**

1. **Your exact amplification theorem is right (PROVED, and confirmed on explicit seeds).** On B₃,₂, μ*_m = max over 0 ≤ U ≤ 2m of S₂(3^U), where μ*_m is the asymptotic ratio S₂(R^m y₀)/S₂(y₀) as the seed weight goes to infinity. On 3x+1 the range is U ≤ m. The values are:
   - B₃,₂: 2, 4, 6, 6, 9, 13, 14, 15, 15, 17 for m = 1–10, and 72 at m = 40 (1.80 per step).
   - 3x+1: 2, 2, 4, 4, 6, 6, 6, 6, 8, 9 for m = 1–10.

   - **Upper bound.** Every one-bit of y₀ becomes one copy of 3^U, and copies can only merge (subadditivity), so S₂(y_m) ≤ S₂(3^U)·S₂(y₀) + S₂(S_W).
   - **Lower bound.** Spread the seed's bits so far apart that the 3^U copies never touch. Then the weight multiplies exactly. I built these seeds for m = 1–12 and every one matched S₂(R^m r_W) + k·S₂(3^U) exactly.
   - **Consequences.**
     - Build 285's 3.17m slope is exactly 2× too big.
     - **Two weight doublings are possible** (μ*₂ = S₂(27) = 4, via the word L S, not L L).
     - **A third is not** (μ*₃ = S₂(243) = 6 < 8).
     - Weight grows linearly in the number of steps, never exponentially.

2. **Your P0 audit is right, after a formula repair.** The absolute one-step gain is unbounded: 102 → 201 at k = 100, so Build 285's "gain 8–11" column was an artefact of seeds below 2²⁰ and is retired. **One fix to the brief:** the gadget is 8·2^j·(4^k−1)/3 + 3 with j = 3, the form Builds 282 and 285 used. The brief's j = 0 version *collapses* to 3·4^k + 1, which has weight 3.

3. **The half-density identity is true, and it generalises (PROVED).**
   - **Lemma.** S₂((2^M − 1)·A) = M for every 1 ≤ A ≤ 2^M.
   - **Your case.** Q_U = (2^(2·3^(U−1)) − 1)/3^U has weight exactly 3^(U−1), confirmed for U = 1–8.
   - **General form.** Whenever D | 2^M + 1, the binary period of 1/D has density exactly ½.
   - **What it means.** A dense block can't be made denser than 1 by multiplying. That is why the gadget doubles once and then stops: carries cancel inside a dense block. The spaced-bit family wins by never letting carries happen at all.
   - **One correction to the brief's cyclotomic story.** What decides whether copies merge is the spacing compared with bitlength(3^u), not the density class. For example, ×27 on (16^k−1)/15 (spacing 4) gives 2.05k, not 4k, but on (64^k−1)/63 (spacing 6) it gives exactly 4k.

4. **Your (4/9, 5/9) forbidden tube is right (PROVED, with 0 violations in 10,330 exact checks).** Every infinite B₃,₂ relay gives a real ξ > 0 with {(9/8)ᵗ·ξ/8} ∉ (4/9, 5/9) for every t. The two ghosts −5 and −9 are the fixed points u = ±2 of the nearest-integer map u ↦ round(9u/8), which is the ξ = 0 relay.

5. **The big surprise: the real tube is not a fat Cantor set. In [6, 512] it is empty (COMPUTER-ASSISTED, two independent exact codes).** The brief predicted an uncountable set of real survivors. Instead, for every block of ξ from [6, 8] up to [256, 512], exact interval arithmetic (Fractions) shows that **no real number at all** stays in the tube. The blocks go extinct at t = 31, 29, 134, 132, 219, 218, 281, 370, 369, 367, 363 and 1773.
   - The reason is that the tube is **exactly critical**. Each step cuts 1/9 of every period, while the cut pattern refines by the same factor 9/8, so the box-counting dimension is 1 + log(8/9)/log(9/8) = 0.
   - The block [512, 1024] is still alive at t = 4000 (680 intervals), which is the slow side of a critical die-out.
   - **So the real relaxation is already almost as hard to satisfy as the integer problem.** The "2-adic vs real" split the brief expected (integers keep ¼ per step, reals keep 8/9) is real per step, but over many steps the reals die too.

6. **Linear windows (MEASURED).**
   - Exhaustively over 8 ≤ y < 2²⁴, the first drop below y₀ takes at most **19 returns**. The worst ratio is τ/log₂ y = 1.0006 (y = 2039), and **0.85 for y ≥ 2¹⁶**, matching Build 281's 27 returns below 2³².
   - The s_min extremal relay seeds are *not* the slow ones. The m = 40 seed (112 bits) climbs +6.8 bits and is back below itself after 48 returns: ratio 0.43.
   - The slowest structured family is the pure L′-run 2^N − 9, at 0.4–0.7.

**Standing wall** (synced from `complexity284/build284.md` and `logwindow285/build285.md`):
- unchanged: loop floor 10,781,274 ups; #406 count ≤ 2N^(log₃2); **wt₃(2ⁿ) ≥ 12**; counterexample A_Q ≥ 11; A_Q(W₃(2ⁿ)) ≥ 8 for n ≥ 23; s_min(40) = 27; the o(log y) window no-go;
- new: **μ*_m exact**, and **the real tube is empty for ξ ∈ [6, 512]**.

**No wall break.** The amplification theorem is fate-blind, because 5x+1 obeys the same formula with 5^U. The tube extinction is a bounded window. An infinite positive relay is still exactly the empty cell, and it now has a clean name: a **9/8 "Z-number" with nearest rounding**.

Folder: `mahler286/`.
- Scripts in `scripts/`:
  - `mahler286.py` with modes `P0`, `E1`, `E2`, `E2X` and `E3`;
  - `tube286.py A B TMAX`, the two independent tube implementations.
- Output in `raw/`:
  - `P0.txt`, `E1.txt`, `E2.txt`, `E3.txt`;
  - `E2_extinction.txt` and `E2_extinction_big.txt`.
- All arithmetic is exact: Python integers and Fraction. The exhaustive stopping scan uses numpy int64 with an overflow guard (< 2⁵⁸). The ratios τ/log₂ y are floats and are tagged MEASURED.

---

## P0. Premise checks (`raw/P0.txt`)

### P0.1a The "+11" audit

| seed | k | S₂ over 4 steps |
|---|---|---|
| 8·(4^k−1)/3 + 3 (brief, j = 0) | 100 | 102 → **3** → 3 → 5 → 4 |
| 64·(4^k−1)/3 + 3 (Builds 282/285, j = 3) | 100 | 102 → **201** → 201 → 201 → 200 |
| same, j = 3 | 300 | 302 → 601 → 601 → 601 → 600 |

With j = 0, the L step gives (9y+5)/8 = 3·4^k + 1. The shift by 8 is exactly what the denominator eats, so nothing is left to double. With j = 3 it gives 3·8·(4^k−1) + 4, and the gain is exactly k − 1. **So your audit stands: the absolute gain is unbounded, and Build 285's absolute-gain column is retired.** The ratio column (1.9 at m = 1) was the meaningful one, and E1 now gives its exact limit.

### P0.1b Fixed sparse weight, long seeds

Max S₂(y_m) for m = 1–15:

| s₀ | seeds | max S₂(y_m), m = 1..15 |
|---|---|---|
| 2 | all 2^a + 2^b, a < 300 (44,850) | 3, 3, 5, 6, 7, 7, 7, 8, 9, 10, 14, 14, 14, 15, 16 |
| 3 | all 3-bit seeds < 2¹²⁰ (280,840) | 5, 6, 9, 12, 13, 13, 13, 16, 20, 20, 27, 27, 28, 29, 31 |
| 4 | 300,912 random + spaced < 2³⁰⁰ | 8, 15, 20, 21, 20, 27, 41, 33, 44, 48, 44, 48, 53, 63, 68 |
| 5 | 300,912 random + spaced < 2³⁰⁰ | 10, 19, 26, 27, 26, 36, 54, 46, 58, 63, 59, 65, 71, 83, 90 |

The second half of your question has a clean answer: **with room to spread, weight keeps climbing roughly linearly in m.** It does not saturate. The Build 285 "saturation" was the 20-bit box. Every entry sits under the E1 ceiling S₂(3^U)·s₀ + S₂(S_W).

### P0.1c Nested doubling and cyclotomic seeds

- **(4^(2k+1) − 7)/9 is an integer iff k ≡ 2 mod 3 (CHECKED).** Its weight is exactly 2k + 1, half its bitlength. So the seed that would land on a doubled block is *already dense*, and it doesn't even take the intended route (its branches are S S H H, and its weight collapses to 1). Your instinct holds: the preimage of a dense block is dense.
- **Spaced families** (k = 40 blocks; S₂(3^u·y) for u = 0..6):

| family (spacing) | u = 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| (8^k−1)/7 (3) | 40 | 80 | 41 | 82 | 44 | 81 | 44 |
| (16^k−1)/15 (4) | 40 | 80 | 80 | 82 | 81 | 80 | 82 |
| (64^k−1)/63 (6) | 40 | 80 | 80 | **160** | 81 | 162 | 84 |
| (2^(18k)−1)/(2^18−1) (18) | 40 | 80 | 80 | **160** | **120** | **240** | **240** |

With spacing 18 > bitlength(3^6) = 10, the weight multiplies by exactly S₂(3^u): 1, 2, 2, 4, 3, 6, 6. With tight spacing, the copies collide and carries eat the gain. **The density-class story in the brief (1/8 never reaching ½) isn't the mechanism. Spacing versus bitlength(3^u) is.**

### P0.2 The half-density identity (PROVED)

**Lemma.** If 1 ≤ A ≤ 2^M then S₂((2^M − 1)·A) = M.

*Proof.* (2^M − 1)·A = 2^M·(A − 1) + (2^M − A). The second piece is below 2^M and is the bitwise complement of A − 1 inside M bits, so it has M − S₂(A − 1) ones. The first piece is A − 1 shifted clear above it. Total: M. ∎

**Your case.** With M = 3^(U−1), the 3-part of 2^M + 1 is exactly 3^U. So A = (2^M + 1)/3^U is an integer below 2^M, and Q_U = (2^M − 1)·A has weight M, half of its 2M bits. Checked for U = 1–8 (up to 4374-bit blocks).

**General form.** If D | 2^M + 1 (that is, −1 is a power of 2 mod D), then the binary period of 1/D has density exactly ½. Checked on D = 3, 5, 9, 11, 13, 17, 27, 81, 243, all ½. Where −1 isn't a power of 2, the density is free: 1/7 → 1/3, 1/31 → 1/5, 1/127 → 1/7.

**Why weight can't compound.** Once ones sit densely, multiplying makes carries ripple through the block, and the lemma says the result's weight is pinned to the block length. You can go from sparse to dense once. After that the block is at most full, and each further factor of 3 only adds O(1) at the block edges.

---

## E1. The exact amplification constant (`raw/E1.txt`)

### E1.1 Theorem (PROVED)

μ*_m := limsup over S₂(y₀) → ∞ of S₂(R^m y₀)/S₂(y₀) = **max over 0 ≤ U ≤ 2m of S₂(3^U)** on B₃,₂, and the same with U ≤ m on 3x+1.

- **Upper bound.** 2^K·y_m = 3^U·y₀ + S_W (Build 285). Write y₀ as S₂(y₀) powers of 2. Each 3^U·2^e has weight exactly S₂(3^U), so S₂(y_m) ≤ S₂(3^U)·S₂(y₀) + S₂(S_W) ≤ S₂(3^U)·S₂(y₀) + 6.17m. Divide and let S₂(y₀) → ∞.
- **Lower bound.**
  - Any U in 0..2m is the U of an m-letter word over {H, S, L}, since these letters have ΔU = 0, 1, 2.
  - Take r_W running that word, and add k high bits 2^(M_j). They need gaps larger than 2m·log₂3 + 3m + 2, and must start above r_W plus 3m + 4.
  - Each high bit is 0 mod 8 at every step, so the branch sequence is r_W's and the map is affine with the same constants.
  - So y_m = R^m(r_W) + Σ 3^U·2^(M_j − K), with no overlaps, and S₂(y_m) = S₂(R^m r_W) + k·S₂(3^U). ∎
  - One fix to the brief: its gap "> 4m" is a little short for U = 2m. The safe gap above is what I used.

| m | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 12 | 16 | 20 | 24 | 32 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| μ*_m (B₃,₂) | 2 | 4 | 6 | 6 | 9 | 13 | 14 | 15 | 15 | 17 | 22 | 30 | 36 | 45 | 57 | 72 |
| argmax U | 1 | 3 | 5 | 5 | 10 | 11 | 14 | 15 | 15 | 19 | 23 | 27 | 38 | 46 | 63 | 78 |
| μ*_m (3x+1) | 2 | 2 | 4 | 4 | 6 | 6 | 6 | 6 | 8 | 9 | 13 | 15 | 17 | 22 | 30 | 36 |

The argmax U is often *odd*: L S for m = 2, L L S for m = 3. That is the brief's "LS, not LL" point. The ratio μ*_m/m is 1.80 at m = 40 and 1.81 at m = 80. **HEURISTIC:** S₂(3^U) ≈ 0.79U plus fluctuations, and taking the max over U adds a little, so μ*_m ≈ 1.6–1.8m.

### E1.2 Explicit attaining seeds (exact)

For m = 1–12, k = 60 spaced bits, the exact identity S₂(y_m) = S₂(R^m r_W) + 60·S₂(3^U) held every time. For example, m = 2 with word L S gives 242 = 2 + 60·4, a ratio of 3.84 → 4. The convergence in k is slow only because of the fixed r_W overhead.

### E1.3 Your doubling question, answered

| | asymptotic ratio after m steps |
|---|---|
| one doubling (m = 1) | μ*₁ = 2 ✓ |
| two doublings (m = 2) | μ*₂ = 4, **reached** (word L S, spaced bits) |
| three doublings (m = 3) | μ*₃ = 6 < 8, **impossible** |
| m doublings | μ*_m ≈ 1.7m ≪ 2^m |

So sup S₂(R²y)/S₂(y) is not strictly below 4 asymptotically. It *equals* 4, and the extremisers are sparse, not dense. The doubling gadget is the wrong shape for compounding. Spaced bits are the right shape, and even they only grow linearly.

### E1.4 5x+1 control

Same proof: μ*_m(5x+1) = max over U ≤ m of S₂(5^U) = 2, 3, 6, 6, 6, 7, 8, 12, … Confirmed exactly on an m = 6 seed (285 = predicted). 5x+1 diverges and 3x+1 doesn't, yet both obey the same kind of linear weight law. **The amplification constant is fate-blind: Bucket A.**

---

## E2. The (9/8)ᵗ tube (`raw/E2.txt`, `raw/E2_extinction*.txt`)

### E2.1 The frame (CHECKED; all y < 2·10⁵)

In u = y + 7, a long step happens iff u ≡ 2 mod 4. Then u′ = (9u + s)/8, with s = −2 if u ≡ 2 mod 8 (L) and s = +2 if u ≡ 6 mod 8 (L′). Here u′ is the nearest integer to 9u/8, always at distance exactly ¼, so there are never ties. The ghosts are y = −5 ↔ u = 2 and y = −9 ↔ u = −2, both fixed points.

### E2.2 The forbidden-tube theorem (PROVED)

For an infinite relay, put ξ = lim (8/9)ᵗ·u_t, a_t = (9/8)ᵗ·ξ, and d_t = u_t − a_t = −Σ_r (8/9)^(r+1)·s_(t+r)/8. Then:
- |d_t| ≤ 2, and d_t = −s_t/9 + (8/9)·d_(t+1).
- On L (s = −2): d_t ∈ [−14/9, 2], so a_t mod 8 ∈ [0, 32/9].
- On L′ (s = +2): d_t ∈ [−2, 14/9], so a_t mod 8 ∈ [40/9, 8].

**So {a_t/8} ∉ (4/9, 5/9) for every t ≥ 0.** ∎ Your tightening from mod 4 (where the window covers everything) to mod 8 is exactly the right move.

- **Sharpness.** The set of possible d is all of [−2, 2], because 8/9 > ½ makes the sign-sequence sums overlap. So no further cut comes from d alone.
- **Exact check.** Over 300 random finite relays of length 10–60 (10,330 pairs (t, relay), all in Fractions) there were 0 violations. The closest any came to ½ was 0.084, comfortably outside the forbidden half-width 1/18 = 0.056.

### E2.3 Integer survivors vs real survivors

- **Integers.** u₀ ∈ [2¹⁶, 2¹⁷) running t long steps: 16384, 4096, 1024, 256, 64, 16, 5, 0. That is exactly ¼ per step (2 of the 8 residues), extinct at t = 7.
- **Reals, the brief's prediction.** The real tube keeps 8/9 of each period per step, so the brief predicted "an uncountable Cantor set of positive dimension".
- **Reals, measured.** The surviving measure in [64, 128] tracks (8/9)ᵗ (1.0·10⁻⁷ vs 6.9·10⁻⁸ at t = 140). Meanwhile the number of pieces grows only slowly (9 → 151). That is the signature of a **critical** process. The per-step cut is 1/9, and the cut pattern refines by 9/8 per step. So a piece of the current natural size meets about (9/8)·(8/9) = 1 new cut per step, and the box-counting dimension is 1 + log(8/9)/log(9/8) = **0**.
- **Where the brief went wrong.** "Width 4/9 × 9/8 = ½ > 1/9" compares a piece's growth with the cut width, but forgets that the cut *period* shrinks by the same 9/8.

### E2.4 Extinction (COMPUTER-ASSISTED, two independent exact implementations)

`tube286.py` evolves closed intervals with Fraction endpoints in two ways:
- **A** subtracts each open forbidden interval;
- **B** intersects with the allowed closed intervals.

Both keep degenerate points, and they agree on every block:

| ξ block | [6,8] | [8,12] | [12,16] | [16,24] | [24,32] | [32,48] | [48,64] | [64,96] | [96,128] | [128,192] | [192,256] | [256,512] | [512,1024] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| empty after t = | 31 | 29 | 134 | 132 | 219 | 218 | 281 | 370 | 369 | 367 | 363 | **1773** | alive at 4000 (680 pieces) |

**Theorem (COMPUTER-ASSISTED).** No real ξ ∈ [6, 512] satisfies the (4/9, 5/9) tube for all t. Hence no real "relay-like" orbit has its ξ there. For integers this is weaker than what direct computation already gives. As a statement about the *real relaxation* it is new: in this window the real problem has no solutions either.

**HEURISTIC.** A critical branching process dies out with probability 1, but slowly: the lifetime grows with the starting population, which here grows with the block size. So every bounded block plausibly goes extinct, but the extinction time is irregular (363 → 1773 between consecutive dyadic blocks). **If extinction were proved for every block, there would be no infinite positive relay. That is the empty cell, so it stays OPEN.**

### The characterisation, cleanly

An infinite positive relay is a real ξ > 0 together with integers u_t ≡ 2 mod 4 such that u_(t+1) = round(9u_t/8), i.e. a **9/8 Z-number with nearest rounding and a mod-4 colour**.
- The real tube is the archimedean shadow of that condition.
- Integrality of u₀ is the 2-adic half: an infinite word picks exactly one 2-adic integer, and you need it to be a positive rational integer.
- The interesting news from E2.4 is that the archimedean half alone is already nearly lethal. It is critical, not fat.

---

## E3. Linear-window stopping ratios (`raw/E3.txt`)

- **Exhaustive, 8 ≤ y < 2²⁴ (MEASURED, exact integers):**
  - max τ = 19 (y = 5,368,283);
  - max τ/log₂ y = **1.0006** at y = 2039 (τ = 11);
  - for y ≥ 2¹⁶ the max is **0.850**;
  - mean τ = 1.34.
  - The histogram falls by about a factor 4 per extra return, as in the coin model.
  - This is consistent with Build 281's 27 returns below 2³² (0.84 per bit).
- **The s_min extremal seeds (exact, words read from `logwindow285/raw/E1.txt`):** they are cheap in weight, *not* slow in time.

| m | seed bits | S₂ | τ (long) | peak climb | τ/log₂ y |
|---|---|---|---|---|---|
| 10 | 20 | 10 | 12 (10) | +1.70 | 0.61 |
| 20 | 50 | 17 | 29 (23) | +3.57 | 0.59 |
| 30 | 74 | 22 | 36 (30) | +5.10 | 0.49 |
| 40 | 112 | 27 | 48 (40) | +6.80 | **0.43** |

- **Build 285's witness families, N = 12–24:**
  - L-run 2^N − 5: 0.40–0.47;
  - L′-run 2^N − 9: 0.40–0.69;
  - doubling gadget (j = 3): 0.09–0.19;
  - L′ collapse: 0.08–0.17;
  - recharge: 0.04–0.08.
- **So the required linear-window slope is c ≈ 1.0 on all y ≥ 8, and c ≈ 0.85 once y ≥ 2¹⁶ (MEASURED).** The binge seeds don't set it: a 40-step binge climbs only 6.8 bits, which costs about 7 more returns to burn off.

---

## Lethal-control gauntlet

| Control | P0/E1 (weight amplification) | E2 (tube) | E3 (stopping) |
|---|---|---|---|
| **5x+1** | Same law with 5^U, confirmed exactly. Fate-blind | n/a (no ×9/8 relay) | n/a |
| **−1, −5, −17** | Negative = infinite 2-adic weight, vacuous | −5 and −9 are u = ±2, the fixed points (ξ = 0), consistent with the tube. −1 goes to 0 by L′; −17 → −18 leaves the relay | n/a |
| **B₃ / 3x+1** | μ*_m(T) = max over U ≤ m of S₂(3^U), PROVED | The 3x+1 analogue (u = x + 1, u′ = 3u/2) has d ≡ 0, so the tube *is* the integer condition and is killed outright by the 2-adic pin x ≡ −1 mod 2^m | n/a |
| **B₃,₂** | Target | Target | Target |
| **Plain halving** | S₂ invariant, μ* = 1 | No relay | τ = 1 |
| **Base 4, Base 5 (#406)** | Half-density lemma in base 4 is the trivial statement (4^M − 1)·A; not a #406 tool | n/a | n/a |
| **76/5, 251/13** | Periodic 2-adic expansions, infinite weight, vacuous | Not B₃,₂ fixed points | n/a |

## Verdict and Audit 269 placement

1. **The exact m-step weight amplification theorem.** μ*_m = max over U ≤ 2m of S₂(3^U) on B₃,₂ and max over U ≤ m on 3x+1. Together with the half-density lemma S₂((2^M−1)·A) = M (1 ≤ A ≤ 2^M), this says why binary weight never compounds exponentially. It grows at most like the weight of one power of 3, linearly in m.
2. **The (4/9, 5/9) forbidden-tube theorem.** It is PROVED, and the real survivor set is **empty on [6, 512]** (COMPUTER-ASSISTED), not a fat Cantor set. The tube is exactly critical (dimension 0).
3. **Linear-window stopping ratio.** It is ≤ 1.0006 on all y < 2²⁴ and ≤ 0.85 above 2¹⁶. The s_min binge seeds come in at 0.43–0.6.

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Gadget form j = 3 (j = 0 collapses); absolute gain unbounded | PROVED (exact) | A | — | No |
| Half-density lemma S₂((2^M−1)A) = M; S₂(Q_U) = 3^(U−1); D \| 2^M+1 ⇒ density ½ | PROVED | A | — | No |
| μ*_m = max over U ≤ 2m of S₂(3^U) (B₃,₂), U ≤ m (3x+1), 5^U (5x+1) | PROVED + exact seeds | A (fate-blind) | — | No |
| μ*_m ≈ 1.7m | HEURISTIC | — | — | No |
| Sparse-seed climbs keep growing with m (s₀ = 2..5) | MEASURED | C | — | No |
| Midpoint frame = nearest rounding; ghosts = u = ±2 | PROVED | A | — | No |
| (4/9, 5/9) forbidden tube | PROVED | A | — | No |
| Real tube empty for ξ ∈ [6, 512] | COMPUTER-ASSISTED | D | closed, bounded window | No |
| Real tube is critical, so every bounded block dies | HEURISTIC | — | — | No |
| Stopping ratio ≤ 1.0006 (y < 2²⁴), ≤ 0.85 (y ≥ 2¹⁶) | COMPUTER-ASSISTED (range) / MEASURED (ratio) | D / C | closed in range | No |
| Infinite positive relay = 9/8 Z-number with nearest rounding | OPEN | — | aperiodic | **Still the empty cell** |

### Standing benchmarks

| Benchmark | After Build 285 | After Build 286 |
|---|---|---|
| Collatz loop floor | 10,781,274 ups | unchanged |
| #406 count / weight floor | ≤ 2N^(log₃2) / ≥ 12 | unchanged |
| #406 annihilator floors | A_Q ≥ 11 (counterexample), A_Q(W₃(2ⁿ)) ≥ 8 (n ≥ 23) | unchanged |
| s_min(40) | 27 | unchanged |
| Window order | o(log y) impossible | unchanged; measured slope c ≈ 0.85 (y ≥ 2¹⁶) |
| **m-step weight ceiling** | (3.17m + 1)·S₂ + 6.17m | **exact asymptotic constant μ*_m = max over U ≤ 2m of S₂(3^U) (72 at m = 40)** |
| **Real relay tube** | — | **(4/9, 5/9) forbidden; empty on ξ ∈ [6, 512]** |
| Wall break | No | **No** |

## Corrections recorded

1. **The gadget formula.** 8·(4^k−1)/3 + 3 collapses to weight 3. The doubling gadget is 8·2^j·(4^k−1)/3 + 3 with j = 3. Your audit conclusion (unbounded absolute gain) is right with the corrected form.
2. **Build 285's absolute-gain column** ("max gain 8–11") is retired. It was a 20-bit-box artefact.
3. **Build 285's 3.17m slope** is 2× loose. The exact asymptotic constant is max S₂(3^U), about 1.7m.
4. **The density-class mechanism.** What decides whether ×3^u multiplies the weight is spacing versus bitlength(3^u), not the 1/2, 1/4, 1/8 density class. For example, ×27 on (16^k−1)/15 gives 2.05k, not 4k.
5. **The spaced-bit gap.** The brief's "> 4m" is slightly short for U = 2m. The safe gap is > 2m·log₂3 + 3m + 2.
6. **"Uncountable Cantor set of positive dimension" is wrong.** The real tube is critical (dimension 0) and empty on [6, 512].

## On the bench

1. **Prove criticality forces extinction.** If one could show every block [A, 2A] dies in finite time, uniformly enough to cover all A, there would be no infinite relay. That is the empty cell. A concrete intermediate goal: bound the piece count by a martingale argument, and get an extinction time T(A) = O(A^c).
2. **Push the extinction table.** [512, 1024] is alive at t = 4000. A smarter representation (integers scaled by 8·9^t instead of Fractions) would make t ≈ 10⁴–10⁵ feasible and show how T(A) grows.
3. **Couple weight and tube.** A relay with ξ in a surviving real piece must also pay s_min(m) ≈ 0.52m bits of weight, while μ*_m caps the income at about 1.7m per S₂. Writing both conditions on the same ξ could give a joint obstruction that neither gives alone.
