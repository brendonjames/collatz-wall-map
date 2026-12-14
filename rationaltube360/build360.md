# Build 360: the 3/2 half tube, three more ways in

**Result.** The 3/2 half tube now runs cleanly in a 192-bit engine: decades 16 and 17 finish with **zero** overflow cells and reproduce Build 334's records exactly (137 and 136), and decade 18 (landed later) finishes clean too with record 143, so every ξ ∈ [1, 10¹⁸) leaves with no side engine involved (COMPUTER-ASSISTED). On top of that, **no rational point survives either**: 1.2 billion reduced fractions die within 28 steps, and an exact lemma says the half-open and closed tubes can only disagree on fractions with denominator 2 or a power of 3 (PROVED). The closed tube's class constant is pinned to 8 digits, c_closed ≈ 3.45918306 (CONDITIONAL), but its exact law is still OPEN.

The three shots this build took at the half tube ξ_t = (3/2)ᵗ ξ, "does any ξ ≥ 1 keep frac(ξ_t) in [0, 1/2) forever?":

1. **Push the integer cells further** with an exact 192-bit engine, so no cell ever needs a fallback. Decade 17 now runs with 0 overflow cells (334 needed 120 fallbacks there); decade 18 then finished clean as well (record 143, 0 overflow).
2. **Pin the closed tube [0, 1/2]**: count its classes exactly, find out why it holds more than twice as many as the half-open one, and get its growth constant.
3. **Throw rational points at it**: integers, dyadic fractions, powers-of-3 denominators, and a brute census of 1.2 billion reduced fractions. That gives the exact-half lemma, which says exactly when the two tubes disagree.

Tags: PROVED / COMPUTER-ASSISTED / MEASURED / CONDITIONAL / HEURISTIC / OPEN on every line.

---

## P0. Premise checks

### P0.1 The 192-bit engine is the 334 engine, just wider (COMPUTER-ASSISTED)

`scripts/sievedz360.c` is `halftube334/scripts/sievedz334.c` with every class number k stored in three 64-bit limbs (add, subtract, times-3-plus-carry, halve, compare, all written by hand). The guard is k < (2¹⁹² − 1)/3 − 2, so 3k + 1 can never wrap; the step cap is 190. The old 128-bit engine had to hand 5 cells of decade 16 to a slow fallback. The new one never needs to.

Regression: I ran all 24 decade runs that 334 did (half-open and closed, decades 1 through 12) and compared the range line, the full death histogram and the champion line byte for byte. **24 of 24 identical** (`raw/P0_1_regression.txt`).

Decade 16, [10¹⁵, 10¹⁶), half-open, entirely in-engine: **T_max = 137 at 9,850,069,454,682,037, 0 overflow cells**, 12,792,665,858 tree nodes, 271 s on three threads (`raw/E1_c0_d16_u192.txt`). That matches 334's 137 at the same champion, and this time no cell left the engine.

### P0.2 The closed tube, taken apart (PROVED + COMPUTER-ASSISTED)

The class tree: a branch at level t is (k, A, B), with k the class of the integer start k₀ mod 2ʳ and [A, B] ⊆ [0, D] the live sub-window, D = 2^(t+1). One step with carry bit ε does

- A′ = max(3A − εD, 0), B′ = min(3B − εD, D), k′ = (3k + ε)/2.

In the closed tube the right edge 1/2 is allowed, and that changes the anatomy in three provable ways (`scripts/closed360.py`, `raw/P0_2_closed_anatomy_r24.txt`):

- **Open branches have A = 0 always** (PROVED). The live window always starts at the cell's left edge, so the half-open tree is really a tree of right edges only.
- **Point branches are born.** When ε = 1 and A = 0, the closed tube keeps the single point where frac hits exactly 1/2, as a branch ((3k − 1)/2, D, D). **Births at level r equal S_open(r − 1) exactly** (PROVED from the step rule; checked to r = 22).
- **Point branches never die** (PROVED): a point at frac = 1/2 goes to frac 3/4 or 1/4 depending on one bit of k, and exactly one of the two children stays in the tube, so each point keeps exactly one child per level.

So S_closed = S_open + (points, which pile up) − (overlap, where a point sits inside an open window already counted). Exact counts to r = 50 with the C class counter `scripts/spectrum360.c` (`raw/P0_2_spectrum_r50.txt`):

| r | S_open | S_closed | S_closed/(3/2)ʳ |
|---|---|---|---|
| 10 | 90 | 197 | 3.41628 |
| 20 | 5,157 | 11,493 | 3.45627 |
| 30 | 297,413 | 663,303 | 3.45906 |
| 40 | 17,150,425 | 38,249,323 | 3.45917 |
| 50 | 988,979,765 | 2,205,649,498 | 3.459183069 |

**Open side, exact (PROVED, reproduced).** Let d = d₁d₂d₃… be the greedy 3/2 expansion of 1. Then N(n) = 1 + Σ_{d_j = 1} N(n − j), and the open counts equal N(r) for every r ≤ 50 (`raw/P0_2_cclosed.txt`). Solving the renewal gives **c_open = 1.551045188447698091739885**, so S_open(n) ≈ c_open·(3/2)ⁿ.

**Closed side: the same renewal plus a slow drip.** Push the closed counts through the same renewal and look at the leftover x(n) = S_closed(n) − Σ_{d_j = 1} S_closed(n − j). It does not settle to 1. It climbs slowly, by 0, 1 or 2 each level:

```
inc(m), m = 1..50:  101012211011111110122111111011211101121011211101111
```

Then c_closed = c_open·Σ_m inc(m)(2/3)^m. With the first 50 increments known and the rest only assumed to lie in {0, 1, 2}:

- **c_closed ∈ [3.459183051809822, 3.459183061540016]**, width 9.7·10⁻⁹ (CONDITIONAL on 0 ≤ inc(m) ≤ 2 for m > 50);
- the raw ratio at r = 50, 3.45918306905, lies just above it, as it should with the next terms still to come.

That is 8 clean digits, not the 15+ the brief hoped for. **The exact law of inc(m) is OPEN.** I tried fitting inc against shifts of the digit string d, and that fails, so the drip is not a fixed linear filter of d. My read: the increments are the points that land inside an already-live open window (the overlap column), and that depends on where the window edge sits relative to 1/2, a second expansion running alongside d. That is the next thing to build if you want all 15 digits.

The headline of P0.2: **c_closed/c_open ≈ 2.2302**. Closing the tube at the one point 1/2 multiplies the class count by about 2.23, and every extra class is a point branch, a single exact rational, never a window.

---

## E1. The integer cells, decades 17 and 18 (COMPUTER-ASSISTED)

| Decade | Cells | T_max | Champion | Overflow cells | Tree nodes | Wall (3 threads) |
|---|---|---|---|---|---|---|
| [10¹⁵, 10¹⁶) | 9·10¹⁵ | **137** | 9,850,069,454,682,037 | **0** (334: 5 to the fallback) | 12,792,665,858 | 271 s |
| [10¹⁶, 10¹⁷) | 9·10¹⁶ | **136** | 14,775,104,182,023,056 | **0** (334: 120 to the fallback) | 45,520,449,937 | 1,057 s |
| [10¹⁷, 10¹⁸) | 9·10¹⁷ | **143** | 439,797,727,552,450,048 | **0** | 163,524,485,538 | 5,555 s (2 threads) |

`raw/E1_c0_d16_u192.txt`, `raw/E1_c0_d17_u192.txt`, `raw/E1_c0_d18_u192.txt`.

What this says:

- **The 125 fallback cells were honest.** In 334, decade 17's deepest cells all spilled out of the 128-bit engine and were finished by the slow big-integer stepper. The new engine finishes every one of them itself and lands on the same champion, 14,775,104,182,023,056 at 136 steps. Two independent pieces of code agree on the same record. (334 found a tie at 136 with 56,950,096,741,513,141, and the histogram shows exactly 2 cells at t = 136; the engine prints the first.)
- **The death histograms keep the ×0.75 rhythm.** Decade 17's histogram decays by a factor 3/4 per step from about t = 6 all the way down to the tail (ratio 0.7500 at t = 40, 0.7503 at t = 100), exactly the (3/4)ᵗ survival law, and the last ~10 entries are the usual small-number straggle (6, 4, 3, 7, 3, 1, 2, 2, 3, 2 at t = 127–136).
- **The price of width.** The 192-bit engine is about 1.6× slower per node than the 128-bit one (1,057 s against 334's 659 s for decade 17), and the tree grows about 3.6× per decade. So decade 18 is about an hour at full width, and decade 19 would be about 4 hours. The engine's clean window now reaches k up to 2¹⁹⁰/3, which covers ξ·(3/2)ᵀ < 10⁵⁷: decade 18 stays inside up to T ≈ 219, and the deepest cells die near 140. No fallback should ever be needed again below 10²⁵ or so.

**Decade 18 (landed during Build 363).** Closed 0, fresh 0, overflow 0, record T = 143 at ξ = 439,797,727,552,450,048, 163.5 billion nodes, 5,555 s on two threads. The record climbs by 7 over decade 17, in line with the slow upward drift of the decade records, and the tree grew 3.6× as predicted. So every ξ ∈ [1, 10¹⁸) leaves the half tube, with no side engine (COMPUTER-ASSISTED).

---

## E2. Rational points

### Hand theorems (PROVED; checks in `raw/E2_hand.txt`)

**H1. Integers die at exactly v₂(N) + 1 in the half-open tube.** Write N = 2ᵛ·u with u odd. Then (3/2)ᵗN is an integer for t ≤ v, so its fractional part is 0 and it is in the tube. At t = v + 1 it is 3^(v+1)u/2, an odd number over 2, with fractional part exactly 1/2, which the half-open tube excludes. Checked on every N ≤ 200,000 with 0 failures.

**H2. In the closed tube integers live a little longer, with a geometric tail.** At t = v + 1 the fraction is exactly 1/2, which is now allowed, and after that it is an ordinary point. The extra life T_closed − v₂(N) is 2 for half the integers, 3 for a quarter, 4 for an eighth, and so on (100,002 / 49,996 / 25,001 / 12,501 … out of 200,000). That is one fair coin per step, the point-branch rule from P0.2 seen from below. The longest is N = 137,216 (v₂ = 11), with T_closed = 22. N = 1 itself: 1 → 3/2 → 9/4 → 27/8 → 81/16 → 243/32, where 19/32 > 1/2, so T_closed = 5.

**H3. Powers of 3 underneath.** ξ = P/3ᵇ with v₂(P) ≥ b − 1 dies by t = v₂(P) + 1. After t steps the denominator 3ᵇ has been eaten by 3ᵗ for t ≥ b, and the 2-power that is left behaves like H1. 3,984 cases (b ≤ 8, P ≤ 3000), 0 failures.

**H4. The exact-half lemma.** frac((3/2)ᵗ·P/Q) = 1/2 exactly, for coprime P/Q and some t ≥ 0, **if and only if**

- Q = 3ᵇ with v₂(P) ≥ b − 1, and then it happens at t = v₂(P) + 1, or
- Q = 2, at t = 0.

*Why:* (3/2)ᵗP/Q = 3ᵗP/(2ᵗQ). For the reduced fraction to have denominator exactly 2, the odd part of Q has to be swallowed by 3ᵗ, so it is a power of 3, 3ᵇ with t ≥ b. The 2-part of the reduced denominator is 2^(t + v₂(Q) − v₂(P)), and it has to equal 2¹, which pins t = v₂(P) + 1 − v₂(Q). Together with t ≥ b this gives the two cases above. Q = 3ᵇ·2^(≥1) with b ≥ 1 never works, because then t < b. Every other rational has a 2-power denominator that grows by one each step after the first few, so it never lands exactly on 1/2.

Checked on 821,939 reduced P/Q (Q ≤ 300, P/Q < 30, t ≤ 60): 850 hit exactly 1/2, and the prediction misses 0 times.

**What H4 buys.** The half-open and closed tubes differ only at the point 1/2. So **on every rational outside the list Q ∈ {2, 3ᵇ}, the two tubes give the same death time.** All the point branches of P0.2, the 2.23× extra classes, are spent on that one thin family. Everything else sees one tube.

**C2. The critical tube [0, 1/3] ∪ [2/3, 1).** The point 1/2 now lies in the gap, so integers die at exactly v₂(N) + 1 here too (checked to N ≤ 10,000, max T = 14).

### The rational census (COMPUTER-ASSISTED)

`scripts/ratscan360.c` runs every reduced P/Q exactly, in integers: it keeps the numerator 3ᵗP mod 2ᵗQ and compares against the tube boundary with no floating point anywhere. Three tubes: 0 half-open, 1 closed, 2 critical.

| Run | Rationals | Overflow | Champion | T |
|---|---|---|---|---|
| Q ≤ 2000, ξ < 1000, half-open | 1,216,587,999 | 0 | 6871/46 = 149.369565… | 28 |
| same set, closed | 1,216,587,999 | 0 | 6871/46 | 28 |
| Q ≤ 300, ξ < 100, critical | 2,739,799 | 0 | 19469/232 = 83.918103… | 35 |
| dyadic P/2ᵃ, a ≤ 40, odd P < 2²⁴, half-open | 335,544,320 | 0 | 1/2⁴⁰ (overall); 2447271/16384 = 149.36957 (ξ ≥ 1) | 67; 28 |

`raw/E2_ratscan_Q2000_open.txt`, `raw/E2_ratscan_Q2000_closed.txt`, `raw/E2_ratscan_Q300_critical.txt`, `raw/E2_dyadic_open.txt`.

Three things in that table:

- **Every rational dies, fast.** The deepest of 1.2 billion fractions lasts 28 steps. Integers near 149 last far longer only because cells are wide; a single rational is a single point and gets no width to hide in.
- **The champion sits right next to the cell record.** Cell 149 (`halftube334/scripts/champ334.py`) lasts 29 steps half-open, with its last live interval [149.3695699, 149.3695729). The rational champion 6871/46 = 149.3695652 sits just to the left of that window, and the best dyadic, 2447271/16384 = 149.3695679, sits a hair closer. Both are the best a short fraction can do at aiming at the cell's deep point. The rationals are drawing the cell's eternal-candidate point η* from 349 out of the fog.
- **Rationals in [1, 10¹⁸) can't beat their cell.** A rational point inside a cell is one of the cell's points, so it dies no later than the cell does. So every rational in that range dies within the E1 T_max.

---

## Controls

| Control | What it tests | Result |
|---|---|---|
| **Regression** (P0.1) | the u192 engine against 334 | 24/24 decade runs byte-identical |
| **Closed ≥ open** (C4) | the closed tube contains the open one, so on the same rationals its survival tail must be at least as fat at every T | 0 violations at every T from 0 to 28 (`raw/CTRL_closed_vs_open.txt`). The gap at T ≥ 1 is exactly 1000, which is the count of the Q = 2 fractions below 1000 (they die at t = 0 in the open tube and live on in the closed one); the gap then shrinks 1500, 1375, … , 3, 1 and is 0 from T = 19 up. Only the H4 family ever separates the two tubes |
| **Near-zero law** (C3) | ξ = 1/2ᵃ stays in [0, 1/2) until (3/2)ᵗ/2ᵃ ≥ 1/2, which is t = ⌈(a − 1)·ln 2/ln 1.5⌉ | predicted 67 for a = 40; the dyadic scan found **exactly 67** at 1/2⁴⁰ |
| **Critical tube** (C2) | a tube that is known to keep eternal points (321) must not look like the half tube on integers | integers die at v₂(N) + 1 there too, with the gap's eternal points ξ(u₀)/4 out of reach of short rationals: champion 35 at Q = 232 |
| **Exact-half lemma** | H4 predicts every rational that hits 1/2 | 850 hits, 0 misses on 821,939 fractions |
| **Periodic phantoms** | a periodic carry pattern can't be a positive survivor | carried from 349 (every periodic point ≤ 0); nothing new |
| **Harness** | `python3 -I harness294/blindspot_harness.py --selftest` | **SELFTEST PASSED** (`raw/CTRL_harness_selftest.txt`) |
| **X-ray** | `python3 -I xray322/universal_seam.py --verify` | **VERIFY PASSED: 45 of 45** (`raw/CTRL_seam.txt`) |

---

## Audit 269

| Bucket | What 360 put there |
|---|---|
| **A** (local / meta) | A = 0 on open branches; births = S_open(r − 1); point branches never die; the exact-half lemma; the integer death law v₂(N) + 1 |
| **C** (statistics) | the c_closed bracket; the closed-tube drip inc ∈ {0, 1, 2}; rational census histograms; the near-zero log law |
| **D** (finite window) | decades to 10¹⁸; Q ≤ 2000 rationals; dyadics to 2⁴⁰ |
| **Closure axis** | the closed tube is a lethal control of its own: its extra mass is all exact points, and on rationals it only differs from the open tube on the Q ∈ {2, 3ᵇ} family |
| **Empty cell** | **Still empty.** No survivor of any kind below 10¹⁸; above that, rational or not, it is OPEN. |

## Standing benchmarks after 360

| Benchmark | Value | Tag |
|---|---|---|
| Half tube, integer cells | every ξ ∈ [1, 10¹⁸) leaves; decade records 137 (decade 16), 136 (decade 17) and 143 (decade 18), all in-engine with 0 overflow | COMPUTER-ASSISTED |
| Half tube, rationals | Q ≤ 2000 and ξ < 1000: champion 6871/46 at T = 28 | COMPUTER-ASSISTED |
| Open class constant | c_open = 1.551045188447698091739885 | PROVED (renewal) |
| Closed class constant | c_closed ∈ [3.4591830518, 3.4591830615] | CONDITIONAL |
| Open vs closed | equal on every rational except Q ∈ {2, 3ᵇ} | PROVED |
| Integers | T = v₂(N) + 1 (half-open and critical); closed adds a geometric tail | PROVED |
| x-ray / harness | 45 of 45 / SELFTEST PASSED | — |

The master brief is now `harness294/MASTER_BRIEF_278_360.md` (built by `scripts/mkbrief360.py` from the 356 copy, which stays on disk unchanged). It adds benchmark rows for 357–360, a 357–360 Audit 269 table and §5 rows.

## Files

- Scripts: `sievedz360.c` (u192 cell engine), `spectrum360.c` (class counter), `ratscan360.c` (exact rational scanner), `closed360.py`, `closedc360.py`, `handrat360.py`, `ctrl360.py`, `mkbrief360.py`.
- Raw: `P0_1_regression.txt`, `P0_2_closed_anatomy_r24.txt`, `P0_2_spectrum_r40.txt`, `P0_2_spectrum_r50.txt`, `P0_2_cclosed.txt`, `E1_c0_d16_u192.txt`, `E1_c0_d17_u192.txt`, `E1_c0_d18_u192.txt`, `E2_hand.txt`, the four `E2_*` scans, `CTRL_*.txt`.
