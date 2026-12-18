# Build 462: the 5461 door is too soft to matter, the drift spectrum has a hole, and integers leave the tie tube late because their letters run out of randomness

**Folder:** `door5461_462/`. **Read-only deps:** `softtree441/` (drift identity, rung ladder, tie tube, `tie441.c`), `twinbranch397/`, `reposync411/`, `harness294/`.

**Scripts**

| file | what it does |
|---|---|
| `scripts/p0_462.py` | P0: door arithmetic, dead doors, predecessors of 341 / 5461 / 21845, rung budgets, twin-map monotonicity, the mod-9 hole in its image, the mirror symmetry |
| `scripts/e1fwd462.c` | E1.A: exact forward census of every odd seed below 10⁹. For each seed it records the door (last odd value before 1) and the drift D = log P (long double) |
| `scripts/back462.c` | E1.D: backward walk of a door's subtree with exact branch drift (path ceiling X) |
| `scripts/e1pow462.py` | E1.F: exact big-integer orbits of 3^b for b ≤ 5000, giving the landing pair, the door and the drift identity check |
| `scripts/report462.py` | writes `raw/E1.txt` |
| `scripts/tie462.c` | E2: tie-tube sweep split at the seam m* = ⌈log₈\|z0\|⌉. It records step-up rates and letters by level, before and after the seam, and the post-seam hazard by age |
| `scripts/e2report462.py` | writes `raw/E2.txt`, including the level-chain rebuild of the deep tail |
| `scripts/verify462.py` | writes `raw/verify.txt` (17/17) |

**Raw files:**
- P0 and E1: `P0.txt`, `E1_fwd_1e9.txt`, `E1_back_5461_1e12.txt`, `E1_pow_b5000.txt`, `E1.txt`
- E2: `E2_seam_1e8.txt`, `E2_seam_1e9.txt`, `E2_seam_rand80.txt`, `E2_seam_neg1e9.txt`, `E2.txt`
- `verify.txt`, `harness.txt`, `namescan.txt`

## Short version

1. **The 5461 door is not a back road to (1636, 2593). It is too soft to get there.**
   - Every one of the 40,260 odd seeds below 10⁹ that land through 5461 carries a drift D between 6.10·10⁻⁵ (the door fee 1/16383) and **1.07·10⁻⁴**.
   - The rung (1636, 2593) needs P − 1 = 9.35·10⁻⁴, which is nine times more drift than the 5461 subtree can ever supply.
2. **Weld of the build: the drift spectrum is quantised by door, and it has a hole.**
   - The 341 door never goes below 9.77·10⁻⁴.
   - Every live door from 5461 up never goes above 1.17·10⁻⁴.
   - Between them, the only resident is the single dead-door seed 1365.
   - So **every rung j = 2..20 of the 306 + 665j ladder is a forbidden landing pair for every seed 3^b, through every door.** (1636, 2593) is the first of them. (COMPUTER-ASSISTED, with a PROVED decomposition that carries the census to all seeds.)
3. **The live rungs are j = 0 and 1 (only through 341) and j = 21–23 (only through 5461 or 21845).**
   - The 3^b family, b ≤ 5000, uses only doors 5, 85 and 341. It collapses into just 106 merge classes, so its expected count of 5461 visits is 0.0085. Zero is no surprise.
4. **E2: before the seam, letters are perfectly fair. After it they stay fair until about age 48, then letter −3 starts showing up early.**
   - The post-seam hazard at level 1 climbs from 0.1250 to 0.1255 (+2.2σ), 0.1264 (+3.8σ), 0.1276 (+4.0σ), 0.1280, 0.1297 and 0.1318 over ages 48–95.
   - Feeding those measured hazards into a level-chain rebuild reproduces 441's deep-tail deficit: 0.878 rebuilt against 0.864 observed at t = 112, and 0.842 against 0.827 at t = 120.
   - The 0.79× is not noise. It is late, fast escape driven by the 0-tail.
5. **Bonus symmetry (PROVED):** f(−z − 1) = −f(z) − 1. A tail of 0s and a tail of 7s are exact mirror twins, and the negative sweep reproduces the positive one seed for seed.

## P0. Door arithmetic (`raw/P0.txt`)

**Doors and dead doors.**
- The last odd value v before 1 satisfies 3v + 1 = 2^K. So K = 2k is even and v = (4^k − 1)/3 = 1 + 4 + … + 4^(k−1) ≡ k (mod 3).
- When k ≡ 0 (mod 3) the door is a multiple of 3. Since 3x + 1 is never a multiple of 3, such a door has no odd predecessor. It is a **dead door**, used only by the seeds door·2^j: 21, 1365, 87381, 5592405, … (PROVED).
- So 87381, the queue's second candidate, is dead. The live doors above 5461 are 21845, 349525, 1398101, 22369621, …
- A brute check over every odd x < 2·10⁵ confirms that the last odd value is always a door.

**3^b never uses a dead door.** That would need 3^(b+1) + 1 = 4^k. Mod 8, the left side is 2 or 4, never 0 (PROVED).

**Predecessors (the shape of the subtrees).**
- 5461 ≡ 1 (mod 3), so its predecessors (5461·2^j − 1)/3 need an even j: 7281 (a leaf), 29125, 116501, 466005 (a leaf), 1864021, …
- Every predecessor sits *above* 5461. Compare 341, whose first predecessor 227 sits below it.
- The 5461 fee 1/16383 is the only forced charge. Everything else depends on how high the orbit enters.

**Rung budgets** (P − 1 = 2^eps − 1 for (n, K) = (306 + 665j, 485 + 1054j)).

| j | pair | P − 1 | rest after 341 | rest after 5461 |
|---|---|---|---|---|
| 0 | (306, 485) | 1.0228e-3 | 4.52e-5 | 9.62e-4 |
| 1 | (971, 1539) | 9.791e-4 | 1.55e-6 | 9.18e-4 |
| 2 | (1636, 2593) | 9.354e-4 | negative | 8.74e-4 |
| 20 | (13606, 21565) | 1.49e-4 | negative | 8.8e-5 |
| 22 | (14936, 23673) | 6.19e-5 | negative | 8.1e-7 |
| 23 | (15601, 24727) | 1.82e-5 | negative | negative (needs 21845) |

From j = 24 on, eps < 0, so no landing is possible.

## E1. The door census and the hole (`raw/E1.txt`)

**E1.A: exact census of every odd seed 3 ≤ x < 10⁹ (COMPUTER-ASSISTED, 2 min 40 s).**

| door | seeds | share | smallest seed | D range |
|---|---|---|---|---|
| 5 | 468,845,300 | 0.9377 | 3 | [6.45e-2, 2.26e-1] |
| 85 | 11,879,545 | 0.0238 | 75 | [3.91e-3, 1.13e-2] |
| 341 | 18,974,050 | 0.0379 | 151 | [9.77e-4, 8.01e-3] |
| 1365 (dead) | 1 | | 1365 | 2.44e-4 |
| **5461** | **40,260** | **8.05e-5** | **5461** | **[6.10e-5, 1.068e-4]** |
| 21845 | 243,231 | 4.86e-4 | 14563 | [1.53e-5, 1.173e-4] |
| 349525 | 16,291 | 3.26e-5 | 184111 | [9.5e-7, 8.3e-6] |
| higher | 1,318 | | | below 1e-6 |

Read the table as a set of tubes. Each door's subtree lives in its own narrow band of drift.
- The low doors (5, 85, 341) collect almost everyone, and they charge real money.
- The high doors are **high-altitude subtrees**: no member of the 5461 subtree below 10⁹ is smaller than 5461 itself, so nothing in it can pay a big 1/(3x).

**E1.B: the hole theorem.**
- **Decomposition (PROVED).** Take an odd seed x with n odd steps. Let v be the first odd value on its path below Y = 10⁹. Then D(x) = D(v) + (the drift above Y), and the second term is below n/(3Y). Also, v has the same door as x. So D(x) lies in [min D_door, max D_door + n/(3·10⁹)], using the census numbers.
- **Census (COMPUTER-ASSISTED).** max D over the live doors ≥ 5461 is 1.1733·10⁻⁴, attained at 894831 in the 21845 subtree. The floor of the 341 door is log(1 + 1/1023) = 9.7704·10⁻⁴.
- **Result.** No odd seed with n odd steps has P − 1 in (e^(1.1733·10⁻⁴ + n/(3·10⁹)) − 1, 1/1023), except the seed 1365.
- A random check of 30,000 independent Python orbits found none in the hole, and every one sat inside its door's band (in `verify.txt`).

**E1.C: ultra-soft density.**
- Below 10⁹, the seeds with P − 1 < 0.0009 are *exactly* the seeds using a door ≥ 1365: 301,103 of them, a share of 6.02·10⁻⁴.
- The 5461 door alone holds 8.05·10⁻⁵ of all odd seeds. **100% of its branches are ultra-soft**, and the rest drift after the fee never exceeds 4.6·10⁻⁵.
- The 0.00087 budget is never the binding constraint. Getting into the subtree at all is.

**E1.D: backward walk from 5461** (every node whose path stays below 10¹², so 23.5M nodes, depth up to 181).
- The subtree's density is flat at about 7.9·10⁻⁵ per dyadic band from 2²⁰ to 2³⁴.
- Its band-wise maximum drift settles at **8.6593·10⁻⁵**. Only the leaf 7281 sits higher, at 1.0682·10⁻⁴.
- So the subtree has a hard drift ceiling, set by its first few cheap predecessors (MEASURED).

**E1.E: the rung ladder against the spectrum (COMPUTER-ASSISTED).**

| j | pair | P − 1 | verdict |
|---|---|---|---|
| 0 | (306, 485) | 1.023e-3 | only through 341 (rest 4.5e-5) |
| 1 | (971, 1539) | 9.79e-4 | only through 341 (rest 1.5e-6) |
| **2..20** | **(1636, 2593) … (13606, 21565)** | **9.35e-4 … 1.49e-4** | **FORBIDDEN: inside the hole** |
| 21, 22 | (14271, 22619), (14936, 23673) | 1.06e-4, 6.2e-5 | through 5461 or 21845 |
| 23 | (15601, 24727) | 1.8e-5 | through 21845 |

The queue asked for a door that could carry (1636, 2593). The answer is that no door can.
- The 341 door's fee alone is already too big.
- Every door from 5461 up is too cheap, and the gap between them is empty.

**E1.F: the 3^b scan, b ≤ 5000** (exact big integers, 32 s).
- **Doors used:** 5 (4923 seeds), 85 (73) and 341 (4).
- **Soft landings:** the only landing with P − 1 < 0.0015 is (306, 485), at b = 62..65, which reproduces 441.
- **Not hit:** no 5461 door, no (971, 1539) and no (1636, 2593).
- **Drift identity:** log₂P = K − (n + b)·log₂3 matches the summed path drift to 5.6·10⁻¹⁷.
- **Merge classes** (distinct first values below 10⁶): 63, 78, 88, 96 and 106 at b = 1000, 2000, 3000, 4000 and 5000. That is about +20 classes per doubling of b.
  - Expected 5461 visits: 106 × 8.05·10⁻⁵ = 0.0085.
  - Reaching one expected visit would take about 12,000 classes. At this growth rate, the 3^b family effectively never reaches the high doors (HEURISTIC).
- **The surviving targets for a future hunt are only these:**
  - (971, 1539), which needs entry into 341 above about 2·10⁵ with no other charge;
  - rungs 21–23 (n ≈ 14,300–15,600), which need b ≈ 3000 and a high door.

## E2. The tie seam (`raw/E2.txt`)

**Setup.** As in 441: f(z) = (9z + d)/8, with d ≡ −z (mod 8) in {−3..4}. The gap e_t = f^t(z0 + 1) − f^t(z0), and escape is the first t with e_t ≥ 8. The seam is m* = ⌈log₈\|z0\|⌉: before it, the letters of z0 are a free bijection with its digits; after it, z0's tail of zeros is in charge.

**Two new structural facts (PROVED).**
- f is strictly increasing on the integers, because 9z + d sweeps a window of width 7 < 9. So **e_t is the gap between consecutive elements of the set f^t(ℤ)**.
  - That set has density exactly (8/9)^t: the image of f misses the class 4 mod 9.
  - The tie tube is the question of whether consecutive elements of these ever-sparser sets can stay within 7 of each other forever.
- **Mirror:** f(−z − 1) = −f(z) − 1, because d(−z − 1) = 1 − d(z) stays in the alphabet. So a 7-tail is the mirror of a 0-tail. The sweep over [−10⁹, −5] reproduces the escape histogram of [4, 10⁹] up to 3 edge seeds.

**E2.A: the split (MEASURED).**

| range | mean T_pre | mean T_post | total | in tube at the seam |
|---|---|---|---|---|
| [4, 10⁸] (m* ≈ 9) | 8.797 | 11.946 | 20.743 | 97.5% |
| [4, 10⁹] (m* ≈ 10) | 9.809 | 10.934 | 20.743 | 94.8% |
| 80-bit integers (m* = 27) | 19.256 | 1.487 | 20.743 | 18.2% |

For seeds below 10⁹, most of the escape happens *after* the seam. The deep tail lives entirely in the post-seam world.

**E2.B: per-level rates.**
- **Before the seam:** exactly e/8. The worst deviation is 4·10⁻⁶ over 10⁸ seeds. That is the bijection at work (PROVED in 441, reproduced).
- **After the seam, averaged over all ages:** also e/8 to 4–5 digits. The bulk does not see the zero tail.

**E2.C: post-seam hazard by age.** This is where the 0^∞ tail shows up. At level 1 the gap steps up exactly when the letter is −3, and the law says 0.125 (MEASURED, [4, 10⁹], visits in the millions down to the thousands):

| age (steps past the seam) | 0–47 | 48–55 | 56–63 | 64–71 | 72–79 | 80–87 | 88–95 |
|---|---|---|---|---|---|---|---|
| level-1 hazard | 0.1250 | 0.1255 | 0.1264 | 0.1276 | 0.1280 | 0.1297 | 0.1318 |
| z-score | ≈ 0 | +2.2 | +3.8 | +4.0 | +2.7 | +2.4 | +2.0 |

- **Level 2** rises too, from 0.250 to 0.257–0.281 at ages 80–112.
- **Level 3** *falls*, to 0.365–0.321 at ages 96–112.
- So old post-seam orbits favour the letters −3 and −2 and starve −1. That pushes a survivor sitting at level 1 or 2 out of the tube sooner.
- The 80-bit integers show the same onset by *age*, not by absolute time: 0.1261 at 40–47 and 0.1294 at 48–55, with a later seam. That points to a clock that starts at the seam.

**E2.D: the level-chain rebuild.** Feed the measured (level, age) hazards back into a seven-level chain (pre-seam rates e/8, weighted over the actual m* mix):

| t | observed / law | rebuilt / law |
|---|---|---|
| 96 | 0.953 | 0.963 |
| 104 | 0.922 | 0.923 |
| 112 | 0.864 | 0.878 |
| 120 | 0.827 | 0.842 |
| 128 | 0.791 | 0.861 (bins past age 112 are too thin to use) |

**So 441's 0.79× deficit is fully accounted for by the age-dependent hazard after the seam** (MEASURED). The 0-tail does bias the letters toward finishing the coupon set early, but only after about 48 post-seam steps.

**Why the clock starts late (HEURISTIC, the shop picture).**
- Unwind the recursion: 8^t·a_t = 9^t·z0 + Σ_(s<t) 9^(t−1−s)·8^s·d_s. That makes a_t = (9/8)^t·θ − r_t, where θ = z0 + Σ_s d_s·8^s/9^(s+1) is a single real number and r_t is bounded (\|r_t\| ≤ about 4).
- So after the seam, an integer orbit is just **the rounding of one real number times (9/8)^t**, and its letters are that rounding mod 8.
- Before the seam the letters are free, because z0's digits feed them one per step. After the seam no fresh digits arrive. The letters are then fixed by a few digits' worth of θ, and the stream needs about log₈(9/8)⁻¹ ≈ 17 steps to bring one new "digit" of θ into view.
- About 48 steps is roughly three such digits. That is when the survivors, which are conditioned on having dodged −3 for a long time, have used up the slack in θ, and the dodge starts to cost more.
- The next build should test this directly by computing the letter stream of θ(9/8)^t for random reals θ.

## Controls

- `raw/harness.txt`: SELFTEST PASSED.
- `verify462.py` 17/17 PASS:
  - census reproduction at 10⁷;
  - exact Fraction drift products for the extreme seeds 7281, 894831 and 341;
  - 30,000 random orbits against the hole;
  - an independent rebuild of the 3^b rows for b ≤ 200;
  - b = 62's exact identity P = 2^485/3^306;
  - pre-seam rates;
  - the mean escape 726/35;
  - the mirror histogram;
  - the level-chain rebuild.
- **Lethal controls:**
  - Dropping the final door factor breaks the exact identity for b = 62.
  - The letter rule "step up iff d ≤ e − 4" fails for the shifted alphabet {−4..3}. Note that the *rates* survive the shift, which is a trap we found and avoided: the per-level rates alone are not a valid control.
- `raw/namescan.txt`: clean.

## Claim tags

| claim | tag |
|---|---|
| dead doors (k ≡ 0 mod 3) are leaves; 87381 is dead; 3^b never uses one | PROVED |
| census: per-door drift bands below 10⁹; 5461 band [6.10e-5, 1.068e-4] | COMPUTER-ASSISTED |
| decomposition D(x) ≤ D(v) + n/(3·10⁹) | PROVED |
| drift hole (1.1733e-4 + n/(3·10⁹), 9.7704e-4), only 1365 inside | PROVED + COMPUTER-ASSISTED |
| rungs j = 2..20, including (1636, 2593), forbidden for every 3^b | COMPUTER-ASSISTED |
| 3^b, b ≤ 5000: doors 5 / 85 / 341 only; 106 merge classes; no 971 / 1636 hit | COMPUTER-ASSISTED |
| 5461 subtree drift ceiling 8.659e-5 (7281 aside) | MEASURED |
| 3^b never reaches the high doors in practice | HEURISTIC |
| gap = consecutive gap in f^t(ℤ); density (8/9)^t; mirror symmetry | PROVED |
| post-seam level-1 hazard rises after about age 48; level-chain rebuild explains the deficit | MEASURED |
| the θ(9/8)^t "slack runs out" mechanism | HEURISTIC |
| every z0 ≥ 4 escapes the tie tube | OPEN (no counterexample to 10⁹) |

## Next doors

1. **Hunt (971, 1539) specifically.** It is the last forbidden-looking rung that is still legal. It needs a 3^b orbit entering 341 through a predecessor of at least 232789 with almost no other charge. Reverse-search the 341 subtree for nodes with D − fee < 1.55·10⁻⁶, and match their residues against 3^b orbits.
2. **The θ-stream test.** Generate the letters of round((9/8)^t·θ) mod 8 for random real θ, and check whether the age-48 onset reappears without any integer seed at all.
