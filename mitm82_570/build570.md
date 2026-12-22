# Build 570: the meet-in-the-middle window to y < 2^164

**Short version: every start y < 2^164 with free run 68 or more is now listed, exhaustively. The search was the W-chart cube join, cut at K0 = 68, over W < 2^162. It found 268,426,449 such starts and 0 failed big-integer re-checks. Below 2^161 it reproduces the 561 window integer for integer: 130,946 out of 130,946 corners with free run ≥ 72. The ladder grew one rung. **m_81 = 9222966878337159340410297996690885118510250129403** (log2 162.658), and it is the first start with free run 81. There is no start with free run 82 below 2^164, so m_82 > 2^164. On the universal ceiling: **C(54) = 80 and R_max(54) = 26**. So R_max has now sat at 26 for two shells in a row.**

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `mitm82_570/`. Read-only deps: `blockjump561/` (its engine lineage and the cross-check list `big69_deep72.json.gz`), `reposync411/`, `harness294/`. Nothing outside this folder was written. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, C ran only in `/tmp/b570_w`, and nothing was committed.

| file | what it does |
|---|---|
| `scripts/mitm570.c` | The 561 join engine plus an in-engine W-chart free-run filter. Corners with free run ≥ DEEP are kept, and every corner goes into a histogram. Also a ghost counter and a low-chunk range, so the search splits into independent checkpoints. |
| `scripts/ladder570.py` | Driver. Runs 16 low-chunk ranges, each saved as soon as it finishes. Re-checks every returned corner in big integers (inside the window, cube membership of its mask, W-chart word = mask, free run of y = 4W − 5). Merges the ranges. |
| `scripts/p570.py` | Analysis: archive slice, 561 cross-check, records, C(e), R_max(e). Writes `raw/A.txt`, `raw/A.json`. |
| `scripts/verify570.py` | Fresh-code verifier. |
| `raw/window_fr74.json.gz` | All 65,060 starts y < 2^164 with free run ≥ 74 (W, y, mask, free run). |
| `raw/ladder162.log` | Per-range wall time, output hash and histogram line. |

---

## A0. The run (COMPUTER-ASSISTED)

The cube is cut at K0 = 68, so n = 201 bits. The high half is 2^30 entries, about 9 GB. The low half is 2^37, split into 4,096 chunks, run as 16 ranges of 256 chunks. Each range took 223–239 s on 4 cores. The 45-minute wall hit after 13 ranges. The driver wrote a `WALL` line, and a resume slice finished the last 3 ranges without repeating anything. Total about 61 minutes.

The y-window is 2^164, which holds the whole e = 54 shell, because 8^54 = 2^162.

| free run | 68 | 69 | 70 | 71 | 72 | 73 | 74 | 75 | 76 | 77 | 78 | 79 | 80 | 81 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| starts below 2^164 | 201,322,558 | 50,335,904 | 12,575,762 | 3,144,166 | 786,314 | 196,685 | 48,552 | 12,440 | 3,039 | 766 | 195 | 54 | 12 | 2 |

That's the one-in-four law again, rung by rung: the ratios from 68 up are 4.000, 4.003, 4.000, 3.999, 3.998, 4.051, 3.903, 4.093, and only the top rungs get noisy as the counts get small. It is the cleanest version of the 1/4 survival rate yet: 268 million starts and no drift.

## A1–A2. Checks (COMPUTER-ASSISTED)

- 0 of 1,048,059 corners with free run ≥ 72 failed the driver's big-integer re-check.
- The 65,060 corners with free run ≥ 74 were checked again in the verifier with separate code: exact free run, cube membership of the mask, and W-chart word = mask.
- **Slice y < 2^161 against 561: 130,946 = 130,946, the same integers.** That was a different cut (K0 = 69 vs 68), a different engine build and a different day, and it gave the same set. The verifier also recounts the free run ≥ 74 part independently.

## A3. The ladder (COMPUTER-ASSISTED)

| K | m_K | log2 |
|---|---|---|
| 72 | 8449389247459291323266991217345804193846807 | 142.600 |
| 73 = 74 | 459439690290667098762624597509785517104979479 | 148.365 |
| 75 | 2438809037556692686299551550812367980874979067 | 150.773 |
| 76 | 40678626095601186589256987226355162186771011095 | 154.833 |
| 77 = 78 | 46815790096987760337188395144690787746364352759 | 155.036 |
| 79 | 570406097452873351190171963131646762931478509563 | 158.643 |
| 80 | 2106999183731452544743782705174244712667483734007 | 160.528 |
| **81** | **9222966878337159340410297996690885118510250129403** | **162.658** |
| 82 | none below 2^164 | > 164 |

m_72 through m_80 re-derive the archive values. m_81 is new. It cost 2.13 bits over m_80, right on the 2-bits-per-rung line: log2 m_81 / 81 = 2.008. Exactly 2 starts below 2^164 reach 81, and none reaches 82. So m_82 is pushed to 571.

## A4. C(54) and R_max(54) (COMPUTER-ASSISTED)

- C(53) = 79 and R_max(53) = 26 re-derive the 561 values.
- **C(54) = 80**: the largest free run of any y < 2^162. m_81 sits just above 2^162.
- **R_max(54) = 80 − 54 = 26**: the largest free run inside the shell [2^159, 2^162) is 80, and it is reached by m_80 itself.

These maxima are exact, because the window lists every start with free run ≥ 68 and both maxima are far above 68. The R_max tail now reads 50 → 24, 51 → 24, 52 → 26, 53 → 26, **54 → 26**.

## Where it broke

m_82 isn't below 2^164. That's not a failure, just a bound, but it means the brief's "m_81, m_82" is half done here. The other half goes to 571's 2^167 window.

## Honest tag table

| claim | status |
|---|---|
| complete list of y < 2^164 with free run ≥ 68 (histogram), and ≥ 72 (integers, re-checked) | COMPUTER-ASSISTED |
| agreement with 561 on y < 2^161 | COMPUTER-ASSISTED |
| m_81 value; m_82 > 2^164 | COMPUTER-ASSISTED |
| C(54) = 80, R_max(54) = 26 | COMPUTER-ASSISTED |
| one-in-four per rung, 2 bits per record | MEASURED |
| 6/7 | not claimed |
