# Build 408: the runner-up kept its altitude, but keeping lineages alive doesn't buy slope. Headroom is a real fuel gauge. The leaf layer gets 1.25–1.4× faster by never doing big arithmetic on the last bit

Folder: `lineage408/`. Read-only inputs: `foresight374/` (beam, scorer, B₃,₂ steerer, certificate checkers, archived beam runs), `collatzjump345/` (archived census runs K = 1..12, `verify345.py`), `harness294/`, `partypooper367/` (name scan).

Scripts (`scripts/`):
- `walk128_408.c`: the 374 census engine plus two new leaf-layer pieces: the exit scan (`FAST=1`) and the register-window chain (`CHAIN=2`). `CHAIN=1` is the first attempt (a plain iterative chain), kept for the record.
- `regress408.sh`: node-for-node regression against 345's archived census runs.
- `slices408.sh`: root slices for the K = 13 scaling question.
- `p0anat408.py`: headroom anatomy of the champion lineage.
- `p0leaf408.py`: leaf-share audit.
- `p0hpred408.py`: does headroom predict the future?
- `fscore408.c`: a copy of 374's scorer plus peak headroom and the exhaustive three-bit burst `burst3`.
- `lineage408.py`: the 3x+1 beam. With the new switches off it is a line-for-line copy of 374's foresight beam.
- `b32lin408.py`: the same for B₃,₂.
- `runE1_408.sh`, `runE1b_408.sh`: the E1 run queue.
- `ana408.py`: slopes and the run table.
- `ctrl408.py`: controls.

## The short version

1. **The runner-up kept its altitude (MEASURED).** Your question was why {…, 339, 501} looked mediocre at K = 9 (life 595) and exploded two bits later.
   - The headroom curve h(t) = FL[U_t] − t answers it. The K = 9 champion {…, 440} bought its 633 by burning altitude: mean headroom over its last 120 steps fell from 10.7 to **6.7**. The runner-up kept the K = 8 orbit's altitude (mean **10.4**, peak 17).
   - The three bits 501, 509, 518 all land where h = 14–15. The K = 11 champion ends with the highest headroom of the whole lineage (peak 21, mean 13.0).
   - Bonus: the K = 10 champion {…, 530, 592} doesn't come through either K = 9 stem. The champion line 8 → 12 is a fan, not a chain.
2. **Headroom is a real fuel gauge (MEASURED).** Over 12,045 children of 53 stems, holding a child's own life fixed, its peak headroom predicts its best future with partial correlation **0.58**. The fit is **future ≈ life + 5.3 × headroom**: one unit of altitude is worth about 5.3 steps one bit later. Life and headroom trade off against each other (−0.24), which is why each alone looks weaker than the pair.
3. **Lineage steering doesn't buy slope (MEASURED, all records certified).**
   - I built the backpropagating 3-level archive with three-bit bursts from promoted stems (beam members and runner-ups alike). At matched budget it **loses** to 374: 21,812 at 93% of the steps, 21,577 at 75%, against 22,153.
   - With 1.66× the budget it gets **+22 steps** (22,175).
   - Spending the same extra steps on plain width does far better: W = 512 reaches 22,485, slope 155.7.
   - Headroom as a tie-break changes nothing at all: 146 of 146 levels are identical to 374.
4. **Headroom as the score beats two-bit foresight at 8.6% of the cost (MEASURED, certified).** A one-bit beam scored by life + 5.3 × headroom, W = 1024, reaches **L(150) = 22,275, slope 155.1**, against 374's 22,153 / 151.5. It spends **1.43 billion** walk steps against 16.74 billion. The control without headroom (plain one-bit, W = 1024) ends at 21,545 / 149.2, so width and headroom each carry about half of the gain.
   - On B₃,₂ the bursts also do nothing, and width wins: W = 512 gives slope 4.81 (88% of the 5.44 saddle), and a new certified floor L(80) ≥ 353.
5. **The leaf layer is 95.4–95.7% of the census, and it's now 1.25–1.39× faster (COMPUTER-ASSISTED, 0 differing lines K = 1..11).**
   - **Exit scan:** a dying walk reads its 12-letter pattern and stops at the exact failing letter without touching the state.
   - **Register-window chain:** the weight-(K − 1) layer steps a 192-bit window in registers, and the big integer catches up once every 12 steps by one guard-free table jump.
   - K = 10: 7.2 → 5.2 s. K = 11: 151.4 → 109.2 s back to back (1.18·10⁹ nodes/s).
6. **K = 13 (MEASURED + HEURISTIC).**
   - One 1/64 root slice holds 504.5·10⁹ nodes and ran in 594 s. But slices are wildly uneven: at K = 12 one slice is 18.7% of the tree.
   - The level-ratio law projects the full K = 13 census at **≈ 71·10¹² nodes, 17–23 hours on 3 cores**. K = 12 (about 50 minutes) was over the 25-minute bar, so I skipped it.
7. **New certified floors (COMPUTER-ASSISTED):** 104 levels beat 374's best, from K = 18 to K = 151. All of them are re-certified in one file (`raw/BEST_floors408.txt` → `raw/VERIFY_BEST_floors408.txt`, **ALL OK**).
   - Examples: **Emax(18) ≥ 2093** (was 2017), **Emax(21) ≥ 2566** (was 2496), **Emax(100) ≥ 14,817** (was 14,535), **Emax(150) ≥ 22,485** (was 22,153), **Emax(151) ≥ 22,631** (was 22,259).
   - Which runs set them: two-bit W = 512 set 80, headroom one-bit W = 1024 set 11, W = 2048 (partial) set 6, lineage W = 256 set 7.
   - Emax(13..15) stay at 374's 1321 / 1428 / 1603.

The empty cell is still empty. Floors are lower bounds on Emax, and nothing here makes anything drop.

---

## P0. Why did {…, 339, 501} look mediocre and then explode?

### P0.1 Decoding the census champions (COMPUTER-ASSISTED; `raw/P0_headroom.txt`)

I decoded the archived deepest parity words of the K = 9, 10, 11, 12 census runs back into seeds. The word fixes the seed's low bits one letter at a time: at step t, the letter says whether the state is odd, and that pins bit t. Every decoded seed has exactly weight K and exactly the census life.

| K | true champion | life |
|---|---|---|
| 8 | {0, 1, 2, 6, 39, 47, 98, 339} | 551 |
| 9 | {…, 339, **440**} | 633 |
| 10 | {…, 339, **530, 592**} | 817 |
| 11 | {…, 339, **501, 509, 518**} | 1009 |
| 12 | {…, 339, 501, 509, 518, **950**} | 1241 |

The first surprise: **the K = 10 champion doesn't come through either K = 9 stem.** It branches straight off the K = 8 champion with two new bits, 530 and 592. So the champion line from 8 to 12 is not a chain at all. It's a fan: 8 → 9 goes one way (440), 8 → 10 goes another way (530, 592), and 8 → 11 goes a third way (501, 509, 518), which then carries on to 12.

The K = 11 bits are a tight cluster: three bits inside 17 positions. That is a three-bit move, not three one-bit moves.

### P0.2 The headroom curves (MEASURED)

Headroom is h(t) = FL[U_t] − t: how many more halvings the orbit could absorb right now and still be inside the cone. It is the altitude reserve, the fuel left in the tank. A seed dies exactly when h would go negative.

| stem | life L | peak h over [L − 120, L] | mean h over [L − 120, L] | h where the newest bit landed |
|---|---|---|---|---|
| K = 8 champion | 551 | 17 | 10.7 | 339: 9 |
| K = 9 champion +440 (dead end) | 633 | **11** | **6.7** | 440: 13 |
| K = 9 runner-up +501 | 595 | **17** | **10.4** | 501: 14 |
| K = 10 through 440 (best one-bit, +625) | 760 | 9 | 4.0 | 625: 5 |
| K = 10 champion +530 +592 | 817 | 9 | 4.6 | 592: 5 |
| K = 10 through 501 (+509) | 607 | 17 | 11.2 | 509: 15 |
| **K = 11 champion** +501 +509 +518 | 1009 | **21** | **13.0** | 518: 14 |
| K = 12 champion +950 | 1241 | 16 | 9.1 | 950: 15 |

Your hunch about energy was right, and here it is as one picture:

- **The dead end spent its fuel.** Adding 440 bought 82 extra steps of life (551 → 633). It paid for them by flying low: mean headroom fell from 10.7 to 6.7, and the peak fell from 17 to 11. It's a plane that stretched its range by burning its altitude.
- **The runner-up banked it.** Adding 501 bought only 44 steps (551 → 595), but the headroom profile stayed where the K = 8 orbit had it: peak 17, mean 10.4. Over its last 160 steps it sits at 12–17 for most of the way, where the dead end sits at 5–10.
- **Two more bits at the same altitude cash it in.** 509 and 518 land where the orbit still has h = 14–15, and the K = 11 champion ends with the **highest headroom of the whole lineage** (peak 21, mean 13.0). That's why it can run 1009 steps.
- **Long life and high fuel pull in opposite directions.** Over the dead end's 193 landing spots, the parent's headroom at the landing point and the child's life correlate at −0.37. Landing a bit where the orbit flies high tends to give a *shorter* immediate life, because more of that bit's push goes into altitude instead of distance.

### P0.3 Headroom predicts the future beyond life (MEASURED; `raw/P0_hpredict.txt`)

That last point says something you can test. If headroom is fuel, then two children with the **same life** should differ in their futures according to their headroom.

So I took the 53 record setters of 374's beam at K = 8..60. For every one-bit child (12,045 children, each with landing spots in the last 250 steps), I measured three things exactly with the C scorer:

- its life L1;
- its peak headroom H1 over its last 120 steps;
- its best two-bit future L2, the longest-lived child of the child.

I standardized within each stem and pooled.

| statistic | value |
|---|---|
| corr(L2, L1) | 0.788 |
| corr(L2, H1) | 0.162 |
| corr(L1, H1) | **−0.237** |
| **partial corr(L2, H1 given L1)** | **0.583** |
| within-stem fit | L2 ≈ 0.99·L1 + **5.27·H1** |

On its face, headroom looks weak (0.16), because it trades off against life (−0.24). Hold life fixed, though, and headroom explains a big slice of what's left of the future (0.58). The fit puts a price on the fuel: **one unit of headroom is worth about 5.3 steps of life one bit later.**

This is the most useful thing the build found, and P0 didn't plan for it. E1.3 uses it as a cheap stand-in for foresight.

### P0.4 Where the 128.7 billion nodes live (COMPUTER-ASSISTED; `raw/P0_leafshare.txt`)

The census counts are exact.

| K | total nodes | top level w = K | share | next level down (w = K − 1) | share | level ratio W_K / W_(K−1) |
|---|---|---|---|---|---|---|
| 10 | 5,675,465,069 | 5,416,545,520 | **95.44%** | 246,588,062 | 4.34% | 21.97 |
| 11 | 128,709,043,746 | 123,033,578,677 | **95.59%** | 5,416,545,520 | 4.21% | 22.71 |
| 12 | 2,998,657,149,069 | 2,869,948,105,323 | **95.71%** | 123,033,578,677 | 4.10% | 23.33 |

You guessed "often > 90%". It's 95.4–95.7%, and the top two levels hold 99.8%.

The top level splits further:

| K | walk steps | walk-entry nodes | walks | mean walk length |
|---|---|---|---|---|
| 10 | 5,175,105,115 (91.2% of all nodes) | 241,440,405 (4.3%) | 235,051,905 | 22.0 |
| 11 | 117,827,778,036 (91.5%) | 5,205,800,641 (4.0%) | 5,179,611,090 | 22.8 |

- Walk steps are the fast-forward steps of the seed's own orbit once its weight is used up.
- The walk-entry count includes a few early nodes inside the first 48 levels, where the census runs without fast-forward.
- Each weight-(K − 1) node launches 0.96–0.98 walks: nearly every node on the second-to-last level has a live costly child.

The level ratio climbs (20.0, 21.1, 22.0, 22.7, 23.3 for K = 8..12), but its increments shrink (1.04, 0.91, 0.75, 0.61). That's the handle for the K = 13 estimate in E2.4.

---

## E1. Lineage steering against the 151.5 slope

### E1.0 The engine and the replica (COMPUTER-ASSISTED)

`fscore408.c` is 374's scorer with two additions:
- **H1 output:** the peak headroom of every scored child over [L1 − 120, L1], read off the snapshots it already keeps.
- **`burst3`:** an exhaustive three-bit burst from one stem. Every b1 in the stem's last w + 1 steps, then every b2 in the child's last w + 1, then every b3 in the grandchild's last w + 1. Each walk is exact on 768-bit words with validity tracked, and the restart identity holds at every level.

`lineage408.py` with every new switch off is a copy of 374's beam. **Replica check:** from {27, 71}, W = 256, windows 250, K = 6..30, every line matches 374's archived run (life, pool size, best score, step count, champion bits). The B₃,₂ copy matches 374's W = 256 two-bit run at every K = 6..80. So step counts compare one to one.

### E1.1 What the lineage steerer does

Three switches on top of the replica:

1. **Backpropagated values.** Every pool entry at level k gets v = max(L1, S − 151.5), where S is a life one level deeper, put back on level k's scale by one slope. Ancestors up to three levels back take max(own, v − d·151.5). So a stem's value is the best thing any of its descendants has shown so far, slope-adjusted.
2. **Bursts from promoted stems.** Each round, the NSTEM best not-yet-burst stems at level K − 2 get an exhaustive three-bit burst straight to level K + 1. Beam members and runner-ups compete for this equally, ranked by backpropagated value. The best 8 results per stem get the same one-bit foresight scan and are injected into the level-(K + 1) pool before the cut.
3. **Headroom tie-break.** The pool key goes from (S, L1) to (S, H1, L1).

Nothing is walked twice for nothing. But bursts aren't free, so matching the budget means a narrower beam.

### E1.2 The runs (MEASURED; every record certified; `raw/E1_table.txt`, certificates `raw/VERIFY_lin_*.txt`)

Same seeds {27, 71}, windows 250, to K = 150. "Budget" is total C walk steps, the same counter 374 used.

| run | what it is | budget (steps, billions) | vs 374 | L(50) | L(100) | **L(150)** | slope K = 50..150 |
|---|---|---|---|---|---|---|---|
| 374 foresight (archived) | two-bit, W = 256 | 16.74 | 1.00× | 7046 | 14,535 | 22,153 | 151.5 |
| + headroom tie-break | key (S, H1, L1) | 16.93 | 1.01× | 7046 | 14,535 | 22,153 | 151.5 |
| lineage, W = 96 | 16 stems/round, burst window 100 | 15.59 (9.17 in bursts) | 0.93× | 6802 | 14,210 | 21,812 | 149.5 |
| lineage, W = 160 | 8 stems/round, window 80 | 12.49 (2.80 in bursts) | 0.75× | 6867 | 14,069 | 21,577 | 147.6 |
| lineage, W = 256 (unmatched) | 16 stems/round, window 100 | 27.77 (10.19 in bursts) | 1.66× | 7046 | 14,496 | 22,175 | 151.5 |
| **width only, W = 512** | two-bit, no lineage | 32.80 | 1.96× | 7046 | 14,817 | **22,485** | **155.7** |

**Reading it:**

- **The headroom tie-break is a no-op.** All 146 levels match 374 exactly: same life, same champion bits. The two-bit score S is an integer life over a pool of about 40,000 candidates, so exact ties at the top of the pool are rare. And when they happen, S already carries the future that headroom would have predicted (P0.3).
- **Lineage bursts lose at matched budget.** At 93% of 374's budget the lineage beam ends 341 steps short (21,812), and at 75% it ends 576 short. The bursts are expensive: 59% of the W = 96 budget went into them. They do inject candidates (14,859 injected, 457 made the beam), but a beam cut from 256 to 96 loses more than the bursts bring back.
- **Even with budget to spare, bursts barely move it.** W = 256 plus 16 stems per round spends 1.66× the budget and ends at **22,175, +22 steps** over 374. It does win locally, and it holds the overall best at 7 levels. The slope is 151.5, unchanged.
- **Plain width beats lineage at every budget.** Doubling the beam to W = 512 (1.96×) gives **22,485** and slope **155.7**, the best two-bit result. It leads everything from K = 87 on.

So here's the cleanest answer to your fork. Multi-level lineage preservation, the way I built it, does **not** push the slope toward 178. Per unit of walking, it's worse than spending the same steps on width. I can't call that a carry-correlation penalty, though, because width still buys slope (151.5 → 155.7 for 2× the budget). That says the beams are still search-limited, not up against a wall of the map. The plateau question stays OPEN. The best lead on it is E1.3.

### E1.3 Headroom as a cheap foresight (MEASURED)

P0.3 says S ≈ L1 + 5.3·H1 predicts the two-bit future. So I tried the one-bit beam (no second-bit scan, about 1% of the two-bit cost) with score L1 + 5.3·H1 in place of L1.

All runs: one-bit beam (only b1 is scanned, windows 250), seeds {27, 71}, to K = 150. Score = L1 + λ·H1 (λ = 0 is the plain one-bit beam).

| run | λ | budget (steps, billions) | vs 374 | L(50) | L(100) | **L(150)** | slope K = 50..150 |
|---|---|---|---|---|---|---|---|
| one-bit W = 256 | 0 | 0.18 | 1.1% | 6312 | 13,156 | 20,124 | 138.4 |
| one-bit W = 256 | 2.5 | 0.26 | 1.6% | 6628 | 13,801 | 21,319 | 145.8 |
| one-bit W = 256 | 5.3 | 0.35 | 2.1% | 6509 | 13,613 | 20,965 | 144.2 |
| one-bit W = 256 | 10 | 0.52 | 3.1% | 6501 | 14,150 | 21,427 | 149.8 |
| one-bit W = 1024 | 0 | 0.76 | 4.5% | 6669 | 14,099 | 21,545 | 149.2 |
| **one-bit W = 1024** | **5.3** | **1.43** | **8.6%** | 6764 | 14,652 | **22,275** | **155.1** |
| one-bit W = 2048 (killed at K = 66, memory) | 5.3 | 1.08 by K = 66 | | 6850 | | | |
| *two-bit W = 256 (374)* | — | *16.74* | *100%* | *7046* | *14,535* | *22,153* | *151.5* |
| *two-bit W = 512* | — | *32.80* | *196%* | *7046* | *14,817* | *22,485* | *155.7* |

**This is the result of the build.** A one-bit beam that reads the fuel gauge **beats 374's two-bit foresight** at K = 150 (22,275 vs 22,153, slope 155.1 vs 151.5) on **8.6% of the walking**. It matches the slope of the two-bit beam at twice 374's budget (155.7) for 4.4% of that run's steps.

What the table says, piece by piece:

- **Headroom is worth +840 to +1300 steps at K = 150 for free.** At W = 256, every λ tried (2.5, 5.3, 10) beats the plain one-bit beam, by 841–1303 steps and 6–11 slope points. The λ curve is noisy and not monotone (5.3 is the worst of the three), so the exact weight isn't tuned. What's robust is the sign.
- **Width then multiplies it.** W = 1024 with headroom is worth 22,275 against 21,545 for plain W = 1024. So the split is:
   - width alone takes the one-bit beam from slope 138.4 to 149.2;
   - headroom adds another +730 steps at K = 150 and +6 slope points on top (149.2 → 155.1), for 1.9× the steps of the plain W = 1024 run..
- **The headroom beam starts slower and runs steeper.** At K = 50 it trails the two-bit beam (6764 vs 7046). It first passes 374 at K = 23, swaps the lead back and forth through the middle, and from K = 114 on it leads at every level. Picking for fuel costs a little life now and pays it back with interest later, the same trade the {…, 339, 501} stem made at K = 9.
- **It also sets low-K floors that 374 never reached.** The W = 2048 run, though stopped at K = 66 when its lineage table filled memory (now fixed), set new floors at K = 18, 20, 21, 26, 27, 33, 36, 37, 38, for example Emax(18) ≥ 2093 (was 2017) and Emax(21) ≥ 2566 (was 2496).

Why it works, in the build's own terms: the two-bit scan spends 250 walks per child to measure the future directly. Headroom is the same information **already sitting in the child's own orbit**: how much altitude it is carrying at the end. One number read off the snapshots the scorer keeps anyway replaces 250 walks. So the budget goes into width instead, and width is what moves the slope.

### E1.4 B₃,₂ to K = 80 (MEASURED; `raw/E1_B32_table.txt`, certificates `raw/VERIFY_b32lin_*.txt`)

Budget is returns walked. Every config starts from 374's two-bit W = 256 setup unless noted. HW = 20 returns is the headroom window, BW is the burst window in bits.

| run | L(80) | slope K = 30..80 | budget (returns) |
|---|---|---|---|
| 374 two-bit W = 256 (replica) | 350 | 4.721 | 5,263,343 |
| + headroom tie-break | 350 | 4.718 | 5,448,072 |
| + 8 stems, bursts BW = 20 | 350 | 4.718 | 7,577,728 |
| W = 128 + 8 stems, BW = 20 | 346 | 4.667 | 4,771,322 |
| W = 256 + 32 stems, BW = 30 | 350 | 4.718 | 19,390,777 |
| W = 128 + 32 stems, BW = 30 | 341 | 4.607 | 16,165,903 |
| **plain W = 512** | **353** | **4.812** | 10,135,806 |
| plain W = 1024 | 353 | 4.769 | 19,787,350 |

Same verdict as 3x+1, only sharper.
- Bursts never move the record. 367 injected candidates over 75 levels in the biggest run, 11 of which made the beam, and none of which set a record.
- Width does move it: plain W = 512 gives slope **4.81** (88.5% of the 5.44 saddle) for less budget than any burst run.
- New B₃,₂ floor at K = 80: **353 returns**, up from 350 (certified).

---

## E2. The leaf layer

### E2.1 What I built (PROVED + COMPUTER-ASSISTED)

Your snapshot-reuse idea is right in shape. The census already shares the parent's orbit: the restart identity is how the walk starts. So the waste isn't recomputation of prefixes. It's two kinds of overhead per leaf, and I removed each one.

**(a) The exit scan (`FAST=1`).** A walk dies at the first step where t + 1 > FL[U_(t+1)].
- The old walk tried a 12-step jump behind a conservative guard. When the guard refused, it fell to 4-step jumps, then to single steps, each of which updates the 127-bit state with multiplies.
- The new walk reads the 12 letters of the current residue as one bit pattern and tests each letter's floor exactly, **without touching the state**.
- If all 12 pass, it takes the jump. That's exact because the jump identity holds for every integer.
- If letter s fails, the walk is over at t + s − 1. The walk's end state is never needed (only its length is), so there's nothing left to compute.

At K = 11 this cut **15.6 billion** 4-step and single-step iterations down to 5.14 billion scans (one per walk). It also turned up 0.73 billion full 12-blocks that the conservative guard used to refuse but which are inside the cone.

**(b) The register-window chain (`CHAIN=2`).** A weight-(K − 1) node has two children:
- The free child is the plain T step of its own integer, which keeps the weight at K − 1.
- The costly child is a walk.

So the whole weight-(K − 1) layer is made of chains: one integer stepping along its own orbit, throwing off a walk at nearly every step. The recursive engine did a full big-integer step per chain node (8–13 limbs at K = 10–11).

The new chain keeps the low 192 bits in three registers and steps those. The big integer lags behind and catches up every 12 steps with **one** exact 12-step table jump, T¹²(4096q + r) = 3^u·q + T¹²(r), which holds for every z, so it needs no guard.

Each costly child starts from the window's low 128 bits, the same entry as before. Only if a walk outruns its 127 valid bits is the exact big state rebuilt: lagging big integer plus fewer than 12 exact steps, or a replay from the chain root for deferred children.

Deferred children are the ones where the free child comes first in the census order. They're replayed afterwards in reverse, which is the recursive order, so the census output is identical line for line.

The first attempt (`CHAIN=1`) only removed the recursion. It still did a big step per node, and it came out *slower* than 374 (8.2–8.6 s at K = 10). The win comes from getting the big integer off the per-node path.

### E2.2 Regression (COMPUTER-ASSISTED; `raw/E2_regress_K1_10.txt`, `raw/E2_K11_chain2_fast.txt`)

**0 differing lines for K = 1..11** against 345's archived census: every W line, every M line (node count and minimum weight per depth), and the deepest word.
- K = 11: 1023 of 1023 lines identical, Emax(11) = 1009.
- The 64 root slices of K = 11 (run separately) sum to exactly 128,709,043,746.

### E2.3 Speed (MEASURED; `raw/E2_bench_K10.txt`)

K = 10, 3 threads, three runs each, back to back on the same box:

| engine | runs (s) | best |
|---|---|---|
| walk128_374 | 8.7, 7.2, 7.5 | 7.2 |
| 408 with both switches off (= 374 logic) | 9.4, 7.9, 7.9 | 7.9 |
| exit scan only | 8.0, 7.3, 6.7 | 6.7 |
| plain iterative chain + exit scan | 7.4, 7.5, 7.8 | 7.4 |
| register chain only | 8.7, 6.5, 7.2 | 6.5 |
| **register chain + exit scan** | **5.2, 5.5, 5.5** | **5.2** |

**K = 10: 7.2 → 5.2 s (1.38×).** The two pieces only pay off together: each alone saves about 0.5–0.7 s, both together save 2 s.

K = 11, 3 threads:

| run | walk128_374 | walk128_408 (register chain + exit scan) | speedup |
|---|---|---|---|
| back to back, same box state (`raw/E2_K11_idle_pair.txt`) | 151.4 s (850 M nodes/s) | **109.2 s (1179 M nodes/s)** | **1.39×** |
| separate runs (`raw/E2_K11_walk374_rerun.txt`, `raw/E2_K11_chain2_fast.txt`) | 183.6 s | 132.5 s | 1.39× |
| against 374's own best published K = 11 time | 166.2 s (774 M nodes/s) | 132.5 s | 1.25× |

- In the back-to-back pair, a single-thread beam run was sharing the fourth core in both runs.
- In the separate runs, the 374 rerun shared the box with a one-core Python job for part of its run.

So the honest range is **1.25–1.39× at K = 11**, and 1.38× at K = 10.

Single-thread split at K = 10 (walks switched off by a profiling copy): the tree and walk entries took 8.0 s and the walks 9.5 s of the 17.5 s total with the 374 logic. So both halves were worth attacking, which is why the two pieces stack.

### E2.4 K = 12 and K = 13 (MEASURED + HEURISTIC; `raw/E2_slices.txt`)

**K = 12 skipped.** Full K = 12 is 3.0·10¹² nodes, about 50 minutes at the new rate, which is over the 25-minute bar.

**The 1/64 root slice is not a sample.** The census splits its 48-level frontier by index mod 64.
- At K = 11 the 64 slices range from **0.08× to 11.7× the mean** (median 0.33×).
- At K = 12, slice 33 alone holds **561.6 billion nodes, 18.7% of the whole tree**, and took 1307 s on one thread. Slices 1, 17, 49 hold 9.7, 14.3, 25.0 billion.

A few frontier nodes of low weight own most of the tree, so one slice says nothing about the total. (It also says the 3-thread runs are load-balance sensitive: 374's straggler split exists for this reason.)

**K = 13, slice 2 of 64 (COMPUTER-ASSISTED; `raw/E2_K13_slice2of64.txt`).**
- 1,217,539 of the 77,922,456 frontier nodes.
- **504,484,396,462 nodes**, of which 482,534,488,054 are at weight 13.
- 594.5 s on 3 threads, 849 M nodes/s, with a beam job on the fourth core.
- Deepest node inside the slice: 1046. That is local to the slice and says nothing about Emax(13), whose floor stays ≥ 1321.

**Projection for the full K = 13 census (HEURISTIC).**
- The level ratio's increments have been shrinking by a factor of about 0.82 per level (1.04, 0.91, 0.75, 0.61). The next one is about 0.50, so W₁₃/W₁₂ ≈ 23.8.
- That puts W₁₃ ≈ 68.4·10¹² and the **whole K = 13 tree at ≈ 71.4·10¹² nodes**. An increment anywhere in 0.4–0.6 moves this by less than ±0.5%.
- Slice 2 is then 0.71% of the tree, under half a mean slice, which fits the heavy tail.
- At the measured 0.85–1.18·10⁹ nodes/s on 3 cores, that's **17–23 hours of wall time, 50–70 core-hours**.
- The 374 engine would need 23–32 hours.
- One more caution: at K = 12 one slice held 18.7% of the tree, so a 64-way split needs the straggler split (env `WH`/`D1`) or the 3-thread run will idle on one giant slice.

---

## Controls (`raw/CTRL408.txt`, `raw/harness.txt`)

| control | result |
|---|---|
| 5x+1 starts 13, 17 (cycle minima): exit scan vs single steps | life 6 both ways, words equal |
| 5x+1 start 7 | rides the cone to the 3000-step cap both ways (divergent), words equal |
| 5x+1 every 1 ≤ x < 20,000 (cap 3000) | 0 disagreements in life, word, or reason |
| 3x+1 every 1 ≤ x < 200,000 | 0 disagreements; longest life 134 at x = 35,655 |
| register window + lagging 12-jump catch-up, a = 3 and a = 5, 300 random z (200–2000 bits) × 120 steps | 0 mismatches (window = z mod 2^180 at every step, caught-up big = exact z) |
| 2-adic −1, −5, −17 (400 bits) | ride the cone until the bits run out, both ways, words equal |
| ghosts 76/5, 251/13 | lives 0 and 7 both ways, words equal |
| `burst3` vs pure-Python exhaustive burst, 4 stems × windows 12, 25 | top-16 lists identical, 0 skipped walks |
| C peak headroom H1 and L1 vs Python, 61 children | 0 mismatches |
| replica vs 374 (3x+1 to K = 30, B₃,₂ to K = 80) | line for line |
| census K = 1..11 vs 345 | 0 differing lines |
| every reported record (3x+1 and B₃,₂) | exact big-integer certificate, **ALL OK** |
| `blindspot_harness.py --selftest` | SELFTEST PASSED |

---

## Audit 269 placement

| bucket | what landed |
|---|---|
| **A** | exit-scan exactness and the guard-free 12-step catch-up (PROVED: the jump identity holds for every integer; the scan tests the exact floor per letter) |
| **C** | headroom as fuel: partial corr 0.58, one unit ≈ 5.3 steps (MEASURED); lineage bursts lose at matched budget on both maps (MEASURED); level-ratio law of the census and the K = 13 projection (MEASURED + HEURISTIC) |
| **D** | K = 1..11 census reproduced node for node by the new engine; champion seeds decoded from the census words; certified floors from every run; B₃,₂ floor Emax(80) ≥ 353 (COMPUTER-ASSISTED) |
| **Empty cell** | **Still empty.** |

## Status ledger

| benchmark | before | now |
|---|---|---|
| 3x+1 sparse drop (all ℕ) | S₂ ≤ 12 ⇒ ≤ 1242 steps, sharp (345) | unchanged |
| constructive slope, 3x+1 | 151.5 steps/bit (374) | **155.1 steps/bit at 8.6% of 374's walking** (headroom one-bit, W = 1024); 155.7 with plain two-bit W = 512 at 196%; lineage bursts 147.6–151.5 |
| headroom | unexplored | fuel gauge: one unit ≈ 5.3 steps of future life |
| census engine | 0.77·10⁹ nodes/s at K = 11 (374) | **1.18·10⁹ nodes/s at K = 11**, exact to K = 11 (1.25–1.39× over 374); K = 13 projected at 71·10¹² nodes, 17–23 h on 3 cores |
| B₃,₂ constructive | slope 4.72, L(80) = 350 | slope 4.81, L(80) ≥ 353 |
| wall break | No | **No** |

## What I'd weld next

1. **Spend the whole budget on a headroom beam.** W = 1024 used 8.6% of 374's steps. The same budget as 374 buys roughly W = 12,000 one-bit-with-headroom.
   - The C scorer isn't the limit; the Python pool is. One level at W = 2048 holds 350,000 candidates, and the lineage table killed that run.
   - Fixes: move the pool cut into C (a partial sort over (L1 + λH1) arrays), drop the parent table when the archive is off (done), and sweep λ in {2.5, 5, 10, 15}.
   - If the slope keeps climbing with width (138 → 144 → 155 so far), that's the cleanest test yet of whether 178 is reachable or whether there's a carry-correlation wall.
2. **A better fuel gauge.** H1 is one number: the peak over the last 120 steps. P0.2 says the whole late profile matters: the runner-up sat at 12–17 for 160 steps.
   - Try the mean, the area above a threshold, and the headroom at the best landing spots.
   - Fit them the same way P0.3 did (within-stem, against the two-bit future), then use the best as the beam score.
   - The −0.24 between life and headroom is the trade-off itself, so a two-term score is the natural shape.
3. **Headroom-guided landing.** Each new bit landed where the parent's headroom was 13–15 (501, 509, 518, 950).
   - Instead of scanning all 250 landing spots, scan only those where h(b) ≥ some cut. If most of the value sits there, that's a 3–5× cut in walks on top of everything else.
4. **K = 13 is now a one-day job:** about 71·10¹² nodes, 17–23 hours on 3 cores, if it's run with the straggler split for the giant slices. The census target is Emax(13) vs the floor 1321. Your call whether that's worth a day of the box.
