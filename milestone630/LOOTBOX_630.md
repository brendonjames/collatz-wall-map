# LOOTBOX 630: what the 601–630 queue brought home

*Build 630. Thirty builds, run back to back without a pause, each one behind its own exit gate: a fresh verifier with 0 FAIL (planted faults included), a name scan with 0 hits, the blind-spot harness self-test, the Key 7.3 referee, a clean `/tmp`, and 0 bytes and 0 timestamps changed in every earlier build. Every number in this file is read from the archive by `scripts/make_lootbox630.py`.*

## The trophies

1. **H_max(25) = 279, closed** (616, 617, 618). All 557,408,600,212 odd integers of binary weight 25 are walked through the half tube, the union of the 4,255 roots is checked once, and nothing beats 279.
2. **τ₉₀ = τ₉₁ = 56** (602). The (90, 55) search ran dry on all 262,137 cones, and weight-56 witnesses survive 90 and 91 levels.
3. **No primitive cycle of 3x+1 or 5x+1 with L ≤ 64** (624). The engine got a divisor route for |D| ≥ 2^63, which can only over-collect, and all five remaining slices came back empty.
4. **The off-ray ceiling moves to D − 46** (606, 607). All 175 cells clean at threshold 46.
5. **The rung-3a lattice floor drops to 0.898210** (622). The m = 2 piece fell from 0.9097 to 0.737; the bottleneck is now 600's m = 5..8 caps.
6. **Co-weight 13 is dead for every first zero j ≥ 5** (608, 609), and the tail needed only 36 representatives for 432 residues.
7. **The eight-term reach is proved** (623): all 11 rows, and eight powers of 2 hit every residue mod 65537.
8. **The free-run plateau cracks** (603): free run 85 in shell 56, so R_max(56) ≥ 29.
9. **Weight 54 on 11,000 parent cells** (610, 615, 626).
10. **Key 7.4, the seam weld over 592..627, and the clean gate over 416..629** (628, 629, 630).

## Every build, with its own verifier count

| build | folder | what | outcome | verify PASS / FAIL |
|---|---|---|---|---|
| 601 | `twocopy601/` | proportional tail, two-copy weld | tail share dies past θ > 0.61492 (0.54384 with 5-step blocks); E_d = self + cross; triangle bound under the convex one (PROVED) | 37 / 0 |
| 602 | `tau90close602/` | τ₉₀ resume | all 262,137 cones of (90, 55) empty: **τ₉₀ = τ₉₁ = 56** (C-A) | 19 / 0 |
| 603 | `mitm86_603/` | free-run ladder past 2^167 | a start with free run 85 in shell 56: R_max(56) ≥ 29, the plateau of 26 cracks; a quarter of the window run | 19 / 0 |
| 604 | `gatecorr604/` | aligned windows, ghost pairs | aligned-window identity and the ghost-pair law −2(1 − 8^(−m)) (PROVED); "aligned is always sub-random" is FALSE at (13, 10) | 18 / 0 |
| 605 | `desert48_605/` | desert tree to weight 47 | complete to weight 47, ceiling still 75: τ\*_d ≥ 48 for d ≥ 76 (C-A); partition function read off the tree | 20 / 0 |
| 606 | `offray46_606/` | off-ray cells at threshold 46, part 1 | 45 of 175 cells clean at 46 | 18 / 0 |
| 607 | `offray48_607/` | off-ray cells at threshold 46, part 2 | the other 130 clean: **off-ray ceiling D − 46** (C-A) | 19 / 0 |
| 608 | `coweight13tail608/` | co-weight 13 tail and top leaves | tail 432 / 432 dead; leaves j = 14..23 dead (C-A) | 28 / 0 |
| 609 | `coweight13hot609/` | co-weight 13 middle leaves | leaves j = 5..13 dead; leaves 1..4 OPEN | 23 / 0 |
| 610 | `wt54batchC_610/` | weight 54, batch C | 800 more parents certified; batch 10,050 handed on | 15 / 0 |
| 611 | `sevenbitC1_611/` | seven-bit weight 3, stage C part 1 | pins mod 8 and mod 3 (PROVED); 18 of 136 slices dead | 20 / 0 |
| 612 | `sevenbitC2_612/` | seven-bit weight 3, stage C part 2 | 27 of 136 slices dead | 21 / 0 |
| 613 | `sevenbitDE_613/` | seven-bit census by stage, stage D | the 57 solutions split by stage; stage D slices 0..14 dead | 21 / 0 |
| 614 | `sevenbitFclose_614/` | seven-bit stages E, F: positive control | all 14 genuine E/F solutions kept, everything else in their slices dies | 15 / 0 |
| 615 | `wt54batchD_615/` | weight 54, batch D | 300 more parents certified; batch 10,050 at 49 / 392 classes | 13 / 0 |
| 616 | `halftubeK25_A_616/` | K = 25 half tube, tranche A | 430 roots, best 256; 61.6106% walked | 16 / 0 |
| 617 | `halftubeK25_B_617/` | K = 25 half tube, tranche B | 632 roots, best 262; 77.1127% walked | 16 / 0 |
| 618 | `halftubeK25_close618/` | K = 25 half tube, close | all 946 last roots: **H_max(25) = 279 across all of weight 25** (C-A) | 17 / 0 |
| 619 | `mirror17_619/` | mirror tube, decade 17 | first 3 of 9 slices dead, record 133; slices 4..9 OPEN | 15 / 0 |
| 620 | `unitdip78_620/` | unit dip hunt at n = 78 | eight units dead, ten-unit witness: **w_min(2⁷⁸) is 10 or 11**; nine units OPEN | 16 / 0 |
| 621 | `allmoments621/` | every even moment | one carry machine for all moments (PROVED) | 16 / 0 |
| 622 | `rungalattice622/` | rung 3a lattice pieces | the m = 2 floor drops 0.9097 → 0.737; **κ(d) ≤ 0.898210** for d ≥ 10 (C-A) | 20 / 0 |
| 623 | `nafreach8_623/` | eight-term reach | all 11 r = 8 rows PROVED; every residue mod 65537 reached | 17 / 0 |
| 624 | `cyclesL66_624/` | cycles at L = 63, 64 | divisor route; all five slices empty: **no primitive cycle with L ≤ 64** (C-A) | 14 / 0 |
| 625 | `threebitw4all625/` | three-bit weight 4, every o | mod 8 pin kills stage A for o ≠ 2; o = 1 is 4 trits = 6 + 2^k; census matches 580 | 17 / 0 |
| 626 | `wt54batchE_626/` | weight 54, batch E | 400 more parents certified from 10,500; running total 11,000 | 11 / 0 |
| 627 | `tau92surge627/` | τ₉₂ surge | (92, 56): 12,883 / 262,140 cones, no witness, OPEN | 16 / 0 |
| 628 | `seamweld628/` | seam weld over 592..627 | one exact auditor, eleven sections, three overlay faults caught | 12 / 0 |
| 629 | `key74arena629/` | Key 7.4 referee | Key 7.3 kept whole, layer 9 for 601..628, four lethal faults caught | 11 / 0 |
| 630 | `milestone630/` | atlas 2.4, this lootbox, clean gate | see below | `raw/verify.txt` |

Verifier checks across 601..629: **520 PASS, 0 FAIL**, as recorded by each build's own `raw/verify.txt`.

## The clean gate

`CLEAN GATE: 6183 / 6184 live checks, SUITE FAILURES; real tree UNTOUCHED (0 bytes, 0 timestamps); fault injection 4/4 caught, comparer self-test OK, Key 7.2 fault test 4/4, Key 7.3 fault test 4/4, Key 7.4 fault test 4/4 -> NOT PASSED  (3062 s)`

**The one red suite, said plainly.** 507's verifier (24/25) checks that every file of builds 1–506 still matches 507's own snapshot, byte for byte and timestamp for timestamp. One file doesn't: `key2audit400/raw/scoreboard_verify.txt`, the timing log that the Key 2 scoreboard rewrites each time the Volume 4 runner is started. It was rewritten at 2026-12-22T02:24:03Z, before this queue started at 2026-12-22T02:29:22Z, with the same size and fresh per-check timings, and the queue's own start snapshot already holds that version. No build in 601–630 touched it (every exit gate checked 0 changes against that snapshot), and changing build 400 to make 507 green is off limits. So it stands as a logged deviation, recorded in `raw/drift630.json`, and `verify630.py` accepts it only while 507's V25 is the sole red light and that file is its only flag.

The gate copies the whole archive to `/tmp`, binds the copy over the project path inside a private mount namespace, and runs every verifier from 416 to 629 there, along with the Key referees up to 7.4, the atlas checker, the harness and a name scan of every .md in 552..630. Then it hashes the real tree against the snapshot taken before it started. A Key referee whose only failing line is a wall-clock check (K7x-TIME) on this shared box passes as a logged timing deviation, never silently.

## What didn't land, said plainly

- **τ₉₂ is OPEN.** 12,883 of 262,140 cones of (92, 56) are done with no witness, well past where 90 and 91 found theirs (627).
- **Nine units at n = 78 are OPEN**, so whether 78 is a third dip is undecided (620). n = 77 was not run.
- **Negative decade 17 is a third done** (619); slices 4..9 are OPEN.
- **Seven-bit weight 3 is not closed.** Stage C slices 27..135, stage D slices 15..679 and the full E and F sweeps are OPEN (611..614).
- **Co-weight 13 leaves 1..4 are OPEN** (609), so D − 14 isn't global.
- **The weight-54 stubborn batch 10,050..10,099** still has 343 of its 392 L = 120 classes OPEN (615).
- **D − 48 off the ray** wasn't reached; threshold 46 was the honest wall (607).
- **Three-bit weight 4 across ℕ** is not closed (625).

## Score

Strict **5/7**, workshop **6/7**, unchanged since Key 7.0. Every new result is a finite certificate or a closed form. None of them is an all-K law for Lock 5a or Lock 5b, so **no 6/7 claim is made**. The lethal controls C1–C4 were rejected at every one of the thirty exit gates.

## Handoff: the cheapest next moves

- **τ₉₂**: resume `tau92surge627/raw/cones/cones_m92_K56.txt` with `freecap627.c`.
- **Nine units at n = 78**: resume `unitdip78_620/raw/ledger_n78.txt` with `wmin620.c` (about 1.6·10¹¹ nodes).
- **Decade 17**: `mirror17_619/scripts/run619.sh` skips the finished slices and starts at slice 4.
- **Weight 54**: the chain from parent 10,900, and the L = 120 push on batch 10,050.
- **Co-weight 13 leaves 1..4**: the child-start split driver of 597.
- **Seven-bit stage C**: slices 27..135 with 611's driver (about 5 h on four threads).
- **H_max(26)**: the half-tube engine at weight 26.
