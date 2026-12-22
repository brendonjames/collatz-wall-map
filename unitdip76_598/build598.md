# Build 598: no third dip. Nine units can't make 2ⁿ − 1 at n = 74, 75 or 76, so w_min(2ⁿ) = 11 at all three

**Short version.** 586 left three nine-unit searches capped halfway: 30 of 147 first terms dug at n = 74, 41 of 149 at n = 75, 17 of 151 at n = 76. I resumed all three from 586's own ledgers with 586's engine, byte for byte, and dug every remaining first term to the bottom. **All three came back REFUTED.** Nine units of the form 2^a·3^b never add up to 2ⁿ − 1 at n = 74, 75 or 76. 586 already had a ten-unit witness at each n (so w_min ≤ 11) and eight units refuted at each n. So **w_min(2⁷⁴) = w_min(2⁷⁵) = w_min(2⁷⁶) = 11** (COMPUTER-ASSISTED). The brief was hunting a third dip (11 → 10 like the one at 69 → 70). It isn't in 73..76.

No 6/7 claim. Verifier: `raw/verify.txt` (0 FAIL).

Folder: `unitdip76_598/`. Read-only deps: `unitmin75_586/` (engine `wmin586.c`, ledgers `E1_n74_tasks.txt` … `E1_n76_tasks.txt`, the witness file `E1_n73_76.txt`), `reposync411/`, `harness294/`. The engine copy `scripts/wmin598.c` is byte-identical to 586's. It was compiled and run only in `/tmp/b598_w` and `/tmp/b598_verify` (both deleted). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

## What the search is (from scratch)

w_min(2ⁿ) is the least number of terms 2^a·3^b (a "unit") whose sum is 2ⁿ, with 1 = 2⁰3⁰ always one of them. So "w_min = 11" means 2ⁿ − 1 is a sum of ten units but not of nine (or fewer). The engine picks the units largest first. The first (largest) term has to be at least (2ⁿ − 1)/9, which is what the "first terms" are: at n = 76 there are 151 candidates for it. Each first term's subtree is dug depth-first with two pruning tables: a residue table mod 2¹⁶·3⁸ = 429,981,696 that says how many units each residue class needs at least, and the plain size bound. A first term whose subtree finishes with no solution gets one line in the ledger, `TASK n k i nodes`. A resume reads the ledger and skips every first term already on it.

That's why a capped run isn't wasted: the ledger is the certificate, one line per first term, and a run is REFUTED only when the ledger has every first term exactly once.

## The runs (COMPUTER-ASSISTED)

| n | first terms | carried from 586 | dug here | nodes in the ledger | runs here | verdict |
|---|---|---|---|---|---|---|
| 74 | 147 | 30 | 117 | 110,529,566,485 | one run, 3,469 s on 2 threads | **REFUTED** |
| 75 | 149 | 41 | 108 | 96,500,820,445 | one run, 2,233 s on 2 threads | **REFUTED** |
| 76 | 151 | 17 | 134 | 124,552,286,361 | capped at 7,200 s with 74 done, then resumed: 613 s | **REFUTED** |

All runs shared the box with Builds 596, 597 and 599, so the times are wall times on 2 contended threads, not a benchmark. n = 76 shows the resume working twice: 586's 17, then my first run's 57 more (it hit its 2-hour cap), then the last 77 in ten minutes. The expensive first terms are the big ones at the top; the bottom of the list goes fast.

Per first term the cost runs from 7 nodes (the smallest first terms, which the size bound kills almost at once) to about 2 billion.

## What the verifier checks

- `wmin598.c` is byte-identical to 586's `wmin586.c`.
- Each of my ledgers starts with 586's ledger byte for byte and only appends.
- Eight units stay refuted at each n: the 8-unit part of the ledger covers every first term once.
- 586's ten-unit witness at each n re-sums in Python big integers to exactly 2ⁿ.
- For each n, the nine-unit ledger covers every first term from ⌈(2ⁿ − 1)/9⌉ up, exactly once, with no duplicates; the final run says REFUTED; it resumed at least 586's first terms; and the node sum of the whole ledger equals that run's own count plus its resumed count. (The unit list and the first-term range are recomputed in fresh Python, not read from the engine.)
- **Live:** it recompiles the engine and re-digs the cheapest first term at n = 74 on its own (every other first term marked done in a scratch ledger). It must come back REFUTED with exactly the ledger's node count, because the dig is deterministic.
- Planted faults: a first term deleted from the n = 74 ledger, a corrupted n = 75 ledger index, a witness term nudged from 2^a to 2^(a+1). Each must flip its check.

## The dip table now

| n | 69 | 70 | 71 | 72 | 73 | 74 | 75 | 76 |
|---|---|---|---|---|---|---|---|---|
| w_min(2ⁿ) | 11 | **10** | 11 | 10 | 11 | **11** | **11** | **11** |

(65–72 from 547 and 585, 73 from 586, 74–76 from this build.) The dips at 70 and 72 stay the only ones in the window. The pattern so far is 10s with odd n turning into 11s from 69 on, and the even n = 70, 72 dipping back to 10. My hunch is that even n is where the dips live (2ⁿ − 1 is divisible by 3 exactly when n is even, which hands the units a free factor of 3), so the next place worth digging would be n = 78. But 74 and 76 are even and still came back 11, so the hunch already has two strikes against it. That's a HEURISTIC, nothing proved.

## Honest tag table

| claim | status |
|---|---|
| nine units can't sum to 2⁷⁴ − 1, 2⁷⁵ − 1, 2⁷⁶ − 1 | COMPUTER-ASSISTED (exhaustive, ledgers resumed from 586) |
| ten-unit witnesses at n = 74, 75, 76 (from 586, re-summed) | PROVED (exact arithmetic) |
| w_min(2⁷⁴) = w_min(2⁷⁵) = w_min(2⁷⁶) = 11 | COMPUTER-ASSISTED |
| no third dip in n = 73..76 | COMPUTER-ASSISTED |
| even n is where dips live | HEURISTIC (two strikes against it here) |
| w_min(2ⁿ) for n ≥ 77 | OPEN |
| 6/7 | not claimed |
