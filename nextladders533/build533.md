# Build 533: (306, 485) stands alone to N = 80,000, and the post-seam hazard, counted exactly

**Folder:** `nextladders533/` · **Read-only deps:** `door971_491/`, `door5461_462/`, `softtree441/`, `reposync411/`, `harness294/` · **Verify:** `python3 -I -B nextladders533/scripts/verify533.py` → `raw/verify.txt` (16 checks)

## Headlines

- **Below N = 80,000, the only non-trivial landing softer than eps = 0.0046 is (306, 485).** That holds for every positive integer, not just a sample.
  - The gate (491, PROVED) says anything landing on a pair with 3^N < 2^K < 5·3^N is 2^a·3^b with b < N.
  - I walked every 3^b, b ≤ 80,000, to 1 in exact arithmetic. That covers all of them.
  - The next softest landing is (46391, 73528), at eps = 0.00463, which is 3.14 times the excess of (306, 485) (0.00147). (PROVED gate + COMPUTER-ASSISTED walk)
- **The 80,001 seeds 3^b land on only 154 distinct pairs.** Their orbits pour into shared trunks: 353 consecutive-ish b's all land on (46391, 73528). There are 185,757 gate pairs with N ≤ 80,000, and 153 of them are ever landed.
- **E2, the exhaustive tie tube.** I ran every integer z₀ with seam m* = 3..10 (939,524,096 integers at m* = 10).
  - Before the seam, the level-1 hazard is 1/8 to four digits at every m*.
  - At m* = 10 it rises after post-seam age 48: 0.1254 → 0.1264 → 0.1279. That matches 491's sampled curve.
  - **At m* = 8 and 9 the same rule finds no onset at 48.** Instead there are deterministic ±5σ wiggles at other ages. So the onset is **not** pinned to post-seam age 48 across m*. (MEASURED, exhaustive)

## P0/E1: the gate pairs and the 3^b column

### The gate, restated

A seed x = 2^a·3^b·x′ with x′ coprime to 6 lands on (N, K) = (n + b, K_total − a), with excess eps = log₂(P·x′) and P = ∏(1 + 1/(3y)) > 1 (491).

If 3^N < 2^K < 5·3^N, then eps < log₂5, so x′ < 5, so x′ = 1 (x′ is 1 or at least 5). **Every landing on a gate pair comes from a pure 2^a3^b, and the 2^a only adds halvings at the front.** So the column 3^0, 3^1, …, 3^(N−1) is the complete list of candidates. (PROVED, 491)

`pairs533.py` counts the gate pairs: **185,757 pairs (N, K) with N ≤ 80,000.** That's about 2.32 per N, i.e. log₂5. None of them was close enough to the boundary to need an exact-integer tie-break.

### The walk (`raw/E1_walk_b80000.txt`)

`ladder533.c` walks 3^b to 1 for all b ≤ 80,000. The trick is to take 32 steps at a time. Split x = q·2^32 + L. The next 32 halving-steps have the same parities as for L alone, so

  T^32(x) = 3^m·q + T^32(L),

where m is the number of odd steps among those 32. That's one limb-shift, one small multiply and one small add per 32 steps, all exact. Below 2^40 it steps one at a time in 128-bit integers.

- 80,001 orbits in **7 minutes** on 4 threads.
- verify re-walks 99 rows (every b < 70 plus 25 random b up to 80,000) in gmpy2 big integers. All agree.
- A corrupted row is caught.
- A fresh compile of b = 20,000..20,400 is identical.

### The softest landings (`raw/E1_pairs.txt`)

| pair | eps | seeds 3^b |
|---|---|---|
| (0, 0) | 0 | b = 0 (trivial) |
| **(306, 485)** | **0.0014748** | b = 62..65 |
| (46391, 73528) | 0.0046290 | 353 seeds from b = 9314 |
| (35086, 55610) | 0.0056997 | 48 seeds from b = 7293 |
| (30072, 47663) | 0.0076783 | 89 seeds |
| (27412, 43447) | 0.0079302 | 227 seeds |
| (38358, 60796) | 0.0083973 | 533 seeds |
| (5108, 8096) | 0.011546 | 26 seeds |

**So (306, 485) is the unique non-trivial landing below eps 0.0046 for every integer with N ≤ 80,000.** (PROVED + COMPUTER-ASSISTED)

How soft could a landing have been? The record-soft gate pairs, the best approximations of log₂3 from above, go down to eps 2.6·10⁻⁵ at (15601, 24727), 1.6·10⁻⁵ at (47468, 75235) and 5.3·10⁻⁶ at (79335, 125743). **None of them is landed.** The drift P of any real orbit is far too big for them: 3^b orbits pay a toll of about Σ1/(3y) along the way, and the cheap path through 341 that (306, 485) uses is a one-off.

### Picture

The 3^b seeds don't spread out over landing pairs. They **braid together**. Once two orbits meet, they share the rest of the path, so they also share the endpoint (N, K) (after the b-shift lines up). Here's how much merging there is: 80,001 starts and only 154 endpoints. Each landing pair is really a river mouth, fed by a run of nearby b's.

(306, 485) is the only mouth whose whole river carries almost no drift. (MEASURED)

## E2: the tie tube, every integer, no sampling

`tie533.c` runs 491's tie tube on **every** integer z₀ with 8^(m*−1) < z₀ ≤ 8^(m*). That's 491's seam rule: m* is the smallest m with 8^m ≥ z₀. It uses exact 128-bit arithmetic, for m* = 3..10, so these are counts, not estimates. `hazard533.py` bins the level-1 step-up rate by post-seam age a = t − m*. The "σ" in the tables is only a size scale (a coin with the same number of visits), not noise.

**Level-1 hazard by post-seam age bin (rate, scale-σ):**

| m* (integers) | a = 0 | 24 | 48 | 56 | 64 | 72 |
|---|---|---|---|---|---|---|
| 8 (14.7M) | 0.1250 | **0.1234 (−5.1)** | 0.1249 | 0.1248 | **0.1081 (−3.8)** | 0.1261 |
| 9 (117M) | 0.1250 | 0.1254 (+3.3) | 0.1253 | 0.1247 | **0.1290 (+2.3)** | 0.1281 |
| **10 (940M)** | 0.1250 | 0.1250 | 0.1254 (+1.9) | **0.1264 (+3.7)** | **0.1279 (+4.3)** | 0.1281 |
| 491 sample, integers ≤ 10⁹ | 0.12498 | 0.12500 | 0.12549 | 0.12708 | 0.12824 | 0.12831 |

How many tubes are still alive at post-seam age 48: 44k (m* = 8), 305k (m* = 9), 2.1M (m* = 10).

**Reading it (MEASURED, exhaustive):**

1. **Before the seam, the rate is 1/8 exactly**, to within 0.0005, at every m* with enough visits. The digits of z₀ below the seam are a full uniform set of residues, so 491's real-number lemma holds exactly there.
2. **m* = 10 reproduces 491's rise.** That's expected: integers up to 10⁹ are mostly m* = 10 seeds.
3. **The rise is not a fixed function of post-seam age.** At m* = 8 the deviations after the seam are dips (−5.1 at age 24, −3.8 at age 64), not a rise at 48. At m* = 9 the rise starts in the 64 bin. Each m* has its own deterministic fingerprint, because after the seam the tube reads the *fixed* high digits of z₀ (a tail of zeros, plus the leading digits). The pattern depends on how those few leading digits feed through 9/8.

So the "age-48 onset" in 462/491 was an m* = 10 feature. It's plausibly a size effect that moves with m*, not a universal clock. **The queue's hypothesis, "onset fixed in post-seam age", is not supported by the exhaustive counts.** (MEASURED)

**Next door.** The exhaustive counts are exact rationals per (m*, age). The post-seam hazard for each m* could be written as an exact sum over the 7·8^(m*−1) leading-digit patterns, grouped by their first few post-seam letters. That would turn the fingerprints into a formula. (OPEN)

## Claims

| Claim | Tag |
|---|---|
| Landings on gate pairs come only from 2^a3^b | PROVED (491) |
| 185,757 gate pairs with N ≤ 80,000 | COMPUTER-ASSISTED |
| All 3^b orbits, b ≤ 80,000, walked exactly; 154 landing pairs | COMPUTER-ASSISTED |
| (306, 485) is the unique non-trivial landing with eps < 0.0046 for any positive integer, N ≤ 80,000 | PROVED + COMPUTER-ASSISTED |
| No record-soft gate pair beyond (306, 485) is landed up to N = 80,000 | COMPUTER-ASSISTED |
| Pre-seam level-1 hazard = 1/8 at every m* | COMPUTER-ASSISTED (exhaustive) |
| m* = 10 reproduces the rise at post-seam ages 48–71 | COMPUTER-ASSISTED (exhaustive) |
| The onset is fixed in post-seam age across m* | NOT SUPPORTED (m* = 8, 9 differ) |
| An exact digit-pattern formula for the post-seam hazard | OPEN |

## Files

- `scripts/ladder533.c`, `scripts/pairs533.py`, `scripts/tie533.c`, `scripts/hazard533.py`, `scripts/verify533.py`
- `raw/E1_walk_b80000.txt`, `raw/E1_pairs.{txt,json}`, `raw/E2_tie_m3..m10.txt`, `raw/E2_hazard.{txt,json}`
