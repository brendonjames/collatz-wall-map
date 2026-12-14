# Build 325: #406 weight 16 (wt₃(2ⁿ) ≥ 18), the S₃ ≤ 18 shadow census, and the 48-build master brief

Folder: `weight16_325/`.
- Scripts: `scripts/w16engine.py` (engine), `scripts/weight16_325.py` (driver: PLANT, TAIL, TREE), `scripts/census325.py`, `scripts/verify325.py` (coverage walk), `scripts/mkbrief325.py` (master-brief patcher).
- Raw output: `raw/`.
- Master brief: `harness294/MASTER_BRIEF_278_325.md`.

Every floor is for counterexamples 2ⁿ ∈ 𝒞₃ with n > 8.

---

## The short version

**Weight 16 is closed, so wt₃(2ⁿ) ≥ 18 (COMPUTER-ASSISTED).**
- The empty tail folds onto j mod 72, and all 72 residues are dead.
- The shallow tree (63 level-6 patterns plus the 14 leaves (j, [j]) for j = 7..20) closes with 86 certificates.
- The coverage walk from the root uses 87 certificates and leaves 0 uncovered branches.
- 8 of 8 planted c ≠ 1 solutions survive.
- A cold rerun (swapped halves, swapped prefilter, weakest lens first, n mod 2⁶ instead of 2⁷) gives the identical 86 + 72 verdict.
- The whole thing took about 7 minutes on 4 cores, not the briefed 35–40.

**The weight-16 anchors behave as they must.** 2²⁰, 2²⁴ and 2²⁶ sit at level 6 as real relaxed identities. They stay alive until refinement passes their lowest 2-trit (trit 7, 10 and 10). Then they die to the 3¹² prime 282429005041. The 3¹⁸ prime was never needed.

**P0.2 caught a premise slip, and the fix is the interesting part.** The briefed "2⁶⁴ at L0 = 36" base doesn't exist:
- 109 doesn't divide 3³⁶ − 1 (its 3-clock is 27);
- the exact base at period 36 is only 5·7·13·19·37·73·2⁴, which is 29 bits;
- 757 and 530713 do divide 3³⁶ − 1, but their 2-clocks carry 7 and 91, so a class of n can't pin 2ⁿ mod them.

**Yes, and:** they are still usable as **coset filters on the pairs** the base produces. On the real (c = 1) problem those two filters turn out to be lethal on their own.

**Shadow census (COMPUTER-ASSISTED).** For n ≤ 600, S₃(2ⁿ) ≤ 18 only for n ≤ 26 and n = 36. Every weight-16 anchor has its lowest 2 at trit ≤ 10.

**E2.** `MASTER_BRIEF_278_325.md` is written. The harness self-test passes, and `universal_seam.py --verify` passes 30 of 30.

---

## P0. Premise checks

### P0.1 Shadow census to n ≤ 600 (`raw/P0_1_census.txt`, `.json`)

**What makes an anchor.** A relaxed weight-16 anchor is 2ⁿ = 1 + 15 powers 3^e with e ≥ 1 and repeats allowed. That needs three things:
- n even, so 2ⁿ ≡ 1 mod 3;
- S₃(2ⁿ − 1) = S₃(2ⁿ) − 1 ≤ 15 with the same parity (each split 3ᵃ → 3·3^(a−1) adds 2 terms);
- enough room to split, (2ⁿ − 1)/3 ≥ 15, so n ≥ 6.

So the anchors are the even n ≥ 6 with S₃(2ⁿ) ≤ 16.

**What the scan found:**
- **S₃(2ⁿ) ≤ 18 only for n ≤ 26 and n = 36.** Nothing in 37..600.
- S₃ = 16 exactly: n = 15, 19, 22. S₃ = 18: n = 21, 36.
- Weight-16 anchors: n = 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26.
  - 2⁸ has no 2-trit at all.
  - The other ten have their **lowest 2 at trit ≤ 10** (the deepest is n = 24, at trit 10) and their highest 2 at trit ≤ 14.
  - So every anchor dies to a lens reading n to about 11 trits, and the 3¹² prime covers that easily. The brief's guess was "≤ 17, well within 3¹⁸", and it holds with room to spare.
- S₃(2ⁿ) is even for every n ≥ 1 (digit sum ≡ value mod 2). That's why weight 16 is followed by weight 18.

**Which anchors can show up in the tree.** A leaf's fixed exponents form a set, so an anchor can only appear under a level-6 pattern if its trits 1..6 have no 2. That leaves 2²⁰ (1101011202221), 2²⁴ (1010001010211101) and 2²⁶ (11110011112000211). The new S₃ = 16 anchor n = 22 (12111120002212) has a 2 at trit 1, so it can never sit in any leaf. Those three are exactly the anchors the tree met.

### P0.2 The base period, honestly (`raw/P0_2_*`)

| L0 | primes dividing 3^L0 − 1 | exact-usable (2-clock = 2ᵃ3ᵇ) | exact bits (+ 2^J) | half table |
|---|---|---|---|---|
| 36 | 5, 7, 13, 19, 37, 73, 757, 530713 | 5, 7, 13, 19, 37, 73 | 25 + 4 = **29** | C(42,7) = 26,978,328 |
| 48 | 5, 7, 13, 17, 41, 73, 97, 193, 577, 769, 6481 | 5, 7, 13, 17, 73, 97, 193, 577, 769 | 53 + 6 = 59 | C(54,7) = 177,100,560 |
| 72 | … + 282429005041 | the same six as at 36 | 25 + 5 | C(78,7) = 2.6·10⁹ |

**Why the brief's product fails:**
- **109 isn't on the list.** Its 3-clock is 27, and 27 doesn't divide 36.
- **757 and 530713 can't be exact base primes.** The exact base needs c·2ⁿ mod p to be known per class of n. A class pins n mod 4 (from 2-parts) and mod 2·3ᵏ (from the 3-adic level), and nothing else. 757's 2-clock is 756 = 4·27·7, and 530713's is 66339 = 3⁶·91, so 2ⁿ mod them is only known up to a coset of size 7 and 91.
- **2⁴, not 2⁶.** 36 is divisible by 4 but not 8, so 3^e mod 2^J has period dividing 36 only for J ≤ 4.

**So the pipeline is:**
1. **Exact base on 29 bits.** That gives about 10⁶ candidate pairs per class.
2. **Coset prefilter.** Each pair's sum mod 757 must land in the 7-element coset, and mod 530713 in the 91-element coset (lookup tables).
3. **Lift to 72.** Every survivor's 2^r lifts mod 72 face the 72-lenses (282429005041, 6481, 41), with n refined mod 2⁷.
4. **108-stage.** The 3¹⁸ prime 150094634909578633 was held in reserve and never needed.

**Classes.** The exact primes' 2-clocks have 2-part at most 4, so only n mod 4 is enumerated. With parity fixed, that's 2 classes per leaf. That is why one tail leaf costs only 10–25 s, even with 27M-row halves.

**Planted controls** (`raw/P0_2_plant_tree.txt`, `raw/P0_2_plant_tail.txt`): c·2ⁿ = 1 + 15 powers of 3, with c odd > 1 and n ≥ 7.
- **Tree plants.** Exponents in 1..39, with at least one ≤ 6, run on their level-6 leaf: **4 of 4 ALIVE**. Example: seed 3 has E = [3] with r = 14 free, 9.5M base pairs, 3,432 after the prefilter, 1 distinct survivor (the plant), 16,386 lifts. 2–17 s each.
- **Tail plants.** Exponents in 21..89, run on (j, [j]) at their own j: **4 of 4 ALIVE**. 11–29 s each.
- Each plant comes out as exactly 1 distinct survivor. The many pairs behind it are the C(r, h) ways of splitting one multiset into two halves.

---

## E1. Weight 16

The equation: c·2ⁿ = 1 + 3^e₁ + … + 3^e₁₅, with 1 ≤ e₁ < … < e₁₅. Leaf (k, E) means the exponents ≤ k are exactly E, and the other r = 15 − |E| are > k.

### E1.1 The tail (j, [j]) for j ≥ 21 (`raw/E1_tail_{A,B}.*`)

The tail leaf has K = 1 + 3ʲ and 14 free exponents, split 7 + 7. On it, n ≡ 0 mod 2·3^(j−1), which is ≡ 0 mod 2·3²⁰ for every j ≥ 21.

**Why the fold is exact.**
- Every lens prime's 2-clock has 3-part ≤ 3¹⁸ ≤ 3²⁰, so the n-class is identical for all j ≥ 21.
- The base sees j only through 3ʲ mod its primes and mod 16, which means through j mod 36.
- The 72-lenses see j through j mod 72.

So the verdict on (j, [j]) depends only on j mod 72. I ran all 72 residues as j = 432 + ρ.

**Result: 72 of 72 dead.**
- There were 435,562,548 base pairs in total, about 6 million per residue.
- **Every single one was killed by 757** in the hot run.
- In the cold run, with the prefilter order swapped, **every single one was killed by 530713 instead**.

So on the real tail, either coset filter alone is lethal. The planted tails show this isn't a bug: they get 1,346–3,432 pairs through both filters.

The mechanics, as far as I can see:
- On the tail, n ≡ 0 mod 4·3²⁰. That puts 2ⁿ in the 7-element subgroup mod 757 and the 91-element subgroup mod 530713.
- Meanwhile the six exact primes are exactly the other cyclotomic pieces of 3³⁶ − 1 (Φ₄(3)/2, Φ₆, Φ₃, Φ₁₈ = 19·37, Φ₁₂).
- So the base congruences pin the 15-term sum in those "coordinates", and the two remaining coordinates (Φ₉ = 757, Φ₃₆ = 530713) then can't land in the tiny subgroups.

That reading is HEURISTIC. The kill counts are exact.

### E1.2 The shallow tree (`raw/E1_tree_{A,B}.*`)

**The leaves:**
- every nonempty E ⊆ {1..6} at level 6 (63 leaves);
- (j, [j]) for j = 7..20 (14 leaves).

Alive leaves refine (k, E) → (k+1, E), (k+1, E ∪ {k+1}) up to level 20.

**Result: 86 certificates, 0 open.**

| | count |
|---|---|
| base pairs over all certificates | 152,835,973 |
| after the 757 / 530713 prefilter | 11,412 |
| killed by 757 / 530713 (pairs) | 152,042,132 / 782,429 |
| lifts to 72 killed by 282429005041 / 6481 | 22,642,592 / 96 |
| 108-stage (3¹⁸ prime) used | never |

Only three level-6 leaves survived, and each is a real anchor:

| leaf | anchor | lowest 2 | refinement path | died at |
|---|---|---|---|---|
| (6, [1, 3, 5, 6]) | 2²⁰ = 1101011202221 | trit 7 | → (7, …) | level 7 |
| (6, [2, 6]) | 2²⁴ = 1010001010211101 | trit 10 | (7,[2,6]) → (8,[2,6,8]) → (9,[2,6,8]) → (10, …) | level 10 (e.g. (10, [2, 6, 8, 10]): 24 survivors, every lift killed by 282429005041) |
| (6, [1, 2, 3, 6]) | 2²⁶ = 11110011112000211 | trit 10 | (7,[1,2,3,6,7]) → (8,[…,8]) → (9,[…,9]) → (10, …) | level 10 |

At level 6 the anchors survive every lens, as real solutions must. Once refinement passes the lowest 2, the anchor can no longer be written with a set of exponents. What's left are shadows that agree with it to about 10 trits, and the 3¹² prime reads n to 3¹² and kills them.

### E1.3 Verification

| Check | Result |
|---|---|
| **V1 coverage** (`raw/verify325.txt`) | Walk from the root (0, ()). Every branch ends in a tree certificate or at (20, ()), the folded tail with 72/72 dead. **COMPLETE: 87 certificates used, 0 uncovered branches.** |
| **V2 cold rerun** (`raw/Ecold_*`, `raw/verify325_Ecold.txt`) | The halves swap roles, the prefilter order is swapped, the 72-lenses run weakest first (41 → 6481 → 282429005041), and n is refined mod 2⁶. The same 86 certificates and 72/72 tail, with the same refinement shape node for node. The same 11,412 pairs survive the prefilter, which is order-independent as it should be. The kills spread differently (41: 9.9M lifts, 6481: 1.4M, 282429005041: 2,768). Coverage COMPLETE. |
| **V3 planted** | 8 of 8 survive (4 tree, 4 tail). |
| **V4 anchors** | 2²⁰, 2²⁴ and 2²⁶ survive at level 6 and die exactly one step past their lowest 2. |
| **Small n** | The 2⁴ filter needs n ≥ 4. The census already shows no 2ⁿ with n ≤ 600 in 𝒞₃ beyond 2⁰, 2², 2⁸. |

**Status: COMPUTER-ASSISTED. #406 weight 16 is closed, so wt₃(2ⁿ) ≥ 18 for every counterexample n > 8.**

---

## E2. The master brief (`harness294/MASTER_BRIEF_278_325.md`)

`scripts/mkbrief325.py` patches the 322 brief and checks that every anchor string exists before it replaces it. It adds the following:
- **Headline bullets** for 323 (invariance ⇒ Ψ ≡ 0 for every r and W), 324 (co-weight 8, the all-padding relay lemma, R = 4 down to one ghost) and 325 (weight 16, the 2-clock premise fix).
- **Benchmark rows:**
  - weight floor ≥ 18;
  - co-weight ≤ D − 9;
  - R = 4 reduced to the ghost, so R ≥ 5 is CONDITIONAL;
  - shadow census to n ≤ 600;
  - base-6 cell-block potentials closed at every r and W.
- **Catalog entries 48–50:**
  - shift invariance kills base-6 window sums;
  - local lenses can't kill an anchored ghost;
  - the exact base is set by the 2-clock, not the 3-clock.
- **The rest:** Audit tally additions, §5 rows for 323–325, the §6 supersession line, and a closing paragraph for 323–325.

Re-runs (`raw/E2_selftests.txt`):
- `blindspot_harness.py --selftest` → **SELFTEST PASSED**.
- `xray322/universal_seam.py --verify` → **VERIFY PASSED: 30 of 30 checks**. It has to run from its own folder so that it finds the harness. From a copy it skips 2 checks.

---

## Status ledger

| Finding | Status |
|---|---|
| S₃(2ⁿ) ≤ 18 only for n ≤ 26 and n = 36 (n ≤ 600); anchors' lowest 2 at trit ≤ 10 | COMPUTER-ASSISTED |
| Base period 36 has 29 exact bits, not 64; 757 and 530713 only as coset filters | PROVED (premise check) |
| On the c = 1 tail, 757 alone and 530713 alone each kill every base pair | MEASURED (exact counts); mechanism HEURISTIC |
| **#406 weight 16 closed ⇒ wt₃(2ⁿ) ≥ 18** | **COMPUTER-ASSISTED** |
| Master brief 278–325, harness self-test, seam verifier 30/30 | done |

## Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Shadow census S₃ ≤ 18 to n ≤ 600 | COMPUTER-ASSISTED | D | finite | No |
| 2-clock rule for exact bases (premise fix) | PROVED | method | — | — |
| Weight-16 tail fold onto j mod 72 | PROVED (fold) + COMPUTER-ASSISTED (72 runs) | D | periodic | No |
| **#406 weight 16 ⇒ wt₃(2ⁿ) ≥ 18** | COMPUTER-ASSISTED (coverage complete, hot + cold) | D | finite window + tail fold | No |
| Unbounded-weight 2ⁿ ∈ 𝒞₃ | OPEN | — | aperiodic | **Still the empty cell** |

**No wall break.** Weight 16 fell faster than weight 14 did in 311, because the shorter base period cut the classes to 2 and the half tables to 27M. That's a statement about how cheap each finite rung has become, not about the top of the ladder.

## Standing benchmarks after Build 325 (counterexamples 2ⁿ ∈ 𝒞₃, n > 8)

| Axis | Before | After 325 |
|---|---|---|
| weight | ≥ 16 (311) | **≥ 18** |
| co-weight | ≤ D − 9 (324) | unchanged |
| run count R | ≥ 4 (313); R = 4 reduced to one ghost (324) | unchanged |
| A_Q | ≥ 13 (290) | unchanged |
| shadow census | S₃ ≤ 14 only for n ≤ 26 (to 300) | **S₃ ≤ 18 only for n ≤ 26 and n = 36 (to 600)** |

## Where this points

- **Weight 18.** The tail has 16 free exponents, split 8 + 8. At period 36 that's C(43,8) = 1.5·10⁸ rows per half, about 1.2 GB as int64 plus the uint8 matrix. Heavy but feasible with one or two workers. If the c = 1 coset lethality of 757 and 530713 holds there too, the tail costs almost nothing past the base.
- **The lethality itself.** If "757 alone kills the whole c = 1 tail" could be proved from the cyclotomic coordinates, it would turn the tail fold into a pencil-and-paper statement for every weight at once. That is worth a build of its own.
