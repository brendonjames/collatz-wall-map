# Build 597: the spine snaps at k = 9, and all three hot leaves are dead, so co-weight 12 closes

**Short version.**

- **The spine (7, [3, 4]) is dead.** It was the last open sub-cone under the hot leaf (3, [3]) after 575. I started the split-on-timeout driver right on it. It didn't answer in 10 minutes, so it split; its child (8, [3, 4]) didn't answer either and split again; and then the rail snapped. **(9, [3, 4]) died in 104 s** (1,652 base rows, every one killed by the lens 282429005041), and the three zero-adding siblings (8, [3, 4, 8]), (9, [3, 4, 9]) died too. 22 minutes in total. Together with 575's 13 closed sub-cones, **the hot leaf (3, [3]) is closed with nothing left open** (COMPUTER-ASSISTED).
- **Then the two hotter leaves fell, faster than the cooler one.** The brief only asked for (7, [3, 4]) and then "if time" (2, [2]) and (1, [1]). I started each of those from its two children instead of its root, the same trick as 575. **(1, [1]) closed in 21 minutes**: five sub-cones, every one killed by 6481 alone. **(2, [2]) closed in 42 minutes plus a 47-second resume**: one child died in 27 s, and the other went down its own spine (k, [2, 4]) until it snapped at k = 7.
- **What that adds up to.** The co-weight 12 tree has three parts: the tail j ≥ 23 (453), the top leaves j = 4..22 (524), and the three hot leaves j = 1, 2, 3. 484 wrote down that the leaf tree is the last piece of the global bound **wt₃(2ⁿ) ≤ D − 13**. With this build every piece has an exact certificate, so **that global bound is now COMPUTER-ASSISTED**, not OPEN. That's the trophy of this build.

No 6/7 claim: this is a finite certificate for one co-weight, not an all-K law. Verifier: `raw/verify.txt` (0 FAIL).

Folder: `coweight12spine597/`. Read-only deps: `coweight12_575/` (the driver it extends, the leaf engine copy, its checkpoint `hot3_s12.jsonl`), `shadowray399/` and `axes324/` (imported read-only by the engine), `reposync411/`, `harness294/`. The C join (`scripts/leafjoin597.c`, byte-identical to 575's) was compiled only into `/tmp/b597_w` (deleted). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

## How the walk works (same rule as 575, now with a start node and per-node checkpoints)

A node (k, E) is the set of co-weight 12 candidates whose zero positions up to k are exactly E. It's covered by its two children, (k+1, E) ("the next position is nonzero") and (k+1, E + [k+1]) ("the next position is a zero"). That covering doesn't depend on whether the parent was ever searched. So a node that doesn't answer inside the node wall (10 minutes) is simply split, and a sub-cone counts as **closed** when its node search finishes and nothing survives.

575's driver always started at the children of (3, [3]). The 597 copy takes the start node as an argument, and on top of the append-only `raw/<tag>.jsonl` it writes every finished node into its own file under `raw/subcones/` (23 files). A restart reads both and never repeats a finished node; the (2, [2]) run used exactly that to finish its one leftover node.

An "ALIVE" line is not a counterexample. It means some rows survive the lenses at that node's precision, so the node gets split just like a timeout. Two nodes on the (2, [2]) spine came back ALIVE with 11 surviving classes; both of their subtrees then died one or two levels down.

## B1. The spine of (3, [3]) (COMPUTER-ASSISTED)

| node | verdict | base rows | killed by | time |
|---|---|---|---|---|
| (7, [3, 4]) | no verdict in 600 s → split | | | 600 s |
| (8, [3, 4, 8]) | dead | 748 | 282429005041 | 176 s |
| (8, [3, 4]) | no verdict in 600 s → split | | | 600 s |
| (9, [3, 4, 9]) | dead | 717 | 282429005041 | 15 s |
| **(9, [3, 4])** | **dead** | **1,652** | **282429005041 (292,646,844 kills)** | **104 s** |

This is the same ladder 524 saw at leaf 4 ((k, [4, 5]) alive until k = 10, then snapped by the same big lens), one bit lower and one level earlier. The verifier walks the whole tree under (3, [3]) from 575's checkpoint plus this one: **16 closed sub-cones, 0 open**.

## B2. Leaf (2, [2]) (COMPUTER-ASSISTED)

| node | verdict | base | killed by | time |
|---|---|---|---|---|
| (3, [2, 3]) | dead | 70 | 6481 | 27 s |
| (3, [2]) | no verdict → split | | | 600 s |
| (4, [2]) | dead | 636 | 6481 | 42 s |
| (4, [2, 4]) | ALIVE (11 classes) → split | 293 | | 505 s |
| (5, [2, 4, 5]) | dead | 0 | (no base rows) | 3 s |
| (5, [2, 4]) | ALIVE (11 classes) → split | 293 | | 424 s |
| (6, [2, 4, 6]) | dead | 48 | 282429005041, 530713 | 17 s |
| (6, [2, 4]) | no verdict → split | | | 600 s |
| (7, [2, 4]) | dead | 293 | 282429005041, 530713 | 259 s |
| (7, [2, 4, 7]) | dead (in the resume) | 189 | 282429005041, 530713 | 47 s |

The first run hit its 40-minute wall with (7, [2, 4, 7]) the only node left open. The resume read the checkpoint, skipped the 8 finished nodes, and closed it in 47 seconds.

## B3. Leaf (1, [1]) (COMPUTER-ASSISTED)

| node | verdict | base | killed by | time |
|---|---|---|---|---|
| (2, [1]) | no verdict → split | | | 600 s |
| (3, [1]) | dead | 3,113 | 6481 | 51 s |
| (3, [1, 3]) | dead | 1,923 | 6481 | 25 s |
| (2, [1, 2]) | no verdict → split | | | 600 s |
| (3, [1, 2, 3]) | dead | 171 | 6481 | 3 s |
| (3, [1, 2]) | no verdict → split | | | 600 s |
| (4, [1, 2]) | dead | 574 | 6481 | 23 s |
| (4, [1, 2, 4]) | dead | 371 | 6481 | 4 s |

That's the surprise of the build. The leaf that 546 called the hottest is the easiest once you stop searching its root. Every terminal node died to the single lens 6481. What made the roots slow was the row descent at a coarse pin, not the survivors: one bit of extra pin and the rows collapse. (HEURISTIC reading, the timings are MEASURED.)

## B4. Why this closes co-weight 12

484's map of the co-weight 12 tree: the first zero j ≥ 23 is the tail (453 closed all 432 residues); the top leaves are (j, [j]) for j = 4..22 (524 closed all 19, the last one, (4, [4]), through its own spine); and the three hot leaves j = 1, 2, 3 were the last open piece. This build plus 575 closes all three. So every branch of the co-weight 12 tree ends in an exact dead certificate from the same unchanged engine, and **the global bound wt₃(2ⁿ) ≤ D − 13 stands COMPUTER-ASSISTED** — it was the one 484 and 546 left OPEN for exactly this reason.

## Verifier (`scripts/verify597.py`)

It walks four trees from the stored checkpoints: the whole of (3, [3]) from 575 + this build (must be 16 closed, 0 open), and the four children of the two hotter leaves (each must match its summary, with an empty open list). It checks that 575 left exactly (7, [3, 4]) open and that this build started there. It recompiles the join from source into `/tmp/b597_w`, regresses node (4, [3]) against 575's archived verdict (dead, base 4,555), and re-runs this build's quickest closed sub-cone live. Three planted faults must be caught: a closed node deleted, a dead node marked alive, and a split node missing a child. Then the standard tail (controls C1–C4, harness, name scan, hygiene, archive diff).

## Honest tag table

| claim | status |
|---|---|
| (7, [3, 4]) splits to (9, [3, 4]), which dies; all siblings die | COMPUTER-ASSISTED |
| hot leaf (3, [3]) closed (575 + 597: 16 sub-cones dead, 0 open) | COMPUTER-ASSISTED |
| hot leaf (2, [2]) closed (6 sub-cones dead, via its (k, [2, 4]) spine) | COMPUTER-ASSISTED |
| hot leaf (1, [1]) closed (5 sub-cones dead, all to 6481) | COMPUTER-ASSISTED |
| co-weight 12 tree closed (453 tail + 524 top leaves + 575/597 hot leaves) | COMPUTER-ASSISTED |
| global wt₃(2ⁿ) ≤ D − 13 | **COMPUTER-ASSISTED** (was OPEN in 484, 546) |
| hot roots are slow because of the row descent at a coarse pin, not because of survivors | HEURISTIC |
| co-weight 13 and beyond | OPEN |
| 6/7 | not claimed |
