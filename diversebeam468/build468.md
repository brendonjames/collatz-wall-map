# Build 468: diversebeam468, diversity caps, a W = 65,536 beam, and an exact B₃,₂ cone census to B = 64

**Read-only deps:** `cbeam431/` (engine copied into `scripts/cbeam468.c`), `lineage408/` (previous floors), `b32cone433/`, `collatzjump345/` (`verify345.py` run read-only with `-I -B`), `reposync411/`, `harness294/`.

## The short version

1. **Capping children per parent doesn't rescue the beam, but it does settle the gauge argument (MEASURED).**
   - Every cap of 2, 4, 8 or 16 children per parent ends *below* the uncapped beam. At W = 1024 the cap-2 runs reach 19.3k against 22.3k uncapped.
   - **Under every cap of 2 or 4, at both W = 1024 and W = 4096, the mean-headroom gauge beats the peak gauge.**
   - At W = 1024, cap 32 lifts the mean gauge from 21,891 (uncapped, 431) to 22,192.
   - At W = 4096 the mean gauge wins even uncapped: 22,626 against 22,534.

   So 431's "crowding" picture is right in direction. Diversity is what the mean gauge lacks. But a hard per-parent cap is too blunt a tool to buy that diversity back.
2. **W = 65,536 ran, and the slope stopped climbing (MEASURED + COMPUTER-ASSISTED).**
   - The peak beam reaches **L(150) = 23,264**, which is 61 more than W = 32,768.
   - The late slope (K = 100..150) is **162.2**, against 162.5 at W = 32,768. The mean gauge at W = 65,536 gives 23,238 and 160.5.
   - 431's +2.2 per doubling has **flattened at about 162**. So it does not cross 164 here.
3. **104 new certified floors.** These run from K ≈ 50 to 150, up to **Emax(150) ≥ 23,264**. `verify345.py` reports ALL OK on all 104 (`raw/VERIFY_BEST_floors468.txt`).
4. **Exact census of the B₃,₂ pure cone, every seed below 2^B, for B = 16..64 (COMPUTER-ASSISTED).** No wall-hugging restriction was needed. The tape tree only follows residue classes still alive in the cone, which is about 4.5·10¹⁰ nodes at B = 64, done in 13 min.
   - **Tmax(64) = 57**, at the champion 3,543,219,903,243,461,083.
   - 433's record equation predicted **T\* = 57.28** at B = 64.
   - Over B = 33..64, the mean gap between the census and the equation is **−0.07 steps**.
   - The T^(−3/2) tax holds out to 64 bits. The champion splits into 23–24 tape returns and 33–34 ring returns, so **ring/B = 0.52–0.53**, against the predicted 0.526.
5. **The D = 1 "sibling packs" are parent → child, and θ follows from the letter map (PROVED + MEASURED).**
   - **The first letter is forced.** H dies at step 1, because 1 > FL[0] = 0, and so does S, because 2 > FL[1] = 1. So the first letter is L or l.
   - **Two cone seeds never share their first image.** L-images are ≡ 4 mod 9 and l-images are ≡ 0 mod 9, and each map is injective. So 433's D = 1 kinship must be *a seed and its own image both making the list*.
   - Counting parent → child pairs alone reproduces 433's family counts exactly: 36, 38, 45, 36, 35.
   - **The child's budget** is FL[U + 2] − 3 = FL[U] + [frac(U log₂3) ≥ 0.830]. So the child dies early only where the parent spends that spare unit at the wall. An exact DP gives p_cut = 0.37–0.64 (it wobbles with the staircase), and 0.54 at T = 25.
   - **Cluster model:** the overshoot is geometric with ratio ρ, and each generation continues with p = (8/9)·p_cut. That gives **θ = 1 − ρp ≈ 0.75** (range 0.67–0.83), against 433's measured 0.70–0.90. The record shift is −0.42 steps.

## E1: the beam experiments (`scripts/cbeam468.c`, `raw/E1_*.txt`, `raw/E1_table.txt`)

**Changes from 431.**
- The diversity cap CMAX does a full exact sort, then a greedy pick with at most CMAX survivors per parent. CMAX = 0 is 431 exactly.
- The memory layout is leaner: 17-byte packed candidates, an in-place quickselect on the score, and the big pool freed before the new beam is built.
- **Replica:** CMAX = 0 at W = 1024 reproduces 431's run on all 146 levels (L and bits identical).

| W | gauge | cap 2 | cap 4 | cap 8 | cap 16 | cap 32 | uncapped |
|---|---|---|---|---|---|---|---|
| 1,024 | peak | 19,295 | 20,680 | 21,244 | 21,883 | 22,027 | **22,275** |
| 1,024 | mean | **19,361** | **21,002** | 21,194 | 21,715 | **22,192** | 21,891 (431) |
| 4,096 | peak | 19,341 | 21,034 | | | | 22,534 (431) |
| 4,096 | mean | **19,667** | **21,252** | | | | **22,626** |
| 65,536 | peak | | | | | | **23,264** |
| 65,536 | mean | | | | | | 23,238 |

What the table says:
- **The cap is a tax.** Every cap loses length. The best line through K = 150 really does come from a few very fertile parents, so sharing the slots out evenly throws them away.
- **The gauge ordering flips under a cap.** With the crowding removed, the better one-bit predictor (mean) also steers better. That is the cleanest test of 431's diversity story so far, and it supports it.
- **Width fixes crowding by itself.** At W = 4096 the mean gauge already wins uncapped. At W = 65,536 the two gauges are within 26 steps of each other.

**The slope (all runs in `raw/E1_table.txt`).**

| W | L(150) | slope K = 50..150 | slope K = 100..150 |
|---|---|---|---|
| 32,768 (431) | 23,203 | 161.0 | 162.5 |
| **65,536** | **23,264** | **160.8** | **162.2** |

431's "+2.2 per doubling, no bend" was measured up to W = 32,768. The next doubling buys 61 steps at K = 150 and nothing at all in late slope. So the slope's climb is bending over at about 162 (MEASURED, one doubling). The queue's "> 164?" is a no at this width.

**Memory.** Peak RSS was 782 MB, not the < 600 MB the queue targeted. The pool is about 165 MB packed. The rest is two generations of exact member states (about 2.8 KB each at 23k bits), which overlap while the new beam is built. Getting under 600 MB would need streaming child construction, so that the old states are freed as they're consumed. That is not done here. The run fit easily in the 16 GB machine, and the queue's real goal, W = 65,536 to K = 150, is met: 405 s for peak and 595 s for mean.

## E2: the exact cone census (`scripts/tree468.c`, `raw/E2_tree_exact.txt`)

**How it works.** A node is a residue class of the seed mod 2^Kb (bits ≥ B forced to 0), plus the image z of its least member. A letter reads the next block, and the block is unique because 3^U is odd. Once Kb ≥ B the seed is fixed, and the ring walks deterministically. Only classes alive in the cone are ever built, which is why the whole tree is small: 8.4·10⁴ nodes at B = 32, 4.5·10¹⁰ at B = 64.

**Checks.**
- It reproduces 433's brute-force census (Tmax and least champion) for every B = 16..32.
- An independent Python walk confirms every champion for B = 33..64.
- **Wall-hugging is automatic.** A restriction h ≤ 1 gives the *same* node count as no restriction. On the tape, headroom never exceeds 1: letter L/l adds at most 1, and H/S subtract. A restriction h = 0 is the lethal control: it loses the B = 32 record (22 against 26).

| B | 32 | 40 | 48 | 56 | 62 | 64 |
|---|---|---|---|---|---|---|
| Tmax (exact) | 26 | 33 | 43 | 50 | 57 | **57** |
| T\* from the record equation (433) | 26.03 | 33.71 | 41.49 | 49.36 | — | **57.28** |

The B = 64 champion, 3,543,219,903,243,461,083, is a 62-bit seed. It holds the record from B = 62 onward. Its 57 returns split as 23 tape / 34 ring by 433's own-bits convention, or 24 / 33 with the tape counted to Kb < 64. **ring/B = 0.52–0.53, on the predicted 0.526.** The approach to 0.662 is right where the T^(−3/2) tax says it should be.

## E2b: θ_ext from preimage collisions (`scripts/theta468.py`, `raw/E2_theta.txt`)

- The forced first letter and the disjoint images are derived in "The short version" above, and machine-checked.
- **DP for p_cut.** The parent and the child carry two budgets on one word, with the parent at (U + 2, Kb + 3) and the child at (U, Kb). Conditioned on the parent living t more returns, the child does too with probability 0.75, 0.40, 0.63, 0.38, 0.54, 0.37, 0.53 and 0.64 at t = 5, 10, …, 40. It oscillates because the spare unit comes on the irrational staircase U·log₂3.
- **Model:** θ = 1 − ρ·(8/9)·p_cut = 0.754 at T ≈ 25, and 0.67–0.83 across the oscillation. The measured values are 0.72, 0.76, 0.90, 0.72 and 0.70 (433). The predicted record shift ln θ / ln(1/ρ) = −0.42 matches 433's measured mean gap of −0.37.

## Controls

- **431 replica:** 146/146 levels, both L and bits.
- **Certificates:** `verify345` ALL OK on 104 new floors.
- **Census regression:** the tree equals 433's census for B = 16..32.
- **Champions:** an independent walk confirms every champion for B = 33..64.
- **Lethal control:** the h = 0 tree loses the record.
- **Family counts:** parent → child pairs reproduce 433's family counts.
- `scripts/verify468.py` gives **12/12 PASS**. The harness selftest **PASSED**.

## Claim ledger

| Claim | Tag |
|---|---|
| Per-parent caps (2–16) always cost length | MEASURED |
| Under caps 2/4 the mean gauge beats peak (W = 1024, 4096); uncapped, mean wins at W = 4096 | MEASURED |
| L(150) ≥ 23,264; 104 new floors | COMPUTER-ASSISTED (certified) |
| Late slope flat at ≈ 162 from W = 32,768 to 65,536 | MEASURED |
| W = 65,536 in < 600 MB | NOT MET (782 MB) |
| Exact Tmax(B) for B ≤ 64; Tmax(64) = 57 | COMPUTER-ASSISTED (exhaustive) |
| Record equation with the T^(−3/2) tax matches to B = 64 (mean gap −0.07) | MEASURED |
| Inside the cone the first letter is L/l, and first images never collide | PROVED |
| D = 1 kinship = parent → child | PROVED + reproduces 433's counts |
| θ ≈ 0.75 (0.67–0.83) from the two-budget DP | HEURISTIC model, exact DP inputs |
