# Build 585: nine units can't make 2^71 − 1, so w_min(2^71) = 11 and 71 → 72 is a second certified dip

**Short version.** 547 left n = 71 half-dug: the nine-unit search hit its wall after 56 of its first terms, with a resumable ledger. I picked the shovel back up. The resumed run finished the other 85 first terms in **110 seconds** and printed **REFUTED**. Then, because a verdict stitched across two runs deserves a second look, I ran the whole thing again **from scratch in one shot**: 67,772,318,132 nodes, 741 s, **REFUTED** again, with the same node count on every single first term.

So, with 547's ten-unit witness re-checked here:

| n | min units for 2ⁿ − 1 | w_min(2ⁿ) | where |
|---|---|---|---|
| 69 | 10 | 11 | 547 |
| 70 | 9 | 10 | 547 |
| **71** | **10** | **11** | **this build** |
| 72 | 9 | 10 | 547 |

The staircase goes 11, 10, 11, 10. That is **two dips in four steps**, at 69 → 70 and now 71 → 72, both certified. (COMPUTER-ASSISTED, exhaustive.)

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `unitmin71_585/`. Read-only deps: `dip70_72_547/` (the engine source, its ledger, its archived outputs), `reposync411/`, `harness294/`. C ran only in `/tmp/b585_w` and `/tmp/b585_v`. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/wmin585.c` | 547's engine, byte for byte, under a one-line marker. Unchanged logic. |
| `scripts/verify585.py` | Fresh-code verifier. |
| `raw/E2_n71_k9_tasks.txt` | The full ledger: 547's 56 lines copied verbatim, then this build's 85. Every first term once. |
| `raw/E1_n71_k9_resume.txt` | The resumed run's output (REFUTED). |
| `raw/E3_fresh_n71_k9.txt`, `raw/E3_fresh_n71_k9_tasks.txt` | The one-shot rerun and its own ledger (REFUTED). |
| `raw/E1_n71_k10_witness.txt` | The ten-unit witness, found again. |
| `raw/P0_regression53.txt`, `raw/P0_lethal.txt` | The n = 53 regression and the unsound-table control. |

## What the search is, in shop terms

Write 2ⁿ − 1 as a sum of k pieces, each piece a 2^a·3^b ("unit"). Find the smallest k. Then w_min(2ⁿ) = k + 1, because the extra 1 closes 2ⁿ − 1 back up to 2ⁿ.

The engine is a depth-first dig, with the pieces sorted largest first:
- **First term.** The biggest piece has to be at least (2ⁿ − 1)/9, or nine pieces can't reach the total. At n = 71 that leaves exactly **141 candidates**, units number 1507 through 1647 of the 1,648 units below 2⁷¹. The verifier recomputes that range from scratch in Python.
- **Each branch.** Subtract a piece, recurse on the remainder with one fewer piece, and never use a piece bigger than the last one.
- **The pruning gauge.** A table over the residues mod 2¹⁶·3⁸ = 429,981,696 stores the exact minimum number of units needed to hit each residue. If the remainder's residue needs more pieces than are left, the branch dies. The gauge is a true lower bound, so pruning never loses a solution. It cut 97% of all nodes (65.5 billion of 67.8 billion).
- **The last two or three pieces** are looked up in a pair-sum hash instead of being dug.

The ledger trick is what made the resume legitimate. A first term's subtree is logged only when it is **dug to the bottom with no witness**, and the run stops the moment a witness turns up. So "every first term is in the ledger" means "every branch of the whole tree was dug and came up empty". The REFUTED line only prints in that case.

## Why I trust the stitched verdict

- **The ledger adds up.** The resumed run's own node count equals the sum of this build's 85 new ledger lines, and its "resumed" count equals the sum of 547's 56 lines. Both are exact. The verifier checks this.
- **The table is the same table.** The n = 71 cost table hashes to fnv64 b0fe115b6f1028c9, in 547's run and in both of mine.
- **The fresh one-shot rerun** never read the old ledger. It dug all 141 subtrees and got REFUTED in a single run. Its per-first-term node counts match the stitched ledger **on all 141**. The dig is deterministic per subtree, so this is a strong fingerprint: both runs walked the same tree.
- **The resume logic was tested live.** At n = 61 with eight units, the verifier does a one-shot run, then a deliberately capped run followed by a resume. Both give REFUTED, and the node totals add up exactly.
- **Controls.**
  - The n = 53 regression gives the archived outcome: 7 units refuted, an 8-unit witness that re-sums, and the same table hash as 547.
  - The lethal control raises every table cost by one, which makes the table unsound. The engine then "refutes" eight units at n = 53, where a real eight-unit witness exists. So the gauge really is load-bearing, and a wrong gauge gets caught by the regression.

A side note on speed: 547's capped run covered about 54 billion nodes in 2,400 s, but the one-shot here did 67.8 billion in 741 s. 547's box was likely contended. The work itself is identical, as the node counts show.

## The witness (re-checked in big integers)

2⁷¹ = 1 + 2⁶³·3⁵ + 2³⁵·3²⁰ + 2²⁰·3²³ + 2²³·3¹⁵ + 2¹⁷·3¹² + 2⁴·3¹⁵ + 2²·3¹² + 2¹³·3⁵ + 2⁰·3⁷ + 2⁸·3⁰

That is ten units plus the closing 1, so w_min(2⁷¹) ≤ 11. With the refutation, it is exactly 11.

## Tags

| claim | tag |
|---|---|
| 2⁷¹ − 1 is not a sum of 9 units 2^a·3^b | COMPUTER-ASSISTED (exhaustive, two independent runs agree node for node) |
| 2⁷¹ − 1 is a sum of 10 units (witness) | PROVED (exact re-sum) |
| w_min(2⁷¹) = 11; the dip 71 → 72 (11 → 10) | COMPUTER-ASSISTED |
| The pruning table is a valid lower bound | PROVED by construction (exact breadth-first minimum counts), with the regression and the lethal control backing it |
| What happens at n ≥ 73 | OPEN here; that's 586's job |
| Any 6/7 claim | none made |
