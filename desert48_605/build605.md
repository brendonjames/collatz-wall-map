# Build 605: the desert tree to weight 47, and the relay partition function read straight off it

**Short version: the streaming bit-desert tree now runs to level 45, which is binary weight 47. The last level alone has 30,158,117,856 nodes. Every shard finished, the 256-bit overflow flag never fired, and all 2,037 shards reproduce Build 574 node for node on levels 14..44. The ceiling did not move: the best free run on the weight-47 level is 75, the same as weight 46. So:**

> **No positive start of binary weight ≤ 47 free-runs more than 75 steps, at any size, and τ*_d ≥ 48 for every d ≥ 76** (COMPUTER-ASSISTED, exact).

**The new part is the tally. While walking, the engine also counts, for every level r and every d, how many nodes free-run at least d steps (NF) and how many of those sit below 8^d (NS). That second count is exactly the coefficient of x^(r+2) in the relay partition function Z_d(x) = Σ x^(binary weight of y), summed over starts y < 8^d with free run ≥ d. So one walk gives the exact low-weight part of Z_d(ρ²) = Z_d(16/49) for every d up to 75. For d ≤ 15 that low-weight part is all of Z_d, and a completely separate relay-tree walk agrees with it to the last digit.**

No 6/7 claim. Verifier: **19 PASS, 0 FAIL** (`raw/verify.txt`), including three planted faults.

Folder: `desert48_605/`. Read-only deps: `desert45_574/` (its engine, shard file and τ table), `reposync411/`, `harness294/`. C ran only in `/tmp/b605_w` (deleted before the gate). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/desert605.c` | `desert574.c` with one addition: per-shard difference-array tallies NF[r][d], NS[r][d], summed over the shards a run finishes and written to a dump that also lists those shard ids. Runs with disjoint shard sets merge by addition. |
| `scripts/p605.py` | Merger: shards, tallies, the 574 overlap, τ*_d, the all-size bound, Z_d(16/49), and a separate relay-tree walk to depth 21. |
| `scripts/verify605.py` | Fresh-code verifier: rebuilds the tree to level 18 in Python *with* both tallies for every d, walks the relay tree its own way, planted faults. |
| `raw/shards_R45.txt` | One checkpoint line per shard (2,037). |
| `raw/top_R45.txt` | Levels 0..13 from the frontier generator. |
| `raw/dump_R45_1.txt`, `raw/dump_R45_2.txt` | The tallies from the two runs (1,118 + 919 shards). |
| `raw/B.txt`, `raw/B.json`, `raw/B3_Zfull.txt` | The analysis; the exact rationals Z_d(16/49) for d = 1..15. |

---

## B1. The run (COMPUTER-ASSISTED)

This box is slower than when 574 ran. 574's weight-46 tree took 31 minutes there, and the same compile would have needed about 140 minutes for weight 47 here. Compiling with `-O3 -march=native` (574 used `-O2`) bought back a factor 1.5. The first run hit its 50-minute wall with 1,118 shards done, about 55% of the work. A resume run finished the other 919 shards in 45 minutes, skipping every finished shard from the checkpoint. That's about 95 minutes in all, so this build ran long. The checkpoint design worked exactly as intended: two runs, disjoint shard sets, and tallies that add.

| level r | weight | nodes | M(r) | D_max |
|---|---|---|---|---|
| 41 | 43 | 3,590,311,972 | 69 | 69 |
| 42 | 44 | 6,112,224,417 | 70 | 70 |
| 43 | 45 | 10,405,886,213 | 72 | 72 |
| 44 | 46 | 17,714,947,984 | 75 | 75 |
| **45** | **47** | **30,158,117,856** | **75** | **75** |

The growth ratio has settled at 1.7024 per level, four levels running. The smallest weight-47 start reaching 75 is

T = 109426067283449033226402922825607575110043693456295883498177961495

(re-walked in big integers: weight 47, free run exactly 75).

**What weight 47 says.** The ceiling stalled. Weight 46 was the first weight to reach 75, and one more bit of weight bought nothing. So the next rung needs weight 48 or more: **τ*_76 ≥ 48**. The record ladder is lumpy. It climbed 69, 70, 72, 75 over four weights and then sat still, the same kind of lumpy record we keep seeing elsewhere (the shell ceiling in 603 sat at 26 four times and then jumped by 3). Weight 48 is the next rung to try. At 1.70× per level it's about 51 billion nodes, roughly 2.7 hours on this box with the current engine, and fully resumable.

## B2. The tallies (COMPUTER-ASSISTED)

For each visited node T at level r, with free run F and top bit position a + 2, the engine adds +1 to NF[r][1..F] and +1 to NS[r][lo..F], where lo = ⌊(a + 2)/3⌋ + 1 is the least d with T < 8^d. It does this with two difference-array bumps, so it costs almost nothing per node. Consistency checks on the merged tallies:

* NF[r][1] equals the level size for every r, since every node has y ≡ 3 mod 4.
* NF[r][d] > 0 exactly up to d = M(r).
* NS ≤ NF everywhere.
* The two dumps list 2,037 distinct shard ids, exactly the finished set.

The verifier rebuilds levels 0..18 in plain Python and recomputes NF and NS for all 128 values of d from scratch. They match.

## B3. The relay partition function from the desert (exact rationals)

Here's the bridge in plain terms. The relay tree's leaves at depth d are exactly the starts y < 8^d whose first d steps all stay in the 3-mod-4 lane, and a leaf's cost is the binary weight of y. The desert tree holds every start that can free-run that far, sorted by weight. So the leaves of cost S are the level-(S − 2) desert nodes with F ≥ d and T < 8^d, which is NS[S − 2][d]. Hence

  Z_d(x) = Σ_S NS[S − 2][d] · x^S,

exact for every S ≤ 47. A start below 8^d has weight at most 3d, so for d ≤ 15 there is nothing above weight 47 and the desert gives **all** of Z_d.

| d | lightest leaf weight | Z_d(16/49) (exact for d ≤ 15; weight ≤ 47 part beyond) | (1/d) log |
|---|---|---|---|
| 5 | 6 | 3.301103·10⁻³ | −1.1427 |
| 10 | 10 | 1.222106·10⁻⁴ | −0.9010 |
| 15 | 14 | 6.404100·10⁻⁶ | −0.7972 |
| 20 | 17 | ≥ 3.783876·10⁻⁷ | −0.7394 |
| 30 | 22 | ≥ 1.661502·10⁻⁹ | −0.6739 |
| 40 | 27 | ≥ 7.350622·10⁻¹² | −0.6409 |
| 50 | 33 | ≥ 2.777218·10⁻¹⁴ | −0.6243 |
| 55 | 36 | ≥ 1.247048·10⁻¹⁵ | −0.6240 |
| 60 | 39 | ≥ 3.869673·10⁻¹⁷ | −0.6299 |
| 75 | 46 | ≥ 8.651177·10⁻²³ | −0.6774 |

The full rationals for d ≤ 15 are in `raw/B3_Zfull.txt`.

Two things fall out:

1. **The lightest leaf of Z_d is τ*_d, for every d = 1..75.** That's MEASURED, not assumed. τ*_d is the least weight that free-runs d steps at *any* size. The lightest leaf only looks below 8^d. They agree every time: the cheapest way to free-run d steps never needs a start bigger than 8^d.
2. **Almost all the ρ²-mass sits at low weight.** For d = 16..21 the separate walk gives the full Z_d, and the share carried by weight ≤ 47 is 1 to within 5·10⁻¹⁴ even at d = 21 (missing share 0, 0, 1.1·10⁻¹⁶, 5.6·10⁻¹⁶, 5.7·10⁻¹⁵, 4.9·10⁻¹⁴ for d = 16..21). Each extra bit of weight is taxed by 16/49 ≈ 1/3 and gains only about 1.7× in node count. So the tilted mass is a low-weight affair, and the desert's low-weight part is an excellent proxy for Z_d(ρ²) well past d = 15. The (1/d) log column dips to about −0.624 near d = 50..55 and then turns back down. That turn is the truncation at weight 47 starting to bite, not the true growth rate; the true value can only be higher. (Shape: HEURISTIC; every listed number is an exact lower bound.)

## B4. A separate check of the bridge (COMPUTER-ASSISTED)

`p605.py` walks the relay tree directly. It goes octal digit by octal digit with exact images: a child y + t·8^k has image I + t·9^k, and it's kept when that image is 3 mod 4. The walk goes to depth 21, which is 2,097,152 leaves. Every coefficient x^S with S ≤ 47 of every Z_d, d ≤ 21, equals NS[S − 2][d]. The verifier does its own walk to depth 15 with different code and compares the exact rationals Z_d(16/49) for d = 1..15. They are equal.

## Honest tag table

| claim | status |
|---|---|
| desert tree complete to weight 47, no overflow, 574 reproduced shard by shard | COMPUTER-ASSISTED |
| weight ≤ 47 ⇒ free run ≤ 75 at any size; τ*_d ≥ 48 for d ≥ 76 | COMPUTER-ASSISTED |
| coefficient identity [x^S] Z_d = NS[S − 2][d] | PROVED (definition chase above), checked to depth 21 |
| Z_d(16/49) exact for d ≤ 15; exact lower bounds for d ≤ 75 | COMPUTER-ASSISTED |
| lightest leaf of Z_d = τ*_d for d ≤ 75 | MEASURED |
| the tilted mass is a low-weight affair; the dip near d = 55 is truncation | HEURISTIC |
| weight 48 (about 2.7 h here) | OPEN |
| 6/7 | not claimed |
