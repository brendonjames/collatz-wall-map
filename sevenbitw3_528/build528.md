# Build 528: seven bits against three trits, the r = 6 reach machine, and a stage A scout

**Folder:** `sevenbitw3_528/` · **Read-only deps:** `sixbitclose_506/`, `sixbit480_486/`, `sixbitw3_457/`, `nafpoly487/`, `reposync411/`, `harness294/` · **Verify:** `python3 -I -B sevenbitw3_528/scripts/verify528.py` → `raw/verify.txt`

## The equation on the bench

$$1 + 2^f + 2^g + 2^h + 2^i + 2^j + 2^k \;=\; 3^a + 3^b + 3^c, \qquad 0 < f < g < h < i < j < k.$$

The left side is a number with exactly seven 1-bits. The right side is a number you can build from exactly three powers of 3, repeats allowed. The bottom bit is forced: three odd numbers add up to an odd number, so the 2^0 bit has to be there. That leaves six free bits.

This is the next rung up from the six-bit builds. The question is the usual one: is the list of collisions finite and small, and can a sieve prove that nothing hides up high?

## P0, part 1: the census to k ≤ 220

### How the C census works

`scripts/census7bit528.c` (built to `/tmp/census528`) walks every choice of six free bits under k ≤ 220. That's 147,008,598,660 septuples. For each one it does a cheap necessary test mod 3^39: write the low 39 ternary digits of the bit sum and require that their digit sum is ≤ 3.

Why that test can't throw away a real solution: a sum of three powers of 3 has ternary digits that sum to at most 3. If the three exponents are distinct, you get three 1-digits. If two are equal you get a single 2. If all three are equal, the sum is 3^(a+1), a single 1. Reducing mod 3^39 only keeps the low digits, so the digit sum there is still ≤ 3. Survivors are printed, and `scripts/p0_528.py` rechecks each one as an exact big-integer identity.

Run time: 705 s on 3 threads (`raw/P0_census_k220_time.txt`).

### What came out

**57 candidates, and all 57 are exact solutions.** The filter is tight enough that it lets through no false positives at all. (COMPUTER-ASSISTED, complete for k ≤ 220)

- **The largest solution has top bit 2^22**: 4785165 = 1 + 2^2 + 2^3 + 2^10 + 2^16 + 2^19 + 2^22 = 3^2 + 3^7 + 3^14. From k = 23 to k = 220 there is nothing at all. The largest trit exponent that ever shows up is 14.
- **33 solutions have three distinct trit exponents and 24 use a repeated one.** Some examples of the repeated kind:
  - 731 = 3^0 + 3^0 + 3^6
  - 354321 = 3^3 + 3^11 + 3^11
  - 1594377 = 3^3 + 3^3 + 3^13

  So any count that only allows strict a < b < c sees 33, not 57.
- **Top-bit spread:** the solutions are spread over k = 7..22. The busiest k is 14, with 8 solutions. k = 15 has no solutions at all, then a few more turn up at 16..22, and then it goes quiet for good.
- **Brute-force cross-check:** a brute force over all 6-subsets of 1..40 that doesn't use the C filter finds the same 57. verify528 repeats it fresh up to 1..24. (COMPUTER-ASSISTED)

### Picture: why it goes quiet

Think of the bit side as a ruler with seven notches and the trit side as a ruler with three heavy weights. To balance, the three weights have to reproduce the bit pattern *in base 3*. Once k gets large, the bits are spread so far apart that the number's ternary digits look random. A random ternary string of length L has digit sum around L, not 3. Each extra ternary digit is another chance to break the "digit sum ≤ 3" rule, so the pool of candidates shrinks geometrically as k grows. A count of about 1.5·10¹¹ septuples against a pass rate of roughly (3/L)^(L−3) is effectively zero past k ≈ 25. (HEURISTIC; the actual emptiness up to 220 is COMPUTER-ASSISTED)

## P0, part 2: the two pins

Two congruences pin down the shape of any solution. They are proved on paper and checked on all 57 solutions.

**The mod 8 pin.** Powers of 3 alternate 1, 3, 1, 3, … mod 8: 3^e ≡ 1 when e is even and 3 when e is odd. So the right side is ≡ 3 + 2·(number of odd trit exponents) mod 8. On the left, only 1 + (the free bits among 2^1, 2^2) contribute mod 8. Each solution has to satisfy that match. (PROVED; it holds on all 57)

**The mod 3 pin (when a ≥ 1).** If every trit exponent is ≥ 1, the right side is ≡ 0 mod 3. On the left, 2^e ≡ (−1)^e mod 3, so the left side ≡ 1 + #even − #odd over the six free bits. With #even + #odd = 6, that is 7 − 2·#odd ≡ 0 mod 3, which forces #odd ∈ {2, 5}. In the sieve this is written as MASK = 36 (bits 2 and 5 set). (PROVED; the only odd counts observed are 2 and 5)

The branch split: **18 solutions have a = 0 and 39 have a ≥ 1.**

## P0, part 3: the r = 6 reach machine

### What "reach" means here

Fix the prime 65537. The powers of 2 cycle mod 65537 with period 32. A pair of clocks running together sweeps out 16 distinct pair-slots. The question: how many residues mod 65537 can you hit as a sum of r free powers of 2, with the odd-count rule from the mask applied? That's the reach R(n), where n is the clock length. The lens kills a candidate exactly when the residue it needs is outside the reach, so a small reach means a sharp lens.

### The proof

`scripts/reach6_528.py` reuses 487's carry automaton (`nafpoly487/`, imported read-only) and widens it to r = 6. The automaton reads the exponent pattern one clock position at a time, tracks carries in a finite state, and turns "how many distinct sums" into a linear recurrence. Once that recurrence is pinned down, the count is a polynomial in n from some point on.

- **Mask 36 (odd count 2 or 5):** the subset machine has 35,528 states and a minimal window of K = 857. **PROVED for every even n ≥ 12:**

  $$R(n) = 1 + \frac{478016\,n - 196592\,n^2 + 23520\,n^3 - 80\,n^4 - 146\,n^5 + 7\,n^6}{240}$$

  It gives R(16) = 53185, which is **exactly the reach the sieve measures for 65537** (`raw/E1_stageA_step128.txt` line 3: "6-term reach (mask 36) 53185 / 65537"). The starting point is sharp: at n = 10 the true count is 1025 while the polynomial gives 1005, so it only kicks in at 12. (PROVED by the automaton; COMPUTER-ASSISTED cross-match with the sieve)
- **Mask 127 (any odd count):** a much smaller window, K = 61, proved from n ≥ 8, with R(16) = 56833.

What that means in shop terms: with six free powers, 65537 sees 53185 of its 65537 slots, about 81%. So it kills roughly one candidate in five on its own. That's a blunt blade compared with the five-power case (27905/65537, about 43% reach). Six free bits are a lot of freedom, which is why the 480 wheel and the follow-up primes have to do the heavy lifting below.

## E1: the sieve, widened to six free powers

`scripts/sieve528.c` is a copy of 486's multiset meet-in-the-middle sieve, widened from NF ≤ 5 to NF ≤ 6. The header says what changed. Each half side is a sorted triple of free exponents (3 + 3), which gives 5,984 multisets on each side, joined through a hash table. Stage A walks the cells (2-adic part e, plus residues mod the lens primes). For each cell it runs:

1. 65537 alone,
2. a joint clock-32 match,
3. a clock-160 and clock-480 tuple lift,
4. the pair 97 × 414721,
5. then 23041.

### Regression

At NF = 5, STEP 512, sieve528 reproduces 486's archived `E1_stageA_step512.txt` **line for line** (timings ignored). verify528 reruns it fresh. (COMPUTER-ASSISTED)

### STEP 128 (every 128th cell)

`raw/E1_stageA_step128.txt`, 54 s:

| stage | count |
|---|---|
| cells | 4,210,688 |
| killed by 65537 alone | 793,309 |
| stage-1 survivors | 3,417,379 |
| joint clock-32 cells | 1376 (3125 multisets) |
| clock-480 cells | 1360 (2,881,002 tuples) |
| after 97 + 414721 | 580 cells (1459 lift pairs) |
| **after 23041** | **3 states** |

### E2: the last three

`raw/E2_refine_step128.txt`: 486's greedy refiner (run read-only, with a prime pool of 17,974 primes below 200,000) picks off all three states with the **single prime 241**. That prime has a 2-clock of 24 and a 3-clock of 120, and its lifts don't grow (growth 0.0041). **ALL DEAD.** (COMPUTER-ASSISTED)

The queue suggested trying 506's deep killers 25601, 61441 and 40961. Those primes are in the refiner's pool, but 241 ended every state before the refiner reached them.

### STEP 16 (every 16th cell, 8× denser)

`raw/E1_stageA_step16.txt`, 206 s on 4 threads, and `raw/E2_refine_step16.txt`:

| stage | count |
|---|---|
| cells | 33,570,816 |
| killed by 65537 alone | 6,328,538 |
| stage-1 survivors | 27,242,278 |
| joint clock-32 cells | 11,033 (22,677 multisets) |
| clock-480 cells | 10,886 (21,928,451 tuples) |
| after 97 + 414721 | 4421 cells (10,728 lift pairs) |
| **after 23041** | **44 cells, 48 states** |

**All 48 states die to the prime 241, and every one of them dies to that prime alone.** (COMPUTER-ASSISTED)

### 241 is the hidden closer

At both sample densities, every state that gets past the 480 wheel and 23041 dies to the same small prime. That's 3/3 at STEP 128 and 48/48 at STEP 16. Here's why 241 is such a good fit:

- 2 has order 24 mod 241 and 3 has order 120.
- So the 2-clock of 241 divides the 480 wheel's clock (24 | 480), and the 3-clock divides 480 too.
- That means 241 reads exactly the residue information the stage-A state already carries, so it doesn't have to lift: each surviving state fixes the bits mod 24 and the trits mod 120.
- With only 1^3 × 1^6 lifts and growth 0.0041, the test is one table lookup, and the lookup fails.

Think of 241 as a tooth on the same gear as the 480 wheel, missing from the stage-A cascade. (HEURISTIC as an explanation; the 51/51 kills are COMPUTER-ASSISTED)

**Next-build idea:** put 241 straight into stage A as a sixth lens, right after 23041. It costs nothing, and it would let full stage A report 0 states without a refine pass.

### Full stage A

Full stage A would take about 2 h at this rate. That doesn't fit the 12-minute "if fast" budget, so it was not run. **Full stage A is OPEN**; the STEP 128 and STEP 16 samples are the scout.

## Lethal controls

`raw/CTRL_plants_stageA.txt`. I planted 4 genuine identities of the form 3^a + 3^b + 3^c − E = (six powers of 2, all exponents ≥ 18), with odd counts 2 and 5. Here is one:

  3^1 + 3^9 + 3^11 − E = 2^19 + 2^33 + 2^64 + 2^90 + 2^112 + 2^202.

- **4/4 survive every stage with their own state still present.**
- **4/4 die** when E is nudged by 2^200.

So the sieve isn't killing things blindly. (COMPUTER-ASSISTED)

A note on the planting code: the first version of `fix()` (which repairs the odd count) flipped one element by +1 and looped forever. It now cycles through elements.

## Claims

| Claim | Tag |
|---|---|
| Complete solution list for k ≤ 220: 57 solutions (33 strict, 24 with a repeated trit), largest top bit 2^22 | COMPUTER-ASSISTED |
| The mod 3^39 digit-sum filter can't lose a solution | PROVED |
| mod 8 and mod 3 pins (odd count of the free bits is 2 or 5 when a ≥ 1) | PROVED |
| r = 6 reach polynomial for mask 36, for every even n ≥ 12; sharp start | PROVED (automaton) |
| R(16) = 53185 matches the sieve's 65537 reach | COMPUTER-ASSISTED |
| sieve528 at NF = 5 is identical to 486 | COMPUTER-ASSISTED |
| STEP 128 stage A at NF = 6: 3 states, all killed by 241 | COMPUTER-ASSISTED |
| STEP 16 stage A at NF = 6: 48 states, all killed by 241 | COMPUTER-ASSISTED |
| 241 is a free extra gear on the 480 wheel (2-clock 24, 3-clock 120) | HEURISTIC |
| 4/4 plants survive, 4/4 nudges die | COMPUTER-ASSISTED |
| No solutions beyond k = 220 | OPEN (the sieve samples are evidence, not proof) |
| Full stage A at NF = 6 | OPEN (about 2 h) |
| Why the list goes quiet past k ≈ 22 (ternary digits look random) | HEURISTIC |

## Files

- `scripts/census7bit528.c`, `scripts/p0_528.py`, `scripts/reach6_528.py`, `scripts/sieve528.c`, `scripts/drive528.py`, `scripts/verify528.py`
- `raw/P0_census_k220_cand.txt`, `raw/P0_census_k220_time.txt`, `raw/P0_census.{txt,json}`, `raw/P0_reach_r6.{txt,json}`, `raw/P0_reach_r6_mask25.txt`, `raw/E1_stageA_step128.txt`, `raw/E2_refine_step128.txt`, `raw/E1_stageA_step16.txt`, `raw/E2_refine_step16.txt`, `raw/CTRL_plants_stageA.txt`
