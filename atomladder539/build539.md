# Build 539: the exact atom ladder isn't sparse, a finer grid gets B₅ to within 0.009 of its target, B₃,₂ finally settles, and twenty more decade-18 slices come back clean

Folder: `atomladder539/`. Contents: `scripts/`, `raw/` and this file.

**Read-only deps used:**

- `exactgrid499/`: 499's operator rules, its stored N = 16/24/32 runs, `e2sum_499.py` (copied as `e2sum_539.py`) and `tstar471_copy.py` (copied unchanged);
- `d18sieve471/`: `birthsieve471.c`, compiled unchanged to `/tmp/w539/bs471`, plus its decade-17 mirror list;
- `pairtrans470/`, `pairchain432/`: the two target constants;
- `mirrorbreak386/`: the decade-champion sweep files;
- `reposync411/`, `harness294/`.

Nothing outside `atomladder539/` was written. Python ran as `python3 -I -B` with bytecode writing off. Engines were compiled to `/tmp`.

| file | what it does |
|---|---|
| `scripts/atomop539.c` | 499's deterministic pair operator, rebuilt in C. Piece lengths sit on an exact atom ladder (every distinct post-cut length is its own atom, the top MAXA kept). Phases sit on a grid of N. `GRIDL=M` switches the lengths back to a 1/M grid, which is 499's discretisation. |
| `scripts/e2_539.sh` | The twenty decade-18 slices, with a 17-minute budget stop (not needed: all twenty finished in 870 s). |
| `scripts/e2sum_539.py` | Resolves every candidate and overflow cell exactly, and measures the deep-cell gap shares. Copied from 499 with two label edits and one extra row (T_cell ≥ 124). |
| `scripts/tstar471_copy.py` | 471's integer-bracket T\* and T_cell routines, unchanged. |
| `scripts/verify539.py` | 21 checks. Writes `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`. |

---

## The short version

1. **Your atom-ladder idea, tested straight: the ladder isn't sparse.** The hope was that the piece lengths only ever take a few dozen exact values, so we could keep them exactly and grid only the phase. They don't. At N = 256 with the top 128 atoms kept, the number of distinct lengths goes 285 → 2,913 → 17,490 in steps 2, 3 and 4. By step 4 the 128 kept atoms have to absorb **87%** of the weight from atoms that got thrown away (MEASURED). Live at N = 32, five steps in, it's already well past half. So every cut multiplies the length menu by 3–6×, and "keep the top 128" stops meaning "exact" almost immediately. The idea breaks, and it breaks for a clean reason: the cut points k + a/p land on a fresh offset every time, and those offsets don't recombine.

2. **So I went the other way: same grid as 499, much finer, in C.** In grid mode at N = 16 the engine lands on 7,765 states against 499's 8,312, and its factor differs from 499's by 0.006 (0.89625 vs 0.90242). Both gaps come from one deliberate change: I aggregate the swallowed-piece fallback closure, merging coin-space neighbours, instead of 499's per-pair lookup (MEASURED). Pruning plays no part; with pruning off the count is the same 7,765. Then:

   | machine | N | states | family factor | spread | target |
   |---|---|---|---|---|---|
   | B₅ (499) | 16 / 24 / 32 | 8k–80k | 0.9035 / 0.9205 / 0.9172 | 10⁻⁴ | 0.9422 |
   | B₅ | 32 | 71,121 | **0.91936** | 4.2·10⁻⁴ | 0.9422 |
   | B₅ | 64 | 803,343 | **0.93319** | 1.7·10⁻¹¹ | 0.9422 |
   | B₃,₂ | 32 | about 250,000 | **0.89201** | 1.1·10⁻⁴ | 0.9167 |

   The B₅ gap to the coin-chain target falls from 0.0228 at N = 32 to **0.0090** at N = 64 (MEASURED). A first-order extrapolation in 1/N lands at 2·0.93319 − 0.91936 = **0.9470**, a hair above both targets (0.9422 coin, 0.9448 carry) (HEURISTIC). The B₃,₂ factor is settled for the first time: 499 couldn't converge it at N = 16. N = 128 is out of reach on this box. B₅ passed 4.5 million states by step 6 and B₃,₂ passed 3.2 million by step 3, so both were stopped (`raw/*_killed.txt`).

3. **Twenty fresh decade-18 slices, all clean.** That's ten starts (187, 274, …, 970, disjoint from 471's and 499's) times both tubes, each 10¹⁵ wide, at THR = 124 and EMPTYCUT = 1. All twenty finished in 870 s at about 43 s each (COMPUTER-ASSISTED). Every candidate and overflow cell was resolved exactly. The best new cell is m = 709,531,661,793,264,789 (lower tube), with **T_cell = 131 and T\* = 129**. That doesn't move the decade-18 bounds, **T_cell ≥ 137 and T\* ≥ 134**. Decade 18 now has 14 + 19 + 20 = **53 resolved slices**.

4. **The gap law has a depth trend.** T\* ≤ T_cell − 2 holds on every new cell (PROVED law, checked live). The share of cells sitting right at gap 2 *rises* with depth: 0.143 → 0.280 in decade 17 (T_cell ≥ 118 → ≥ 126), and 0.238 → 0.400 in the new decade-18 cells (≥ 122 → ≥ 124). The pooled deep share is still 0.149, well under the 0.386 all-cells baseline (MEASURED; the top bins hold only 25 and 10 cells).

## E1 in a bit more detail

**What the operator does.** The state is a neighbour pair (yA, lA, S, c, lB). One step enumerates every digit with weight 1/q. It stretches by λ = p/q, moves A's phase, and either stretches an exact space or flips a coin space. It measures the carry and variance increments, then cuts both pieces at the gaps (k + a/p, k + (a + 1)/p). From each step it emits B's sister pairs and the bridge pair (A's last child, the space, B's first child). Power iteration renormalises every step. The family factor is 1 + KC/KV, averaged over the last 20 steps.

**Why the ladder explodes.** A piece of length ℓ, stretched to λℓ and cut at the next multiple of 1/p past a phase y, leaves a remainder λℓ − (k + a/p − λy). Both ℓ and y carry their own history, so the remainders are sums of terms from every earlier cut. Nothing makes those sums collide. The number of distinct values grows like a product of the branchings, about ×3–6 a step on B₅. So there is no small exact ladder to keep, and keeping a top-128 slice just reintroduces a grid with uncontrolled snapping.

**Why the grid factor creeps up.** On a 1/N grid every length is rounded. Rounding systematically shaves the thin bridge pieces, which carry the most carry per unit length. Doubling N halves the shave, and the factor climbs: 0.919 → 0.933 on B₅. Read loosely, the "missing" 0.009 is grid friction, and it falls like 1/N.

## E2 in a bit more detail

| slice | lower: best T_cell / T\* | mirror: best T_cell / T\* |
|---|---|---|
| 187 | 124 / 120 | 124 / 119 |
| 274 | 122 / 117 | 123 / 117 |
| 361 | 120 / 116 | 118 / 115 |
| 448 | 125 / 123 | 128 / 126 |
| 535 | 121 / 115 | 118 / 115 |
| 622 | 122 / 117 | 121 / 116 |
| 709 | **131 / 129** | 122 / 119 |
| 796 | 124 / 117 | 125 / 123 |
| 883 | 127 / 119 | 123 / 118 |
| 970 | 122 / 119 | 121 / 119 |

Engine Tmax per slice runs 114–119, overflow 2–12 cells per slice. All overflow cells were resolved exactly by the integer-bracket routines (`raw/E2_summary.txt`).

## Checks (`scripts/verify539.py`, 21/21)

- The engine compiles into a temp dir.
- **P0, live.** Grid mode at N = 16 gives 7,765 states (499: 8,312) and a factor within 0.01 of 499's.
- **E1, stored runs.**
  - All three grid runs settled (spread < 10⁻³).
  - The two B₅ factors are as stated.
  - The B₅ gap more than halves from N = 32 to N = 64, and beats every 499 grid.
  - The extrapolation lands in 0.94–0.95.
  - B₃,₂ settles at 0.89201.
  - The state count grows more than 10× from N = 32 to N = 64.
  - The atom-mode explosion is in the raw file.
- **E1, live.** Atom mode at N = 32 moves more than half the weight by step 5.
- **Lethal.** The wrong gap position (a = 0) moves the N = 16 factor by more than 0.02. (a = 1 only moves it by 0.001, which is itself worth knowing: the factor barely cares which inner gap is cut.)
- **E2.**
  - All 20 slices complete.
  - Their starts are disjoint from 471 and 499.
  - Every cell lies inside its slice.
  - The best T_cell and T\* are recomputed live.
  - T\* ≤ T_cell − 2 holds on every new cell.
  - The bounds stand at 137 / 134.
  - The pooled deep share stays below 0.386.
- Harness self-test, name scan, and no `.pyc`.

## Claims

| claim | tag |
|---|---|
| The exact length ladder is not sparse: 17,490 atoms by step 4 at N = 256; top-128 absorbs 87% | MEASURED |
| Grid mode at N = 16: 7,765 states (499: 8,312) and a factor within 0.0062 of 499's, the difference coming from the aggregated closure | MEASURED |
| B₅ factor 0.91936 (N = 32), 0.93319 (N = 64); gap to 0.9422 is 0.0090 | MEASURED (converged to 10⁻⁴ or better) |
| B₅ extrapolated in 1/N: 0.9470 | HEURISTIC |
| B₃,₂ factor 0.89201 at N = 32 | MEASURED |
| A zero-noise operator hitting 0.9422 / 0.9448 (B₅) and 0.9167 / 0.9071 (B₃,₂) | OPEN (N ≥ 128 needs about 50M states) |
| 20 decade-18 slices resolved; best T_cell 131, T\* 129; bounds stay T_cell ≥ 137, T\* ≥ 134 | COMPUTER-ASSISTED |
| T\* ≤ T_cell − 2 on every new cell | PROVED (law) / COMPUTER-ASSISTED (check) |
| Gap-2 share rises with depth; pooled deep share 0.149 vs 0.386 baseline | MEASURED (small top bins) |

## Where it could go next

The grid friction is a 1/N effect, so N = 128 would roughly halve the remaining 0.009. That's about 50 million states, which wants a sparse state store rather than open-addressing tables. The depth trend in the gap law is the more interesting loose end. If the deepest cells really do drift toward gap 2, then T\* and T_cell come together at the record, and the record cell would be found by the cheaper T_cell sieve.
