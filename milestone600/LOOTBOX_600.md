# LOOTBOX 600: what the 595–600 strike brought home

*Build 600. Six builds, run back to back, each one behind its own exit gate: a fresh verifier with 0 FAIL, a name scan with 0 hits, the blind-spot harness self-test, the Key 7.2 referee, a clean `/tmp`, and an archive diff of 0 against the strike's starting snapshot of 11,113 files. Every number in the tables below is read from the builds' own records by `scripts/make_lootbox600.py`.*

## The trophies

1. **Co-weight 12 is closed: wt₃(2ⁿ) ≤ D − 13 for every n > 8** (597). The three hot leaves that 484, 546 and 575 couldn't crack all fell once the driver started at their children instead of their roots. The spine of (3, [3]) snaps at k = 9, the spine of (2, [2]) at k = 7, and (1, [1]), the one everybody called the hottest, died in 21 minutes to the single lens 6481. 27 dead sub-cones, 0 open. That was OPEN since the co-weight 12 tree was set up.
2. **The off-ray ceiling moves from D − 44 to D − 45** (596). The lone 47 is dead at L = 120 in all 132 classes (278,694,268,908 lifts, 0 survivors), and the other 175 off-ray cells, certified at threshold 44 only, all pass a fresh threshold-45 sweep. Along the way the build caught that the earlier "D − 48 once the 47 dies" reading was too generous.
3. **No third dip** (598). w_min(2ⁿ) = 11 at n = 74, 75 and 76, each by an exhaustive nine-unit ledger resumed from 586.
4. **The eighth moment in closed form** (600). (a, b) → (70a + 112b, 8a + 29b), roots (99 ± 9√65)/2, exact in Q(√65); the RMS ladder 1.414, 1.565, 1.673, 1.745 keeps climbing.
5. **The corner law, stratified** (595). Exact step factors 65/49 and 16640/117649, the convex energy bound and the deep-switch tail bound, on every row to depth 37.
6. **Key 7.3 and the clean gate over 416..599** (600). Everything Key 7.2 checked, plus layer 8 for 593..599 and four more planted faults.

## Every build, with its own verifier count

| build | folder | what | outcome | verify PASS / FAIL |
|---|---|---|---|---|
| 595 | `borrowweld595/` | borrow-wave weld, corner law | corner law stratified by first switch, exact to depth 37; convex and tail bounds PROVED; "every root enters by 27" is false (1/16, 6/32, 8/64 never enter by 30), only a weighted entry holds | 54 / 0 |
| 596 | `offray7bit596/` | the lone 47, the off-ray ceiling | all 132 L = 120 classes dead (47 cell clears 48); the other 175 cells clean at threshold 45: **off-ray D − 45** (C-A); seven-bit weight 3 audited, NOT closed (57 solutions, stages C–F never run) | 29 / 0 |
| 597 | `coweight12spine597/` | co-weight 12 hot leaves | spine (7, [3, 4]) snaps at k = 9; (2, [2]) and (1, [1]) closed from their children: **co-weight 12 closed, wt₃(2ⁿ) ≤ D − 13** (C-A) | 21 / 0 |
| 598 | `unitdip76_598/` | nine units at n = 74..76 | **w_min = 11 at n = 74, 75, 76**: no third dip (C-A) | 25 / 0 |
| 599 | `tau90halftube599/` | τ₉₀ and the K = 25 tube | (90, 55): 147,778 / 262,137 cones, no witness, OPEN; K = 25 tree 51.1333% dug, max still 279 (C-A) | 22 / 0 |
| 600 | `milestone600/` | eighth moment, prefactor, Key 7.3, clean gate, atlas, this lootbox | see below | `raw/verify.txt` |

Verifier checks across 595..599: **151 PASS, 0 FAIL**, as recorded by each build's own `raw/verify.txt`.

## The clean gate

`CLEAN GATE: 5189 / 5189 live checks, all suites pass; real tree UNTOUCHED (0 bytes, 0 timestamps); fault injection 4/4 caught, comparer self-test OK, Key 7.2 fault test 4/4, Key 7.3 fault test 4/4 -> PASSED  (2645 s)`

The gate copies the whole archive to `/tmp`, binds the copy over the project path inside a private mount namespace, and runs every verifier from 416 to 599 there, along with the Key referees up to 7.3, the atlas checker, the harness and a name scan of every .md in 552..600. Then it hashes the real tree again. Four doctored archive files, a comparer self-test, the Key 7.2 fault test and the Key 7.3 fault test all have to turn red. This is the third run: the first lost four Python packages to a container restart, and the second hit an ordering bug in the new gate itself. Both are kept in `raw/` and explained in `build600.md`.

## What didn't land, said plainly

- **Seven-bit weight 3 across ℕ⁹ is not closed.** The brief said 18 solutions; the census has 57 (18 with a = 0, 39 with a ≥ 1), and stages C–F of the a ≥ 1 branch have never been run (596).
- **τ₉₀ is still OPEN.** 147,778 of 262,137 cones are finished with no weight-55 survivor (599).
- **H_max(25) is still OPEN** at 51.1333% dug (599).
- **The 545 prefactor barely moves.** 0.909686 at d = 10 down to 0.909677 from d = 20 on: the m = 2 piece sets it (600).
- **Uniform subtree entry is false as stated.** Some root subtrees never enter the clean region by depth 30; only a weighted cut holds (595).
- **The 8-bit stage C ghost** was not attacked (596).

## Score

Strict **5/7**, workshop **6/7**, unchanged since Key 7.0. Every new result is a finite certificate or a closed form. None of them is an all-K law for Lock 5a or Lock 5b, so **no 6/7 claim is made**. The lethal controls C1–C4 were rejected at every one of the six exit gates.

## Handoff: the cheapest next moves

- **Off-ray D − 46, then D − 48**: rerun the 175 cells of `offray7bit596/raw/cells175.txt` at threshold 46 (about 1.5 h) and 48 (3–4 h) with 549's engine.
- **τ₉₀**: resume `tau90halftube599/raw/cones/cones_m90_K55.txt` with `freecap599.c`.
- **H_max(25)**: run `tau90halftube599/raw/R2_runlist_next.txt` (2,008 roots).
- **Co-weight 13**: the split-on-timeout driver from `coweight12spine597/`, started at the children of every leaf.
- **Seven-bit weight 3**: stages C–F of the a ≥ 1 branch (priced in 581 at about 3.4 h, 1.5 h and 5 h for C, D, E).
- **Dips past 76**: the same engine and ledgers at n = 77 and up.
