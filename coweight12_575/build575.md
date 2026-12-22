# Build 575: cracking the hot leaf (3, [3]) open, down to one sub-cone

**Short version: in 546 the root of the hot leaf (3, [3]) ran for more than 1.6 hours and never answered. This time I didn't search the root at all. A node is covered by its two children no matter what its own verdict would have been, so I started from the root's children and split any node that hadn't answered in 10 minutes. In 40 minutes on 4 cores, **13 sub-cones closed dead**, with exact certificates from the unchanged 524 engine. Everything under (3, [3]) is now dead **except one sub-cone, (7, [3, 4])**. That is the node whose lowest zeros sit at 3 and 4, with positions 5, 6 and 7 nonzero. It's the spine of the leaf, and it's still OPEN. Leaves (2, [2]) and (1, [1]) weren't started.**

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `coweight12_575/`. Read-only deps: `coweight12c_524/` (the leaf engine and its join), `shadowray399/` and `axes324/` (imported read-only by that engine, as in 524), `coweight12close_546/` (the root attempt), `reposync411/`, `harness294/`. Nothing outside this folder was written. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, C was compiled and loaded only from `/tmp/b575_w`, and nothing was committed.

| file | what it does |
|---|---|
| `scripts/leafjoin575.c` | `leafjoin524.c` verbatim, compiled to `/tmp/b575_w/leafjoin575.so`. |
| `scripts/leaves575.py` | `leaves524.py` with one change: the library path. |
| `scripts/subcone575.py` | The split-on-timeout driver. Skips the root, runs 4 nodes at a time in separate processes, and splits a node with no verdict after the node wall. Checkpoints each finished node to `raw/hot3_s12.jsonl` (resume never repeats a node). |
| `scripts/verify575.py` | Covering walk, engine regression, live re-run. |
| `raw/hot3_s12.jsonl`, `.log`, `_summary.json` | Every node: verdict, base count, class count, kills per prime, seconds. |

---

## A1. The trick: don't wait for a slow node, split it (PROVED from the 399 split rule)

The split rule from 399/524 says a node (k, E) is covered by (k + 1, E) and (k + 1, E + [k + 1]). The second child only exists while |E| < 12. Covering is a statement about the *sets*, not about the search. So the parent's verdict is never needed: if both children are dead, the parent is dead. 546 sat on the root for 5,800 s because its driver only split *alive* nodes. Here a node that hasn't answered in 600 s is treated exactly like an alive one, and its children go into the queue. Each child pins n 3 times more finely, so the base join gets fewer rows and the slow descent has less to chew on.

## A2. What happened (COMPUTER-ASSISTED)

| node | verdict | base rows | time |
|---|---|---|---|
| (4, [3]) | **dead** | 4,555 | 50 s |
| (4, [3, 4]) | split at 600 s | | |
| (5, [3, 4, 5]) | **dead** | 520 | 166 s |
| (5, [3, 4]) | split at 600 s | | |
| (6, [3, 4, 6]) | alive (5 classes) | 678 | 423 s |
| (7, [3, 4, 6]) | **dead** | 678 | 133 s |
| (7, [3, 4, 6, 7]) → … → (15, [3, 4, 6..15]) | a chain of alive nodes, each with one dead sibling | 286 → 1 | 55 s → 0.0 s |
| (8..16, …) siblings | **all dead** | | under 21 s each |
| (6, [3, 4]) | split at 600 s | | |
| (7, [3, 4, 7]) | **dead** | 780 | 143 s |
| **(7, [3, 4])** | **OPEN** (global wall) | | |

In total: 13 dead, 3 split, 1 open.

The (6, [3, 4, 6]) branch is worth a look. It peels exactly like 524's leaf-4 spine did. At each step the node with the next zero added stays alive in 5 n-classes, while its sibling (no new zero) dies at once. The base count drops 678 → 286 → 118 → 50 → 21 → 9 → 4 → 2 → 1 → 1 until the zero set is full (12 zeros at k = 15), and then the last child (16, …) dies. That's the 524 shape exactly. The "5 classes" signature keeps showing up, and in those nodes the kills come almost entirely from the two far stage primes 282429005041 and 150094634909578633 (MEASURED; I don't know why it is always 5).

## A3. Why the spine is hot (HEURISTIC)

What's left is (7, [3, 4]): zeros at 3 and 4, positions 5 to 7 nonzero, and 10 zeros still to place above 7. Among the depth-7 nodes it is the one with the fewest zeros pinned, so the most freedom. Every other branch either had position 4 nonzero ((4, [3]) died at once) or pinned a third zero at 5, 6 or 7, and those all died. The spine (k, [3, 4]) behaves like 524's (k, [4, 5]) did: alive or slow at every k until about k = 10, where it finally dies. 524's spine took 70–114 s per node at leaf 4. Here it takes more than 600 s per node. That's the same factor of roughly 3 to 6 per bit of pin that 546 measured between leaf 4 and leaf 3.

## A4. Checks (COMPUTER-ASSISTED)

- Engine regression: (6, [4, 5, 6]) and (7, [4, 5, 7]) reproduce 524's archived verdicts exactly (dead, base 289 and 584).
- The verifier re-ran the quickest closed sub-cone live and got the same verdict and base count.
- Covering walk: starting from the root's two children, every node in the checkpoint is dead, or split/alive with both children present, and the only leftover is the one open node.

## Where it broke

The wall, not the method. (7, [3, 4]) is one node. Its two children are (8, [3, 4]) and (8, [3, 4, 8]). On 524's pattern the zero-adding child dies in a couple of minutes and the spine continues. Two or three more 40-minute slots with this driver, resumed from `raw/hot3_s12.jsonl`, should close (3, [3]) completely, if the spine dies around k = 10 the way leaf 4's did. Leaves (2, [2]) and (1, [1]) are hotter again. They need the same treatment, from scratch.

## Honest tag table

| claim | status |
|---|---|
| split-on-timeout is sound (covering by children is verdict-free) | PROVED (from the 399 split rule) |
| 13 sub-cones of (3, [3]) dead | COMPUTER-ASSISTED (524 engine, checkpointed, regressed) |
| (3, [3]) reduced to the single sub-cone (7, [3, 4]) | COMPUTER-ASSISTED |
| (7, [3, 4]) | OPEN |
| leaves (2, [2]), (1, [1]) | OPEN (not started) |
| co-weight 12 closure | OPEN |
| spine hotness from the coarse n pin | HEURISTIC |
