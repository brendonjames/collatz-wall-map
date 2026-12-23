# Build 615: 300 more weight-54 parents clean, and the stubborn batch from 610 gets its first real dent

**Short version.** I picked the weight-54 chain up at sorted parent 10,200, right where 610 stopped. Six batches of 50 went through, parents 10,200..10,499, and **every one clears at L = 108 with nothing below 54**. That's 300 more parent cells certified (COMPUTER-ASSISTED).

> **Certificate (COMPUTER-ASSISTED):** wt₃(2ⁿ) ≥ 54 for every n > 8 whose residue mod o₇₂ lies in one of **10,600** parent cells. That's sorted parents 0..10,049 and 10,100..10,499, plus 20,000..20,149, out of 30,465. Batch 10,050..10,099 is still **OPEN**.

The brief was aiming for "past 55%" (about 16,800 parents). This box isn't that fast. It's shared and slow, and the chain ran on 2 threads beside the K = 25 dig, so a batch took between 3 and 9 minutes. The 40-minute wall fit six batches. The seventh (10,500..10,549) was cut mid-run by the outer timeout and is not counted. The chain resumes from its JSONL, so the next build just starts at 10,500.

Folder: `wt54batchD_615/`. Read-only deps:
- `wt54batchC_610/` (engine, driver and checkpoint)
- `floors54_522/` (the parent cells)
- `reposync411/` and `harness294/`

C ran only in `/tmp/b615_w` and `/tmp/b615_verify`, both deleted. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/fastlift615.c`, `scripts/fast482_copy.h`, `scripts/chain615.py` | 610's engine, header and driver, byte copies. |
| `scripts/verify615.py` | Verifier: checkpoint seam with 610, planted faults, live re-runs, the side record, and the standard tail. |
| `raw/wt54_batchD.jsonl` | One line per finished batch (the checkpoint). |
| `raw/E1_chain578_T54_from10200.txt` | The chain log. |
| `raw/E2_push10050_L120_chunk0.txt` | Side record of the stubborn batch's L = 120 push. |

## The six batches

Every batch sits at bound 52 coming in. Each one is pushed through L = 48, 54, 78 and 108. At L = 78 and 108 the driver folds residues into classes mod gcd(Mod, o_L) and scans each class once.

| parents | L78 survivors | L108 classes scanned | L108 survivors | wall |
|---|---|---|---|---|
| 10,200..10,249 | 38,817 | 5,003 | 0 | 270 s |
| 10,250..10,299 | 42,844 | 4,864 | 0 | 274 s |
| 10,300..10,349 | 88,800 | 9,372 | 0 | 520 s |
| 10,350..10,399 | 30,334 | 3,448 | 0 | 181 s |
| 10,400..10,449 | 67,919 | 7,146 | 0 | 353 s |
| 10,450..10,499 | 78,093 | 7,300 | 0 | 389 s |

The wall time tracks the L = 78 survivor count almost linearly, about 5.5 ms per survivor. So it's the survivor pile at 78 that decides the cost, not the parents themselves. That's MEASURED on a shared box. It's a useful knob for planning, nothing more.

## The stubborn batch 10,050..10,099 (side record)

610 left 11 residues of one cell (c = 489,888) at bound 52. They fold, after L = 60 and L = 90, to 392 classes mod G = 92,762,773,765,200, each needing about 2.1 billion lifts at L = 120. I ran that push in chunks of 49 classes in the background through this stretch of the queue.

- **Chunk 0 finished: all 49 classes have minimum joint bound 54, 0 survivors** (COMPUTER-ASSISTED, 3.5 hours on 2 threads). The verifier checks that these are exactly the first 49 of the 392 classes folded from 610's stored L = 90 survivors.
- Chunk 1 was stopped by hand after about 2 hours with no verdict. At that pace the remaining 343 classes need about 24 more two-thread hours. That's more than the rest of the queue, and the cores are worth more on the K = 25 dig and decade 17. **The batch stays OPEN**, now with 1/8 of its classes known clean.

The fact that the first 49 all landed exactly on 54, not higher, is a reminder of how tight this cell is. Nothing here dipped, but nothing had room to spare either.

## Honest tag table

| claim | status |
|---|---|
| parents 10,200..10,499 certified wt₃ ≥ 54 | COMPUTER-ASSISTED |
| running total 10,600 of 30,465 parent cells | COMPUTER-ASSISTED |
| batch 10,050: 49 of 392 L = 120 classes clean | COMPUTER-ASSISTED |
| batch 10,050 as a whole; parents 10,500 onward | OPEN |
| wall ≈ 5.5 ms per L78 survivor | MEASURED |
