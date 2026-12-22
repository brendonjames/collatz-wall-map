# Build 548: all 64 chunks of K = 16 are joined, and every one of the 1,944 three-lens survivors dies to the 480 wheel. Three-bit weight 4, stage A, is dead at K = 16

Folder: `threebitw4_close548/`. Contents: `scripts/`, `raw/` and this file.

**Read-only deps used:** `threebitw4_k16_527/` (`streamjoin527.c`, the base of the engine, and `refine527.py`, run as is), `nafpoly487/` (the J3 reach set and the plants), `reach65537_456/` (through 487), `reposync411/`, `harness294/`. Binaries were compiled in `/tmp`. Nothing outside this folder was written.

| file | what it is |
|---|---|
| `scripts/streamjoin548.c` | 527's segmented join with four marked speed changes and no change to what is counted (below). |
| `scripts/run548.sh` | All 64 chunks, one process per chunk, resumable: a chunk with a CHUNK line is skipped on rerun. |
| `scripts/verify548.py` | 17 checks. Writes `raw/verify.txt`, `raw/harness.txt` and `raw/namescan.txt`. |
| `raw/E1_K12_regress.txt`, `raw/E1_K14_regress.txt`, `raw/E1_K14_surv.txt` | Regressions against 487 / 527. |
| `raw/CTRL_plant1_K10.txt`, `raw/CTRL_plant2_K12.txt` | The two planted quadruples. |
| `raw/E1_K16_chunks_all.txt`, `raw/E1_K16_surv_all.txt` | One CHUNK line per chunk; every three-lens survivor as (a, c, b, d). |
| `raw/E2_refine_K16_all.txt` | 527's 480-wheel refiner on every survivor, with its genuine-identity control. |

---

## The equation

Three-bit weight 4, stage A, with o = 2:

  2^i + 2^j + 2^k = (3^a + 3^c) + (3^b + 3^d),  a, b odd, c, d even, exactly one of i, j, k odd,

with every trit exponent in the window [0, 2¹⁶). Pair (a, c) on the left with (b, d) on the right. Their 2-adic values have to cancel mod 2^18, and then three locks (65537, 641, 6700417) ask whether the sum can be three powers of 2 with the right parity. 527 built this as a chunked join over the 32,768 two-adic buckets. It covered chunks 0–6 before its cap.

## P0: what I changed, and what I didn't

The queue's plan was a disk partitioner: walk the 2³⁰ pairs once, write them into 64 chunk files, and stop re-walking them for every chunk. I profiled first, and it's aimed at the wrong cost. In a K = 16 chunk the two pair walks are 2 × 2³⁰ cheap additions. The join itself does **2.95·10¹⁰ probes and 1.48·10¹⁰ candidate checks** per chunk. So the walks are a few percent of the time, and a 13 GB partition would buy almost nothing. (MEASURED)

What I did instead, all inside the join, and none of it changes a single count:

1. **Both pair walks run on every thread**, with atomic bucket counters. The order inside a bucket changes, but the counting sort by residue mod 65537 makes every count order-free.
2. **The 641 lens without a division.** Inside a probe, x mod 65537 is already known: it's the offset being probed. The two primes are coprime, so x mod 65537·641 is in J2 exactly when x mod 641 is in a 641-bit mask A_s, built once per offset. The right pair stores its value mod 641 in a spare field. So the test is a subtraction and one bit lookup, with no 64-bit modulo and no random read into a 5 MB table.
3. **J3 membership by an open-addressing hash** instead of a binary search.
4. A run takes a chunk range and prints one CHUNK line per finished chunk. A crashed or killed run loses at most the chunk in flight, and the machine did restart once during this run.

**Regression (COMPUTER-ASSISTED, all exact):**

| test | result |
|---|---|
| K = 12 | 230,815,080 → 3,362,414 → **0**, as 487 / 527 |
| K = 14 | 14,771,998,052 → 214,426,198 → **48**, as 487 / 527, and the 48 survivors are the same (a, c, b, d) set as 527's |
| plants | both planted quadruples pass all three lenses, with every count equal to 527's plant runs |
| K = 16, chunks 0–6 | every CHUNK field equals 527's line (probes, all three lens counts, survivors) |

**Speed, honestly (MEASURED).** On a quiet box 527 did a chunk in 96–162 s on 3 threads. Here chunks took 60–261 s on 4 threads, depending on how many other heavyweight runs were sharing the box. The last six chunks ran with the box nearly free, at 60–63 s each. So with one extra thread, that's about 1.6× faster than 527's best chunk. The extra thread explains part of that and changes 2 and 3 the rest; these logs can't split the two.

## E1: the full K = 16 sweep

**64 / 64 chunks done**, buckets 0 … 32,767: 100% of stage A at K = 16.

| | total over 64 chunks | per chunk |
|---|---|---|
| probes | 1,890,859,352,064 | 2.95·10¹⁰ |
| after 65537 | 945,394,594,688 | 1.48·10¹⁰ |
| after 641 | 13,719,229,178 | 2.14·10⁸ |
| after 6700417 | **1,944** | 23–40 |

527's projection for the whole job was ≈ 1,900 three-lens survivors. The count came in at 1,944, so the lenses kept behaving like honest random filters right to the last bucket. Every survivor is printed as (a, c, b, d) with its value x mod N₃, and verify548 recomputes every x from scratch.

## E2: the 480 wheel

97, 414721 and 23041 have 2-clocks 48, 160 and 480, all dividing 480. 480 is even, so reducing an exponent mod 480 keeps its parity. So a survivor's V = 3^a + 3^c + 3^b + 3^d has to land, mod 97·414721·23041, in the set of 2^i + 2^j + 2^k with i, j, k mod 480 and exactly one of them odd. 527's `refine527.py` tests exactly that, and I ran it unchanged on all 1,944 survivors (1,944 distinct):

> **alive after the 480-wheel lenses: 0.** (COMPUTER-ASSISTED, `raw/E2_refine_K16_all.txt`)

**Lethal control:** all 30 genuine small identities with every exponent < 30, found by brute force, pass the 480-wheel test (30/30). So the wheel can't kill a real solution, and the survivors die because they aren't one.

> **Three-bit weight 4 (o = 2), stage A, is dead at K = 16 (COMPUTER-ASSISTED).** There's no solution with every trit exponent below 2¹⁶ in stage A's shape. K = 14 was 487's and 527's; K = 16 is now 64/64.

## Claim tags

| claim | tag |
|---|---|
| The four engine changes leave every count unchanged (K = 12, 14, plants, chunks 0–6) | COMPUTER-ASSISTED |
| The 641-mask test is equivalent to the J2 lookup (coprime moduli, remainder theorem) | PROVED |
| Disk partitioning would not speed this up much: the join, not the walks, is the cost | MEASURED |
| All 64 chunks: 1,944 three-lens survivors | COMPUTER-ASSISTED |
| Every survivor dies to the 480 wheel; genuine identities pass it | COMPUTER-ASSISTED |
| Three-bit weight 4, stage A, dead at K = 16 | COMPUTER-ASSISTED |
| Three-bit weight 4 for every K | OPEN |
| About 1.6× faster per chunk than 527 on a nearly free box (one more thread) | MEASURED |
