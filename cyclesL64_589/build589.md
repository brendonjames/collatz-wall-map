# Build 589: three sweeps pushed. No cycles through L = 63, (306, 485) still alone to N = 130,000, and the B₃,₂ cone is exact at B = 68 with Tmax still 61

**Short version.** The brief asked for three clean sweeps of 10–15 minutes each. Two of them were priced far above that (the soft landing to 250,000 and the cone to 69–70), so I pushed each one as far as an honest exact run allowed and tagged the rest OPEN.

| sweep | was | now | how far the brief asked |
|---|---|---|---|
| swap-gap d₀ ≥ 3 (close strip, 3x+1 / 5x+1 / 7x+1) | L ≤ 25,000 | **L ≤ 40,000**, no hits | 40,000 ✓ |
| primitive cycles, 3x+1 and 5x+1 | L ≤ 60 | **L ≤ 63**, no primitive cycle (11 of 12 new slices; one 5x+1 slice is past the engine's 64-bit range) | 64–65 (OPEN) |
| soft landing: (306, 485) the only one under eps = 0.0046 | N ≤ 80,000 | **N ≤ 130,000** | 250,000 (OPEN) |
| B₃,₂ cone, exact | B ≤ 67, Tmax 61 | **B = 68 exact: Tmax 61**, same champion | 69–70 (OPEN) |

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `cyclesL64_589/`. Read-only deps: `stripswap535/` (the cycle engine, its driver and the pin sweep), `nextladders533/` (the ladder walker and the b ≤ 80,000 walk), `beam262k_537/` (the cone engine and the B = 67 census), `door971_491/` (the gate, context), `reposync411/`, `harness294/`. C ran only in `/tmp/b589_w` and `/tmp/b589_v`. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/mitm589.c`, `cycles589.py`, `pins589.py` | 535's engines, verbatim under a marker. |
| `scripts/ladder589.c` | 533's walker, verbatim. |
| `scripts/tree589.c` | 537's cone engine, verbatim. |
| `scripts/soft589.py` | New: merges the walks and lists the softest landings with N ≤ NMAX. |
| `scripts/run589.sh` | The exact command lines, with notes on what ran. |
| `scripts/verify589.py` | Fresh-code verifier. |
| `raw/E1_sweep_m{3,5,7}_L40000.txt` | S0. |
| `raw/E2_cycles_L61_63.txt` | S1. |
| `raw/E3_walk_b80001_130000.txt`, `raw/E3_soft_N130000.{txt,json}` | S2. |
| `raw/E4_tree68_head.txt`, `raw/E4_tree68_tail.txt` | S3. |

## S0. The swap-gap strip to L = 40,000 (COMPUTER-ASSISTED)

535's pinned sweep works one odd k at a time and solves m^a + s·2^b = k·D in O(1) big-integer steps per k. Run unchanged to L = 40,000 for m = 3, 5, 7:
- **79,984 floor/ceil slices each, no hits.**
- The close strip holds 43,827 slices for m = 3, 22,769 for m = 5 and 16,413 for m = 7, with 477,328, 237,066 and 240,782 odd k tested.
- It took 8 seconds. So d₀ ≥ 3 on every floor/ceil slice 9 ≤ L ≤ 40,000, for all three maps.
- The sweep's built-in self-test against brute force on every slice L ≤ 40 agrees. The verifier re-runs a fresh sweep to 3000 live.

## S1. Cycles, L = 61..63 (COMPUTER-ASSISTED)

The segmented meet-in-the-middle engine looks for every parity word with exactly U odd steps whose value N(w) is divisible by D = 2^L − m^U. Every cycle of length L with U odd steps comes from such a word.

The 11 slices it ran found **no primitive cycle**. Ten of them had 0 words with D | N(w) at all. The eleventh, 5x+1 at (L, U) = (63, 27), found exactly 14 words, and they are the **known 13 and 17 cycles of 5x+1 (period 7, three odd steps) wound around nine times**: 63 = 9·7 and 27 = 9·3. That's the engine catching what it must catch, a free lethal control inside the real run.

| L | 3x+1 (U = floor, ceil) | 5x+1 (U = floor, ceil) |
|---|---|---|
| 61 | 38, 39: none | 26, 27: none |
| 62 | 39, 40: none | 26, 27: none |
| 63 | 39, 40: none | 27: only the 13 and 17 cycles ×9, no primitive; **28: not run** |

The slice (5x+1, L = 63, U = 28) has |D| = 5²⁸ − 2⁶³ ≈ 2.8·10¹⁹, which is bigger than 2⁶³. The engine keeps residues mod |D| in 64 bits and refuses it ("|D| too big"). So that slice is OPEN until the engine is widened. That's a real wall, and the next build to touch cycles should start there.

Live lethal controls: the engine finds 3x+1's −17 cycle on (11, 7), and 5x+1's 13 and 17 cycles on (7, 3).

**Cost.** L = 61 took 336 s per slice and L = 63 about 700 s, running four at a time. That's still about √2 per L, so L = 64–65 is priced at roughly 30–45 minutes more.

## S2. Soft landings to N = 130,000 (PROVED gate + COMPUTER-ASSISTED walk)

The gate says a positive integer that lands on a pair (N, K) with 3^N < 2^K < 5·3^N is 2^a·3^b with b < N. So walking **every** 3^b with b ≤ NMAX gives the complete list of landings with N ≤ NMAX.

I walked b = 80,001..130,000 with 533's 32-steps-at-a-time walker (4 threads), and merged that with 533's b ≤ 80,000.
- There are **185 distinct landing pairs with N ≤ 130,000**, 184 of them inside the gate.
- **(306, 485) at eps = 0.0014748 is still the only non-trivial landing softer than 0.0046.** The runner-up is still (46391, 73528), at 0.0046290.
- The new range 80,000 < N ≤ 130,000 has 31 landing pairs. The softest is **(95136, 150787) at eps = 0.0075314**, fed by 425 seeds starting at b = 19,480.

One thing worth staring at: none of the new seeds b > 80,000 lands at N ≤ 130,000 themselves. Their N is about 4.84·b. So the walk to 130,000 certifies by **exclusion**: it shows those seeds land too far out.

There's a side road here. A proved lower bound like "the orbit of 3^b makes at least c·b odd steps" would let you stop walking at N/(1 + c) instead of N. Pushing to 250,000 would then cost about a fifth of the walk. That lemma is OPEN.

The verifier re-walks 6 of the new seeds (including b = 80,001 and 130,000) with fresh gmpy2 code, and they match exactly.

## S3. The B₃,₂ cone at B = 68 is exact (COMPUTER-ASSISTED)

The head run was capped at 1,500 s. It finished 604,812 of the 1,128,448 frontier tasks, with Tmax 60 so far. The tail run started exactly at task 604,812 and finished in 1,113 s, status EXACT.
- Total: **252,074,009,806 nodes**, which matches 537's price of 2.4·10¹¹.
- **Tmax(68) = 61**, at champion 61,454,877,920,834,717,463. That is the same seed as B = 66 and 67. It now holds the record for three straight cone widths.
- The champion is getting old: the B = 66 seed has now held the record through two more bits of cone width. Whether the record equation's prediction at 68 sits above 61 is left to the next cone build to check against 537's fit.
- Node growth from 67 to 68 was 252.07/153.57 = **1.641×**, a little above 537's 1.593.
- B = 69 is priced at about 410 billion nodes, roughly 55 minutes. OPEN.

## Tags

| claim | tag |
|---|---|
| d₀ ≥ 3 on every floor/ceil slice 9 ≤ L ≤ 40,000, m = 3, 5, 7 | COMPUTER-ASSISTED |
| No primitive cycle on the 11 slices L = 61..63 that ran (the only hits are the known period-7 cycles of 5x+1, wound 9 times) | COMPUTER-ASSISTED |
| Slice (5x+1, 63, 28); L = 64, 65 | OPEN (engine width; time) |
| (306, 485) is the unique non-trivial landing softer than 0.0046 for all N ≤ 130,000 | PROVED gate + COMPUTER-ASSISTED walk |
| N up to 250,000 | OPEN |
| Tmax(68) = 61, exact cone | COMPUTER-ASSISTED |
| B = 69, 70 | OPEN |
| Any 6/7 claim | none made |
