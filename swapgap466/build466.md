# Build 466: swapgap466, proving the swap-distance collision gap by size, and the yardstick pushed to L = 38/40

**Read-only deps:** `swapwalk428/`, `divgap379/`, `reposync411/`, `harness294/`. Nothing was imported from them. The necklace count and the DP are re-implemented in `scripts/e2_466.py`.

## The short version

1. **The d = 2 reduction checks out, and one condition gets added (PROVED).** Two words at swap distance 2 either move one 1 by two places, so ΔN = ±3·m^a·2^b, or move two 1s by one place each. In the second case the bigger m-power always pairs with the smaller 2-power, because 1s keep their order. Factoring out the common m^a·2^b, which D can't see, leaves

   **d = 2 collision ⟹ |D| divides 3, or |D| divides m^α ± 2^β, with 1 ≤ α ≤ U − 1 and 1 ≤ β ≤ L − 2.**

   Only the m^α ± 2^β form shows up. The mixed form m^α·2^β ± 1 can't occur, because of the anti-ordering.
2. **That test is O(U·L) per slice, and it closes d = 2 everywhere that matters (PROVED, exact arithmetic).** Across **every** floor/ceil slice of 3x+1 (L ≤ 65) and 5x+1 (L ≤ 63) with L ≥ 9, the algebra has **no candidate at all**. That is 120 slices, so **d₀ ≥ 3** holds on all of them by pure divisibility, with no words enumerated.
3. **An exact short-sum sieve gives the true gap, not just a bound (COMPUTER-ASSISTED).** `scripts/sieve466.c` enumerates every *realizable* pair structure at swap distance d. It tests D | ΔN exactly, and since realizable means real words exist, a hit is a real colliding pair. So:
   - The first d with a hit is exactly d₀.
   - No hits up to DMAX proves d₀ > DMAX.
   - It reproduces 428's exhaustive gaps: (8, 5) gives d₀ = 3 and (19, 12) gives d₀ = 5. For (27, 17) and 5x+1's (30, 13) it gives d₀ > 5, consistent with 428's 7 and 9.
   - On 189 small slices of 3x+1, 5x+1 and 7x+1 it agrees with brute force at every d ≤ 5.
   - The sweep runs to L = 65. **Every slice with L ≥ 20 has d₀ > 5 up to L = 40 and d₀ > 4 up to L = 65.**
4. **Realizability is load-bearing.** On (8, 5), |D| = 13 divides 3 − 2⁴, 3² + 2², 3³ + 2⁶ and 3⁴ − 2⁴, so the algebra *alone* would allow d = 2. But no actual pair of words can carry any of those, because the untouched 1s don't fit. Brute force confirms 0 pairs at d = 2. The same thing happens at (4, 3), (2, 1) and 5x+1's (2, 1).
5. **The yardstick out to L = 38/40 (MEASURED + HEURISTIC).**
   - On 3x+1 positive, the large-prime ("model") expectation keeps coming in at about **0.02–0.04 per L**: 0.042, 0.018, 0.023, 0.026, 0.023, 0.023 for L = 35…40.
   - All 15 control ring-sides *combined* add only 0.064 of model expectation over L = 35…38.
   - The cumulative calibrated expectation for 3x+1 positive goes **0.868 (L ≤ 34) → 1.046 (L ≤ 40)**. Seeing 0 cycles would then be a 35% event if independence holds (it was 42%).

## P0: the d = 2 reduction, built by hand

Words are weight-U binary strings of length L, with N(w) = Σ_j m^(U−j)·2^(k_j) for positions k_1 < … < k_U. Swap distance between same-weight words is Σ|k_j − k'_j|, matching the j-th 1 to the j-th 1.

- **Moving one 1 by t places.** It changes N by ±m^a·2^b·(2^t − 1), where b is the lower of its two positions. For t = 2 that's ±3·m^a·2^b.
- **Two moved 1s, i < j.** Their exponents are a_i > a_j, and their lower positions satisfy b_i < b_j. The second holds because the 1s are in order in both words, so min(k_i, k'_i) < min(k_j, k'_j). So for d = 2 with two 1s:

  ΔN = s_i·m^(a_i)·2^(b_i) + s_j·m^(a_j)·2^(b_j) = m^(a_j)·2^(b_i)·(s_i·m^α + s_j·2^β), with α = a_i − a_j ≥ 1 and β = b_j − b_i ≥ 1.
- **D is coprime to 2m** (D is odd, and m ∤ 2^L). So D | ΔN ⟺ D | (m^α ± 2^β). ∎
- **Bounds:** α ≤ U − 1, and β ≤ L − 2, since the second 1 needs a cell above the first one's top.

**The scan** (`scripts/e1_466.py`, `raw/E1_sieve.txt`) tests all ≤ 2·U·L pairs (α, β) per slice. It finds candidates only on slices with L ≤ 8, where |D| ∈ {1, 3, 5, 7, 9, 11, 13, 17}. From L = 9 up to L = 65 on 3x+1, and up to 63 on 5x+1: **none**. So:

> **d₀ ≥ 3 on every floor/ceil slice with 9 ≤ L ≤ 65 (3x+1) and 9 ≤ L ≤ 63 (5x+1). PROVED: exact divisibility, 120 slices.**

**Why the size angle mostly works.** |m^α ± 2^β| < m^(U−1) + 2^(L−2). Compare that with |D| = |2^L − m^U|. On a near-collision slice, |D| is tiny compared with 2^L, so the size alone does *not* rule things out. The divisibility has to fail for arithmetic reasons. It does fail, slice by slice, and we can see why: m^α ± 2^β ≡ 0 mod D would make D a divisor of a number with a very specific shape, and D's own shape (2^L ≈ m^U) forces α ≈ U, β ≈ L for that to happen. Those exponents are just past the allowed range, by exactly the one step that removing a 1 costs. This is a HEURISTIC picture, not a proof for all L. The general-L statement stays OPEN. What's proved is every slice actually checked.

## E1: the exact sieve for d = 3, 4, 5

**What a "structure" is.** Choose r moved 1s with shifts t_i (Σ t_i = d), directions s_i, index gaps g_i and position gaps h_i. It is **realizable** iff all of these hold:
- consecutive moved 1s with g = 1 keep their order in *both* words;
- with g ≥ 2, the g − 1 untouched 1s fit strictly between the earlier one's top cell and the later one's bottom cell;
- the untouched 1s before the first moved one and after the last one fit inside [0, L − 1].

Each realizable structure is a real pair of words. Conversely, every pair at distance d has exactly one structure. So the sieve computes the true collision gap.

The first version required h ≥ t + g even when g = 1. That threw away pairs whose paths overlap, like 1s at (2, 3) → (4, 5). Brute force on (8, 5) caught it immediately: the sieve said 0 pairs at d = 4, where 428 has 28. Fixed, and now it matches brute force on 189 small slices at every d ≤ 5.

**3x+1 gaps** (floor/ceil slices; DMAX = 5 to L = 40, DMAX = 4 to L = 65):

| (L, U) | \|D\| | d₀ |
|---|---|---|
| (7, 4) | 47 | 4 |
| (8, 5) | 13 | **3** |
| (9, 6) | 217 | 3 |
| (10, 6) | 295 | 4 |
| (11, 7) | 139 | 3 |
| (12, 8) | 2,465 | 4 |
| (13, 8) | 1,631 | 5 |
| (14, 9) | 3,299 | 5 |
| (15, 10) | 26,281 | 5 |
| (19, 12) | 7,153 | **5** |
| (12, 7), (15, 9), (16, 10), (17, 11), (18, 11) | 1,909 … 84,997 | > 5 |
| every slice with 20 ≤ L ≤ 40 | | **> 5** |
| every slice with 41 ≤ L ≤ 65 | | **> 4** |

5x+1 looks the same: d₀ = 4 or 5 for L ≤ 14, then > 5 from (13, 6) and (16, 7) on, and > 4 out to L = 63.

**The gap grows with |D|, and the size argument explains why (HEURISTIC).** The number of realizable structures at distance d grows like (U·L)^(r−1) for r moved 1s. A collision needs one of them to hit 0 mod |D|. Roughly, d₀ is where #structures(d)/|D| first reaches about 1. The jumps 3 → 5 → > 5 follow |D| from 10¹ to 10⁴ to 10⁵⁺. Two cases sit a bit off: (19, 12) has d₀ = 5 at |D| = 7,153, while (16, 10) has d₀ > 5 at |D| = 6,487. Which way a slice goes is arithmetic, not size alone.

**Compute:** the biggest DMAX = 4 slice, (65, 41), runs in about 30 s. The whole sweep (135 slices) finished in about 20 min on 4 cores, while sharing them with E2.

## E2: the calibrated yardstick out to L = 38 (3x+1 to L = 40)

`scripts/e2_466.py` uses the same recipe as 428:
- exact DP shares for every prime power ≤ 20,000 dividing |D|, jointly exact when |D| ≤ 20,000;
- non-primitive words removed by direct enumeration;
- the coin rate 1/R only on the large leftover cofactor R.

The DP now uses int64 counts and a permutation update, which is exact because C(40, 20) < 2⁶³. The whole run took 139 s.

**Regression:** the L ≤ 34 band reproduces 428 exactly. 3x+1 P has coin 3.5724 and calibrated 0.8680. 3x+1 N, 5x+1 P and 5x+1 N have coin 2.1055, 3.5955 and 0.7456.

**Model-part expectation (the only non-trivial part) added per L:**

| L | 3x+1 P | 3x+1 N | 5x+1 P | 5x+1 N | 7x+1 P / N |
|---|---|---|---|---|---|
| 35 | 0.0416 | 0.0005 | 0.0048 | 0.0012 | 0.0017 / 0.0008 |
| 36 | 0.0179 | 0.0026 | 0.0013 | 0.0000 | 0.0002 / 0.0025 |
| 37 | 0.0230 | 0.0008 | 0.0026 | 0.0243 | 0.0031 / 0.0004 |
| 38 | 0.0257 | 0.0003 | 0.0033 | 0.0019 | 0.0010 / 0.0007 |
| 39 | 0.0230 | 0.0014 | | | |
| 40 | 0.0225 | 0.0005 | | | |

| Ring-side | Calibrated, L ≤ 34 | Added, L = 35…38 (40) | Of which model part |
|---|---|---|---|
| **3x+1 P** | 0.868 | **0.178** (to L = 40) | 0.154 |
| 3x+1 N | 2.120 | 0.039 (to L = 40) | 0.006 |
| 5x+1 P | 3.437 | 0.050 | 0.012 |
| 5x+1 N | 0.198 | 0.030 | 0.027 |
| All other controls (7x+1…17x+1, both sides) | | 0.056 | 0.021 |

What comes out of it:
- **On 3x+1 positive the model part grows steadily, at about 0.025 per L, and the calibration agrees with the coin to 0.1% there** (model 0.15363 vs coin 0.15354 on the same slices). Out past L = 34 there are no small-|D| corrections left. The expectation is just necklaces/|D| on slices with big prime factors.
- **3x+1 positive is uniquely "rich".** Over L = 35…38 it adds 0.108 of model expectation. The other 15 ring-sides *together* add 0.064. The reason is mechanical. At m = 3 the near-collision slices have U ≈ 0.63·L, where the binomial count of words is close to its peak. For bigger m, U ≈ L/log₂m sits far down the binomial tail, so there are fewer words per residue.
- The cumulative 3x+1 positive calibrated expectation to L = 40 is **1.046**, so P(0) = e^(−1.046) = **0.35** under independence. Still unremarkable (HEURISTIC). The found counts above L = 34 are not scanned here, so nothing is claimed about cycles at L = 35…40.

## Controls

- **Sieve vs brute force:** 189 small slices (3x+1, 5x+1, 7x+1, L ≤ 14), existence at every d ≤ 5, 0 disagreements.
- **428's four slices:** 3, 5, > 5, > 5, consistent with 428's exhaustive 3, 5, 7, 9.
- **Lethal control:** drop realizability and (8, 5) would claim d₀ = 2 from four algebra candidates; brute force has 0 pairs at d = 2.
- **Consistency:** the sieve never finds d = 2 where the algebra forbids it (0 slices).
- **Bug caught by the control:** the first sieve's over-strict gap rule, described in E1.
- **E2 regression:** the L ≤ 34 band equals 428 on all four 3x+1/5x+1 sides.
- `scripts/verify466.py` gives **16/16 PASS** (`raw/verify.txt`). The harness selftest **PASSED** (`raw/harness.txt`).

## Claim ledger

| Claim | Tag |
|---|---|
| Swap distance 2 ⟹ \|D\| \| 3 or \|D\| \| m^α ± 2^β, 1 ≤ α ≤ U − 1, 1 ≤ β ≤ L − 2 (no m^α 2^β ± 1 form) | PROVED |
| d₀ ≥ 3 on all 120 floor/ceil slices with 9 ≤ L ≤ 65 (3x+1) / 63 (5x+1) | PROVED (exact divisibility scan) |
| Exact d₀ (or d₀ > DMAX) on all 135 slices; > 5 for 20 ≤ L ≤ 40, > 4 for L ≤ 65 | COMPUTER-ASSISTED (exact sieve, brute-force-validated) |
| d = 2 collisions exist only on tiny slices (L ≤ 7, \|D\| ≤ 17) | COMPUTER-ASSISTED |
| d₀ ≥ 3 for *all* L | OPEN (heuristic picture only) |
| Gap grows like "#structures(d) ≈ \|D\|" | HEURISTIC |
| 3x+1 P model part ≈ 0.025 per L at L = 35…40; cumulative 1.046; P(0) = 0.35 | MEASURED (exact parts) + HEURISTIC (independence) |
| 3x+1 P carries more model expectation than all 15 controls combined | MEASURED |

## Files

| File | What |
|---|---|
| `scripts/sieve466.c` | exact realizable-structure sieve (128-bit residues, precomputed term table) |
| `scripts/e1_466.py` | d = 2 algebra + the sieve on every slice → `raw/E1_sieve.txt`, `raw/E1_sieve.json`, `raw/E1_sieve_console.txt` |
| `scripts/e2_466.py` | yardstick to L = 38/40 → `raw/E2_yardstick38.txt`, `.json` |
| `scripts/verify466.py` | gate → `raw/verify.txt` |
