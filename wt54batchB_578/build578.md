# Build 578: weight 54, batch B: 3,450 more cells certified

**Short version: I picked the weight-54 chain up at sorted parent 5,900, right where 577 stopped, and ran 69 batches of 50 parents through it (parents 5,900..9,349). 68 batches cleared at L = 108 with 0 survivors. One batch, 7,850..7,899, didn't: 9 residues of a single cell (c = 703,644) came out of L = 108 at joint bound 52. That's the same pattern 577 hit, but this one was tougher. L = 60 blew the 9 up into 131,787 lifts, all still at 52. L = 90 killed all but **342**, which still sat at 52. So I went one modulus deeper. I folded the 342 into 76 classes mod G = gcd(Mod₉₀, o₁₂₀) and ran L = 120 over all 160.5 billion lifts, and **every lift came out at 54 or above, with 0 survivors**. All 3,450 parents are certified, so the total is now **wt₃(2ⁿ) ≥ 54 for every n > 8 in 9,500 of the 30,465 parent cells**. The full statement stays OPEN, with 20,965 cells to go.**

No 6/7 claim. Verifier: **15 PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `wt54batchB_578/`. Read-only deps:
- `wt54batchA_577/` for the checkpoint it continues from
- `floors54_522/raw/P0_cells_Bw52.txt`
- `fast108_482/`, `reposync411/`, `harness294/`

C ran only in `/tmp/b578_w` (the verifier uses `/tmp/b578_verify` and removes it). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/fastlift578.c` (+ `fast482_copy.h`) | 577's early-exit lift engine, verbatim. |
| `scripts/chain578.py` | 577's checkpointed chain driver. Only the work-dir and output names changed. |
| `scripts/verify578.py` | Fresh-code verifier. |
| `raw/wt54_batchB.jsonl` | 69 batch lines: parents, bounds, verdict, every stage's survivors and min-hist. |
| `raw/E1_chain578_T54_from5900.txt` | The human-readable chain log. |
| `raw/E1_survivors578_T54_b7850.txt` | The 9 survivors at L = 108. |
| `raw/E2_push7850.txt` | Exact engine output of the L = 60 → 90 → 120 push. |
| `raw/E2_surv90_b7850.txt.gz`, `raw/E2_classes120_b7850.txt.gz` | The 342 L = 90 survivors and the 76 classes they fold into. |

---

## E1. The run (COMPUTER-ASSISTED)

- **Range.** Parents 5,900..9,349, contiguous with 577's last parent (5,899). The verifier checks the seam.
- **Bounds.** All 69 batches sit in the bound-50 band. One batch also reaches into bound 52.
- **Clears.** 68 batches cleared at L = 108. Each one's L = 108 min-hist sits entirely at 54 or above. That's the same "no slack" signature as before: once the L = 108 sieve bites, it lands exactly on the threshold, never comfortably over.
- **Speed.** About 0.7 s per parent, the same as 577.

## E2. The stubborn batch: three extra moduli (COMPUTER-ASSISTED)

Batch 7,850..7,899 left 9 residues at L = 108. All 9 are in cell c = 703,644, all at bound 52:

| stage | lifts per residue | in | out (bound < 54) | min bound |
|---|---|---|---|---|
| L = 60 | 525,041 | 9 | 131,787 | 52 |
| L = 90 | 59,225 | 131,787 | **342** | 52 (342), 54 (131,445) |
| L = 120 (class mode) | 2,111,320,219 per class | 76 classes | **0** | 54 everywhere |

**The class trick at L = 120.** Pushing 342 residues straight to L = 120 would mean lifting each one from its modulus Mod₉₀ (about 2¹¹⁹) up to lcm(Mod₉₀, o₁₂₀). That's a lot of redundant work, because the L = 120 bound only cares about n mod o₁₂₀. Since n mod G already pins down the overlap (with G = gcd(Mod₉₀, o₁₂₀) = 92,762,773,765,200), the 342 residues collapse to just **76 distinct classes mod G**. Each class has o₁₂₀/G = 2,111,320,219 lifts mod o₁₂₀, and lifting the class covers every residue in it at once. That came to 160.5 billion evaluations in 29 minutes, and not one came out below 54.

The verifier re-derives G and the fold from the stored survivors, re-runs L = 60 live, and re-runs one seeded class at L = 120 live (2.1 billion lifts, 0 survivors).

**Is this getting harder?** In 577, the bound-52 dip died at L = 90. Here a few hundred lifts survived L = 90 and needed L = 120. So the "shallow 52 dips" aren't always one-stage problems. My hunch is that they come from remainders with an unusual run of zero trits that a longer window eventually breaks. That's a HEURISTIC, not a measured claim. Still, it's the kind of thing worth tracking as the chain grinds on. If a batch ever needs L = 144, that's a signal the cell has real structure, not just bad luck.

## E3. Where the total stands

> **Certificate (COMPUTER-ASSISTED):** wt₃(2ⁿ) ≥ 54 for every n > 8 whose residue mod o₇₂ lies in one of 9,500 parent cells: sorted parents 0..9,349 plus 20,000..20,149.

That leaves 20,965 cells, all in the easier end of the list. At about 0.7 s per parent that's roughly 4 hours of the same chain, plus whatever extra-moduli pushes the odd stubborn batch needs.

## Honest tag table

| claim | status |
|---|---|
| parents 5,900..9,349 certified ≥ 54 (one batch via L = 60, 90, 120) | COMPUTER-ASSISTED |
| 342 survivors fold to 76 classes mod G, exact gcd | PROVED (exact integer arithmetic, rechecked by the verifier) |
| 9,500 / 30,465 cells certified in total | COMPUTER-ASSISTED |
| stubborn dips come from zero-trit runs | HEURISTIC |
| wt₃(2ⁿ) ≥ 54 for all n > 8 | OPEN |
| 6/7 | not claimed |
