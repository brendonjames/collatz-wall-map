# Build 368: #406 weight 20 is closed (wt₃(2ⁿ) ≥ 22) and co-weight 10 is closed (wt₃(2ⁿ) ≤ D − 11), both COMPUTER-ASSISTED

> **Update from Build 371:** the zero-residue premise held. The corrected L = 72 node map gives wt₃(2ⁿ) ≥ 38, and lifting through L = 78 gives **wt₃(2ⁿ) ≥ 46 for every n > 8** (hot and cold; `carryjump371/build371.md`). The ≥ 22 floor below is superseded and stays as an independent cross-check. The co-weight ceiling D − 11 from this build is still the bound on the 2⁸ shadow ray n ≡ 8 mod 1,596,218,129,234,820; off that ray, 371 gives D − 34.

Folder: `floors368/` (`scripts/`, `raw/`, this file). Every floor below is for counterexamples 2ⁿ ∈ 𝒞₃ with n > 8.

**Scripts:**
- `wengine368.py`: 338's weight engine, with NFREE = 19 by default (NFREE = 17 gives back weight 18). Base period 18, then lifts 18 → 36 → 72 → 144.
- `weight20_368.py`: the driver (TAIL, TREE). It uses 3 workers.
- `verify368.py`: the coverage walk, with NFREE read from the environment.
- `plant368.py`: planted c ≠ 1 weight-20 controls (19 distinct exponents).
- `coweight368.py`: co-weight 10 on 324's exact engine. The tail uses a period-36 base, and the leaves use 324's period-48 leaf engine. The 2⁸ spine at D = 14 is `A10 = (3,4,6,7,8,9,10,11,12,13)`.
- `plantco368.py`: planted co-weight-10 controls, plus the 2⁸ spine walk k = 3..13.
- `census368.py`: the P0.1 shadow census, n ≤ 1500.
- `one368.py`: runs one weight leaf and reports its time and peak memory. I used it for sizing and for the anchor audit.
- `chain_w20.sh`: hot tail → hot tree → hot coverage → cold tail → cold tree → cold coverage.

**Synced:** `floors338/` (engines, drivers, verifier, plants), `axes324/` (`eng324.py`, and the relay lemma in P0.1 of `build324.md`), `cyclotail341/` (`nodemap341.py`, `raw/E2_nodemap72.json`), `partypooper367/` (`namescan367.py`) and `harness294/`.

---

## The short version

**Weight 20 is closed, so wt₃(2ⁿ) ≥ 22 (COMPUTER-ASSISTED).**
- The empty tail (j, [j]), j ≥ 21, folds onto j mod 72. I ran j mod 144, and all 144 residues are dead: 176 s hot, 200 s cold.
- The tree from the root closes with 86 certificates and 0 open nodes.
- The coverage walk visits 173 nodes, uses all 86 certificates and leaves **0 uncovered branches**.
- The cold rerun gives the identical verdict: tail 144/144, tree 86 certificates and 0 open (54 min), coverage 0 uncovered. The kill spread differs: 282429005041 takes 1.48 billion lift-kills instead of 2.41 billion, and 577 picks up 164,175.
- 8 of 8 planted c ≠ 1 weight-20 solutions survive on their own leaves.

**Co-weight 10 is closed, so wt₃(2ⁿ) ≤ D − 11 (COMPUTER-ASSISTED).**
- The tail j ≥ 21 folds onto j mod 432, and all 432 residues are dead.
  - Hot: 194,802,048 base survivors, and 530713 kills every one of them.
  - Cold: 1,296,537,504 base survivors. 530713 kills 1,296,280,032 and 757 kills the remaining 257,472.
- The leaves j = 1..20 close with 39 certificates and 0 open (hot). The cold rerun closes them too: 39 certificates, 0 open, in 38 min, with the identical tree shape (every node has the same alive/dead verdict in both runs).
- The real 2⁸, padded to D = 14, walks its spine alive node by node: 780 → 286 → 286 → 118 → 50 → 21 → 9 → 4 → 2 → 1 survivors from k = 3 to k = 12. At k = 13 all ten zeros are pinned, and 324's all-padding (193, 257) relay lemma kills it there, exactly as at D = 13 in 338.
- Planted c ≠ 1 co-weight-10 solutions survive on their own leaves: 6 of 6 (`raw/E1_planted.log`). Seeds 1 and 3 landed on the same small solution (c = 319, D = 14), so that is 5 distinct plants, three on the small leaves j = 2, 4 and three on tail leaves j = 21, 22, 24 with c up to 6.5·10²⁰.

**The weight-20 result is now a cross-check, not the headline floor.** Build 371's premise reads `cyclotail341`'s node map more carefully, and it looks right to me. The line `s = 0 if Y == 0 else s3(Y)` in `nodemap341.py` treats a zero residue as "the rest is empty". The only class whose bound drops to 4 is c = 8 (K = 256), and its zero residue occurs only for n = 8. For n > 8, N′ is a positive multiple of 3⁷² − 1, so its digit sum is at least 144. With that fixed, 341's histogram floor becomes **wt₃(2ⁿ) ≥ 38 for every n > 8**. That supersedes the ≥ 22 floor from this build. I've tagged it CONDITIONAL here, pending 371's own P0 audit, which is next in the queue after 369 and 370. Weight 20 still stands as an independent check by a completely different engine, a coset MITM sieve rather than a cyclotomic node map.

---

## P0. Premise checks

### P0.1 Shadow census, n ≤ 1500 (`raw/P0_1_census.txt`)

| threshold | n with S₃(2ⁿ) at or under it (n ≤ 1500) | max n |
|---|---|---|
| S₃ ≤ 22 | 35 values | 37 |
| S₃ ≤ 20 | (subset) | 37 |
| S₃ ≤ 18 | (subset) | 36 |

- The even n ≥ 6 with S₃ ≤ 20 are 6, 8, 10, …, 28 and 36. Only n = 28 hits S₃ = 20 exactly, and it has a 2 at trit 1.
- Four even n have no digit 2 in trits 1..6, so they can sit on a level-6 leaf as relaxed anchors: **8, 20, 24, 26.**
- 2⁸ is the real solution. The others are the shadows the tree must carry and then kill:
  - 2²⁰, lowest 2 at trit 7;
  - 2²⁴, lowest 2 at trit 10;
  - 2²⁶, lowest 2 at trit 10.

### P0.2 Regression and sizing

- **Weight 18 (NFREE = 17) on the new code:** the tail matches 338 to the digit. That is 1,047,895,328 base pairs, 427,680 after 757, the same kill tally ({757: 1,047,467,648, 2⁴: 5,767,168, 530713: 5,765,804, 73: 1,364}), and 21 s. (`raw/P0_2_reg_w18_tail.txt`)
- **Co-weight 9 (SCO = 9):** spot residues j ≡ 23 and j ≡ 47 mod 432 reproduce 338's base counts exactly (23,520 and 75,296, all killed by 530713). (`raw/P0_2_reg_co9_tail*.txt`)
- **Sizing at weight 20:** one tail leaf takes 4.7 s with a peak of 2.28 GB, so three workers fit. One co-weight-10 leaf (j = 1) takes 178 s with a peak of **6.5 GB**, so the co-weight leaf tree ran on one worker alongside the weight chain. The co-weight tail is cheap: about 6 s per residue.

---

## E1. Co-weight 10 (`raw/E1_*`)

The equation is 2^(n+1) + 1 + 2·Σ_{z∈Z} 3^z = 3^D with |Z| = 10 zeros. Here is how one co-weight-10 counterexample would look: 2ⁿ has exactly ten 0-trits below its top trit, and every other trit is 1.

### E1.1 The tail (j, [j]), j ≥ 21 (`E1_tail_hot`, `E1_tail_cold`)

| run | residues | base survivors | kills | time |
|---|---|---|---|---|
| hot | 432/432 dead | 194,802,048 | 530713: all | 986 s |
| cold | 432/432 dead | 1,296,537,504 | 530713: 1,296,280,032; 757: 257,472 | 1075 s |

This is the same story as at co-weight 8 and 9. The single coset prime 530713 (3-clock 36) does essentially all the killing on the c = 1 tail. The cold run's weaker base leaks a small set past 530713, and 757 cleans that up.

### E1.2 The leaves j = 1..20 (`E1_tree_hot`, `E1_tree_cold`)

- **Hot:** 39 certificates, 0 open, in 57 min on one worker.
  - Leaves 4..20 die at the root with **zero** base survivors.
  - Leaves 1, 2 and 3 survive and refine.
    - Branch 1 dies by k = 3.
    - Branch 2 carries a shadow on (k, [2, 4]) that survives to k = 6 and then dies.
    - Branch 3 is the 2⁸ spine.
- **Cold:** 39 certificates, 0 open, in 38 min on one worker (`raw/E1_tree_cold.log`). Node for node, the alive/dead pattern is identical to the hot run. The difference is in the base counts: in the cold run some of the root leaves 4..20 carry a few thousand base survivors (leaf 4 has 1,906, killed by 6481) where the hot run had zero, and the big lenses 56227703611393 and 15121 do most of the killing on leaves 1..3.

### E1.3 The 2⁸ spine at D = 14

2⁹ + 1 + 2·(3³ + 3⁴ + 3⁶ + 3⁷ + … + 3¹³) = 3¹⁴ (checked exactly). So the real 2⁸, padded with one extra leading zero, is a co-weight-10 "solution" with n = 8. The tree has to carry it, and it does:

| node | survivors |
|---|---|
| (3, [3]) | 780 |
| (4, [3,4]) | 286 |
| (5, [3,4]) | 286 |
| (6, [3,4,6]) | 118 |
| (7, …, 7) | 50 |
| (8, …, 8) | 21 |
| (9, …, 9) | 9 |
| (10, …, 10) | 4 |
| (11, …, 11) | 2 |
| (12, …, 12) | 1 |
| (13, all ten zeros) | killed by the relay lemma (324 P0.1, proved for every padding) |

From k = 6 down, the shape is the same as 338's spine at D = 13 (118, 50, 21, 9, 4, 2, 1), with one extra level on top for the extra zero.

---

## E2. Weight 20 (`raw/E2_*`, `raw/verify368_*`)

The equation is c·2ⁿ = 1 + Σ 3^e over 19 distinct exponents e ≥ 1. A leaf (k, E) means that the exponents ≤ k are exactly E.

### E2.1 The tail (`E2_tail_hot`, `E2_tail_cold`)

All 144 residues are dead in both runs. Both report the same totals:

| quantity | count |
|---|---|
| base pairs | 9,712,156,856 |
| left after 757 | 12,766,592 |
| left after the 36-stage | 0 |

The kills are 757: 9,699,390,264; 2⁴: 332,398,592; 530713: 332,327,152; 73: 71,440. Moving from weight 18 to weight 20 multiplies the base about 9.3 times, and 757 still takes 99.87 % of it.

### E2.2 The tree (`E2_tree_hot`)

- **Root level:** 77 nodes (63 level-6 leaves plus (j, [j]) for j = 7..20), and 3 survive: (6, [2, 6]), (6, [1, 2, 3, 6]) and (6, [1, 3, 5, 6]). These are exactly the leaves of the anchors 2²⁴, 2²⁶ and 2²⁰.
- **Refinement:**

| k | alive nodes | dies at |
|---|---|---|
| 7 | (7, [2, 6]), (7, [1, 2, 3, 6, 7]) | 2²⁰'s branch dies here, at its lowest 2 (trit 7) |
| 8 | (8, [2, 6, 8]), (8, [1, 2, 3, 6, 7, 8]) | |
| 9 | (9, [2, 6, 8]), (9, [1, 2, 3, 6, 7, 8, 9]) | |
| 10 | none | 2²⁴ and 2²⁶ die here, at their lowest 2 (trit 10) |

- **Totals:** 86 certificates, 0 open, 52 min. 2,201,263,826 base pairs, 8,979,290 after 757, 1,825 alive at 36, 6,212 lifts alive at 72, then everything is dead by 144. The heavy lifters past 36 are 282429005041 (2,405,047,771 lift-kills) and 56227703611393 (548,717,986).

Each anchor rides the tree to the exact trit of its lowest 2 and dies there. The survivors' sample multisets have repeated exponents ([5,5,5,6,6,7,7,…]), so the alive mass at levels 7..9 is relaxed-multiset shadow, as in 338.

**Anchor audit.** Partway through I re-ran (9, [1, 2, 3, 6, 7, 8, 9]) alone because I thought the tree had killed it early. It came back alive (76,379 base, 23 at 36, 161 at 72), and the tree log agrees: I had misread the level order. Nothing changed.

### E2.3 Verification

- Hot coverage walk: 173 nodes visited, 86 of 86 certificates used, folded tail all dead, **0 uncovered branches. COMPLETE.**
- Cold coverage walk: 173 nodes, 86 of 86 used, folded tail all dead, **0 uncovered. COMPLETE.** The cold tree survives in the same shape (3 → 2 → 2 → 2 → 0), with a different kill spread past the 72-stage (282429005041: 1,476,913,291; 56227703611393: 548,629,300; 577: 164,175).

---

## Controls summary

| control | result |
|---|---|
| Planted weight 20 (4 tree, 4 tail) | 8/8 alive ✓ (c up to 4·10⁴⁰, n = 7..14) |
| Planted co-weight 10 (3 small j, 3 tail j) | 6/6 alive ✓ (5 distinct; seeds 1 and 3 coincide at c = 319, D = 14) |
| Anchors 2²⁰, 2²⁴, 2²⁶ (weight 20) | alive at level 6; each dies exactly at its lowest 2 (trits 7, 10, 10) ✓ |
| Padded 2⁸ at D = 14 (co-weight 10) | alive along its spine to (12, …); killed only by the relay lemma at k = 13 ✓ |
| Hot and cold | identical verdicts on both trees and both tails; only the kill spreads differ ✓ |
| Coverage walk, weight 20 | 0 uncovered branches, hot and cold ✓ |
| Regression: weight 18 and co-weight 9 | reproduce 338 exactly ✓ |
| Base 4 | structural: the base-4 digits of 2ⁿ are a single 1 or 2, so "weight ≥ 22" and "co-weight ≤ D − 11" mean nothing there. The engines need 3 as a unit and the 3-clocks of the lens primes, so they have nothing to run on ✓ |
| `blindspot_harness.py --selftest` | SELFTEST PASSED ✓ |

---

## Status ledger

| statement | tag |
|---|---|
| S₃(2ⁿ) ≤ 22 only for n ≤ 37 (n ≤ 1500) | COMPUTER-ASSISTED |
| Weight-18 and co-weight-9 regression reproduce 338 | COMPUTER-ASSISTED |
| **#406 weight 20 closed ⇒ wt₃(2ⁿ) ≥ 22** | **COMPUTER-ASSISTED** (coverage complete, hot + cold, 8/8 planted) |
| **Co-weight 10 closed ⇒ wt₃(2ⁿ) ≤ D − 11** | **COMPUTER-ASSISTED** (tail 432/432 hot + cold, leaves 39/0, spine killed by the relay lemma, planted controls) |
| wt₃(2ⁿ) ≥ 38 from 341's corrected node map | CONDITIONAL on 371's P0 audit (premise checked here, looks correct) |
| On c = 1 tails one coset prime does nearly all the killing (757 for weight, 530713 for co-weight) | MEASURED; mechanism HEURISTIC |

## Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Weight-20 tail fold (j mod 72) | PROVED fold + COMPUTER-ASSISTED | D | periodic | No |
| **Weight 20 ⇒ wt₃(2ⁿ) ≥ 22** | COMPUTER-ASSISTED | D | finite window + tail fold | No |
| **Co-weight 10 ⇒ wt₃(2ⁿ) ≤ D − 11** | COMPUTER-ASSISTED | D | leaves + tail fold (j mod 432) + relay lemma | No |
| wt₃ ≥ 38 (341 node map, corrected) | CONDITIONAL | D | cyclotomic node map | No |
| Unbounded-weight 2ⁿ ∈ 𝒞₃ | OPEN | — | aperiodic | **Still the empty cell** |

## #406 standing scoreboard (counterexamples 2ⁿ ∈ 𝒞₃, n > 8)

| Axis | Before | After 368 |
|---|---|---|
| weight | ≥ 20 (338) | **≥ 22** (and ≥ 38 pending 371) |
| co-weight | ≤ D − 10 (338) | **≤ D − 11** |
| run count R | ≥ 5 (337) | unchanged |
| A_Q | ≥ 13 (290) | unchanged |
| shadow census | S₃ ≤ 20 only for n ≤ 37 (to 1000) | **S₃ ≤ 22 only for n ≤ 37 (to 1500)** |

---

## Where this points

The weight axis has gone 16 → 18 → 20 with the same engine, and the costs are now easy to read off:

| | weight 18 | weight 20 | growth |
|---|---|---|---|
| tail | 20 s | 176 s | about 9× |
| tree | 7 min | 52 min | about 7× |
| peak per leaf | — | 2.3 GB | |

Weight 22 would probably need about 25 GB per leaf, which this machine doesn't have without restructuring the half-tables. If 371 confirms wt ≥ 38, this rung is retired anyway. The co-weight axis is cheaper on the tail (6 s per residue), but its leaves cost 6.5 GB each at s = 10, so s = 11 needs the leaf engine's side tables split in two before it can run here.

The thing I'd carry forward is the anchor behaviour. At weight 16, 18 and now 20, every relaxed anchor dies at exactly the trit of its lowest 2, never before and never after. That is the tree saying the coset lenses see digit 2s and nothing else, which is the cleanest evidence yet that the sieve has no blind spots on this axis.
