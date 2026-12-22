# Build 577: weight 54, batch A: 3,500 more cells certified

**Short version: I resumed the weight-54 chain exactly where 549 stopped (sorted parent 2,400) and ran it for 40 minutes on a quiet box. 70 batches of 50 parents went through, sorted parents 2,400..5,899. 69 cleared at L = 108 with 0 survivors. One batch, 4,550..4,599, didn't: 9 residues of a single cell (c = 354,026) came out of L = 108 with joint bound 52. I pushed those 9 through two extra moduli. L = 60 split them into 190,422 lifts that all still sat at 52, and then **L = 90 killed every one of them (bound 54 everywhere)**. So all 3,500 parents are certified: **wt₃(2ⁿ) ≥ 54 for every n > 8 in 6,050 of the 30,465 parent cells** (522's 1,450, 549's 1,100, and these 3,500). The full statement stays OPEN with 24,415 cells to go.**

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `wt54batchA_577/`. Read-only deps: `floors54_c_549/` (engine and driver), `floors54_522/raw/P0_cells_Bw52.txt` (the 30,465 parent cells), `fast108_482/`, `reposync411/`, `harness294/`. Nothing outside this folder was written. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, C ran only in `/tmp/b577_w` (the verifier uses `/tmp/b577_verify` and removes it), and nothing was committed.

| file | what it does |
|---|---|
| `scripts/fastlift577.c` (+ `fast482_copy.h`) | 549's early-exit lift engine, verbatim. |
| `scripts/chain577.py` | 549's chain driver plus a JSONL checkpoint: one fsynced line per batch, so a restart skips finished batches. |
| `scripts/verify577.py` | Fresh-code verifier. |
| `raw/wt54_batchA.jsonl` | 70 batch lines: parents, bounds, verdict, every stage's survivors and min-hist. |
| `raw/E1_chain577_T54_from2400.txt` | The human-readable chain log. |
| `raw/E1_survivors577_T54_b4550.txt`, `raw/E2_push4550.txt` | The 9 survivors and their L = 60 → 90 push. |
| `raw/P0_regress_batch1300.txt` | The regression batch. |

---

## E0. Regression first (COMPUTER-ASSISTED)

Before the run I re-ran 549's batch 1,300..1,349 with the copied engine and driver. Every stage line came out identical: survivors 785 → 108,537 → 72,809 → 0, the same min-hists and the same class counts (50 at L = 78, 7,972 at L = 108). On a quiet box it took 45 s, against 549's 190 s on a shared box.

## E1. The run (COMPUTER-ASSISTED)

- Parents 2,400..5,899: 3,500 parents, 2,431 s, about 0.69 s per parent.
- The band covers bounds 48 and 50, the hardest cells still unrun.
- Of the 70 batches, 69 cleared at L = 108, each with an L = 108 min-hist entirely at 54 or above. That is the same "no slack" pattern 522 and 549 saw.

## E2. The one stubborn batch (COMPUTER-ASSISTED)

Batch 4,550..4,599 left 9 residues at L = 108. All 9 are in one cell, c = 354,026, all with joint bound 52, and they are distinct mod the 84-bit modulus. Rather than call that a survivor, I gave them the same treatment 549 gave the lone 47:

| stage | lifts per residue | in | out (bound < 54) | min bound |
|---|---|---|---|---|
| L = 60 | 525,041 | 9 | 190,422 | 52 |
| L = 90 | 59,225 | 190,422 | **0** | 54 everywhere |

The L = 90 stage evaluated 11.3 billion lifts in 106 s. Every one has bound ≥ 54. So the batch is cleared, and the certificate covers it.

It's worth noticing how this differs from the 47 in 576. There, the 47 survived L = 90 and needed L = 120. Here the 52s die at the first deep extra modulus. A bound of 52 against a threshold of 54 is a shallow dip. The 47 against 48 was a single L = 108 remainder with only 35 nonzero trits out of 108, far below the roughly 72 of a typical remainder.

## E3. Where the total stands

> **Certificate (COMPUTER-ASSISTED):** wt₃(2ⁿ) ≥ 54 for every n > 8 whose residue mod o₇₂ lies in one of 6,050 parent cells: sorted parents 0..5,899 plus 20,000..20,149.

What's left is 24,415 cells, the easier end of the list (bounds 50 and 52). At about 0.7 s per parent on a quiet box, that's about 4.7 hours of the same run. Build 578 continues from parent 5,900.

## Honest tag table

| claim | status |
|---|---|
| engine copy reproduces 549 exactly (batch 1,300) | COMPUTER-ASSISTED |
| sorted parents 2,400..5,899 certified ≥ 54 (one batch via L = 60, 90) | COMPUTER-ASSISTED |
| 6,050 / 30,465 cells certified in total | COMPUTER-ASSISTED |
| wt₃(2ⁿ) ≥ 54 for all n > 8 | OPEN |
| 6/7 | not claimed |
