# Build 344: Weight 28 is exhausted, the two-shell trick is exact but not faster, and the 3.33-vs-3.55 gap is mostly the barrier's 3/(2K) correction

Folder: `twoshell344/`. Synced from `fastcone328/` (engine, Python companion, raw tables), `tightcone316/build316.md` (saddle Ψ), `collatzcone329/` (3x+1 cone, saddle 28.3311), `harness294/MASTER_BRIEF_278_329.md`.

## The short version

**1. All of ℕ, weight ≤ 28 (COMPUTER-ASSISTED).** The pure cone E_(2³²) to weight 28 has **984,658,232,562 nodes** (688,944,462,267 at weight exactly 28). **Emax(28) = 105**, so K/Emax = 0.2667. The growth ratio is **3.3298**. Every per-weight count at w ≤ 27 equals Build 328's run exactly. The deepest word was rebuilt in exact Python integers: all 105 prefixes check, the slack at the end is 0.293 bits, and no child stays inside the cone.

> **Sparse drop, upgraded.** Every y₀ ≥ 10 with S₂(y₀) ≤ 28, of any size, drops strictly below itself within **106** B₃,₂ returns. (Up from weight 27 within 101.)

**2. The two-shell fast-forward is PROVED exact, but it didn't buy speed (MEASURED).**
- It is node-for-node identical to Build 328 at K = 17, 20, 23 and inside the K = 28 run (w ≤ 27). It also matches with the fast-forward off, with a forced-fallback build that replays 1.6 million shells through big integers, and on the ghost control.
- Throughput is 124.5 M nodes/s on 3 cores at K = 28. Per core that's Build 328's speed. Single-thread at K = 22 it's 40.7 M/s against 328's 43.6 M/s, so about 7% *slower*.
- The premise broke. Weight-(K−1) nodes never paid much for big integers: one 2–5-limb operation per node. The cost is the per-node bookkeeping and the four-letter branch, and moving that onto 128-bit words doesn't remove it.
- There were zero shell fallbacks in 9.4·10¹⁰ shell entries. So 128 bits is plenty, but "plenty" wasn't the bottleneck.

**3. The saddle-gap puzzle is solved, mostly in favour of geometry (MEASURED, with a HEURISTIC mechanism).**
- Your two-second experiment works. The exact-boundary coin model, which keeps 3^U ≥ 2^Kb exactly and replaces only the carries by coins, sits **right where the real tree sits**: R_coin(27) = 3.347 and R_coin(28) = 3.353, against the tree's 3.3265 and 3.3298.
- Run out to K = 150, R_coin climbs to 3.5163. Its gap to the saddle follows **gap ≈ (1/x*)·(3/2)/K** with no free constant. K·gap·x* = 1.47–1.52 for B₃,₂ (with a ±0.1 wobble) and 1.484 for 3x+1 at K = 100, both heading to 3/2.
- A free fit R = A(1 − c/K) + d/K² recovers the saddle itself: **A = 3.5542** (saddle 3.5524) for B₃,₂, and **28.3296** (saddle 28.3311) for 3x+1.
- The K^(−2/3) law you floated fits worse and overshoots the limit (A = 3.586 and 28.65).
- So the "slow" climb is just 3/(2K), and at K = 27 that alone is a gap of 0.197 out of the 0.226 observed. The carries account for the rest, about 0.03.

**4. What the carries do (MEASURED).** They shrink the tree to about **3%** of the coin model's count, and that shrink factor is almost frozen. tree/coin is 0.0313, 0.0300, 0.0297, 0.0295, **0.0293** at K = 20, 24, 26, 27, 28, and it's sliding about 0.7% per level and slowing. A frozen factor wouldn't change the growth rate at all. A slow slide shaves the ratio by that same 0.7%. That's the whole carry signature at this size: a big constant, a tiny drift.

---

## P0. Premise checks

### P0.1 The two-shell lemma (PROVED)

Take a node at weight K − 1 with state z, 3-adic count U and consumed bits Kb, and suppose z is known mod 2^v.

1. **Which blocks are allowed.** The letter blocks are b_H = z mod 2, b_S = (1 − z)·3^(−U) mod 4 and b_L, b_L′ = (3 or 7 − z)·3^(−U) mod 8. They depend only on z mod 8 and the parity of U. A child stays at weight ≤ K exactly when popcount(b) ≤ 1, so b ∈ {0, 1, 2, 4}.
2. **One shift-and-add per child.** For such b, (z + 3^U·b) mod 2^v = z_lo + (3^U mod 2^v) << log₂b. That is a single shift-and-add on the low word. The letter then maps it to (3^a·t + e)/2^sh, which is exact mod 2^(v−sh), because multiplying by an odd number, adding a constant and dividing exactly by 2^sh all commute with reduction.
3. **Where each child goes.** The b = 0 child stays at K − 1, and recursion applies. The one-bit children are at weight K and run Build 328's orbit walk on the low word.
4. **Exact fallback.** Validity drops by sh per step. When it falls below 8 at a K−1 node, or below 3 inside a walk, the engine replays the recorded (letter, block) path from the shell's root, which is stored as a big integer, and rebuilds the exact state. It then hands the node back to the general engine. Nothing is counted twice: the replayed node is visited only by the general engine.

Because every child state is a function of z mod 2^v, the shell's (letter, U, Kb, weight) sequence is the true one whenever validity holds. When it doesn't, the replay is the true one. ∎

### P0.2 Regression and speed (COMPUTER-ASSISTED / MEASURED)

| check | result |
|---|---|
| K = 17, 20, 23: per-weight, per-depth, emin, deepest word vs `fastcone328` | identical |
| K = 20 vs 328's raw `P0_K20_fastcone.txt` | identical |
| K = 23 in 3 strided chunks, merged | identical |
| inside K = 28: every per-weight count at w ≤ 27 vs 328's `E1_K27.txt` | identical (295,713,770,295 at w ≤ 27) |
| Python big-integer `BRUTE 17` (Build 328's independent tree) | identical, 2,038,519 nodes |
| fast-forward off (`noff = 1`), K = 20 | identical |
| **forced fallback** (`-DSHELLV=12`: shells start with 12 valid bits), K = 20 | identical, with 1,617,329 shell replays and 2,484,223 walk replays |

| engine | single thread, K = 22 | 3 threads, K = 23 | 4 threads, K = 23 |
|---|---|---|---|
| Build 316 | — | — | 37 M/s (316's figure) |
| Build 328 `fastcone328` | 43.6 M/s | 119.5 M/s | 165.0 M/s |
| Build 344 `twoshell344` | 40.7 M/s | 117–125 M/s | 158.8 M/s |
| K = 28 production (3 threads) | — | **124.5 M/s** over 7,908 s | — |

I also tried a profile-guided build: no gain. The profile puts about 50% in the shell (bookkeeping included) and 37% in the general recursion. So there is no hidden big-integer hot spot left to remove.

---

## E1. Weight 28

### E1.1 The run

- Ten strided shards of the depth-14 frontier (1,071,635 nodes), 3 threads each, resumable. The run survived two worker restarts.
- One shard ran single-threaded on a single heavy subtree for 20+ minutes. So from shard 2 on, every frontier node of weight ≤ 13 was expanded to depth 24 first, giving about 8 million extra work items per shard. The counts don't change: this is the same COLLECT logic as the first frontier, re-verified at K = 23.
- Counters: 0 capped nodes, 0 shell fallbacks, 0 128-bit walk fallbacks, and 11,973 exact big-integer walks (from 328's 64-bit path). Max limbs: 6.

| K | nodes with w = K | nodes ≤ K | ratio | Emax(K) | K/Emax |
|---|---|---|---|---|---|
| 25 | 18,690,279,917 | 26,746,599,660 | 3.3200 | 94 | 0.2660 |
| 26 | 62,148,505,714 | 88,895,105,374 | 3.3236 | 95 | 0.2737 |
| 27 | 206,818,664,921 | 295,713,770,295 | 3.3265 | 100 | 0.2700 |
| **28** | **688,944,462,267** | **984,658,232,562** | **3.3298** | **105** | **0.2667** |

The ratio's increment went back up to +0.0033 (from +0.0029). share(w = 28) = 0.6997, the same stationary profile as before.

### E1.2 The deepest weight-28 word (exact re-verification, `raw/E1_deep_verify.txt`)

`LllLLSLlLSLLllLLlLlSlllLLLlSLLLLLlLlLllSLLLlSLHlLlHllSLLLlLlSLlLSLSLllSLHlLlSlLHlLLLSLllSlHLLlLlSlHSSllLS` (depth 105)

- r_W has 257 bits and weight exactly 28, with 285 consumed bits and U = 180.
- At all 105 prefixes, the letter is the true B₃,₂ letter, y_t·2^(K_t) = 3^(U_t)·r_W + C_t, 3^(U_t) ≥ 2^(K_t), and R^t(r_W) ≥ r_W.
- The final slack is 0.293 bits, and y₁₀₅/r_W = 1.225.
- Children inside the cone at weight ≤ 28: **0**. So depth 105 is the end, and the drop comes at return 106 or earlier.
- r_W ≥ 2³², so it's a genuine member of the 2³² cone. K = 285 is far inside 316's 75,234-bit window, where that cone equals the pure cone.

### E1.3 The theorem (COMPUTER-ASSISTED)

**Every y₀ ≥ 10 in ℕ with S₂(y₀) ≤ 28 drops strictly below y₀ within max(27, Emax(28) + 1) = 106 returns of B₃,₂.** The proof chain is 316/328's, unchanged:
1. A non-dropping y₀ ≥ 2³² gives a cone node of weight ≤ S₂(y₀) at every depth up to the drop.
2. That node's depth is ≤ Emax.
3. Below 2³², Build 281's scan applies.

---

## E2. Separating cone geometry from carries

### E2.1 The exact-boundary coin model (`scripts/conedp344.c`)

The state is (Kb, U, w). The cone test Kb ≤ FL[U] = ⌊U·log₂3⌋ is exact: it is the bitlength of 3^U from an integer table, the same test the tree engine uses. The only change from the real tree is that an s-bit block adds k one-bits with probability C(s, k)/2^s, instead of the deterministic carry-fixed value.
- **B₃,₂:** H (1 bit, U+0), S (2 bits, U+1), L and L′ (3 bits, U+2 each).
- **3x+1:** D (1 bit, U+0) and U (1 bit, U+1).

Its first moment is exactly 316's Ψ and 329's saddle function, so its growth must tend to 1/x*.

**Convergence checks.**
- B₃,₂: depth caps 5,000 and 7,000 bits give identical ratios to 12 digits for K ≤ 150, with mass at the cap below 10⁻²⁵³.
- 3x+1: W = 100 with a 40,000-step cap and per-weight pruning at 10⁻⁴⁰. W = 30 at 8,000 / 10⁻³⁰ and 12,000 / 10⁻⁴⁰ agree to 12 digits.
- A first version pruned against the whole layer's maximum, which silently dropped low-weight mass. It was caught and fixed to per-weight pruning before any of the numbers here.
- Runtime: 6.5 s (B₃,₂, K = 150) and 24 s (3x+1, K = 100).

### E2.2 Tree against coin (`raw/E2_tree_vs_coin.txt`)

| K | tree R | coin R | tree/coin N(≤K) | K·(A−R)/A, tree | K·(A−R)/A, coin |
|---|---|---|---|---|---|
| 15 | 3.1074 | 3.2148 | 0.0358 | 1.88 | 1.43 |
| 20 | 3.2484 | 3.3162 | 0.0313 | 1.71 | 1.33 |
| 23 | 3.3052 | 3.3314 | 0.0302 | 1.60 | 1.43 |
| 25 | 3.3200 | 3.3379 | 0.0298 | 1.64 | 1.51 |
| 27 | 3.3265 | 3.3473 | 0.0295 | 1.72 | 1.56 |
| **28** | **3.3298** | 3.3533 | **0.0293** | 1.75 | 1.57 |

(A = 1/x* = 3.5524196.)

**B₃,₂ coin model out to K = 150:**

| K | 30 | 50 | 75 | 100 | 125 | 150 |
|---|---|---|---|---|---|---|
| R_coin | 3.3679 | 3.4430 | 3.4826 | 3.4986 | 3.5136 | 3.5163 |
| K·(A − R)/A | 1.56 | 1.54 | 1.48 | 1.52 | 1.37 | 1.52 |

**3x+1 coin model** (A = 28.3311500): R = 24.44 (K = 10), 26.96 (30), 27.50 (50), 27.81 (80), **27.91 (100)**. K·(A − R)/A = 1.43, 1.455, 1.474, 1.485, **1.484**. It climbs smoothly to 3/2. The real 3x+1 tree at K ≤ 11 lags the coin model (22.68 against 24.77 at K = 11), and its tree/coin factor is still falling about 8% per level. It's deep in its transient at that size.

### E2.3 Fits (`raw/E2_fits.txt`)

| model | B₃,₂, K = 60..150 | 3x+1, K = 40..100 |
|---|---|---|
| A − B/K + C/K² | **A = 3.5542**, B/A = 1.47 | **A = 28.3296**, B/A = 1.49 |
| A − B·K^(−2/3) | A = 3.5860 (overshoots) | A = 28.647 (overshoots), 10× worse fit |
| A − B·log K/K | A = 3.5731 | A = 28.529 |

The 1/K law with coefficient 3/2 wins on both machines. It's cleanest on 3x+1, where there's no wobble. On B₃,₂ the residual is a quasi-periodic wobble (K·gap/A drifts 1.34 to 1.53 and back over about 60 levels). That wobble is the staircase FL[U] = ⌊U·log₂3⌋: the barrier is a stair with an irrational slope, so some weight levels land the boundary closer to a step than others. The same wobble is visible in the tree, and it explains the "+0.006, +0.004, +0.003" slowdown that started this puzzle. At K = 28 the increment goes back up.

### E2.4 Why 3/(2K) (HEURISTIC mechanism, built from scratch)

Count cone nodes with the weight tilt x and the slope tilt θ, exactly as 316 did. At the saddle (x*, θ*), the tilted slope walk has **zero drift**, because that's what minimising over θ means: the derivative in θ vanishes, and that derivative is the tilted mean slope. Now:
1. A zero-drift walk that must stay above a barrier survives m steps with probability about m^(−1/2). It is a fair game, and the chance of never having gone below the start shrinks like one over the square root of time.
2. Summing those survival chances against the weight generating function gives a generating function with a **square-root edge** at x*. It behaves like a − b·√(x* − x).
3. A square-root edge forces coefficients of size x*^(−K)·K^(−3/2).
4. So N(≤K) ≈ C·x*^(−K)·K^(−3/2), and N(≤K)/N(≤K−1) = (1/x*)·(1 − 1/K)^(3/2) ≈ (1/x*)·(1 − 3/(2K)).

That predicts K·(A − R)/A → 3/2. The coin model hits 1.48–1.52 at large K, and the fits recover A to 4 digits. The K^(1/3) correction you proposed would come from a *curved* boundary seen by a walk that hugs it. Here the boundary is straight on average (slope log₂3 per U), so only the square-root edge survives. Its curvature is the bounded staircase wobble, not a growing term.

### E2.5 What's left for the carries

At K = 28:
- barrier law alone: A(1 − 3/56) = **3.3621**;
- coin model, staircase included: **3.3533**;
- real tree: **3.3298**.

So of the 0.2226 gap, 0.190 is the 3/(2K) barrier term, 0.009 is the staircase wobble, and **0.0235 is carries**. The carry part shows up as the tree/coin factor sliding 0.7% per level. If that slide keeps slowing, as it has from 20 to 28, the tree's growth tends to the same 3.5524. That last step is HEURISTIC, but it's no longer a puzzle.

A forward guess (HEURISTIC): R_tree(29) ≈ R_coin(29)·(1 − 0.007) ≈ 3.3603 × 0.993 ≈ **3.337**. Weight 29 is about 3.3·10¹² nodes, about 7.3 hours on these 3 cores with this engine. Not run.

---

## Controls

| control | expected | result |
|---|---|---|
| fast-forward off (`noff`) | identical tree | identical at K = 20 |
| Python `BRUTE 17` | identical per-weight counts | identical (2,038,519 nodes) |
| Build 328 engine | identical | identical at K = 17, 20, 23; w ≤ 27 inside K = 28 |
| **forced fallback** (`-DSHELLV=12`) | replay path exact | 1.6 M shell replays and 2.5 M walk replays, counts identical |
| **positive ghost** (`-DGHOST`, K = 6, depth cap 120) | weight 3 hits the cap on l¹²⁰ | deepest word l¹²⁰, 35,159 capped nodes, W/M lines identical to 328's `CTRL_ghost_K6.txt`; the shell took 28,742 walk replays on the long ghost walks, all exact |
| 128-bit underflow audit at K = 28 | none expected | 0 shell fallbacks, 0 128-bit walk fallbacks |
| B₅ / 5x+1 contrast | supercritical, no finite tree | structural (316/329: B₅,₃ saddle x* = 0, tree hits the cap at weight 2) |
| `blindspot_harness.py --selftest` | pass | **SELFTEST PASSED** |

---

## Status ledger and Audit 269

| finding | status | class | breaks the wall? |
|---|---|---|---|
| Two-shell lemma (128-bit shell + exact replay) | PROVED | A | No |
| Node-for-node identity (K = 17, 20, 23; w ≤ 27 at K = 28; Python 17; noff; forced fallback; ghost) | COMPUTER-ASSISTED | D | No |
| Two-shell gives no speedup (124.5 M/s on 3 cores; −7% single thread) | MEASURED | C | No |
| E_(2³²) to weight 28: 984,658,232,562 nodes, Emax(28) = 105 | COMPUTER-ASSISTED | D | No |
| All-ℕ drop: S₂(y₀) ≤ 28 ⇒ drop within 106 returns | COMPUTER-ASSISTED | D | No |
| Exact-boundary coin model reproduces the tree's 3.33 at K = 27–28 | MEASURED | C | No |
| Gap law R = (1/x*)(1 − 3/(2K)) + staircase wobble; fits recover 3.5542 / 28.3296 | MEASURED (law), HEURISTIC (mechanism) | C | No |
| K^(−2/3) law | rejected (worse fit, overshoots the limit) | C | — |
| Carry factor tree/coin ≈ 0.029, sliding 0.7% per level and slowing | MEASURED | C | No |

### Standing benchmarks

| benchmark | before | after 344 |
|---|---|---|
| B₃,₂ all-ℕ sparse-seed drop | S₂ ≤ 27 ⇒ 101 returns (328) | **S₂ ≤ 28 ⇒ 106 returns** |
| Excursion cone E_(2³²) | weight 27, 2.96·10¹¹ nodes | **weight 28, 9.85·10¹¹ nodes** |
| Cone growth at the edge | 3.3265 (K = 27), "slow" approach to 3.5524 | 3.3298 (K = 28); gap explained as 3/(2K) + wobble + 0.7%/level carry drift |
| Cone engine | 165 M/s on 4 cores | unchanged per core (124.5 M/s on 3) |
| Rung 3a, #406 floors, relay partition function | unchanged | unchanged |
| **Wall break** | No | **No** |

## What this means

The good news is that the tree is now understood well enough to be predicted. Its growth curve is a coin walk above a straight barrier with a square-root edge, a staircase wobble, and a small, slowly settling carry factor. The sobering news is the same as before. Each weight level costs 3.33× now and tends to 3.55×, so exhaustion buys one level per ~3.4× compute, forever. That's an honest floor (weight 28 within 106), not a road to all of ℕ.

## Files

- `scripts/twoshell344.c`: engine (two-shell, replay fallback, resumable shards, heavy-subtree split; `-DGHOST`, `-DSHELLV`)
- `scripts/merge344.py`: shard merger
- `scripts/conedp344.c`: exact-boundary coin DP (B32, C3)
- `scripts/fit344.py`: growth-law fits
- `raw/K28_chunk_*.txt`, `raw/E1_K28_merged.txt`, `raw/E1_deep_verify.txt`
- `raw/P0_*.txt`: regressions, audit, noff, ghost, brute
- `raw/E2_coin_*.txt`, `raw/E2_tree_vs_coin.txt`, `raw/E2_fits.txt`
