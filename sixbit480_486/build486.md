# Build 486: the 480 wheel and the 97 · 414721 · 23041 weld kill all of six-bit stage A, and the a = 0 branch closes completely

**Folder:** `sixbit480_486/`. **Read-only deps:** `sixbitw3_457/` (the 107-cell scout, census, pins), `multibit425/` (the 480 lift, the 97 · 414721 refinement, 23041), `reach65537_456/` (ring reach), `reposync411/`, `harness294/`.

**Scripts:**
- `scripts/sieve486.c`: the welded sieve, one engine for two or three trits and one to five free powers of 2. It runs:
  - each lock alone;
  - the joint clock-32 lock as a meet in the middle on **multisets**;
  - the lift to clock 160 (41) and clock 480 (193);
  - the 27^W cell lift tested at 97 and 414721;
  - the 5^W cell lift tested at 23041.

  It has single, plant and batch modes.
- `scripts/drive486.py`: big-int front end and the four stage A plants.
- `scripts/refine486.py`: greedy prime refiner for whatever states get through 23041.
- `scripts/a0branch486.py`: the whole a = 0 branch, with stages A–D sieved and stage E enumerated.
- `scripts/ghost486.py`: kills the 2-adic ghosts of a genuine solution with deep-2 primes.
- `scripts/stageB486.py`: a ≥ 1, stage B, all 17 slices.
- `scripts/verify486.py`

**Raw:**
- `E1_stageA_step512.txt`, `E1_stageA_step128.txt`, `E1_stageA_full.txt`, `E1_stageA_refine.txt`
- `CTRL_plants_stageA.txt`
- `E2_a0_branch.txt`, `E2_a0_ghosts.txt`
- `E3_stageB_g5_timing.txt`, `E3_stageB.txt`
- `verify.txt`, `harness.txt`, `namescan.txt`

## Short version

The equation is still

  1 + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c,

which describes a number with six 1-bits and exactly three 1-trits. Build 457 left it with a census of 22 hits, four pins, and a stage A scout that kept **107** of 1,064,960 sampled cells alive. It priced the full stage A at **12 hours**. This build welds the rest of the old engine onto five free terms. Here is what came out:

- **All 107 scout cells die (COMPUTER-ASSISTED).**
  - Lifting to the 480 wheel keeps 90 of them.
  - 97 · 414721 keeps 7.
  - 23041 keeps **0**.
  - The 4× sample (STEP 128, 4,210,688 cells) goes the same way: 421 → 358 → 29 → **0**.
- **The FULL stage A dies, in 158 s instead of 12 h (COMPUTER-ASSISTED).** The ledger:
  - 536,887,296 cells;
  - 228,596,644 past 65537;
  - **33,056** joint;
  - 25,998 at clock 480;
  - **1,572** after 97 · 414721;
  - **3** after 23041. That is one triple seen from its three cells.
  - The prime **241** kills that triple.

  **So for a ≥ 1, every solution has g ≤ 17.**
- **The a = 0 branch is CLOSED completely (COMPUTER-ASSISTED).** Its solutions are exactly the six census values **739, 811, 2191, 2215, 8749 and 4,785,157**, and there is no other a = 0 solution anywhere in ℕ⁸.
  - The proof needed one new trick. The genuine 4,785,157 leaves a **2-adic ghost** in three slices, and no clock-480 prime can see it.
  - Four primes ≡ 1 mod 2²¹, whose 3-clocks carry a 2²¹ or 2²² factor, kill all 384 ghost states.
- **Stage B (a ≥ 1, g ≤ 17, four free bits ≥ 18): also dead (COMPUTER-ASSISTED).** All 17 slices g = 1…17 are swept, 536 M cells each (2.1 G for g ∈ {1, 2}, where the odd-cell pin does not apply), in 21 min total. One stubborn triple in slice g = 10 got through 23041 and needed five more primes (241, 57601, 4801, 55201, 25601). **So for a ≥ 1, every solution now has g ≤ 17 and h ≤ 17.****
- The speed came from **meeting in the middle on multisets**, not on ordered tuples. 457's scout probed 32,768 ordered left halves per cell. This build probes 528 sorted pairs against a hash of 5,984 sorted triples, which is 62× fewer probes for the same completeness.

## E1: welding the 480 wheel and the three refinement primes onto five free terms

### What gets welded, and why each piece costs what it costs

A cell is an odd pair {a ≤ b} mod 2¹⁶, and the 2-adic log mod 2¹⁸ forces c mod 2¹⁶. It is exactly 457's cell. Each later stage reads the same exponents through a different window:

| stage | prime(s) | 2-clock | 3-clock | what has to lift |
|---|---|---|---|---|
| alone | 65537, 257, 5, 17, 41, 193 | 32, 16, 4, 8, 20, 96 | 2¹⁶, 2⁸, 4, 16, 8, 16 | nothing |
| joint 32 | M = 5 · 17 · 257 · 65537 | 32 | 2¹⁶ | nothing; the 5-multiset mod 32 is found by meet in the middle |
| wheel 160 | 41 | 20 | 8 | each free exponent × 5, so 5⁵ = 3,125 per multiset |
| wheel 480 | 193 | 96 | 16 | each free exponent × 3, so 3⁵ = 243 |
| 97 · 414721 | 97, 414721 | 48, 160 | 48, 2⁹ · 27 | **cell** × 27³ = 19,683; the tuple mod 480 is already enough |
| 23041 | 23041 | 480 | 2⁸ · 45 | cell × 5³ = 125 more |

Here is how the arithmetic goes, and why five free terms are harder than four:
- At the wheel, each lift multiplies the tuple count by 3,125 · 243 ≈ 7.6·10⁵, while the two new primes only divide it by 41 · 193 = 7,913. **So the wheel grows the tuple list about 96×.** I measured 1.5 multisets per joint cell becoming about 150 tuples mod 480 per cell.
- The cell lift is where the kill happens. It has 19,683 lifts, each one tested against about 150 tuples, through a ring of size 97 · 414721 ≈ 4.0·10⁷. That gives 19,683 · 150 / 4.0·10⁷ ≈ **0.07 surviving pairs per cell**. The measurement was 1,572 / 25,998 = **0.060**.
- Then 23041 costs 125 lifts against a ring of 23,041, about 0.0054 per pair. The measurement was 3 / 1,881 = 0.0016.

### The scout cells (MEASURED, then COMPUTER-ASSISTED for the sample)

| sample | cells | killed by 65537 | joint 32 | at 480 | after 97 · 414721 | after 23041 |
|---|---|---|---|---|---|---|
| STEP 4096 (457 regression) | 147,456 | 84,880 | **18** | 11 | 0 | 0 |
| STEP 512 (457's 107) | 1,064,960 | 611,752 | **107** | 90 | 7 | **0** |
| STEP 128 (4× sample) | 4,210,688 | 2,417,840 | 421 | 358 | 29 | **0** |
| **full** | **536,887,296** | 308,290,652 | **33,056** | 25,998 | **1,572** | **3** |

The first two rows reproduce 457's archived counts exactly: 84,880 and 611,752 kills, and 18 and 107 joint cells. The 4× sample is 4,210,688 cells, not the 4,259,840 in the queue. With a = 1 + 256t and b ≥ a there are only that many; the queue's number was 4 × 1,064,960, which ignores the triangle.

457 forecast about **54,000** joint survivors for the full stage. The real count is **33,056**. The forecast overshot because the sampled a values (a ≡ 1 mod 1024) sit on the long side of the triangle (b ≥ a). The rate per cell drifts down as a grows.

### The last triple, and prime 241

The three final states are one triple seen from its three cells:

  (a, b, c) ≡ (1450811, 2569793, 3506193) mod 135 · 2¹⁶ = 8,847,360, with free exponents ≡ (45, 154, 233, 303, 444) mod 480.

It passes nine primes. The greedy refiner then picks **241** (2-clock 24, 3-clock 120). Both clocks already divide the known moduli, so nothing needs to lift, and the residues disagree. The triple dies with growth 0.004. `verify486.py` checks this mod 241 again in plain Python.

> **Stage A theorem (COMPUTER-ASSISTED).** If a ≥ 1, then g ≤ 17. No solution has all five free bits ≥ 18.

### Plants and controls

- **4/4 planted five-free-exponent solutions** survive every stage, from the stage-1 locks through 23041, with their own state in the final list (`raw/CTRL_plants_stageA.txt`). The plants span:
  - small ones, such as 3⁵ + 3⁴¹ + 3⁹⁷ − E = 2¹⁸ + 2²⁵ + 2⁷⁰ + 2⁷³ + 2¹⁰¹;
  - huge ones, such as 3¹³¹⁰⁷⁵ + 3⁷ + 3⁹ − E with free exponents up to 77,776 (E has 207,749 bits);
  - both parity patterns (odd count 0 and 3).

  So the weld does not murder real solutions.
- **Lethal control:** plant 4 with E nudged by 2²⁰⁰, in the same cell, dies at the joint lock.
- **Independent pipeline:** `verify486.py` rebuilds the following in plain Python with no C:
  - the multiset meet in the middle;
  - the 160 and 480 lifts;
  - the 27³ refinement at 97 and 414721.

  It gets the same tuple counts (74, 85, 170 …) and the same surviving pair counts on all 7 STEP 512 cells that reach the refinement.

### Why meeting on multisets is fine

Every multiset of five exponents mod 32, once sorted, splits as (its two smallest) + (its three largest). So "some sorted pair plus some sorted triple hits ρ mod M" is implied by any solution. The search is complete, and dedupe after sorting removes double finds. The engine reproduces 457's ordered-tuple counts to the cell (18 and 107), and it does so with 528 probes per cell in place of 32,768.

## E2: the a = 0 branch, closed all the way down

With a = 0, subtract 1 from both sides. That leaves five bits against two trits:

  2^g + 2^h + 2^i + 2^j + 2^k = 3^b + 3^c,  1 ≤ b < c.

**Pins (PROVED):**
- g ∈ {1, 2}. The 2-part of 3^b(1 + 3^(c−b)) is 2 when c − b is even and 4 when it is odd.
- mod 3: each 2^x is ±1, and the right side is 0. Five ±1's summing to 0 mod 3 need #even − #odd = ±3, so **the odd count among all five exponents is 1 or 4.**

**The threshold choice.** The genuine 4,785,157 has bits at 19 and 22. A threshold of 18 would put it inside a sieved stage, where no congruence can ever kill it. So the threshold is **T = 24**:
- the free bits are ≥ 24;
- the 2-adic log runs mod 2²⁴;
- the cells are b mod 2²², about 4.2 million per slice.

| stage | free bits | slices | cells | joint 32 | states after 23041 | wall |
|---|---|---|---|---|---|---|
| A: h ≥ 24 | 4 | 2 | 8.4 M | 0 | 0 | 0.9 s |
| B: h ≤ 23 < i | 3 | 43 | 180 M | 0 | 0 | 3.0 s |
| C: i ≤ 23 < j | 2 | 441 | 1.85 G | 256 | **128** | 26 s |
| D: j ≤ 23 < k | 1 | 1,715 | 7.19 G | 256 | **256** | 113 s |
| E: k ≤ 23 | 0 | exact enumeration of 13,300 numbers | — | — | **6 hits** | instant |

Stage E finds exactly 457's six a = 0 hits: 739, 811, 2191, 2215, 8749 and 4,785,157.

### The ghost of 4,785,157

Every one of the 384 states that got through 23041 sits in one of three slices:
- (2, 10, 16) with two free bits;
- (2, 10, 16, 19) with one free bit;
- (2, 10, 16, 22) with one free bit.

Those are exactly the slices that **contain the genuine solution** 2² + 2¹⁰ + 2¹⁶ + 2¹⁹ + 2²² = 3⁷ + 3¹⁴.

Here is the mechanism, built by hand. In slice (2, 10, 16), the sieve asks for free bits ≥ 24, so it forces c from 3^c ≡ E − 3⁷ (mod 2²⁴), where E = 2² + 2¹⁰ + 2¹⁶. The genuine c = 14 satisfies 3¹⁴ = E − 3⁷ + 2¹⁹ + 2²². So the forced γ agrees with 14 up to the 2¹⁹ error: **γ ≡ 14 mod 2¹⁷**.

Every lock we own reads c through a 3-clock whose 2-part is at most 2¹⁶:
- 65537 reads 2¹⁶;
- 414721 reads 2⁹;
- 23041 reads 2⁸.

So each lock sees γ and 14 as **the same exponent**. Meanwhile the free exponents 19 + 480t and 22 + 480u match the genuine 19 and 22 on every clock-480 prime. The ghost passes everything because, through those windows, it *is* the real solution. More primes of the same kind can never kill it.

The fix is a prime whose 3-clock carries **more 2-power than the ghost agrees to**. Primes p ≡ 1 mod 2²¹ with 2²¹ | ord_p(3) qualify. The search gave 1,137 such primes with p < 2²¹ · 20,000. I took the four cheapest by lift cost:

| prime | 3-clock | 2-clock | cell lift | tuple lift |
|---|---|---|---|---|
| 377,487,361 = 180 · 2²¹ + 1 | 2²¹ · 9 | 2²⁰ · 15 | 1 | 32,768 |
| 754,974,721 | 2²¹ · 90 | 2²¹ · 90 | 1 | ×12 more |
| 155,189,249 | 2²² | 2¹⁹ · 37 | 1 | ×37 |
| 230,686,721 | 2²² · 5 | 2²¹ · 55 | 1 | ×11 |

- 377,487,361 alone kills all 256 one-free-bit ghosts. It also kills 12 of the 128 two-free-bit ghosts; the other 116 have 32,768² / 3.8·10⁸ ≈ 2.8 random survivors each, as expected.
- The next three primes finish the job. **384/384 ghost states are dead** (`raw/E2_a0_ghosts.txt`, 5 s).

> **a = 0 theorem (COMPUTER-ASSISTED).** The only solutions of 1 + (five powers of 2) = 1 + 3^b + 3^c with 1 ≤ b < c are the six census values 739, 811, 2191, 2215, 8749 and 4,785,157.

- **Plants for the two-trit engine:** 2/2 planted four-free-exponent solutions at T = 24 survive with their own state.

## E3: a ≥ 1, stage B

Stage B fixes g ≤ 17, so E = 1 + 2^g, and lets the four free bits h < i < j < k all sit at ≥ 18. The mod 3 pin says that the free odd count n satisfies n + (g mod 2) ∈ {0, 3}. That gives mask {2} for odd g and {0, 3} for even g. For g ≥ 3 the mod 8 pin still forces a, b and c odd, so the cells are the same 536,887,296 odd pairs. For g ∈ {1, 2} the pin does not apply, and the cells are all 2,147,516,416 pairs.

| g | joint 32 | at 480 | after 97 · 414721 | after 23041 |
|---|---|---|---|---|
| 1 | 4,710 | 1,563 | 24 | 0 |
| 2 | 14,487 | 5,142 | 78 | 0 |
| 3–9, 11–17 (14 slices) | 3,240 – 7,634 each | 1,253 – 3,128 | 0 – 45 | 0 |
| **10** | 4,856 | 1,787 | 15 | **3** (one triple) |

The g = 10 triple is (1175041, 7395851, 8156161) mod 8,847,360, with free exponents (12, 13, 15, 17) mod 480. It is a sticky one: it also passes 241, 57601, 4801 and 55201, which are four primes that each had a better than 99% chance to kill it. **25601** (3-clock 25,600, which divides 8,847,360 times 5) finally kills it, with no lift at all (`raw/E3_stageB_refine_g10.txt`). The verifier confirms in plain Python that the triple really does survive 241. The extra primes were needed; this is not a bookkeeping slip.

Wall time: 989 s for g = 3…17 and 255 s for g ∈ {1, 2}.

> **Stage B theorem (COMPUTER-ASSISTED).** If a ≥ 1, then h ≤ 17. Together with stage A: the two lowest free bits g and h are both ≤ 17.

## What is still open, and its price

For a ≥ 1, solutions now need g < h ≤ 17. The remaining slices are:
- **stage C:** g < h ≤ 17, with three free bits ≥ 18. There are 136 slices, at roughly 40 s each, so about 1.5 h on 4 threads.
- **stages D and E:** two free bits and one free bit. There are 680 and 2,380 slices, each cheap, roughly 1 h together.
- **The ghost of 533,637** = 1 + 2² + 2⁷ + 2¹⁰ + 2¹³ + 2¹⁹ = 3² + 3⁷ + 3¹². It sits in slice (2, 7, 10, 13) with one free bit at 19, which is above the threshold of 18. Exactly as in the a = 0 branch, that slice will leave a ghost that agrees with c = 12 mod 2¹⁷. The deep-2 primes above (2¹⁸ | 3-clock is enough here) are the weapon, and `ghost486.py` already does it for one or two free bits.

So **six-bit weight 3 is now two stage-sweeps plus one ghost kill away from closed**, at a price of roughly 2.5 core-hours. That is the next build's job, not this one's.

## Claim ledger

| claim | tag |
|---|---|
| 457's scout counts reproduced exactly (18 and 107 joint cells, 84,880 and 611,752 kills) | COMPUTER-ASSISTED |
| All 107 scout cells and all 421 STEP-128 cells die after 480 + 97 · 414721 + 23041 | COMPUTER-ASSISTED |
| Full stage A: 536,887,296 → 33,056 → 1,572 → 3 → 0 (241); so a ≥ 1 forces g ≤ 17 | COMPUTER-ASSISTED |
| Multiset meet in the middle is complete; 62× fewer probes | PROVED (split argument) + MEASURED |
| a = 0 pins: g ∈ {1, 2}, odd count ∈ {1, 4} | PROVED |
| a = 0 branch closed: exactly 6 solutions in ℕ⁸ | COMPUTER-ASSISTED |
| Ghost mechanism: γ ≡ genuine c mod 2^(low free bit − 2), invisible to any lock with 3-clock 2-part ≤ that | PROVED (2-adic argument) + MEASURED (384 states, 3 slices) |
| 4/4 five-free plants and 2/2 four-free plants survive; lethal nudge dies | COMPUTER-ASSISTED |
| Expected 0.07 pairs per cell at 97 · 414721; 0.060 measured | HEURISTIC + MEASURED |
| Stage B: all 17 slices dead (one g = 10 triple needs 5 more primes, last 25601), so a ≥ 1 forces h ≤ 17 | COMPUTER-ASSISTED |
| a ≥ 1 stages C–E and the 533,637 ghost; six-bit weight 3 closed across ℕ⁹ | OPEN (priced about 2.5 core-hours) |

## Gates

| gate | result |
|---|---|
| `verify486.py` | 18/18 PASS (`raw/verify.txt`) |
| `harness294` selftest | see `raw/harness.txt` |
| namescan on this file | see `raw/namescan.txt` |
| writes outside `sixbit480_486/` | none (scratch binaries in `/tmp`) |
