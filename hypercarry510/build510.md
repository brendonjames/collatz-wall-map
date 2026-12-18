# Build 510: Lock 5a. Your forced-switch zero-tail lemma is right. The carry it pushes up the octal digits is literally the relay itself, (S_t − r)/8^t = −9^(−t)·(y_t + 5), so the bottom-to-top carry automaton and the forward free run are one machine. The 2^m-candidate certifier then runs to m = 36 in under 8 minutes. Every positive y < 2^108 ≈ 3.2·10³² coasts at most 55 free steps, and the gates pass at exactly ¼ each, like fair 2-bit locks. The 2-adic picture turns into one clean target: the hull lemma

Folder: `hypercarry510/` (`scripts/`, `raw/`, this file). The relay is B₃,₂ in the y-chart:

- letter L: y ≡ 3 mod 8 ↦ (9y + 5)/8;
- letter L′: y ≡ 7 mod 8 ↦ (9y + 9)/8;
- a step is free when y ≡ 3 mod 4.

The cube is F_K = {(−5 + Σ_(t<K−1) ε_t·D_t) mod 2^(3K−1)}, with D_t = −4·8^t·9^(−(t+1)). The lethal control is B32P, (+5, −7), with its positive fixed point 7.

**Read-only deps used:** `aperiodic479/` (cube law), `cubemitm508/` (its join engine and ladder, for cross-checks and the negative-side ladder), `cofactor475/` (context only), `reposync411/` (name scan), `harness294/` (selftest). Nothing outside `hypercarry510/` was written. C went into `/tmp`, and Python ran as `python3 -I -B`.

| file | what it does |
|---|---|
| `scripts/p0_510.py` | P0: the prefix bijection, the forced transducer against the real free run, the gate-value law, corner counts (`raw/P0.txt`, `raw/P0.json`). |
| `scripts/certify510.c` | The 2^m-candidate certifier. It walks every integer r < 8^m whose first m steps are free (exactly 2^m of them) digit by digit, then runs each one to the end of its free run. Exact 128-bit with an overflow guard, 4 threads. Writes a histogram by (bit-size bucket, free-run length) and the least integer for each free-run length. |
| `scripts/ana510.py` | K_max(m) for m = 1..36, the exact ladder from the certifier vs Build 508, survival counts and gate pass rates (`raw/E1.txt`, `raw/E1_ana.json`). |
| `scripts/e2_510.py` | E2: the series picture, periodic words, the hull lemma on rationals (`raw/E2_series.txt`, `.json`). |
| `scripts/neg510.py` | E2: the negative side of the hull, using Build 508's join aimed at the top window of the cube (`raw/E2_negative_ladder.txt`). |
| `scripts/verify510.py` | `raw/verify.txt`. |

---

## The short version

### 1. P0: the forced-switch zero-tail lemma (PROVED, then checked)

**Your bit-2 observation is exactly right.** D_t/8^t = −4·9^(−(t+1)) ≡ 4 mod 8, because 9^(−1) ≡ 1 mod 8. So switch t touches octal digit t **only in its top bit** (bit 3t + 2), and every later switch starts above it.

**Lemma (zero tail).** Fix m ≥ 1 and any K > m. A corner r(ε) < 8^m has its bits 0..3m − 1 set by ε_0..ε_(m−1) alone, since switch t < m writes bits ≥ 3t + 2 and switch t ≥ m writes bits ≥ 3m + 2. So r is a function of the prefix, and **#{corners of F_K below 8^m} ≤ 2^m.**

Your stage-by-stage version is also right as stated. Fix the target r, and suppose S_t ≡ r mod 8^t. Bits 3t and 3t + 1 of S_t − r can't be touched by any switch ≥ t, so they have to already be 00: that's the gate. Bit 3t + 2 then forces ε_t. By induction, at most one continuation exists, and it exists exactly when every gate passes.

**The prefix map is a bijection (PROVED; checked m ≤ 12, full set m ≤ 7).** The 2^m prefixes map one-to-one onto the 2^m integers r < 8^m whose first m steps are free, via r = S_m mod 8^m. Here's why. ε_0..ε_(m−2) pick r's class in F_m mod 2^(3m−1), and ε_(m−1) only writes bit 3m − 1, which picks one of that class's two representatives below 8^m.

**And yes: the forced continuation is the forward relay on r. Here's the exact formula (PROVED).** S_t is the 2-adic point that follows the prefix letters and then L forever, so after t steps it sits at the L fixed point −5. The integer r follows the same first t letters, so both go through the same affine map y ↦ (9^t·y + C)/8^t. Subtract:

> **c_t := (S_t − r)/8^t = −9^(−t)·(y_t + 5)**  (as 2-adic numbers, exactly).

Since 9^(−t) ≡ 1 mod 8, the gate value is c_t mod 8 ≡ −(y_t + 5):
- **gate passes** (c_t ≡ 0 mod 4) ⇔ y_t ≡ 3 mod 4, a free step;
- **forced switch** ε_t = 1 ⇔ c_t ≡ 4 mod 8 ⇔ y_t ≡ 7 mod 8, letter L′.

The carry automaton running up the octal digits *is* the relay, and the carry it hauls is the distance from the current image to the ghost −5, rescaled by 9^(−t). The checks:
- gate count = free-run length on 65,538/65,538 targets (cap 90), and the forced switch equals r's own letter every time;
- at the first failed gate, (gate mod 4, y_t mod 4) ∈ {(1, 2), (2, 1), (3, 0)}, exactly 3 − y_t;
- the full identity holds mod 2^120 along 2,000 random runs (verifier);
- corner counts below 8^m equal the integer counts, and are ≤ 2^m, for every K ≤ 14.

**B32P:** r = 7 < 8 (m = 1) passes every gate forever, and its forced word is all L′. Since c_t = −9^(−t)(y_t + 5) = −9^(−t)·12 there, the carry never shrinks. It just sits at the other ghost's offset, forever.

**What that means for m fixed, K → ∞.** For each m there are only 2^m candidates, and each one either fails a gate at some finite stage or passes all of them. So **K_max(m) < ∞ ⇔ no positive integer below 8^m free-runs forever.** That's exactly the open Lock 5a statement, sliced by size. The lemma doesn't settle it, but it turns every slice into a finite computation.

### 2. E1: the 2^m-candidate all-K certifier (PROVED reduction + COMPUTER-ASSISTED run to m = 36)

Your "WAIT, CHECK THAT" is correct. An r < 8^m with K ≥ m free steps must lie in F_m (2^(m−1) classes mod 2^(3m−1)), and each class has exactly two members below 8^m. So you only ever look at **2^m integers**, not 8^m. Walk all of them to the end of their runs, and

> **K_max(m) := 1 + max freerun over those 2^m integers certifies m_K ≥ 8^m for every K ≥ K_max(m), to infinity.**

The C engine builds the 2^m integers digit by digit. Lifting r by a·8^k moves the k-step image by a·9^k, and exactly two digits a keep the next step free. **m = 36 took 460 s and walked all 2^36 = 68,719,476,736 leaves** (verified by the histogram total).

| m | 8 | 10 | 12 | 16 | 20 | 24 | 28 | 30 | 33 | 34 | 36 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| max freerun below 8^m | 11 | 15 | 19 | 24 | 30 | 35 | 41 | 44 | 49 | 51 | **55** |
| K_max(m) | 12 | 16 | 20 | 25 | 31 | 36 | 42 | 45 | 50 | 52 | **56** |

(m = 1..36 in full: `raw/E1.txt`.)

- **Certified: every positive y < 8^36 = 2^108 ≈ 3.2·10³² free-runs at most 55 steps.** That's m_K ≥ 2^108 for every K ≥ 56.
- **Independent cross-check:** the certifier also hands you the exact m_K for every K whose record sits below its ceiling. That's K = 36..55, and **all 20 agree with Build 508's join**. The two engines share nothing: one walks digits forward from the bottom, the other joins top-bit windows of the cube.
- **The ratio max-freerun/log₂(ceiling) stays at 0.48–0.51 for m ≥ 14.** That's half a free step per bit, i.e. slope 2 again.
- **The gates behave like fair 2-bit locks.** Past stage m, the survivor counts go 68.7·10⁹, 17.2·10⁹, 4.29·10⁹, 1.07·10⁹, … and the pass rate per stage is **0.2500, 0.2500, 0.2500, 0.2500, 0.2500, 0.2501, 0.2502, 0.2499, 0.2502**. It only wobbles once fewer than 10⁵ survivors are left. For K ≤ m the count is exactly 2^(3m−2K) (PROVED: F_K has density 4^(−K)). So there's no visible correlation between successive gates at all. Each one eats 2 fresh bits.
- **B32P: K_max(m) = ∞ for every m tested (1..24).** 7 passes every gate up to the cap of 159 stages. If the certifier had a bug that killed eternal runs, the control would show it.

**Compared with Build 508:** the join's exact ladder reaches further (m₆₀ ≈ 2.06·10³⁵, so every y < m₆₁ coasts ≤ 60). The certifier is its forward-walking twin. It's slower per K, but it answers **all K at once** below its ceiling, with no incumbent and no pruning. That's the honest form of the "O(2^m) to infinity" claim. It isn't faster than the ladder. It's a cleaner certificate.

### 3. E2: the 2-adic series picture and the sharpest sub-lemma

**The eternal set is a 2-adic power series in q = 8/9 (PROVED).** Let K → ∞ in the cube law. A 2-adic integer free-runs forever iff it equals

> **x(ε) = −5 − (4/9)·Σ_(t≥0) ε_t·(8/9)^t**,  ε ∈ {0, 1}^∞,

where the series converges 2-adically, because |8/9|₂ = 1/8. Here's the weld you were reaching for with the 2-adic logarithm. **The very same series also converges in the real numbers** (8/9 < 1), and there its sum always lies in **[−5 − 4, −5] = [−9, −5], the hull.** So every switch word has two shadows: a 2-adic one, which is the actual eternal point, and an Archimedean one, which is always inside the hull.

**Periodic words in one line (PROVED; 400/400 checks per relay).** If ε is eventually periodic, the series is a geometric sum, so both shadows are **the same rational number**, and it lies in the hull. So no positive integer follows an eventually periodic word forever. That's 447's theorem, re-derived as "the two shadows coincide". The check: the rational sum reduced mod 2^89 equals the cube corner at K = 30, and it lies in the hull, on 400/400 random words per relay. On B32P the hull is [−5, 7], which contains 7, and that's exactly why its ghost is allowed.

**The hull lemma (OPEN, and the sharpest sub-lemma I can state).**

> *Every rational number that free-runs forever lies in the hull.*

Here's why it's the right target:
- **It implies K_max(m) < ∞ for every m.** A positive integer is a rational outside the hull.
- **It's equivalent to a rationality statement:** "if the 2-adic sum of Σ ε_t·(8/9)^t is rational, then ε is eventually periodic". (PROVED equivalence.) A rational eternal point inside the hull has a bounded orbit with a fixed denominator, so finitely many states, so it's eventually periodic. One outside the hull escapes like (9/8)^t in the reals while its denominator stays fixed.
- **Evidence:** every rational A/b with b odd ≤ 17 and |A/b| ≤ 4096 was tested (both relays). The ones that survive 150 free steps are exactly six points, all in the hull and all eventually periodic. On B₃,₂ they are −9, −77/9, −121/17, −117/17, −49/9 and −5. The 17s are the period-2 points, since 9² − 8² = 17. The /9s land on a ghost after one step. **The longest free run of any rational outside the hull is 8 steps.**

**The hull has a mirror, and the negative side is a copy (PROVED; checked K = 4..48).** The reflection y ↦ −14 − y swaps L and L′ on B₃,₂, because the offsets sum to 5 + 9 = 14 and 3 ↔ 7 mod 8. So the least negative outsider −s with K free steps is **exactly s = m_K + 14**. I found it with Build 508's join aimed at the top window of the cube, at all 45 values of K tested. The negative side gives no new information. It's the positive problem seen in a mirror centred on −7, the middle of the hull. On B32P the mirror is y ↦ 2 − y, and it sends the positive ghost 7 to −5. **The lethal ghost is literally the mirror image of the harmless one**, because B32P's hull straddles 0.

**Why the gates can't all pass, heuristically.** The carry identity says gate t reads 2 bits of −(y_t + 5)·9^(−t). Outside the hull, y_t grows like (9/8)^t in the reals while those 2 bits come out fair (0.2500 per gate, measured to 4 digits over 10⁹+ survivors). An eternal run would need infinitely many fair 2-bit coincidences. Turning "fair" into "proved" is exactly the hull lemma.

---

## Status ledger

| claim | tag |
|---|---|
| D_t/8^t ≡ 4 mod 8; switch t touches only bit 3t + 2 of octal digit t | PROVED |
| Zero-tail lemma: #{corners < 8^m} ≤ 2^m for every K > m; continuation forced, exists iff all gates pass | PROVED; checked K ≤ 14 |
| Prefix map is a bijection onto the 2^m integers < 8^m with m free steps | PROVED; checked m ≤ 12 |
| Carry identity c_t = (S_t − r)/8^t = −9^(−t)(y_t + 5); gates = free steps, forced switch = letter | PROVED; checked 65,538 targets + mod 2^120 on 2,000 runs |
| K_max(m) < ∞ ⇔ no positive integer below 8^m free-runs forever | PROVED (equivalence) |
| K_max(m) for m = 1..36; every y < 2^108 coasts ≤ 55 free steps | COMPUTER-ASSISTED |
| Certifier ladder K = 36..55 equals Build 508's join (20/20) | COMPUTER-ASSISTED |
| N_surv(m, K) = 2^(3m−2K) for K ≤ m | PROVED |
| Gate pass rate past m is 0.2500 ± 0.0002 for 9 stages (m = 36) | MEASURED |
| B32P: 7 passes every gate; K_max(m) = ∞ | PROVED (fixed point) + checked m ≤ 24 |
| Eternal set = 2-adic sums of −5 − (4/9)Σ ε_t (8/9)^t; real sums lie in [−9, −5] | PROVED |
| Eventually periodic words: both sums coincide, so they lie in the hull | PROVED; checked 400/400 × 2 relays |
| Reflection y ↦ −14 − y swaps letters; negative outsider ladder is s = m_K + 14 | PROVED; checked K = 4..48 |
| Hull lemma ⇔ rationality lemma | PROVED |
| Hull lemma (every eternal rational is in the hull) | OPEN; no counterexample with b ≤ 17, \|A/b\| ≤ 4096 |
| K_max(m) < ∞ for all m (no positive integer free-runs forever) | OPEN |

---

## Where it breaks, and the next welds

- **The carry automaton doesn't give a new obstruction. It gives a new coordinate.** The carry is −9^(−t)(y_t + 5): the distance to the ghost, rescaled 2-adically. In those coordinates the gate is "2 bits of the scaled distance are 00". On B32P the distance is pinned at 12 forever. On B₃,₂ it grows in the reals and its 2-adic digits look fair. The wall is the same as Builds 447/479/508. But now it's stated as one sentence about one series: **does Σ ε_t·(8/9)^t ever hit a rational outside the hull 2-adically?**
- **A proof route to try:** the 2-adic sum and the real sum of the same series differ by a number that has to be 0 when the word is periodic. For a rational outside the hull, the difference is a rational with a known denominator b and a real size of at least (distance to the hull). Pair that with the truncation at K terms (2-adic error 2^(−3K), real error (8/9)^K) and you get a lattice-point problem in two completions at once. That's Build 508's bi-base clamp again, but aimed at a single rational instead of a whole window.
- **Engine reach:** the certifier at m = 37 would take about 15 minutes. It isn't needed, because the join already holds the exact ladder to K = 60.
