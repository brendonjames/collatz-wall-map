# Build 288: Joint base-2/base-3 block entropy, nonlinear potentials on B₃,₂, and the 278–288 scoreboard

**Bottom line.**

1. **The "2^a·3^b sums to exactly 1" catch is wrong. The sum is 1.1–1.6, and the reason is worth keeping (P0.1, MEASURED).** You read "half the string is zeros, half is random, so the entropy is ½". But the block distribution is a *mixture*: half the windows are all-zero, and half are spread uniformly. A mixture has more entropy than the average of its parts, because the coin "which half am I in?" carries its own entropy. That coin is worth about h(½)/(k·log b), so it fades as the block length k grows. At k = 4 the sum is already down to 1.12–1.33. As k → ∞ your α + (1 − α) = 1 picture is the right limit. At any fixed k you pay for the mixing coin.

2. **No integer of 8 to 23 bits beats the whole entropy budget except through one channel: Mersenne numbers (E1, COMPUTER-ASSISTED, exhaustive).** For every N from 8 to 22 (k = 2) and 8 to 21 (k = 3), the X in [2^N, 2^(N+1)) with the smallest H₂ + H₃ is almost always 2^(N+1) − 1. That string is all ones in binary, so H₂ = 0 and the whole sum is the base-3 entropy of a Mersenne number. The exceptions are N = 19, 21 and 22, and their winners are Mersennes with one bit knocked out.
   - **Some sums do drop below log₃2 = 0.6309, at small N.** For example k = 2, N = 11 gives 0.5812 at X = 4095, and k = 3 gives 0.40–0.57 for N ≤ 15.
   - **But that is mostly short-string starvation, not structure (E1.5, PROVED cap).** A string of n trits has only n − k + 1 windows, so its entropy can't exceed ln(n − k + 1)/(k ln 3). At k = 3 the exhaustive minima (0.65–0.72 for N = 16–21) sit right under that cap (0.67–0.75). The k = 2 column is the honest one, and there the cap is 1 from N = 14 on.
   - **Pushed out to 3000 bits, the Mersenne channel climbs to 1 (E1.6, MEASURED).** The minimum of H₃^(k)(2^m − 1) over m in [1500, 3000) is 0.993, 0.992 and 0.986 for k = 2, 3, 4. Nothing gets near 0.6309 past m = 60.

3. **So the entropy route to #406 is real but circular (PROVED reduction, OPEN content).** If every integer X had H₂ + H₃ ≥ 1 − o(1), then 2ⁿ ∈ 𝒞₃ would be impossible for large n, because 2ⁿ has H₂ → 0 and a {0,1} base-3 string has H₃ ≤ log₃2. That implication is airtight. But the exhaustive scan shows exactly where the bound would have to be proved: the cheapest way to make H₂ + H₃ small is to make H₂ = 0, which forces X = 2^m − 1 or 2ⁿ (up to o(1)). Then the bound says *"the base-3 string of 2^m − 1 (or of 2ⁿ) has nearly full entropy"*, which is a far stronger statement than #406 itself. The conjecture doesn't reach around #406. It sits on top of it.

4. **A small clean theorem: the sum is never exactly 0 (E1.4, PROVED).** H_b^(k)(X) = 0 means every k-window is the same word, so the string is constant: X = 2^m − 1 in base 2, or X = c(3^j − 1)/2 in base 3. Both at once means 2^(m+1) = 3^j + 1, impossible past m = 1 since 3^j + 1 ≡ 2 or 4 (mod 8), or 2^m = 3^j, impossible outright. So H₂ + H₃ > 0 for every X ≥ 4. A *uniform* positive floor is OPEN.

5. **Your 4-ray no-go is right and it kills every nonlinear homogeneous potential at once, with one repair (E2, PROVED).** For any continuous, positively 1-homogeneous F, the potential log₂y + F(S₂, v₂(y+5), v₂(y+9)) can't be certified on B₃,₂ by windows of length o(log y). Doubling and collapse pin F(1,0,0) = 0. Recharge forces F(1,1,0) ≤ 0. The L-run drain forces F(1,1,0) ≥ log₂(9/8)/3 ≈ 0.0566. The repair is in the drain: one short window along the L-run proves nothing. What works is **chaining** windows down the drain and stopping at the last chain point still inside it. That's what turns the +0.17 bits per step into a hard positive lower bound on F(1,1,0). Your tropical max shield is real (max(v₅, v₉, S₂) moves by 1 on a recharge), but it collapses to S₂ + O(1) by Build 285's tank inequality, which dies to doubling. 2000 of 2000 random tropical F are killed by the exact witnesses.

**Standing wall:** unchanged.
- Loop floor 10,781,274 ups;
- #406 count ≤ 2N^(log₃2), weight floor ≥ 12;
- A_Q ≥ 11 on counterexamples, A_Q(W₃(2ⁿ)) ≥ 8 for n ≥ 23;
- μ*_m exact, real tube empty on ξ ∈ [6, 512];
- Φ(w)/w → ∞ PROVED (Build 287).

New: **the 4-ray no-go (every continuous 1-homogeneous F)**, which replaces Build 285's linear-only no-go. **No wall break.**

Folder: `rigidity288/`.
- Script: `scripts/rigidity288.py`, run as `python3 -I scripts/rigidity288.py <P0|E1|E1b|E1c|E2>` from anywhere (absolute paths). Needs numpy. E1's exhaustive scan takes about 15 s up to N = 22.
- Output: `raw/P0.txt`, `raw/E1a.txt` (exhaustive minima), `raw/E1b.txt` (families to 500 bits + hill-climb), `raw/E1c.txt` (zero-sum proof, finite-sample cap, Mersenne channel to 3000 bits, controls), `raw/E2.txt`.
- Scoreboard: `MORNING_BRIEF_278_288.md` (E3).
- Arithmetic: all integers exact, including every B₃,₂ state (S₂, v₂(y+5), v₂(y+9)) at N = 400–1000 bits. Entropies are floats from exact digit counts, tagged MEASURED.

Status tags as in Volume 4: **PROVED**, **COMPUTER-ASSISTED**, **MEASURED**, **CONDITIONAL**, **HEURISTIC**, **OPEN**.

**Conventions.** H_b^(k)(X) is the empirical entropy of the sliding k-digit windows inside the base-b string of X (no padding), divided by k·ln b, so it lives in [0, 1]. On B₃,₂ the state of y is (S₂(y), v₂(y+5), v₂(y+9)): binary weight and the depths of the two ghost tanks.

---

## P0. Premise checks

| # | Brief's claim | Verdict |
|---|---|---|
| P0.1 | X = 2^a·3^b with half its bits in each factor has H₂ ≈ ½, H₃ ≈ ½, sum ≈ 1 | **The sum is 1.1–1.6, not 1** (MEASURED, N ≈ 60, 200, 500; α = ¼, ½, ¾; k = 2, 3, 4). The mixture of an all-zero half and a random half has entropy above the average: roughly ½ + h(½)/(k log b). The excess shrinks with k (sum 1.12–1.33 at k = 4), so "1" is the k → ∞ limit, not a finite-k value. |
| P0.1 | (1 − α) + α = 1 for every α | **Right as k → ∞, by the same reasoning.** At fixed k every α overshoots, and α = ½ overshoots most (1.53–1.63 at k = 2). |
| P0.2 | X ∈ 𝒞₃ ⟹ H₃^(k)(X) ≤ log₃2 = 0.6309 | **PROVED:** k-blocks over a 2-letter alphabet give at most 2^k words, so H ≤ k ln 2/(k ln 3). Checked on 2⁸ = 100111₃: H₃^(2) = 0.606. |
| P0.2 | H₂^(k)(2ⁿ) = 0 | **Not exactly.** The string 100…0 has one window that isn't all zeros, so H₂^(k)(2ⁿ) = O(k log n / n) → 0. Measured 0.0404 / 0.0161 / 0.0057 at n = 100 / 300 / 1000 (k = 2). Harmless: it's o(1). |
| P0.2 | "H₂ + H₃ ≥ 1 − o(1) for all X would single-handedly imply #406" | **True as an implication (PROVED).** But see E1.3: it is circular. |
| E1 | Base 2 + base 4 collapses to 0 on 2ⁿ | **Confirmed** (E1.7): 0.0758 → 0.0306 → 0.0109 at n = 100, 300, 1000. 4 = 2², so the two strings carry the same information. |
| E2 | max(v₂(y+5), v₂(y+9), S₂(y)) changes by only +1 on a recharge | **Confirmed exactly** at N = 40, 200, 1000 (38 → 39, 198 → 199, 998 → 999). |
| E2 | Tank inequality makes M = S₂ + O(1) | **Confirmed**: max(v₅, v₉) ≤ S₂ + 1 (Build 285, PROVED), so M ∈ {S₂, S₂ + 1}, and M dies to the doubling witness exactly as S₂ does. |
| E2 | M_λ with λ < 1 jumps by (1 − λ)N on a recharge | **Confirmed**: λ = ½ gives +20 / +100 / +500 at N = 40 / 200 / 1000, which breaks any sublinear window. |
| E2 | The 4 rays: (1,1,0) full tank, (1,0,0) high-S₂ zero tank, (½,0,0) → (1,0,0) doubling, (1,0,0) → (0,0,0) collapse | **Right, with one repair.** The full-tank ray (1,1,0) is only constrained from below by a *chain* of windows along the L-run drain, not by one window (E2.3). |

---

## E1. Joint block entropy

### E1.1 Exhaustive minima (COMPUTER-ASSISTED; `raw/E1a.txt`)

Every X in [2^N, 2^(N+1)) was scanned with vectorized digit counts. The table below lists the minimum of H₂^(k) + H₃^(k) and who attains it.

| N | k = 2 min | at X | k = 3 min | at X |
|---|---|---|---|---|
| 8 | 0.7325 | 2⁹ − 1 | 0.4206 | 2⁹ − 1 |
| 9 | 0.8155 | 2¹⁰ − 1 | 0.4883 | 2¹⁰ − 1 |
| 10 | 0.7103 | 2¹¹ − 1 | 0.4883 | 2¹¹ − 1 |
| 11 | **0.5812** | 2¹² − 1 | **0.4034** | 2¹² − 1 |
| 12 | 0.6309 | 2¹³ − 1 | 0.5303 | 2¹³ − 1 |
| 13 | **0.6012** | 2¹⁴ − 1 | 0.5303 | 2¹⁴ − 1 |
| 14 | **0.6230** | 2¹⁵ − 1 | 0.5258 | 2¹⁵ − 1 |
| 15 | 0.7087 | 2¹⁶ − 1 | 0.5732 | 2¹⁶ − 1 |
| 16 | 0.8587 | 2¹⁷ − 1 | 0.6667 | 2¹⁷ − 1 |
| 17 | 0.8619 | 2¹⁸ − 1 | 0.6986 | 2¹⁸ − 1 |
| 18 | 0.7829 | 2¹⁹ − 1 | 0.6986 | 2¹⁹ − 1 |
| 19 | 0.8795 | 526337 = 2¹⁹ + 2¹¹ + 1 | 0.6511 | 2²⁰ − 1 |
| 20 | 0.8578 | 2²¹ − 1 | 0.7189 | 2²¹ − 1 |
| 21 | 0.7630 | 4190207 (2²² − 1 minus one bit) | 0.6663 | 4190207 |
| 22 | 0.8359 | 8380415 (2²³ − 1 minus one bit) | — | — |

Bold marks values below 0.6309. The odd one out is N = 19 at k = 2. Its winner 526337 is *not* Mersenne-like. It's three far-apart bits whose base-3 string is 222201222222, a near-repdigit. That's the mirror channel: low H₃ bought with a little H₂.

**What the table says.** The brief asked whether the minimum over [2^16, 2^21) at k = 3 sits near 0.9–1.0. **It doesn't: it sits at 0.65–0.72.** But that number is mostly the window count talking (E1.5).

### E1.2 Families to 500 bits (MEASURED; `raw/E1b.txt`)

| Family | bits | k = 2 | k = 3 | k = 4 |
|---|---|---|---|---|
| 2ⁿ (n = 500) | 501 | 1.007 | 0.997 | 0.982 |
| 3^m (m = 315) | 500 | 1.008 | 1.003 | 1.000 |
| 2ⁿ − 1 (n = 500) | 500 | 0.997 | 0.990 | 0.977 |
| (3^m − 1)/2 (m = 315) | 499 | 0.998 | 0.996 | 0.995 |
| 2⁵⁰⁰ + 2²⁵⁰ | 501 | 1.025 | 1.017 | 1.003 |
| 3³¹⁵ + 3¹⁵⁰ | 500 | 1.020 | 1.014 | 1.009 |
| (4²⁵⁰ − 1)/3 = 0101…₂ | 499 | 1.497 | 1.323 | 1.227 |
| (9¹⁵⁸ − 1)/8 = 0101…₃ | 498 | 1.315 | 1.210 | 1.157 |
| 2²⁵⁰·3¹⁵⁸ | 501 | 1.533 | 1.432 | 1.329 |
| 2⁴⁰⁰·3⁶³ | 500 | 1.390 | 1.324 | 1.246 |
| 2⁴⁸⁵ − 3³⁰⁶ (convergent difference) | 476 | 1.993 | 1.986 | 1.953 |
| 2⁵⁰⁰ + 3¹⁵⁰ | 501 | 1.748 | 1.707 | 1.666 |

Two things stand out.
- **The "one-sided" families (pure powers, repunits, two-term sums) all sit at 1.00 ± 0.03.** One base has nothing, the other base has everything.
- **Every mix costs more than either pure side.** Periodic strings like 0101… keep entropy 1/k in their own base, which only dies as k grows, and the other base is still full. Convergent differences 2^q − 3^p are full in *both* bases (≈ 2.0): cancelling the top digits leaves two random strings.

A hill-climb over 300-bit X (k = 3) found nothing below 1.63. It mostly wandered among mixed strings, which the table above shows are the wrong place to look. The exhaustive data already pointed at the right channel.

### E1.3 The channel, and why the conjecture is circular (PROVED reduction, OPEN content)

The exhaustive minima are Mersenne numbers. That is not an accident. H₂ + H₃ is a sum of two non-negative terms. If you set one of them to (nearly) zero for free, the other only has to be what it is. The cheapest base-2 zero is 2^m − 1 (exactly zero) or 2ⁿ (o(1)). So

  min over N-bit X of (H₂ + H₃) ≤ min(H₃(2^(N+1) − 1), H₃(2^N) + o(1)).

A proof of "H₂ + H₃ ≥ 1 − o(1) for all X" would in particular prove "H₃^(k)(2ⁿ) ≥ 1 − o(1) for every n": the base-3 string of 2ⁿ has nearly full block entropy. That kills #406 at once, but it is much stronger than #406. #406 only asks that 2ⁿ use the digit 2 at least once. The entropy statement asks that every k-word appear at its fair rate. **The entropy wedge doesn't get around #406. It gets on top of it.**

Placed honestly: the reduction is PROVED. The conjecture is OPEN, and any proof of it would be a pointwise statement about the aperiodic orbit of 2ⁿ, which is exactly the empty cell.

### E1.4 The sum is never exactly zero (PROVED; checked m < 400, j < 260)

H_b^(k)(X) = 0 iff all k-windows are the same word iff the string is constant, because a k-window that equals its own shift by one forces all its digits to be equal, and the leading digit is nonzero.
- Base 2: X = 2^m − 1.
- Base 3: X = (3^j − 1)/2 or 3^j − 1.
- Both: 2^m − 1 = (3^j − 1)/2 ⟺ 2^(m+1) = 3^j + 1. But 3^j + 1 ≡ 2 or 4 (mod 8), so m + 1 ≤ 2, which gives only X = 1. Or 2^m − 1 = 3^j − 1 ⟺ 2^m = 3^j, impossible for m ≥ 1.

So **H₂^(k)(X) + H₃^(k)(X) > 0 for every X ≥ 4** (with k below both digit lengths). The brute-force search found only (m, j) = (1, 1). A positive *uniform* floor c_k is OPEN, and E1.3 says it would be at least as hard as the full-entropy statement for 2^m − 1.

### E1.5 The finite-sample cap (PROVED; `raw/E1c.txt`)

With n digits there are n − k + 1 windows, so H_b^(k) ≤ min(ln(n − k + 1), k ln b)/(k ln b).

| N | trits | k = 2 cap | k = 3 cap | k = 4 cap |
|---|---|---|---|---|
| 8 | 6 | 0.732 | 0.421 | 0.250 |
| 11 | 8 | 0.886 | 0.544 | 0.366 |
| 14 | 10 | 1.000 | 0.631 | 0.443 |
| 16 | 11 | 1.000 | 0.667 | 0.473 |
| 19 | 13 | 1.000 | 0.728 | 0.524 |
| 21 | 14 | 1.000 | 0.754 | 0.546 |

The k = 3 exhaustive minima for N = 16–21 (0.65–0.72) are at the cap. Those strings would read as low entropy even if they were perfectly random. The k = 2 dips below 0.6309 at N = 11, 13, 14 are below a cap of 0.89–1.0, so they are real, but they're single cases on 8–10 trits. 2¹² − 1 = 12121200₃ happens to repeat the pair 12.

### E1.6 The Mersenne channel at scale (MEASURED; `raw/E1c.txt`)

Minimum of H₃^(k)(2^m − 1) over m in a range:

| k | m ∈ [20, 60) | [60, 200) | [200, 600) | [600, 1500) | [1500, 3000) |
|---|---|---|---|---|---|
| 2 | 0.754 | 0.864 | 0.957 | 0.982 | 0.993 |
| 3 | 0.651 | 0.792 | 0.939 | 0.977 | 0.992 |
| 4 | 0.492 | 0.717 | 0.903 | 0.959 | 0.986 |

The worst Mersenne number in each band climbs steadily toward 1 at every k. This is the same "2ⁿ in base 3 looks like a random ternary string" signal Build 284 saw through recurrence complexity, now seen through block entropy.

### E1.7 Controls (`raw/E1c.txt`)

| Pair | On 2ⁿ, n = 100 / 300 / 1000 (k = 2) | Reading |
|---|---|---|
| base 2 + base 4 | 0.076 / 0.031 / 0.011 → 0 | Collapses, correctly: 4 = 2², and 2ⁿ really is {0,1} in base 4 |
| base 2 + base 3 | 1.029 / 0.998 / 1.003 | Full |
| base 2 + base 5 | 0.932 / 0.988 / 1.000 | Full, while 𝒞₅ would need H₅ ≤ log₅2 = 0.431 |

The statistic separates bases exactly where it should: it sees rational log ratios (2 vs 4) and is blind past that. The 5x+1, negative-cycle and rational-ghost controls don't apply to E1, which is about digit strings of fixed integers, not dynamics.

---

## E2. Nonlinear homogeneous potentials on B₃,₂ (`raw/E2.txt`)

### E2.1 The four witnesses, exact (N = 600, window W = 25)

| Witness | log₂ change | State (S₂, v₂(y+5), v₂(y+9)) before → after |
|---|---|---|
| Doubling gadget | −23.83 | (300, 0, 0) → (597, 0, 0) |
| L′ collapse | −23.83 | (301, 0, 0) → (4, 0, 0) |
| Recharge onto −5 | −25.00 | (598, 0, 0) → (598, 599, 2) |
| Recharge onto −9 | −25.00 | (598, 0, 0) → (598, 2, 599) |
| L-run drain from 2^N − 5 (200 steps) | **+33.985** = 200·log₂(9/8) | (599, 600, 2) → (334, 0, 0) |

### E2.2 Theorem (the 4-ray no-go; PROVED)

*Let F : ℝ³_≥0 → ℝ be continuous and positively 1-homogeneous, and let Φ(y) = log₂y + F(S₂(y), v₂(y+5), v₂(y+9)). There is no window length W(y) = o(log y) such that Φ(R^(W(y)) y) < Φ(y) for every large y on B₃,₂.*

**Proof.** Let N → ∞ with W = o(N). Every state below is N times a ray plus o(N), and F(N·r + o(N)) = N·F(r) + o(N) by homogeneity and continuity (uniform on the compact simplex). log₂ changes over a window are O(W) = o(N).

- **(i) Doubling.** (k, O(1), O(1)) → (2k, O(1), O(1)) with k ≈ N/2. Φ must fall, so k·F(1,0,0) ≤ o(N). Hence **F(1,0,0) ≤ 0**.
- **(ii) L′ collapse.** (k, O(1), O(1)) → (4, O(1), O(1)) with k ≈ N/2. Hence −k·F(1,0,0) ≤ o(N), so **F(1,0,0) ≥ 0**. With (i): **F(1,0,0) = 0**.
- **(iii) Recharge.** (N, 0, 0) → (N, N, 0) + o(N) in one window. Hence F(1,1,0) ≤ F(1,0,0) = 0. The same for −9 gives F(1,0,1) ≤ 0.
- **(iv) Chained drain.** y₀ = 2^N − 5 runs about N/3 L-steps, each multiplying by 9/8 (+0.1699 bits per step), exactly along y_t = 9^t·2^(N−3t) − 5 with v₂(y_t + 5) = N − 3t. Chain the windows y₀ → y₁ → … and stop at the **last chain point y_T still inside the drain**, so T ≥ N/3 − W = N/3 − o(N). Φ fell on every link, so Φ(y_T) < Φ(y₀). The state at y₀ is (N, N, 2) + O(1). The state at y_T is (s_T, o(N), 2) with 0 ≤ s_T ≤ N + 1, so F there is s_T·F(1,0,0) + o(N) = o(N). The inequality reads 0.1699·T − N·F(1,1,0) < o(N), so **F(1,1,0) ≥ log₂(9/8)/3 − o(1) ≈ 0.0566**.

(iii) and (iv) disagree about the single number F(1,1,0). ∎

**The repair.** The brief's version treats the L-run as one short window. A single o(N) window on the drain only moves the state by o(N), so it says nothing about F(1,1,0). The force comes from *chaining*. Each link is a legal window, and their sum walks the state across the whole ray from (1,1,0) to (s,0,0). Stopping at the last link *inside* the drain is what keeps the endpoint's state controlled. The first draft stopped at the overshoot end, where v₂ can recharge, and that was wrong.

**What it covers.** Every max-plus or min-plus combination, every norm, every piecewise-linear cone function, and every M_λ, as long as it is continuous and 1-homogeneous. This replaces Build 285's linear no-go with the full homogeneous class. It does **not** cover non-homogeneous F (for example √S₂ or log terms) or windows of length ≍ log y, which is Build 270's surviving regime.

### E2.3 Random attack (MEASURED)

2000 random tropical F (max, min or max-of-min of three random linear forms) at N = 400, W = 20 were all killed by an exact witness. The first witness to fail was doubling for 1066, collapse for 856, recharge for 51 and the L-run drain for 27. The drain witness rarely fires first because most random F already fail on F(1,0,0) ≠ 0. The proof only needs it for the survivors with F(1,0,0) = 0.

### E2.4 Gauntlet for E2

| Control | Reading |
|---|---|
| **Plain halving** | The no-go must **not** fire, and it doesn't: halving has no recharge and no drain, so F ≡ 0 and Φ = log₂y descends in one step. The theorem uses witnesses halving doesn't have. ✔ |
| **5x+1** | Runaways exist, so no potential should exist, and the no-go is consistent. It never certifies anything, so it can't give a false positive. |
| **3x+1 / B₃** | The same proof shape applies with their own ghost tanks (−1 for 3x+1, with drain factor 3/2 per step), so they get the same verdict. That's expected: the no-go is about the potential class, not the map's fate. |
| **−1, −5, −17** | These are the drains' endpoints. −5 is literally the tank in (iii)/(iv). |
| **76/5, 251/13** | Rational ghosts are not B₃,₂ states, so n/a. Their tanks (v₂(5y − 76) etc.) would just add rays, and more rays only make the no-go easier. |
| **Base 4 / base 5** | n/a for E2. |

---

## Verdict and Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| 2^a·3^b sum 1.1–1.6 (mixing coin) | MEASURED | C (reads statistics) | — | No |
| Exhaustive minima = Mersenne channel, N ≤ 22 | COMPUTER-ASSISTED | C | finite | No |
| Finite-sample cap | PROVED | — (calibration) | — | No |
| H₂ + H₃ > 0 for X ≥ 4 | PROVED | D (fixed description: constant strings) | — | No |
| Entropy ≥ 1 − o(1) ⟹ #406 | PROVED (reduction) | — | — | No |
| Uniform entropy floor / full entropy of 2ⁿ in base 3 | OPEN, **circular**: stronger than #406 | — | aperiodic | **Would be the empty cell** |
| Mersenne channel → 1 to 3000 bits | MEASURED | C | — | No |
| 4-ray no-go (every continuous 1-homogeneous F) | PROVED | A (meta no-go on a potential class) | — | No: it closes a door |
| Random tropical attack | MEASURED | A | — | No |

### Joint entropy table (headline)

| Question | Answer |
|---|---|
| Does min over X of (H₂ + H₃) sit near 1 > log₃2? | **Asymptotically yes on every family tested** (Mersenne channel 0.99 at 3000 bits). **At small N, no**: 0.58 at N = 11 (k = 2) and 0.40–0.72 at k = 3, much of it from short-string starvation. |
| Who attains the minimum? | 2^(N+1) − 1 almost always (H₂ = 0) |
| Does it break below 0.6309 for large N? | Not seen past m = 60 bits (MEASURED) |
| Does it prove #406? | No. The bound it would need is stronger than #406 (circular) |

### Standing benchmarks

| Benchmark | After Build 287 | After Build 288 |
|---|---|---|
| Collatz loop floor | 10,781,274 ups | unchanged |
| #406 count / weight floor | ≤ 2N^(log₃2) / ≥ 12 | unchanged |
| #406 annihilator floors | A_Q ≥ 11, A_Q(W₃(2ⁿ)) ≥ 8 | unchanged |
| Potential no-go on B₃,₂ for o(log y) windows | linear (Build 285) | **every continuous 1-homogeneous F** |
| General {2,3} oracle | Φ(w)/w → ∞ PROVED | unchanged |
| μ*_m, real tube | exact / empty on [6, 512] | unchanged |
| Wall break | No | **No** |

## Corrections recorded

1. P0.1: the 2^a·3^b sum is 1.1–1.6 at k = 2–4, not 1. The mixing coin costs about h(½)/(k log b).
2. H₂(2ⁿ) is O(k log n / n), not exactly 0.
3. The k = 3 exhaustive minima for N = 16–21 are capped by the window count, so don't read them as structure.
4. The 4-ray proof's L-run step must chain windows and stop inside the drain. A single window, or stopping at the overshoot, doesn't work.
5. The hill-climb (best 1.63) was the wrong tool. The exhaustive scan located the channel directly.
