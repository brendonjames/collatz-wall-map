# Build 608: the co-weight 13 tail closes, 432 of 432, and the top leaves fall from j = 23 down to 14

**Short version.**

- **The whole co-weight 13 tail is dead: 432 of 432 residues** (COMPUTER-ASSISTED). Same batching trick that closed co-weight 12 in 453. The free zero j only touches the stage-36 arithmetic through moduli whose 3-clock divides 36. So 36 representatives j = 432 + ρ stand in for all 432 tail residues j ≥ 24. Every one of the 36 dies at stage 36.
- **Same killer as before, just a fatter pile.** 530713 does almost all the work. 757 mops up the stragglers in 28 of the 36 classes. The base got much heavier: 58 to 122 million rows per class, about 3.3 billion rows over the tail. That's about 6.2 times co-weight 12's 0.53 billion. Wall time was 7,623 s on 4 workers, at 700 to 900 s per class.
- **Top leaves j = 23 down to 14 are dead** (COMPUTER-ASSISTED), 10 of 10. Leaves 23 to 19 and 17 have no base rows at all. Leaves 18, 16, 15 and 14 have a few hundred to a few thousand rows, and 6481 alone kills all of them. That's the same shape as co-weight 12's top leaves.
- **Still OPEN:** leaves j = 13 down to 1 for co-weight 13. They go to Build 609. So **wt₃(2ⁿ) ≤ D − 14 is not global yet**.

No 6/7 claim. Verifier: `raw/verify.txt` (0 FAIL). It checks the ledger with fresh code, re-runs the batching lemma live at s = 13, re-runs one co-weight 12 class live against 453's archive, re-derives every planted solution exactly, and catches five planted faults.

Folder: `coweight13tail608/`. Read-only deps:
- `coweight12full_453/` (the tail driver it copies)
- `coweight12spine597/` (the leaf engine it copies)
- `shadowray399/` and `axes324/` (imported read-only by both)
- `reposync411/`, `harness294/`

C ran only in `/tmp/b608_w` (deleted before the gate). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/tail608.py` | Copy of `tailbatch453.py`. Only the raw path and the default co-weight (13) change, and the verifier checks that line by line. |
| `scripts/leaves608.py`, `scripts/leafjoin608.c` | Copies of 597's leaf engine and C join. Only the library path and the default co-weight change. |
| `scripts/verify608.py` | Verifier. |
| `raw/E2_REP.txt` | The tail ledger: 36 class lines and the DONE line. |
| `raw/E2_PLANT.txt` | Lethal controls: 4 planted c ≠ 1 solutions with 13 zeros. |
| `raw/E1_sweep_s13.txt`, `.json` | The top-leaf sweep, one line per leaf. |

## How the tail is cut (same skeleton as co-weight 12, one more zero)

A co-weight 13 candidate is a power 2ⁿ on the shadow ray whose base-3 digits below the top have exactly 13 zeros. "Co-weight 13" is just the count of zeros. Sort the zeros and call the lowest one j. The tree splits on j:
- **the tail**, j ≥ 24 (past the fold depth EFOLD = 23);
- **the top leaves**, j = 4 up to 23;
- **the hot leaves**, j = 1, 2, 3, which are the expensive ones.

In the tail node, j enters the engine only through K = −1 − 2·3^j. That value is only ever read modulo:
- the 6 base primes 73, 37, 19, 13, 7, 5;
- the 2 stage-36 lens primes;
- 2⁴.

Each of those moduli has 3³⁶ ≡ 1, and the script asserts that live. So the whole stage-36 computation is identical for every j in a class mod 36. Run the 36 representatives j = 432 + ρ through stage 36 alone, and a dead representative kills its 12 tail residues ρ, ρ + 36, …, ρ + 396 mod 432. **This batching is PROVED. The 36 runs are COMPUTER-ASSISTED.**

## The tail numbers

| | co-weight 12 (453) | co-weight 13 (this build) |
|---|---|---|
| fold depth | 22 | 23 |
| classes dead | 36 / 36 | **36 / 36** |
| base rows per class | 7.6 to 20 million | 58 to 122 million |
| base rows, all classes | 0.53 billion | 3.30 billion |
| killers | 530713, sometimes 757 | 530713, 757 in 28 classes (268,416 rows) |
| wall, 4 workers | 517 s | 7,623 s |

The pile grew about 6.2 times for one more zero, and the wall time about 15 times (the box is also slower than it was for 453). So co-weight 14 by the same route would probably cost a day, not a couple of hours (HEURISTIC). The killer didn't move, though. 530713 is the lens prime whose coset is a single point, so for it the lens condition is an equation, not a membership test. That's why it keeps winning. Each extra zero fattens the pile but doesn't dodge that equation.

## Lethal controls

Four planted solutions of c·2ⁿ⁺¹ + 1 + 2·Σ3^z = 3^D with c ≠ 1, 13 zeros and first zero ≥ 24 all go through the same stage-36-only engine and **stay ALIVE**, with 924 to 10,256 rows. So the engine isn't killing everything blindly. The verifier re-derives each identity in exact integers.

## The top leaves

| leaf j | base rows | killed by | time |
|---|---|---|---|
| 23, 22, 21, 20, 19 | 0 | (no rows) | 113 to 228 s |
| 18 | 262 | 6481 | 252 s |
| 17 | 0 | (no rows) | 281 s |
| 16 | 1,282 | 6481 | 243 s |
| 15 | 1,282 | 6481 | 236 s |
| 14 | 4,026 | 6481 | 262 s |

These ran beside the planted controls and Build 610's chain, so the times are inflated by load. Each leaf cost about 30 times its co-weight 12 twin. The 35-minute wall hit before leaf 13. Leaves 13 to 4 are cool (6481 should still do it), and 3, 2, 1 are hot. All of them carry over to 609, OPEN.

## Honest tag table

| claim | status |
|---|---|
| batching lemma at s = 13 (every relevant modulus has 3-clock dividing 36) | PROVED (asserted live) |
| co-weight 13 tail j ≥ 24: 432 / 432 residues dead | COMPUTER-ASSISTED |
| top leaves j = 14 … 23 dead | COMPUTER-ASSISTED |
| leaves j = 1 … 13 | OPEN (Build 609) |
| wt₃(2ⁿ) ≤ D − 14 on the shadow ray | OPEN |
| co-weight 14 costs about a day by this route | HEURISTIC |
