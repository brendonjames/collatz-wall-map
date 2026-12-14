# Build 399: the 2⁸ shadow ray, squeezed from both ends

Folder: `shadowray399/` (`scripts/`, `raw/`). Read-only dependencies: `floors368/` (co-weight 10 engine and records), `carryjump371/` (shadow ray, `lib341.py`), `axes324/` (the exact engine `eng324.py`, imported, never edited), `harness294/`, `partypooper367/`.

## The short version

- **E1 (mirror carry-drop on the shadow ray): the cone is razor thin, and now it is exact.** On the ray n ≡ 8 mod R, a power 2ⁿ ∈ C₃ with n > 8 and at most 13 zeros below its top trit must sit on the *exact* shadow sub-ray for every L in {72, 78, 84, 90, 96, 108, 120, 144} at once. That means n ≡ 8 mod M_ray, a 78-digit modulus, and D ≡ 14, 15, 16 or 17 mod Λ = 786,240, with the folded upper zero set pinned to 3¹³, 3¹³ + 3¹⁴, and so on. This is **COMPUTER-ASSISTED**. The positivity it needs (the upper zero set is never empty) is 371's order closure through 257, which is PROVED, and 368's floor backs it up independently.
- **P0.3: the residue is 216, never 0.** Your hunch was right. 3^D − 2ⁿ⁺¹ − 1 = 2·Σ3^z is strictly positive whenever there is at least one zero. On the ray, the plain mirror residue is never 0 for any of the 8 moduli. It equals 108 (so 2Σ = 216, S₃ = 2) at e = D mod 2L = 6, and that is exactly the real (n = 8, D = 6, Z = {3, 4}). The brief's "D mod L" needs one correction: the clock is D mod **2L**, because shifting D by L adds (3^L − 1)/2.
- **2-adic camouflage at L = 128 is real but toothless.** v₂(3¹²⁸ − 1) = 9 > 8, so 2ⁿ can never shadow 256 there. On the best sub-ray, though, the leftover is A* = (3¹²⁸ − 1)/2 exactly, and adding half the modulus is a half-turn of the D-clock. The floor stays 10. **PROVED** by an exact check.
- **E2 (split-table engine): built, regressed bit for bit, and running.** At co-weight 10 the split engine reproduces 368 leaves j = 1..4 and 7 spot tail residues exactly, at 844 MB peak against 368's 6.5 GB. At co-weight 11 the j = 1 leaf, which was the one that blew the memory, runs at **1.09 GB** peak. See the E2 section for what closed and what is still open.

## P0: premise checks (`p0_399.py` → `raw/P0.txt`)

**P0.1 (the sign): PROVED.** Take x ∈ C₃ with D trits and zero set Z below D. Since every trit is 0 or 1, (3^D − 1)/2 = x + Σ_{z∈Z} 3^z, so

  3^D − 2x − 1 = 2·Σ_{z∈Z} 3^z ≥ 0, and it is > 0 exactly when |Z| ≥ 1.

A brute check for n ≤ 3000 finds only n = 0, 2, 8 with 2ⁿ ∈ C₃, and the identity holds on all of them. For 2⁸ = 256 = 1 + 3 + 9 + 243: D = 6, Z = {3, 4}, and 729 − 513 = 216 = 2·108. The padded spine is also an exact solution: 3¹⁵ − 513 − 2·Σ_{A11} 3^z = 0, so (n = 8, D = 15, |Z| = 11) is genuine. That is why the co-weight 11 tree has to carry the spine and kill it with the all-padding relay lemma.

**P0.2 (clocks and the 2-adic wall): PROVED (exact).**

| L | v₂(3^L − 1) | o_L (order of 2 mod odd part) | lifts of the R-ray | shadow-capable |
|---|---|---|---|---|
| 72 | 5 | 70,607,251,260 | 1 | yes |
| 78 | 3 | 27,032,094,180 | 1 | yes |
| 84 | 4 | 422,323,892,084,933,748 | 14,323,832,997,047 | yes |
| 90 | 3 | 1,209,119,645,349,000 | 1,460,606,950 | yes |
| 96 | 7 | 3,505,315,462,889,817,600 | 2,163,774,977,092,480 | yes |
| 108 | 4 | 30,769,400,156,463,619,560 | 859,786,974 | yes |
| 120 | 5 | 195,851,919,820,989,518,578,800 | 1.73e19 | yes |
| 144 | 6 | 1.358e29 | 1.92e18 | yes |
| 128 | **9** | 1.288e30 | 2.15e28 | **no** |

The rule is v₂(3^L − 1) = v₂(L) + 2 for even L. 2ⁿ ≡ 256 mod 2^v is possible for n > 8 only when v ≤ 8, so the shadow exists iff 128 ∤ L. For every shadow-capable L, 2ⁿ − 256 ≡ 0 mod 3^L − 1 was checked exactly at n = 8 + lcm(R, o_L). At L = 128 it fails, as it must.

**P0.3 (216 or 0?): PROVED.** On the exact ray, Σ ≡ (3^D − 1)/2 − 256 mod 3^L − 1. Here is the mechanism. (3^e − 1)/2 mod 3^L − 1 is the all-ones block of length e for e ≤ L. For e > L it is (3^L − 1)/2 + (3^(e−L) − 1)/2, which is twos in the low e − L places and ones elsewhere, so its period is **2L**, not L. Over all 2L values of e, the residue is never 0 for any of the 8 moduli. Its smallest digit sum is 2, met only at e = 6, where Σ ≡ 108 and 2Σ ≡ 216. At e = 6 + L it is 108 + (3^L − 1)/2, with S₃ = L + 2. So your "216, not 0" was exactly right. The shadow ray is a perfect mimic of 256, which carries its own two zeros {3, 4}.

**P0.4 (positive multiples): PROVED + exhaustive.** Suppose a pile of powers 3^x (exponents read mod L) sums to a positive multiple of 3^L − 1. Then it has at least 2L tokens. The reason: carrying three 3^i into one 3^(i+1), with 3^L wrapping to 1, never empties the pile and drops 2 tokens each time. The pile ends at digits ≤ 2 with value in [1, 3^L − 1] and ≡ 0, so it ends at 3^L − 1 = all twos, which is 2L tokens. An exhaustive minimum-token search gives exactly 2L for L = 1..6, and min S₃(k(3⁷² − 1)) over k ≤ 20,000 is 144. So the carry-drop representative lives in **[1, M]**, not [0, M). That is the same fix as 371's N′ > 0, now applied to the upper zero set.

**P0.5:** M_ray(joint) = lcm(R, o_L : L shadow-capable) = 163966154111079463951335996286866622653415831762847135191645545483286770432000 (78 digits).

## E1: the mirror on the shadow ray (`e1_399.py`, `e1cone_399.py`)

### The split mirror

On the ray n ≡ 8 mod R (3¹² · 2 | R), the low 13 trits of 2ⁿ are 256's: 1110010000000 read upward, with the nine zeros {3, 4, 6, …, 12}. Write N′ = 2ⁿ − 256 > 0. Then, exactly,

  Σ_up := Σ_{z∈Z, z≥13} 3^z = 3¹³·(3^(D−13) − 1)/2 − N′.

Fold exponents mod L, with e = D − 13 mod 2L and A_L = N′ mod 3^L − 1:

  |Z| ≥ 9 + S₃*(Q_e − A_L),  Q_e = 3¹³(3^e − 1)/2 mod 3^L − 1,  S₃* = digit sum of the representative in [1, 3^L − 1].

Σ_up > 0 is needed for S₃*. Σ_up = 0 is the equation 2⁹(2^(n−8) − 1) = 3¹³(3^(D−13) − 1), which 371 killed by an order closure through 257 (PROVED). It would also mean |Z| = 9 < 11, which 368's floor forbids. So the bound is **PROVED** for each L. The control below shows the hypothesis is load-bearing: drop it and the bound overshoots.

### Part A: the exact joint ray (all A_L = 0). PROVED.

Exact check: S₃*(Q_e) = e for 1 ≤ e < 2L, and = 2L at e = 0, for all 8 moduli. Multiplying by 3¹³ is only a rotation, and the half-turn at e > L stacks twos on ones. So on the exact ray the joint floor is

  9 + min_D max_L e_L* = **10**, reached at D ≡ 14 mod Λ, Λ = lcm(2L) = 786,240.

This matches 371's on-ray picture exactly. 371 read the e = 0 cell as 9 (the plain [0, M) residue) and then killed it by 257. With the [1, M] representative the same cell reads 9 + 2L directly, so the coordinator's P0.3 cross-check lines up: same ray, same 10 at D ≡ 14, and the only disagreement was that one cell's reading, now settled both ways. The mirror alone can't beat 368's 11 on the exact ray, and nothing that only reads residues can. The exact ray agrees with 256 in every one of these moduli, and the only thing that separates them is how many upper trits there are (e). What it does give is the cone: |Z| ≤ 9 + s on the exact joint ray forces D − 13 mod 2L ∈ {1, …, s} for every L, so D sits in just s residues mod 786,240.

### Part B: the exact cone off the exact ray. COMPUTER-ASSISTED.

The question here is which lifts n = 8 + R·t with A_L ≠ 0 can still have a small floor. A floor ≤ 9 + s at (n, D) means

  2ⁿ ≡ 256 + Q_e − X (mod 3^L − 1) for some X ∈ [1, M] with S₃(X) ≤ s.

So I enumerate every (e, X): all 2L values of e and every multiset of ≤ s powers of 3, which is a sound superset. Then I ask whether T = 256 + Q_e − X can be a power of 2 on the ray:

1. 2-part: T ≡ 0 mod 2^v.
2. For every odd prime p | 3^L − 1, T mod p must lie in 256·⟨2^R mod p⟩. This is a coset lens, a necessary condition. The subgroup ⟨2^R⟩ has size ord_p(2)/gcd(ord_p(2), R). For primes already clocked by 72 or 78 it is 1, and T ≡ 256 mod p is forced.

Survivors were then tested exactly against T ≡ 256 mod 3^L − 1.

| L | s = 1 (|Z| ≤ 10) | s = 2 (≤ 11) | s = 3 (≤ 12) | s = 4 (≤ 13) | off-exact-ray survivors |
|---|---|---|---|---|---|
| 72 | 10,368 cand → 1 | 378,432 → 1 | 9.3M → 2 | 175M → 3 | **0** |
| 78 | 12,168 → 1 | 480,636 → 1 | 12.8M → 2 | 260M → 3 | **0** |
| 84 | 14,112 → 1 | 599,760 → 1 | 17.2M → 2 | 0.44G → 3 | **0** |
| 90 | 16,200 → 1 | 737,100 → 1 | 23.9M → 2 | 0.61G → 3 | **0** |
| 96 | 18,432 → 1 | 893,952 → 1 | 30.4M → 2 | 0.85G → 3 | **0** |
| 108 | 23,328 → 1 | 1.27M → 1 | 46.6M → 2 | 1.29G → 3 | **0** |
| 120 | 28,800 → 1 | 1.74M → 1 | 70.9M → 2 | 2.18G → 3 | **0** |
| 144 | 41,472 → 1 | 3.01M → 1 | 146M → 2 | 5.38G → 3 | **0** |

Every survivor is an exact-ray one: (e = 1, X = 3¹³), (e = 2, X = 3¹³ + 3¹⁴), (e = 3, X = 3¹³ + 3¹⁴ + 3¹⁵), plus multiset duplicates such as 3·3¹² = 3¹³. So:

> **Shadow-ray cone (COMPUTER-ASSISTED).** Let n > 8 with 2ⁿ ∈ C₃, n ≡ 8 mod R, and at most 13 zeros below D. Then 2ⁿ ≡ 256 mod 3^L − 1 for all eight L, so n ≡ 8 mod M_ray (78 digits). Also D − 13 mod 2L ∈ {1, …, |Z| − 9} for every L, so D lies in |Z| − 9 classes mod 786,240, and the folded upper zero set is 3¹³ + 3¹⁴ + … + 3^(12 + |Z| − 9) in every modulus. For |Z| = 11, the two upper zeros sit at exponents ≡ 13 and 14 mod lcm(72, 78, …, 144) = 393,120, with D ≡ 15 mod 786,240.

That modulus is R times a 62-digit factor, so inside the R-ray the cone has n-density about 10⁻⁶². Off it, the sampled lifts sit far above any co-weight we care about.

### Part B′: how high the floor sits off the exact ray. MEASURED.

| L | lifts sampled | lowest floor | median floor | highest |
|---|---|---|---|---|
| 84 | 3000 | 61 | 80 | 95 |
| 90 | 3000 | 65 | 86 | 101 |
| 96 | 3000 | 72 | 92 | 109 |
| 108 | 3000 | 80 | 103 | 120 |
| 120 | 3000 | 92 | 114 | 131 |
| 144 | 3000 | 107 | 137 | 149 |

Adding the 72 and 78 maps never raised a single sampled floor. The L map alone already did all the work: a random residue has a digit sum near L, and minimising over 2L clock positions shaves only a little off. **HEURISTIC:** the true minimum over all 1.4e13 lifts at L = 84 is surely lower than the sampled 61, but nothing suggests it comes near 14. Part B makes that question irrelevant up to |Z| = 13 anyway.

### Part C: the L = 128 camouflage break. PROVED (exact).

On the sub-ray n ≡ 8 mod lcm(R, o′₁₂₈), the odd part of A vanishes but A ≡ −256 mod 512. CRT gives A* = (odd part)·256 = (3¹²⁸ − 1)/2. That is half the modulus, and Q_e − (3^L − 1)/2 ≡ Q_(e+L). It is a half-turn of the D-clock, nothing more. The L-map floor is 1 at e = 129 (joint floor 10 at D ≡ 14,990 mod 29,952). The 2-adic wall moves the clock; it doesn't break the mimicry.

### E1 controls (`ctrl_399.py` → `raw/CTRL_E1.txt`)

| control | result |
|---|---|
| cone-lens recall: genuine 2^(8+Rt) mod 3^L − 1, L = 84, 90, 108, 144 | 1200/1200 pass every lens ✓ |
| cone-lens selectivity: random residues | 0/12,000 pass ✓ |
| planted Y ∈ C₃ with 256's low trits, Σ_up > 0, L = 12, 24, 36, 72 | 11,984 checks, bound > truth **0** times, tight 7,226 ✓ |
| **lethal: Σ_up = 0 (256 padded with ones)** | carry-drop bound overshoots 16/16, plain [0, M) bound 0/16. Positivity is load-bearing ✓ |
| base 4 (commensurable): 4^m, m ≤ 400, L = 6, 12 | false floors 0/800 ✓ |
| `blindspot_harness.py --selftest` | SELFTEST PASSED ✓ |

## E2: split-table co-weight 11 (`scoeng399.py`, `one_co399.py`, `verify_co399.py`, `plant_co399.py`)

### What changed in the engine

In 368 the side-B table was [(−2, g)] × top-D, built whole. At co-weight 11 on a period-48 leaf that is C(52,5)·48 = 125M rows. Worse, the lift from stage 48 to 144 built 3^nfree rows per survivor all at once, and *that* was the 6.5 GB.

The split engine does three things differently:

1. It streams side B as 48 buckets, one per top residue d. Each bucket is the g-multiset table shifted by 3^d.
2. It builds base survivors vectorised and lenses them at stage 0 per bucket.
3. It lifts depth-first in chunks of at most 3M rows.

Every row still meets the same primes in the same order, so kill counts add exactly. There is no overflow cap; 368's engine bailed out at 10⁶ base rows per class.

### Regression vs 368 (co-weight 10): bit for bit

| node | 368 (base / kills) | split engine | peak RSS |
|---|---|---|---|
| (1, [1]) | ALIVE 520, {5.6e13: 30697123, 1418632417: 7837, 15121: 30617565, 10512289: 87119, 16569793: 276} | identical | 844 MB (368: 6.5 GB) |
| (2, [2]) | ALIVE 48 | identical | 821 MB |
| (3, [3]) | ALIVE 780 | identical | 844 MB |
| (4, [4]) | dead 827 by 6481 | identical | 383 MB |
| tail j ≡ 0, 71, 142, 213, 284, 355, 426 | base + kills | identical (7/7) | 115 MB |

### Co-weight 11 runs

**Hot tail (j ≥ 22, all 432 residues): CLOSED, COMPUTER-ASSISTED.** `raw/E2_tail_hot.txt`, 5862 s on 2 workers, peak 188 MB per worker. All 432/432 are dead. There were 1,247,156,832 base survivors at stage 36, 6.4× the 194.8M of co-weight 10, and every one was killed at stage 36 by the single lens 530713. Nothing ever needed a lift. At co-weight 10 the same prime did the whole job too, so the tail is a one-prime wall at both levels.

**Cold tail (independent stage path 36 → 108 → 432, base capped at 24 bits).** A 16-residue spot (every 27th) is all dead: 391.9M base, killed by 530713 (391,807,472) and 757 (67,616). The full 432 sweep is running in the background, ~23 s per residue, 117/432 dead so far. It is a cross-check, not needed for the certificate.

**Leaf tree (hot, j = 1..21, then branching): RUNNING, OPEN until it finishes.** Records so far (`raw/E2_tree_hot.txt`):

| node | fate | base | killer / note | time | peak RSS |
|---|---|---|---|---|---|
| (1, [1]) | ALIVE → branches | 3604 | 1336 rows reach stage 432 | 1428 s | 1095 MB |
| (2, [2]) | ALIVE → branches | 96 | | 275 s | 1082 MB |
| (3, [3]) | ALIVE → branches (the 2⁸ spine) | 1923 | | 2019 s | 1086 MB |
| (4, [4]) … (13, [13]) | dead, all ten | 252 to 2062 | 6481 every time | 700 to 1160 s | 644 MB |

This is the same pattern as 368 at co-weight 10. There j = 1, 2, 3 were alive and j = 4 died by 6481 alone; one rung up, 6481 is still the prime that cuts every mid leaf. **The memory problem is gone**: the worst leaf peaks at 1.1 GB, half the 2.2 GB budget, against 6.5 GB at co-weight 10 on the old engine.

At ~17 min per mid leaf on 2 workers, the 8 remaining top leaves plus the children of j = 1, 2, 3 (and the spine walk down to (14, A11), where the relay lemma takes over) need several more hours. They keep running after this report. I'll post the coverage verdict from `verify_co399.py` together with the next build.

**Planted c ≠ 1 controls (`raw/E2_planted_hot.txt`): must stay ALIVE.**

| plant | c | n | D | first zero | leaf fate |
|---|---|---|---|---|---|
| 1 | 238336696018025 | 5 | 35 | 2 | ALIVE (base 504) ✓ |
| 2 | 29541417641 | 5 | 27 | 8 | ALIVE (base 252) ✓ |
| 3 | 147517064184939461 | 5 | 41 | 2 | ALIVE (base 252) ✓ |
| 4 | 30165459163 | 10 | 31 | 15 | ALIVE (base 898) ✓ |
| 5, 6 | | | | | running |

Each is a genuine c·2ⁿ⁺¹ + 1 + 2Σ3^z = 3^D with exactly 11 zeros, checked exactly before the run.

**Status of "wt₃(2ⁿ) ≤ D − 12 globally": OPEN, with the tail half closed.** The tail is a complete certificate. The leaf half is the running tree.

## Status ledger

| claim | tag | depends on |
|---|---|---|
| 3^D − 2ⁿ⁺¹ − 1 = 2Σ3^z > 0 when \|Z\| ≥ 1 | PROVED | identity |
| Plain ray residue never 0, = 108 (2Σ = 216) at e = 6, clock period 2L | PROVED (exact) | — |
| Shadow exists iff v₂(3^L − 1) ≤ 8 iff 128 ∤ L | PROVED | — |
| L = 128 leftover A* = (3¹²⁸ − 1)/2 is a half-turn, floor stays 10 | PROVED (exact) | — |
| Positive multiple of 3^L − 1 needs ≥ 2L tokens | PROVED + exhaustive L ≤ 6 | — |
| Split mirror bound \|Z\| ≥ 9 + S₃*(Q_e − A_L) on the R-ray | PROVED | 371's 257 closure (Σ_up > 0) |
| Exact joint ray: floor 10 at D ≡ 14 mod 786,240 | PROVED | — |
| **Cone: \|Z\| ≤ 13 on the R-ray ⇒ n ≡ 8 mod M_ray (78 digits), D in \|Z\| − 9 classes mod 786,240** | COMPUTER-ASSISTED | lens enumeration, 8 moduli |
| Off-exact-ray floors 61..149 | MEASURED (3000 lifts per L) | — |
| Split engine = 368 engine row for row | COMPUTER-ASSISTED (regression 11/11 records) | — |
| Co-weight 11 tail (j ≥ 22) closed | COMPUTER-ASSISTED | eng324 lenses, 530713 |
| Co-weight 11 leaves j = 4..13 dead | COMPUTER-ASSISTED | 6481 |
| wt₃(2ⁿ) ≤ D − 12 for all n > 8 | OPEN (tree running) | tree + coverage |

## Audit 269

| check | result |
|---|---|
| P0.3 sign, done before anything else | positive, 216 never 0 ✓ |
| Regression co-weight 10 vs 368, bit for bit | 4 leaves + 7 tail residues identical ✓ |
| Memory budget ≤ 2.2 GB per worker | 1.1 GB worst (leaf j = 1) ✓ |
| Planted c ≠ 1 survive | 4/4 so far ✓ |
| Cone-lens recall / selectivity | 1200/1200, 0/12,000 ✓ |
| Lethal: drop positivity | bound overshoots 16/16 ✓ (hypothesis is load-bearing) |
| Base 4 | 0 false floors ✓ |
| Harness selftest | PASSED ✓ |
| Name scan | NAME SCAN CLEAN ✓ |
| Cold tail cross-check | 16/16 spot dead; full sweep running |
| Tree coverage walk | pending tree |

## What I'd weld next

1. **Weld the cone to the tree.** At \|Z\| = 11 on the R-ray, the cone says both upper zeros sit at exponents ≡ 13, 14 mod 393,120 and D ≡ 15 mod 786,240. That is a two-term exponential equation, 2ⁿ = (3^D − 1)/2 − Σ_low − 3^a − 3^b, with a, b and D all pinned to tiny classes. A 324-style lens on *that* equation (n huge, three free exponents in known classes) should die at once. That would close the shadow ray at co-weight 11 without needing the global tree.
2. **The size link is the only thing left that can see D.** Every residue map reads e = D − 13 mod 2L and nothing else, which is why the exact ray floors at 10. Feeding 3^(D−1) < 2ⁿ < 3^D into the class picture (D ≈ n·log₃2 with n ≡ 8 mod M_ray) would tie the D-classes to the n-classes. Whether D ≡ 14, 15 mod 786,240 is even reachable on n ≡ 8 mod M_ray is a clean question for a continued-fraction walk.
3. **6481 is the mid-leaf wall at both co-weight 10 and 11.** It is worth asking why: its 3-clock and 2-clock against the period-48 leaf base. If it keeps killing at s = 12, the leaf tree scales linearly and co-weight 12 is just CPU.

---

## Addendum (posted with Build 405): the co-weight 11 tree finished, and the coverage walk is COMPLETE

- `raw/E2_tree_hot.txt` ends with `DONE TREE: 41 certificates, 0 open [17387s]`. The last live branch was the padded spine; it walked down to (14, A11) and died there to the all-padding relay lemma (193, 257), exactly as planned.
- `verify_co399.py` needed a one-line fix: the tree's certificates carry a third field (the reason), which the original unpacking choked on. With that fix, both runs below agree:
  - tree + hot tail: `coverage walk 83 nodes; certificates used 41 of 41; folded tail 432/432 dead: True; uncovered branches 0` → **COMPLETE** (`raw/verify_hot_tailhot.txt`)
  - tree + independent cold tail: same line → **COMPLETE** (`raw/verify_hot_tailcold.txt`)
- 6481 did the heavy lifting at the mid leaves again; 282429005041 and 150094634909578633 took over deeper down the spine.

**Status change:** "wt₃(2ⁿ) ≤ D − 12 for all n > 8" moves from OPEN to **COMPUTER-ASSISTED** (tree certificates + folded tail, tail checked twice by independent stage paths).
