# Build 302: Forward-doubling carries and the run-count sieve

Folder: `carrydeficit302/`
- `scripts/carrydeficit302.py`: modes P0 and E2.
- `scripts/runsieve302.py`: the signed sieve.
- `scripts/twofree302.c`: direct scan for 2-free powers of 2.
- `scripts/ghostchase302.py`: the order chase.
- `raw/`: P0.txt, E2.txt, E1.txt, GHOST.txt.

## The short version

This build adds a fourth way to measure a hypothetical 2ⁿ that uses only the trits {0, 1}: the number R of separate blocks of 1s in its base-3 string. In run coordinates, any such power of 2 satisfies one signed equation:

  **2ⁿ⁺¹ + 1 = 3^b₁ − 3^a₂ + 3^b₂ − … − 3^a_R + 3^b_R**

That is 2R − 1 powers of 3 with alternating signs. R is truly a new axis. A string like 1³⁰0³⁰1³⁰ clears every existing floor at once: weight 60, co-weight 30, annihilator order 31. In run coordinates it is just three signed powers.

Where the ladder stands:

| R | status | how |
|---|---|---|
| 1 | **PROVED** (by hand) | only n = 0, 2 |
| 2 | **COMPUTER-ASSISTED**, closed | signed sieve: 66 nodes, all dead or in the small-n list; only n = 8 |
| 3 | **reduced, OPEN** | sieve leaves 30 "ghost threads" (all are fake lifts of n = 8). The simplest ghost family is **PROVED** dead by a 3-line order chase. |
| 4 | **probe, OPEN** | half the tree (L_b = 144, depth 14, 25 min): 404 nodes, 139 killed, 94 open at budget; the all-ones half overflowed and was stopped |
| any R | **MEASURED** | no 2ⁿ with only trits {0, 1} for 8 < n ≤ 10¹⁰. The deepest bottom window of 0/1 trits for n > 8 is 55 trits long. |

**New standing floor (COMPUTER-ASSISTED): every 2ⁿ ∈ C₃ with n > 8 has at least 3 runs of 1s (R\* = 3).** R = 3 is not closed. The obstruction is structural and worth understanding (§E1.4). In short: a sieve that works purely by congruences cannot tell the true n = 8 relation apart from copies of it with the exponents shifted by a common period. Killing those copies takes a size argument, or an order chase like the one in §E1.5.

The forward-doubling lens in the brief is real arithmetic, but it adds nothing new. The rigidity S₃(2ⁿ⁺¹) = S₃(2ⁿ⁺²) = 2S₃(2ⁿ) is just "2ⁿ ∈ C₃" restated. The weaker coincidence S₃(2ⁿ⁺¹) = S₃(2ⁿ⁺²) shows up for 3.2% of n.

---

## P0. Premise checks (`raw/P0.txt`)

**P0.1 Run identity (PROVED).** Take each block of 1s running over the trit positions [a, b). It is worth (3^b − 3^a)/2. Since 2ⁿ ≡ 1 mod 3, the bottom trit is 1, so a₁ = 0. Multiply everything by 2 and move the 3⁰ = 1 term to the left to get the signed equation. Checked:
- n = 0: 3 = 3¹.
- n = 2: 9 = 3².
- n = 8: 513 = 27 − 243 + 729.
- The same identity holds for 2000 random members of C₃.

**R = 1 by hand (PROVED).** The equation is 2ⁿ⁺¹ + 1 = 3^b.
- For n ≥ 2, the right side is 1 mod 8, so b is even, b = 2c.
- Then (3^c − 1)(3^c + 1) = 2ⁿ⁺¹. That is two powers of 2 that differ by 2, so they must be 2 and 4.
- So c = 1 and n = 2. Together with n = 0, those are the only solutions.

**P0.1c Zero-gap wake-up lemma (PROVED).** This corrects the brief's version. For the string 1^B 0^G 1^T:

  **min(G + 1, B + T) ≤ A_Q ≤ B + T.**

Upper bound: the plain monomial X^T is a legal annihilator. Multiplying by it lines the zero gap up with the window it has to kill. So the brief's "B + T + 1" is one too high.

Lower bound: take a recurrence of order r ≤ G. Running it forward across G zeros forces the next digit to be 0, unless the window pokes out past the top. Running it backward forces the digit below the gap to be 0, unless the window pokes out past the bottom. Making both escapes possible costs r ≥ B + T.

Measured values:
- 1³⁰0³⁰1³⁰: A_Q = 31 exactly.
- 1³⁰0³⁰1³⁰0³⁰1³⁰ (R = 3): A_Q = 31.

**P0.2 Forward doubling (PROVED, asserted on 1000 random cases).** For X ∈ C₃:
- 2X has digits 2ε_j with no carries.
- 4X = 3X + X has digit j equal to ε_j + ε_{j−1}, again with no carries.
- So S₃(2X) = S₃(4X) = 2w.
- 4X contains exactly w − R twos, one at each spot where two 1s sit next to each other.

Census for n ≤ 5000:
- S₃(2ⁿ⁺¹) = S₃(2ⁿ⁺²) holds for 159 values of n (3.2%).
- The full rigidity holds only at n = 0, 2, 8, which is exactly the C₃ list again.
- The difference S₃(2ⁿ⁺²) − S₃(2ⁿ⁺¹) averages 0.622 and ranges over −136 … 130.

**n = 8 and the 2-adic pin (exact).** For n = 8, KE = 1 − 513 = −512:
- KE ≡ 0 mod 2⁹, so the n = 8 relation survives at J = 9.
- KE ≡ 512 mod 2¹⁰, so it dies at J = 10.

This is the brief's "513 − 1 = 2⁹".

---

## E1. The signed run-count sieve (`scripts/runsieve302.py`)

### E1.1 How it works

- **Patterns.** Fix the bottom k + 1 trits. That fixes which run boundaries lie at or below level k, and their signs. The remaining f = 2R − 1 − |E| boundaries are free, split into f₊ plus terms and f₋ minus terms. The split is set by the parity of |E|.
- **Base stage.** This is exact over the integers mod M = 2^J · ∏ ℓ, using about 60 bits of primes whose 3-order divides L_b = 576 (or 144 for R = 4).
- **n-classes.** The 3-adic class of n comes from the trit pattern (the discrete log of 2 at level k). The 2-power part of n runs over 2^A classes.
- **Search.** The free sums are found by meet-in-the-middle over multisets of residues. Value-only sums are decoded afterwards, which saves memory.
- **Lift stage.** Each survivor is checked one lens prime at a time. Its exponents are lifted e → e + L_b·j for the prime's own period, again by meet-in-the-middle. The lens set is 257, 17497, 52489 plus pool primes under Lx = 2⁸·3⁷. An extra 2-adic lens at 2¹⁰ is valid because n + 1 ≥ 10.
- **Pattern bookkeeping.** If a pattern already shows all 2R − 1 boundaries, the number has fewer than k + 1 trits and falls into the direct small-n list.

There were two engineering fixes this round:
1. The lift stage now caches power tables and tests the cheapest prime first.
2. The class lookup in `tau` used to scan all of range(ord₂(ℓ)) linearly. That scan was the real bottleneck. It now uses an exact CRT, about 300 times faster.

R = 2 reproduces exactly after the changes: 66 nodes, 22 dead by count, 22 dead by sieve, 21 small, and only n = 8.

### E1.2 Planted controls (lethal gauntlet)

I searched for odd c with c·2ⁿ ∈ C₃, n ≥ 12, and few runs, then reran the sieve on c·2ⁿ, with the multiplier in both the residue target and the 3-adic pin. I followed the true trit path level by level.

| plant | trits (low → high) | R | result |
|---|---|---|---|
| 4087·2¹² | 1000111111111101 | 3 | alive at every level 6 … 15, then lands in the small bucket |
| 23549·2¹³ | 100011000000011111 | 3 | alive at every level 6 … 17, then small bucket |
| 2423·2¹³ | 1100000110011011 | 4 | alive at every level 6 … 15 (L_b = 144), then small bucket |

Two things stand out:
- The true class always survives, so the sieve never kills a real solution.
- In the planted runs the sieve is razor-sharp: the true solution is usually the **only** survivor at its level. When the sieve stalls on the real 2ⁿ, that is therefore saying something about 2ⁿ, not about a blunt tool.

The remaining controls:
- n = 8 survives at J = 9 and dies at J = 10. Exact, see P0.
- **Base 4.** Every even n gives a {0,1} string, an infinite family with R = 1. The base-3 trick that pins a₁ = 0 (2ⁿ ≡ 1 mod 3) has no base-4 analogue, because the bottom block floats on trailing zeros. A base-4 port of this sieve has to leave that family alive, and the 2-adic pin, which is the sieve's strongest weapon, simply does not exist there.
- **Base 5.** For n ≤ 20000, only n = 0 gives a {0,1} string.

### E1.3 Results

- **R = 2: closed** (COMPUTER-ASSISTED). Only n = 8.
- **R = 3: run to depth 16 on 4 shards.** 392 nodes in total: 163 killed by the sieve, 34 small-n, **30 open leaves** at depth 16 (shards: 6 + 0 + 10 + 14). The all-ones shard alone took 33 min. All open leaves are listed in `raw/E1.txt`. Every one has one of these shapes:
  - `1^a 0^…` for a = 3, 4, 5, 6, and the all-ones and near-all-ones threads `1^16`, `1^15 0` and similar (14 leaves);
  - `111001 0^…` (the n = 8 string followed by zeros);
  - `111001 0^g 1^…`;
  - `111 0^g 1^…`.
- **R = 4 (L_b = 144): probe.** Shard 0: 404 nodes, 139 killed, 94 open when the 1500 s budget ran out. Shard 1 (the all-ones subtree) stalled on its first level-6 node, where the survivor count hit the cap, and was stopped after more than 30 min. **OPEN**, as expected: the same ghost mechanism applies, with more room.

### E1.4 Why R = 3 stalls: anchor ghosts (diagnosed exactly)

I dumped the surviving fake solutions on the open leaves (`/tmp/diag302.py`, copied into raw/E1.txt):

- `111001 0¹¹`: 576 survivors. All of them sit in n-class (8, 8) with plus = minus = (e): the zero pair +3^e − 3^e, for every e mod 576.
- `111 0¹⁴`: 597 survivors, of the form plus (e, 6), minus (e, 5). That is the n = 8 relation 27 − 3⁵ + 3⁶ with the 5 and 6 pushed up by a period (a₂ ≡ 5, b₂ ≡ 6 mod L), plus a zero pair.

The mechanics: every lens prime sees the exponents only mod its period, and sees n only through 3-smooth orders. Take the true relation 513 = 27 − 243 + 729 and copy it with all exponents moved up by multiples of a common period. Then pin n ≡ 8 along the 3-adic thread. The copy satisfies **every** congruence the sieve can ask. Adding primes cannot help, because the shift just becomes the new lcm. This is a wall for congruence sieves, not a matter of tuning.

The hand argument below breaks this wall for the simplest ghost.

### E1.5 The one-pair n = 8 ghost is dead (PROVED, `raw/GHOST.txt`)

The thread `111001 0…` with two free boundaries is exactly the equation

  2ⁿ⁺¹ + 1 = 513 + 3^x − 3^y  ⇔  **2⁹(2^a − 1) = 3^y(3^c − 1)**, where a = n − 8 ≥ 1 and c = x − y ≥ 1.

The chase:
1. **2-adic size.** v₂(3^c − 1) is 1 for odd c and v₂(c) + 2 for even c. It must equal 9, so v₂(c) = 7 **exactly**: 128 divides c, but 256 does not.
2. **Pass to the 2 side.** ord₁₉₃(3) = 16 divides c, so 193 divides 3^c − 1, so 193 divides 2^a − 1. Since ord₁₉₃(2) = 96, 96 divides a, and in particular 16 divides a.
3. **Pass back to the 3 side.** ord₂₅₇(2) = 16 divides a, so 257 divides 2^a − 1, so 257 divides 3^c − 1. Since ord₂₅₇(3) = 256, 256 divides c. That contradicts step 1. ∎

A brute-force cross-check over a, c ≤ 400 finds no solutions.

This is the ping-pong that congruence sieves cannot do on their own. The **exact** 2-adic valuation is a size statement: it caps v₂(c) from above. A congruence can only say "divisible by", never "not divisible by more". The prime 257 has a 3-order of 256, so it is the trap that springs on that cap. This also explains why the brief's lens prime 257 matters: it bites here, through the exact valuation, not as a plain filter.

The multi-pair ghosts, such as `111 0^…` with two shifted terms plus a zero pair, give S-unit equations with 4 or more terms. A single-valuation chase does not close those. They stay **OPEN**.

### E1.6 Direct measurement (`scripts/twofree302.c`)

I scanned every n ≤ 10¹⁰ for 2ⁿ mod 3³⁹ having no trit 2 in its bottom 39 trits:
- 1071 window survivors.
- Each was rechecked exactly mod 3⁴⁰⁰.
- Only n = 0, 2, 8 are fully 2-free.
- For n > 8, the longest bottom run without a 2 is 55 trits (n = 301897878 and n = 8216917676).

**MEASURED: no 2ⁿ ∈ C₃ with 8 < n ≤ 10¹⁰, for any R.**

---

## E2. The four axes (w, s, R, A_Q) (`raw/E2.txt`)

Exact links, for D trits:
- w + s = D.
- The top and bottom trits are both 1, so there are R runs of 1s and R − 1 runs of 0s. Hence 1 ≤ R ≤ min(w, s + 1).

Check with 2⁸ = 100111₃: D = 6, w = 4, s = 2, R = 2, A_Q = 3.

The axes are independent (PROVED by example):

| string | w | s | R | A_Q |
|---|---|---|---|---|
| 1³⁰0³⁰1³⁰ | 60 | 30 | 2 | 31 |
| 1³⁰0³⁰1³⁰0³⁰1³⁰ | 90 | 60 | 3 | 31 |
| 1²⁰0²⁰…1²⁰ (R = 4) | 80 | 60 | 4 | 21 |
| (10)⁴⁰1 | 41 | 40 | 41 | 2 |
| 1¹³ 0 1¹³ | 26 | 1 | 2 | 14 |

- The block strings get past w ≥ 14, s ≥ 7 and A_Q ≥ 13 all at once, with R = 2 … 4. Only the run axis catches them, and today that axis catches R ≤ 2.
- The periodic string has R = 41 but A_Q = 2: the annihilator catches what the run count cannot.

---

## Verdict

1. **Run identity, R = 1 and the wake-up lemma: PROVED.** The lemma's correct form is min(G + 1, B + T) ≤ A_Q ≤ B + T.
2. **New standing run-count floor: runs₁(2ⁿ) ≥ 3 for every n > 8 with 2ⁿ ∈ C₃.** This is COMPUTER-ASSISTED, from the R = 2 closure, and it passed all planted controls.
   - R = 3 is reduced to the ghost threads. The one-pair n = 8 ghost is PROVED dead. The multi-pair ghosts are OPEN.
   - R = 4 is an OPEN probe.
3. **Forward-doubling profile.** The full rigidity is equivalent to C₃ membership itself. S₃(2ⁿ⁺¹) = S₃(2ⁿ⁺²) holds for 159 of n ≤ 5000.
4. **MEASURED:** no counterexample for n ≤ 10¹⁰.

### Audit 269 placement

| finding | status | bucket | closure axis | touches empty cell? |
|---|---|---|---|---|
| run identity 2ⁿ⁺¹ + 1 = Σ ±3^e | PROVED | A | run count R (new 4th axis) | no |
| R = 1 → n ∈ {0, 2} | PROVED | A | R | no |
| wake-up lemma, corrected bound | PROVED | A | A_Q vs gap | no |
| forward-doubling identities | PROVED | A | weight (restated) | no |
| S₃(2ⁿ⁺¹) = S₃(2ⁿ⁺²) census | MEASURED | C | none (coincidence, 3.2%) | no |
| R = 2 closed | COMPUTER-ASSISTED | B | R | no |
| planted c·2ⁿ controls (R = 3, 4) | COMPUTER-ASSISTED | B (control) | R | no |
| R = 3 reduced to ghost threads | COMPUTER-ASSISTED + OPEN | B / D | R | **yes**: the multi-pair ghosts are exactly where the shifted-period copies of n = 8 live |
| one-pair n = 8 ghost dead | PROVED | A | 2-adic size × order ping-pong | partly: it closes one ghost family |
| congruence-sieve wall (period-shift ghosts) | PROVED (mechanism) | D | obstruction | **yes** |
| R = 4 probe | OPEN | D | R | yes |
| no C₃ power for 8 < n ≤ 10¹⁰ | MEASURED | C | direct | no |
| axis independence (w, s, R, A_Q) | PROVED (examples) | A | all four | no |

### Standing benchmarks after 302

The floors for 2ⁿ ∈ C₃, n > 8:
- weight ≥ 14
- co-weight ≥ 7
- A_Q ≥ 13
- **runs ≥ 3** (new)
- direct search: none up to 10¹⁰

**Next useful move:** extend the valuation ping-pong in §E1.5 to the two-pair ghosts. The equation there is 2⁹(2^a − 1) = 3^y(3^c − 1) ± (one more shifted pair). The trick is to pick the prime pair (193, 257) so that it attacks whichever difference carries the exact 2-adic valuation.
