# Build 357: two-bit `#406` at weights 6 and 9, closed for every exponent pair

**Headline.** No 2^i + 2^j (i < j) has ternary digit sum 6, and none has ternary digit sum 9. Both hold for every exponent pair. **COMPUTER-ASSISTED.**

- **Weight 6.** The new engine empties every class with i ≥ 9. Build 331 already covered i ≤ 300 for all j, so the two ranges overlap on 9 ≤ i ≤ 300 and leave no gap.
- **Weight 9.** An odd weight forces i = 0 (318, PROVED). The engine empties every class with j ≥ 9, and the exact census covers j ≤ 600.
- **Speed.** Python with numpy, no C needed:
  - weight 6 main: 3 s; weight 6 tail: 20 s;
  - weight 9 main: 0.6 s; weight 9 tail: 5.6 s.
  - The brief's 3·10^12-probe wall came down because of three changes: stage 1 at period 36, a meet-in-the-middle that runs one pass over each survivor's own lifts instead of rescanning a full table, and (at weight 9) a 3-adic digit filter that kills about 91% of the classes before any table is built.
- **Bonus: weight 8.** The 3-power tail is now empty for i ≥ 7. The main side is held up by exactly two digit-2 ghost families (written out below), and their relaxed twins are still alive at period 1,990,656. Weight 8 stays **OPEN**, but we now know exactly what blocks it.

Folder: `twobit69_357/` (`scripts/`, `raw/`). Engine: `scripts/tb357.py`, driver: `scripts/run357.py`, controls: `scripts/ctrl357.py`, `scripts/brute357.py`, `scripts/p0_357.py`, prime clocks: `scripts/clocks357.py`.

---

## 0. The machine, from the ground up

The equation is 2^i + 2^j = 3^(x_1) + … + 3^(x_w), with i < j. Pull out the common factor. Set m = j − i, so that 2^i·(1 + 2^m) is the left side. Let a1 = v3(1 + 2^m), the number of times 3 divides it, and set Q = (1 + 2^m)/3^a1. The smallest power of 3 on the right has to be exactly 3^a1, so after dividing by it we get

  **Q · 2^i = 1 + 3^(y_1) + … + 3^(y_(w−1))**, with y_r ≥ 0.

This means w − 1 free exponents (5 at weight 6, 8 at weight 9) chase one fixed left-hand side. The engine never fixes the exponents themselves. It works modulo a period L and treats the free exponents as a multiset of residues mod L. That is the "relaxed" problem, and it is weaker than the real one in two ways:

1. **Mod an odd prime p.** A prime is "on the board" at level (L, C2) only when its 3-clock (the order of 3 mod p) divides L and its 2-clock (the order of 2 mod p) divides C2. Once that holds, 3^y mod p depends only on y mod L, and Q·2^i mod p depends only on the class of (m, a1, i) mod C2. So each prime turns into a linear condition on residues.
2. **Mod 2^N.** The right side is 1 + (sum of powers of 3). Its low N bits depend only on the exponents mod 2^(N−2), and 2^(N−2) divides L whenever N = 2 + v2(L). The left side Q·2^i is 0 mod 2^N as soon as i ≥ N. So for i ≥ N the 2-adic check is exact, and it says "the residue sum is ≡ 0 mod 2^N". At weight 9 we have i = 0, so the same check uses m ≥ N instead.
3. **Mod 3^5 (the leaf).** The right side is 1 + T with T a sum of powers of 3. Its low five ternary digits are fixed by how many exponents sit at each residue 0..4, provided we treat those few exponents exactly. At weights 4 and 6 the left side Q·2^i mod 243 then pins i mod 162, because 2 generates the units mod 243, so a discrete log of 2 mod 243 turns the leaf into "i ≡ something mod 162". At weight 9, i = 0 is fixed, so nothing is pinned. Instead the leaf becomes a **filter**: the ternary digits of Q mod 243 must already be 0 or 1 in the positions that the low exponents can reach.

A class dies when no multiset of residues satisfies every prime, the 2-adic test and the leaf at the same time. If a real solution exists with i ≥ N (or m ≥ N at weight 9), its residues satisfy every condition at every level. So **an empty level is a proof that there is no solution in that range**. Every step is exact integer arithmetic. No bound is imported from outside.

**The classes.**
- **Main** (a1 ≤ 5): the class is m mod lcm(C2, 2·3^(4+a1)). The factor 3^(4+a1) is there so that a1 is constant on the class and Q mod 243 is determined.
- **Tail** (a1 ≥ 6, so 3^5 | 1 + 2^m and m = 3^(a1−1)·u with u coprime to 6): the class is (a1 mod Ma, u mod Mu). It rests on one lemma, checked in P0: **Q mod 3^5 = 154·u mod 243**. The constant 154 is the same for every a1 ≥ 6, because the higher 3-power layers cancel when you expand (1 + 2^m)/3^a1 term by term.

**The level chain** (L, C2), with the primes each level adds:
- (36, 36): 5, 7, 13, 19, 37, 73, and the 2-adic test mod 2^4. CRT modulus R = 373,602,320.
- (144, 144): 17, 97, 577; N = 6.
- (288, 288): 193.
- (864, 288): 109, 433.
- (2592, 2592): 163, 1297, 2593, 3889.
- (7776, 7776): 487.
- Then the tower 7776·2^s:
  - s = 1: 1153, 3457, 10369, 331777;
  - s = 2: 769, 1990657;
  - s = 3: 257;
  - s = 4: 18433;
  - s = 6: 12289, 147457, 995329.

The meet-in-the-middle key packs the primes into one CRT modulus capped at 2^62. Primes beyond the cap are checked one candidate at a time after the match.

**What a lift does.** A survivor at level L carries a multiset of residues mod L. At level L' = kL, each residue r splits into the k lifts r, r + L, …, r + (k−1)L. The engine does **not** rebuild the full multiset table at L'. It runs a meet-in-the-middle only over that survivor's own lift choices: two halves, each a product of per-exponent lift options, keyed on the new primes. That is why the lifts take seconds where Build 331's scan took hours.

---

## P0. Premise checks (`raw/P0.txt`, `raw/P0_clocks.txt`)

| Check | Result | Tag |
|---|---|---|
| **P0.1a** Tail lemma: Q mod 3^5 = 154·u for a1 ≥ 6, on 5,000 random (a1, u) pairs | 0 mismatches | PROVED (algebra) + MEASURED (spot check) |
| **P0.1a** The brief's claim "m mod 36 depends on u mod 4 alone" | **False as stated.** It depends on (a1 mod 2, u mod 4): (even, 1) → 27, (even, 3) → 9, (odd, 1) → 9, (odd, 3) → 27. The reason is 3^(a1−1) mod 36, which alternates between 9 and 27. The fix costs nothing: the class keeps a1 mod 2 | PROVED |
| **P0.1a** Stage-1 tail class count | **11,664 = 36 × 324**, against the brief's 31,104. At period 36 the 2-adic side needs only a1 mod 4 (3^(−a1) mod 16), not a1 mod 32, so the a1 axis is 36 long, not 288 | COMPUTER-ASSISTED |
| **P0.1b** Engine class arithmetic (m mod M, a1 mod M, Q mod p, Q mod 243, Q mod 2^N) against exact big integers, weights 6 and 9, every level | 0 mismatches in 37,440 checks | COMPUTER-ASSISTED |
| **P0.2** Shadow census: every 0 ≤ i < j ≤ 600 with S3(2^i + 2^j) ≤ 9 | 97 pairs. Those whose ternary digits are all 0 or 1: weight 1 {3, 9}; weight 2 {10, 12, 36}; weight 4 {40, 768, 1056, 2304}. **None at weights 6, 8 or 9** | COMPUTER-ASSISTED |
| Prime clocks below 3·10^6 with 3-clock and 2-clock both of the form 2^a·3^b | 33 primes | COMPUTER-ASSISTED |
| Brief's coset primes: 757 (2-clock 756, 3-clock 9) and 530713 (2-clock 66339, 3-clock 36) | Both clock claims confirmed. Not needed: weight 9 closed before they would come on the board | COMPUTER-ASSISTED |

Two corrections to the brief, and neither one hurts. The m mod 36 rule needs a1 mod 2 as well as u mod 4. The stage-1 tail is 11,664 classes, which is smaller than the brief's count, not larger.

---

## E1. Weight 6: empty for every (i, j)

The equation is Q·2^i = 1 + five powers of 3, valid for i ≥ N.

| Part | Stage 1 (L = 36) | Lift chain | Ends | Time |
|---|---|---|---|---|
| Main (a1 ≤ 5) | 1,782 classes, 57,024 queries, 1,350 relaxed survivors | 36 → 144 → … → 31104 | **0 at level 7 (L = 31104, N = 9)** | 3.0 s |
| Tail (a1 ≥ 6) | 11,664 classes, 373,248 queries, 1,854 survivors | 36 → 144 → 288 → 864 → 2592 | **0 at level 4 (L = 2592, N = 7)** | 20.4 s |
| Cold ordering, main (36 → 108 → 324 → 1296 → …) | same stage 1 | different primes in a different order | **0 at level 7** | 2.7 s |
| Cold ordering, tail | same stage 1 | | **0 at level 3 (L = 1296, N = 6)** | 51.4 s |

The deepest N reached before the board empties is 9. So the engine certifies **no weight-6 solution with i ≥ 9**. Build 331's sweep certifies **no weight-6 solution with i ≤ 300**, for all j. The two ranges overlap on 9..300.

> **wt3(2^i + 2^j) = 6 has no solution with 0 ≤ i < j.** COMPUTER-ASSISTED (357 + 331).

The brief's diagonal question (m = 0) is not a two-bit pair: it is a single power 2^(i+1), so it is outside the problem. The classes with m ≡ 0 mod L, meaning large gaps that are multiples of the period, are inside the main fold and die along with everything else.

**What died where.** The weight-6 relaxed anchors that exist in the data are all relaxed identities with repeated exponents, not real solutions:
- 2^6 + 2^15 = 32832 (relative exponents [5, 5, 5, 5, 5]) leaves at level 2.
- 2^7 + 2^15 = 32896 ([2, 4, 8, 8, 9]) leaves at level 6.
- 2^8 + 2^17 = 131328 ([1, 5, 5, 7, 7]) leaves at level 7.

Each one is present while N ≤ i and gone right after (see Controls). That is the behaviour a sound engine should show: a relaxed identity lives exactly as long as its own i stays above the 2-adic depth.

---

## E2. Weight 9: empty for every (i, j)

Odd weight forces i = 0 (318). The equation becomes Q = 1 + eight powers of 3, with Q = (1 + 2^j)/3^a1. The leaf can't pin anything because there is no i to pin. Instead it filters: **the ternary digits of Q mod 243 must be 0 or 1 wherever a low exponent can land.** That one filter cuts the main classes from 1,782 to 160 queries and the tail from 11,664 classes to 1,152 queries, about 91% gone before any table is built.

| Part | Stage 1 | Ends | Time |
|---|---|---|---|
| Main | 160 queries, 41 survivors | **0 at level 7 (N = 9)** | 0.6 s |
| Tail | 1,152 queries, 163 survivors | **0 at level 4 (L = 2592, N = 7)** | 5.6 s |
| Cold, base ordering, main | | **0 at level 7** | 2.5 s |
| Cold, weight-9 ordering (36 → 72 → 144 → 432 → 864 → 2592 → 7776), main | | **0 at level 8** | 0.6 s |
| Cold, weight-9 ordering, tail | | **0 at level 5** | 6.1 s |

One cold ordering blew up. The tail run on the weight-6 cold chain (36 → 108 → 324 …) reached 409k states at 108/324 and I killed it. Its record is kept as `raw/COLD_w9_tail.txt` (partial). The failure was informative: with eight free exponents, lifting by 3 before lifting by 2 multiplies the states by 3^8 per step before the 2-adic test can bite. The weight-9 ordering lifts by 2 first and closes in 6 s. **MEASURED.**

The 2-adic test at weight 9 is exact for m = j ≥ N. The deepest N used is 9, and the census (all j ≤ 600) shows no weight-9 value.

> **wt3(1 + 2^j) = 9 has no solution**, and with the odd-weight pin, **wt3(2^i + 2^j) = 9 has none for any i < j.** COMPUTER-ASSISTED (357 + 318).

**Odd anchors that might have blocked it.** The brief asked about digit-2 relaxed identities like 1 + 2^7 = 129 (S3 = 5) and 1 + 2^9 = 513 (S3 = 3). The anchor scan over all j ≤ 200 found **0 relaxed weight-9 anchors** with exact low digits. Nothing odd stood in the way.

---

## Controls (the lethal gauntlet)

| Control | Result |
|---|---|
| **Weight-4 regression** (`raw/E_w4_regression.txt`, `raw/E_w4_level5_classes.txt`). 13,446 classes, 403,380 queries, 657 stage-1 survivors | At period 7776 (N = 7) the survivors are **exactly Build 331's classes**: m ≡ 0 (i ≡ 7), m ≡ ±1 (i ≡ 8, 9), m ≡ ±3 (i ≡ 8, 11), m ≡ ±9 ghosts (9 each here against 21 in 331, because the new stage 1 prunes harder). **All die by level 7 (N = 9).** Recovered |
| **Anchor tracking, weight 4** (`raw/CTRL_anchors_w4.txt`) | 768 and 2304 present through level 6 and gone at level 7 (N = 9 > i = 8). 1056 leaves at level 1 (N = 6 > 5). 32832 leaves at level 2 (N = 7 > 6). **All sound** |
| **Anchor tracking, weight 6** (j ≤ 60) and **weight 9** (j ≤ 200) | 3 weight-6 relaxed anchors, all sound (above). 0 weight-9 anchors |
| **Lower anchors 3, 9, 10, 12, 36, 40** | These have i ≤ 5, so they sit below every N the engine uses (N ≥ 4 at stage 1, rising to 9). They are covered by the census, which lists them exactly |
| **Planted weight-6** (`raw/CTRL_plant.txt`): 4 synthetic Q values that have a real 6-term solution with i0 = 24–25 and exponents up to 1.15·10^7 | **4/4 present at all 13 levels (0..12)**, 32 survivors each at the end |
| **Planted weight-9**: 4 synthetic tail solutions with a1 = 15, 28, 59, 39 and exponents up to 1.44·10^7 | **4/4 present at all 13 levels**, 32–128 survivors at the end |
| **Brute force against meet-in-the-middle** (`raw/CTRL_brute.txt`) | 122 stage-1 queries (71 hits): 0 mismatches. Lifts: 40 + 40 survivors re-enumerated directly (24 and 40 children), engine agrees: **0 mismatches** |
| **Cold stage ordering** | Agrees everywhere it finishes (E1, E2 tables) |
| **Base-4 refusal** (`raw/CTRL_base4.txt`) | **Refused loudly.** 2 has no inverse mod 4, so the pin 2^i = (1 + T)/Q mod 4^5 can't be formed. The census shows why that is right: 4^a + 4^b always has base-4 digits in {0, 1} |
| `blindspot_harness.py --selftest` (`raw/CTRL_harness_selftest.txt`) | **SELFTEST PASSED** |

The planted controls are the important ones. They prove the machine does not lose a real solution that sits deep in the tower: exponents around ten million, at the largest i and a1 values tried, carried through every prime and every lift. Together with the anchors, which die exactly when the 2-adic depth passes their own i, these controls are what make an empty level trustworthy.

---

## Bonus: weight 8, pushed until it showed what blocks it

Same engine with seven free exponents, i ≥ N.

| Part | Stage 1 | Ends | Time |
|---|---|---|---|
| Tail (a1 ≥ 6) | 11,664 classes, 373,248 queries, **21,546** survivors | 225,360 states at level 3, then **0 at level 4 (L = 2592, N = 7)** | 273 s |
| Main (a1 ≤ 5) | 1,782 classes, 57,024 queries, 6,741 survivors | 4 classes alive at level 7, **102,400 states at level 13 (L = 1,990,656, N = 15)** | 53 s |

So the **weight-8 tail is empty for i ≥ 7. COMPUTER-ASSISTED.**

The main side won't die, and the reason is concrete. Both surviving families are **digit-2 ghosts**: identities where one power of 3 appears twice. The relaxed problem can't tell a doubled exponent from two different ones, and these hold exactly over the integers:

- **65·2^23 = 2^23 + 2^29 = 1 + 3^4 + 3^5 + 3^6 + 2·3^15 + 3^17 + 3^18.** Here i = 23 and m = 6 (and the mirrored class m = −6).
- **683·2^15 = 1 + 3^5 + 3^6 + 3^10 + 2·3^13 + 3^14 + 3^15**, and 2^15 + 2^26 = 3 · 683·2^15. Here i = 15 and m = ±11.

Both are verified with exact integers. Each one has total S3 = 8 with a 2 in its digits, so it isn't a weight-8 two-bit value. The engine sees them as legitimate residue multisets at every level, and their relaxed twins (same residues, shifted by the period) keep breeding as the tower grows. That is why there are 102,400 states at N = 15.

**Why this is the real wall.** A ghost with i = 23 can only be killed by the 2-adic test once N > 23, which needs v2(L) ≥ 22, a period of at least 7776·2^17. The breeding twins rule that out. The ghost has to be killed by a test that sees **repeated exponents**, not by a bigger modulus. The natural next tool is a 3-adic carry check at the ghost's own exponent: 2·3^15 carries into 3^16, and a real solution needs a 0 or 1 digit there. Weight 8 stays **OPEN**. The obstruction is two named families, not compute.

---

## Two-bit `#406` by ternary weight, after Build 357

| weight | solutions | status |
|---|---|---|
| 1 | {3, 9} | PROVED (318) |
| 2 | {10, 12, 36} | PROVED, all exponents (320) |
| 3, 5, 7 | none | COMPUTER-ASSISTED, all j (318) |
| 4 | {40, 768, 1056, 2304} | COMPUTER-ASSISTED, all (i, j) (331 + 318); **regression-recovered here** |
| **6** | **none** | **COMPUTER-ASSISTED, all (i, j) (357 for i ≥ 9 + 331 for i ≤ 300)** |
| 8 | none for j ≤ 10^5 | **tail (a1 ≥ 6) empty for i ≥ 7** (357); main blocked by two digit-2 ghost families (i = 23, m = ±6; i = 15, m = ±11); OPEN |
| **9** | **none** | **COMPUTER-ASSISTED, all (i, j) (357 for j ≥ 9 + census j ≤ 600 + odd ⇒ i = 0 from 318)** |

Weights 1 through 9 are now closed **except weight 8**.

---

## Audit 269 placement

| Finding | Tag | Bucket |
|---|---|---|
| Tail lemma Q mod 3^5 = 154·u (a1 ≥ 6) | PROVED (+ 5,000-pair spot check) | A |
| m mod 36 on the tail depends on (a1 mod 2, u mod 4): brief corrected | PROVED | A |
| Stage-1 tail count 11,664 (brief: 31,104) | COMPUTER-ASSISTED | D |
| Engine class arithmetic matches exact integers (37,440 checks) | COMPUTER-ASSISTED | control |
| Census j ≤ 600: {0,1}-digit two-bit values at weights 1, 2, 4 only | COMPUTER-ASSISTED | D |
| **Weight 6 empty for i ≥ 9; with 331, empty for all (i, j)** | **COMPUTER-ASSISTED** | **D** |
| **Weight 9 empty for j ≥ 9; with census and 318, empty for all (i, j)** | **COMPUTER-ASSISTED** | **D** |
| Weight-4 regression reproduces 331's survivor classes and kills them by N = 9 | COMPUTER-ASSISTED | control |
| Anchors, planted controls, brute force, cold orderings, base-4 refusal, harness selftest | COMPUTER-ASSISTED | control |
| 3-adic digit filter removes about 91% of weight-9 classes | MEASURED | C |
| Lift-by-3-first ordering blows up at weight 9 (409k states); lift-by-2-first closes | MEASURED | C |
| Weight-8 tail empty for i ≥ 7 | COMPUTER-ASSISTED | D |
| Two digit-2 ghost families block weight-8 main (exact identities) | PROVED (exact arithmetic) | A |
| Repeated-exponent ghosts can't be killed by enlarging the period (twins breed); a carry-aware test is needed | HEURISTIC | B |
| Weight 8 overall | OPEN | — |

---

## Standing benchmarks after Build 357

- **Two-bit `#406`:** weights 1–7 and 9 are closed for every exponent pair. Weight 4 is {40, 768, 1056, 2304}, and weights 3, 5, 6, 7 and 9 are empty. Weight 8 is the only open weight up to 9: its tail is closed for i ≥ 7, and its main side is blocked by exactly two digit-2 ghost families.
- **The engine:** with stage 1 at period 36 and a meet-in-the-middle over each survivor's own lifts, weight 6 closes in 23 s and weight 9 in under 7 s, all in Python and numpy. The brief's projected 3·10^12 probes never happen.
- **What blocks higher weights** is no longer compute. It is ghosts with repeated exponents, which no amount of extra period can kill.
