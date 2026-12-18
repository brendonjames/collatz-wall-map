# Build 482: Weight 52 is closed. Every one of the 9,323 open cells is certified, in about 21 minutes of wall time. The win came mostly from understanding the "single bad phase" rather than from the faster kernel

Folder: `fast108_482/` (`scripts/`, `raw/`, this file). This is the #406 weight floor: the cold-engine chain L = 72 → 48 → 54 → 78 → 108 from 405/421/452, at threshold T = 52, over the 9,323 L = 72 cells with bound ≤ 50.

**Read-only deps used:** `floors54_452/` (cell list, chain log for regression), `raykiller405/` (`coldlift405.c`, `cold405.h`: the reference engine, compiled to /tmp unchanged), `floors50_421/` (scope of the statement), `reposync411/`, `harness294/`. Nothing outside `fast108_482/` was written.

| file | what it does |
|---|---|
| `scripts/fastlift482.c`, `scripts/fast482.h` | 405's lift engine with two switchable changes. **FASTS3** is a new base-3 digit sum: hardware 128/64 divides into base-3³⁶ chunks, then three lookups in a 3¹² table. **NORMALFORM** keeps the running power in normal form (y ← montmul(y, g·R) = y·g), which drops one Montgomery multiply per lift. There's also an optional per-input minimum file. |
| `scripts/chain482.py` | The new chain: per residue at L = 48, 54; **class dedup** at L = 78, 108 (below). |
| `scripts/p0_482.py` | P0: the bad-phase mechanism, measured on batch 0, plus the exact parent-level predictor. |
| `scripts/s3test482.c` | Digit-sum regression (2·10⁷ random inputs). |
| `scripts/verify482.py` | `raw/verify.txt` (11/11). It recompiles both engines from source. |

**Raw:**
- `E1_chain482_T52_from0.txt` (parents 0..4439, 605 s);
- `E1_chain482_T52_from4440.txt` (parents 4440..9322, 678 s);
- `E1_summary.json`;
- `P0_phase.txt/json`;
- `P0_batch0_L54_residues.txt`, `P0_batch0_L78_survivors_fullscan.txt` (test inputs);
- `verify.txt`, `harness.txt`, `namescan.txt`.

---

## P0: the "single bad phase" is a property of the parent cell, not of the residue

452 saw that each L = 54 residue has *at most one* bad lift at L = 78. It asked whether that one phase could be predicted. It can, and the reason is simpler than the queue's guesses (cyclotomic sharing, small-power shadows).

1. **The stage-L bound depends on n only through (c, n mod o_L) (PROVED).** That's because 2ⁿ mod 3^L − 1 has period o_L once n is past the 2-part.
2. **The lifts are a complete transversal (PROVED).** A residue n mod Mod lifts to n + k·Mod, k < F = lcm(Mod, o_L)/Mod. Those hit every class mod o_L that is ≡ n mod G, G = gcd(Mod, o_L), each exactly once.
3. **The L = 48/54 refinement is invisible to L = 78 (PROVED, arithmetic).** gcd(Mod₅₄, o₇₈) = gcd(o₇₂, o₇₈) = 1,195,740. So every L = 54 residue of a parent sees **the same 22,607 classes mod o₇₈**, namely the parent's own.

So if a parent has b bad classes mod o₇₈, then *every* one of its residues has exactly b bad lifts. "At most one per residue" really means "each parent has at most one bad class mod o₇₈". On batch 0 that's literal:
- all 2,283 L = 78 survivors are copies of **one** class (c = 997272, n ≡ 17,697,235,806 mod o₇₈), i.e. one value of 2ⁿ mod 3⁷⁸ − 1;
- every one of that parent's 2,283 residues hits it exactly once;
- the other 9 parents have no bad class at all.

That's why 452 saw 2,283 of 2,283 and nothing in between.

**The predictor is exact, not heuristic.** Scan each parent's 22,607 classes once, then glue the bad ones back onto the residues by gluing congruences (two residues that agree on the overlap glue to one residue mod the lcm). On batch 0 that's 10 × 22,607 = 226,070 evaluations instead of 301,193,061, and the glued survivor set equals the full per-residue scan exactly. **The 66-minute L = 78 stage becomes a few seconds for the whole population.**

The same idea works at L = 108, just less dramatically. There G = gcd(NewMod₇₈, o₁₀₈) = 55,756,515,152,520 and F = 551,853. Residues that share (c, n mod G) see identical lifts, so you scan each such class once. Across the whole run, 1,619,014 residues reached L = 108 but only **212,371 distinct classes** had to be scanned. That's a dedup factor of **7.6**.

## E1: the fast kernel (MEASURED) and the full certificate (COMPUTER-ASSISTED)

**Kernel**, on a 400-residue L = 108 benchmark (220 M lifts), user CPU seconds:

| engine | flags | CPU s | vs 452 |
|---|---|---|---|
| 405 engine (as 452 ran it) | -O2 | 31.2 | 1.0× |
| 405 engine | -O3 -march=native | 16.9 | 1.85× |
| + normal-form running power | -O3 -march=native | 13.7 | |
| + fast digit sum | -O3 -march=native | 13.3 | |
| **both** | -O3 -march=native | **9.0** | **3.45×** |

To be straight about it: about half the kernel gain is just compiler flags (wide multiplies). The code changes give 1.87× on top of that. The 3¹²-table digit sum alone is only 1.2× faster than 405's, which was already decent. The queue's hoped-for 5–10× from the digit sum doesn't exist, because the Montgomery multiply costs as much as the digit sum.

**Bit-for-bit regressions** (all exact):
- digit sum vs 405 on 2·10⁷ random 192-bit inputs;
- L = 78 at T = 56 on 13,323 residues: same histogram and same 49,701 survivors;
- L = 108 at T = 70: same histogram and same survivors;
- class-dedup vs per-residue at L = 108, T = 70: identical survivors;
- **all 25 batches of 452's chain log reproduced exactly**: every stage's survivor count and every histogram, by the new chain.

**The run.** All 9,323 parent cells, hardest first, in two capped runs (605 s + 678 s, 4 threads):

| | value |
|---|---|
| parent cells processed | **9,323 of 9,323** |
| certified ≥ 52 | **9,323 of 9,323** (every batch CLEARED) |
| residues reaching L = 108 | 1,619,014 (in 397 batches) |
| L = 108 classes actually scanned | 212,371 (×551,853 lifts = 1.2·10¹¹ evaluations, against 8.9·10¹¹ per residue) |
| lowest L = 108 bound anywhere | **54** (two batches). 452's "never below 56" was a sample effect. 54 still clears 52. |

**Certificate (COMPUTER-ASSISTED):** together with the 21,142 L = 72 cells whose bound is already ≥ 52, **wt₃(2ⁿ) ≥ 52 for every n > 8**. That's the same scope and the same cold engine as 421's ≥ 50 statement. 452 priced this job at about 66 minutes plus 21 hours. It took 21 minutes.

## E2: off-ray co-weight ≤ D − 48 (NOT RUN, OPEN)

I didn't run the L = 72 co-weight sweep to threshold 47, or the 47-straggler test. The E1 result used the build's compute. The class-dedup argument should carry straight over to 421's co-weight lifter, since its stage bounds also depend on n only through n mod o_L. With that, the 115× cost jump 452 measured for D − 48 would shrink by the dedup factor. That's the next job.

## Status ledger

| claim | tag |
|---|---|
| Stage bound depends on (c, n mod o_L); lifts form a transversal of the classes ≡ n mod gcd(Mod, o_L) | PROVED |
| gcd(Mod₅₄, o₇₈) = gcd(o₇₂, o₇₈): L = 78 sees only the parent cell | PROVED (arithmetic) |
| Batch 0: the L = 78 survivors are one class of one parent | COMPUTER-ASSISTED |
| Parent-level scan + gluing = per-residue scan | PROVED (exact replay on batch 0 and at L = 108, T = 70) |
| New engine = 405 engine bit-for-bit; 452's 25 batches reproduced | COMPUTER-ASSISTED |
| **wt₃(2ⁿ) ≥ 52 for every n > 8** | **COMPUTER-ASSISTED** |
| Kernel speedup 3.45× (1.87× from code, the rest from flags); dedup 7.6× at L = 108 | MEASURED |
| Off-ray co-weight ≤ D − 48 | OPEN (not run) |

## Next welds

1. **Weight 54.** The chain at T = 54 needs the 21,142 cells at bound 52 as well. Everything is now dominated by L = 108 class scans, so price it by counting distinct (c, n mod G) classes before running.
2. **Dedup the co-weight lifter** and take D − 48.
3. **Ask the next question about L = 78.** Why does a parent have *at most one* bad class mod o₇₈ out of 22,607? That's still MEASURED, not explained. It now reads as a question about one parent's 22,607 values of 2ⁿ mod 3⁷⁸ − 1, which is much smaller and cleaner.
