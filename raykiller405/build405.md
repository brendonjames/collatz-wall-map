# Build 405: the 257 padding lemma holds for every k, though not for the reason the brief gave. The off-ray co-weight floor climbs from 34 to 41, and every weight-46 cell dies at L = 90, so the weight floor moves from 46 to 48

Folder: `raykiller405/` (`scripts/`, `raw/`, this file). Every statement is about counterexamples 2ⁿ ∈ 𝒞₃ with n > 8.

**Scripts:**

| Script | What it does |
|---|---|
| `p0fact405.py` | Complete factorizations of 3^L − 1 from cyclotomic pieces, every prime certified, and exact orders o_L (2^o = 1, 2^(o/p) ≠ 1 for every prime p ∣ o). |
| `cheapL405.py` | Lift cost of every L ≤ 160 against the current residue modulus. |
| `cold405.h` | New cold arithmetic, written from scratch: 192-bit Montgomery products modulo the odd part of 3^L − 1, and a base-3 digit sum by limb division by 3⁴⁰. |
| `s3test405.c`, `p0u256_405.py` | Unit test of `cold405.h` against Python. |
| `coldlift405.c` | Cold weight lifter. 2ⁿ mod 3^L − 1 = 2^v·(2^(n−v) mod odd part); [1, M] representative. |
| `hotlift405.py` | 371's hot lifter (`lift2_371.py`), copied, with plain-text input and output and `sympy` factoring of the order. |
| `pipe405.sh` | Staged cold lifting. |
| `coldsweep405.c` | Independent L = 72 co-weight sweep over all 4096 × 66,430 sub-classes. |
| `coldcow405.c` | Cold co-weight lifter (L = 72 + 78, joint over D mod 1872). |
| `e2_cow405.py` | Hot co-weight lifter (L = 72 → 78 → 48 → 54). |
| `e2_pad405.py` | The padding lemma, its checks, and the CRT audit on the joint ray. |
| `ctrl405.py` | Controls. |

**Raw:** `P0_fact.txt/.json`, `P0_cheapL.txt/.json`, `P0_u256.txt`, `REG_L78_T48.txt`, `E1_cold_L45.txt`, `E1_cold_L60.txt`, `E1_cold_pipe.txt`, `E1_hot_L60.txt`, `E2_padding.txt/.json`, `E2_coweight.txt`, `E2_coweight_cold.txt`, `E2_sweep72_TH43.txt`, `E2_coweight43_cold.txt`, `E2_coweight_hot_sweep.txt`, `CTRL.txt`, `harness.txt`.

**Synced:** `carryjump371/` (`build371.md`, all scripts, `raw/E1_lift_kept.json`, `raw/E1_lift_L78_T48.json`, `raw/E12_cold_z36.txt`), and my own `shadowray399/` for the ray.

---

## The short version

1. **Premise check, and a correction (P0, PROVED).** The brief's route to 16 ∣ n − 8 goes through "257 ∣ 3¹⁶ − 1 ∣ 3⁴⁸ − 1". That's false.
   - 3¹⁶ − 1 = 2⁶·5·17·41·193, and ord₂₅₇(3) = 256, so 257 divides 3^L − 1 only when 256 ∣ L.
   - What is true is v₂(o₄₈) = 7. The order of 2 modulo the odd part of 3⁴⁸ − 1 is 51,840 = 2⁷·3⁴·5, carried by 17, 97 and 193.
   - So on the joint ray n ≡ 8 mod lcm(o₄₈, …, o₇₈), 16 ∣ n − 8 anyway. Then 257 ∣ 2¹⁶ − 1 ∣ 2^(n−8) − 1, and the lemma goes through.

2. **The all-k padding exclusion (E2, PROVED).** For every k ≥ 0 and every D > 13 + k with 16 ∣ n − 8, the equation 2⁹(2^(n−8) − 1) = 3^(13+k)(3^(D−13−k) − 1) has no solution.
   - Your v₂ step is exactly right: v₂(3^m − 1) = 2 + v₂(m) for even m, checked for m ≤ 20,000.
   - So no top-1-padded shift of 2⁸ survives anywhere on the joint ray.
   - A brute-force check over every n in (8, 20,000], on the ray or not, finds no solution at all.

3. **The off-ray co-weight floor: 34 → 41 (E2, COMPUTER-ASSISTED, hot + cold).**
   - My own L = 72 sweep, written from scratch, covers all 272 million sub-classes and reproduces 371's histogram exactly: 9:1, 34:4, 35:6, 36:9, 37:28, 38:80, 39:136, 40:368.
   - Every off-ray sub-class at 43 or below (6,082 of them) was then lifted through L = 78.
   - After L = 78 the lowest cell sits at 41 (5 cells). The 176 cells still below 44 were pushed through L = 48 (32 lifts) and L = 54 (1558 lifts) as well, and neither moved a single minimum.
   - **So wt₃(2ⁿ) ≤ D − 41 for every n > 8 off the 2⁸ ray.**

4. **The weight floor moves from 46 to 48 (E1, COMPUTER-ASSISTED, hot + cold).**
   - L = 60 takes the 830 cells (436 million lifts) down to 2,352,090 cells at 46, which is 0.54%.
   - L = 90 then takes every one of those 2,352,090 cells through 59,225 lifts each (1.39·10¹¹ cells) and **kills all of them**. The lowest joint bound anywhere is 48 (575 residues).
   - **So wt₃(2ⁿ) ≥ 48 for every n > 8.**
   - L = 45 alone is nearly useless: 43% of its cells survive, because a 45-trit residue has digit sum 45 on average and the bar is 45. I learned that the hard way. A first staged run wrote billions of survivors and filled the scratch disk. I killed it, cleaned up, and switched to L = 90.

5. **The CRT audit on the joint ray (E2, PROVED + exact counts).**
   - The ray modulus is R = 20,891,657,312,468,484,493,311,360, which has 26 digits, v₂ = 7 and v₃ = 12.
   - **"A single e" is only half right.** With every carry count ≤ 1 the e_L do agree. But at s_up = 20 there are 18 mixed residues of D, e.g. e₇₈ = 12 with every other e_L = 0.
   - Zero carries (c = 0) pin each upper zero to z ≡ 13 + i mod 28,080 for e ≤ 6. From e = 7 on, the zero-carry patterns double at every step: 1, 1, 1, 1, 1, 1, 2, 4, 8, 16, 32, 64 for e = 1…12.
   - None of this kills the ray. Residue maps can't tell n = 8 + R from padded 2⁸. That needs the 2-adic link, which is what 399's tree is doing.

---

## P0. Arithmetic audit

### P0.1 Factorizations and orders (`raw/P0_fact.txt`)

Every 3^L − 1 for L ∈ {40, 45, 48, 54, 60, 66, 72, 78, 84, 90, 96, 108} was factored through its cyclotomic pieces Φ_d(3), d ∣ L.
- The product was checked against 3^L − 1 exactly.
- Every prime was certified: deterministic below 2⁶⁴, and by a recursive p − 1 certificate above.
- The orders o_L were computed prime by prime and then checked exactly against the odd part.

| L | o_L | 16 ∣ o_L | lift factor over 371's modulus |
|---|---|---|---|
| 45 | 12,205,809,000 | no | 28,325 |
| 48 | 51,840 | **yes (2⁷)** | 1 (already in) |
| 54 | 53,003,160 | no | 1 (already in) |
| 60 | 441,727,494,120 | no | 525,041 |
| 72 | 70,607,251,260 | no | — |
| 78 | 27,032,094,180 | no | 1 (already in) |
| 90 | 1,209,119,645,349,000 | no | 38,437,025 (59,225 after L = 60) |
| 108 | 30,769,400,156,463,619,560 | no | 551,853 |

o₇₂ and o₇₈ agree with 371. The largest prime needed is 150,094,634,909,578,633, in 3¹⁰⁸ − 1.

### P0.2 The big-number routines (`raw/P0_u256.txt`, `raw/REG_L78_T48.txt`)

- `cold405.h` against Python on 50,000 cases (random numbers up to 3¹⁰⁰ plus edge cases, and Montgomery products modulo the odd parts for L = 40…120): **0 digit-sum mismatches, 0 product mismatches.**
- Regression: the new cold lifter re-ran 371's whole stage 2 (77,725 residues × 22,607 lifts = 1.757 billion cells, 130 s on one core).
  - Its histogram matches 371's bin for bin: 46:830, 48:3328, 50:10627, …, 62:3.
  - The 830 surviving (bound, class, n) triples are **identical** to 371's.
- One trap from 371 is designed out. This engine never splits a residue into a 64-bit high half, so the s3-split overflow that hit 371's first cold run can't happen here.

### P0.3 Where the cheap moduli are (`raw/P0_cheapL.txt`)

The 830 cells all sit in two classes, c = 32076 and c = 606692. Both have K of weight 3, so killing a cell needs a residue digit sum ≥ 45.
- Small L can't do it: their digit sum is at most 2L.
- The useful moduli are L ≥ 60, where a random residue has mean digit sum L.
- The survival rate is about P(S₃ ≤ 43). That's 0.5% at L = 60, 40% at L = 45, and about 10⁻⁹ at L = 90.

---

## E1. The weight floor (`raw/E1_cold_pipe.txt`)

| stage | cells in | lifts each | cells | min bound | survivors at 46 |
|---|---|---|---|---|---|
| 371 (L ≤ 78) | — | — | 1.76·10⁹ | 46 | 830 |
| + L = 60 | 830 | 525,041 | 435,784,030 | 46 | **2,352,090** (0.54%) |
| + L = 45 alone (for scale) | 830 | 28,325 | 23,509,750 | 46 | 10,045,424 (43%) |
| + L = 90 on the L = 60 survivors | 2,352,090 | 59,225 | 1.393·10¹¹ | 48 | **0** |

Per-residue minimum after L = 90 (`raw/E1_cold_pipe.txt`): 48:575, 50:2235, 52:10,518, 54:34,534, 56:133,289, 58:371,445, 60:813,412, 62:821,085, 64:163,840, 66:1157. The 2000-residue sample predicted it (zero survivors, minimum 52), but the full run is the certificate: every one of the 2,352,090 cells, all 59,225 lifts, two threads, a little under three hours.

What is left at 48 is 371's 3,328 cells (never touched here, they were already at 48) plus these 575 new residues. Those are the next target.

**Hot side (`raw/E1_hot_L60.txt`).** `hotlift405.py` (371's lifter) on the same 830 cells at L = 60 gives the identical 2,352,090 survivors (sorted md5 87d653f99391d64a5575438c68b81d95), in 357 s. At L = 90 hot and cold agree on the 2000-residue sample (same histogram 52:6 … 64:167, zero survivors; `raw/E1_L90_sample_*.txt`). The full L = 90 run is cold only.

---

## E2. The 2⁸ shadow ray and the off-ray co-weight

### E2.1 The off-ray co-weight floor (`raw/E2_sweep72_TH43.txt`, `raw/E2_coweight*.txt`)

**The sweep.** `coldsweep405.c` was written from scratch. It builds its own class list (4096 classes c < 2·3¹², with 2^c mod 3¹³ in {0,1} digits), its own stepping (Montgomery, ×2^g per sub-class) and its own Q_e table. It printed every sub-class with L = 72 co-weight bound ≤ 43. It took 22 minutes on one core.

| bound | 9 | 34 | 35 | 36 | 37 | 38 | 39 | 40 | 41 | 42 | 43 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sub-classes (mine) | 1 | 4 | 6 | 9 | 28 | 80 | 136 | 368 | 738 | 1567 | 3146 |
| 371 | 1 | 4 | 6 | 9 | 28 | 80 | 136 | 368 | — | — | — |

The 9 is the 2⁸ shadow (c = 8, t = 0), as before.

**The lift.** Every one of the 6,082 off-ray sub-classes at ≤ 43 was split by n mod lcm(o₇₂, o₇₈) (22,607 lifts). The joint bound is the min over D mod 1872 of the max of the two maps.

| joint bound after L = 78 | 41 | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 | 51 to 54 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| cells | 5 | 34 | 137 | 239 | 608 | 879 | 1126 | 1131 | 948 | 530 | 445 |

- The five cells at 41 are (c, t) = (388950, 8146), (388950, 22135), (396596, 56606), (841994, 13596) and (871154, 32867). Their L = 72 bounds were 40, 41, 41, 41 and 38, so L = 78 bought them 0 to 3 trits.
- Every sub-class that wasn't lifted already has an L = 72 bound ≥ 44 on its own.
- **So the off-ray co-weight floor is 41.**
- L = 48 and 54 don't help here. Their orders add only 32 and 1558 new lifts, and the folded residues barely change.
- The next co-weight modulus has to bring a new order, like L = 60 or 90. Either one also stretches the D-period from 1,872 to 9,360.

**Hot vs cold.**
- The 19 cells at 34…36 were lifted by both engines. Every per-cell minimum agrees: 45, 47, 45, 45, 46, 47, 44, 44, 48, 46, 45, 47, 45, 46, 50, 48, 42, 47, 47.
- The hot lifter also ran all 127 cells at 37…38 and a random 60 of the cells at 39…43. On every one of those 187 cells, the minimum after L = 78 equals the cold engine's (0 mismatches). On the 176 stragglers, the hot run's L = 78 stage also matches cold on every cell. That's 363 cells cross-checked with no disagreement.

### E2.2 The all-k padding exclusion (`raw/E2_padding.txt`; PROVED)

**Lemma.** Let n > 8 with 16 ∣ n − 8, and let k ≥ 0, D > 13 + k. Then 2⁹(2^(n−8) − 1) ≠ 3^(13+k)(3^(D−13−k) − 1).

*Proof.*
1. Put m = D − 13 − k ≥ 1.
2. On the left, 2^(n−8) − 1 is odd, so v₂ = 9.
3. On the right, v₂(3^m − 1) is 1 for odd m and 2 + v₂(m) for even m. So m is even with v₂(m) = 7.
4. Since 16 ∣ n − 8, 2¹⁶ − 1 = 3·5·17·257 divides 2^(n−8) − 1. So 257 divides the right side. It doesn't divide 3^(13+k), so 257 ∣ 3^m − 1.
5. ord₂₅₇(3) = 256, so 256 ∣ m and v₂(m) ≥ 8. Contradiction. ∎

**Where 16 ∣ n − 8 comes from.** Not from 257 ∣ 3⁴⁸ − 1, which is false. It comes from 2⁷ ∣ o₄₈ = 51,840: the ray is n ≡ 8 mod o₄₈, so 128 ∣ n − 8.

**Meaning.** The configuration "2⁸ low, then k upper zeros, then all ones to the top" is dead for every k, on the whole joint ray. The true 2⁸ escapes it because 2^(n−8) − 1 = 0. 371's e = 0 cell was the case k = 0.

### E2.3 The CRT audit on the joint ray (`raw/E2_padding.txt`; PROVED / exact)

- On the ray, 2ⁿ ≡ 256 modulo every 3^L − 1 with L ∈ 𝓛 = {48, 54, 60, 72, 78}, so A_L = 0.
- Carry-drop gives s_up = e_L + 2c_L, where e_L = D − 13 mod 2L and c_L is the number of base-3 carries in folding Σ3^z mod 3^L − 1. This uses S₃(Q_e) = e for e < 2L, since Q_e's folded digits are 1s and 2s with no carry.
- Λ = lcm(2L) = 56,160 and lcm(L) = 28,080.

**Single e?** I enumerated D − 13 mod 56,160 with every e_L ≤ S:

| S (s_up bound) | admissible D residues | single common e | mixed |
|---|---|---|---|
| 10 | 11 | 11 | 0 |
| 20 | 39 | 21 | 18 |
| 30 | 125 | 31 | 94 |

So the brief's "single e" fails as soon as different L may carry different numbers of carries. Example: D − 13 ≡ 12,960 gives e₇₈ = 12 and e_L = 0 for the rest, which is fine with s_up = 12, c₇₈ = 0 and c_L = 6 elsewhere.

Restricted to c_L ≤ 1 for every L, only two patterns survive at every s_up ≤ 30: all zero, or all one. That's where a single e is right.

**c = 0.**
- For every L, z ↦ z mod L must be a bijection from Z_up onto {13, …, 12 + e}.
- The CRT window W_e = {z mod 28,080 : every z mod L ∈ [13, 12+e]} has exactly e elements for e ≤ 6, so Z_up ≡ {13, …, 12+e} mod 28,080.
- At e = 7, two extra residues appear (|W_e| = 9), and the number of bijective patterns goes 1, 1, 1, 1, 1, 1, 2, 4, 8, 16, 32, 64 for e = 1…12.

**c = 1.** One carry at every L means s_up = e + 2 at every L. This is the same window structure shifted, with one triple of equal residues folding to one digit.

**The 3-adic link.** On the ray, v₃(2^(n−8) − 1) = 1 + v₃(n − 8) = 13 + v₃((n−8)/R). Also v₃(2ⁿ − 256) = 13 + (length of the run 13, 14, … inside Z_up). So Z_up contains exactly the run {13, …, 12 + v₃((n−8)/R)} and misses the next trit. That's a forced shape, not a kill.

**Minimum n on the joint ray:** 8 + R = 20,891,657,312,468,484,493,311,368, so D ≈ 1.318·10²⁵ trits. With ≤ 30 upper zeros among 10²⁵ positions, residue maps are blind here. The tool that isn't blind is the exact 2-adic/3-adic split tree, which is 399's. Status: 399's co-weight 11 tree finished after this build's runs, with 41 certificates and 0 open, and the coverage walk is COMPLETE against both tails. So wt₃(2ⁿ) ≤ D − 12 for every n > 8 (COMPUTER-ASSISTED, addendum in `shadowray399/build399.md`). The ray past co-weight 12 is still OPEN.

---

## Controls (`raw/CTRL.txt`)

| control | result |
|---|---|
| Planted {0,1} numbers, L = 45, 60, 90 (4000 each) | weight bound never above the true weight: 0 violations (1009 / 1290 / 1879 equalities) ✓ |
| Zero-residue plants (K + 3¹³(3^(2L) − 1)/2), L = 60, 90, K = 256, 4, 1 | true weight = wt(K) + 2L exactly (124, 122, 121; 184, 182, 181) ✓ |
| True 2⁸ | 2^(n−8) − 1 = 0: escapes the lemma, weight 4, D = 6 ✓ |
| Padded 2⁸ | the shadow of every residue map (2⁸ mod 3^L − 1 = 256 for L ≥ 6) ✓ |
| Base-4 control | 4^m under the base-4 carry-drop map: floor 1, no false floor ✓ |
| Base-5 padding equation, 2⁹(2^k − 1) = 5^a(5^m − 1) | no solutions in range ✓ |
| Cold weight lifter vs 371 (1.757 billion cells) | identical histogram, identical 830 survivors ✓ |
| Cold sweep vs 371 (272 million sub-classes) | identical histogram 9…40 ✓ |
| Hot vs cold co-weight lifts | identical per-cell minima ✓ |
| `cold405.h` unit test (50,000) | 0 mismatches ✓ |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** ✓ |

---

## Status ledger

| Statement | Tag |
|---|---|
| 257 ∤ 3¹⁶ − 1; ord₂₅₇(3) = 256; 2⁷ ∣ o₄₈, so 16 ∣ n − 8 on the joint ray | PROVED |
| All-k padding exclusion on the joint ray | PROVED |
| No solution of 2ⁿ − 256 = 3^(13+k)(3^m − 1)/2 for 8 < n ≤ 20,000 | COMPUTER-ASSISTED |
| **Off-ray co-weight floor 41 (wt₃(2ⁿ) ≤ D − 41 off the 2⁸ ray)** | **COMPUTER-ASSISTED** (cold sweep + cold lift; hot lift on all cells ≤ 38 and a sample above) |
| **Weight floor 48 (every weight-46 cell dead at L = 90)** | **COMPUTER-ASSISTED** (cold; hot = cold at L = 60 and on the L = 90 sample) |
| "Single e" on the ray | FALSE in general; TRUE when every c_L ≤ 1 |
| Zero-carry pattern counts 1…64 (e ≤ 12) | PROVED (exhaustive) |
| wt₃(2ⁿ) ≤ D − 12 for all n > 8 (399's tree) | COMPUTER-ASSISTED |
| The joint ray past co-weight 12 | OPEN |

## Audit 269 placement

| Result | Tag | Bucket | Window | Moves the empty cell? |
|---|---|---|---|---|
| 257 route corrected; padding lemma for all k | PROVED | A | all k | No |
| Co-weight 34 → 41 off the ray | COMPUTER-ASSISTED | D | all n > 8 off one ray | No |
| Weight 46 → 48 | COMPUTER-ASSISTED | D | all n > 8 | No |
| CRT structure of zero-carry classes | PROVED | A | — | No |

## The #406 scoreboard after 405

| axis | after 371 | after 405 |
|---|---|---|
| weight floor | ≥ 46 | **≥ 48** |
| co-weight, off the 2⁸ ray | ≤ D − 34 | **≤ D − 41** |
| co-weight, on the ray | ≤ D − 11 (368) | **≤ D − 12** (399's tree, now complete, holds for every n > 8) |
| padded-2⁸ configurations on the ray | k = 0 dead | **every k dead** |

## What I'd weld next

1. **Lift the 48s.** 371's 3,328 cells plus the 575 new residues at 48 are about 3,900 cells. That is tiny next to what L = 90 just ate. Run them through L = 90 (the 3,328) and then the next cheap modulus from `raw/P0_cheapL.txt` for everything. If the pattern holds, 48 → 50 costs minutes, not hours.
2. **Push the five 41s off the ray.** The co-weight floor is held up by 5 cells at 41 and 34 at 42. L = 90 on the co-weight side (the same cold engine, co-weight mode) is the obvious next lift.
3. **Co-weight 12 on the ray.** 399's tree closed s = 11, with 6481 doing the mid-leaf killing again. If 6481 keeps that role at s = 12, the leaf tree scales roughly linearly and s = 12 is just CPU (about five hours at s = 11). Or weld 399's cone to the tree: with the zeros pinned to tiny classes, a lens on the two-term exponential equation could kill the ray outright.
