# Build 620: n = 78, the even rung. Eight units are dead, ten units reach, and nine stay OPEN

**Short version.** 598 ended with a hunch. If dips in w_min(2ⁿ) live anywhere, they live at even n, because 2ⁿ − 1 is divisible by 3 exactly when n is even, so every unit gets a free factor of 3 to share. n = 77 is odd, so I skipped it and went straight to n = 78. The engine is 598's, byte for byte, run on 2 contended threads.

- **Eight units: REFUTED.** All 147 first terms were dug to the bottom, for 2,570,278,795 nodes in 1,443 s. No eight units of the form 2^a·3^b add up to 2⁷⁸ − 1, so w_min(2⁷⁸) ≥ 10. (COMPUTER-ASSISTED)
- **Ten units: WITNESS**, found in 7,435 nodes and re-summed exactly in big integers:
  2⁷⁸ = 1 + 2¹³3⁴¹ + 2⁴³3¹⁸ + 3⁴¹ + 2³3³⁵ + 2²⁶3¹⁷ + 2²3²⁵ + 2²¹3¹³ + 2²⁶3² + 2⁵3¹¹ + 2³3³.
  So w_min(2⁷⁸) ≤ 11. (PROVED: one line of exact arithmetic)
- **Nine units: OPEN.** The 2,000 s cap fell while the engine was still inside the top first terms, the expensive end of the list. It used 4.87 billion nodes and finished 0 of 155 first terms. Nothing was found, but nothing is certified either.

So w_min(2⁷⁸) is 10 or 11. A 10 would be the third dip, after 70 and 72; an 11 kills the even-n hunch for good past 72.

Folder: `unitdip78_620/`. Read-only deps:
- `unitdip76_598/` (engine `wmin598.c`)
- `reposync411/` and `harness294/`

C ran only in `/tmp/b620_w` and `/tmp/b620_verify` (both deleted). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/wmin620.c` | 598's `wmin598.c`, byte-identical. Run as `wmin 78 8 10 16 8 1 2000`. |
| `scripts/verify620.py` | Verifier. |
| `raw/run_n78.txt` | Engine output: setup, the k = 8 REFUTED line, the k = 9 CAPPED line, the k = 10 witness. |
| `raw/ledger_n78.txt` | One `TASK 78 8 i nodes` line per finished eight-unit first term (147 lines). This file is the certificate. A later run resumes from it, so the nine-unit dig can pick up where this one stopped. |
| `raw/D78.json` | Status per k, written by the verifier. |

## Why n = 78 costs more than 76

At n = 76, the eight-unit refutation took 1.97 billion nodes. At 78 it takes 2.57 billion, so the unit count went up by 2.6% per step (1,983 units now) and the tree grew by about 14% per step. The cost table also has fewer one-term residues to cut with (866 cheap residues out of 4.3·10⁸ cells). The nine-unit dig at 76 cost 1.25·10¹¹ nodes. At this growth, 78 should need about 1.6·10¹¹, which is 30–60 contended CPU-hours on this box. That's why nine units is a separate long job, not something to squeeze into one build. (MEASURED / HEURISTIC estimate)

## What the verifier checks

- `wmin620.c` is byte-identical to 598's engine.
- The eight-unit ledger covers first terms ⌈(2⁷⁸ − 1)/8⌉ up, exactly once each. The unit list and the first-term range are recomputed in fresh Python. The ledger's node sum equals the REFUTED line's count.
- The nine-unit status is honestly OPEN: a CAPPED line, and a ledger that doesn't cover every first term.
- The ten-unit witness re-sums in Python big integers to exactly 2⁷⁸.
- **Live:** a fresh compile re-digs the cheapest eight-unit first term on its own (every other one marked done in a scratch ledger). It must come back REFUTED with exactly its ledger node count.
- Planted faults:
  - a ledger line deleted: the status is no longer REFUTED;
  - a ledger line duplicated: caught;
  - a witness term nudged from 2^a to 2^(a+1): no longer sums to 2⁷⁸.

## The dip table now

| n | 69 | 70 | 71 | 72 | 73 | 74 | 75 | 76 | 77 | 78 |
|---|---|---|---|---|---|---|---|---|---|---|
| w_min(2ⁿ) | 11 | **10** | 11 | 10 | 11 | 11 | 11 | 11 | ? | **10 or 11** |

## Honest tag table

| claim | status |
|---|---|
| eight units can't sum to 2⁷⁸ − 1 (so w_min(2⁷⁸) ≥ 10) | COMPUTER-ASSISTED (exhaustive ledger) |
| ten-unit witness at n = 78 (so w_min(2⁷⁸) ≤ 11) | PROVED (exact arithmetic) |
| nine units at n = 78, so whether 78 is a dip | OPEN (0 of 155 first terms finished) |
| n = 77 | OPEN (not run) |
| even n is where dips live | HEURISTIC, still standing only because 78 is undecided |
| 6/7 | not claimed |
