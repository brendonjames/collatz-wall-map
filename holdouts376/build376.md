# Build 376: the holdouts pushed, the 34/t law tested across 17 octaves, and the record ladder

Folder: `holdouts376/` (`scripts/`, `raw/`, this file).

**Synced from disk:** `agerenewal375/` (the fixed engine `windowtube375.c`, build375.md), `tuberenewal346/` (the 1,200,001 checkpoint of [454000, 454001], the 2,226-digit hull `raw/E1_hull_454_final.txt`, the (2¹⁹, 2²⁰] octave sweep and its pass-2 holdouts), `windowtube330/` (the (2¹⁸, 2¹⁹] sweep, `lastxi330.py`, `pin330.py`), `lockstep307/` (the (2¹⁵, 2¹⁸] sweep and the 122224 champion), `threeswitch335/` (the integrality defect), `harness294/` and `xray322/`.

**Scripts**

| File | What it does |
|---|---|
| `windowtube375.c` | The fixed window engine, unchanged from 375. |
| `defect376.py` | The integrality defect D₀ of a tube point known to many digits. The itinerary is certified step by step against the digit error. It reproduces 335's D₀(ξ***) = −0.668699240809391. |
| `lastxi330.py`, `lastxi376.py` | The last survivors' ξ from a LASTW line. 376 adds a wrapper that expands both window ends to many digits and keeps only the common prefix, so the digit count printed is the trusted count. |
| `pin330.py` | The hull of a checkpoint, mapped back to ξ exactly. |
| `ladder376.py` | The octave table, the exceedance table C(t) = t·#{T > t}/N, and the running record ladder. |
| `job376.sh`, `all376.sh` | A restartable runner: each cell resumes from its newest checkpoint, so a machine restart costs at most one checkpoint interval. |
| `mkbrief376.py` | Writes `harness294/MASTER_BRIEF_278_376.md` and appends the 376 sync note to `BLINDSPOT_CHALLENGE.md`. |

**Words.** The tube is B₃,₂: the map x ↦ (9/8)x, keeping only points whose orbit never lands in a gap (k + 4/9, k + 5/9). A *cell* [A, A+1] in ξ = 8x is a starting interval; *fresh* cells are [9k+4, 9k+5], the ones whose 8/9 preimage lies inside the step-0 gap, so each is the root of its own lineage and not the image of an older one. T is the step at which the last surviving piece of a cell dies.

---

## The short version

1. **[454000, 454001] is still alive at t = 1,740,000, and it stopped because the machine ran out of memory, not because the cell died (COMPUTER-ASSISTED).** I resumed 346's 1,200,001 checkpoint and pushed it 540,000 steps further. At the end it was growing, not shrinking: 171,070 pieces, a new all-time peak of 175,069 (346's peak was 83,244), and 13.5 GB of resident memory when the kernel killed it. The last good checkpoint is t = 1,725,057 with 156,585 pieces. It hasn't passed 122224's record of 2,364,280, but it is 74% of the way there. Under the 34/t tail, a cell alive at 1.74M reaches 2.36M with probability about 1.74/2.36 ≈ 0.74.

2. **The 454000 hull hasn't moved by a single digit in 525,000 steps (COMPUTER-ASSISTED).** At t = 1,300,097 and again at t = 1,725,057, the leftmost and rightmost survivors pin the same 2,226 common digits. Those digits agree with all 3,006 digits of 346's reference string. The outermost lineages from 1.2M are still the outermost ones. Feeding those digits into the defect machine gives **D₀(ξ****) = −1.27742**, so the point the hull is converging to is a phantom.

3. **Four holdouts died, and every last survivor is a phantom (COMPUTER-ASSISTED).**

   | cell | dies at T | peak | trusted digits of the last survivor | D₀ |
   |---|---|---|---|---|
   | 1003432 | 553,672 | 7,490 | 28,321 | −1.574531587273373 |
   | 916681 | 976,254 | 20,993 | 49,937 | −0.068379440290759 |
   | 736825 | 996,894 | 39,216 | 50,993 | +0.455513247635726 |
   | **975127** | **1,476,946** | 18,572 | **75,548** | +1.628713945709693 |

   975127 is now the longest-lived cell ever pinned to its death in (2¹⁹, 2²⁰]. In each case the trusted digit count is T·log₁₀(9/8) to the digit, so the last survivor's window is exactly as thin as the stretch says it should be. Each D₀ misses an integer by far more than its error bar of 5·10⁻²⁰⁵.

   638527 was still alive at 450,049 (346 already had it alive at 500k) and 588685 got no new steps past 346's 500k before the wall budget ran out. Both have checkpoints on disk.

4. **The 34/t law holds across three decades of lifetime, and the octave records behave like draws from it (MEASURED).** I pooled 116,394 fresh cells in [2¹⁰, 2²⁰], every one either dead or pushed past 450k. Then I computed C(t) = t·#{T > t}/N:

   | t | 1k | 3k | 10k | 30k | 100k | 200k | 400k |
   |---|---|---|---|---|---|---|---|
   | C(t) | 33.6 | 34.7 | 35.1 | 33.3 | 31.8 | 37.8 | 30.9 |
   | cells | 3,909 | 1,348 | 408 | 129 | 37 | 22 | 9 |

   The values are flat inside their counting noise, and right on top of 375's predicted 34.4–35.7. The law predicts 3.96 cells past 1M and 1.98 past 2M; the data have 3 and 1. The octave maxima land at percentiles 46, 39, 93, 37, 45, 41, 90, 1, ≥57 and 26 for j = 10 … 19. Those look like uniform draws (mean 47%), which is what a 1/t tail does. Records come from lone giants, not from steady octave-by-octave doubling.

---

## P0. Premises

### P0.1 Resume exactness (COMPUTER-ASSISTED; `raw/P0_1_resume_4171.txt`)

The whole build leans on resuming 346's 3.3 GB checkpoint, so the first job was to prove that stop-and-resume changes nothing. On [4171, 4172] I ran the fixed engine straight through to extinction, and separately ran it to a checkpoint at t = 100,097 (a block start, 1,022 pieces), stopped, and resumed from the file.

- The joined step file (t, N, exact 256-bit width at every step, 226,798 lines) has md5 `e9f2d46cdda479a37d8e2a067635f3b2` both ways, which is also the 375 reference for this cell.
- Both end EXTINCT at 226,797 with peak 4,986, and the last-survivor lines are byte-identical.

Then the machine itself handed me two more tests. The container restarted twice during the long runs (around 07:54 and 08:27 UTC), and each time I resumed from whatever checkpoint was on disk. Every overlapping progress line matches exactly across segments:

| cell | t | segment 1 | segment 2 | segment 3 |
|---|---|---|---|---|
| 454000 | 1,310,000 | n = 71,864, W = 7272.926660 | same | same |
| 454000 | 1,320,000 | | n = 68,362, W = 6916.203834 | same |
| 916681 | 550,000 | n = 7,563 | same | |
| 916681 | 800,000 | | n = 10,881, W = 1111.299495 | same |

**ck454 integrity.** 346's checkpoint header reads `W 1200001 64982 83244 128 0`, which is 346's 64,982 pieces at 1,200,001 with peak 83,244, and the engine reported "RESUMED at t=1200001 n=64982".

### P0.2 The light holdouts

The brief listed four lighter holdouts from 346's pass 2 (all alive at 500,000):

| cell | n at 500k (346) | result |
|---|---|---|
| 1003432 | 1,913 | **EXTINCT 553,672**, peak 7,490 |
| 916681 | 6,618 | **EXTINCT 976,254**, peak 20,993 |
| 736825 | 13,899 | **EXTINCT 996,894**, peak 39,216 |
| 638527 | 20,585 | alive at 450,049 (n = 25,262; peak 26,145) when the wall budget ran out; checkpoint on disk |

**1003432 died at T = 553,672 (COMPUTER-ASSISTED; `raw/P0_2_lastxi_1003432_28321digits.txt`, `raw/P0_2_defect_1003432.txt`).** Peak 7,490 pieces. The last survivor pins

ξ = 1003432.276842047329816296957553238755031203374388099943524844241412…

and the two window ends agree to **28,321 digits**. That is exactly what the stretch predicts: a piece alive at step T has width about (8/9)^T, and 553,672 · log₁₀(9/8) = 28,321.

Its integrality defect is **D₀ = −1.574531587273373** (error below 5·10⁻²⁰⁵, itinerary certified for 4,000 steps, closest approach of D_t to an integer 2.15·10⁻⁴ at t = 2,998). So the last survivor of 1003432 is the real shadow of no integer relay start. It's a phantom, like ξ*** and ξ****.

**916681 died at T = 976,254 (COMPUTER-ASSISTED; `raw/P0_2_lastxi_916681_49937digits.txt`, `raw/P0_2_defect_916681.txt`).** Peak 20,993. The last survivor is ξ = 916681.545685931326527580663185269099885025386793233070080779473551…, trusted to 49,937 digits, with **D₀ = −0.068379440290759**. That's the closest to zero of the six defects computed so far (335's ξ***, 376's ξ**** and the four 376 last survivors), but it's still 10²⁰⁰ times its error bar. The closest D_t gets to an integer is 7.76·10⁻⁵, at t = 847.

**736825 died at T = 996,894 (COMPUTER-ASSISTED; `raw/P0_2_lastxi_736825.txt`, `raw/P0_2_defect_736825.txt`).** Peak 39,216. ξ = 736825.907756036599708530950221579808691397957386680553544725230079…, trusted to 50,993 digits, **D₀ = +0.455513247635726**.

**638527** was resumed only as a lane job and was alive at 450,049 when the budget ran out. That's short of 346's 500k, so 376 adds nothing for it beyond reproducing 346's run.

**Why D₀ ≠ 0 every time (HEURISTIC, but worth saying out loud).** A last survivor is wherever the final surviving sliver happens to sit. There's no reason that sliver should contain the real shadow of an integer relay start: that would be a set of measure zero inside a sliver of width 10^(−T/19.5). Every phantom so far confirms the same picture. Long life comes from a lucky *real* digit string, not from an integer hiding in the tube.

---

## E1. The heavyweights

### E1.1 ξ****, the 346 hull of [454000, 454001], is a phantom (COMPUTER-ASSISTED; `raw/E1_defect_xi454_346hull.txt`)

Feeding the 2,226 common hull digits from 346 into the defect machine gives **D₀(ξ****) = −1.277419400879302**, error below 5·10⁻²⁰⁵. The itinerary is certified for 4,000 steps, and the closest D_t gets to an integer before t = 3,600 is 4.08·10⁻⁴ at t = 3,257. Whatever survives longest in 454000, it isn't sitting on an integer relay.

### E1.2 The hull doesn't move (COMPUTER-ASSISTED; `raw/E1_hull_454_t1300097.txt`)

At the 1,300,097 checkpoint (67,632 pieces) the hull of the survivors again agrees with itself to **2,226 digits**, and agrees with 346's 3,006-digit reference string in all 3,006 digits. The leftmost and rightmost survivors at 1.3M are the same two lineage edges as at 1.2M. The hull is pinned by the outermost families, and they've held for 100k steps.

### E1.3 [454000, 454001] past 1.2M (COMPUTER-ASSISTED; `raw/E1_454000_progress.txt`)

The run went through four segments because the container restarted twice and the last segment was killed for memory. All of them resume from exact checkpoints, and all overlapping lines agree (P0.1).

| t | pieces n | total width W | W/n |
|---|---|---|---|
| 1,200,001 (346) | 64,982 | | |
| 1,250,000 | 53,874 | 5448.57 | 0.10113 |
| 1,300,097 (ckpt) | 67,632 | | |
| 1,350,000 | 83,985 | 8519.27 | 0.10144 |
| 1,400,065 (ckpt) | 70,380 | | |
| 1,500,033 (ckpt) | 76,388 | | |
| 1,550,081 (ckpt) | 81,125 | | |
| 1,610,000 | 116,738 | 11812.39 | 0.10119 |
| 1,660,000 | 118,959 | 12063.23 | 0.10141 |
| 1,725,057 (ckpt) | 156,585 | | |
| **1,740,000** | **171,070** | 17380.76 | 0.10160 |

Peak 175,069 before the kill. W/n sits at 0.1012–0.1016 the whole way, right where 375's zero-parameter model puts it (0.10138). Locally this population looks completely ordinary; it is just large, and in a critical process a large population can wander for a long time.

**Why it stopped: memory.** At 171k pieces the engine held 13.5 GB resident (about 79 KB per piece: each piece carries an exact window integer and two age-stamped fractions). The box has 15 GB. So t ≈ 1.74M is a hardware wall for this engine as built, not a time wall. Resuming from the 1,725,057 checkpoint needs either more memory or a leaner piece format (see "What I'd weld next").

**Resume command** (on a machine with ≥ 24 GB):
`OMP_NUM_THREADS=3 RESUME=ck454000_run.txt CKPT=ck454000_run.txt CKEVERY=25000 ./wt 9 3 4 454000 454001 2500000 128 10000`, using the checkpoint that `scripts/job376.sh` maintains (header `W 1725057 156585 156866 128 0`).

### E1.4 975127 and 588685

**975127 died at T = 1,476,946 (COMPUTER-ASSISTED; `raw/E1_lastxi_975127.txt`, `raw/P0_2_defect_975127.txt`).** It started from scratch on one thread. Its peak of 18,572 is the same as 346's, set before 500k, and it then thinned out steadily: 8,963 pieces at 850k, 1,456 at 1.35M, gone at 1,476,946. The last survivor is

ξ = 975127.386244500013054584657013654169686619647715850272415495113415…

trusted to **75,548 digits**. Its defect is **D₀ = +1.628713945709693**, so it's a phantom. This is now the longest certified death in the top octave and the third-longest life recorded on B₃,₂ in [6, 2²⁰], behind 122224 (2,364,280) and the still-living 454000.

**588685** did not get its push. It was queued to run on three threads once 454000 finished, and it started only when 454000 was killed. It reached 200,065 (n = 11,951) on a fresh run before I stopped it at the wall budget. 346's pass 2 still stands: alive at 500,000 with 42,145 pieces, the heaviest population in the octave. It is the next job for a bigger box.

---

## E2. The record ladder against the extreme-value law

### E2.1 The law, from scratch

If one fresh cell lives past t with probability about C/t (the 34/t tail from 346 and 375), and different cells are roughly independent, then the longest life among N cells satisfies

P(max ≤ t) ≈ (1 − C/t)^N ≈ exp(−N·C/t).

Set that to 1/2 and the median of the maximum is **N·C/ln 2**. The maximum grows *linearly* in the number of cells, so every octave should roughly double its record. With C = 34, the three top octaves predict medians of 714k, 1.43M and 2.85M, which are the brief's numbers.

The catch with a 1/t tail is that the maximum is wild. Its percentile exp(−N·C/max) should be uniform on (0, 1) from octave to octave, and a single octave tells you very little. So I tested the law two ways: the octave maxima, and the whole tail at once.

### E2.2 The data

Every fresh cell in [6, 2²⁰]: 116,394 cells from j = 10 up, all exact. Sources:

| range | source | cap |
|---|---|---|
| [6, 32768] | 376 low sweep, 3,640 cells (`raw/E2_low_6_32768.txt`) | 400,000; every cell died |
| (32768, 262144] | 307 sweep, 25,485 cells, plus 122224 at 2,364,280 | every cell died |
| (2¹⁸, 2¹⁹] | 330 sweep, 29,126 cells, plus 454000 | every cell died except 454000 |
| (2¹⁹, 2²⁰] | 346 sweep, 58,255 cells | 500,000, six holdouts pushed here |

### E2.3 Octave maxima (`raw/E2_ladder.txt`)

N is the number of fresh cells in (2^j, 2^(j+1)]. "Median" is the law's median for the octave maximum, 34·N/ln 2. "Pct" is where the observed maximum sits in the law's distribution, exp(−34·N/max).

| j | N | max T | at ξ | median (C = 34) | pct | runner-up |
|---|---|---|---|---|---|---|
| 10 | 114 | 4,964 | 1633 | 5,592 | 46% | 2,200 |
| 11 | 227 | 8,253 | 2848 | 11,135 | 39% | 7,042 |
| 12 | 455 | 226,797 | 4171 | 22,318 | 93% | 99,413 (6637) |
| 13 | 911 | 31,271 | 11461 | 44,686 | 37% | 28,976 |
| 14 | 1,820 | 78,024 | 30100 | 89,274 | 45% | 30,014 |
| 15 | 3,641 | 139,717 | 58909 | 178,597 | 41% | 62,305 |
| 16 | 7,282 | 2,364,280 | 122224 | 357,194 | 90% | 41,347 |
| 17 | 14,563 | 110,271 | 220459 | 714,339 | **1.1%** | 101,965 |
| 18 | 29,127 | ≥ 1,740,000 | 454000 (alive) | 1,428,727 | ≥ 57% | 274,227 |
| 19 | 58,255 | ≥ 1,476,946 | 975127 | 2,857,454 | ≥ 26% | 996,894 (736825) |

j = 19 is a lower bound because 588685 and 638527 are still alive past 450–500k.

**Reading it.** The brief's three predictions were 714k, 1.43M and 2.85M for j = 17, 18, 19.
- **j = 18 hits its median.** 454000 has already passed 1.43M.
- **j = 19 is under it so far,** with two cells still alive.
- **j = 17 is the outlier.** Nothing in 14,563 cells lived past 110k. The law gives that a 1.1% chance.

Is one 1% octave out of ten a problem? The chance that the lowest of ten uniform draws is ≤ 0.011 is 1 − 0.989¹⁰ ≈ 10%. So it's unusual but not alarming, and the tail test below says the octave isn't short of long-lived cells in general. j = 17 simply drew no giant. The lumpiness is the real lesson. With a 1/t tail, an octave's record is either one lone giant (4171, 122224, 454000), hitting the 90s percentiles, or nothing special. The maxima do not double neatly from octave to octave.

### E2.4 The whole tail at once: C(t) is flat (MEASURED)

This is the cleaner test. If P(T > t) = C/t then t·#{T > t}/N should be the same number C at every t. Pooling the 116,394 fresh cells from j = 10 up:

| t | 1k | 3k | 10k | 30k | 100k | 200k | 400k | 1M | 2M |
|---|---|---|---|---|---|---|---|---|---|
| #{T > t} | 3,909 | 1,348 | 408 | 129 | 37 | 22 | 9 | 3 | 1 |
| law (C = 34) | 3,957 | 1,319 | 396 | 132 | 39.6 | 19.8 | 9.9 | 3.96 | 1.98 |
| C(t) | 33.6 | 34.7 | 35.1 | 33.3 | 31.8 | 37.8 | 30.9 | 25.8 | 17.2 |
| counting noise on C(t) | ±0.5 | ±0.9 | ±1.7 | ±2.9 | ±5.2 | ±8.1 | ±10 | ±15 | ±17 |

The last two columns depend on survivors that are still alive (454000 counts past 1M but not yet past 2M), so they are lower bounds.

**Every column agrees with C = 34 to within its own counting noise.** That spans 1k to 2M, more than three decades. The per-octave rows (in the raw file) show the same: C(t) between 30 and 37 wherever an octave has more than about 30 cells past t. The only exceptions are single-giant cells like j = 12 at 100k (one cell, 4171) and j = 16 past 400k (one cell, 122224).

This is the strongest test of the tail law so far. It uses no fitting, and its 34 lands between 375's two derived constants (31.75 from independent digits, 34.4–35.7 with the family's shared digit).

### E2.5 The running record ladder

Records in ξ order (every fresh cell from 13 up):

| record cell | T | cells so far | median of max for that many cells | pct | median wait to beat it |
|---|---|---|---|---|---|
| 13 | 134 | 1 | 49 | 78% | 3 cells |
| 31 | 219 | 3 | 147 | 63% | 4 cells |
| 49 | 281 | 5 | 245 | 55% | 6 cells |
| 94 | 370 | 10 | 491 | 40% | 8 cells |
| 418 | 1,773 | 46 | 2,256 | 41% | 36 cells |
| 670 | 11,876 | 74 | 3,630 | 81% | 242 cells |
| 4171 | 226,797 | 463 | 22,711 | 93% | 4,624 cells (ξ ≈ 45,800) |
| 122224 | 2,364,280 | 13,580 | 666,121 | 82% | 48,200 cells (ξ ≈ 556,000) |

**Where the next record comes from.** With a 1/t tail, the number of further cells needed to beat a record R is roughly geometric with mean R/34. Its median is ln 2 · R/34. For 122224 that's 48,200 cells, or ξ ≈ 556,000. **454000 sits right inside that window,** and it is the only live candidate. 588685 and 638527 come after it in ξ order, are also inside the window, and are also alive.

The law makes a definite prediction here. Before any data, the chance that *no* cell in (122224, 2²⁰] (about 102,900 cells) beats 2,364,280 is exp(−34·102,928/2,364,280) ≈ 23%. Now use what we know. Every cell in that range is already dead short of 2.36M except three. Given survival to t, the law says the chance of reaching 2.36M is t/2.36M:
- 454000, alive at 1.74M: 0.74;
- 588685 and 638527, alive at 500k: 0.21 each.

So the chance that the record falls somewhere in [6, 2²⁰] is 1 − 0.26·0.79·0.79 ≈ **84% (HEURISTIC: it assumes the 1/t tail holds for each cell separately)**. Most of that rides on 454000.

---

## Controls (`raw/CTRL376.txt`, `raw/CTRL_harness_seam.txt`)

| control | must show | result |
|---|---|---|
| ξ = 0 ghost, cell [0, 1] | refused | **GHOST REFUSED, exit 7** |
| [5, 6] on B₃,₂ | dies at 33 | **EXTINCT 33, peak 2** |
| C2 lockstep (3, 2, 1) | constant N | [4, 8]: N = 4, W = 4/3; [5, 6]: N = 1, W = 1/3; [8, 16]: N = 8, W = 8/3; all constant to t = 2,000 |
| resume exactness | identical | md5-identical on 4171, plus three-segment agreement on 454000 and two on 916681 |
| `blindspot_harness.py --selftest` | pass | **SELFTEST PASSED** |
| `universal_seam.py --verify` | 45/45 | **VERIFY PASSED: 45 of 45** |

---

## Harness files

`harness294/MASTER_BRIEF_278_376.md` is new (written by `scripts/mkbrief376.py` from the 370 brief plus bullets, benchmark rows, a 371–376 tally and location rows; the 370 brief is unchanged). `harness294/BLINDSPOT_CHALLENGE.md` has a "Sync note, Build 376" appended after the 370 note. `blindspot_harness.py --selftest` passes, and `universal_seam.py --verify` passes 45 of 45.

---

## Status ledger

| Result | Tag |
|---|---|
| Stop-and-resume is exact: md5-identical 226,798-line step file on [4171, 4172]; three restart segments on 454000 and two on 916681 agree line for line | **COMPUTER-ASSISTED** |
| [454000, 454001] alive at t = 1,740,000 with 171,070 pieces (peak 175,069); stopped by the 15 GB memory ceiling; checkpoint at 1,725,057 | **COMPUTER-ASSISTED** |
| 454000 hull pins the same 2,226 digits at 1,200,001, 1,300,097 and 1,725,057, matching all 3,006 digits of 346's reference | **COMPUTER-ASSISTED** |
| D₀(ξ****) = −1.277419400879302 (error < 5·10⁻²⁰⁵): ξ**** is not the shadow of an integer relay | **COMPUTER-ASSISTED** |
| 1003432 dies at 553,672; 916681 at 976,254; 736825 at 996,894; 975127 at 1,476,946; last survivors pinned to 28,321 / 49,937 / 50,993 / 75,548 digits | **COMPUTER-ASSISTED** |
| D₀ of the four last survivors: −1.5745, −0.0684, +0.4555, +1.6287 (all phantoms) | **COMPUTER-ASSISTED** |
| Trusted digits of a last survivor = T·log₁₀(9/8) to the digit | **COMPUTER-ASSISTED** (four cells); the width law itself is **PROVED** (stretch by 9/8 per step) |
| Every fresh cell in [6, 32768] dies before 400k (3,640 cells); octave maxima for j = 3 … 19 | **COMPUTER-ASSISTED** |
| Pooled C(t) = t·#{T > t}/N flat at 31.8–37.8 for 1k ≤ t ≤ 400k, matching C = 34 within counting noise; 3 cells past 1M (law 3.96), 1 past 2M (law 1.98) | **MEASURED** |
| Octave maxima percentiles look uniform (mean 47%); j = 17 at 1.1% | **MEASURED** |
| Extreme-value law P(max ≤ t) = exp(−N·C/t) for independent cells | **HEURISTIC** (independence between cells assumed) |
| 84% chance the 2,364,280 record falls inside [6, 2²⁰] | **HEURISTIC** |
| Every certified last survivor is a phantom, so long life is a real-digit effect | **HEURISTIC** (four out of four, plus ξ*** and ξ****) |
| Whether any fresh cell lives forever | **OPEN** |

## Audit 269 table (Build 376)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | Resume exactness under real machine restarts; the memory wall of the window engine (≈ 79 KB per piece) is now a documented limit. |
| **B** (heights and size) | none new |
| **C** (statistics) | C(t) flat at ≈ 34 from t = 1k to 2M across 116,394 fresh cells; octave maxima follow the extreme-value law (uniform percentiles); record-ladder waiting times (MEASURED / HEURISTIC). |
| **D** (finite window) | Four holdouts certified dead with 28k–75k-digit last survivors and nonzero defects. 454000 is alive at 1.74M with an unmoved 2,226-digit hull, and every fresh cell in [6, 32768] dies before 400k (COMPUTER-ASSISTED). |
| **Closure axis** | ξ = 0 refused; C2 constant; [5, 6] → 33. |
| **Empty cell** | **Still empty.** Every long life checked to its end is a phantom, and every statistic agrees with a critical process in which each cell dies with probability one. But that is a statement about the ensemble. 454000 is alive, growing and unexplained at 1.74M, and nothing here rules out one exceptional ξ. |

## Standing benchmarks after 376

| Benchmark | Before | Now |
|---|---|---|
| [454000, 454001] | alive at 1,200,001 (64,982 pieces, peak 83,244) | **alive at 1,740,000** (171,070 pieces, peak 175,069); memory-bound, checkpoint at 1,725,057 |
| 454000 hull | 2,226 digits at 1,200,001 | **same 2,226 digits at 1,725,057**; D₀(ξ****) = −1.2774, so it's a phantom |
| Longest certified death in (2¹⁹, 2²⁰] | none past 500k | **975127 at 1,476,946** (75,548-digit last survivor, D₀ = +1.6287) |
| Light holdouts | 6 alive at 500k | 1003432, 916681, 736825 and 975127 dead; 588685 and 638527 alive at ≥ 500k |
| Tail constant on real cells | C ≈ 34 from per-octave plateaus | **C(t) = 33.6, 34.7, 35.1, 33.3, 31.8, 37.8, 30.9 at t = 1k … 400k, pooled over 116,394 cells** |
| Record | 122224 at 2,364,280 | unchanged; 454000 is 74% of the way there |
| Wall break | No | **No** |

## What I'd weld next

- **A lean piece format for 454000.** The engine stores each piece as an exact window integer plus two age-stamped fractions, about 79 KB a piece, so 171k pieces filled 13.5 GB. Most of a piece's limbs are shared with its siblings, because a family shares its high digits. Storing pieces as offsets from a family root, or spilling cold families to disk, should cut that by an order of magnitude and let 454000 run to 2.5M on this box. That run would settle the record question.
- **Push 588685 from a 500k checkpoint.** 346 didn't keep one, so it has to be rerun from zero: about 500k steps with 40k pieces, roughly an hour on three threads before any new ground.
- **Why j = 17 drew no giant.** Look at the top 20 cells of (2¹⁷, 2¹⁸] and check whether their lineages share a digit pattern with 4171, 122224 and 454000 near birth. If giants are seeded by a recognisable early itinerary, the record ladder becomes predictable, not just statistical.
- **Use the hull as a microscope.** 454000's outermost lineages have held since 1.2M. Follow those two edge families on their own (they are tiny compared with the whole population) and measure how close each comes to dying per step. That's a cheap way to watch the boundary of a giant without carrying 171k interior pieces.
