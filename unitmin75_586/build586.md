# Build 586: n = 73 needs ten units too (w_min(2^73) = 11), and n = 74–76 sit on the fence at 10 or 11

**Short version.** I took 585's engine (547's, byte for byte) up the ladder to n = 73, 74, 75 and 76. Each rung got three shots: eight units, nine units, ten units.

| n | 8 units | 9 units | 10 units | w_min(2ⁿ) |
|---|---|---|---|---|
| 73 | REFUTED (27 s) | **REFUTED** (capped at 900 s, then resumed from the ledger: 1,058 s more) | witness | **11** |
| 74 | REFUTED (36 s) | capped at 900 s, 30 of 147 first terms dug clean | witness | 10 or 11 (OPEN) |
| 75 | REFUTED (30 s) | capped at 900 s, 41 of 149 first terms dug clean | witness | 10 or 11 (OPEN) |
| 76 | REFUTED (70 s) | capped at 900 s, 17 of 151 first terms dug clean | witness | 10 or 11 (OPEN) |

Lined up with 547 and 585, the staircase now reads:

n = 69, 70, 71, 72, 73 → w_min = 11, 10, 11, 10, **11**.

Then 74, 75 and 76 are each 10 or 11.

**The third dip** would be 73 → 74, if 74 turns out to have a nine-unit witness. It didn't show one in 900 s. At n = 65–72 the nine-unit witnesses popped out in seconds whenever they existed, which is a hint that 74 may need ten as well. A hint isn't a refutation, so the third dip is **OPEN**, and the ledgers are ready for a resume.

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `unitmin75_586/`. Read-only deps: `dip70_72_547/` (the engine source), `unitmin71_585/` (context), `reposync411/`, `harness294/`. C ran only in `/tmp/b586_w` and `/tmp/b586_v`. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/wmin586.c` | 547's engine under a one-line marker. Same logic. |
| `scripts/run586.sh` | The exact command lines: k = 8..10 at each n (900 s per k), then the n = 73 resume. |
| `scripts/verify586.py` | Fresh-code verifier. |
| `raw/E1_n73_76.txt` | All four runs. |
| `raw/E1_n73_tasks.txt` … `raw/E1_n76_tasks.txt` | Per-first-term ledgers for 8 and 9 units. The n = 73 one is complete for both. |
| `raw/E2_n73_k9_resume.txt` | The resumed nine-unit run at n = 73 (REFUTED). |

## The machinery, briefly

This is the same dig as 585.
- Write 2ⁿ − 1 as a sum of k units 2^a·3^b, biggest piece first.
- Prune a branch whenever the remainder's residue mod 2¹⁶·3⁸ needs more units than you have left. That table is an exact breadth-first count, so it's a true floor.
- A first term goes in the ledger only once its whole subtree is dug empty.
- REFUTED prints only when every first term is in the ledger, whether it got there in this run or a previous one.

At n = 73 with nine units, the first run dug 45 of the 145 first terms in 900 s (60.7 billion nodes). The resume read those 45, skipped them, and dug the other 100 (36.2 billion nodes). The two halves add up exactly to the 145 ledger lines, and the verifier checks that sum.

## The ten-unit witnesses (all re-summed exactly)

- n = 73: 1 + 2⁶⁵·3⁵ + 2³⁷·3²⁰ + 2²²·3²³ + 2²⁵·3¹⁵ + 2¹⁹·3¹² + 2⁶·3¹⁵ + 2⁰·3¹⁵ + 2²·3¹² + 2⁸·3¹ + 2⁴·3⁰ = 2⁷³
- n = 74: 1 + 2⁶⁶·3⁵ + 2³⁸·3²⁰ + 2²³·3²³ + 2²⁶·3¹⁵ + 2¹⁵·3¹⁵ + 2³⁰·3⁴ + 2⁰·3¹⁹ + 2²⁸·3¹ + 2¹⁰·3⁵ + 2²·3² = 2⁷⁴
- n = 75: 1 + 2¹⁰·3⁴¹ + 2⁴⁰·3¹⁸ + 2⁵⁴·3⁵ + 2⁴⁵·3⁸ + 2⁴⁹·3¹ + 2⁰·3³⁰ + 2¹·3²⁵ + 2³⁸·3⁰ + 2³³·3¹ + 2⁹·3¹³ = 2⁷⁵
- n = 76: 1 + 2³⁰·3²⁹ + 2¹²·3³⁷ + 2²³·3²⁶ + 2³¹·3¹⁸ + 2⁶·3³¹ + 2⁴⁰·3³ + 2²⁵·3¹² + 2²⁹·3¹ + 2²·3¹⁸ + 2⁰·3³ = 2⁷⁶

Look at the n = 71, 73 and 74 witnesses: they share a skeleton. The first five pieces 2^(n−8)·3⁵, 2^(n−36)·3²⁰, 2^(n−51)·3²³, 2^(n−48)·3¹⁵ … just slide up with n. It's one family of near-misses being re-used, and the last few pieces patch the low end. (HEURISTIC, but it's a fun thread to pull: a sliding skeleton plus a small patch is a construction, not a search.)

## Verifier checks

- The engine is a byte-exact copy, and it compiles.
- For each n, the eight-unit ledger covers every first term exactly once and sums to the run total. The first-term range and the unit count are recomputed in fresh Python.
- Every ten-unit witness re-sums in big integers.
- The nine-unit ledgers are consistent: in range, no duplicates, and no witness anywhere.
- The n = 73 resume accounting adds up exactly.
- Live: a fresh n = 73 eight-unit run reproduces the archived node count to the node. At n = 53, the honest table refutes 7 and finds an 8-unit witness, while the table raised by one wrongly refutes 8, so the lethal control fires.
- The standard controls C1–C4, the harness, namescan and the .pyc check all pass.

## Tags

| claim | tag |
|---|---|
| 8 units can't make 2ⁿ − 1 for n = 73, 74, 75, 76 | COMPUTER-ASSISTED (exhaustive) |
| 9 units can't make 2⁷³ − 1; w_min(2⁷³) = 11 | COMPUTER-ASSISTED (exhaustive, across two runs via the ledger) |
| 10-unit witnesses at n = 73..76; w_min ≤ 11 there | PROVED (exact re-sum) |
| w_min(2ⁿ) for n = 74, 75, 76 is 10 or 11 | OPEN (ledgers resumable: 30/147, 41/149, 17/151 first terms done) |
| A third dip at 73 → 74 | OPEN |
| The sliding-skeleton family of witnesses | HEURISTIC |
| Any 6/7 claim | none made |
