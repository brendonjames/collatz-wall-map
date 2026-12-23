# Build 610: weight-54 batch C, 800 more parents certified and one stubborn batch handed on

**Short version: I picked the weight-54 chain up at sorted parent 9,350, right where 578 stopped, and ran 17 batches of 50 (parents 9,350..10,199). Sixteen batches clear at L = 108 with nothing below 54. That's 800 parents certified (COMPUTER-ASSISTED). One batch, 10,050..10,099, did not clear: 11 residues of a single cell (c = 489,888), all at joint bound 52. That's the same kind of dip 577 and 578 hit, and this one is tougher again.**

> **Certificate (COMPUTER-ASSISTED):** wt₃(2ⁿ) ≥ 54 for every n > 8 whose residue mod o₇₂ lies in one of **10,300** parent cells. That's sorted parents 0..10,049 and 10,100..10,199, plus 20,000..20,149. Batch 10,050..10,099 is **OPEN**.

No 6/7 claim. Verifier: `raw/verify.txt` (0 FAIL). It checks the seam with 578 and re-runs both boundary batches and one random batch live from a fresh compile. For the stubborn batch it checks the push log against the stored survivors and recounts the class fold.

Folder: `wt54batchC_610/`. Read-only deps:
- `wt54batchB_578/` for the checkpoint
- `floors54_522/raw/P0_cells_Bw52.txt`
- `reposync411/`, `harness294/`

C ran only in `/tmp/b610_w` (deleted before the gate). The long L = 120 push runs in `/tmp/b615_w`, the work area of the build that will pick it up. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/fastlift610.c`, `scripts/fast482_copy.h`, `scripts/chain610.py` | 578's engine and driver, byte copies. Only the names differ. |
| `scripts/verify610.py` | Verifier. |
| `raw/wt54_batchC.jsonl` | One line per batch. |
| `raw/E1_chain578_T54_from9350.txt`, `..._from9750.txt` | Chain logs, two runs. The second resumed from the checkpoint. |
| `raw/E1_survivors578_T54_b10050.txt` | The 11 L = 108 survivors. |
| `raw/E2_push10050.txt`, `raw/E2_surv90_b10050.txt.gz` | The extra-moduli push so far, and the 2,156 L = 90 survivors. |

## The run

- **Bounds.** All batches sit in the bound-52 band at L = 48.
- **No slack.** Every clearing batch's L = 108 min-hist lands entirely at 54. That's the same signature as before.
- **Speed.** It ran 5 to 6 minutes per batch, about 7 s per parent. That's roughly 10 times 578's pace, because the box is slower than it was and three other builds' jobs shared the four cores. (MEASURED wall time only.)

## The stubborn batch, 10,050..10,099

| stage | lifts per residue | in | out (bound < 54) | min bound |
|---|---|---|---|---|
| L = 60 | 525,041 | 11 | 325,292 | 52 |
| L = 90 | 59,225 | 325,292 | **2,156** | 52 on 1,584 residues, 54 on 323,708 |
| L = 120 (class mode) | 2,111,320,219 per class | 392 classes | running | |

Compared with 578's stubborn batch (9 → 131,787 → 342 → 76 classes), this one is about five times fatter at every step.

**Shortcuts I tried and why they failed:**
- **L = 49.** It costs only 424 lifts per residue, but the floor at 49 is too shallow. Every residue stays at 52, and the pile grows to 527,014. Dropped.
- **L = 40, 42, 44.** These cost 2,000 to 3,300 lifts per residue. But after L = 90 the modulus is about 2¹¹⁹, and one more lcm overflows the engine's 128-bit modulus. One L = 42 run came back with nonsense (a "NewMod" smaller than the old one). **It's discarded and not used**, and the push log says so.
- **The rest.** I scanned every L up to 121 for a cheaper step that keeps the modulus in range. Only L = 108 (already used) and L = 120 have a lift count under 10¹⁰.

So the honest route is 578's class trick at L = 120:
- G = gcd(Mod₉₀, o₁₂₀) = 92,762,773,765,200;
- the 2,156 survivors fold to 392 classes mod G;
- each class needs 2.1 billion lifts, about 828 billion in all.

At this box's speed that's hours. It now runs in the background in 8 checkpointed chunks and carries over to Build 615.

**A hunch worth tracking (HEURISTIC):** both stubborn batches sit in the bound-52 band, and each needed one more modulus than the one before (577: L = 90, 578: L = 120, 610: at least L = 120). If the dips get deeper as the parent index grows, the weight-54 chain is going to need a larger-modulus engine (192-bit lcm) before it's done.

## Honest tag table

| claim | status |
|---|---|
| parents 9,350..10,049 and 10,100..10,199 certified ≥ 54 | COMPUTER-ASSISTED |
| running total 10,300 of 30,465 parent cells | COMPUTER-ASSISTED |
| batch 10,050..10,099 (392 classes at L = 120) | OPEN (push running, Build 615) |
| the L = 42 side run | DISCARDED (modulus overflow) |
| stubborn dips getting deeper along the sorted list | HEURISTIC |
