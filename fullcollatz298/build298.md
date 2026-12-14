# Build 298: The full 3x+1 map loses every arbitrary-F potential at sublinear windows, and base-6 block potentials die window by window (but not yet all at once)

## Bottom line

1. **The arbitrary-F sublinear-window no-go now holds on the full 3x+1 map. PROVED, and walked exactly at N = 100, 300, 600 and 1500.**
   - Take Φ(y) = log₂y + F(S₂(y), v₂(y + c₁), …, v₂(y + c_r)), with F any table at all and c_i any finite set of odd constants. Then Φ cannot drop over every window once the windows satisfy **W(y) ≤ log₂y / 13**.
   - That covers every o(log y) window. The explicit constant is **c₀(3x+1) = 1/12.9**. It's better than your 1/16 guess, for exactly the reason you gave: the Ghost −1 drain climbs 0.585 bits per step, ten times faster than B₃,₂'s 0.0566.
   - Your four ×3 gadgets are all correct:
     - inert 3(4ʳ − 1), (2r → 2r) from r = 2;
     - doubling (4ᵏ − 1)/3, (k → 2k);
     - odd inert 7 → 21, (3 → 3);
     - collapse (2^(2j+1) + 1)/3, (j + 1 → 2).
   - The solver hits all 155,040 targets (a → b) with 20 ≤ a < 400 and 4 ≤ b ≤ 2a − 8.
   - **The CONDITIONAL tag from Build 292 is gone.**

2. **Base-6 block potentials (E2): every window from 1 to 12 is dead, each with an exact integer certificate (COMPUTER-ASSISTED). The all-W statement stays OPEN.** Here's what died, where every certificate was re-verified from scratch:
   - pure 1-cell sums (K1) on the halving wire;
   - pure pair sums (K2) on the halving wire;
   - pair sums plus cell count (K2L) on 3x+1;
   - K2L on B₃,₂;
   - single-cell sums plus cell count (K1L) on 3x+1.

   The controls behave exactly as they must. K2L **survives** on the wire from W = 3 and on B₃ from W = 6. Those are Build 291's thresholds, and here they hold out to W = 12 under a hard adversarial hunt.

3. **Why your five-line spaced-copy argument doesn't close on its own (PROVED).** I'll call it *multiplicative blindness*. The spaced copies, the trailing-zero shifts and the 5-row tricks only ever multiply a block by 2^W, 3^W, 9^W or 6. There's a "potential" that satisfies every one of those moves at once: **v₂(y) − v₃(y)**.
   - It never changes under ×6.
   - It goes up under ×2^W.
   - It goes down under ×3^W and ×9^W.

   It isn't a block sum, but the spaced-copy inequalities can't tell it from one. So the contradiction has to come from seeds where carries and borrows mix blocks, like the ±1 offsets and the floor-halvings. That's exactly what the LP certificates use.

4. **Two pieces of the all-W program are proved anyway:**
   - **(PROVED) Pure cell count dies on 3x+1 at every W.** One seed does it: 6ᴺ − 1 = 55…5₆ runs W odd steps to [9^W − 1][5^(N−W)]₆, and D₆(9^W − 1) ≥ W + 1, so the row grows.
   - **(CONDITIONAL, weakest form I can state) the pure all-W no-go.** It holds on every machine containing the moves 2^W·y → y and 6^W·y → 3^W·y (the wire, 3x+1, B₃, B₃,₂), provided the *convex hulls* of the limiting window-frequency vectors of 2^(mW) and 3^(mW) in base 6 intersect. Build 291 assumed full uniformity, and this needs much less: one shared statistical "middle ground".

**Standing wall: unchanged. No wall break.** Item 1 is a door closed for good, and it is a meta no-go on a tool class (Bucket A).

---

Folder: `fullcollatz298/`.
- **Script:** `scripts/fullcollatz298.py`, run as `python3 -I …/fullcollatz298.py <P0|E1|E2|CTRL>`. E2 needs numpy and scipy (HiGHS); set `WMAX=12`.
- **Raw outputs:** `raw/P0.txt`, `raw/E1.txt`, `raw/E2.txt` (plus `log_E2.txt`), `raw/CTRL.txt`.

---

## P0. Premise checks (`raw/P0.txt`)

| # | Claim | Verdict |
|---|---|---|
| P0.1a | Inert 3(4ʳ − 1) is (2r → 2r) under ×3 for r ≥ 2 | **Correct.** It fails only at r = 1 (9 → 27 is 2 → 4). At r = 2: 45 = 101101₂ → 135 = 10000111₂, weight 4 → 4. Checked r < 400. |
| P0.1b | Doubling (4ᵏ − 1)/3 is (k → 2k) | **Correct**, k < 400. |
| P0.1c | 7 → 21 is (3 → 3) | **Correct.** There are 5,462 odd-weight ×3-inert blocks below 2¹⁶; the smallest of weight 2s+1 is 2^(2s+1) − 1. |
| P0.1d | Collapse (2^(2j+1) + 1)/3 has weight j + 1, and 3× it has weight 2 | **Correct**, j < 400 (3 = 11₂, 11 = 1011₂, 43 = 101011₂, …). |
| P0.1e | The solver hits every (a → b), 20 ≤ a < 400, 4 ≤ b ≤ 2a − 8 | **Correct: 155,040 of 155,040**, each re-checked on the assembled integer. |
| P0.1f | Drain 2ᴺu − 1 → 3ᴺu − 1 in N odd steps, gain 0.58496·N | **Correct** (N < 1500 for u = 1; N < 300 for u = 7). |
| P0.2 | Spaced copies: U^W turns (2^W − 1) + Σ 6^(Cj)·2^W into (3^W − 1) + Σ 6^(Cj)·3^W. D^W turns Σ 6^(Cj)·2^W into Σ 6^(Cj), and Σ 6^(Cj+W) into Σ 6^(Cj)·3^W | **Correct**, W = 1..10 with 1, 2 and 5 copies. |
| P0.3a | 16·(1^L)₆ = 3 1^(L−2) 04₆ | **Correct**, L = 3..59. |
| P0.3b | 81·(1^L)₆ = 24 1^(L−2) 03₆ | **Digits off.** Exactly, 81·(1^L)₆ = **24 1^(L−3) 043₆**; at L = 5 that's 125955 = 2411043₆. The brief's 2411103₆ is 125967. The shape (top 24, a 1-run, a short bottom edge) is right. |
| P0.3c | The 3x+1 drain from 6ᴺ − 1: x_t = 9ᵗ·6^(N−t) − 1 = [9ᵗ − 1][5^(N−t)]₆ | **Correct** (N = 20, every t). |

---

## E1. The arbitrary-F cycle on the full 3x+1 map (`raw/E1.txt`)

The shape is Build 292's two-link cycle. The links end inside long halving runs, where every point is even. Every odd tank v₂(y + c) reads 0 there, so the whole tuple (S₂, tanks) collapses to (S₂, 0, …, 0).

**Link A: the Ghost −1 drain.**
- Pick u odd with v₂(3ᴺu − 1) = K exactly. Then fix the next L_b bits of u, so that A = (3ᴺu − 1)/2ᴷ ends in L_b ones. Adding 2^(K+1)·t to u adds 2·3ᴺ·t to A, which hits any even residue.
- Seed x₀ = 2ᴺu − 1, and start the chain at z₀ = 2x₀, with tuple (S₂(x₀), 0, …).
- The orbit:
  - one halving;
  - **N odd steps**, gaining log₂(3/2) each, to 3ᴺu − 1 = 2ᴷA;
  - then K halvings, every point of the run carrying tuple (S₂(A), 0, …).
- The windows are ≤ K, so some chain point lands in the run.

**Link B: one odd step that swaps weights.**
- ℓ = (2^(K″+1)·c − 1)/3, with c ∈ {1, 5} chosen to make it an integer. One odd step takes ℓ to exactly 2^(K″)·c.
- X = ℓ + 2^s·H′, where H′ is a stack of ×3 gadgets with S₂(H′) = S₂(A) − S₂(ℓ) and S₂(3H′) = S₂(x₀) − S₂(c).
- Start the chain at G = 2X, whose tuple (S₂(A), 0, …) equals link A's landing tuple. Then: one halving, one odd step to 2^(K″)·X″, and K″ halvings, landing on tuple (S₂(x₀), 0, …), which equals z₀'s tuple.

**The contradiction.**
- If every window strictly dropped Φ, the sum around the cycle would be negative. But F telescopes to exactly 0, *whatever F is*, because the endpoints carry identical tuples.
- What's left is Δlog₂(link A) + Δlog₂(link B) ≥ 0.585·N − K − K″ − O(1), which is **positive**. So 0 > positive, a contradiction.

**Walked exactly.** Every tuple below was computed from the integers, with tanks c ∈ {1, 3, 5, 9, 17, 2²⁰ + 1}. The sign of every total was re-checked as an integer inequality, y_A·y_B > z₀·G.

| Window | N = 100 | N = 300 | N = 600 | N = 1500 |
|---|---|---|---|---|
| W = 1 | **+57.1** | **+174.1** | **+349.6** | **+876.0** |
| 2 + (bitlen mod 7) (non-monotone) | **+50.1** | **+168.1** | **+341.6** | **+868.0** |
| ⌈log₂log₂y⌉ | **+43.1** | **+157.1** | **+336.6** | **+855.0** |
| 1 + ⌊log₂y/60⌋ (linear) | **+50.1** | **+152.1** | **+307.6** | **+818.0** |
| ⌈√log₂y⌉ | **+26.1** | **+122.1** | **+311.6** | **+783.0** |

**Bold** is the total Δlog₂ around the cycle with F cancelled: every entry is a contradiction. Unlike B₃,₂ in Build 292, where √log₂y needed N ≈ 3000, the 3x+1 drain is steep enough that every listed window already bites at N = 100.

Here's one cell in full: N = 1500 with W = 1 + ⌊log₂y/60⌋.
- **Link A:** 24 windows over 1504 steps; tuple (2399, 0, …) → (2881, 0, …); Δ = +873.4.
- **Link B:** 1 window of 57 steps; tuple (2881, 0, …) → (2399, 0, …); Δ = −55.4.

**The constant c₀ (E1.2).** At each N I raised K = K″ until the worst-case landing (bottom of each run) stopped giving a positive total, and recorded the largest chain point's bit count B_max.

| N | Largest K that still closes | B_max | c₀ = K/B_max |
|---|---|---|---|
| 300 | 88 | 1167 | 1/13.3 |
| 600 | 175 | 2288 | 1/13.1 |
| 1500 | 439 | 5674 | 1/12.9 |
| 3000 | 877 | 11297 | 1/12.9 |

Any window with W(y) ≤ log₂y/13 for all large y has W ≤ K at every chain point.

> **Theorem (PROVED).** Let F : ℕ^(r+1) → ℝ be any function, c₁, …, c_r any odd integers, and W any window with W(y) ≤ log₂y/13 for all large y. Then Φ(y) = log₂y + F(S₂(y), v₂(y + c₁), …, v₂(y + c_r)) does not satisfy Φ(T^(W(y))·y) < Φ(y) for all large y, where T is the 3x+1 map (x/2 on even x, (3x+1)/2 on odd x).

**Yes-and.** This is the same door Build 292 closed on B₃,₂, now on the real map, at a window 12 times wider. The survivor shape is unchanged: a potential has to read size (bitlength, depth in a halving run, or y mod 2ʲ for growing j) to have any chance. Build 292 showed that, for B₃,₂, the remaining regime is equivalent to uniform post-seam contraction. The same equivalence argument applies verbatim to 3x+1, with the L-drain replaced by the Ghost −1 drain and free-prefix gain log₂(3/2) per bit.

---

## E2. Base-6 block potentials (`raw/E2.txt`)

The potentials are Φ(x) = Σ over cell windows of radius r of w(window), with w(0…0) = 0, optionally plus λ·D₆(x). A family "dies at W" when some nonnegative integer combination of seeds has window-count changes (and cell-count changes, if λ is present) summing to exactly zero. Adding up the strict inequalities then gives 0 < 0.

**The engine.** It's a cutting-plane loop:
1. Solve the margin LP on a seed pool. The pool has about 23,000 to 74,000 seeds: all y in a starting range, M·6ᴸ + c for c ∈ {−17, −9, −5, −1, 0, 1}, digit rows d·(6ᴸ − 1)/5 times powers of 2 and 3, and powers 2ᵃ, 3ᵃ, 6ᵃ.
2. Hunt 20,000 adversarial seeds against the best potential: random 16–128-bit numbers, ghost drains M·6ᴸ − c, and 2-, 3- and 6-heavy products.
3. Add the violators and repeat.

When the margin hits 0, an exact multiplier vector is extracted and **re-verified with integers**. Only y > max(2^W, 1024) is used, so small cycles (3x+1's {1, 2}, and B₃,₂'s 7 → 11 → 17 → 9 → 14 → 7) can't give cheap certificates.

| Machine / family | W = 1 … 12 | Certificate size | Reading |
|---|---|---|---|
| wire, K1 (pure, 1 cell) | **all DEAD** | 6 seeds each | pure digit sums can't certify halving at any W ≤ 12 |
| wire, K2 (pure, pairs) | **all DEAD** | 31 seeds each | same for pair sums |
| wire, K2L | DEAD at W = 1, 2 (W = 2 by 3 seeds: 5839, 5869, 6157); **SURVIVES W = 3..12**, ε* = 1, 1, 1, 2, 2, 3, 3, 3, 4, 4 | — | control: the wire really descends, and cell count plus pairs sees it (291: W = 3) |
| 3x+1, K1L | **all DEAD** | 7 seeds | |
| 3x+1, K2L | **all DEAD** | 32 seeds | extends 291's W ≤ 8 to W ≤ 12 |
| B₃,₂, K2L | **all DEAD** (W = 9..12 needed 1–3 cutting rounds) | 32 seeds | |
| B₃ control, K2L | DEAD at W ≤ 5; **SURVIVES W = 6..12**, ε* = 0.20 … 1.39 after up to 21 hunting rounds | — | control: B₃ contracts, and 291's threshold W = 6 is reproduced |

A side note: without the y > 1024 filter, B₃,₂ at W = 10 and 12 "dies" to the single seed y = 7, because 7 sits on the positive cycle 7 → 11 → 17 → 9 → 14 → 7. That's true but cheap, so I excluded it.

### E2.1 What's proved for all W

**(a) Shift invariance (PROVED).** A pure block sum satisfies Φ(6x) = Φ(x), because trailing zeros only add all-zero windows. Feeding the wire's moves 2^W·y → y and 6^W·y → 3^W·y through this gives the ladder **Φ(3^W·y) < Φ(y) < Φ(2^W·y) for every y.** That ladder is everything the spaced-copy constructions can produce.

**(b) Multiplicative blindness (PROVED).** The function P(y) = v₂(y) − v₃(y) satisfies all of it:
- P(6y) = P(y);
- P(2^W·y) > P(y);
- P(3^W·y) < P(y) and P(9^W·y) < P(y).

I checked this for y < 3000 and W ≤ 8, and it's one line by hand. So no combination of spaced copies, trailing-zero shifts, 5-rows (M·6ᴸ − 1 → 9^W·M·6^(L−W) − 1) or 1-rows (16·1ᴸ = 31^(L−2)04) can produce a contradiction on its own. Every inequality they generate is between multiplicatively related blocks, and P satisfies all of them.

The kill has to come from seeds where the ±1, the floor or the carry *mixes* two blocks. That's exactly what the LP certificates use: their seeds are generic numbers like 5839 and 6157, not clean powers.

**What this means for your five-line argument:**
- **The spaced-copy limit k → ∞ is right.** It does divide out the cell count (λ·D₆ enters once, at the top, while the block terms scale with k). But it only produces non-strict, multiplicatively related inequalities, and P passes them.
- **The pure cell count really is killed in one line**, on every machine with a drain. That's (c).

**(c) Pure cell count on 3x+1 (PROVED, every W).**
- 6ᴺ − 1 = 5…5₆ runs W odd steps to [9^W − 1][5^(N−W)]₆. Since 9^W − 1 ≥ 6^W, D₆ grows by at least 1, so λ > 0 fails.
- 2^W·6ᴺ → 6ᴺ never grows the row, so λ < 0 fails too: the row doesn't strictly shrink at W = 1, 2, and it grows in the wrong direction from W ≥ 3.

So λ·D₆ alone certifies no window. The same seed kills it on B₃,₂ through the −5 drain v·6ᴸ − 5.

**(d) The all-W pure no-go under the hull hypothesis (CONDITIONAL).**
- Chaining (a): Φ(3^(mW)) ≤ Φ(1) − mε and Φ(2^(mW)) ≥ Φ(1) + mε.
- Divide by the cell counts, about 0.613·mW and 0.387·mW. Every limit point f of the window-frequency vectors of 3^(mW) has ⟨w, f⟩ < 0, and every limit point g of those of 2^(mW) has ⟨w, g⟩ > 0.
- **Hypothesis H_W:** the convex hulls of those two limit-point sets intersect.

Under H_W, there is no ε > 0 pure potential at window W, on any machine that contains the two moves. This is strictly weaker than Build 291's "2ᵃ and 3ᵃ have uniform pair statistics": that's one special case where both hulls are the single point *uniform*. The measurement (χ² ≈ 33 and 29 on 35 degrees of freedom) is consistent with both.

**Status of the brief's two promotions in E2:**
- The pure (λ = 0) all-W no-go is **COMPUTER-ASSISTED for W ≤ 12** (exact certificates) and **CONDITIONAL on H_W for all W**. That hypothesis is weaker than 291's.
- K2L on 3x+1 and B₃,₂ is **COMPUTER-ASSISTED for W ≤ 12**. The all-W statement is **OPEN**.
- The pure cell count is **PROVED dead on 3x+1 at every W**.

---

## Lethal controls (`raw/CTRL.txt`)

| Control | Expected | Result |
|---|---|---|
| 3x+1 negative cycles −1, −5, −17 | real cycles (no potential can decrease on them) | lengths 1, 3, 11 |
| Rational loop ghosts 76/5, 251/13 | cycles of 3x+1 over the 2-adic rationals | 5-cycle (76/5 → 38/5 → 19/5 → 31/5 → 49/5) and 8-cycle |
| 5x+1 | has positive cycles, so every potential dies trivially | cycles through 1 (length 5), 13 and 17 (length 7) |
| B₃ | the E1 cycle must **not** close: drain slope 3/4 per odd return; K2L should survive | largest one-return gain over odd y < 2¹⁶ is 0; K2L survives from W = 6 |
| Halving wire | E1 can't close (nothing ever grows); K2L should survive | K2L survives from W = 3 |
| Base 4 | 4y → y is a shift, so pure block sums die at every even W trivially | Δ = 0 exactly for y < 5000 |
| Base 5 | halving isn't a local rule in base 5 | out of scope for the zero-carry board, noted |

Every control behaves the way a correct engine must. The theorem and the certificates fire where something grows or cycles, and stay silent where the machine truly contracts.

---

## Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Full 3x+1 arbitrary-F sublinear-window no-go, c₀ = 1/12.9 | PROVED | A (meta no-go on a tool class) | — | No |
| ×3 weight-shifter basis + solver coverage | PROVED / COMPUTER-ASSISTED | D | finite description | No |
| Block potentials K1, K2 (wire) and K1L, K2L (3x+1, B₃,₂), W ≤ 12 | COMPUTER-ASSISTED (exact certificates) | A | — | No |
| Pure cell count dead on 3x+1, every W | PROVED | A | — | No |
| Multiplicative blindness (v₂ − v₃ passes every spaced-copy move) | PROVED | A (meta: limits a proof technique) | — | No |
| Pure block sums dead at every W | CONDITIONAL (hull hypothesis H_W, weaker than 291's) | C | — | No |
| K2L dead on 3x+1 / B₃,₂ at every W | OPEN | — | — | No |
| Uniform post-seam contraction (what's left for log₂ + ψ at c ≈ 1) | OPEN | — | aperiodic | **Still the empty cell** |

**Standing benchmarks after 298:**
- the arbitrary-F no-go now covers B₃,₂ (c₀ = 1/160) **and the full 3x+1 map (c₀ = 1/12.9)**;
- base-6 block potentials are dead for W ≤ 12 on 3x+1 and B₃,₂, and pure ones on the wire too;
- everything else is unchanged from 297.
