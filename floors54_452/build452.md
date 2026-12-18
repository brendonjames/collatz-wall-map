# Build 452 — weight 52: the hardest 250 cells fall, and the bill for the rest comes into focus

**Folder:** `floors54_452/` · **Read-only deps:** `floors50_421/` (cell sweep, pipeline log, co-weight lifter), `raykiller405/` (`coldlift405.c`, `cold405.h`, `P0_cheapL.json`), `carryjump371/` (moduli parameters), `harness294/`, `reposync411/`.
**Scripts:** `scripts/chain452.py` (time-boxed per-parent chain driver), `scripts/verify452.py`.
**Raw:** `raw/P0_cells_Bw50.txt`, `raw/E1_population.txt`, `raw/E1_chain_T52.txt`, `raw/E2_probe.txt`, `raw/verify.txt` (19/19), `raw/harness.txt`, `raw/namescan.txt`.

## Short version

- **wt₃(2ⁿ) ≥ 52 is NOT certified for all n.** It is certified on 250 of the 9,323 L = 72 cells with bound ≤ 50. Those 250 are the hardest ones: all 176 cells with bound 38…44, plus 74 of the 489 at 46 (COMPUTER-ASSISTED).
- The cap hit at 787 s. The full certificate is now a priced job rather than a guess. L = 78 over everything costs about 66 minutes. Then L = 108 on what is left costs on the order of 20 hours at 4 threads (MEASURED rate, extrapolated).
- **A new structural fact about L = 78:** it is all-or-nothing per residue. Each L = 54 residue has either no bad lift at L = 78 or exactly one, never more (MEASURED on every batch).
- Every cell that reached L = 108 came out at **56 or higher**. That is 16 batches, with per-batch minima 56 … 62. The 421 pattern holds again (MEASURED).
- **E2 (off-ray co-weight ≤ D − 48) is OPEN.** One probe cell shows the L = 108 stage costs about 115× more at threshold 48 than at 44. Also, the 44…47 band of L = 72 co-weight cells has never been listed.

## P0 — the cell list

`raw/P0_cells_Bw50.txt` is the L = 72 weight-only sweep (421's `sweep421.c`, rebuilt in /tmp). It keeps every cell with bound ≤ 50. The histogram matches 421's archived run bin for bin:

| bound | 38 | 40 | 42 | 44 | 46 | 48 | 50 | (52) |
|---|---|---|---|---|---|---|---|---|
| cells | 1 | 4 | 30 | 141 | 489 | 1,933 | 6,725 | 21,142 |

So a weight-52 certificate needs every one of the 9,323 cells at ≤ 50 to clear 52. Bounds only come in even values, so the 21,142 cells at exactly 52 are already done for 52. They are the starting line for a 54 run.

## E1 — the weight-52 chain

### Whole-population numbers (`raw/E1_population.txt`)

The first two stages are cheap, so they ran on everything at threshold T = 52:

| stage | input residues | lifts each | cells left below 52 |
|---|---|---|---|
| L = 48 | 9,323 | 32 | 100,442 |
| L = 54 | 100,442 | 779 | **8,283,571** |

L = 48 alone already lifts 4 parent residues to 52. Compare 421's T = 50 run: 899,425 after L = 54. Moving the bar up two notches multiplies the L = 54 output by 9.2. That is the price of two more units of weight.

### Hunting for a cheaper middle modulus (failed, MEASURED)

Before paying for L = 78 on 8.3 M residues, I looked for a cheaper lens. I used 405's order table (`P0_cheapL.json`) to rank every modulus 3^L − 1, L ≤ 160, by how many lifts it costs over the current modulus.

- **Free moduli** (lift count 1: L = 13, 14, 16, 18, 24, 26, 27, 36) were run on all 8,283,571 survivors. They removed **zero**. Their floors divide into what L = 48/54/72 already know.
- **Cheap moduli after L = 78** (L = 30, 38, 42, 45, 49, at 11 to 28,325 lifts) were tried on a 20,000-residue sample. They also removed **zero**: every residue kept a minimum of 50.
- So the short lenses are blind at this height. **L = 108 is still the only fat modulus that does real work**, the same lesson as in 421.

### The capped chain (`scripts/chain452.py` → `raw/E1_chain_T52.txt`)

How it ran:
- The parent cells are sorted hardest first (lowest L = 72 bound) and pushed through the full chain L = 48 → 54 → 78 → 108 at T = 52, in batches of 10.
- A batch only counts as certified when nothing is left below 52 at some stage.
- Deadline: 720 s, checked between batches. The last batch finished at 787 s.

| | value |
|---|---|
| parents processed | 250 of 9,323 |
| certified ≥ 52 | **250 of 250** |
| bounds covered | 38, 40, 42, 44 (all 176), 46 (74 of 489) |
| batches finished at L = 78 | 9 of 25 |
| batches needing L = 108 | 16 of 25; per-batch minima 56 … 62, never below 56 |
| final-stage minimum anywhere | 52 (at L = 78, where the stage keeps nothing below 52) |

**Certificate (COMPUTER-ASSISTED):** for every n > 8 whose residue mod o₇₂ lies in one of these 250 parent cells, wt₃(2ⁿ) ≥ 52. This includes the single bound-38 cell and all the 40s, 42s and 44s, which were the weakest cells in the whole L = 72 sweep.

### The all-or-nothing fact at L = 78 (MEASURED)

Look at any parent that L = 78 didn't clear. Parent 3 (bound 40) has 2,283 residues after L = 54. After L = 78 it has exactly 2,283 survivors, out of 2,283 × 22,607 lifted cells. In the 20,000-residue sample it is the same: 8,728 residues have a minimum of 50, and there are exactly 8,728 survivor cells.

So each residue has **at most one** bad clock position mod o₇₈. The L = 78 floor dips below 52 at a single phase, and the parent either lines up with that phase or misses it completely.

That is why the batches split cleanly into "dead at 78" and "needs 108", with nothing in between. It also means the survivor count after L = 78 equals the number of residues that hit the bad phase. It is not a product. That keeps the L = 108 bill linear.

### What the full certificate costs (MEASURED rates, extrapolated)

- **L = 78 on all 8,283,571 residues:** the rate is 20,000 residues in 9.6 s on 4 threads, so about **66 minutes**.
- **L = 108 on the leftovers:** 44% of the sample hit the bad phase, so about 3.6 M residues × 551,853 lifts ≈ 2·10¹² lifted cells. At 421's rate of 2.6·10⁷ cells/s that is **about 21 hours** on 4 threads.
- **A better plan for a future build:** L = 108 is the only stage that matters, so its kernel is the thing to speed up.
  - Every L = 108 lift is one Montgomery multiply plus a base-3 digit sum of a 172-bit number.
  - The all-or-nothing fact says a whole parent's residues share their single bad phase. So the L = 108 survivors could plausibly be batched by phase class.
  - This is a HEURISTIC lead, not tested.

## E2 — off-ray co-weight ≤ D − 48 (OPEN; `raw/E2_probe.txt`)

421 certified off-ray co-weight ≤ D − 44 on its 176 straggler cells, with one cell at a minimum of 47. Two things block pushing to D − 48:

1. **The band isn't listed.** 405's L = 72 co-weight sweep printed only cells at bound ≤ 43. A D − 48 certificate needs every cell at 44 … 47 too. That means a fresh L = 72 co-weight sweep, which took 22 single-core minutes at threshold 43, and its output would be much larger.
2. **The per-cell cost jumps.** I ran 421's `coweight421` at threshold 48 on the first straggler (c = 1000608, t = 44604):
   - after L = 78 it carries 3 lifts (1 at threshold 44);
   - after L = 54 it carries 17,782 residues (154 at threshold 44), about 115× the L = 108 work.
   - The 300 s cap killed it inside the L = 108 stage after 18 CPU-minutes, with no verdict.

So D − 48 needs both the new sweep and a faster L = 108 kernel. The kernel speedup is the same one E1 needs, so one tool would unblock both.

## Controls (`raw/verify.txt`, 19/19)

| check | result |
|---|---|
| P0 histogram vs 421's archived sweep (all 7 bins + 52-bin) | match ✓ |
| exact lcm chain of moduli; 2^{o_L} ≡ 1 on the odd part of 3^L − 1 for L = 48, 54, 78, 108 | ✓ |
| population rerun: L = 48 → 100,442, L = 54 → 8,283,571 | identical ✓ |
| parents 0, 1, 2 rerun from scratch: cleared at L = 78 with 2402 / 978 / 279 L = 54 residues | identical ✓ |
| **C1 lethal:** parent 3 survives L = 78 (2,283 of 2,283), so L = 78 alone is not a blanket kill | alive ✓ |
| parent 3 cleared at L = 108, min 62 | ✓ |
| **C2 lethal:** the same L = 108 run at T = 64 leaves 16 survivors, so the engine isn't killing everything | alive ✓ |
| **C3 monotone:** T = 60 keeps 248,477 > 100,442 at L = 48 | ✓ |
| log ledger: 250/250 certified, every L = 108 minimum ≥ 56 | ✓ |
| `harness294 --selftest` | PASSED |
| namescan on this report | 0 hits |

## Ledger

| claim | tag |
|---|---|
| wt₃(2ⁿ) ≥ 52 on the 250 hardest L = 72 cells (bounds 38–44 all, 74 of 46) | COMPUTER-ASSISTED |
| wt₃(2ⁿ) ≥ 52 for all n > 8 | OPEN (9,073 cells left; priced at ~66 min + ~21 h) |
| wt₃(2ⁿ) ≥ 50 for all n > 8 (from 421, unchanged) | COMPUTER-ASSISTED |
| L = 78 has at most one bad lift per L = 54 residue (all-or-nothing) | MEASURED |
| short moduli (free and cheap) remove nothing at this height | MEASURED |
| every cell reaching L = 108 lands ≥ 56 | MEASURED (16 batches here, plus 421) |
| off-ray co-weight ≤ D − 48 | OPEN (band unlisted; ~115× cost jump per cell) |

## Where to point the next shop session

1. **Make the L = 108 kernel fast.** That one thing unlocks both E1 (52 everywhere) and E2 (D − 48).
2. **Explain the single bad phase at L = 78.** If its position can be predicted from (c, n mod o₇₂), the L = 78 stage turns into a lookup and those 66 minutes disappear.
