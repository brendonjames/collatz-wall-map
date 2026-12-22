# Build 574: the bit desert, out to weight 46

**Short version: the bit-desert tree now covers every start of binary weight up to 46, exhaustively. It runs as 2,037 independent shards, each walked depth-first with no level ever held in memory. The last level alone has 17,714,947,984 nodes. Result, exact and at any size: **no positive start of binary weight ≤ 46 free-runs more than 75 steps.** Weight 45 tops out at 72 and weight 46 at 75. So τ_d* ≥ 47 for every d > 75, up from "weight 43 for d > 67" in 564. As a bonus, the tree re-derives τ_d* exactly for d = 68..75 by a completely different algorithm from the certifier that first found them, and every value agrees.**

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `desert45_574/`. Read-only deps: `realblock564/` (desert564.c and its level-40 table), `freecap8_478/` (the archived τ table), `reposync411/`, `harness294/`. Nothing outside this folder was written. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, C ran only in `/tmp/b574_w`, and nothing was committed.

| file | what it does |
|---|---|
| `scripts/desert574.c` | 564's tree code verbatim (prefix cap, 256-bit exact free run with an overflow flag, per-level statistics), turned into a sharded depth-first walk. Each level-14 node is one shard, one thread. Each finished shard appends one checkpoint line, and a restart skips finished shards. A wall clock stops new shards. |
| `scripts/p574.py` | Merges the shards, checks the 564 overlap, re-derives τ_d* and states the all-size bound. Writes `raw/B.txt`, `raw/B.json`. |
| `scripts/verify574.py` | Fresh-code verifier. |
| `raw/shards_R43.txt`, `raw/top_R43.txt`, `raw/B_R43.*` | The weight-45 run (1,054 s). |
| `raw/shards_R44.txt`, `raw/top_R44.txt`, `raw/B.*` | The weight-46 run (1,839 s). |

---

## B1. What the tree is (recap, PROVED in 562)

Level r holds starts of binary weight r + 2. The root is T = 3. A node T, whose last added bit is a and whose exact free run is F, has the children T + 2^(b+2) for a < b ≤ 3F − 1. The cap is the prefix lemma: a bit placed higher than 3F − 1 can't change the first F steps, so it can't help. Every start that could free-run long at weight r + 2 is in level r. So the largest free run on the level is the largest free run of *any* positive start of that weight, at any size.

## B2. Why it now fits (COMPUTER-ASSISTED)

564 built whole levels in memory, which stops being possible near 2·10^9 nodes per level. Here the 2,037 level-14 nodes are independent subtrees. Each one walks depth-first to level R with a fixed-size accumulator, so memory doesn't depend on level size at all. Weight 45 took 17.6 minutes and weight 46 took 30.6 minutes on 4 cores. The overflow flag never fired: every free run is exact on 256-bit integers.

## B3. The new levels (COMPUTER-ASSISTED, exact)

| r | weight | nodes | M(r) | D_max |
|---|---|---|---|---|
| 40 | 42 | 2,109,044,724 | 67 | 67 |
| 41 | 43 | 3,590,311,972 | 69 | 69 |
| 42 | 44 | 6,112,224,417 | 70 | 70 |
| 43 | 45 | 10,405,886,213 | 72 | 72 |
| **44** | **46** | **17,714,947,984** | **75** | **75** |

- Levels 0..40 equal 564's table exactly: node counts, M(r), and the smallest start reaching M(r).
- Growth is still ×1.702 per level (17.71/10.41).
- The smallest weight-46 start reaching 75 steps is T = 104852707830886491985778680969770096162263267472716140991649531. The verifier re-walked it in big integers.

**ALL-SIZE STATEMENT (COMPUTER-ASSISTED, exact):** no positive start of binary weight ≤ 46 free-runs more than 75 steps. So a start that free-runs 76 or more steps has weight at least 47.

## B4. τ_d* from a second direction (COMPUTER-ASSISTED)

The least level that reaches free run ≥ d, plus 2, is τ_d*. That is the cheapest weight for d steps. The tree gives it for every d ≤ 75:

60:39, 61:39, 62:40, 63:41, 64:41, 65:41, 66:41, 67:42, **68:43, 69:43, 70:44, 71:45, 72:45, 73:46, 74:46, 75:46**

All of them equal the archived τ table. Before this build, τ_68..86 rested on the certifier's UNSAT runs alone (564 B3 could only confirm up to 67). Now **τ_68..75 are re-derived by an independent exhaustive method**: no lookahead tables, no search budget, a different algorithm. Only τ_76..86 still lean on the certifier alone.

The slope: weight 46 for 75 steps is 0.613 per step. The certifier's τ_86 / 86 = 0.616, and 565's floor τ ≥ 54 at d ≥ 87 is 0.62. The two methods are walking toward each other along the same line.

## Where it broke

Nothing broke. The limit is growth: weight 47 is about 3·10^10 nodes on the last level, roughly 52 minutes on these 4 cores. Weight 48 would be 90 minutes, weight 50 about 4.5 hours. The certifier's 54 at d = 87 is about 8 levels away, around 10^12 nodes on the last level. That's a long unattended night, but it's not out of reach any more now that the tree runs in fixed memory and resumes from checkpoints.

## Honest tag table

| claim | status |
|---|---|
| prefix lemma (the tree contains every start that matters) | PROVED (562) |
| exact level tables to weight 46 | COMPUTER-ASSISTED (564 overlap, Python rebuild to level 20, argmax re-walks) |
| no start of weight ≤ 46 free-runs more than 75 steps, at any size | COMPUTER-ASSISTED |
| τ_d* exact for d ≤ 75, matching the archive | COMPUTER-ASSISTED |
| ×1.702 growth per level | MEASURED |
| 6/7 | not claimed |
