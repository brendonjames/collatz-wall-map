# Build 547: nine units can't make 2^69 − 1. w_min(2^69) = 11, so the dip at n = 70 is certified, and w_min = 10 at n = 65–68, 70 and 72

Folder: `dip70_72_547/`. Contents: `scripts/`, `raw/` and this file.

**Read-only deps used:** `dip70close_531/` (`wmin531.c`, the base of the engine), `dbnsdip490/` (its 9-unit witnesses and the 461/490 lineage), `reposync411/` and `harness294/`. Binaries were compiled in `/tmp`. Nothing outside this folder was written.

| file | what it is |
|---|---|
| `scripts/wmin547.c` | 531's exact engine plus three marked changes (task log, resume, second table off) and a bitset breadth-first table builder. |
| `scripts/run547.sh`, `scripts/run547b.sh` | The exact command lines that produced every raw file. |
| `scripts/verify547.py` | 19 checks. Writes `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`. |
| `raw/P0_table_regression.txt` | Queue builder vs bitset builder, same checksum, and the table sizes. |
| `raw/P0_bench_n69_k8.txt` | The same refutation on three table sizes. |
| `raw/P0_regression.txt`, `raw/P0_lethal.txt` | The archived outcomes at n = 53, 61–64, and the unsound-table control. |
| `raw/E1_n69_k9.txt`, `raw/E1_n69_k9_tasks.txt`, `raw/E1_n69_k10_witness.txt` | The nine-unit refutation at n = 69, its per-first-term ledger, and the ten-unit witness. |
| `raw/E2_k8_refutations.txt` | Eight units refuted at n = 65, 66, 67, 68, 70, 72, each with its nine-unit witness. |
| `raw/E2_n71_k9.txt`, `raw/E2_n71_k9_tasks.txt` | The n = 71 nine-unit attempt (see below). |

---

## The picture

We're writing 2ⁿ − 1 as a sum of k terms 2^a·3^b (call them units) and asking for the smallest k. Then w_min(2ⁿ) = k + 1, because the "+1" closes 2ⁿ − 1 back up to 2ⁿ. A **dip** is a place where w_min goes *down* as n goes up. Earlier builds found a 9-unit witness at n = 70 but could only say 9 ≤ units ≤ 10 at n = 69. If 9 units are impossible at 69, then 69 needs 10 and 70 needs only 9: a real dip.

The engine is a depth-first search with one big pruning trick. Every node has a remainder R still to be written, and a table says the fewest nonzero units that can hit R modulo M = 2^A·3^B. If that's more than the units we have left, the whole branch is dead. A REFUTED verdict means every branch was walked or cut by that sound table. A WITNESS is an actual sum that we re-add in big integers.

## P0: a bigger table, built 40× faster

The queue asked for a 2¹⁵·3⁸ table (215 M entries). I went one step bigger, to 2¹⁶·3⁸ = 429,981,696 entries, because the build turned out to be cheap once the builder was fixed.

**The builder.** 531 built the table with a plain queue, one residue at a time. I rebuilt it as a bitset sweep: the frontier at cost c is a bitset, and each unit u shifts and ORs it into the cost-(c+1) set. Same breadth-first layers, much better memory traffic.

| table | queue builder | bitset builder | same table? |
|---|---|---|---|
| 2¹²·3⁶ at n = 53 | 1.8 s | 0.2 s | fnv64 f884505304b24c1f both |
| 2¹²·3⁶ at n = 69 | 2.6 s | 0.2 s | fnv64 1371acd5bab4d260 both |
| 2¹⁴·3⁷ at n = 69 | 120.3 s | 3.1 s | fnv64 6fc83e1137cf45e7 both |
| 2¹⁵·3⁸ | — | 46 s | cost histogram 1:737 2:192,322 3:17,977,167 4:184,003,424 5:12,817,197 |
| 2¹⁶·3⁸ | — | 100 s | cost histogram 1:770 2:217,679 3:23,888,637 4:351,389,261 5:54,485,348 |

(COMPUTER-ASSISTED; the 39× speedup at 2¹⁴·3⁷ is MEASURED.)

**What the bigger table buys** on the same job, eight units at n = 69:

| table | nodes | wall |
|---|---|---|
| 2¹⁴·3⁷ (531's) | 1,379,211,920, exactly 531's count | 90.7 s (contended) |
| 2¹⁵·3⁸ | 928,368,405 | 22.6 s |
| 2¹⁶·3⁸ | 720,024,398 | 14.9 s |

So the queue's 215 MB table cuts the tree by a third, and one more doubling cuts another fifth. (MEASURED)

**Regression with the big table:** n = 53, 61, 62, 63, 64 give exactly the archived outcomes (7|8, 8|9, 7|8, 8|9, 8|9 = refuted | witness), and every witness re-adds to 2ⁿ in big integers. **Lethal control:** raise every nonzero table cost by one, which makes the table unsound, and the engine "refutes" 8 units at n = 53, where a witness exists. The table really is what's doing the cutting, and an unsound one gets caught. (COMPUTER-ASSISTED)

## E1: nine units at n = 69, REFUTED

```
n 69 k 9 REFUTED nodes 45233502874  cutM1 43719589168  (1571.2 s)
```

That's 45.2 billion nodes, 96.7% of them cut by the table, in 26 minutes on a shared 4-core box. The task ledger lists **137 first terms**, each searched to the end, and their node counts add up to the total exactly. Since each first term is logged only when its whole subtree is done, the ledger is also a restart point: a crash halfway would have kept every finished first term. (COMPUTER-ASSISTED)

With the ten-unit witness at n = 69 (re-added in big integers), that gives:

> **w_min(2^69) = 11 exactly** (COMPUTER-ASSISTED), and with the nine-unit witness at n = 70, **w_min(2^70) = 10**. The dip 11 → 10 at n = 69 → 70 is certified.

## E2: w_min = 10 at n = 65, 66, 67, 68, 70, 72

| n | 8 units | wall | 9-unit witness |
|---|---|---|---|
| 65 | REFUTED (649,744,718 nodes) | 20.6 s | yes |
| 66 | REFUTED (1,015,662,221) | 115.5 s | yes |
| 67 | REFUTED (816,291,238) | 26.5 s | yes |
| 68 | REFUTED (948,307,791) | 59.7 s | yes |
| 70 | REFUTED (1,366,095,402) | 89.7 s | yes |
| 72 | REFUTED (1,693,626,006) | 557.9 s | yes |

Every witness re-adds to 2ⁿ in big integers. So **w_min(2ⁿ) = 10 for n = 65, 66, 67, 68, 70, 72.** (COMPUTER-ASSISTED; walls are MEASURED on a box running three other builds.)

**n = 71, nine units: OPEN, and resumable.** The run hit its 2,400 s cap after 55.1 billion nodes with **56 first terms finished** and logged in `raw/E2_n71_k9_tasks.txt` (n = 69 needed 137 in all, so this is likely somewhat under half). A restart with the same task log skips those 56 and carries on; the REFUTED line only prints once every first term is logged. The same run found a **ten-unit witness** at n = 71 (re-added in big integers), so w_min(2^71) ≤ 11. (CAPPED run: MEASURED; the witness: COMPUTER-ASSISTED)

## So the w_min line from 64 to 72 reads

| n | 64 | 65 | 66 | 67 | 68 | 69 | 70 | 71 | 72 |
|---|---|---|---|---|---|---|---|---|---|
| w_min | 10 | 10 | 10 | 10 | 10 | **11** | 10 | ≤ 11 (9 units open) | 10 |

n = 69 is the odd one out: the only n in 64–72 so far that needs eleven. A guess worth testing later (HEURISTIC): 2⁶⁹ − 1 is hard because it has no cheap 3-adic structure near the top, so the greedy-ish big first terms leave remainders the table can't cut. The task ledger has the per-first-term node counts if you want to see where the work went.

## Claim tags

| claim | tag |
|---|---|
| Bitset builder gives byte-identical tables (3 sizes, fnv64) | COMPUTER-ASSISTED |
| Bitset builder 39× faster at 2¹⁴·3⁷ | MEASURED |
| Regression n = 53, 61–64 with the 2¹⁶·3⁸ table; lethal control | COMPUTER-ASSISTED |
| w_min(2^69) = 11 | COMPUTER-ASSISTED |
| w_min(2^70) = 10, the dip at 70 | COMPUTER-ASSISTED |
| w_min(2ⁿ) = 10 for n = 65–68, 72 | COMPUTER-ASSISTED |
| w_min(2^71) ≤ 11 (ten-unit witness) | COMPUTER-ASSISTED |
| w_min(2^71) exactly | OPEN (nine units: 56 first terms done, resumable) |
| Why 69 is hard | HEURISTIC |
