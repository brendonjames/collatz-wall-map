# Build 505: the other 59% of weight 24 is run to the last integer, and H_max(24) = 275 is closed over all of ℕ

**Folder:** `halfk24close_505/`. **Read-only deps:** `halfk24prune_493/` (the 1,818-root slice and its skipped list), `halfk23full_464/` (the engine and the complete weight-23 tree), `sparsehalf387/` (the K = 18 regression rows), `reposync411/` (name scan), `harness294/` (selftest). Nothing outside this folder was written; scratch binaries lived in `/home/user/work` and a temp dir.

## Scripts

| script | what it does |
|---|---|
| `scripts/k24close505.c` | 464's exact engine with three bookkeeping changes in `main()` only: a run-only list, no deadline, and one `TASK` line per root. The walk, the five-limb exact state, the interval fast paths and their exact fallbacks are byte-identical to 464 |
| `scripts/p0_505.py` | P0: the exact partition of the 4,255 weight-8 roots, the run list, and the K = 18 regression against 464 and 387 |
| `scripts/e2_505.py` | E2: glues 493's slice to this build's slice, checks conservation against 464, re-walks the champion in exact rationals, and states H_max(24) and R(24) |
| `scripts/verify505.py` | 18 checks, including an independent exact Python tree and three lethal controls |

## Raw

- `raw/P0.txt`, `raw/P0_regress_K18.txt`, `raw/E1_runlist.txt` (the 2,437 roots, in 493's own `SKIPPED` format)
- `raw/E1_K24_rest.txt` (the full uncapped run: one `TASK` line per root, the 1,818 `NOTRUN` roots, per-weight rows and T-histograms)
- `raw/E2_certificate.txt` (the glued tree, the conservation checks, the whole weight-24 histogram)
- `raw/verify.txt`, `raw/harness.txt`, `raw/namescan.txt`

## Headlines

1. **The theorem is closed (PROVED + COMPUTER-ASSISTED).** Over every odd integer whose binary expansion has exactly 24 ones, the deepest the half-tube walk can go is **T = 275**, and exactly one integer gets there:

   `0 2 4 5 24 37 61 70 75 90 93 106 115 121 126 159 164 179 201 211 213 216 218 222`

   That is the beam witness 493 found. Nothing in the other 59% of the tree even comes close.
2. **The remaining 2,437 roots topped out at 252.** This build ran them with no deadline, on 4 OpenMP threads, in **1,846.6 s** (about 31 minutes, a bit over 493's 25-minute guess). The best integer in this whole slice walks to 252. That is not just below 275. It is below the weight-23 record of 258.
3. **Conservation is exact to the last integer.** 493's slice holds 76,015,797,634 weight-24 integers and this one holds 109,787,071,990. Together that is **185,802,869,624**, which is exactly the number of weight-24 children 464 predicted from its complete weight-23 tree (its w23 node count). On top of that, every row from weight 1 to 23 of the glued tree (integer counts, node counts, deepest T, least champion, and the full T-histogram) is identical to 464's complete K = 23 run.
4. **The growth ratio barely moves.** nodes(24) = 557,408,600,212, so R(24) = nodes(24)/(4 · 3²³) = 139352150053/94143178827 ≈ **1.4802150489**. 464's R(23) was 1.4802150719.

## How the engine was reused, and what changed

The mechanics are the same as before, so here is just enough to hold the thing in your hands. Each integer r carries two things as it walks: its own k (which sets the letter at each step, through its parity) and the cell top B, measured against the cell width D_t = 2^(t+1).
- Letter 1 kills the walk when 3B ≤ D, and otherwise moves the top to 3B − D.
- Letter 0 moves the top to min(3B, D).
- Then k becomes (3k + letter)/2.

T(r) is the step where the walk dies. The children of r are r + 2^a for every a between r's top bit and T(r) − 1. At step a a child is its parent with k bumped by 3^a, so the tree can be walked parent-to-child without restarting.

464's engine does this in five 64-bit limbs, exactly. It also has two fast lanes, a one-level and a two-level interval walk in 128-bit integers, and those only commit to a death when the whole interval agrees. Anything undecided drops into the exact five-limb walk. This build did not touch any of that.

What changed is in `main()` only:
- **Run-only list.** The fourth argument used to mean "run these first". Now it means "run only these". Every root not named is printed as `NOTRUN`, so the run says out loud which roots it skipped and why.
- **No deadline.** A deadline of 0 now means no deadline. The run finishes every listed root or does not report at all.
- **One line per root.** Each root is walked into its own private accumulator first, and the build prints `TASK <root> | ints23 ints24 nodes24 H24 champion` before merging. That is what lets the verifier compare single roots against an independent tree.

## P0: the partition, and the regression (`raw/P0.txt`)

**The partition (COMPUTER-ASSISTED, exact set arithmetic).**
- 493's file lists 1,817 `DONE438` roots. Its header says the one priority root (the champions' stem `0 2 4 5 24 37 61 70`) also completed, and that root is not printed as `DONE438`. So the completed set is **1,818** roots.
- It lists **2,437** `SKIPPED` roots.
- Independently, this build's engine run at K = 18 with every root enabled enumerates all **4,255** weight-8 roots from scratch.

| check | result |
|---|---|
| completed ∩ skipped | 0 |
| all roots − (completed ∪ skipped) | 0 missing |
| (completed ∪ skipped) − all roots | 0 foreign |
| duplicates within either list | 0 and 0 |

So {1,818 done in 493} ⊔ {2,437 left} is exactly the 4,255 roots.

**The regression (COMPUTER-ASSISTED).** At K = 18 with every root run, the modified engine reproduces, for every weight 1 through 18:
- 464's integer counts, node counts, deepest T and least champion, and its full T-histogram;
- 387's half-open rows (the K = 22 run's rows up to weight 18).

The per-root `TASK` lines also add up exactly to the weight-17 and weight-18 rows, so the new per-root accounting loses nothing.

**Spot-check against an independent tree.** The brief asked for five roots from 493's completed side to be re-checked bit for bit. 493 never printed per-root numbers, so there is nothing per-root on disk to compare to at K = 24. Instead, `verify505.py` builds an **independent exact tree in Python with Fractions** (no C, no limbs, no intervals) at K = 12. It does this for 10 roots, 5 drawn from 493's completed set and 5 from this build's list, and compares each against the engine's `TASK` line: weight-11 count, weight-12 count, weight-12 nodes, deepest T and least champion. **0 mismatches.**

## E1: the uncapped sweep (`raw/E1_K24_rest.txt`)

Command: `k24close505 24 8 0 raw/E1_runlist.txt`, OMP_NUM_THREADS = 4.

| | this build's slice | 493's slice | whole tree |
|---|---|---|---|
| weight-8 roots | 2,437 | 1,818 | 4,255 |
| weight-23 integers | 36,595,795,196 | 25,338,693,129 | **61,934,488,325** |
| weight-24 integers | 109,787,071,990 | 76,015,797,634 | **185,802,869,624** |
| weight-24 nodes (weight-25 children) | 329,361,564,533 | 228,047,035,679 | 557,408,600,212 |
| share of weight 24 | 59.09% | 40.91% | 100% |
| deepest T at weight 24 | 252 | 275 | **275** |
| integers at T ≥ 250 | 2 | 40 | 42 |
| mean T at weight 24 | 100.31 | 97.90 | 99.32 |
| exact leaf fallbacks | 3,252 | 2,311 | 5,563 |
| exact two-level fallbacks | 36,723 | 25,587 | 62,310 |
| wall | 1,846.6 s | 1,003.9 s (capped) | |

Every fallback went through the exact five-limb walk and came back with a definite T. The engine's depth cap (step 298) never fired; the log has no `ABORT`.

**The slice's own best.** The deepest integer in the 2,437 roots is

`0 3 9 17 31 35 38 47 61 78 79 91 94 127 137 139 152 154 159 183 197 211 219 231` at T = 252,

and the next ones are 243, 242, 242 and 241. The top three re-walk exactly in Python rationals.

**A thing worth staring at.** This slice is *richer* on average (mean T 100.3 against 97.9) and *poorer* at the very top (2 integers at ≥ 250 against 40). The long walks are not spread around. They live in one narrow neighbourhood, the stem that starts `0 2 4 5`, and that is exactly where 493 pointed the engine first. The bulk of the tree is a fat, well-fed middle with a thin tail. The records come from one lucky family that keeps landing its bits just before the walk would have died.

## E2: conservation and the certificate (`raw/E2_certificate.txt`)

**Gluing.** Rows for weights 1 to 7 come from the engine's serial pass above the split, so they are the same in both runs (checked) and are taken once. Rows from weight 8 up come from the roots, so they add. Deepest T takes the larger, with the engine's own tie rule (the least champion, comparing from the top bit down).

**Conservation (COMPUTER-ASSISTED, exact integers).**
- Total weight-23 integers = 25,338,693,129 + 36,595,795,196 = **61,934,488,325**, which is 464's count.
- Total weight-24 integers = 76,015,797,634 + 109,787,071,990 = **185,802,869,624**, which is 464's weight-23 node count. Every child 464 promised showed up, and nothing extra did.
- Every row w = 1…23 (ints, nodes, H, least champion) and every T-histogram w = 1…23 equals 464 exactly.
- The weight-24 histogram sums to the weight-24 count.
- The 2,437 `TASK` lines sum to this slice's rows.

**The top of the whole weight-24 histogram:**

| T | 255 | 256 | 257 | 259 | 260 | 262 | 267 | **275** |
|---|---|---|---|---|---|---|---|---|
| integers | 3 | 3 | 1 | 1 | 4 | 1 | 1 | **1** |

All eight integers at T ≥ 258 sit in 493's slice, and only one integer is at T ≥ 268. That one is the champion, re-walked in exact Python rationals to T = 275. Each of its prefixes outlives its next bit, so it really is a member of the tree and not just an integer with the right count of ones. The full histogram, T = 29 to 275, is the `hist w 24` line in the certificate. Its peak is at T = 96, with 4,291,774,953 integers.

> **Theorem (PROVED + COMPUTER-ASSISTED).** Among all odd integers with exactly 24 binary ones, run through the half-open half-tube with the bottom pinned at 0, the largest death step is
>
> **H_max(24) = 275**,
>
> reached by exactly one integer, `0 2 4 5 24 37 61 70 75 90 93 106 115 121 126 159 164 179 201 211 213 216 218 222`. The runner-up is 267, an 8-step gap. The tree has exactly 185,802,869,624 members at weight 24 and 557,408,600,212 weight-25 children, so R(24) = 557,408,600,212/(4 · 3²³) ≈ 1.4802150489.

Why "PROVED +". The reduction is a proof: a member of the weight-24 tree is exactly an integer whose every prefix outlives its next bit, every such integer descends from exactly one weight-8 root, and the 4,255 roots are split exactly between the two runs. The rest is an exact finite computation, with every fast path backed by an exact fallback and every count tied to an independent count.

**The ratio.** R(K) = nodes(K)/(4 · 3^(K−1)) for K = 19…24: 1.4802260910, 1.4802099004, 1.4802209538, 1.4802198148, 1.4802150719, **1.4802150489**. The last step moved it by 2.3·10⁻⁸. Whatever this constant is, it has stopped wandering.

## Verification

`python3 -I -B scripts/verify505.py` gives **18/18 PASS** (`raw/verify.txt`). It recompiles the engine in a temp dir and checks:
- a byte-for-byte K = 18 rerun (wall time aside), a byte-for-byte P0 rerun, and the run list;
- the partition and the regression;
- that the sweep finished every listed root (2,437 of 2,437, deadline 0, no `ABORT`, no `SKIPPED`), with one `TASK` line per root and the 1,818 `NOTRUN` roots equal to 493's completed set;
- that the fallback counts are reported;
- a byte-for-byte E2 rerun, the 1…23 row and histogram identity with 464, and both totals;
- the champion's exact re-walk and prefix legality, and that the histogram holds no unexplained integer at T ≥ 268;
- the independent Python tree at K = 12 on 10 roots (0 mismatches).

Lethal controls:
- dropping one root from this slice breaks weight-24 conservation;
- moving the champion's last bit by one changes its T;
- a doctored copy of 493's list, with one completed root swapped for a duplicate of a skipped one, fails the partition test.

`harness294/blindspot_harness.py --selftest` passes (`raw/harness.txt`). The name scan is in `raw/namescan.txt`.

## Claim ledger

| claim | tag |
|---|---|
| 1,818 + 2,437 = 4,255 weight-8 roots, disjoint, 0 missing, 0 duplicates | COMPUTER-ASSISTED (exact) |
| modified engine reproduces 464 and 387 for w ≤ 18, histograms included | COMPUTER-ASSISTED |
| independent Fraction tree at K = 12 equals the engine on 10 roots | COMPUTER-ASSISTED |
| all 2,437 remaining roots run to K = 24, no deadline; slice maximum 252 | COMPUTER-ASSISTED |
| glued tree: 61,934,488,325 weight-23 and 185,802,869,624 weight-24 integers; rows 1…23 equal 464 | COMPUTER-ASSISTED (exact) |
| **H_max(24) = 275, unique; runner-up 267** | **PROVED + COMPUTER-ASSISTED** |
| nodes(24) = 557,408,600,212; R(24) ≈ 1.4802150489 | COMPUTER-ASSISTED (exact rational) |
| the long walks all come from one narrow stem (`0 2 4 5 …`) | HEURISTIC (seen at w = 23 and w = 24) |

## Next doors

1. **Weight 25 is about 3× weight 24** (557 billion integers). At this build's rate that is about 2.6 hours on 4 cores, done the same way: stem first, then the rest. The per-root `TASK` lines make it resumable for free.
2. **Use the stem.** At w = 24, 40 of the 42 integers at T ≥ 250 came from the slice that ran the `0 2 4 5` stem first. A sound bound that carries each node's exact k (493's next-door idea) would get its first real test here: can it prove that the 2,437 roots of this build cannot reach 268 without walking them?
