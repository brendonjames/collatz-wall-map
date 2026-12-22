# Build 550: seven-bit weight 3. The a = 0 branch closes across ℕ⁹ at exactly the 18 census values, and stage A of the a ≥ 1 branch is empty: 241 takes its 536,887,296 cells to one state, and the free tooth 7 kills that one

Folder: `sevenbit_241_550/`. Contents: `scripts/`, `raw/` and this file.

**Read-only deps used:** `sevenbitw3_528/` (`sieve528.c`, `drive528.py`, the census and the STEP 128 / STEP 16 runs), `sixbit480_486/` (the a = 0 method and the four deep-2 primes), `sixbitclose_506/`, `nafpoly487/`, `reposync411/`, `harness294/`. Binaries were compiled in `/tmp`. Nothing outside this folder was written.

| file | what it is |
|---|---|
| `scripts/sieve550.c` | 528's sieve with four marked changes: 241 as stage 6, STEP:OFFSET stripes, an E mod 241 argument, and an env switch that pins the cell b = 0. |
| `scripts/drive550.py` | 528's big-integer front end, pointed at sieve550 (plants and single runs). |
| `scripts/run550.sh` | Full stage A in 16 stripes, resumable. |
| `scripts/a0branch550.py` | The a = 0 branch: stages A–E through sieve550, and the exact box F. |
| `scripts/plants_a0_550.py` | Lethal control for the two-trit sieve path. |
| `scripts/ghost550.c` | Deep-2 ghost killer for one, two or three free bits, in C. |
| `scripts/runa0_550.sh` | The a = 0 command sequence (the stages were run in pieces; this is the same sequence in one script). |
| `scripts/straggler550.py` | Cheap-prime killer for the one stage-A state that got past 241. |
| `scripts/verify550.py` | 26 checks. Writes `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`. |

---

## The equation

  1 + 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c,  1 ≤ f < g < … < k,  0 ≤ a ≤ b ≤ c.

528 found 57 solutions with every bit ≤ 2²², and 18 of them have a = 0. Here we go after two complete statements: the whole a = 0 branch, and the whole stage A of the a ≥ 1 branch.

## Part 1: 241 is a free extra tooth

528 noticed that every state surviving its stage A samples died to the single prime 241. Here's why it costs nothing to weld in:

- 2 has order 24 mod 241, and 24 divides 480. A stage-A state already knows every bit exponent mod 480, so it knows them mod 24.
- 3 has order 120 mod 241, and 120 divides 135 · 2¹⁶ (the trit modulus at T = 18) and 135 · 2²² (at T = 24). So the state knows every trit exponent mod 120 too.

So the 241 test needs **no lift at all**: one sum of table lookups on each side and a comparison. (PROVED, by arithmetic; verify550 recomputes both orders.)

**Controls, live in verify550:**

- The four planted stage-A identities from 528 (genuine sums with six free bits ≥ 18, odd counts 2 and 5) all **survive 241 with their own state**, and all four die when E is nudged by 2²⁰⁰. (COMPUTER-ASSISTED)
- **STEP 128 regression:** every count through 23041 equals 528's run (4,210,688 cells, 3 states), and 241 takes it to **0 states**. (COMPUTER-ASSISTED)

## Part 2: full stage A, in 16 stripes

Stage A walks every cell (a, b) with a ≤ b < 2¹⁶, both odd. That's 32,768 · 32,769 / 2 = **536,887,296 cells**. I cut it into 16 stripes by (a >> 1) mod 16, so OFFSET 0 is exactly 528's STEP 16 sample.

| stripe (OFFSET) | stage-1 survivors | clock-480 cells | after 97 · 414721 | states after 23041 | after 241 |
|---|---|---|---|---|---|
| 0 | 27,242,278 | 10,886 | 4,421 | 48 | **0** |
| 1 | 27,245,389 | 9,862 | 3,964 | 57 | **0** |
| 2 | 27,238,893 | 7,791 | 3,311 | 52 | **0** |
| 3 | 27,238,404 | 7,905 | 2,906 | 38 | **0** |
| 4 | 27,238,598 | 9,340 | 3,837 | 68 | **0** |
| 5 | 27,234,437 | 8,131 | 3,164 | 24 | **0** |
| 6 | 27,229,823 | 7,647 | 3,127 | 42 | **0** |
| 7 | 27,234,196 | 8,477 | 3,439 | 34 | **0** |
| 8 | 27,231,400 | 10,095 | 4,036 | 49 | **0** |
| 9 | 27,224,218 | 11,040 | 4,304 | 92 | **3** |
| 10 | 27,228,991 | 7,327 | 3,052 | 43 | **0** |
| 11 | 27,223,927 | 8,489 | 3,202 | 21 | **0** |
| 12 | 27,223,131 | 7,652 | 3,159 | 48 | **0** |
| 13 | 27,222,531 | 8,792 | 3,464 | 72 | **0** |
| 14 | 27,225,143 | 8,765 | 3,573 | 39 | **0** |
| 15 | 27,216,059 | 9,315 | 3,543 | 59 | **0** |

**All 16 stripes finished. 241 kills all but one state.** Across the whole stage, 786 states got through 23041, and 241 killed 783 of them. The other three lines, all in stripe 9, are **one state** with its three trits listed in three orders:

  1 + 2^x₁ + … + 2^x₆ = 3^e₁ + 3^e₂ + 3^e₃, with x ≡ (142, 157, 218, 226, 326, 365) mod 480 and e ≡ (971991, 3541363, 6638067) mod 135·2¹⁶.

Stripe 0 reproduces 528's STEP 16 sample exactly (48 states through 23041).

### The straggler, and a second free tooth

241 was free because both of its clocks divide the state's clocks. So I went looking for more primes like that, and for ones that are nearly free. `straggler550.py` scans every prime below 3·10⁷ for primes where each bit has at most 8 lifts and each trit at most 8. It found a whole family, and **the cheapest ones are free outright: 7, 11, 13, 31 and 61**, with 2-clocks 3, 10, 12, 5, 60 (all dividing 480) and 3-clocks 6, 5, 3, 30, 10 (all dividing 135·2¹⁶). The sieve never used them. 528 picked its locks for the 2-adic buckets and the big clocks, and the small free teeth fell through the gaps.

**7 kills the straggler on its own.** Mod 7, 1 + Σ2^x is 5 and Σ3^e is 1. There are no lifts, because the state already fixes every exponent mod 3 and mod 6. (PROVED by arithmetic, and recomputed live in verify550.)

**Lethal control:** 528's first genuine plant (3⁵ + 3⁴¹ + 3⁹⁷ − E = 2¹⁸ + 2¹⁹ + 2²⁵ + 2⁷⁰ + 2⁷² + 2¹⁰⁰) keeps exactly 1 tuple at 7, and it survives all 45 cheap primes the scan tried. With E nudged by 2²⁰⁰ it dies at 7. (COMPUTER-ASSISTED, `raw/E2_straggler.txt`)

> **Seven-bit weight 3, stage A is closed (COMPUTER-ASSISTED):** every solution with a ≥ 1 has f ≤ 17. All 536,887,296 cells are dead: 241 takes them to one state, and 7 takes that one to zero. Stage A was the 2-hour job 528 priced. The later stages, with fewer free bits, are the next build's, and the free teeth 7, 11, 13, 31, 61 should go into the sieve before then.

## Part 3: the a = 0 branch, closed

With a = 0 the right side is odd, so exactly one bit must be 2⁰. Strip it, and what's left is

  2^g + 2^h + 2^i + 2^j + 2^k + 2^l = 3^b + 3^c,  1 ≤ g < … < l,  0 ≤ b ≤ c.

Six bits against two trits. (Repeated trits are allowed, as in 528's census: 731 = 1 + … = 3⁰ + 3⁰ + 3⁶ is one of the 18.)

**Pins (PROVED by hand):**

- **g ∈ {1, 2}.** 3^b + 3^c = 3^b (1 + 3^(c−b)). The 2-part of 1 + 3^m is 2 when m is even and 4 when m is odd, and 3^b is odd. So the lowest bit is 2¹ or 2².
- **mod 3, b ≥ 1:** each 2^x is ±1 mod 3 (+1 for even x, −1 for odd), and the right side is 0 mod 3. Six terms of ±1 summing to 0 mod 3 means 6 − 2·#odd ≡ 0, so **#odd ∈ {0, 3, 6}**.
- **mod 3, b = 0:** the right side is 1 + 3^c ≡ 1, so 6 − 2·#odd ≡ 1, and **#odd ∈ {1, 4}**. The sieve's cells run over every b mod 2²², so b = 0 sits in the cell b ≡ 0. Because its odd-count pin is different, it gets its own pass with that one cell pinned.

**Threshold T = 24.** The 2-adic log runs mod 2²⁴ and the cells are b mod 2²². Every bit below 24 is either fixed in a slice or free above 23:

| stage | free bits (all ≥ 24) | slices (b ≥ 1 / b = 0) | states after 23041 | after 241 | wall (shared box) |
|---|---|---|---|---|---|
| A: h ≥ 24 | 5 | 2 / 2 | 0 / 0 | 0 / 0 | 8 s |
| B: h ≤ 23 < i | 4 | 43 / 43 | 0 / 0 | 0 / 0 | 87 s |
| C: i ≤ 23 < j | 3 | 441 / 441 | 256 / 0 | 256 / 0 | 320 s |
| D: j ≤ 23 < k | 2 | 2,870 / 2,870 | 512 / 0 | 512 / 0 | 2,450 s |
| E: k ≤ 23 < l | 1 | 9,505 / 8,680 | 512 / 0 | 512 / 0 | 7,119 s |
| F: every bit ≤ 23 | none, exact enumeration of 46,683 numbers | — | — | **18 hits** | instant |

**Box F finds exactly the 18 census solutions**, each re-added in big integers on both sides by verify550. Their odd counts obey the pins: {0, 3, 6} when b ≥ 1 and {1, 4} when b = 0. (COMPUTER-ASSISTED)

### The ghosts: shadows of four exact small identities

241 kills nothing in the a = 0 branch: every state that reaches it is a shadow of an exact identity, and those pass every lock by construction. Read a surviving state with each free bit at its residue mod 480, and the six bits add up **exactly** to a two-trit number. There are four such families.

1. **Split-bit shadows of a five-bit identity.** 2² + 2¹⁰ + 2¹⁶ + 2¹⁹ + 2²² = 3⁷ + 3¹⁴ = 4,785,156. Split one bit into two equal halves (2¹⁹ = 2¹⁸ + 2¹⁸, or 2²² = 2²¹ + 2²¹) and you get the six-bit multisets {2, 10, 16, 18, 18, 22} and {2, 10, 16, 19, 21, 21}. They satisfy the equation exactly but aren't legal, because the bits must be distinct. The sieve can't tell, though: it works mod 480, where 18 + 480s and 18 + 480t are different numbers.
2. **Lifted shadows of two census solutions.** 531,523 = 1 + 2 + 2⁶ + 2¹⁰ + 2¹¹ + 2¹² + 2¹⁹ = 1 + 3⁴ + 3¹², and 531,469 = 1 + 2² + 2³ + 2¹⁰ + 2¹¹ + 2¹² + 2¹⁹ = 1 + 3³ + 3¹². They're genuine, with every bit ≤ 23, so box F counts them. Stage E asks instead for a top bit l ≥ 24 with l ≡ 19 mod 480, and the sieve sees the census identity sitting in that residue class.

The trit side is what hides all four. In every surviving state, the big trit is the census trit (14 or 12) shifted by 230,031,360 = 2¹⁷ · 1,755. Every lock we own reads trits through a 3-clock whose 2-part is at most 2¹⁶, so the shift is invisible to all of them. 241 can't see it either, because its 3-clock is 120.

The ghosts sit in these slices:
| stage | slice (fixed bits) | free residues mod 480 | states | family |
|---|---|---|---|---|
| C | 2, 10, 16 | 18, 18, 22 | 128 | split 2¹⁹ |
| C | 2, 10, 16 | 19, 21, 21 | 128 | split 2²² |
| D | 2, 10, 16, 18 | 18, 22 | 128 | split 2¹⁹ |
| D | 2, 10, 16, 22 | 18, 18 | 128 | split 2¹⁹ |
| D | 2, 10, 16, 19 | 21, 21 | 128 | split 2²² |
| D | 2, 10, 16, 21 | 19, 21 | 128 | split 2²² |
| E | 2, 10, 16, 18, 22 | 18 | 128 | split 2¹⁹ |
| E | 2, 10, 16, 19, 21 | 21 | 128 | split 2²² |
| E | 1, 6, 10, 11, 12 | 19 | 128 | census 531,523 lifted |
| E | 2, 3, 10, 11, 12 | 19 | 128 | census 531,469 lifted |

The b = 0 pass has **0 states** at every stage.

**The fix, as in 486: primes whose 3-clock carries more 2-power than the ghost agrees to.** The four from 486 are 377,487,361 (3-clock 2²¹·9), 754,974,721 (2²²·45), 155,189,249 (2²²) and 230,686,721 (2²²·5). 486 killed its ghosts in Python with one or two free bits. Here stage C has **three** free bits, and 377,487,361 lifts each free exponent 32,768 ways, so a three-bit state has 32,768³ = 3.5·10¹³ lifts. `ghost550.c` does it as a meet in the middle: a hash of the 32,768 values of the last bit, probed by the 32,768² pairs of the first two. Two more savings, both exact:

- states differing only in the order of their two trits are merged;
- when the first two free residues are equal, only u₁ ≥ u₀ is walked (they're interchangeable).

That brings it to about 18 s per three-bit state on one core. Two- and one-bit states take milliseconds.

**Result (COMPUTER-ASSISTED, `raw/E3_a0_ghosts.txt`):**

- **Stages C + D:** 384 distinct ghost states (768 states, with trit-order duplicates merged). **All dead**: 34 after one prime, 338 after two, 12 after three. Wall time 1,971.5 s on two shared threads.
- **Stage E:** 256 distinct states (512 merged). **All dead after the first prime**, 377,487,361. Wall time 0.2 s.
- **Plants: 8 of 8 alive.** These are the split-bit plants with one, two and three free bits, and the two lifted census identities with their own small exponents.

**Lethal control for the ghost killer:** the exact identities themselves (the census pair 531,469 and 531,523 at their own exponents, in stage E), and, 3⁷ + 3¹⁴ − (2² + 2¹⁰ + 2¹⁶) = 2¹⁸ + 2¹⁸ + 2²², and its one- and two-free-bit forms, are fed in as plants. Through 377,487,361 the three-bit plant keeps 46,706 lifts, the ghost next to it keeps 46,764, a perfectly random-looking count. At 754,974,721 the plant keeps exactly 1 lift, its own, and the ghost keeps 0. The plant then survives all four primes. So the killer can't kill a real solution, and the ghosts die because they aren't one. (COMPUTER-ASSISTED)

**Lethal control for the sieve path:** four planted two-trit identities with 5 and 3 free bits ≥ 24 (so they're legal inputs for stages A and C) survive every stage including 241 with their own state, and die when E is nudged by 2³⁰⁰. (COMPUTER-ASSISTED)

> **THEOREM (PROVED pins + COMPUTER-ASSISTED sieve, ghost killer and box).** With a = 0, the equation 1 + 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c has **exactly the 18 census solutions** across all of ℕ⁹.
>
> Here is why. Stages A and B are empty. Every state of stages C, D and E dies to the deep-2 primes. The b = 0 pass is empty. And box F, where every bit is ≤ 23, holds exactly 18 solutions. The largest is 531,523 = 1 + 3⁴ + 3¹².

That closes the first of the two branches. Seven-bit weight 3 as a whole is still OPEN, because the a ≥ 1 branch has stages B onward left.

## Claim tags

| claim | tag |
|---|---|
| 241 needs no lift (orders 24 and 120 divide the state's clocks) | PROVED |
| 4/4 stage-A plants survive 241; 4/4 nudged die; STEP 128 regression 3 → 0 | COMPUTER-ASSISTED |
| Full stage A, all 16 stripes, 536,887,296 cells: 1 state after 241, 0 after 7 | COMPUTER-ASSISTED |
| 7, 11, 13, 31, 61 are free teeth (both clocks divide the state's clocks) | PROVED |
| Seven-bit stage A (six free bits ≥ 18, a ≥ 1) has no solution | COMPUTER-ASSISTED |
| a = 0 branch: exactly the 18 census solutions across ℕ⁹ | PROVED + COMPUTER-ASSISTED |
| 640 ghost states all dead to the deep-2 primes; 8/8 plants alive | COMPUTER-ASSISTED |
| Seven-bit weight 3, a ≥ 1, stages B onward | OPEN |
| a = 0 pins g ∈ {1, 2}, #odd ∈ {0, 3, 6} (b ≥ 1) or {1, 4} (b = 0) | PROVED |
| Box F: exactly the 18 census values | COMPUTER-ASSISTED |
| Every survivor of 241 in the a = 0 branch is a shadow of one of four exact small identities | COMPUTER-ASSISTED |
| Why the locks can't see those shadows (the trit shift is 2¹⁷ · 1,755; every lock's 3-clock has 2-part ≤ 2¹⁶) | PROVED (the 486 argument, unchanged) |
