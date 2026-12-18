# Build 423 — two-bit weight 10 looks like weight 8 all over again

**Result:** weight 10 is **not closed** (OPEN). Here is what this build established:
- **Census (exact integers, i < j ≤ 800):** S₃(2^i + 2^j) = 10 occurs at 37 pairs, all with j ≤ 28. Every one has a digit 2, so there is no true weight-10 value in the window.
- **The relaxed engine** (389's engine, with weight 10 switched on and nothing else changed) runs the main classes through 9 levels down to L = 124,416. It ends with **132 relaxed survivors**.
  - **Every survivor carries a repeated residue**, which is the relaxed form of a digit 2.
  - They fall into 30 (a₁, i, m) families. Five of them are literally census ghosts: (13, 27), (13, 28), (14, 23), (24, 25), (24, 27).
- **So weight 10 has ghosts, exactly as weight 8 does.** The engine can't evict them without 389's exact-versus-lifted split sieve, and that sieve isn't wired for weight 10 yet.

## P0 (`scripts/census423.py` → `raw/P0_census.txt`)

**Census, S₃ ≤ 12, i < j ≤ 800** (exact, `gmpy2` base-3 digits):

| weight | pairs | values with digits in {0, 1} |
|---|---|---|
| 1 | 2 | (0,1), (0,3) |
| 2 | 5 | (1,3), (2,3), (2,5) |
| 4 | 24 | (3,5), (8,9), (5,10), (8,11) |
| 3, 5, 6, 7, 9, 11, 12 | various | none |
| 8 | 41 | none |
| **10** | **37** | **none** |

- The true weights 1, 2 and 4 reappear exactly as in 318, 320 and 331, which is the control.
- The last weight-10 ghost is (22, 28). Nothing at weight 10 exists for 28 < j ≤ 800.

**Parity pins at weight 10 (PROVED).** Ten powers of 3 with o odd exponents sum to 10 + 2o mod 8:

| i | allowed odd-exponent counts o |
|---|---|
| 0 | impossible (odd left side, even right side) |
| 1 | o even |
| 2 | o ∈ {1, 5, 9} |
| ≥ 3 | o ∈ {3, 7} |

## E1 — the relaxed engine at weight 10 (`scripts/tb423.py`, `scripts/run423.py`)

**The engine.** `tb423.py` is 389's `tb389.py` with exactly one line changed: the weight assertion now admits 10. Weight 10 takes the same even-weight path as weights 4, 6 and 8. The verifier checks the one-line diff.

**First attempt, cold9 chain.** It inserts a level at L = 72 that adds no primes, so it only multiplied the states: 59,148 → 20.7 M. I stopped it (`raw/E1_w10_main_cold9_aborted.txt`).

**Base chain run** (`raw/E1_w10_main.txt`, 25 min):

| level | L | new primes | relaxed states |
|---|---|---|---|
| 0 | 36 | 5, 7, 13, 19, 37, 73 | 59,148 |
| 1 | 144 | 17, 97, 577 | 50,112 |
| 2 | 288 | 193 | 3,712,761 |
| 3 | 864 | 109, 433 | 3,104,919 |
| 4 | 2592 | 163, 1297, 2593, 3889 | 6,767 |
| 5 | 7776 | 487 | 183,731 |
| 6 | 15552 | 1153, 3457, 10369, 331777 | 1,596 |
| 7 | 31104 | 769, 1990657 | 35 |
| 8 | 62208 | 257 | 140 |
| 9 | 124416 | 18433 | **132** |

- **All 132 survivors have a repeated free residue** (`raw/E1_w10_main_families.txt`).
- Their (a₁, i, m) representatives include the weight-8 families' positions (i = 23, m = ±6; i = 15, m = 11) as well as the census weight-10 ghosts listed above.
- With ten terms, the relaxation can stack a weight-8 ghost plus a repeated pair. That is why the old families show up again.

**What wasn't run within the cap:**
- **Tail classes (a₁ ≥ 6):** stage 1 was still running when this report was written. If it finishes, its output lands in `raw/E1_w10_tail.txt`.
- **Fixed-i mode for i = 1..10**, below the class-mode depth N = 11.
- **389's split sieve on the 132 survivors.** `splitsieve389.py` hard-codes the weight-8 families and prime board, so it needs a weight-10 port first.

## What this means

Weight 10 sits exactly where weight 8 sat after 357:
- relaxed ghosts survive every congruence level;
- every one has a repeated residue;
- 389's machinery (exact-versus-lifted splits, then the lifted-twin wall) is the next step.

The new tool from Build 424, the size clash on one-copy twins, applies to weight 10 in the same way. Every one-copy twin with a fixed i becomes 2^j − 3^Y = D with D fixed.

## Ledger

| claim | tag |
|---|---|
| No weight-10 two-bit value with j ≤ 800; 37 ghosts, last (22, 28) | PROVED (exact census) |
| Parity pins at weight 10 | PROVED |
| Main classes: 132 relaxed survivors at L = 124,416, all ghost-shaped | COMPUTER-ASSISTED |
| Weight 10 closed across ℕ² | OPEN |

## Checks

- `scripts/verify423.py` → `raw/verify.txt`.
- Harness selftest: PASSED.
- Name scan: clean.
- 389's folder was only read. The engine copy lives here.
