# Build 338: #406 weight 18 is closed (wt₃(2ⁿ) ≥ 20) and co-weight 9 is closed (wt₃(2ⁿ) ≤ D − 10), both COMPUTER-ASSISTED

Folder: `floors338/` (`scripts/`, `raw/`, this file). Every floor below is for counterexamples 2ⁿ ∈ 𝒞₃ with n > 8.

**Scripts:**
- `w18engine.py`: the weight-18 coset engine, with base period 18, then lifts 18 → 36 → 72 (→ 144 if ever needed).
- `weight18_338.py`: the driver (TAIL, TREE).
- `verify338.py`: the coverage walk.
- `plant338.py`: planted c ≠ 1 weight-18 controls.
- `coweight338.py`: co-weight 9 on 324's exact engine. Period-36 base for the tail, 324's period-48 leaf engine for the leaves.
- `plantco338.py`: planted co-weight controls and the 2⁸ spine.
- `census338.py`: the P0.2 shadow census.

**Synced:** `weight16_325/` (engine, driver, verifier, census), `axes324/` (`eng324.py`, `axes324.py`), `cosetsieve311/raw/P0_catalog.json` and `harness294/`.

**On "in C":** I didn't write C this time. The vectorized numpy engines were already fast enough that C wasn't the bottleneck: the weight-18 tail takes 20 s and the weight-16 tail 6 s. The co-weight 8 tail takes 49 s against 324's 52 min.

---

## The short version

**Weight 18 is closed, so wt₃(2ⁿ) ≥ 20 (COMPUTER-ASSISTED).**
- The empty tail (j, [j]), j ≥ 21, folds onto j mod 72. I ran j mod 144 to be safe, and all 144 residues are dead in 20 s.
- The shallow tree closes with 86 certificates.
- The coverage walk from the root uses all 86 and leaves **0 uncovered branches**.
- The cold rerun gives the identical verdict, and 8 of 8 planted c ≠ 1 solutions survive.

**Co-weight 9 is closed, so wt₃(2ⁿ) ≤ D − 10 (COMPUTER-ASSISTED).**
- The tail j ≥ 21 folds onto j mod 432, and all 432 residues are dead, hot and cold.
- The leaves j = 1..20 close with 33 certificates and 0 open, hot and cold.
- The real 2⁸ padded to D = 13 walks its spine alive, node by node, until all 9 zeros are pinned. Then 324's all-padding (193, 257) relay lemma kills it.
- 6 of 6 planted c ≠ 1 solutions survive.

**Your period-18 idea works, with one correction.** 73's 3-clock is **12, not 9**. So 73 doesn't divide 3¹⁸ − 1 = 2³·7·13·19·37·757, and the exact base at L0 = 18 is only 7·13·19·37·2³, about **19 bits**. That sounds too thin, but it isn't. The real work is done by the coset filter **757**, which also lives at period 18 (3-clock 9).
- On the weight-18 tail, 757 alone removes 1,047,467,648 of 1,047,895,328 base pairs.
- Every one of the remaining 427,680 dies at the 36-stage, to 2⁴, 530713 and 73.
- The 8-element half-tables are C(25, 8) = 1,081,575 rows, just as you predicted, against C(43, 8) = 145 million at period 36.

**Regression (P0.1).** The same engines reproduce 325 and 324 exactly:
- Weight 16: tail 144/144 dead, killed by 757 alone, as in 325. Tree: 86 certificates, with the same three anchor leaves and the same refinement shape.
- Co-weight 8: tail 432/432 dead in 49 s.

---

## P0. Premise checks

### P0.1 Clocks and regression (`raw/P0_1_regress_*`)

**Clocks:**

| prime | 3-clock | 2-clock | role |
|---|---|---|---|
| 7 | 6 | 3 | exact base at 18 |
| 13 | 3 | 12 | exact base at 18 |
| 19 | 18 | 18 | exact base at 18 |
| 37 | 18 | 36 | exact base at 18 |
| **73** | **12** | 9 | **not at 18** (brief said 9). It is exact at 36, because its 2-clock 9 is a 3-power, so the class pins it |
| 757 | 9 | 756 = 4·27·7 | coset filter at 18 (7-element coset on the tail) |
| 5 | 4 | 4 | exact at 36 |
| 530713 | 36 | 66339 = 3⁶·91 | coset filter at 36 |
| 17 | 16 | 8 | 144-stage only (16 doesn't divide 36 or 72) |
| 109 | 27 | 36 | divides 3¹⁰⁸ − 1, not 3³⁶ − 1 |

- 3¹⁸ − 1 = 2³·7·13·19·37·757 exactly, with cofactor 1.
- 3 has period 2 mod 8, so J = 3 at period 18 and J = 4 at 36.
- The class needs only n mod 4. With parity fixed, that's 2 classes per leaf.

**Regression:**
- Weight 16 tail: 89,741,448 base pairs, every one killed by 757 (325: "every single one killed by 757").
- Weight 16 tree: 86 certificates, 0 open. The live leaves are (6, [2, 6]) = 2²⁴, (6, [1, 2, 3, 6]) = 2²⁶ and (6, [1, 3, 5, 6]) = 2²⁰, each dying one step past its lowest 2. This is identical to 325.
- Co-weight 8 tail: 432/432 dead, every base survivor killed by 530713. 324 needed 6481 or 282429005041 on its period-48 base; here the period-36 base makes 530713 lethal by itself.

### P0.2 Shadow census, n ≤ 1000 (`raw/P0_2_census.txt`)

- **S₃(2ⁿ) ≤ 20 only for n ≤ 37** (31 values); S₃ ≤ 18 only for n ≤ 36. Nothing from 38 to 1000.
- **Weight-18 relaxed anchors:** 2ⁿ = 1 + 17 powers 3^e with e ≥ 1 and repeats allowed. These are n = 6, 8, 10, …, 26 and 36. Their lowest 2 sits at trit ≤ 10.
- **The ones that can sit at a level-6 leaf** (no 2 in trits 1..6): 2⁸, 2²⁰, 2²⁴, 2²⁶. 2³⁶ = …, with S₃ = 18, has a 2 at trit 3, so it can never sit in any leaf.

---

## E1. Co-weight 9 (`raw/E1_*`)

**The equation:** 2^(n+1) + 1 + 2·Σ_{z∈Z} 3^z = 3^D, with |Z| = 9. Node (k, E) means trits 0..k are known and their zeros are exactly E. The free unknowns are r = 9 − |E| zeros above k, plus the top D.

### E1.1 The tail (j, [j]), j ≥ 21 (`E1_tail_hot`, `E1_tail_cold`)

- **Engine.** Period-36 exact base on 5·7·13·19·37·73·2⁴ (28.5 bits). The free zeros split 4 + 4, which is **C(39, 4) = 82,251** rows on one side, as you predicted. The other side carries the top D. Lenses at 72, 144 and 432 follow.
- **Fold.** Every lens prime's 2-clock has 3-part ≤ 3¹⁸ ≤ 3²⁰, so the n-class is the same for every j ≥ 21. The lenses see j only through j mod 432.

| run | result | killer | time |
|---|---|---|---|
| **Hot** | **432/432 dead** | 32,063,520 base survivors, **every one killed by 530713** | 11 min |
| **Cold** (stages 36/108/432, base capped at 24 bits so 37 and 73 drop out, n mod 2⁴) | **432/432 dead** | 168,140,256 base survivors: 530713 takes 168,120,096, 757 takes the other 20,160 | 6 min |

### E1.2 The leaves j = 1..20 (`E1_tree_hot`, `E1_tree_cold`)

At small k the class only pins n mod 2·3^k. So the period-36 base is too thin there: the j = 1 node ran out of memory building its pair list. I used 324's leaf engine instead, with period-48 base (43–58 bits), stages 48/144/432 and n mod 2⁷. The cold run uses the same stages with n mod 2⁶ and a 50-bit cap.

**Result: 33 certificates, 0 open, hot and cold.**
- Short-lived alive nodes: (1, [1]), (2, [1]), (2, [1, 2]), (3, [1, 2]). All dead one level later.
- The **2⁸ spine:**

| node | base survivors |
|---|---|
| (3, [3]) | 330 |
| (4, [3, 4]) | 118 |
| (6, [3, 4, 6]) | 50 |
| (7, …) | 21 |
| (8, …) | 9 |
| (9, …) | 4 |
| (10, …) | 2 |
| (11, [3, 4, 6, 7, 8, 9, 10, 11]) | 1 |
| (12, Z = {3, 4, 6, 7, 8, 9, 10, 11, 12}) | dead: r = 0 and the off-anchor lift is killed by 324's relay lemma |

  That is exactly "the true disguise survives until the relay". The sibling (12, [3..11]), with no zero at 12, dies to 282429005041.

### E1.3 Controls (`E1_planted_hot.txt`)

- 6 planted c ≠ 1 solutions c·2^(n+1) + 1 + 2Σ3^z = 3^D, three with first zero j ≤ 4 and three with j ≥ 21. Each is run on its own leaf (j, [j]): **6/6 ALIVE**.
- The 2⁸ spine is in the same file.

**Status: co-weight 9 closed, so wt₃(2ⁿ) ≤ D − 10 for every counterexample (COMPUTER-ASSISTED; hot and cold agree).**

---

## E2. Weight 18 (`raw/E2_*`, `raw/verify338_*`)

**The equation:** c·2ⁿ = 1 + 3^e₁ + … + 3^e₁₇, with 1 ≤ e₁ < … < e₁₇. Leaf (k, E) means the exponents ≤ k are exactly E, and r = 17 − |E| are free above k.

**Engine (`w18engine.py`):**
1. **Exact base at 18** (19 bits) by meet in the middle. On the tail that is 8 + 8: 1,081,575 rows per side.
2. **757 coset prefilter.**
3. **Lift 18 → 36:** all 2^r lifts e → e + 18v, by subset-sum doubling. Lenses: 5 and 73 exact, 2⁴, and the 530713 coset.
4. **Lift 36 → 72** with n refined mod 2⁷: 41, 6481, 282429005041.
5. **Lift 72 → 144** (17, 97, 193, 577, 769, 1418632417, 56227703611393), only if anything is left.

### E2.1 The tail (`E2_tail_hot`)

All residues j mod 144, run as j = 432 + ρ: **144/144 dead in 20 s.**

| stage | pairs | killed by |
|---|---|---|
| base | 1,047,895,328 | |
| after 757 | 427,680 | 757 took the other 1,047,467,648 |
| 36-stage | 0 | 2⁴ took 5,767,168 lifts, 530713 took 5,765,804, 73 took 1,364 |

Nothing reached 72.

**Fold:** the lenses used see j through j mod 36, and EFOLD = 20 ≥ the largest 3-part of any 2-clock (3¹²). So 144 residues cover the fold twice.

### E2.2 The shallow tree (`E2_tree_hot`)

Leaves: all 63 nonempty E ⊆ {1..6} at level 6, plus (j, [j]) for j = 7..20. Alive nodes refine.

**Result: 86 certificates, 0 open, in 7 min.**

| | count |
|---|---|
| base pairs | 243,691,298 |
| after 757 | 946,978 |
| alive at 36 | 826 |
| alive at 72 | 2,854 |
| lifts killed by 282429005041 | 273,776,420 |
| lifts killed by 56227703611393 | 64,498,808 |
| 769 / 6481 | small change |

The only live level-6 leaves are the three real anchors:

| leaf | anchor | lowest 2 | dies at |
|---|---|---|---|
| (6, [1, 3, 5, 6]) | 2²⁰ | trit 7 | level 7 |
| (6, [2, 6]) | 2²⁴ | trit 10 | level 10, via (7, [2, 6]) → (8, [2, 6, 8]) → (9, [2, 6, 8]) |
| (6, [1, 2, 3, 6]) | 2²⁶ | trit 10 | level 10, via (7, [1, 2, 3, 6, 7]) → (8, …) → (9, …) |

This is the same shape as weight 16 in 325: the anchors are real relaxed identities at level 6, and they die once refinement passes their lowest 2. 2⁸ never shows up, because with 17 terms it would need repeats at level 6.

### E2.3 Verification

| check | result |
|---|---|
| **Coverage** (`verify338_hot.txt`) | Walk from the root (0, ()). Every branch ends in a certificate or at the folded tail. **COMPLETE: 173 nodes, 86/86 certificates used, 0 uncovered branches.** |
| **Cold** (`E2_*_cold`, `verify338_cold.txt`) | n refined mod 2⁶ instead of 2⁷, and the 72-lenses run weakest first. Same 86 + 144 verdict; the kills spread differently (282429005041 takes 169M instead of 274M lifts, and 577 picks up 19,971). Coverage COMPLETE. |
| **Planted** (`P0_plant_tree_1.txt`, `P0_plant_tail_1.txt`) | c·2ⁿ = 1 + 17 distinct powers of 3, with n = 7–10. 4 tree plants (an exponent ≤ 6, level-6 leaf) and 4 tail plants (exponents 21–89): **8/8 ALIVE**. Each comes through as exactly 1 multiset at 36. |
| **Honest limit of the cold run** | The weight-18 base is the only one with 3-clock dividing 18, so the cold run can't swap 757 out. On the tail, both hot and cold lean on 757 first. The 36-stage kills (2⁴ and 530713 each wipe out essentially every lift) are an independent second wall, but I didn't run a 757-free tail. That would need the period-36 base with its 145M-row tables. |

**Status: weight 18 closed, so wt₃(2ⁿ) ≥ 20 for every counterexample n > 8 (COMPUTER-ASSISTED).** The small-n side is covered by the census: no 2ⁿ ∈ 𝒞₃ with n ≤ 1000 beyond 2⁰, 2², 2⁸.

---

## Controls summary

| control | result |
|---|---|
| Planted weight 18 (tree 4, tail 4) | 8/8 alive ✓ |
| Planted co-weight 9 (3 small j, 3 tail j) | 6/6 alive ✓ |
| Anchors 2²⁰, 2²⁴, 2²⁶ (weight 18) | alive at level 6, die past their lowest 2 ✓ |
| Padded 2⁸ at D = 13 (co-weight 9) | alive along its spine to (11, …); killed only by the relay lemma at r = 0 ✓ |
| Hot and cold, both rungs | identical verdicts, different kill spreads ✓ |
| Coverage walk, weight 18 | 0 uncovered branches, hot and cold ✓ |
| Regression: weight 16 and co-weight 8 | reproduce 325 and 324 exactly ✓ |
| Base 4 | structural: base-4 digits of 2ⁿ are a single 1 or 2, so "weight ≥ 20" or "co-weight ≤ D − 10" means nothing there, and the engines (which need 3 as a unit and 3-clocks of lens primes) have nothing to run on ✓ |
| `blindspot_harness.py --selftest` | SELFTEST PASSED ✓ |

I didn't run the Base-5 co-weight port. That item was optional, and I skipped it to keep the queue moving.

---

## Status ledger

| statement | tag |
|---|---|
| 73's 3-clock is 12; exact base at L0 = 18 is 7·13·19·37·2³ (19 bits); 3¹⁸ − 1 = 2³·7·13·19·37·757 | PROVED (premise check) |
| Weight-16 and co-weight-8 regression reproduce 325/324 | COMPUTER-ASSISTED |
| S₃(2ⁿ) ≤ 20 only for n ≤ 37 (n ≤ 1000) | COMPUTER-ASSISTED |
| **#406 weight 18 closed ⇒ wt₃(2ⁿ) ≥ 20** | **COMPUTER-ASSISTED** (coverage complete, hot + cold, 8/8 planted) |
| **Co-weight 9 closed ⇒ wt₃(2ⁿ) ≤ D − 10** | **COMPUTER-ASSISTED** (tail 432/432 and leaves 33/0, hot + cold, 6/6 planted) |
| On the c = 1 tails, one coset prime is lethal by itself (757 at weight 16, 530713 at co-weight 8/9) | MEASURED; mechanism HEURISTIC (325's cyclotomic-coordinates reading) |

## Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Base-period premise fix (73) | PROVED | method | — | — |
| Weight-18 tail fold (j mod 72) | PROVED fold + COMPUTER-ASSISTED | D | periodic | No |
| **Weight 18 ⇒ wt₃(2ⁿ) ≥ 20** | COMPUTER-ASSISTED | D | finite window + tail fold | No |
| **Co-weight 9 ⇒ wt₃(2ⁿ) ≤ D − 10** | COMPUTER-ASSISTED | D | leaves + tail fold (j mod 432) + relay lemma | No |
| Unbounded-weight 2ⁿ ∈ 𝒞₃ | OPEN | — | aperiodic | **Still the empty cell** |

## #406 standing scoreboard (counterexamples 2ⁿ ∈ 𝒞₃, n > 8)

| Axis | Before | After 338 |
|---|---|---|
| weight | ≥ 18 (325) | **≥ 20** |
| co-weight | ≤ D − 9 (324) | **≤ D − 10** |
| run count R | ≥ 5 (337) | unchanged |
| A_Q | ≥ 13 (290) | unchanged |
| shadow census | S₃ ≤ 18 only for n ≤ 36 (to 600) | **S₃ ≤ 20 only for n ≤ 37 (to 1000)** |

---

## Where this points

**Each rung is now minutes, not hours.** That's the honest read: these are finite rungs on an aperiodic ladder, and the empty cell hasn't moved. But the cost curve is worth recording:
- Weight 18 took 7.5 min in total.
- Co-weight 9 took about 25 min, hot plus cold.

**The striking pattern is one-prime lethality on the c = 1 tails.**
- 757 alone kills the weight-16 tail.
- 757 kills all but 0.04% of the weight-18 tail at period 18.
- 530713 alone kills the co-weight 8 and 9 tails.

With planted c ≠ 1 tails, those same filters let real survivors through. So it's a property of c = 1, not of the filter.

If that could be turned into a proof from the cyclotomic coordinates of 3³⁶ − 1, it would close every weight's tail fold at once. That's the most valuable pen-and-paper target on this axis. It's the same "a coset of 2 can't land" mechanism as the depth-10 eviction in 337, read in the odd primes instead of in the 2-adics.

**Next rungs.** At weight 20 the tail is 9 + 9 at period 18, which is C(26, 9) = 3.1M rows, still small. Co-weight 10 should go the same way.
