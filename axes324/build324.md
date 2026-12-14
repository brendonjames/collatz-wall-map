# Build 324: Pushing #406's two newest axes (co-weight s = 8, run count R = 4)

Folder: `axes324/`. Scripts: `scripts/eng324.py` (the coset-sieve engine), `scripts/axes324.py` (every mode below), `scripts/ghost324.py` (the ghost box). Raw outputs: `raw/`.

Every floor here is about counterexamples 2ⁿ ∈ 𝒞₃ with n > 8, where 𝒞₃ means base-3 digits all in {0, 1}.

---

## The short version

**Co-weight s = 8 is closed (COMPUTER-ASSISTED).** No power of two past 2⁸ is a {0,1}-trit number with exactly 8 zero trits in its window, padding included. Combined with s ≤ 7 from 311, the ceiling moves to **wt₃(2ⁿ) ≤ D − 9**.

The tree split exactly as the brief predicted:
- The leaves j = 1..20 (first zero at j) took 44 node evaluations: 43 lens kills and 1 relay kill.
- The tail j ≥ 21 folds onto j mod 432, and all 432 residues are dead.
- The one thing that walked all the way down the tree was the real 2⁸ padded to D = 12, zeros {3,4,6,7,8,9,10,11}. It stayed alive at every node until all 8 zeros were pinned, and then the relay lemma killed its off-anchor lift. That is exactly the "true disguise survives until the relay" control the protocol asks for.

**R = 4 in base 3 reduces to one explicit equation (COMPUTER-ASSISTED reduction; the equation itself is OPEN).** Every branch of the run-count tree dies except the two-pair ghost on the 1110010 prefix:

  2⁹(2ᵃ − 1) = 3^a3 (3^c1 − 1) + 3^a4 (3^c2 − 1),  with 7 ≤ a3 < a3 + c1 < a4 < a4 + c2.

That equation has no solution in a large exact box: a3 = 7..20, and for each a3 every a = 2·3^(a3−1)·t with t ≤ 300,000 and 3 ∤ t. That is 2.8 million exponents. Outside that box it is OPEN.

**Base-5 R = 4 closes completely (COMPUTER-ASSISTED), all-ones fold included.** It has no ghost at all, which fits the brief's "no deep 2-adic anchor" reading.

**P0.1 is stronger than briefed (PROVED).** 3^D0(3ᵘ − 1) ≠ 2⁹(2ᵛ − 1) for every D0 ≥ 0, and the proof only needs two primes, 193 and 257, not four.

---

## P0. Premise checks (`raw/P0.txt` = `P0_1_relay.txt` + `P0_2_mitm.txt`)

### P0.1 The padded 2⁸ relay, for every padding at once (PROVED)

First the anchor:

  2⁹ + 1 + 2(3³ + 3⁴ + 3⁶ + 3⁷ + 3⁸ + 3⁹ + 3¹⁰ + 3¹¹) = 531441 = 3¹² ✓

The trits of 2⁸ padded to D = 12, low first, are 1 1 1 0 0 1 0 0 0 0 0 0.

**Lemma.** For every D0 ≥ 0 and all u, v ≥ 1: 3^D0 (3ᵘ − 1) ≠ 2⁹ (2ᵛ − 1).

1. 2ᵛ − 1 is odd, so the whole 2-part of the right side is 2⁹. On the left, 3^D0 is odd, so v2(3ᵘ − 1) = 9. For u odd, v2(3ᵘ − 1) = 1; for u even it is 2 + v2(u). So u is even and **v2(u) = 7 exactly**.
2. Then 16 | u. 3 has clock 16 mod 193, so 193 | 3ᵘ − 1, so 193 | 2ᵛ − 1. The 2-clock of 193 is 96, so 96 | v, and in particular 16 | v.
3. 2 has clock 16 mod 257, so 257 | 2ᵛ − 1, so 257 | 3ᵘ − 1. The 3-clock of 257 is 256, so 256 | u, which means v2(u) ≥ 8. That contradicts step 1. ∎

**Yes, and:**
- The brief's relay starts at 19 → 41. You don't need that front half. The 2-adic ceiling in step 1 (v2(u) is exactly 7) hands you 16 | u directly, and that feeds 193.
- D0 never appears anywhere in the argument. So one lemma kills the off-anchor lift of padded 2⁸ for every co-weight and every padding at once, not just D0 ≥ 8.
- The other two padded anchors (2⁰ padded to D = 9, 2² padded to D = 10) satisfy the identity too. They die for a simpler reason: their 2^(n+1) is 2 or 8, not 0 mod 2⁶, so the 2⁶ lens rejects them.

Box check: D0 < 40, u < 300 gives 0 solutions. The identity 3^D0 (3ᵘ − 1) = 2⁹(2ᵛ − 1) never holds there.

### P0.2 The 3 + 3 signed meet-in-the-middle at L = 144

- **Row count, one small correction.** The 3-multisets mod 144 number C(146, 3) = **508,080**, not 507,980. They build in 0.04 s.
- **Speed.** One class takes 0.01–0.3 s on planted nodes and 0.4–2 s on real nodes. A whole node (64 classes of n mod 2⁷) takes about 2 s.
- **Soundness.** The planted 2423·2¹³ = 19,849,216 has trits 1100000110011011 low first (the brief's string is the low-first reading). It stays ALIVE at every path node k = 2..11.
- **Contrast.** Real c = 1 nodes behave differently. 110 dies outright with base 0. 10 keeps 23,616 base survivors, which 8 different lens primes then chew up.

---

## E2. Run count R = 4

### The tree in base 3 (`raw/E2_R4_base3.*`)

The equation, with the first run starting at trit 0:

  2^(n+1) + 1 = 3^e1 − 3^e2 + 3^e3 − 3^e4 + 3^e5 − 3^e6 + 3^e7.

How the tree is built:
- Grow the prefix trit by trit.
- At each node, the fixed boundaries go into the constant, and the free ones split into a + multiset and a − multiset. Those meet in the middle on a 59-bit base modulus (big primes plus 2⁶). Survivors are then lifted through the coset lenses at 144 and 432.
- An all-ones prefix of length 21 pins n mod 2·3²⁰. Every lens prime has a 2-clock whose 3-part is at most 3²⁰, so past that depth the verdict only depends on j mod 432. That makes the all-ones ray a finite fold.

| node type | count |
|---|---|
| all-ones prefixes (levels 0..20) | 21 |
| alive and refined | 13 (every one dies by level 10) |
| dead | 32 |
| ghost prefix 1110010 | 1 |
| all-ones fold, j ≥ 21, j mod 432 | 0 of 432 alive |

Wall time: 302 s. **Everything closes except the ghost.**

### Why the ghost is a ghost

On 1110010 the first three boundaries are pinned: 3³ − 3⁵ + 3⁶ = 513 = 2⁹ + 1. What is left is exactly 2⁸ plus two more runs on top:

  2⁹(2ᵃ − 1) = 3^a3 (3^c1 − 1) + 3^a4 (3^c2 − 1),  a = n − 8.

The lenses can't touch this, and there is a mechanical reason. Pick any lens prime G with 3-clock d and 2-clock o. Take a ≡ 0 mod o, so 2ᵃ − 1 ≡ 0 mod G and the left side vanishes. Take c1 ≡ c2 ≡ 0 mod d, so each pair 3^(·)(3^c − 1) vanishes too. That residue is a perfectly good solution of every finite congruence. Locally, the ghost looks exactly like 2⁸ itself. Any finite set of lenses sees a true solution in that residue class, so it can never kill it.

**R = 3 regression (`raw/E2_R3_regress.*`).** The same ghost prefix shows up, but with only one free pair. The ghost equation becomes 2⁹(2ᵃ − 1) = 3^a3 (3^c1 − 1), which is the P0.1 lemma with D0 = a3. Dead. **R = 3 stays closed**, and the R = 3 tree reruns in 4 s.

### What we can do to the R = 4 ghost (`scripts/ghost324.py`, `raw/E3_ghost_box.txt`)

Three exact mechanical moves:

- **(G1) 3-adic depth.** The bracket (3^c1 − 1) + 3^(a4 − a3)(3^c2 − 1) is ≡ −1 mod 3, so v3(2ᵃ − 1) = a3 exactly. That gives a even, v3(a) = a3 − 1, so **2·3^(a3−1) | a** with the cofactor t not divisible by 3. At a3 = 7 that is the brief's 1458 | a.
- **(G2) The top is pinned by size.** 3^(a4+c2) > 2⁹(2ᵃ − 1) > 3^(a4+c2) − 3^a4 ≥ (2/3)·3^(a4+c2). So T = a4 + c2 is the unique integer with 3^T in (X, 1.5X], where X = 2⁹(2ᵃ − 1). If no such T exists, that a is dead on the spot.
- **(G3) The rest is one test.** Y := 3^T − 3^a3 − 2⁹(2ᵃ − 1) must equal 3^b3 (3^m − 1) with b3 = a3 + c1 > a3 and m ≥ 1. So v3(Y) > a3, and Y/3^v3(Y) + 1 must be a power of 3. Checked mod 3⁸⁰, that is one exact test per exponent a.

This is stronger than the 2^1458 − 1 prime relay the brief suggested. The size pin turns two of the three free exponents into consequences of a. What you're left with is one test per a, not a sieve on a 3-dimensional box.

| a3 | a = 2·3^(a3−1)·t, t ≤ 300,000, 3 ∤ t | have a top T | survive (G3) |
|---|---|---|---|
| 7 | 200,000 | 73,817 | 0 |
| 8 | 200,000 | 73,809 | 0 |
| ... | ... | ... | 0 |
| 20 | 200,000 | 73,810 | 0 |

Totals: 2.8 million exponents, 0 survivors, 0 borderline logs. The biggest exponent is about a ≈ 7·10¹⁴ at a3 = 20.

**Pipeline control.** 200 random planted right-hand sides 3^a3(3^c1−1) + 3^a4(3^c2−1) were fed through (G2) + (G3). 200 of 200 recovered T = a4 + c2, b3 = a3 + c1, and a pure power of 3.

**Why it stays OPEN.** What survives is 2ᵃ ≡ 1 + (3^b3 − 3^a3)/512 modulo a very high power of 3. In words: a power of 2 that is 3-adically extremely close to a small number. Each a passes with chance about 3^−(T−b3). So the heuristic count is finite and tiny, and the box agrees (HEURISTIC). But a and a3 are still two infinite dials, and nothing here bounds them.

### Controls

- **Cold rerun (`raw/E2_R4_cold.*`).** Different lens settings: stages 72/144/432, 2⁵, n mod 2⁶, base primes capped at 40 bits (so a different base prime set). Identical verdict: tally {allones 21, alive 13, dead 32, ghost 1}, fold 0/432, only 1110010 open. 47 s.
- **Planted c = 2423 tree (`raw/E2_R4_planted2423.*`).** The full tree with the multiplier switched to 2423. Two fold nodes survive, and both are real solutions:
  - 110000011001101 + boundary at 16 → 2423·2¹³ (the planted one);
  - 100000010001001 + boundary at 15 → 1 + 3⁷ + 3¹¹ + 3¹⁴ = 4,962,304 = **2423·2¹¹**. A second genuine 4-run solution the brief didn't mention, and the engine found it unasked.
- **R = 2 control (`raw/E2_R2_control.*`).** The real 2⁸ (two runs) survives as a 'small' node. That's the true disguise surviving at its own run count.
- **Small n.** The lens path assumes n + 1 ≥ 6. Below that, 2ⁿ ∈ {1, 2, 4, 8, 16}, done by hand.

**A bug the controls caught.** The planted tree first crashed on folds where every boundary is pinned (zero free exponents). Those nodes are now one exact integer check: alive iff the pinned sum is c times a power of 2. The rerun is the one reported above.

### Base 5, R = 4 (`raw/E2_R4_base5.*`)

The equation: 2^(n+2) + 1 = Σ (−1)^(i−1) 5^e_i. Lenses at 60/120/240, 2⁴, n mod 2⁶.

| node type | count |
|---|---|
| all-ones prefixes | 13 |
| alive and refined | 1 (dies) |
| dead | 13 |
| all-ones fold, first zero j ≥ 13, j mod 240 | 0 of 240 alive |

Fold validity: the largest 5-part of any lens prime's 2-clock is 5⁴, and 4 is at most the fold depth 12. **Closed. No ghost.**

Base 5 has no 2⁸-style anchor to cast a shadow. A direct scan agrees: 2ⁿ has only {0,1} base-5 digits for no n in 1..3999 (only n = 0, which is just 1). The engine only treats n ≥ 2. n ≤ 1 is by hand: 1 is 1-run, and 2 has the digit 2.

### Base 4 (structural control)

Base 4 shares a factor with 2, so the base-4 digits of 2ⁿ are a single 1 or a single 2. Every even power of 2 is a 1-run number. Any method that claimed "R ≥ 5" in base 4 would be lying.

Our engine can't even be set up there: its 2^J filter and every lens need 2 to be a unit with a clock mod q-power primes. That's the coprime switch from the 322 spec. Recorded as a control, not rerun.

---

## E1. Co-weight s = 8

The equation: 2^(n+1) + 1 + 2·Σ_{z∈Z} 3^z = 3^D, |Z| = 8. Equivalently, 2ⁿ = Σ_{i<D, i∉Z} 3^i: a {0,1}-trit number with exactly 8 zeros in a window of D trits, padding allowed.

**The split.** Every case has a first zero j = min Z. I took the leaf boundary at 20 instead of 14 so the tail sits past the fold depth:

- **Leaves j = 1..20 (`raw/E1_co8_leaves_{a,b}.*`).** Node (k, E) means trits 0..k are known, with zeros exactly E. Free zeros r = 8 − |E| ≤ 7. They split into halves ⌈r/2⌉ | ⌊r/2⌋ + the top 3^D, met in the middle on the base primes, then put through the 48/144/432 lenses.
  - Leaves 5..20 die on their own, almost all to 6481 (3-clock 24, 2-clock 810) or to base 0.
  - Leaves 1, 2 (via [1,2]), and 3 refine:
    - [1] and [1,3] die at k = 3;
    - [1,2] dies at k = 4;
    - [3] dies at k = 4;
    - **[3,4] walks: [3,4,6] → [3,4,6,7] → … → [3,4,6,7,8,9,10,11]**. At each step the "no new zero" branch dies to 282429005041 (3-clock 72), and the "new zero" branch is kept alive by 150094634909578633 (3-clock 108).

  That walk is the padded 2⁸ itself, surviving the lens at every level as it must. At 8 pinned zeros the free part is just 3^D: D = 12 is the anchor (the real 2⁸), and D > 12 is the off-anchor lift, which the P0.1 lemma kills.

  Total: 44 node evaluations, **0 open**, about 2.5 min on two cores.
- **Tail j ≥ 21 (`raw/E1_co8_tail_{0,1}.*`).** The bottom j trits are all ones, which pins n ≡ −1 mod 3²⁰ with n even. Every lens prime's 2-clock has 3-part ≤ 3²⁰, so the verdict depends on j only through j mod 432. The 432 residue leaves each have 7 free zeros above j. **432 of 432 dead**, about 10 s each, 13 min on two cores.
- **Small n.** The lenses assume n + 1 ≥ 6. For n ≤ 4, 2ⁿ ∈ {1, 2, 4, 8, 16} = trits 1, 2, 11, 22, 121: none has 8 zeros.

### Controls

- **Planted c ≠ 1 (`raw/E1_co8_planted.txt`).** Random Z of size 8 and D in 16..22, with c the odd part of 3^D − 1 − 2Σ3^z, keeping only those where n + 1 ≥ 8. Six plants: c = 43439, 56395, 10430219, 37715, 76921, 1350029. **6 of 6 planted paths stay ALIVE at every node** from the first zero up to D − 1.
  - My first attempt "failed" on a plant with n + 1 = 5. That was the 2⁶ filter working correctly on a plant that violated its precondition, so I only plant n + 1 ≥ 8 now.
  - A second false failure came from walking the path past the top trit D − 1, where trits don't exist.
- **The real 2⁸ disguise** survives until the relay kill (see the [3,4] walk above).
- **Cold rerun.** Same verdict everywhere: 20/20 leaves and 432/432 tail residues dead (see the cold-rerun section below).
- **Base 5 co-weight.** Not run: the base-5 engine has no co-weight mode yet. The base-5 control is on the R axis only. Noted as a gap.

---

## Status ledger

| Finding | Status |
|---|---|
| 3^D0(3ᵘ−1) ≠ 2⁹(2ᵛ−1) for every D0, via 193 and 257 | **PROVED** |
| 3 + 3 MITM at L = 144: 508,080 rows, sound on planted 2423·2¹³ | COMPUTER-ASSISTED |
| Co-weight s = 8 closed ⇒ wt₃(2ⁿ) ≤ D − 9 for n > 8 (hot + cold agree) | **COMPUTER-ASSISTED** |
| R = 4 base 3 reduces to the single two-pair ghost equation | **COMPUTER-ASSISTED** |
| Ghost: 2·3^(a3−1) ∣ a (G1), top pinned by size (G2), one test per a (G3) | PROVED (mechanics) |
| Ghost has no solution for a3 ≤ 20, t ≤ 3·10⁵ | COMPUTER-ASSISTED (finite box) |
| Ghost has no solution at all | **OPEN** (HEURISTIC: expected count finite and tiny) |
| runs₁(2ⁿ) ≥ 5 for n > 8 | CONDITIONAL on the ghost being empty |
| Base-5 {0,1}, R = 4 closed (with fold) | COMPUTER-ASSISTED |
| Planted 2423 tree also finds 2423·2¹¹ = 1 + 3⁷ + 3¹¹ + 3¹⁴ | COMPUTER-ASSISTED (exact) |

## Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| All-padding 2⁸ relay lemma (193, 257) | PROVED | A | — | No |
| Co-weight s = 8 closed; wt₃(2ⁿ) ≤ D − 9 | COMPUTER-ASSISTED + PROVED relay | D | finite window + tail fold (j mod 432) | No |
| R = 4 base 3: everything but the ghost | COMPUTER-ASSISTED | D | R + all-ones fold | No |
| R = 4 two-pair ghost | OPEN; box-checked | — | two infinite dials (a3, t) | yes (ghost thread) |
| Base-5 R = 4 | COMPUTER-ASSISTED | D (control) | R + fold mod 240 | No |
| Ghost size pin (G2/G3) | PROVED (mechanism) | method | — | — |
| Unbounded-weight / unbounded-R 2ⁿ ∈ 𝒞₃ | OPEN | — | aperiodic | **Still the empty cell** |

**No wall break.** Every closure here is a finite set of residues plus a clock, the same shape as the 432-folds before it. The ghost is the interesting object. It is the first place where local lenses provably can't help, because the residue class of 2⁸ is a true local solution. What kills it, if anything does, has to use size (G2) and 3-adic closeness (G3) together. That is the archimedean-meets-3-adic pinch the empty cell keeps pointing at.

## Standing benchmarks after Build 324 (counterexamples 2ⁿ ∈ 𝒞₃, n > 8)

| Axis | Before | After 324 |
|---|---|---|
| co-weight | ≤ D − 8 (311) | **≤ D − 9** |
| run count R | ≥ 4 (313) | ≥ 5 **outside one ghost equation** (box-checked to a ≈ 7·10¹⁴) |
| weight | ≥ 16 (311) | unchanged |
| A_Q | ≥ 13 (290) | unchanged |
| padded-2⁸ lift | killed per co-weight | **killed for every padding at once (PROVED)** |

## Where this points

- **The ghost.** Turn (G3) into a real sieve on a: Y + 3^b3 ≡ 0 mod 3^(T−c2) wants 2ᵃ in a tiny 3-adic ball around a small number. Pair that with the size pin. If the 3-adic closeness can be bounded against the archimedean one, the two dials (a3, t) collapse and R = 4 closes outright.
- **s = 9.** The same leaf/tail split should work. The free zeros are then ≤ 8, so the halves are 4-multisets: C(147, 4) ≈ 1.9·10⁷ rows at L = 144. Heavy but feasible with a deeper first stage.

## Cold rerun of co-weight s = 8

**The cold verdict is identical: 20 of 20 leaves are dead and 432 of 432 tail residues are dead.** The settings: n mod 2⁶ instead of 2⁷, 2⁵ instead of 2⁶, and a different base prime set (40- or 50-bit budget instead of 59).

- **Tail (`raw/E1_co8_tail_cold_*`).** Stages 72/144/432 with 40-bit base primes. All 432 residues are dead, about 22 s each, 52 min on three cores. Every residue is now killed by 282429005041 (3-clock 72) rather than 6481. So the cold run reached the same verdict through a different lens.
- **Even leaves (`raw/E1_co8_leaves_cold_b.*`).** Same stages, 40-bit base. 10 of 10 dead.
- **Odd leaves 5..19 (`raw/E1_co8_leaves_cold_a_part1.log`).** Stages 72/144/432 with 50-bit base. All dead.
- **Leaves 1 and 3 (`raw/E1_co8_leaves_cold_c.*`).** Stages 48/144/432, 2⁵, n mod 2⁶, 50-bit base (769 now joins the base set). 14 certificates, 0 open.
  - The refinement tree has the same shape as the hot run, node for node.
  - It includes the same [3,4] → … → [3,4,6,7,8,9,10,11] walk of the real padded 2⁸, which ends at the relay lemma.

**An engineering note.** The 72-first cold engine on leaves 1 and 3 ran out of memory twice: over 12 GB, because 7 free zeros × a 2⁷ lift grid on a weak 40-bit base. Those two leaves went back to a 48-first stage, still with the cold base, 2⁵ and n classes.

## Files

- `scripts/eng324.py`: the engine (base primes, MITM, coset lenses, classes of n mod 2^A).
- `scripts/axes324.py`: modes P01, P02, COLEAF, COTREE, COTAIL, COPLANT, RTREE. COLD=1 switches every engine to the cold settings.
- `scripts/ghost324.py`: the ghost box (G1–G3).
- `raw/`: P0.txt, P0_1_relay.txt, P0_2_mitm.txt, E1_co8_* (leaves, tail, planted, cold), E2_R2_control, E2_R3_regress, E2_R4_base3, E2_R4_cold, E2_R4_planted2423, E2_R4_base5, E3_ghost_box.txt.
