# Build 609: co-weight 13 leaves 13 down to 5 are dead; leaf 4 runs hot, and leaves 1 to 4 stay open

**Short version.**

- **Leaves j = 13, 12, …, 5 of the co-weight 13 tree are all dead** (COMPUTER-ASSISTED). Every row in every one of them is killed by 6481 alone. With 608's tail and top leaves, **the co-weight 13 tree is dead everywhere except the four lowest leaves, j = 1, 2, 3, 4.**
- **Leaf 4 is the first hot one.** It gave no verdict in 11 minutes, which is the same place co-weight 12's leaf 4 first came back ALIVE (524). I split it into its two children and gave them a 30-minute wall:
  - The zero-at-5 child (5, [4, 5]) split twice on time. One grandchild, (6, [4, 5, 6]), died outright: 712 rows, all killed by 6481. Its frontier (7, [4, 5]) and (7, [4, 5, 7]) is OPEN.
  - The other child (5, [4]) never got a verdict. Its worker was killed for memory while the planted control was also running, so it's OPEN with nothing searched.
- **Still OPEN:** leaves 1, 2, 3 and most of 4. So **wt₃(2ⁿ) ≤ D − 14 is not global yet.** For co-weight 12, the matching hot leaves took two more builds (575 and 597) with the child-start splitting driver. Expect the same here, at a higher cost per node.

No 6/7 claim. Verifier: `raw/verify.txt` (0 FAIL). It re-reads both sweep ledgers with fresh code and checks that leaf coverage is contiguous. It re-runs one co-weight 13 leaf live from a fresh compile of the C join, plus one co-weight 12 leaf against 524's archive. It re-runs 524's planted co-weight 12 leaf solution (seed 5) through this build's engine, and it must come back ALIVE with exactly the archived numbers. It catches four planted faults.

Folder: `coweight13hot609/`. Read-only deps:
- `coweight13tail608/` (top-leaf ledger and the engine copy)
- `coweight12spine597/` (C join and split driver)
- `coweight12c_524/` (co-weight 12 leaf archive for the regression)
- `shadowray399/`, `axes324/` (imported read-only)
- `reposync411/`, `harness294/`

C ran only in `/tmp/b609_w` (deleted before the gate). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/leaves609.py`, `scripts/leafjoin609.c` | 608's leaf engine and 597's C join. Only the library path changes, and the verifier checks that. |
| `scripts/subcone609.py` | 597's split-on-timeout driver, pointed at leaves609 and co-weight 13. |
| `scripts/verify609.py` | Verifier. |
| `raw/E1_sweep_s13_low.txt` | Leaves 13 to 5, one line each. The run was cut by its outer timeout while it was on leaf 4. |
| `raw/leaf4a.log`, `raw/leaf4b.log`, `raw/leaf4b.jsonl`, `raw/subcones/` | The two leaf-4 children. |
| `raw/P0_plant_s12_seed5.txt` | Lethal control: 524's planted c ≠ 1 leaf solution re-run through this engine. |
| `raw/P0_plant_s12_seed4_cutoff.txt` | Seed 4's run, cut at a 45-minute wall with no verdict (header only). |
| `raw/P0_plant_s13_cutoff.txt` | A co-weight 13 planted leaf control that ran 67 minutes with no verdict. It's kept as a header-only log, and no verdict is claimed. |
| `raw/A.json` | Coverage summary. |

## The sweep (COMPUTER-ASSISTED)

| leaf j | base rows | killed by | time (s) |
|---|---|---|---|
| 13 | 4,112 | 6481 | 303 |
| 12 | 7,528 | 6481 | 158 |
| 11 | 7,790 | 6481 | 117 |
| 10 | 10,591 | 6481 | 246 |
| 9 | 10,858 | 6481 | 260 |
| 8 | 12,255 | 6481 | 256 |
| 7 | 12,550 | 6481 | 251 |
| 6 | 12,121 | 6481 | 222 |
| 5 | 7,084 | 6481 | 216 |

Compare co-weight 12 (524). Its leaves 5 to 13 carried 1,800 to 5,000 rows each and took 7 to 8 s. Here the rows run 2 to 3 times higher and the time is about 30 times higher. Part of that is sharing the box with three other jobs. The rest is the heavier base at one more zero (MEASURED only as wall time, not profiled). The shape is the same: the row count climbs as j goes down, peaks around j = 7, then drops at 5. 6481 doesn't miss a single row. Its coset is one point, so for it the lens condition is an equation, and a leaf this cool just can't satisfy it.

## Why leaf 4 is different

Below j = 5 the fixed zero sits so low that the leaf's 3-adic pin leaves a lot of n-classes open. The base search then hands the later stages far more rows than 6481 can see, and the node needs lens primes from stages 144 and 432 to finish. At co-weight 12 that showed up as leaf 4 coming back ALIVE with 5,013 rows after 401 s, and needing a subtree. Here the same leaf didn't even finish its base in 11 minutes.

## Lethal controls

A planted c ≠ 1 solution has to survive the engine, or the engine is just killing everything. The co-weight 13 plant on leaf 14 didn't finish in 67 minutes. A planted solution can't be killed, so it has to be carried through every stage, which is the slow path. At co-weight 12 that already took 16 minutes. So for the control I re-ran 524's co-weight 12 plants through this build's engine, which is the same code with SCO switched. Even those were far slower on this box than in 524: both hit a 45-minute wall when four jobs shared the cores. I re-ran seed 5 alone with no wall. It has to come back ALIVE with 524's exact base and survivor counts. A co-weight 13 plant that finishes stays OPEN for 609b or later.

## Honest tag table

| claim | status |
|---|---|
| co-weight 13 leaves j = 5 … 13 dead | COMPUTER-ASSISTED |
| with 608: the co-weight 13 tree is dead for every first zero j ≥ 5 | COMPUTER-ASSISTED |
| sub-cone (6, [4, 5, 6]) dead | COMPUTER-ASSISTED |
| leaf 4 (frontier (5, [4]), (7, [4, 5]), (7, [4, 5, 7])), leaves 1, 2, 3 | OPEN |
| wt₃(2ⁿ) ≤ D − 14 on the shadow ray | OPEN |
| the hot leaves will need the child-start split driver, as co-weight 12's did | HEURISTIC |
