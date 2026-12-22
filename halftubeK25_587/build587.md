# Build 587: the weight-25 half tube is now 36.2% dug, and the incumbent 279 still stands

**Short version.** 536 had dug 9.09% of the weight-25 tree (the stem, plus the champions' own root) and found nothing above the incumbent **279**. I took 505's exact engine, byte for byte, and pointed it at the 3,832 weight-8 roots nobody had touched. In a 40-minute slice it finished **1,187 of them**, a further **150,929,276,325** weight-25 integers.

**Nothing in that slice gets above 264.**

| | roots (weight 8) | weight-25 integers walked | best H in slice |
|---|---|---|---|
| 536 (stem + champions' root) | 423 | 50,661,246,071 | 279 |
| **587, slice 2** | **1,187** | **150,929,276,325** | **264** |
| together | 1,610 of 4,255 | **201,590,522,396 of 557,408,600,212** | **279** |
| still to dig | 2,645 | 355,818,077,816 | OPEN |

The share is **36.1657%** of the weight-25 tree, exactly. The total 557,408,600,212 is 505's exact count of weight-25 children of the complete weight-24 tree. Over that 36.17%, the exact maximum is **279**, and every integer has been walked (COMPUTER-ASSISTED).

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `halftubeK25_587/`. Read-only deps: `halfk24close_505/` (the engine, the 4,255-root list, the exact weight-25 total), `halfk25stem_536/` (the 423 finished roots, the incumbent), `reposync411/`, `harness294/`. C ran only in `/tmp/b587_w` and `/tmp/b587_v`. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/k25rest587.c` | 505's engine under a one-line marker. |
| `scripts/verify587.py` | Fresh-code verifier. |
| `raw/R0_runlist_rest.txt` | The 3,832 roots 536 hadn't finished, in the engine's run-list format. |
| `raw/E1_K25_slice2.txt`, `.err` | The slice: one TASK line per finished root, the weight rows, the histogram, and SKIPPED lines for the roots it didn't reach. |
| `raw/R1_runlist_next.txt` | **The checkpoint**: the 2,645 roots still to dig. Rerun the engine with this list to continue. |

## How the dig works (from scratch)

Every odd integer N with 25 one-bits is a leaf of a tree.
- Its parent is N with its top bit removed.
- A child of r is r + 2^a with a above r's top bit but below r's death step T(r).
- The death step is how long the half-tube walk survives. The state is the integer k and a window top x = B/D, starting at x = ½. Each step reads e = k mod 2:
  - If e = 1, the walk dies when 3x ≤ 1; otherwise x → (3x − 1)/2.
  - If e = 0, x → min(3x, 1)/2.
  - Either way, k → (3k + e)/2.

H_max(25) is the deepest T among the weight-25 leaves.

The engine cuts the tree at weight 8 into 4,255 roots and digs each one to weight 25 in exact five-limb arithmetic. It prints one TASK line per root with that root's leaf count and best T. So any subset of roots is an honest, exact slice, and the slices add up.

## What the slice says

The top roots in slice 2:
- **264** at root `0 2 4 5 24 37 61 73`. Witness: `… 74 84 96 108 112 116 122 127 130 157 161 176 219 225 228 229 235`.
- 261, three times: roots `0 2 4 5 24 39 42 67`, `0 2 4 5 24 37 65 66` and `0 2 4 5 24 37 64 68`.
- 260 at `0 2 4 5 24 37 64 66`.

The pattern 536 saw holds harder. Every root that gets within 20 of the record starts `0 2 4 5 24 …`, the same trunk as the champion. The record is a single lineage pushing itself, and the best of this slice's 1,187 roots still falls 15 steps short of it. (HEURISTIC: it's a strong hint that 279 is H_max(25), not a proof.)

## Why I trust it

- **The engine is 505's**, byte for byte. 505 closed weight 24 completely with it.
- **The run list is exact**: all 4,255 roots minus the 423 that 536 finished, and the verifier rebuilds that set from 505's and 536's own files.
- **The bookkeeping closes.** 1,187 finished plus 2,645 not reached makes 3,832. The 423 NOTRUN roots are exactly 536's. The TASK lines sum to the weight-25 row exactly. The row's best equals the best TASK.
- **Fresh exact walk.** The slice's 264 witness re-walks in exact Fractions to T = 264, it has weight 25, and every prefix outlives its next bit, so it is a genuine tree member. The incumbent re-walks to 279.
- **Live determinism.** The verifier recompiles the engine and reruns the three cheapest finished roots, then compares their TASK lines character for character.

## Tags

| claim | tag |
|---|---|
| The exact maximum of T over 36.1657% of the weight-25 tree (1,610 of 4,255 roots, 201.6 billion integers) is 279 | COMPUTER-ASSISTED |
| Slice 2 alone (1,187 roots): max 264 | COMPUTER-ASSISTED |
| H_max(25) ≥ 279 | PROVED (exact walk) |
| H_max(25) = 279 | OPEN (63.83% of the tree, 2,645 roots, checkpointed in `raw/R1_runlist_next.txt`) |
| Every near-record root shares the champion's trunk `0 2 4 5 24` | HEURISTIC |
| Any 6/7 claim | none made |
