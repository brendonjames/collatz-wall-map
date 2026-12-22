# Build 581: seven-bit weight 3, stage B is dead. With a ≥ 1, every solution now has its two lowest free bits at 17 or below

**Short version.** 550 showed that a ≥ 1 forces the lowest free bit f ≤ 17 (stage A). This build runs **stage B**: f ≤ 17 fixed, the other five bits free and ≥ 18. There are 17 slices, f = 1..17.
- **Each slice ran the full cell set**, 536,887,296 cell pairs, through 550's sieve unchanged.
- **Two hand pins decide what each slice looks for.** The mod 8 pin picks the cell parity: odd pairs for f ≥ 3, even pairs for f = 1, 2. The mod 3 pin picks the free odd count.
- **The ledger.** 174 cells got past 23041, and 241 killed all but one: **12 state lines in slice f = 10**, which are **4 distinct states**.
- **All 4 are ghosts.** They are split-bit shadows of the six-bit identity **1 + 2¹⁰ + 2¹² + 2¹³ + 2¹⁵ + 2¹⁷ = 177,153 = 3 + 3 + 3¹¹**, the same ghost 486 and 506 met in the six-bit problem.
- **The cheap-teeth killer kills all four** at the prime **286,721**, after 26 primes that each left exactly one lift alive.

> **Stage B theorem (COMPUTER-ASSISTED).** If 1 + 2^f + 2^g + … + 2^k = 3^a + 3^b + 3^c with a ≥ 1, then **g ≤ 17** too.

Seven-bit weight 3 as a whole is still OPEN. Stages C, D, E and the small box are left for a ≥ 1, and the costs are priced below.

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `sevenbitw3_581/`. Read-only deps:
- `sevenbit_241_550/` for the sieve, the stage A result and the straggler method
- `sevenbitw3_528/` for the census
- `sixbitclose_506/` for the ghost's ancestry and the one-parity-class argument
- `reposync411/`, `harness294/`

C ran only in `/tmp/b581_w` (the verifier uses `/tmp/b581_verify` and removes it). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/sieve581.c` | 550's sieve, byte-for-byte. The verifier compares the two. |
| `scripts/stageB581.py` | The driver: pins, 17 slices one process each (so a capped run keeps finished slices), then the cheap-teeth killer on every state past 241. |
| `scripts/plants581.py` | The lethal control for the sieve path. |
| `scripts/verify581.py` | Fresh-code verifier. |
| `raw/E1_stageB_slices.{txt,json}` | Every slice's JOB line, every state, every teeth trail. |
| `raw/P0_stripe_f3_16_0.txt` | One stripe of slice f = 3, re-run live by the verifier. |
| `raw/CTRL_plants581.txt` | 6/6 plants alive, 6/6 nudged plants dead. |

---

## The equation and the pins (PROVED; both re-derived by brute force in the verifier)

  1 + 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c,  1 ≤ f < g < … < k,  1 ≤ a ≤ b ≤ c.

In stage B, f ≤ 17 is fixed and E = 1 + 2^f. The five free bits g < … < k are all ≥ 18, so the sieve solves 3^a + 3^b + 3^c − E = (five powers of 2, each ≥ 18).

**Mod 8.** A power of 3 is 1 mod 8 for an even exponent and 3 for an odd one, so the right side is 3 + 2·(# odd trits) mod 8. The free bits vanish mod 8, so the left side is 1 + 2^f mod 8:

| f | 1 + 2^f mod 8 | # odd trits | two trits that share a parity | cells |
|---|---|---|---|---|
| 1 | 3 | 0 | two even | even pairs |
| 2 | 5 | 1 | two even | even pairs |
| ≥ 3 | 1 | 3 | two odd | odd pairs |

A cell is an unordered pair of two of the three trit exponents mod 2¹⁶. The third is forced by the 2-adic log. So any solution is caught by the cell built from the two trits that share a parity, and one parity class per slice is enough. That's 506's argument, unchanged.

**Mod 3** (a ≥ 1, so the right side is 0). Each 2^x is ±1 mod 3, so 1 + (#even − #odd) over the six non-zero bits must vanish: 7 − 2·#odd ≡ 0, which gives **#odd ∈ {2, 5}**. With f's parity q, the free odd count n must satisfy q + n ∈ {2, 5}. That means mask {1, 4} for odd f and {2, 5} for even f.

## E1. The 17 slices (COMPUTER-ASSISTED)

Each slice took about 3 minutes on 4 threads, 54 minutes in all.

| | per slice (typical) | all 17 slices |
|---|---|---|
| cells | 536,887,296 | 9.13·10⁹ |
| stage-1 survivors (six single primes) | ≈ 2.27·10⁸ | 3.86·10⁹ |
| joint clock-32 cells | ≈ 3·10⁴ | — |
| after 97 · 414721 | ≈ 1,300 cells | — |
| after 23041 | 0–18 cells | **174 cells, 186 states** |
| after 241 | 0 (except f = 10) | **12 state lines, 4 distinct states** |

241 is again the free tooth. Its 2-clock 24 divides the state's bit clock 480, and its 3-clock 120 divides the trit clock 135 · 2¹⁶, so the test costs one table lookup. It killed **all** of the 174 cells in 16 of the 17 slices.

## E2. The four ghosts of slice f = 10

The four states that got past 241 have:
- trits (1175041, 7395851, 8156161) mod 135 · 2¹⁶;
- free bits mod 480 equal to (11, 11, 13, 15, 17), (12, 12, 12, 15, 17), (12, 13, 14, 14, 17) and (12, 13, 15, 16, 16).

**Read the free residues as plain numbers** and add them up with 1 + 2¹⁰:

> 1 + 2¹⁰ + 2¹¹ + 2¹¹ + 2¹³ + 2¹⁵ + 2¹⁷ = 177,153 = 3 + 3 + 3¹¹

and the same for the other three. They are all the same six-bit identity, 1 + 2¹⁰ + 2¹² + 2¹³ + 2¹⁵ + 2¹⁷ = 3 + 3 + 3¹¹. It's the one 506 found behind its stage C stragglers and 486's "sticky" g = 10 triple. Here **one of its bits is split into two equal halves** (2¹² = 2¹¹ + 2¹¹, 2¹³ = 2¹² + 2¹², 2¹⁵ = 2¹⁴ + 2¹⁴, 2¹⁷ = 2¹⁶ + 2¹⁶) to make a seventh bit. The verifier checks all four sums exactly.

Two things make these illegal. First, the bits must be distinct. Second, the free bits must be ≥ 18. Under a ≥ 18 lift the residue 11 becomes 491, 971 and so on, and those values no longer satisfy the identity. But every lock whose clocks divide (480, 135·2¹⁶) sees only residues, so it can't tell the shadow from the real identity. That's why 241, which is free, couldn't touch them.

**The cheap teeth.** These are 550's straggler method: primes p where each bit has at most 8 lifts (lcm(480, ord_p 2)/480 ≤ 8) and each trit at most 8. The killer walks them cheapest-first. For 26 primes in a row (673, 769, …), each ghost keeps **exactly one** lift tuple. That's the shadow identity itself, re-found every time. Then **286,721** kills all four. Its 2-clock is 640 = 2⁷ · 5. That carries more 2-power than 480 = 2⁵ · 3 · 5 does, so each bit gets lcm(480, 640)/480 = 4 lifts and the lock finally sees bit exponents mod 1,920. Its 3-clock, 40,960 = 2¹³ · 5, divides 135 · 2¹⁶, so trits need no lift. Reading the bits two 2-powers deeper is what breaks the shadow.

**Lethal control for the teeth:** a genuine planted state (3⁵ + 3⁴¹ + 3⁹⁷ − E = 2¹⁸ + 2²⁵ + 2⁷⁰ + 2⁷² + 2¹⁰⁰) keeps at least one lift tuple at **all 27** of those primes, 286,721 included, and dies when E is moved by 2²⁰⁰. So 286,721 kills the ghosts because they aren't solutions, not because it kills everything.

## Controls (COMPUTER-ASSISTED)

- **Engine identity.** `sieve581.c` is byte-identical to `sevenbit_241_550/scripts/sieve550.c`.
- **Plants.** 6 exact planted identities, three per cell parity with free odd counts 1, 2 and 4, all come out of 241 with their own state, and all 6 die when E moves by 2²⁰⁰. The verifier re-runs them live.
- **Stripe regression.** Stripe 16:0 of slice f = 3, re-run from a fresh compile, reproduces the stored counts exactly.
- **Census sanity.** Of 528's 39 solutions with a ≥ 1 (complete to top bit 220), none has more than **2** bits ≥ 18. So stage B, which needs 5, had no genuine member to find, and it found none.

## Where the a ≥ 1 branch stands, and the bill for the rest

| stage | free bits ≥ 18 | slices | status | cost estimate on this box |
|---|---|---|---|---|
| A (550) | 6 | 1 | dead | done |
| **B (here)** | 5 | 17 | **dead** | done (54 min) |
| C | 4 | 136 | OPEN | ≈ 136 × 1.5 min ≈ 3.4 h (six-bit stage C ran 7.7 s/slice with 3 free bits; 4 free bits cost more per cell at stage 1) |
| D | 3 | 680 | OPEN | ≈ 680 × 8 s ≈ 1.5 h (the six-bit stage-C shape) |
| E | 2 | 2,380 | OPEN | ≈ 2,380 × 7.4 s ≈ 5 h, or seconds with a weight-3 lens like 506's stage E |
| F | 1 | 6,188 | OPEN | lens path |
| box | 0 (every bit ≤ 17) | — | — | the census already covers it (top bit ≤ 220) |

The ghost family will keep showing up. Any exact small identity with fewer bits, split or lifted, is invisible to the free locks. The cheap teeth are the right tool. 286,721 is the first prime on the cheap list whose bit clock reaches 2⁷, and that's a cheap, targeted weapon to weld into the sieve before stage C.

## Honest tag table

| claim | status |
|---|---|
| mod 8 cell parity per f; mod 3 free-odd mask | PROVED (brute-force re-derived) |
| one parity class of cells suffices | PROVED (506's argument) |
| 17 slices, 9.13·10⁹ cells: 4 distinct states past 241 | COMPUTER-ASSISTED |
| the 4 states are split-bit shadows of 177,153 = 3 + 3 + 3¹¹ | COMPUTER-ASSISTED (exact sums) |
| 286,721 kills all 4; a genuine plant survives all 27 primes | COMPUTER-ASSISTED |
| **a ≥ 1 ⇒ g ≤ 17 (stage B dead)** | COMPUTER-ASSISTED |
| stage C–F costs | HEURISTIC (scaled from 506/550 timings) |
| seven-bit weight 3, a ≥ 1, complete | OPEN |
| 6/7 | not claimed |
