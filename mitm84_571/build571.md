# Build 571: the window to y < 2^167, and two new rungs

**Short version: the same K0 = 68 cube join, opened up to W < 2^165 (y < 2^167), lists every start with free run 68 or more in that window. There are 2,147,462,591 of them, within 0.001% of 2^31, which is exactly what one-in-four per step predicts. 0 failed re-checks. Below 2^164 it reproduces Build 570's 65,060 corners with free run ≥ 74 integer for integer, and below 2^161 the 561 list. The ladder gains two rungs: **m_82 = 51406196110070767076770306265609019045852808910587** (log2 165.136) and **m_83 = 117598356414881206494106421505722877262546725046263** (log2 166.330). There is no start with free run 84 below 2^167, so m_84 > 2^167. On the universal ceiling: **C(55) = 81 and R_max(55) = 26**, so R_max has held at 26 for three shells running.**

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `mitm84_571/`. Read-only deps: `mitm82_570/` (its engine, driver and corner list), `blockjump561/`, `reposync411/`, `harness294/`. Nothing outside this folder was written. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, C ran only in `/tmp/b571_w`, and nothing was committed.

| file | what it does |
|---|---|
| `scripts/mitm571.c` | Copy of `mitm570.c`, recompiled in `/tmp/b571_w`. |
| `scripts/ladder571.py` | Copy of `ladder570.py`: 16 checkpointed ranges, every returned corner re-checked in big integers. |
| `scripts/p571.py` | `p570.py` adapted: cross-checks against 570 and 561, records from K = 74, C(e) and R_max(e) for e = 54, 55. |
| `scripts/verify571.py` | Fresh-code verifier. |
| `raw/window_fr74.json.gz` | All 524,208 starts y < 2^167 with free run ≥ 74. |
| `raw/ladder165.log` | Per-range wall time, output hash and histogram. |

---

## A0. The run (COMPUTER-ASSISTED)

The cut is the same as 570: n = 201 bits, high half 2^30, low half 2^37 in 4,096 chunks run as 16 ranges. Only the window bound changed, to W < 2^165. Because the engine filters inside the join, only corners with free run ≥ 74 were handed back (DEEP = 74). Every corner still lands in the histogram. Each range took about 228 s. The wall hit after 13 ranges, and the resume slice ran the last 3. Total about 62 minutes.

| free run | 68 | 70 | 72 | 74 | 76 | 78 | 79 | 80 | 81 | 82 | 83 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| starts below 2^167 | 1,610,626,573 | 100,640,094 | 6,290,461 | 392,800 | 24,601 | 1,555 | 390 | 82 | 14 | 3 | 1 |

Rung ratios from 68 to 78: 4.000, 4.001, 4.000, 4.000, 4.002, 4.001, 3.983, 4.008, 3.999, 3.956. Above that, the counts are too small for the ratio to mean much. The total, 2,147,462,591, against 2^31 = 2,147,483,648, is the cleanest headcount yet of the one-in-four law. The reason is one line: a start has free run ≥ 1 exactly when y ≡ 3 mod 4 (one in four), and each further step survives one time in four, so a share 4^(−68) = 2^(−136) of all starts has free run ≥ 68. That gives 2^167 · 2^(−136) = 2^31, and the window delivers it to five decimal places.

## A1–A2. Checks (COMPUTER-ASSISTED)

- 0 of 524,208 corners failed the driver's big-integer re-check. The verifier re-checks all of them again with its own code: exact free run, cube membership of the mask, W-chart word = mask.
- **Against 570, y < 2^164:** 65,060 = 65,060 corners with free run ≥ 74, the same integers. The verifier recounts this independently.
- **Against 561, y < 2^161:** 8,127 = 8,127, the same integers.

## A3. The ladder (COMPUTER-ASSISTED)

| K | m_K | log2 | gap from previous |
|---|---|---|---|
| 79 | 570406097452873351190171963131646762931478509563 | 158.643 | |
| 80 | 2106999183731452544743782705174244712667483734007 | 160.528 | 1.89 |
| 81 | 9222966878337159340410297996690885118510250129403 | 162.658 | 2.13 |
| **82** | **51406196110070767076770306265609019045852808910587** | **165.136** | 2.48 |
| **83** | **117598356414881206494106421505722877262546725046263** | **166.330** | 1.19 |
| 84 | none below 2^167 | > 167 | |

m_74 through m_81 re-derive the archive. log2 m_83 / 83 = 2.004. From m_79 to m_83 the ladder climbed 7.69 bits over 4 rungs, 1.92 bits per rung. Two bits per rung is the expected price, since each extra step of free run is a one-in-four event.

## A4. C(e) and R_max(e) (COMPUTER-ASSISTED)

- C(54) = 80 and R_max(54) = 26 re-derive 570.
- **C(55) = 81**: the largest free run of any y < 2^165. m_82 is just above 2^165.
- **R_max(55) = 81 − 55 = 26**, reached by m_81 in the shell [2^162, 2^165).

The R_max tail now reads 50 → 24, 51 → 24, 52 → 26, 53 → 26, 54 → 26, **55 → 26**. The paid-injection support has stopped climbing for four shells. That is MEASURED, not a trend I can prove. The one-in-four law says R_max should creep up by about one every couple of shells, so a plateau this long is mildly lucky.

## Where it broke

- m_84 isn't inside 2^167. At 2 bits per rung it should sit near 2^168–2^169, one window doubling away. The next push (W < 2^168) would cost the same 62 minutes, because only the window bound changes.
- The corner list at DEEP = 74 is 33 MB compressed. One more window doubling would want DEEP = 76.

## Honest tag table

| claim | status |
|---|---|
| complete count of y < 2^167 with free run ≥ 68 (histogram) and list with free run ≥ 74 (re-checked integers) | COMPUTER-ASSISTED |
| agreement with 570 on y < 2^164 and 561 on y < 2^161 | COMPUTER-ASSISTED |
| m_82, m_83 values; m_84 > 2^167 | COMPUTER-ASSISTED |
| C(55) = 81, R_max(55) = 26 | COMPUTER-ASSISTED |
| total ≈ 2^31 and rung ratio 4 | MEASURED |
| 6/7 | not claimed |
