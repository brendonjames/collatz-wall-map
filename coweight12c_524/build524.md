# Build 524: a C hash-join engine for the co-weight 12 top leaves j = 4..22

**Folder:** `coweight12c_524/` · **Read-only deps:** `coweight12leaves_484/`, `coweight12full_453/`, `shadowray399/`, `axes324/`, `reposync411/`, `harness294/` · **Verify:** `python3 -I -B coweight12c_524/scripts/verify524.py` → `raw/verify.txt`

## The headline

The question the queue asked was blunt: does the single prime 6481 still kill every mid leaf at co-weight 12 in one shot, the way it did one rung down? **Almost, and the one place it doesn't, the leaf breaks open after one more cut.**

- 18 of the 19 top leaves j = 5..22 die outright. j = 17..22 have no base rows at all, and for j = 5..16 every single base row is killed by 6481 alone. (COMPUTER-ASSISTED)
- Leaf (4, [4]) is the crack. It has 5013 base rows, 6481 kills 4882 of them, and **131 rows survive every lens in 14 classes.** So "6481 kills all mid leaves in one shot" is FALSE at co-weight 12. (COMPUTER-ASSISTED)
- Then we split leaf (4, [4]) one bit at a time. The split tree under it has 12 nodes: a spine of 5 alive nodes (5..9, [4, 5]) and 7 terminal nodes, every one dead. Nothing is left open. **So leaf (4, [4]) is closed after all, and with it every top leaf j = 4..22 at co-weight 12.** (COMPUTER-ASSISTED, on the 399 split engine plus this build's C join)

The leaves j = 1, 2, 3 are the hot ones and were out of scope for this build; they stay OPEN.

## P0: the engine swap

### What the slow part was

The base stage of a leaf search is a giant matching problem. For every shift s (one per pair of n-class and top residue d, so s = target − 3^d mod Mb) and every side-B value b, you want all side-A values a with a + b ≡ s (mod Mb). The old numpy loop did one binary search per (b, shift): 64 classes × 48 residues × 2.6 M side-B values is about 8·10⁹ searches per leaf. That's where the 702 s went.

### What the C join does instead

`scripts/leafjoin524.c` (built into `/tmp/leafjoin524.so` and called through ctypes from `scripts/leaves524.py`) turns it around:

1. Sort side B once. For a fixed shift, the keys s − b mod Mb then come out in *decreasing* order, as two monotone runs with one wrap.
2. Give side A a top-bit directory: `dir[i]` is the first index whose top bits are ≥ i. A lookup is one directory read plus a scan of a bucket that holds about two entries.
3. Because the keys are monotone, the reads walk through memory in order instead of jumping around, so the cache stays warm.
4. Shifts are spread across 4 OpenMP threads.

The output is one record per hit (shift index, sorted-B index, first A index, count), and the Python driver maps the B indices back. The lens stages after the base (6481 and the big primes) are 399's code, unchanged.

### Regression

- Co-weight 11, leaf (4, [4]): **dead, 2062 base rows, all 2062 killed by 6481**, in 10.2 s (8.5 s of it in the join). 399's archived line reads exactly the same, and that run took 702 s. This is roughly a **70× speedup**, bit-for-bit on the base count and kill table. (COMPUTER-ASSISTED; verify reruns it fresh into `/tmp`)
- Planted co-weight 12 solutions (12 zeros, c ≠ 1), each built so that a real solution sits inside a specific leaf:
  - plant 4: c = 170406824313167737702571, n = 7, D = 54, zeros [15, 18, 25, 29, 34, 36, 42, 44, 45, 48, 50, 52]. Leaf (15, [15]) comes back **ALIVE**: base 1722, 462 rows alive.
  - plant 5: c = 1235923014046363198037, n = 5, D = 48, zeros [16, 18, 22, 23, 27, 31, 32, 33, 34, 38, 39, 43]. Leaf (16, [16]) comes back **ALIVE**: base 462, 462 rows alive.
  - 2/2 plants survive, so the engine can't kill a real solution by accident. (COMPUTER-ASSISTED, lethal control)
- I first tried plants with seeds 1 and 2 (leaves with small j). They were too slow under the cap and were killed, so the plants were moved to j ≥ 14.

### One bug, found and fixed

The first subtree run crashed with an IndexError. The cause: side B is cached between nodes, and the cache key left out the B grouping (`gBg`). When the zero count changed from one node to the next, the engine reused stale side-B data. The key is now `('dir', L0, tuple(gA), tuple(gBg), Mb)`. The three nodes computed before the crash, (5, [4]), (5, [4, 5]) and (6, [4, 5]), agree exactly with the fixed rerun, so the bug only ever caused crashes, never wrong verdicts. The crashed log is kept as `raw/E2_subtree4_s12_crashed_run.log`. (verify checks both the fix and the agreement.)

## E1: the sweep, j = 22 down to 4

`raw/E1_sweep_s12.txt` / `.json`, 536 s total:

| leaf | verdict | base rows | killed by |
|---|---|---|---|
| (22..17, [j]) | dead | 0 | nothing to kill |
| (16, [16]) | dead | 179 | 6481: 179 |
| (15, [15]) | dead | 641 | 6481: 641 |
| (14, [14]) | dead | 641 | 6481: 641 |
| (13, [13]) | dead | 1846 | 6481: 1846 |
| (12, [12]) | dead | 1937 | 6481: 1937 |
| (11, [11]) | dead | 3207 | 6481: 3207 |
| (10, [10]) | dead | 3625 | 6481: 3625 |
| (9, [9]) | dead | 4369 | 6481: 4369 |
| (8, [8]) | dead | 4620 | 6481: 4620 |
| (7, [7]) | dead | 5062 | 6481: 5062 |
| (6, [6]) | dead | 4808 | 6481: 4808 |
| (5, [5]) | dead | 2740 | 6481: 2740 |
| **(4, [4])** | **ALIVE** | 5013 | 6481: 4882, then 131 rows slip past every lens (14 classes), 401 s |

### Why 6481 is so lethal here, and why it finally misses

In shop terms, 6481 is a filter whose holes line up almost perfectly with where the mid-leaf rows land. Each base row fixes a pair of residues, and the "is this really a power-of-3 shape" test mod 6481 is a single lookup that happens to fail for every row the base stage produces at j = 5..16. That's a pattern, not an accident. 6481 also cut every mid leaf at co-weight 10 and 11. (HEURISTIC as an explanation; the kill counts themselves are COMPUTER-ASSISTED.)

At co-weight 12, leaf 4 is the widest mid leaf: it's lowest, so it has the most free bits, and it has the most base rows (5013). The extra zero gives the rows enough room that 131 of them find residues 6481 can't see. The big lenses after it (56227703611393, 282429005041, 15121, 16569793) chew through tens of millions of lifted candidates, but 131 base rows still come out the far side.

## E2: cracking leaf (4, [4]) open

The move: if a leaf is too fat to kill in one shot, split it on the next bit. A node (k, E) has two children: (k+1, E), where bit k+1 is not a zero, and (k+1, E + [k+1]), where bit k+1 is a zero. Those two cases cover everything, so if every terminal node of the split tree is dead, the parent is dead.

`raw/E2_subtree4_s12.txt` / `.json`, a 900 s deadline, finished in 812 s:

```
(4,[4]) ALIVE (from E1)
├─ (5,[4])            dead   base 5013   6481 4882, then 56227703611393 + 282429005041 finish it
└─ (5,[4,5])          ALIVE  base 1464
   ├─ (6,[4,5,6])     dead   base 289    6481 alone
   └─ (6,[4,5])       ALIVE  base 1464
      ├─ (7,[4,5,7])  dead   base 584    6481 alone
      └─ (7,[4,5])    ALIVE
         ├─ (8,[4,5,8])  dead  base 541  6481 alone
         └─ (8,[4,5])    ALIVE
            ├─ (9,[4,5,9])   dead  base 505  6481 alone
            └─ (9,[4,5])     ALIVE
               ├─ (10,[4,5,10]) dead  base 364  6481 316 + 282429005041
               └─ (10,[4,5])    dead  base 1464 6481 1394 + 282429005041
```

The tree has 12 nodes: 7 terminal nodes, all dead, and 5 alive spine nodes, each with both children searched. The open frontier is empty. verify524 rebuilds this closure from the JSON on its own: it walks from (4, [4]), demands both children of every alive node, and checks that every terminal node is dead. (COMPUTER-ASSISTED)

### The shape is the interesting part

Look at that spine. It's a ladder: (k, [4, 5]) stays alive from k = 5 all the way to 9, with base 1464 every time, while its "add a zero at k+1" sibling dies immediately to 6481 alone. The survivors don't spread out as the tree goes down; they slide straight down one rail. The rail finally snaps at k = 10, where 282429005041 catches the last 70 rows that 6481 leaves.

So the picture at co-weight 12 is:

- 6481 is still the main blade. It kills almost everything, at every node.
- The leftovers don't form a cloud. They are a thin thread that runs down the "no new zero" side of the tree.
- A second big lens snaps the thread a few rungs down.

That's a useful structural hunch for co-weight 13. Expect the same thread, probably longer. A good next engine would follow the thread directly instead of splitting blindly: compute only the spine node at each rung, and price the dead sibling with 6481 alone, which costs about 1 s. (HEURISTIC)

## Claims

| Claim | Tag |
|---|---|
| The C join reproduces 399's co-weight 11 leaf (4, [4]) bit for bit (2062 base rows, all killed by 6481), 702 s → 10.2 s | COMPUTER-ASSISTED |
| 2/2 planted co-weight 12 solutions survive in their leaves (lethal control) | COMPUTER-ASSISTED |
| Co-weight 12 leaves j = 5..22 are dead; j ≥ 17 have no base rows; j = 5..16 die to 6481 alone | COMPUTER-ASSISTED |
| "6481 kills every mid leaf j = 4..22 in one shot" at co-weight 12 | FALSE (leaf 4 keeps 131 rows) |
| Leaf (4, [4]) is closed by a complete 12-node split tree, with all 7 terminal nodes dead | COMPUTER-ASSISTED |
| So all 19 top leaves j = 4..22 at co-weight 12 are closed | COMPUTER-ASSISTED |
| The cache-key bug only crashed the run; it never flipped a verdict (the 3 overlapping nodes agree) | COMPUTER-ASSISTED |
| Survivors run down a single "no new zero" rail | MEASURED (one leaf) / HEURISTIC as a general pattern |
| Hot leaves j = 1, 2, 3 at co-weight 12 | OPEN (out of scope here) |

## Files

- `scripts/leafjoin524.c`: the C join (OpenMP, top-bit directory).
- `scripts/leaves524.py`: driver with REG, PLANT, SWEEP and SUBTREE modes; it reuses 399's split engine read-only and swaps in the C join.
- `scripts/verify524.py`: regenerates `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`.
- `raw/P0_reg_s11_leaf4.txt`, `raw/P0_plant_s12.txt`, `raw/E1_sweep_s12.{txt,json}`, `raw/E2_subtree4_s12.{txt,json}`, `raw/E2_subtree4_s12_crashed_run.log`.
