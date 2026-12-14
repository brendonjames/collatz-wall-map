# Build 391: four-bit weight 3 is closed for every exponent: 2ʰ + 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ only for 39, 85, 325 and 2433

**Headline.** For 0 ≤ h < i < j < k and 0 ≤ a < b < c, the equation 2ʰ + 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ has exactly four solutions in all of ℕ⁷:

| value | powers of 2 | powers of 3 | branch |
|---|---|---|---|
| **39** | 1 + 2 + 4 + 32 | 3 + 9 + 27 | a ≥ 1, (i, j) = (1, 2), o = 2 |
| **85** | 1 + 4 + 16 + 64 | 1 + 3 + 81 | a = 0 (from 333's 84) |
| **325** | 1 + 4 + 64 + 256 | 1 + 81 + 243 | a = 0 (from 333's 324) |
| **2433** | 1 + 128 + 256 + 2048 | 3 + 243 + 2187 | a ≥ 1, i = 7, o = 3 (all odd) |

The tags:
- **PROVED:** the pins, the a = 0 branch, the ghost reduction, and that there are no rational ghosts in stage 1.
- **COMPUTER-ASSISTED:**
  - stage 1: 536,887,296 cells, 21 joint survivors, all killed by the prime 97;
  - stage 2: 17 × 536,887,296 cells, 0 survivors;
  - stage 3: 136 lens slices, 0 open leaves.

The brief expected {85, 325} plus "any a ≥ 1 hits". Two showed up: **39** (in the (1, 2) slice) and **2433** (i = 7). Both are in my census and in the slices.

**The telescope worked exactly as pitched: i ≤ 17, then j ≤ 17 for each i, then lens slices.** One thing needed a new tool. With three free powers of 2, the prime 65537 filters at only 1,761/65,537 (≈ 1/37) instead of 359's 1/500. After the joint pass over the seven 2¹⁶-clock primes, 21 cells survived stage 1. They are 7 triples {a, b, c} mod 2¹⁶, each in all 3 orderings. **A refinement step that lifts the cell to mod 3·2¹⁶ and brings in 97 (2-clock 48, 3-clock 48) kills all 7.**

Folder: `fourbitw3_391/`.
- **Scripts:**
  - `census4bit391.c`: the census.
  - `ibound391.c`: the general ghost-cell sieve, used for both stages.
  - `refine391.py`: lifts surviving cells.
  - `stage2_391.py`: runs the fixed-i sieves.
  - `slices391.py`: Build 318's `lens318.py`, imported unchanged.
  - `p0_391.py`, `clocks391.py`, `e2_391.py`, `ctrl391.py`.
- **Output:** all in `raw/`.

---

## P0. Census and pins (`raw/P0.txt`, `raw/P0_census_candidates_k400.txt`, `raw/P0_clocks.txt`)

### P0.1 Census (COMPUTER-ASSISTED)

`census4bit391.c` ran all 0 ≤ h < i < j < k ≤ 400: 1,061,326,700 quadruples in 2.3 s on 4 threads. It filters on the low 39 ternary digits (mod 3³⁹), and Python then checks every survivor exactly.
- **130 four-bit numbers have only 0/1 ternary digits.** By weight: {1: 1, 2: 7, 3: 4, 4: 31, 5: 9, 6: 28, 7: 2, 8: 29, 9: 2, 10: 4, 12: 5, 13: 1, 14: 6, 16: 1}.
- **Weight 3: exactly 39, 85, 325 and 2433.**

### P0.2 Hand pins (PROVED)

1. **h = 0.** Three odd numbers sum to an odd number, so the equation becomes 1 + 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ.
2. **a = 0 ⟺ {85, 325}.** Cancel the 1 and you get 2ⁱ + 2ʲ + 2ᵏ = 3ᵇ + 3ᶜ with 1 ≤ b. Build 333 closed that equation for all exponents: {28, 82, 84, 324}.
   - 28 = 1 + 27 and 82 = 1 + 81 need b = 0, so they're excluded.
   - 84 = 2² + 2⁴ + 2⁶ = 3 + 81 gives **85**.
   - 324 = 2² + 2⁶ + 2⁸ = 81 + 243 gives **325**.
3. **a ≥ 1 ⟹ exactly two of i, j, k are odd.** 1 + (−1)ⁱ + (−1)ʲ + (−1)ᵏ ≡ 0 (mod 3) only when the three signs sum to −1. The brief's one-line gift is **confirmed** (checked on all 8 parity patterns).
4. **The mod-8 split.** The right side is ≡ 3 + 2o (mod 8), where o counts the odd exponents. All verified on residues:

| (i, j) | left side mod 8 | forced o | consequence |
|---|---|---|---|
| (1, 2) | 7 | o = 2 | k odd; a single slice |
| i = 1, j ≥ 3 | 3 | o = 0 | a, b, c all even |
| i = 2, j ≥ 3 | 5 | o = 1 | j, k both odd |
| i ≥ 3 | 1 | **o = 3** | a, b, c all odd |

The census agrees: 39 is the (1, 2) case with o = 2, and 2433 has i = 7 with exponents 1, 5, 7.

**Primes with tiny 2-clocks** (`raw/P0_clocks.txt`). Every prime dividing both 2ⁿ − 1 (n ≤ 400) and 3^(2¹⁸) − 1 is one of 5, 17, 41, 193, 257, 59393, 65537. That is the same board as 359, and it can't be enlarged by going to 2¹⁸ or 2²⁰. Only 65537 has (2-clock)³ < p, so it is the only one that bites on three free powers of 2.

---

## E1 stage 1: i ≤ 17 whenever a ≥ 1 and i ≥ 3 (`raw/E1_stage1_ibound.txt`, `raw/E1_stage1_refine.txt`)

### The ghost pin (PROVED)

Here a, b, c are all odd. Set R = 1 − 3ᵃ − 3ᵇ.
- R ≡ 1 − 3 − 3 ≡ 3 (mod 8), so **R = 3^γ in the 2-adic integers**, with γ odd.
- Then 3ᶜ − 3^γ = 2ⁱ·(1 + 2^(j−i) + 2^(k−i)), and the bracket is odd. So **i = 2 + v₂(c − γ)**.
- **So i ≥ 18 ⟹ c ≡ γ (mod 2¹⁶).**
- **There are no rational ghosts:** R < 0 always.

### The sieve (COMPUTER-ASSISTED)

`ibound391.c` is 359's cell sieve, generalized to any number of free powers of 2 and any parity pattern. The cells are the unordered odd pairs {a, b} mod 2¹⁶, **536,887,296** of them. Each prime p must see 3ᵃ + 3ᵇ + 3^γ − 1 as 2ⁱ + 2ʲ + 2ᵏ, with exactly one even exponent residue.

| stage | effect |
|---|---|
| 65537 alone (1,761 of 65,537 residues reachable) | killed 522,457,113 |
| 257 (177 of 257 reachable) | killed 4,407,958 |
| 5, 17, 41, 193, 59393 (every residue reachable) | 0 alone |
| stage-1 survivors | 10,022,225 |
| joint exponent tuples: built at clock 32, checked at 257, 17, 5, then lifted to 160 (41), 480 (193), 13920 (59393) | **21 cells survive** (411 s) |

**The 21 survivors are 7 triples** {a, b, c} mod 2¹⁶, each one appearing in all three orderings. For example (3753, 18541, 52567) leaves 8 joint tuples mod 13920. These are genuine 2-adic near-misses: 3ᵃ + 3ᵇ + 3ᶜ ≡ 1 (mod 2¹⁸), and they are consistent at all seven primes.

### Refinement (`scripts/refine391.py`, COMPUTER-ASSISTED)

A new prime is only useful if its 3-clock divides 2¹⁶ times something small. So `refine391.py` lifts each surviving state:
- (a, b, c) from mod 2¹⁶ to mod lcm(2¹⁶, 3-clock);
- the exponent tuple from mod 13920 to mod lcm(13920, 2-clock).

It then filters with the new prime, always choosing the prime with the smallest expected growth (lift factor³ ÷ p). **The first choice, 97 (2-clock 48 divides 13920; 3-clock 48 gives a lift of 3³ = 27 per cell), empties all 7 triples.**

> **For a ≥ 1, i ≥ 3: every solution has i ≤ 17.**

The planted control for this step (`raw/CTRL_refine_plant.txt`): a real large-exponent plant run through the same refinement stays alive through 52 extra primes, until the state growth stops it. So the refinement doesn't kill true solutions.

---

## E1 stage 2: j ≤ 17 for every fixed i ≤ 17 (`raw/E1_stage2_i01.txt` … `i17.txt`, `scripts/stage2_391.py`)

Fix i and set E = 1 + 2ⁱ. The equation is E + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ, with **two** free powers of 2 again, so 65537 is back at full strength. The branches, from the pins:

| i | cells | ghost exponent c | free pattern (j, k) |
|---|---|---|---|
| 1 | even pairs (o = 0) | even | one odd, one even |
| 2 | even pairs; c is the odd one (o = 1) | odd | both odd |
| 3..17 | odd pairs (o = 3) | odd | one odd, one even if i is odd; both odd if i is even |

The ghost pin works as before: j = 2 + v₂(c − γ), so j ≥ 18 ⟹ c ≡ γ (mod 2¹⁶).

**Result: 0 survivors for every i from 1 to 17.** Each run checked 536,887,296 cells in 0.8–1.6 s, and stage 1 alone left between 1,599 and 98,990 cells. **19 s in total.**

**Rational ghosts** are exact small (a, b, g) with E − 3ᵃ − 3ᵇ = 3^g. They exist this time:
- i = 1: 3 = 1 + 1 + 1;
- i = 2: 5 = 1 + 1 + 3;
- i = 3: 9 = 3 + 3 + 3;
- i = 5: 33 = 3 + 3 + 27;
- i = 9: 513 = 27 + 243 + 243.

They all have repeated exponents, and **they all die anyway**. A ghost needs 2ʲ(1 + 2ᵐ) ≡ 0 (mod p), which forces 2ᵐ ≡ −1, i.e. m = half the 2-clock at every prime. But the clock halves are incompatible: m ≡ 16 (mod 32) at 65537, and m ≡ 10 (mod 20) at 41, which disagree mod 4. And where the pattern needs m odd, the ghost is dead at once. So unlike 389's twins, these ghosts can't hide behind congruences.

> **For a ≥ 1 and any i ≤ 17, every solution has j ≤ 17.**

---

## E1 stage 3: every slice closed (`raw/E1_stage3_slices.txt`, `scripts/slices391.py`)

For each of the **136** pairs 1 ≤ i < j ≤ 17, the constant C = −(1 + 2ⁱ + 2ʲ) is fixed, and 2ᵏ = C + 3ᵃ + 3ᵇ + 3ᶜ is Build 318's weight-3 lens problem, with all exponents ≥ 0 (both branches). The lens covers k ≥ max(6, j + 1), and smaller k are checked directly.
- **All 136 slices are certified, with 0 open leaves, in 0.8 s.**
- Solutions found:
  - (1, 2, 5) → 39;
  - (2, 4, 6) → 85;
  - (2, 6, 8) → 325;
  - (7, 8, 11) → 2433.

### The theorem

- h = 0 (pin).
- a = 0 gives {85, 325} (pin + Build 333).
- For a ≥ 1 with i ≥ 3: i ≤ 17 (stage 1).
- For a ≥ 1 with i ≤ 17: j ≤ 17 (stage 2).
- The case (i, j) = (1, 2) is a slice.
- Every slice with i < j ≤ 17 is closed (stage 3).

> **2ʰ + 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ ⟺ the value is 39, 85, 325 or 2433.** PROVED + COMPUTER-ASSISTED.

---

## E2. Three-bit weight 4: pins and pinned slices (`raw/P0.txt` P0.3, `raw/E2_w4_slices.txt`)

**Build 308's census** (k ≤ 5000) has **10** three-bit weight-4 values: 112, 274, 280, 328, 336, 352, 8832, 20496, 20736, 65856.

**Mod-8 pins (PROVED).** Four powers of 3 with o odd exponents sum to 4 + 2o (mod 8). And i ≥ 1, because an even count of odd terms is even.

| o | sum mod 8 | forced |
|---|---|---|
| 0 or 4 | 4 | i = 2 |
| 1 | 6 | (i, j) = (1, 2) |
| 2 | 0 | i ≥ 3 |
| 3 | 2 | i = 1, j ≥ 3 |

Nine of the ten census values have o = 2. The tenth, 274 = 2 + 16 + 256, has o = 3 and i = 1.

**Slices (COMPUTER-ASSISTED, `lens318` at w = 4):**
- **(1, 2) is closed for every k, with no solution. So the o = 1 class is empty in all exponents.**
- Every (1, j) and (2, j) with j ≤ 40 is closed too: 77 slices, 0 open leaves. The only solution is (1, 4, 8) = 274.
- So:
  - the o ∈ {0, 3, 4} classes have no solution with j ≤ 40 other than 274;
  - **o = 2 (i ≥ 3) is untouched.**

**Why I stopped there.** After the pins, three-bit weight 4 has **three** free exponents of 3 in the ghost cell (d = 3), because the four powers of 3 leave three in the cell after one plays the ghost. That means about 2⁴⁵ cells. 359's rule of thumb says that's out of reach unless a filter much stronger than 65537 turns up, and P0's clock search says none exists below 2-clock 400. The pinned classes with i ≤ 2 still need a j-bound, and that j-bound has the same d = 3 problem. **Three-bit weight 4: OPEN.** The (1, 2) class is closed, and the i ≤ 2 classes are closed for j ≤ 40.

---

## Controls (`raw/CTRL*.txt`)

| control | result |
|---|---|
| **4/4 planted large-i identities, stage 1** (NF = 3). (a, b, c; i, j, k) = (5, 41, 97; 18, 25, 71), (13, 29, 100001; 21, 34, 401), (1, 3, 70001; 19, 20, 23), (131075, 7, 9; 40, 1001, 3003) | **4/4 survive** with 3–8 joint tuples each. My first plant (18, 25, 70) had two even exponents. The sieve killed it, which is correct, because the pattern forbids it, so I re-planted it with k = 71 |
| **4/4 planted large-j identities, stage 2** (NF = 2, both patterns, both cell parities) | **4/4 survive** |
| Refinement keeps a plant alive | survives 52 extra primes (`CTRL_refine_plant.txt`) |
| **3/3 planted lens identities** (w = 3): 2¹⁰³, 2¹²⁷, 2¹⁵¹ | **3/3 found** |
| **3/3 planted lens identities** (w = 4): 2⁹⁷, 2¹¹³, 2¹³¹ | **3/3 found** (`CTRL_plant_lens_w4.txt`) |
| **Census recovery to k ≤ 1,500** (h = 0, 561,375,500 triples, 1.1 s) | weight 3 = exactly {39, 85, 325, 2433}, matching the theorem (`CTRL_census1500.txt`) |
| **Base 4** | Sums of four distinct powers of 4 are four-bit numbers for every a < b < c < d (330/330 to 10), so that family is infinite. Three powers of 4 have binary weight 3 and can never be four-bit. The ghost step refuses, because 4 has no 2-adic inverse. |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** |

---

## Multi-bit `#406` scoreboard

| statement | status |
|---|---|
| 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ ⟺ {10, 12, 36} | closed (320) |
| two-bit ternary weights 1–7, 9, 11 | closed (318, 331, 357, 389) |
| two-bit ternary weight 8 | OPEN (389: ghosts evicted; lifted twins remain) |
| 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ ⟺ {28, 82, 84, 324} | closed (333) |
| 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ ⟺ {13, 37, 273} | closed (359) |
| **2ʰ + 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ ⟺ {39, 85, 325, 2433}** | **closed (391)** |
| three-bit weight 4 | OPEN: o = 1 closed; i ≤ 2 classes closed for j ≤ 40; o = 2 untouched; d = 3 cells |
| base-5 two-bit w = 4, 5 | OPEN (333) |

## Status ledger and Audit 269

| finding | tag | bucket |
|---|---|---|
| h = 0; a = 0 ⟺ {85, 325}; a ≥ 1 ⟹ two of i, j, k odd; mod-8 split | PROVED | A |
| Ghost pin i = 2 + v₂(c − γ) (stage 1), j = 2 + v₂(c − γ) (stage 2); no rational ghosts in stage 1 | PROVED | A |
| Rational ghosts of stage 2 die by clock-half incompatibility (16 mod 32 vs 10 mod 20) | PROVED + COMPUTER-ASSISTED | A |
| Stage 1: 536,887,296 cells → 21 → 0 (refinement at 97) | COMPUTER-ASSISTED | D |
| Stage 2: 17 × 536,887,296 cells → 0 | COMPUTER-ASSISTED | D |
| Stage 3: 136 slices closed | COMPUTER-ASSISTED | D |
| **Four-bit weight 3 ⟺ {39, 85, 325, 2433}, all of ℕ⁷** | **PROVED + COMPUTER-ASSISTED** | **A / D** |
| Three-bit weight 4: o = 1 empty; i ≤ 2 classes empty for j ≤ 40 except 274 | COMPUTER-ASSISTED | D |
| Three-bit weight 4 overall | OPEN | — |
| No prime with 2-clock ≤ 400 and 3-clock dividing 2²⁰ beyond the 7 known | COMPUTER-ASSISTED | B |
| **Empty cell** | — | still empty (fixed weight) |

## Standing benchmarks after 391

- 65537's reach: 129/65,537 residues for two even exponents (359), and 1,761/65,537 for three exponents with one even (391).
- The cell budget: d = 2 with three free powers of 2 costs 411 s plus a one-prime refinement. With two free powers of 2 it is 1 s.
- New tool: `refine391.py` lifts surviving cells onto primes whose 3-clock is 2ˢ times a small odd number.

## What I'd weld next

1. **Three-bit weight 4, o = 2 (i ≥ 3).** It has d = 3. Before buying 2⁴⁵ cells, try splitting the four powers of 3 into a "pair + pair" ghost: two 2-adic logs instead of one. That might keep the cell count at d = 2.
2. **Make `refine391` a standard back end.** Here it turned a 21-cell residue into nothing with one prime. It might also break 389's weight-8 twins, if a prime with a 3-clock of 2¹⁶ times a small odd number sees the lifted copies differently. That is worth one run.
3. **Four-bit weight 4 and five-bit weight 3** both sit at d = 2 after pins, if the parity splits cooperate as they did here.

## Files

- **Scripts:** `scripts/census4bit391.c`, `ibound391.c`, `refine391.py`, `stage2_391.py`, `slices391.py`, `p0_391.py`, `clocks391.py`, `e2_391.py`, `ctrl391.py`.
- **Raw:**
  - `raw/P0.txt`, `P0_census_candidates_k400.txt`, `P0_clocks.txt`;
  - `E1_stage1_ibound.txt`, `E1_stage1_refine.txt`, `E1_stage2_i01..i17.txt`, `E1_stage3_slices.txt`;
  - `E2_w4_slices.txt`;
  - `CTRL.txt`, `CTRL_refine_plant.txt`, `CTRL_plant_lens_w4.txt`, `CTRL_census1500*.txt`, `CTRL_harness_selftest.txt`.
