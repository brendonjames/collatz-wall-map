# Build 371: the zero residue was the whole story. wt₃(2ⁿ) ≥ 46 for every n > 8, and the mirror map pushes the co-weight to D − 34 everywhere except one ray of shadow 2⁸s

Folder: `carryjump371/` (`scripts/`, `raw/`, this file). Every statement is about counterexamples 2ⁿ ∈ 𝒞₃ with n > 8.

**Scripts:**

| Script | What it does |
|---|---|
| `hot_nodemap371.py` | 341's `nodemap341.py` with the one-line fix (and a dump of every sub-class with bound ≤ 46). Uses `lib341.py`, copied. |
| `cold_setup371.py`, `cold371.c` | The independent cold engine, written from scratch: its own class enumeration, its own order check with plain `pow`, 128-bit arithmetic, its own digit sums. It computes the weight map **and** the mirror co-weight map in one pass. |
| `lift371.py`, `lift2_371.py` | Hot lifts of the low sub-classes through L = 18, 24, 36, 48, 54, then L = 78. |
| `coldlift371.c` | Cold re-run of the same lifts in C, from scratch. |
| `p0_371.py` | P0: the multiple lemma, the power-of-2 classes, the anchors, the zero-residue plant, 2000 planted c·2ⁿ. |
| `degen371.py` | The order closure that kills the one degenerate co-weight cell. |
| `shadow371.py` | Thins the 2⁸ shadow sub-class with L = 78. |
| `ctrl371.py` | Co-weight plants, padded 2⁸, relaxed anchors, base-4 control. |

**Raw (`raw/`):** `P0.txt`, `E1_hot.log`, `E1_hot_nodemap72.json/.txt`, `E12_cold.txt` (cold weight + co-weight map), `E1_lift.txt`, `E1_lift_kept.json`, `E1_lift78_T42/44/46/48.txt`, `E1_coldlift.txt`, `E2_degenerate.txt`, `E2_shadow78.txt`, `CTRL371.txt`, `harness.txt`.

**Synced:** `cyclotail341/` (`build341.md`, `lib341.py`, `nodemap341.py`, `class8_341.py`, `anchor341.py`, `raw/E2_nodemap72.json`, `raw/E2_class8.txt`, `raw/P0_factorizations.json`), `floors338/build338.md`, `floors368/build368.md`, and `harness294/MASTER_BRIEF_278_370.md` (the newest brief on disk).

---

## The short version

1. **You found it exactly (P0, PROVED).** `nodemap341.py` line 26 reads `s = 0 if Y == 0 else s3(Y)`, and `class8_341.py` does the same. A zero residue was read as "the rest is empty". But on every class, N′ = 2ⁿ − K_c > 0 for every n > 8, so by 341's own carry-drop lemma the representative of a multiple of 3^L − 1 is 3^L − 1 = 22…2, digit sum 2L = 144. Only one cell in the whole map ever hit that line: class c = 8 at n ≡ 8 mod 70,607,251,260, the 2⁸ shadow.

2. **The corrected map gives wt₃(2ⁿ) ≥ 38 for every n > 8 (COMPUTER-ASSISTED, hot and cold agree cell for cell).** Class c = 8 moves from 4 to 46. The new minimum is c = 2 at 38, on the single sub-class n ≡ 2 mod o₇₂.

3. **Lifting pushes the floor to wt₃(2ⁿ) ≥ 46 (COMPUTER-ASSISTED).** There are 665 sub-classes with bound ≤ 46. I lifted them jointly through L = 18, 24, 36, 48, 54 (24,928 lifts each), then everything below 48 through L = 78 (22,607 lifts each). That is 1.76 billion cells, and nothing below 46 survives. 830 cells stay at exactly 46. **This supersedes Build 368's ≥ 22, which was itself the first step past 338's ≥ 20.** The cold C lift reproduces it exactly: the same stage-1 histogram to the last cell, and 830 cells at 46 with nothing below.

4. **The mirror co-weight map (E2) works, with one ghost in it (COMPUTER-ASSISTED + PROVED).** The identity Σ_(z∈Z) 3^z = (3^D − 1)/2 − 2ⁿ checks, and (3^D − 1)/2 mod 3^L − 1 has period 2L in D. The cold engine ran all 4096 × 66,430 sub-classes × 144 values of D mod 144, which is 39 billion cells.
   - **Every sub-class except one gives at least 34 zero trits.**
   - The exception is the **2⁸ shadow** n ≡ 8 mod o₇₂. There the map can't tell 2ⁿ from 2⁸ padded with zeros, and it only gives 9 + (D − 13 mod 144). Its worst cell (D ≡ 13 mod 144, an empty set of upper zeros) is the equation 2⁹(2^(n−8) − 1) = 3¹³(3^(D−13) − 1). An order closure kills that equation through the prime 257 (PROVED).
   - Lifting the shadow by L = 78 confines it to n ≡ 8 mod 1,596,218,129,234,820. Every other lift has at least 53 zeros.
   - **So wt₃(2ⁿ) ≤ D − 34 for every n > 8 off that one ray, and D − 11 (Build 368) on it.**

5. **Controls all pass.**
   - The anchors n = 0, 2, 8 escape (N′ = 0).
   - A planted {0,1} number with X − K ≡ 0 mod 3⁷² − 1 sits *exactly* at the corrected bound: weight wt(K) + 144.
   - 2000 planted c·2ⁿ and 3000 planted co-weight numbers are never over-bounded.
   - The padded 2⁸ meets the co-weight rule with equality for D = 14…156.
   - Base 4 gives floor 1, exactly as it must.
   - **SELFTEST PASSED.**

---

## P0. The audit

### P0.1 The line (`cyclotail341/scripts/nodemap341.py`, `class8_341.py`)

```
Y = X - K
if Y < 0: Y += M
s = 0 if Y == 0 else s3(Y)
```

This uses the representative in [0, M−1]. 341's own P0.1 proof says the right one is in [1, M]: "If M | N then Y = M = 22…2, which is the chosen representative." The code and the lemma disagreed at exactly one value, and the docstring states the intended reading: "A residue 0 means 'rest may be empty', i.e. 2ⁿ = K_c exactly (a genuine small solution)". That reading is only right when n is the small solution itself. The sub-classes in the map are n = c + o₇₂ + g·t, all ≥ o₇₂ > 8.

### P0.2 Trying to break it (all PROVED, with exact checks in `raw/P0.txt`)

**Lemma (multiples).** For every k ≥ 1 and L ≥ 1, S₃(k·(3^L − 1)) ≥ 2L.
*Proof.* N = k(3^L − 1) > 0 is the sum of S₃(N) powers of 3 (its own digits). Its carry-drop representative in [1, 3^L − 1] is 3^L − 1, of digit sum 2L, and the lemma says that's ≤ S₃(N). ∎
- Exhaustive check for k = 1…10,000: the minimum is exactly 2L at L = 2, 4, 6, 18, with 0 exceptions.
- It's sharp. The bound is attained 287, 1788, 4364 and 10,000 times respectively (at L = 18 every k ≤ 10⁴ has fewer than 18 trits' worth of carries, so all sit at exactly 36).

**N′ > 0 on every class for n > 8.**
- The only c ≤ 20 with 2^c < 3¹³ and 2^c ∈ 𝒞₃ are **c = 0, 2, 8**.
- For every other admissible class, K_c < 3¹³ < 2ⁿ once 2ⁿ has 14 trits, and below that 2ⁿ ∉ 𝒞₃ anyway.
- For c ∈ {0, 2, 8} and n > 8: 2ⁿ ≥ 512 > 256 ≥ K_c.
- And N′ is a sum of w − wt(K_c) powers of 3, all ≥ 3¹³, because the low 13 trits of 2ⁿ *are* K_c.

**Anchors.** n = 0, 2, 8 have N′ = 0 and keep their true weights 1, 2, 4. They never enter the map, because every sub-class representative is ≥ o₇₂.

**The zero-residue plant, the cleanest control.** X = K + 3¹³·(3¹⁴⁴ − 1)/2 has 0/1 digits, X − K ≡ 0 mod 3⁷² − 1 and X > K. Its weight is exactly wt(K) + 144: 148 for K = 256, 146 for K = 4, 145 for K = 1. The corrected rule gives exactly that, and 341's rule gave 4, 2, 1. So the fix is sharp, not just valid.

**Planted c·2ⁿ ∈ 𝒞₃ (c odd > 1, n ≥ 9).** 2000 found among 940,918 random {0,1} numbers. The corrected bound exceeds the true weight on 0 of them.

---

## E1. The weight floor

### E1.1 The corrected L = 72 map, hot and cold

| B(c) | 38 | 40 | 42 | 44 | 46 | 48 | 50 | 52 | 54 | 56 | 58 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| classes (hot) | 1 (c = 2) | 4 | 29 | 126 | **368** | 907 | 1322 | 946 | 345 | 43 | 5 |

The only change from 341's table is that c = 8 left the "4" column and joined the 46s. Its next-best sub-class, n ≡ 48,062,461,166 mod o₇₂, was 46 in 341's own `E2_class8.txt`.

**Cold (`raw/E12_cold.txt`).** The C engine counts the same low cells at every value: 38: 1, 40: 4, 42: 30, 44: 141, 46: 489 (cells, not classes). The global weight floor is 38, and it hit exactly 1 zero residue, the one at c = 8. It shares no code with 341: its own class list, its own order check (2^o ≡ 1 and 2^(o/p) ≢ 1 for every prime p | o, by plain `pow`), its own digit sums, and 128-bit stepping.

**So wt₃(2ⁿ) ≥ 38 for every n > 8 (COMPUTER-ASSISTED, hot + cold).** That's 341's computation, read correctly.

### E1.2 Lifting the low sub-classes

Each extra modulus 3^L − 1 gives its own valid carry-drop floor, so the max over several L is a floor. The residue of 2ⁿ mod 3^L − 1 depends on n mod o_L. o₁₈, o₂₄ and o₃₆ divide o₇₂, so those are free. o₄₈ and o₅₄ need 24,928 lifts together, and o₇₈ needs 22,607 more.

**Stage 1 (L = 18, 24, 36, 48, 54, 72; `raw/E1_lift.txt`):** 665 sub-classes × 24,928 lifts.
- Joint histogram at the bottom: 38: 6, 40: 25, 42: 421, 44: 5144, 46: 72,129.
- The c = 2 sub-class still has 6 lifts at 38, because L = 48 and 54 happen to be small on them.

**Stage 2 (add L = 78; `raw/E1_lift78_T*.txt`):**

| residues lifted | cells | min joint bound per residue | left below target |
|---|---|---|---|
| < 42: 31 | 700,817 | 48 (2), 52 (27), 54 (2) | **0** |
| < 44: 452 | 10.2 M | 48 and up | **0** |
| < 46: 5,596 | 126.5 M | 48 and up | **0** |
| < 48: 77,725 | 1.757 B (338 s) | 46 (830), 48 (3328), … | 830 at 46 |

**So wt₃(2ⁿ) ≥ 46 for every n > 8 (COMPUTER-ASSISTED).** The 830 cells at 46 are residues mod lcm(o₇₂, o₄₈, o₅₄, o₇₈). They would need one more modulus to clear. L = 60 (525,041 lifts) is the cheap next one; L = 108 (20.4 M lifts, the number the brief had in mind) needs more than 128-bit arithmetic.

**What the c = 2 sub-class was.** n ≡ 2 mod o₇₂ is the **4-shadow**: 2ⁿ ≡ 4 mod the odd part of 3⁷² − 1, but ≡ 0 mod 32. So the residue is a multiple of the odd part, of digit sum 36, and the bound is 2 + 36. Along the exact ray n ≡ 2 mod lcm(o_L), the same shadow has digit sum 36 at L = 48 and 72 but 54 at L = 54, 90 at L = 90 and 108 at L = 108 (it depends on v₂(3^L − 1)). So the ray itself dies at stage 1. The lifts that held at 38 were nearby residues, and L = 78 killed them all.

**Cold check of the lifts (`raw/E1_coldlift.txt`, C, no shared code).** The stage-1 joint histogram matches the hot run in every bin, from 38: 6 to 90: 16. After stage 2, **830 cells are left at 46 and none below**, the same as hot. COLD FLOOR = 46.

The first cold run disagreed: it reported a floor of 44, with 75 cells at 44 and 4320 at 46 (kept as `raw/E1_coldlift_BUGGY_s3split.txt`). I traced it to the cold engine's digit sum. It split a 128-bit residue as (v div 3³⁶, v mod 3³⁶) and cast the quotient to 64 bits, which is fine below 3⁷² but overflows for L = 78, since 3⁷⁸/3³⁶ = 3⁴² > 2⁶⁴. With the split looped until the high part fits (unit-tested against Python on 20,000 random residues below 3⁷⁸), the cold run agrees with hot exactly. The L = 72 sweep never had the problem, because 3⁷² / 3³⁶ < 2⁶⁴. This is why the cold engine is there.

---

## E2. The mirror co-weight map

### E2.1 The identity and the period (PROVED)

If 2ⁿ ∈ 𝒞₃ has trits 0…D−1 (any D with 3^D > 2ⁿ, padded or not) and zero set Z, then

  Σ_(i<D) 3^i − 2ⁿ = (3^D − 1)/2 − 2ⁿ = Σ_(z∈Z) 3^z.

On class c, the low 13 trits are K_c, so the low zeros number 13 − wt(K_c). The upper zeros satisfy

  Σ_(z∈Z, z≥13) 3^z = (3^D − 3¹³)/2 − (2ⁿ − K_c).

That is a sum of |Z_up| powers of 3, and carry-drop gives |Z_up| ≥ S₃(its representative mod 3⁷² − 1). If the residue is 0 the upper set might be empty, so the engine counts 0 there, the conservative choice.

**The period.** 3^(2L) − 1 = (3^L − 1)(3^L + 1) and 3^L + 1 is even, so 2(3^L − 1) | 3^(2L) − 1. Hence (3^D − 3¹³)/2 = 3¹³·(3^(D−13) − 1)/2 mod 3^L − 1 depends only on D − 13 mod 2L: 144 values at L = 72. Your "HOLD EVERYTHING" check is right.

### E2.2 The map (`raw/E12_cold.txt`, cold engine, 39 billion cells)

For each class and sub-class, the engine takes the min over the 144 values of D:

| per-sub-class co-weight floor | 9 | 34 | 35 | 36 | 37 | 38 | 39 | 40 | … |
|---|---|---|---|---|---|---|---|---|---|
| sub-classes | **1** (c = 8, n ≡ 8 mod o₇₂) | 4 | 6 | 9 | 28 | 80 | 136 | 368 | … |

There's one zero residue in the whole run, at that same cell.

**The 2⁸ shadow.** On n ≡ 8 mod o₇₂, 2ⁿ ≡ 256 mod 3⁷² − 1, so the map literally sees 2⁸ padded with zeros. The bound there is 9 + S₃(3¹³(3^e − 1)/2), which is 9 + e for e = D − 13 mod 144 up to 72. It's below 34 for e = 0…24 (`raw/CTRL371.txt`).
- And it is exact on the real padded 2⁸: the rule meets D − 4 with equality for D = 14…156. This is the padded 2⁸ ray you warned about, showing up as a shadow sub-class.

**The empty-upper-set cell (e = 0) is impossible (PROVED, `raw/E2_degenerate.txt`).** An empty upper zero set means 2ⁿ = 256 + (3^D − 3¹³)/2, which rearranges to 2⁹(2^k − 1) = 3¹³(3^m − 1) with k = n − 8 and m = D − 13.
- v₃(2^k − 1) = 13 forces v₃(k) = 12, and v₂(3^m − 1) = 9 forces v₂(m) = 7.
- Every odd prime q ≠ 3 with ord_q(2) | k divides u = (2^k − 1)/3¹³ = (3^m − 1)/2⁹, so ord_q(3) | m.
- Every prime p ≠ 2 with ord_p(3) | m divides u, so ord_p(2) | k.
- The required divisors are k ≡ 0 mod o₇₂ and 2·3¹² (the cell), and m ≡ 0 mod 144 and 2⁷. Closing these over primes < 2·10⁵ takes one round to force 16 | k. Then **q = 257 has ord(2) = 16, so 257 | 3^m − 1, so ord₂₅₇(3) = 256 | m, which contradicts v₂(m) = 7.** ∎

**Thinning the shadow with L = 78 (`raw/E2_shadow78.txt`, 8 s).** The shadow sub-class splits into 22,607 lifts mod lcm(o₇₂, o₇₈). For each lift I took the min over D mod 1872 of the max of the two maps.
- **22,606 lifts have co-weight floor ≥ 53.**
- Only n ≡ 8 mod 1,596,218,129,234,820 (the shadow at both levels) stays at 9. That's the same degenerate e = 0 cell, already dead, and then 10.

**Result (COMPUTER-ASSISTED, single cold engine for the 39-billion-cell sweep; PROVED closure; spot checks below).**
- **wt₃(2ⁿ) ≤ D − 34 for every n > 8 with n ≢ 8 mod 1,596,218,129,234,820.**
- On that one ray, Build 368's D − 11 stands.
- The ray starts above 1.5·10¹⁵, beyond the direct scan (no solutions for 8 < n ≤ 10¹¹).

**Spot checks in Python big integers (`raw/E2_cospot.txt`).**
- I re-ran the cold sweep with its print threshold at 36, which printed 685 cells: every cell with co-weight ≤ 36 plus every low weight cell. Python recomputed both bounds for all 685 over all 144 values of D, with **0 mismatches**.
- 40,000 random sub-classes recomputed in Python have a minimum co-weight bound of 44, and none is below 34 off the shadow.
- The full 39-billion-cell sweep was run by one engine only. The hot side is these spot checks, not a second full sweep.

**Why the shadow can't be killed by more moduli.** On n ≡ 8 mod lcm(o_L), every modulus sees 2⁸, and at D ≡ 14 mod lcm(2L) every modulus gives 10. Killing the ray needs something that links D to n, such as 3^(D−1) < 2ⁿ < 3^D, or the 2-adic side of the equation. That's a separate, exact job, exactly like the trees of 324 and 368. It's not something a residue map can do.

---

## Controls (`raw/CTRL371.txt`, `raw/P0.txt`)

| control | result |
|---|---|
| True anchors n = 0, 2, 8 | N′ = 0, true weights 1, 2, 4 kept; never in the map ✓ |
| Zero-residue plant (K + 3¹³(3¹⁴⁴ − 1)/2) | weight = corrected bound exactly (148, 146, 145); 341's rule gave 4, 2, 1 ✓ |
| Planted c·2ⁿ ∈ 𝒞₃, c odd > 1 | 2000 / 2000 never over-bounded ✓ |
| Planted co-weight (random 0/1 X, padded D) | 3000 / 3000 never over-bounded; equality in 2592 ✓ |
| Padded 2⁸, D = 14…300 | never over-bounded; equality for D = 14…156 ✓ |
| Relaxed anchors 2²⁰, 2²⁴, 2²⁶, 2³⁶ | carry-drop holds at L = 18, 36, 72 (equality except 2³⁶ at L = 18: 16 ≤ 18) ✓ |
| Base 4 (4^m, weight 1) | base-4 carry-drop map gives floor 1, no false floor ✓ |
| Multiple lemma k ≤ 10⁴ | 0 exceptions, sharp ✓ |
| Hot vs cold weight map | identical low-cell counts, same global floor 38 ✓ |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** ✓ |

---

## The #406 scoreboard after 371

| axis | before | after 371 | how |
|---|---|---|---|
| weight floor wt₃(2ⁿ) | ≥ 22 (368) | **≥ 46** | corrected L = 72 map (38) + lifts through L = 78 |
| co-weight ceiling | ≤ D − 11 (368) | **≤ D − 34 off the ray n ≡ 8 mod 1.596·10¹⁵; D − 11 on it** | mirror map + closure + L = 78 thinning |
| run count R | ≥ 5 (337) | unchanged | — |
| direct scan | none for 8 < n ≤ 10¹¹ | unchanged | — |

**Supersedes 368?** Yes for the weight floor: 46 > 22. 368's weight-20 closure stays as an independent cross-check by a different engine. For the co-weight, 368's D − 11 is still the only bound on the shadow ray, so the two builds combine.

## Audit 269 placement

| Result | Tag | Bucket | Window | Moves the empty cell? |
|---|---|---|---|---|
| The zero-residue reading in 341 was wrong; corrected representative is 3^L − 1 | PROVED | A | — | No |
| S₃(k(3^L − 1)) ≥ 2L, sharp | PROVED | A | all k, L | No |
| wt₃(2ⁿ) ≥ 38 (corrected map) | COMPUTER-ASSISTED (hot + cold) | D | all n > 8 | No |
| wt₃(2ⁿ) ≥ 46 (lifts) | COMPUTER-ASSISTED (hot + cold) | D | all n > 8 | No |
| Mirror identity and the period 2L | PROVED | A | — | No |
| Co-weight ≥ 34 off the shadow ray | COMPUTER-ASSISTED (cold sweep + spot checks) | D | all n > 8 off one ray | No |
| The empty-upper-set cell 2⁹(2^k − 1) = 3¹³(3^m − 1) has no solution | PROVED (closure through 257) | A | — | No |
| The 2⁸ shadow survives every residue map | PROVED (it is 2⁸ padded, mod every 3^L − 1) | A | — | No |

**The empty cell is still empty.** Both #406 axes jumped, by reading a lemma correctly and running its mirror. Nothing here reaches an aperiodic orbit.

## Where this points

1. **The 2⁸ shadow ray is the next co-weight target.** It is one arithmetic progression of n, and on it 2ⁿ ≡ 256 modulo every 3^L − 1 whose order divides the step. A tree in the style of 324/368, restricted to that ray, with the size link 3^(D−1) < 2ⁿ < 3^D, is the natural tool. The weight side is already enormous there (≥ 148 from L = 72 alone).
2. **The weight floor at 46 has 830 cells left.** One more modulus (L = 60, 525,041 lifts) should take it to 48. Beyond that the floor climbs about 2 per extra modulus, and the cost grows with each lcm.
3. **The 4-shadow (n ≡ 2) and the 2⁸ shadow are the same phenomenon.** A small power of 2 is a 2-adic ghost of every residue map. The weight side kills both with one extra modulus, because the 2-part forces a nonzero multiple of the odd part. The co-weight side can't, because padding with zeros is free. That asymmetry is worth a line in the blindspot challenge.
