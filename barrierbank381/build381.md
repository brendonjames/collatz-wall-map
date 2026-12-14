# Build 381: the barrier-killer ringdown law on the 3x+1 cone, the half tube to B = 40, and champion families

Folder: `barrierbank381/` (`scripts/`, `raw/`, this file). Synced from `ringdown350/` (build350.md, `ringdown350.py`), the 329 cone write-up, `postseam299/` (B₃,₂ constants), `twoshell344/`, `halftube334/` (decade records) and `harness294/`. Sieve engine reused from 380 (`etastar380/scripts/sieve380.c`, 334's tree plus candidate output).

## The short version

1. **The slope is real and it has a clean closed form, but two of the brief's numbers are off (PROVED on the coin walk).**
   - log₂μ\* is not just "close to" anything: it is **exactly the binary entropy of log₃2**. The cone saddle solves 3^θ = p/(1 − p) with p = log₃2, and then μ\* = p^(−p)(1 − p)^(−(1−p)).
   - So the per-step survival loss is **Λ = 1 − H(log₃2) = 0.0500444728** bits per step, not 0.0500422. That's the same entropy deficit that set 379's cycle-count slope: one number runs both stories.
   - **1/Λ = 19.982227 total steps per input bit, so κ_cone = 18.982227** ringdown steps per input bit (the brief had 18.983135).
   - The two-stage version (bank height on the tape, then ring down blind) collapses onto the same number by concavity of the entropy, and **the optimum banks zero height at linear order: h\* = 0, u\* = v\* = log₃2.** The champion hugs the barrier.

2. **The zero-parameter record curve is genuinely zero-parameter, and it sits on the data (COMPUTER-ASSISTED census + MEASURED fit quality).**
   - I counted the exact number N_T of length-T parity words that stay inside the cone (a DP, not a fitted constant) and used E_B(L) = 2^(B−1)·N_L/2^L for the expected number of B-bit seeds with life ≥ L.
   - Over B = 16 … 38 the measured champion life sits **−12.0 steps below the prediction on average, with sd 35.3**. A sample maximum on this tail should wobble by about ±34 steps, so the curve is right to within its own noise.
   - The brief's 329 anchor is misread: τ_max(2³⁸) = 547 belongs to a **34-bit** seed (12,235,060,455, R = 512, life 546). R_max/B at B = 34 is 15.06, not "509/38 = 13.39".
   - The approach to 18.98 is painfully slow: the exact curve still only implies R/B ≈ 15.1 at B = 60.

3. **Champions are lucky ringdowns, not height bankers (MEASURED, refutes 350's HEURISTIC).** Champions bank 2.7–12 bits on the tape. That buys an expected ringdown of 15–60 steps, and they ring down for 300–500. The tallest seeds (all-ones tapes, 20+ bits banked) top out around R ≈ 300. E[R | H_B] = H_B/0.2075 + 1 holds beautifully for the typical seed, and says nothing about the record.

4. **The half tube to B = 40 (COMPUTER-ASSISTED).** 8,574,362 seeds at B = 40, R_max = 58, mean R → 3.0000 exactly as a (3/4)^r geometric law says. The binary-octave champions **are** 334's decimal decade records: 5,328,275,054 (77), 27,255,143,437 (93), 704,731,028,141 (99).

5. **Records do come in families, and that's most of the undershoot (MEASURED / HEURISTIC).**
   - Cone: the top 50 collapse to about 26–32 families once you let orbits merge within 10–40 steps (θ ≈ 0.52–0.63). That predicts a −13 to −19 step shift of the record. Measured: **−12.0 ± 7.4**. Clustering accounts for all of it.
   - Half tube: families are parent-child pairs (k, ⌈3k/2⌉), and the head fraction is 0.68. That predicts −1.33 steps, against a measured deficit of −2.18 ± 0.75 versus the independent prediction. About 60% is explained, and the rest is about one sd.
   - B5 relay: θ = 0.62 predicts −0.69 of a −1.72 deficit. Less than half; the rest is OPEN (see E2).

## P0. Premises

### P0.1 The closed form for κ_cone (PROVED on the coin walk)

**The single-stage count.** Walk with parity coins: an odd step adds log₂3 − 1 to the height, an even step subtracts 1, and you stay in the cone while 3^(U_t) ≥ 2^t, i.e. U_t ≥ t·p with p = log₃2 = 0.6309297536.

- The number of words of length T that stay in, N_T, grows like μ\*^T times a polynomial. The growth rate comes from the tilt that makes the walk driftless: weight odd steps by (3/2)^θ and even ones by 2^(−θ), pick θ so the tilted mean step is zero, and μ\* = 2^(−θ\*) + (3/2)^(θ\*) is the minimum of that moment curve.
- Driftless means the tilted odd-step probability equals p exactly. Tilted odd probability is (3/2)^θ/μ\*, and the code confirms (3/2)^θ\*/μ\* = 0.6309297559 vs log₃2 = 0.6309297536 (the gap is the root-finder's tolerance).
- Now the identity. With 3^θ = p/(1 − p), the tilted law is the plain p-coin, and the minimum of the moment curve is exactly the number of p-typical words per step: **log₂μ\* = H(p) = −p log₂p − (1−p) log₂(1−p) = 0.9499555272**. (Raw: `raw/P0.txt`.)
- Every B-bit integer is one word, and there are 2^(B−1) of them. Setting 2^B·(μ\*/2)^T ≈ 1 gives T/B → 1/(1 − H(p)).

So:

| constant | brief | exact |
|---|---|---|
| Λ = 1 − log₂μ\* | 0.0500422 | **0.0500444728** = 1 − H(log₃2) |
| 1/Λ (total steps per bit) | 19.983135 | **19.982227** |
| κ_cone = 1/Λ − 1 | 18.983135 | **18.982227** |

The small numeric slip doesn't matter for any measurement here. The identity does matter: Λ is the same entropy deficit 1 − H(log₃2) that set 379's slope for the cycle counts. The cone's survival loss and the cycle scarcity are the same leak, counted twice.

**The exact survival law (COMPUTER-ASSISTED).** I didn't trust a fitted c₀, so `scripts/p0_381.py` counts N_T exactly by DP over (step, U) up to T = 1500 (`raw/NT.json`). The ratio N_T/2^T ÷ ((μ\*/2)^T·T^(−3/2)) is:

| T | 10 | 20 | 50 | 100 | 200 | 400 | 800 | 1500 |
|---|---|---|---|---|---|---|---|---|
| ratio | 2.80 | 4.66 | 6.64 | 7.66 | 8.92 | 9.84 | 10.45 | 10.62 |

The T^(−3/2) power is right, and the constant creeps up to about 11. The creep is the lattice: the barrier tp is irrational, so the walk's distance from it doesn't settle into a fixed pattern, and the polynomial prefactor converges slowly. That's exactly why I swapped the brief's "(B − 1.5 log₂T + C)/0.05" for the exact counts: the brief's C is a fitted number, and N_T has no knobs at all.

### P0.2 The two-stage check: does the champion bank height? (PROVED at exponential order)

Split a champion's life into an active part (B steps, odd fraction u, chosen by the tape) and a blind part (rB steps, odd fraction v, at the mercy of the coins).

- Number of tapes with odd fraction u: about 2^(B·H(u)).
- Chance of a blind run of rB steps with odd fraction v: about 2^(−rB(1 − H(v))).
- To be alive at the end you need (u + rv)·log₂3 ≥ 1 + r, i.e. the average odd fraction ū = (u + rv)/(1 + r) ≥ p. Intermediate barrier hits only cost polynomial factors.
- The record exists while H(u) + r·H(v) ≥ r.

Now the weld. H is concave, so H(u) + rH(v) ≤ (1 + r)·H(ū). Since ū ≥ p > 1/2 and H falls past 1/2, (1 + r)·H(ū) ≤ (1 + r)·H(p). So r ≤ H(p)/(1 − H(p)) = **18.982227**, with equality only at u = v = p. ∎

That's the same saddle as the single-stage count, and it lands the champion at **u\* = p = log₃2, so h\* = u\*·log₂3 − 1 = 0**. The best strategy banks nothing: spend every tape bit riding the barrier at zero drift, then keep riding it on luck. Any height you bank costs entropy on the tape (fewer seeds) and is then burned at the blind drift −0.2075 bits/step, which is a terrible exchange rate compared with just staying on the zero-drift line.

What's left over is sub-linear: the champion should sit O(√B)-ish above the barrier at t = B, not O(B). E1 checks this.

### P0.3 The B₃,₂ cone (PROVED constants; ringdown split HEURISTIC)

- Returns H (prob 1/2, height −1), S (1/4, log₂(3/4)) and L/L′ (1/4, log₂(9/8)). The driftless tilt is at θ\* = 3.90076, and ρ = min E[2^(θ·step)] = 0.5106658211.
- −log₂ρ = 0.9695485924, so **c\* = 1/(−log₂ρ) = 1.0314078199 returns per bit**, exactly 299's number. The brief is right that it's the same object. And −log₂ρ is also exactly the relative entropy of the tilted letter mix against the base mix (0.9695), the B₃,₂ analogue of 1 − H(p).
- Tilted letter mix H/S/L = 0.0656/0.1594/0.7751 with zero drift. Under that tilt one return eats 2.709511 input bits, so the active tape uses 0.369070 returns per bit.
- So the B₃,₂ split is **κ_ring(B₃,₂) = c\* − 0.369 = 0.662338 ringdown returns per input bit**, the analogue of 19.98 − 1 = 18.98. The total-depth slope c\* is PROVED in 299; the split into "tape" and "ring" uses the tilted bits-per-return and is HEURISTIC. I didn't run a B₃,₂ cone census, so the 0.662 isn't measured (OPEN).

### P0.4 Premise corrections

| brief | corrected |
|---|---|
| Λ = 0.0500422, κ = 18.983135 | Λ = 0.0500444728, κ = 18.982227 (Λ = 1 − H(log₃2) exactly) |
| 329's 547 is a 38-bit seed: 509/38 = 13.39 | 547 is the exit of the 34-bit seed 12,235,060,455 (R = 512, R/B = 15.06). The best 38-bit seed has R = 481. |
| zero-parameter curve (B − 1.5 log₂T + C)/0.05 | that has a fitted C. The exact N_T counts give a truly knob-free curve; it predicts E[max life] = 295.1 at B = 24 (measured 286) and 549.4 at B = 38 (measured 519). |
| "does the champion bank h\* > 0?" | no: h\* = 0 at linear order (P0.2) |
| B₃,₂ c\* reconciliation | c\* = 1/(−log₂ρ) confirmed; ringdown part 0.662 returns per bit (HEURISTIC) |

## E1. The cone census (COMPUTER-ASSISTED; `raw/cone3_B38.txt`, `raw/E1_cone_analysis.txt`)

`scripts/cone381.c` walks the transducer tree (tank C, pump 3^U, choose the parity, the input bit is forced). It only expands words that stay in the cone, frontier at depth 16, OpenMP on 4 threads, all u128 exact with a guard at 2^122 (it never fired). B = 5 … 38 took about a minute. A seed is a B-bit integer, R counts further blank-tape steps inside the cone, life = B + R, and the exit is at step life + 1.

**Reproduces 350.** B = 5 … 24 match 350 exactly: seeds 2, 31, 1056, 13680, 46611, 143201; R_max 53, 70, 118, 162, 201, 262; champion at 24 is 13,421,671. Seeds(B) matches N_B/2 to within 0.05% (exactly at B = 30: 6,385,637 both ways).

**New rows.**

| B | seeds | R_max | champion | U_B | banked H_B | life | predicted E[max life] | life − pred |
|---|---|---|---|---|---|---|---|---|
| 25 | 286,581 | 272 | 26,716,671 | 20 | 6.7 | 297 | 312.7 | −15.7 |
| 26 | 518,849 | 349 | 63,728,127 | 24 | 12.0 | 375 | 330.5 | +44.5 |
| 27 | 881,334 | 340 | 95,592,191 | 23 | 9.5 | 367 | 348.3 | +18.7 |
| 28 | 1,762,293 | 366 | 217,740,015 | 21 | 5.3 | 394 | 366.3 | +27.7 |
| 29 | 3,192,950 | 333 | 363,861,375 | 20 | 2.7 | 362 | 384.3 | −22.3 |
| 30 | 6,385,637 | 326 | 656,055,295 | 23 | 6.5 | 356 | 402.4 | −46.4 |
| 31 | 11,820,854 | 401 | 1,827,397,567 | 25 | 8.6 | 432 | 420.5 | +11.5 |
| 32 | 20,673,933 | 414 | 2,788,008,987 | 23 | 4.5 | 446 | 438.8 | +7.2 |
| 33 | 41,347,483 | 406 | 6,273,020,223 | 23 | 3.5 | 439 | 457.1 | −18.1 |
| **34** | 75,958,662 | **512** | **12,235,060,455** | 27 | 8.8 | **546** | 475.4 | +70.6 |
| 35 | 131,922,032 | 510 | 21,751,218,587 | 27 | 7.8 | 545 | 493.8 | +51.2 |
| 36 | 263,841,377 | 426 | 34,980,046,495 | 25 | 3.6 | 462 | 512.3 | −50.3 |
| 37 | 483,689,077 | 497 | 83,987,887,551 | 27 | 5.8 | 534 | 530.9 | +3.1 |
| 38 | 967,378,591 | 481 | 149,311,800,091 | 26 | 3.2 | 519 | 549.4 | −30.4 |

Over B = 16 … 38, life − prediction averages **−12.0 steps, sd 35.3**. The noise is what a sample maximum on a tail losing 0.05 bits per step should give: near T ≈ 500 the tail loses 0.0347 + 1.5/T ≈ 0.038 nats per step, so the max of N draws has a spread of about 1.28/0.038 ≈ 34 steps. So the knob-free curve passes the test, with a small negative bias that E2 explains.

**The joint law (MEASURED).** For typical seeds, the ringdown is just the banked height burned at the blind drift: E[R | H_B] = H_B/0.2075 + about 1.

| B = 38, U_B | H_B | seeds | mean R | H_B/0.2075 | max R |
|---|---|---|---|---|---|
| 24 | 0.04 | 128,981,870 | 2.50 | 0.19 | 362 |
| 26 | 3.21 | 258,483,157 | 16.41 | 15.46 | **481** |
| 29 | 7.96 | 34,824,886 | 39.45 | 38.38 | 462 |
| 33 | 14.30 | 177,313 | 70.02 | 68.93 | 362 |
| 36 | 19.06 | 319 | 93.10 | 91.84 | 283 |

Look at the max-R column: it peaks at a **low** banked height and falls as you climb. The champion's height percentile bounces between 0.30 and 1.00 (often around 0.8). Its banked height is 2.7–12 bits, while the tallest seeds in the census bank up to 22 bits. Average banked height over all seeds is only about 3 bits (2.96 at B = 30, 3.16 at B = 38). So champions bank a few bits, which is the O(√B) slack P0.2 allows, and then they ring down 300–500 steps on pure zero-drift luck. 350's reading that champions win by banking height is refuted (MEASURED).

**The slow climb.** The exact curve gives implied R/B of 13.46 at B = 38, 13.67 at 40, 14.36 at 48 and only 15.09 at B = 60. The T^(−3/2) factor costs 1.5·log₂T bits, and T is in the hundreds, so you lose 12–14 bits of seed budget to it. The 18.98 is honest, but nobody will see it by brute force.

## E1.2 The half tube by octave (COMPUTER-ASSISTED; `raw/half.json`)

`scripts/halfring381.py` drives 380's sieve over each binary octave. A seed is a B-bit cell with T_cell ≥ B + 1, and R = T_cell − B − 1. It reproduces 350's census to B = 26 exactly (seeds 149, 2574, 8726, 13101, 19661, 29414, same champions), and 350's own Python census reproduced again here gives the same seed counts and R_max for B = 15 … 20 (`raw/e1_350.txt`).

| B | seeds | R_max | champion (T_cell) | log_{4/3}(seeds) |
|---|---|---|---|---|
| 27 | 44,130 | 33 | 119,104,516 (61) | 37.2 |
| 29 | 99,204 | 45 | 396,683,704 (75) | 40.0 |
| 32 | 334,844 | 43 | 3,097,089,134 (76) | 44.2 |
| 33 | 501,639 | 43 | 5,328,275,054 (77) | 45.6 |
| 34 | 752,690 | 43 | 14,007,075,598 (78) | 47.0 |
| 35 | 1,129,137 | 57 | 27,255,143,437 (93) | 48.5 |
| 40 | 8,574,362 | 58 | 704,731,028,141 (99) | 55.5 |

- Mean R → 3.0000 (B = 38: 3.0000). That's the mean of a geometric law with P(R ≥ r) = (3/4)^r, so each blind step kills a quarter of the survivors, independently.
- Seeds grow by a factor of about 1.5 per bit, as they should.
- R_max/B wobbles between 1.27 and 1.63.
- **Cross-check against 334 (COMPUTER-ASSISTED).** 5,328,275,054 (77), 27,255,143,437 (93) and 704,731,028,141 (99) are exactly 321/334's decade champions for 10⁹, 10¹⁰ and 10¹¹. 396,683,704 (75) is 321's record too. The octave and decade grids agree where they overlap.

## E2. Champion families (MEASURED; `raw/E2_clusters.txt`, `raw/E2_halfgap.txt`, `raw/E2_heads.txt`, `raw/E2_relays.txt`)

The idea in 350 was that the top seeds aren't independent: a champion drags its relatives up with it, so the real number of independent tries is θ·N with θ < 1, and the record undershoots by ln θ divided by the per-step log-decay of the tail. I built that machine three ways.

**Family rule.** Two seeds are kin at depth D if their forward orbits meet within D steps each (T^i(x) = T^j(y) with i, j ≤ D; this includes y sitting on x's orbit). Families are the connected pieces. `scripts/cluster381.py`.

### E2.1 The cone: shared tails

| depth D | 1 | 5 | 10 | 20 | 40 |
|---|---|---|---|---|---|
| mean families in top 50 (B = 16 … 38) | 42.2 | 37.5 | 31.7 | 26.9 | 26.2 |
| θ = families/50 | 0.843 | 0.749 | 0.634 | 0.538 | 0.523 |
| predicted record shift ln θ/ln(2/μ\*) | −4.9 | −8.3 | −13.1 | −17.9 | −18.7 |

(Using the local tail rate 0.038 nats per step at T ≈ 500 instead of ln(2/μ\*) = 0.0347 shrinks these by about 8%: −12.0 at D = 10, −17.2 at D = 40.)

- Cluster sizes at D = 40, pooled: 310 singles, 148 pairs, 78 triples, 37 fours, 15 fives, 6 sixes, 5 sevens, 2 eights. Largest family at a single B is up to 8.
- The cone map 3x+1 / 2 is two-to-one in places, so orbits merge, and once two seeds merge they share their whole remaining ringdown. The top 50 are mostly a few dozen ringdown tails, each wearing a few different heads.
- The measured record bias was −12.0 steps with standard error 35.3/√23 ≈ 7.4. Clustering predicts −13 to −19. **Clustering accounts for the whole cone bias** (MEASURED, with the D cutoff a judgement call: the shift saturates by D ≈ 20).

### E2.2 The half tube: parent-child pairs

- k ↦ ⌈3k/2⌉ is one-to-one (images are 0 or 2 mod 3), so orbits never merge. Kinship only means "y is x's child". Since a child is 1.5× its parent, only one generation fits in an octave: families are singles and pairs only, at any depth (θ = 0.773 for every D).
- The right θ for the **record** is the head fraction: a seed is a head if its parent isn't a B-bit cell. Cells that are 1 mod 3 have no parent at all, and cells in the bottom half of the octave have their parent below it. If seeds were spread evenly that's 1/2 + 1/2·1/3 = 2/3 of all cells.
- Measured head fraction in the top 50: **0.682** (`raw/E2_heads.txt`), close to 2/3. That predicts a shift of ln(0.682)/ln(4/3) = **−1.33 steps**.
- 23 of 25 champions are heads. The two exceptions (B = 24, 26) have a parent in the octave whose T_cell is lower, because T_cell is a prefix-rule depth and isn't exactly "child = parent − 1". So the pair rule is a near-law, not a law.

Now the gap budget (`raw/E2_halfgap.txt`). For N independent geometric draws with survival 3/4, E[max] ≈ log_{4/3}N + 0.5772/ln(4/3) − 1/2 = log_{4/3}N + 1.51, computed exactly below.

| window | R_max − log_{4/3}N | R_max − E_iid | R_max − E(θN), θ = 0.773 |
|---|---|---|---|
| B = 13 … 26 (350's range) | **−1.16** (sd 3.65) | −2.67 | −1.78 |
| B = 27 … 40 | −0.19 (sd 4.39) | −1.70 | −0.80 |
| B = 13 … 40 | −0.68 (sd 3.99) | −2.18 ± 0.75 | −1.29 |

- **350's −1.14 is reproduced: −1.16 on the same window.**
- But the yardstick in 350 was log_{4/3}N, and the right independent yardstick sits 1.51 above it. Against the right yardstick, the deficit is −2.18 ± 0.75 over B = 13 … 40.
- The head-fraction shift (−1.33) covers about 60% of that. The leftover −0.85 is about one standard error. Octaves are disjoint, so the windows really are independent samples.

### E2.3 The relays

`scripts/relayclust381.py` re-runs 350's relay census to B = 19 and clusters the top 50 by merging ringdown tank orbits within 5 steps.

| relay | survival ρ | θ | predicted shift | gap vs log N | gap vs E_iid |
|---|---|---|---|---|---|
| 9/8 | 1/4 | 0.774 | −0.18 | −0.05 (350: −0.04) | +0.03 |
| B5 (5/4) | 1/2 | 0.622 | −0.69 | −1.39 (350: −0.95) | −1.72 |

- 9/8: nothing to explain, and the clustering shift is tiny because the tail falls so fast.
- B5: the deficit versus the independent yardstick is −1.72, and clustering explains −0.69 of it. Successive B share the same tank tree, so the B rows aren't independent and I won't quote a standard error. Whether the rest is the tail bending away from (1/2)^r at the very top, or clustering deeper than 5 steps, is **OPEN**.

**Verdict on the brief's question.** Yes, θ_ext is the right lever, and it explains the cone's bias completely, the half tube's mostly, and the B5 relay's less than half. 350's "−0.95, −1.14 digits" were measured against log N, which already sits 0.3–1.5 below the independent expectation, so the true deficits are a bit bigger than 350 thought, and clustering is the main thing eating them.

## Controls (`raw/ctrl350.txt`, `raw/e1_350.txt`, `raw/cone5_B20.txt`, `raw/CTRL_harness_selftest.txt`)

| control | expected | got |
|---|---|---|
| C1 4/2 dead tape | machine ignores its tape | 2 distinct outputs over 4095 tapes; no steering |
| C2 full odd 3/2 | R = ∞ | 4999 of 4999 seeds still alive after 500 blank steps |
| C3 ghosts −1, −5, −9, −9/19, and the cone tape 1^∞ | ride forever | all legal for 200–300 steps |
| 5x+1 cone, B = 16 … 20 | H_B + R runs away | **79.5% of seeds at B = 20 hit the 200-step cap** (92,584 capped + 10 overflow vs 23,862 finite). log₂5 > 2, so the cone has positive drift and doesn't close. |
| 5x+1 drop rule from 13, 17, 7, 9, 11 | 13, 17 cycle, 7, 9 diverge | as expected; 11 drops at step 3 |
| 9/8 relay | κ = 1/2, P(R ≥ 1) = 1/4 | P(R ≥ 1) = 0.2501, mean R 0.334 |
| B5 relay | κ = 1, P(R ≥ 1) = 1/2 | P(R ≥ 1) = 0.4993–0.5006, mean R ≈ 1.00 |
| half tube via 350's Python | matches the sieve | seeds and R_max equal for B = 15 … 20 |
| harness selftest | pass | SELFTEST PASSED |
| cone overflow guard | 0 | 0 capped, 0 overflow for 3x+1 at every B ≤ 38 |

## Status ledger

| claim | tag |
|---|---|
| log₂μ\* = H(log₃2) exactly; Λ = 1 − H(log₃2) = 0.0500444728; κ_cone = 18.982227 | PROVED |
| Two-stage optimum r\* = H(p)/(1 − H(p)) with u\* = v\* = p, h\* = 0 | PROVED (exponential order, coin walk) |
| The T^(−3/2) survival law with constant creeping to ≈ 11 | COMPUTER-ASSISTED (exact N_T to T = 1500) |
| The coin walk describes real integers' cone survival | HEURISTIC (seeds(B) = N_B/2 to 0.05% supports it) |
| Cone census B = 5 … 38, champion table | COMPUTER-ASSISTED |
| Knob-free record curve within noise (−12.0 ± 7.4 bias) | MEASURED |
| E[R \| H_B] = H_B/0.2075 + 1 for typical seeds; champions don't bank height | MEASURED |
| B₃,₂ c\* = 1/(−log₂ρ) = 1.0314078199 | PROVED (299) |
| κ_ring(B₃,₂) = 0.662 returns per bit | HEURISTIC; not measured (OPEN) |
| Half tube B = 13 … 40, octave champions = decade records | COMPUTER-ASSISTED |
| Clustering explains the cone bias fully, half tube about 60%, B5 about 40% | MEASURED |
| Residual B5 deficit | OPEN |
| R_max(B)/B → 18.98 for real integers | CONDITIONAL on the coin model |

## Audit 269 table (Build 381)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | log₂μ\* = H(log₃2); the concavity proof that the champion banks zero height; c\* = 1/(−log₂ρ) as a relative entropy (PROVED) |
| **B** (heights and size) | none new. The joint law says banked height only buys H/0.2075 steps; the record isn't made of height. |
| **C** (statistics) | the knob-free record curve; E[R \| H_B]; geometric (3/4)^r half-tube tail; family clustering and θ_ext for cone, half tube, relays (MEASURED) |
| **D** (finite window) | cone census B ≤ 38 (967 M seeds at 38); half tube B ≤ 40 (8.6 M seeds); octave champions = decade records (COMPUTER-ASSISTED) |
| **Closure axis** | 5x+1 cone runs away (80% capped) while 3x+1 closes at every seed: the barrier-killer needs negative blind drift, and log₂3 < 2 is exactly what gives it |
| **Empty cell** | **Still empty.** Every 3x+1 cone seed of ≤ 38 bits exits; the longest ride is 546 steps, and it sits inside the scatter of a knob-free tail law. Nothing banks enough height to escape. |

## Standing benchmarks after 381

| Benchmark | Before | Now |
|---|---|---|
| κ_cone(3x+1) | 18.983135 (brief) | **18.982227 = H(p)/(1 − H(p)), p = log₃2** |
| Cone ringdown record | R = 262 at B = 24 (350) | **R = 512 at B = 34** (12,235,060,455, exit 547) |
| Largest cone census | B = 24 (143,201 seeds) | **B = 38 (967,378,591 seeds)** |
| Half-tube ringdown census | B = 26 (29,414 seeds) | **B = 40 (8,574,362 seeds), R_max 58** |
| Champion banked height | "banks height" (350, HEURISTIC) | **2.7–12 bits; h\* = 0 (PROVED)** |
| θ_ext | unmeasured | cone 0.52–0.63, half tube 0.68 (heads), B5 0.62, 9/8 0.77 |
| B₃,₂ ringdown split | none | 0.662 ring + 0.369 tape = 1.0314 returns per bit (HEURISTIC) |

## What I'd weld next

1. **Run the B₃,₂ cone census** to measure the 0.662 split instead of inferring it. Same tree engine, four letters instead of two.
2. **Measure θ exactly, not from the top 50.** Count heads among all seeds above a level r, as a function of r, in the sieve itself. That gives the true limiting head fraction and settles whether the half-tube leftover (−0.85) is noise.
3. **The B5 residual.** Check the very top of the B5 relay tail against (1/2)^r directly. If the top end bends, that's a second lever besides clustering.
4. **Push the cone past B = 40** with the frontier split across more threads, to see whether the +70.6 at B = 34 was a one-off or whether the record really runs above the curve for a while.
5. **Tie the knot with 379.** Λ = 1 − H(log₃2) shows up in the cone-survival loss and in the cycle-count slope. A single "entropy leak" ledger across both would be worth writing down as one model.

## Files

| file | what it does |
|---|---|
| `scripts/umin381.py` | exact table of least U with m^U ≥ 2^t |
| `scripts/cone381.c` | exact cone tree census with joint (U_B, R) law and top-50 lists |
| `scripts/p0_381.py` | P0 constants, exact N_T, knob-free record predictions, B₃,₂ constants |
| `scripts/e1an381.py` | record table, joint law, champion height percentiles |
| `scripts/halfring381.py` | half-tube octave census via 380's sieve |
| `scripts/cluster381.py` | family clustering for cone and half tube |
| `scripts/halfgap381.py` | half-tube record gaps vs independent and clustered predictions |
| `scripts/heads381.py` | half-tube head fraction |
| `scripts/relayclust381.py` | relay clustering and gap budget |
| `raw/` | P0.txt, NT.json, NT_pred.json, cone3_B38.txt, E1_cone_analysis.txt, half.json, E2_*.txt, cone5_B20.txt, ctrl350.txt, e1_350.txt, CTRL_harness_selftest.txt |
