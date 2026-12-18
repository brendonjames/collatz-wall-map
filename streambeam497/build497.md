# Build 497: streambeam497, a streaming W = 131,072 beam, and the exact B₃,₂ cone census to B = 66

**Read-only deps:** `diversebeam468/` (`cbeam468.c` copied into `scripts/cbeam497.c`, `tree468.c` logic copied into `scripts/tree497.c`, and its raw runs used for regression), `cbeam431/` (`rep1024.txt` replica), `lineage408/` (previous floors), `b32cone433/` (the record equation), `collatzjump345/` (`verify345.py` run read-only with `-I -B`), `reposync411/`, `harness294/`.

## The short version

1. **The streaming beam works, and it's exact (COMPUTER-ASSISTED).**
   - Children are now built parent block by parent block. Every parent's exact state is freed as soon as its last child exists, and parents with no surviving child are freed straight after the cut. The candidate pool is now sized exactly instead of NB·(w1 + 1).
   - At **W = 1024** it reproduces 431 on all 146 levels (L and bits).
   - At **W = 65,536** it reproduces 468's run on all 146 levels.
   - W = 65,536 peak RSS fell from **782 MB to 459 MB**, and the run is faster too: 253 s against 405 s.
   - The brief's 420 MB target is **not met**, but it's close. Why the gap: the pool (8.7M candidates × 17 bytes) and one generation of states now overlap during scoring, and that overlap is the new floor.
2. **W = 131,072 ran to K = 150 in 498 s, and L(150) = 23,379 (COMPUTER-ASSISTED).** That's +115 over W = 65,536. Peak RSS was **852 MB**: under twice the old W = 65,536 figure, but over the 800 MB target (NOT MET by 52 MB, for the same pool-plus-states reason).
3. **79 new floors, K = 42..150, all certified.** `verify345.py` gives **ALL OK** on every one. Gains run from +2 to +276 steps over the best earlier floor at the same K. The new top floor is **Emax(150) ≥ 23,379**.
4. **The late slope stays flat (MEASURED).**

   | W | L(150) | slope K = 50..150 | slope K = 100..150 | slope K = 125..150 |
   |---|---|---|---|---|
   | 32,768 (431) | 23,203 | 160.8 | 161.4 | 159.6 |
   | 65,536 (468) | 23,264 | 160.8 | 162.2 | 161.1 |
   | **131,072** | **23,379** | 161.8 | **160.8** | 161.2 |

   Another doubling, and the late slope didn't move up. It sits at **≈ 161 ± 1**, well under the 178.15 random-bit saddle. So "yes, and": the plateau is real across two doublings. The extra width buys length **in the middle** (+230 over W = 65,536 at K = 75), and that lead then coasts (+183 at K = 100, +114 at K = 125, +115 at K = 150). Width finds better early stems; it doesn't steepen the climb.
5. **The cone census engine is 3.3–3.7× faster, and the exact census now reaches B = 66 (COMPUTER-ASSISTED).** The speed-up came from computing the next block directly instead of searching for it. Also, 128-bit seeds, a finer frontier and an overflow guard. 468's engine already ran on 4 threads, so the brief's "4 threads → 4×" was already spent. The new speed came from the inner loop instead.
   - **Tmax(65) = 57**, same champion as B = 62–64.
   - **Tmax(66) = 61**, a jump of +4, at the 66-bit champion **61,454,877,920,834,717,463** (23 tape + 38 ring returns, ring/B = 0.576).
6. **The T^(−3/2) record equation holds to B = 66 (MEASURED).** Over every exact box B = 33..66, the mean of Tmax − T\* is **−0.05 steps**. B = 66 sits +1.74 above its T\* = 59.26, which is a normal-sized record jump (B = 35, 36 and 49 jumped by +2.1 to +2.5). **B = 67..72 is OPEN and priced.** Nodes grow 1.52× per bit, so B = 68 costs about 27 minutes and B = 72 about 2.4 hours on 4 threads. Monotonicity already gives Tmax(72) ≥ 61, against T\*(72) = 65.24.

Folder: `streambeam497/` (`scripts/`, `raw/`, this file).

---

## P0 + E1: the streaming beam (`scripts/cbeam497.c`, `raw/E1_*.txt`)

**What changed, and what didn't.** Scoring, the (S desc, L1 desc, x asc) order, the quickselect cut, the exact child construction and the output format are all byte-for-byte 468's. Three things changed:

1. **Exact pool size.** A parent offers L − t0 + 1 candidates, not w1 + 1. At W = 131,072 that is 19.2M candidates (326 MB) instead of a 559 MB reservation.
2. **Parent-major child building.** A counting sort groups the surviving children by parent, while their rank slots in the new beam are kept. Parents are processed in blocks of 2,048 on 4 threads, and each block's parent states are freed when the block finishes. A freed 2.8 KB parent state is exactly the size the next child needs, so the allocator recycles it in place.
3. **The record's bits are copied before streaming,** because its parent may be gone by print time.

**Where the memory goes now (W = 131,072, K = 150):**
- the scoring pool, about 326 MB;
- one generation of exact states, about 380 MB (131,072 × about 2.9 KB at 23k bits);
- the 3^u tables, about 67 MB;
- bit lists, about 79 MB.

That adds up to the 852 MB measured. The next cut would be a streaming top-W selection during scoring, with a bounded heap and exact tie handling, so the pool never exists in full. That isn't built here.

**Replicas.**
- W = 1024: 146/146 against `cbeam431/raw/rep1024.txt`.
- W = 65,536: 146/146 against `diversebeam468/raw/E1_W65536_peak_cap0.txt`.

One window walk at W = 131,072 ran out of its 768-bit low window and was redone exactly, which is the designed fallback (`fallbacks 1`).

**Certificates.** `scripts/floors497.py` takes the envelope of every earlier source: 408's, 431's and 468's BEST files, plus every beam run in 431 and 468. The W = 131,072 run beats it at 79 levels, all in `raw/BEST_floors497.txt`. `verify345.py` walks each one exactly. Every prefix stays in the cone, step L + 1 leaves it, and the seed is above 2^38. Result: **ALL OK** (`raw/VERIFY_BEST_floors497.txt`).

**The plateau, read honestly.** Three widths over a 4× range give late slopes of 161.4, 162.2 and 160.8, and the K = 125..150 slopes give 159.6, 161.1 and 161.2. If the slope were still climbing at 431's +2.2 per doubling, W = 131,072 would read about 166. It reads 161. I'd call the carry-correlation plateau at ≈ 161 MEASURED over two doublings. Whether it bends up at W ≥ 2^18 is OPEN. The streaming engine would need about 1.7 GB for that and about 17 minutes, so it's cheap to try next.

## E2: the exact B₃,₂ cone census (`scripts/tree497.c`, `scripts/e2_497.py`, `raw/E2_*`)

**The engine.** This is 468's tape tree with the same letters, cone rule (Kb ≤ FL[U], exact table) and tie-breaks. Four changes:
- **Direct block.** The next block is b = (RES − z)·3^U mod 2^dK, since 3^U is its own inverse mod 8. This replaces a search over b.
- **128-bit seed.** The seed register is unsigned __int128, so B can pass 64.
- **Frontier split.** The split depth D is a parameter. D = 14 gives 1.13M tasks for B ≥ 65.
- **Overflow guard and cap.** Every image is checked < 2^123 before a 9z step. A wall-clock cap is checked only before a task starts, and an optional first-task index lets a capped run be finished later.

**Regression.** For B = 16..60, Tmax, the champion and the **node count** all equal 468's table exactly (45 boxes). The speed-up on the same 4 threads is 3.3–3.7×.

**B = 65** is exact in 464 s: Tmax = 57, still 3,543,219,903,243,461,083.

**B = 66** was run as head plus tail:
- **Head.** The capped run covered 1,058,504 of 1,128,448 frontier tasks in 660 s. The dynamic schedule hands tasks out in increasing order and the cap only stops new tasks, so the skipped set is exactly the tail.
- **Tail.** A second run covered tasks ≥ 1,058,504 in 48 s. Its best was 55.
- **Combined:** Tmax(66) = **61**, champion 61,454,877,920,834,717,463, from 9.6·10¹⁰ nodes.

An independent Python walk takes every reported champion to exactly its Tmax.

| B | 56 | 58 | 60 | 62 | 64 | 65 | **66** |
|---|---|---|---|---|---|---|---|
| Tmax (exact) | 50 | 52 | 52 | 57 | 57 | 57 | **61** |
| T\* (record equation) | 49.36 | 51.33 | 53.31 | 55.29 | 57.28 | 58.27 | 59.26 |
| ring/B | 0.536 | 0.552 | 0.517 | 0.548 | 0.516 | 0.508 | 0.576 |

**Reading.**
- Records come in steps: 52 holds for B = 58–61, 57 holds for B = 62–65, then 61 arrives at B = 66. T\* climbs about 0.99 per bit through the staircase, and the census oscillates around it with a mean gap of −0.05 over B = 33..66.
- The ring share oscillates around the predicted 0.526, from 0.508 to 0.576. The B = 66 champion is the most ring-heavy record yet, with 38 ring returns.
- The tape share at B = 66 is 23/66 = 0.348, close to 433's 0.358 per bit.

**The price of B = 67..72 (OPEN).**

| B | 67 | 68 | 69 | 70 | 71 | 72 |
|---|---|---|---|---|---|---|
| nodes (est.) | 1.5·10¹¹ | 2.2·10¹¹ | 3.4·10¹¹ | 5.1·10¹¹ | 7.8·10¹¹ | 1.2·10¹² |
| time on 4 threads | 18 min | 27 min | 41 min | 63 min | 95 min | 145 min |
| T\* | 60.26 | 61.25 | 62.25 | 63.25 | 64.24 | 65.24 |

The brief's T\*(72) ≈ 65.25 checks out at 65.24. Since Tmax(66) = 61 already sits at T\*(68), the next record test is whether B = 67–69 holds 61 or jumps again. The head-plus-tail trick means B = 67–68 can be done in capped slices across sessions.

## Controls

- **Beam replicas:** 146/146 at W = 1024 (431) and at W = 65,536 (468).
- **Certificates:** `verify345.py` gives ALL OK on all 79 new floors.
- **Census regression:** B = 16..60 equal to 468 in Tmax, champion and node count.
- **Brute force:** every X < 2^20 walked in Python equals tree497 at B = 20 (Tmax 14, champion 213,211).
- **Lethal control:** loosening the cone by one bit (Kb ≤ FL[U] + 1) moves the B = 20 record from 14 to 17, so the census really does see the cone rule.
- **Coverage:** the B = 66 head and tail runs partition the frontier exactly (tasks − skipped = first). No overflow anywhere.
- `scripts/verify497.py` gives **13/13 PASS**. The harness selftest is in `raw/harness.txt`.

## Claim ledger

| Claim | Tag |
|---|---|
| Streaming engine reproduces 431 (W = 1024) and 468 (W = 65,536) exactly | COMPUTER-ASSISTED |
| W = 65,536 in 459 MB (was 782); target < 420 MB | NOT MET (close) |
| W = 131,072 to K = 150 in 498 s, 852 MB; target < 800 MB | NOT MET (52 MB over) |
| Emax(150) ≥ 23,379; 79 new certified floors K = 42..150 | COMPUTER-ASSISTED (certified) |
| Late slope plateau ≈ 161 across W = 32,768 → 131,072 | MEASURED |
| Plateau persists for W ≥ 2^18 | OPEN (cheap next step) |
| Exact Tmax(65) = 57, Tmax(66) = 61 (champion 61,454,877,920,834,717,463) | COMPUTER-ASSISTED (exhaustive) |
| Record equation with the T^(−3/2) tax tracks the census to B = 66 (mean gap −0.05) | MEASURED |
| Tmax(B) for B = 67..72 (≥ 61 by monotonicity; T\*(72) = 65.24) | OPEN, priced |

## Files

- `scripts/cbeam497.c`: the streaming beam (`gcc -O3 -fopenmp -lm`).
- `scripts/floors497.py`: the envelope and new floors.
- `scripts/tree497.c`: the cone census.
- `scripts/e2_497.py`: the census table and the equation.
- `scripts/verify497.py`: the verifier.
- `raw/E1_W1024_replica.txt`, `raw/E1_W65536_stream.txt`, `raw/E1_W131072_peak.txt`, `raw/E1_table.txt`, `raw/BEST_floors497.txt`, `raw/VERIFY_BEST_floors497.txt`, `raw/E2_regress_16_60.txt`, `raw/E2_tree65.txt`, `raw/E2_tree66.txt`, `raw/E2_tree66_tail.txt`, `raw/E2_table.txt`, `raw/verify.txt`, `raw/harness.txt`, `raw/namescan.txt`.
