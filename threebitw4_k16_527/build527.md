# Build 527: the K = 16 three-lens join now fits in 0.27 GB per chunk instead of 24 GB, and every survivor it produced dies to the 480 wheel. The run covered 7 of 64 chunks before the cap

Folder: `threebitw4_k16_527/` (`scripts/`, `raw/`, this file).

**Read-only deps used:**
- `nafpoly487/`: `join487.c` (the logic being segmented), the J3 reach set and the plants.
- `reach65537_456/`: the stage A setup, read through 487.
- `reposync411/` and `harness294/`.

`multibit425/` was listed and not needed. Nothing outside this folder was written. Binaries were built in `/tmp`.

| file | what it does |
|---|---|
| `scripts/streamjoin527.c` | 487's three-lens join (2-adic bucket, then 65537, then 641, then 6700417), segmented. The 2^(T−3) buckets are cut into chunks. For each chunk, the pair space is re-enumerated and only the pairs that matter to that chunk are kept, 16 bytes each, with a pair index so survivors print as (a, c, b, d). The probe order inside a bucket is 487's, so the counts are identical. Each finished chunk prints a line, so a capped run is an exact partial certificate. |
| `scripts/refine527.py` | E2: the 480-wheel lenses 97 · 414721 · 23041, plus a lethal control on every genuine small identity. |
| `scripts/verify527.py` | Writes `raw/verify.txt`. |

**Raw files:**
- `E1_K12_regress.txt` and `E1_K14_regress.txt`
- `E1_K14_surv.txt` (48 survivors)
- `E1_K16_chunks.txt` and `E1_K16_surv.txt` (208 survivors)
- `CTRL_plant1_K10.txt` and `CTRL_plant2_K12.txt`
- `E2_refine_K14.txt` and `E2_refine_K16.txt`
- `verify.txt`, `harness.txt` and `namescan.txt`

---

## The equation and the plan

Three-bit weight 4, stage A, with o = 2:

  2^i + 2^j + 2^k = (3^a + 3^c) + (3^b + 3^d),  with a, b odd, c, d even, and exactly one of i, j, k odd.

Put every trit exponent in a window [0, 2^K). The join pairs a left pair (a, c) with a right pair (b, d) whose 2-adic values cancel mod 2^T, with T = K + 2. Then it asks three locks whether P + Q can be a sum of three powers of 2 with the right parity: 65537, then 641, then 6700417. All three run on one 64-clock wheel. 487 showed the locks share a key ring, so jointly they cut much harder than any one of them alone. 487 ran K = 12 and K = 14 and forecast about 2–3 thousand survivors at K = 16. It couldn't run K = 16 because the tables would take 24 GB.

## P0: segmenting the join (COMPUTER-ASSISTED)

**What changed.** 487 built both sides' full pair tables at once: (W/2)² pairs at 24 bytes each. Now the buckets are processed in chunks:
- the pair space (a, c) is walked twice per chunk, to count and then to fill;
- a right pair is kept only if its own bucket is in the chunk;
- a left pair is kept only if the bucket it *needs* is in the chunk.

Inside a bucket nothing changed: the same counting sort by residue mod 65537, the same 1,761 offsets probed, and the same 641 and 6700417 tests.

**Regression, exact to the last digit:**

| K | after 65537 | after 641 | after 6700417 | peak pair memory |
|---|---|---|---|---|
| 12 | 230,815,080 | 3,362,414 | **0** | 0.03 GB |
| 14 | 14,771,998,052 | 214,426,198 | **48** | **0.27 GB** (487: about 1.6 GB) |

Both planted quadruples from 487 also reproduce. (5, 8, 41, 100 | 12, 14, 17) at K = 10 and (1001, 2, 3, 998 | 20, 33, 40) at K = 12 give exactly 487's candidate counts and pass all three lenses.

The 48 K = 14 survivors are now printed as explicit (a, c, b, d). The verifier recomputes each one's P + Q mod N₃.

## E1: K = 16 (COMPUTER-ASSISTED, capped)

There are 2³⁰ pairs per side and 32,768 buckets, cut into 64 chunks of 512 buckets. Each chunk keeps 2²⁴ pairs per side, about 0.54 GB, under the 1.5 GB ceiling.

| | per chunk (7 finished) | whole job, projected |
|---|---|---|
| probes | 2.95·10¹⁰ | 1.9·10¹² |
| after 65537 | 1.48·10¹⁰ | 9.5·10¹¹ (456's forecast) |
| after 641 | 2.14·10⁸ | **1.37·10¹⁰** (487's forecast: 1.4·10¹⁰) |
| after 6700417 | 27–37 | **≈ 1,900** (487's forecast: 2–3·10³) |
| wall time | 96–162 s on 3 threads | ≈ 2.5 h on 3 threads |

**At the 16-minute cap: chunks 0–6 done, buckets 0 … 3,583 of 32,768 (10.9%), with 208 three-lens survivors.** Every forecast landed: the lenses behave like honest random filters at this size too.

## E2: the 480 wheel kills everything (COMPUTER-ASSISTED)

97, 414721 and 23041 have 2-clocks 48, 160 and 480, all dividing 480. 480 is even, so an exponent's parity survives reduction mod 480. A survivor's V = 3^a + 3^c + 3^b + 3^d must therefore land, mod M = 97·414721·23041 ≈ 9.3·10¹¹, in

  R480 = { 2^i + 2^j + 2^k mod M : i, j, k mod 480, exactly one odd },

a set of 6,887,304 residues, with density 7.4·10⁻⁶.

| batch | survivors in | alive after 97 · 414721 · 23041 |
|---|---|---|
| K = 14 (complete) | 48 | **0** |
| K = 16, chunks 0–6 | 208 | **0** |

**Lethal control.** A brute-force search finds 30 genuine small identities with exponents below 30, such as 3 + 1 + 3 + 9 = 16 = 2² + 2² + 2³ (a, c, b, d = 1, 0, 1, 2). **30/30 pass the 480-wheel test.** So the test can't kill a real solution, and the 256 deaths are real. A random-residue check lands 2 in 200,000, as the density says it should.

**What this says about the full K = 16 run.** About 1,900 survivors at a density of 7.4·10⁻⁶ predict 0.014 survivors after the wheel. If the remaining 57 chunks are run, the expected verdict is "all of stage A at K = 16 dies". That would force min(i, j, k) ≤ 17 for any solution with trit exponents below 2¹⁶. Right now that is **HEURISTIC** for buckets past 3,583 and **COMPUTER-ASSISTED** for buckets 0–3,583.

## Status ledger

| claim | tag |
|---|---|
| Segmented join reproduces 487 at K = 12 and K = 14 exactly, and both plants | COMPUTER-ASSISTED |
| K = 14 peak pair memory 0.27 GB; K = 16 per-chunk 0.54 GB | MEASURED |
| All 48 K = 14 three-lens survivors die to 97 · 414721 · 23041, so **stage A at K = 14 is dead** | COMPUTER-ASSISTED |
| K = 16, buckets 0–3,583 (7/64 chunks): 208 survivors, all dead at the 480 wheel | COMPUTER-ASSISTED |
| 480-wheel test passes 30/30 genuine small identities | COMPUTER-ASSISTED |
| K = 16 forecasts (1.4·10¹⁰ after 641, about 1,900 after 6700417) | MEASURED on 7 chunks, matching 487's HEURISTIC |
| K = 16 buckets 3,584–32,767 | not run (cap; about 2.2 h on 3 threads) |
| 100% of stage A at K = 16 dies | HEURISTIC (0.014 expected survivors) |
