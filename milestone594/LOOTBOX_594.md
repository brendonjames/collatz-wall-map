# LOOTBOX 594: what the 565–594 queue brought home

*Build 594. Thirty builds, run back to back and unattended, each one behind its own exit gate: a fresh verifier with 0 FAIL, a name scan with 0 hits, the blind-spot harness self-test, a clean `/tmp`, and an archive diff of 0 against the queue's starting snapshot.*

## The trophies

1. **τ_89 = 55** (591). The 54 plateau at d = 87, 88 ends: the full (89, 54) search, stitched across 565 and 591, exhausts all 262,136 cones, and a weight-55 word survives 89 levels. The all-d floor is now **τ_d* ≥ 55 for d ≥ 89**.
2. **The second certified dip** (585, 586). w_min(2^71) = 11, so 71 → 72 dips just like 69 → 70. And w_min(2^73) = 11 too.
3. **The sixth moment in closed form** (590). It is driven by 13 ± √79, and the fourth moment's flat 3^(k−1)·6^(k−1) drops out as a regression.
4. **The free-run ladder to m₈₃** (570, 571). Two windows, 2.1 billion listed starts, three new rungs, R_max stuck at 26 for two shells.
5. **Weight 54 on 9,500 cells** (577, 578). That's up from 2,550; both stubborn cells were broken by one more modulus.
6. **The bit desert to weight 46** (574). Nothing of weight ≤ 46 free-runs past 75, which re-derives τ_68..τ_75 by a second road.
7. **Proved machinery** (566, 567, 572, 573, 584, 588): the switch register's closed form, the collision operator's 1/9 law, the discrepancy identity, the exact v₂ = 3r repulsion, the ten seven-term reach rows and the staircase defect law.
8. **The seam weld and Key 7.2** (592, 593). One auditor re-derives 552..591 from scratch, and the referee now carries everything with four planted faults it has to catch.

## Every build, with its own verifier count

| build | folder | what | outcome | verify PASS / FAIL |
|---|---|---|---|---|
| 565 | `tau92push565/` | τ push resumed at (89, 54) | OPEN at the wall, 152,962 / 262,136 cones banked; exact k = 6 lookahead tested and shelved | 17 / 0 |
| 566 | `switchreg566/` | switch register closed form | B_(s+1) mod 9^k in closed form; the ghosts written into the bottom columns (PROVED) | 20 / 0 |
| 567 | `borrowwave567/` | collision operator | excess agreement = character energy; the 1/9 law (PROVED) | 16 / 0 |
| 568 | `deepdrain568/` | drain tree to depth 38 | 2^39 − 1 nodes walked; both two-scalar conditions hold at depths 16..38 (C-A) | 25 / 0 |
| 569 | `subtreedelay569/` | entry-delay atlas | m* barely depends on the root: every clean entry by depth 27 (MEASURED) | 20 / 0 |
| 570 | `mitm82_570/` | window to 2^164 | m₈₁ found; C(54) = 80, R_max(54) = 26 (C-A) | 15 / 0 |
| 571 | `mitm84_571/` | window to 2^167 | m₈₂, m₈₃; m₈₄ > 2^167; C(55) = 81, R_max(55) = 26 (C-A) | 15 / 0 |
| 572 | `roundedgate572/` | rounded gate as a phase sum | discrepancy identity PROVED; "variance below random" is not a theorem for every window | 17 / 0 |
| 573 | `pairblock573/` | pair repulsion | v₂(W − W′) = 3r exactly (PROVED); real repulsion on the corner cube (MEASURED) | 12 / 0 |
| 574 | `desert45_574/` | bit desert to weight 46 | no start of weight ≤ 46 free-runs past 75; τ_d* ≥ 47 for d > 75 (C-A) | 15 / 0 |
| 575 | `coweight12_575/` | hot leaf (3, [3]) | 13 sub-cones dead; only (7, [3, 4]) OPEN (C-A) | 10 / 0 |
| 576 | `offray47_576/` | the lone 47 | one residue, one number; dies at L = 120 wherever looked (C-A) | 13 / 0 |
| 577 | `wt54batchA_577/` | weight 54, batch A | +3,500 cells certified (C-A) | 16 / 0 |
| 578 | `wt54batchB_578/` | weight 54, batch B | +3,450 cells; 9,500 of 30,465 in total (C-A) | 17 / 0 |
| 579 | `base3r5_579/` | blind R = 5 ray | dead past 5·10¹³; the 2⁸ shadow ray carries ≥ 20 zeros (C-A) | 24 / 0 |
| 580 | `threebitw4_580/` | three-bit weight 4, stage B | 22 tiny solutions below 2¹⁴; stage B closed at K = 14 (C-A) | 19 / 0 |
| 581 | `sevenbitw3_581/` | seven-bit weight 3, stage B | dead (C-A) | 19 / 0 |
| 582 | `eightbitw3_582/` | eight-bit weight 3, a = 0 | six solutions; stages A, B dead; stage C dead but one ghost family (C-A) | 26 / 0 |
| 583 | `twobitw13_583/` | two-bit weights 8, 10, 12, 13 | nothing up to 2³⁰⁰⁰⁰⁰; weight 13 empty to 2^(10⁸) (C-A) | 18 / 0 |
| 584 | `nafreach7_584/` | seven-term reach counts | all ten rows PROVED for every even n | 15 / 0 |
| 585 | `unitmin71_585/` | w_min(2^71) = 11 | REFUTED twice; the second certified dip 71 → 72 (C-A) | 25 / 0 |
| 586 | `unitmin75_586/` | w_min(2^73) = 11 | n = 74..76 at 10 or 11, OPEN with ledgers (C-A) | 31 / 0 |
| 587 | `halftubeK25_587/` | weight-25 tree 36.1657% dug | max still 279; 2,645 roots checkpointed (C-A) | 17 / 0 |
| 588 | `halftubedec18_588/` | mirror half tube | decades 1–16 clean; defect law PROVED; decade 17 OPEN | 18 / 0 |
| 589 | `cyclesL64_589/` | cycles, swap gap, cone 68 | no primitive cycle L = 61..63; gap clean to 40,000; Tmax(68) = 61 (C-A) | 26 / 0 |
| 590 | `rung3amoment590/` | sixth moment | a_(k+1) = 26a_k − 90a_(k−1), roots 13 ± √79 (PROVED) | 16 / 0 |
| 591 | `tau95final591/` | τ_89 = 55 | full (89, 54) exhaustion + weight-55 witness; floor 55 for d ≥ 89 (C-A) | 24 / 0 |
| 592 | `seamweld592/` | seam weld | one exact auditor over 552..591, 34 checks, 0 FAIL; one cosmetic slip found in 552 | 14 / 0 |
| 593 | `key72arena593/` | Key 7.2 arena | Key 7.1 kept whole, layer 7 added, 4/4 planted faults caught; score 5/7 strict, 6/7 workshop | 17 / 0 |
| 594 | `milestone594/` | clean gate, atlas, this lootbox | see below | `raw/verify.txt` |

Verifier checks across 565..593: **537 PASS, 0 FAIL**, as recorded by each build's own `raw/verify.txt`.

## The clean gate

`CLEAN GATE: 4687 / 4687 live checks, all suites pass; real tree UNTOUCHED (0 bytes, 0 timestamps); fault injection 4/4 caught, comparer self-test OK, Key 7.2 fault test 4/4 -> PASSED  (2346 s)`

The gate copies the whole archive to `/tmp`, binds the copy over the project path inside a private mount namespace, and runs every verifier from 416 to 593 there, along with the Key referees up to 7.2, the atlas checker, the harness and a name scan of every .md in 552..594. Then it hashes the real tree again. Four doctored files, a comparer self-test and the Key 7.2 fault test all have to turn red.

## Score

Strict **5/7**, workshop **6/7**, unchanged since Key 7.0. Every new result is either a finite certificate or a closed form. None of them is an all-K law for Lock 5a or Lock 5b, so **no 6/7 claim is made**.

## Handoff: the cheapest next moves

- **τ_90**: resume `tau95final591/raw/cones/cones_m90_K55.txt` with the same engine (`freecap591.c`). A witness at weight 55 would make τ_90 = 55; exhaustion would make it 56.
- **w_min(2^74..76)**: resume 586's ledgers (30/147, 41/149 and 17/151 first terms done), on the 2^16·3^8 table.
- **H_max(25)**: run the 2,645 roots in `halftubeK25_587/raw/R1_runlist_next.txt` (about 63.8% of the tree).
- **(7, [3, 4])**: run 575's child-splitting driver on the spine sub-cone, then start (2, [2]) and (1, [1]).
- **Weight 54**: resume the batch chain at sorted parent 9,350.
- **Leftovers**: negative decade 17 (588), cycle slice (5, 63, 28) with a wider engine (589), the 545 prefactor tightening (590).
