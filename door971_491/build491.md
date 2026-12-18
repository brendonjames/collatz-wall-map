# Build 491: nobody lands on (971, 1539), and the age-48 tie hazard is an integer-only effect

**Folder:** `door971_491/`. **Read-only deps:** `door5461_462/` (doors, drift identity, tie-seam sweep), `softtree441/` (landing pairs, the drift product), `reposync411/`, `harness294/`.

## Scripts

| script | what it does |
|---|---|
| `scripts/pow491.py` | exact orbits of 3^b for b = 0..970, every landing pair, plus the exact drift identity at b = 62 |
| `scripts/ladder491.py` | the same walk for b = 0..15600 (gmpy2, 4 processes, 48 s), checked against every rung j = 0..29 of the 306 + 665j ladder |
| `scripts/back491.c` | backward walk of the 341 subtree, keeping only branches whose rest drift stays under the (971, 1539) budget; prunes exactly |
| `scripts/tie491.c` | E2: the tie tube carried in 384-bit arithmetic, driven by a uniformly random 8-adic number (the "pure real") or by integers in [4, 10⁹] |
| `scripts/verify491.py` | 18 checks, including exact Fraction drift products, the bijection lemma, and lethal controls |

## Headlines

1. **No positive integer lands on (971, 1539), and none lands on any later rung of the ladder (PROVED + COMPUTER-ASSISTED).** The proof has two steps:
   - **The gate.** Every rung has 3^N < 2^K < 5·3^N. That forces the seed's part coprime to 6 to be 1, so only seeds 2^a·3^b can land, and only with b < N.
   - **The finite check.** Walking every b up to 15,600 in exact integers finds zero landings on rungs 1–23. Rungs 24 and up have 2^K < 3^N and cannot be landed at all.

   The whole soft-landing ladder has exactly one occupied rung, (306, 485), held by 3⁶²…3⁶⁵ (times any 2^a).
2. **The budget itself is reachable, just never by the right seeds.** The 341 subtree is full of branches whose rest drift fits under (971, 1539)'s 1.5454·10⁻⁶ budget. The smallest is **232789**, which reaches 341 in one step (3·232789 + 1 = 341·2¹¹). These eligible branches have a flat density of **6.6·10⁻⁶ of all odd integers** from 2³⁰ to 2⁴¹. The obstruction is arithmetic, not drift.
3. **E2: the age-48 rise is not in the real numbers (PROVED, then MEASURED at 10⁹).** Feed the tie tube a uniformly random 8-adic number, so that every digit is fresh. The letters are then exactly i.i.d. at every age, and the level-1 hazard sits at 1/8 forever: the measured value is 0.1250 ± 1.5σ out to age 80, and within 2σ to age 119. Feed it integers in [4, 10⁹] and the hazard climbs after the seam, to 0.1271 (+5.6σ) at ages 56–63 and 0.1282 (+5.0σ) at ages 64–71. The deficit 441 found is a property of the integers' tail of zeros, and nothing else.

## P0. The gate: who can land on a mediant at all

A seed x = 2^a·3^b·x′, with x′ coprime to 6, that takes n odd steps and K halvings to reach 1 satisfies

  3^(n+b) · x′ · P = 2^(K−a),  with P = Π (1 + 1/(3y)) over the odd values y on the path, so P > 1.

So its landing pair is (N, K′) = (n + b, K − a), and the excess is eps = K′ − N·log₂3 = log₂(P·x′) > log₂x′.

- Every rung (306 + 665j, 485 + 1054j) with j ≤ 23 has 0 < eps < log₂5. Equivalently 3^N < 2^K < 5·3^N, which `verify491.py` checks as an exact integer inequality for all 24 rungs. Since x′ is coprime to 6, x′ = 1 or x′ ≥ 5, so **x′ = 1 (PROVED)**.
- Rung 24 onward has 2^K < 3^N, so eps < 0, which no landing can have, since P·x′ > 1 (PROVED).
- So a seed on rung j is 2^a·3^b with b < N_j. The 2^a part only halves first and changes nothing (441). That leaves **a finite list of candidates per rung: 3⁰, …, 3^(N_j − 1).**

So the queue's "search smooth seeds 2^a 3^b 5^c / 3^b + small" goes as follows. Any 5 in the seed, or any "+ small" that breaks the pure power of 3, is ruled out by the gate before any search. Only the 3^b column is live, and it is finite.

## E1. Walking the whole column

**b = 0..970 (`raw/E1_pow_b970.txt`, plain Python integers, 0.5 s).**
- There are 54 distinct landing pairs.
- None has N = 971 and none has K = 1539.
- The best soft landing is (306, 485), at b = 62..65 through 341.
- The exact identity 3^306·P = 2^485 holds as a Fraction at b = 62.

**b = 0..15600 (`raw/E1_ladder_b15600.txt`, gmpy2, 48 s on 4 cores).** This covers every candidate for every rung j ≤ 23 (N₂₃ = 15601).

| rung j | pair | eps | landing seeds |
|---|---|---|---|
| 0 | (306, 485) | +1.47·10⁻³ | b = 62, 63, 64, 65, all via door 341 |
| **1** | **(971, 1539)** | +1.41·10⁻³ | **none** |
| 2–20 | (1636, 2593) … (13606, 21565) | +1.35·10⁻³ … +2.15·10⁻⁴ | none (462 already showed these sit in the drift hole) |
| 21–23 | (14271, 22619) … (15601, 24727) | +1.52·10⁻⁴ … +2.6·10⁻⁵ | **none** (462 left these as live through 5461 or 21845) |
| 24+ | | negative | impossible |

Across all 15,601 seeds there are 150 landing pairs, and the only ones with eps < 0.0015 are (0, 0) and (306, 485).

**Theorem (PROVED gate + COMPUTER-ASSISTED walk).** No positive integer lands on any rung j ≥ 1 of the 306 + 665j ladder. 462 had closed rungs 2–20 for the 3^b family through the drift hole. This build closes rung 1 and rungs 21–23 outright, and the gate shows the 3^b family is all there is.

## E1.B. The eligible branches exist: the 341 subtree under budget

The (971, 1539) landing leaves a rest budget, after the 341 fee, of

  log P_target − log(1024/1023) = 1539·ln 2 − 971·ln 3 − ln(1024/1023) = **1.54537·10⁻⁶**.

`back491.c` walks backward from 341. It keeps a branch only while the summed log(1 + 1/(3y)) over its odd values (341 excluded) stays below that budget. Going backward only adds drift, so the pruning is exact. With the ceiling at 10¹⁵ it visits 1.97·10⁹ eligible nodes in 108 s (`raw/E1_back341_1e15.txt`).

- **The smallest eligible branch is 232789** (rest drift 1.4319·10⁻⁶). It enters 341 directly, by 3·232789 + 1 = 341·2¹¹, and leaves 1.13·10⁻⁷ of the budget unused.
  - `verify491.py` confirms this with an exact Fraction drift product.
  - It also checks every odd x in 215001..232787 exactly and finds none eligible. Anything below 215001 fails on its own first factor.
- **Next smallest:** 620771, 931157, 1655389, 2207185, 2483085, … There are 331 eligible branches below 10⁸.
- **Density by dyadic band** (eligible branches per odd integer):

| band | 2²⁴ | 2²⁸ | 2³² | 2³⁶ | 2³⁸ | 2⁴⁰ | 2⁴² | 2⁴⁴ |
|---|---|---|---|---|---|---|---|---|
| density | 6.56e-6 | 6.49e-6 | 6.59e-6 | 6.61e-6 | 6.60e-6 | 6.61e-6 | 6.58e-6 | 6.48e-6 |

The plateau is **6.6·10⁻⁶ (MEASURED)**. From 2⁴⁵ up the 10¹⁵ ceiling starts cutting branches off, so the numbers fall away.

**Reading it.** Compare this with the full 341 subtree, which holds 3.8% of odd integers (462). About 1 branch in 5,700 of the 341 subtree is (971, 1539)-eligible.

A 3^b orbit merges into the main tree within a few dozen merge classes (54 pairs for b ≤ 970). So the expected number of eligible hits for the family is about 54 × 6.6·10⁻⁶ ≈ 4·10⁻⁴ (HEURISTIC). The exact walk says the real count is 0.

**The q_free record question.** A landing on (971, 1539) would have certified q_free > 1 through the drift identity, with the softest receipt possible below (306, 485). The gate plus the walk say that record seed does not exist. The (306, 485) family stays the softest landing any integer ever makes on this ladder.

## E2. The tie tube driven by a pure real

**Setup (same as 462).**
- The twin map is f(z) = (9z + d)/8, with d ≡ −z (mod 8) in {−3, …, 4}.
- The gap is e_t = f^t(z0 + 1) − f^t(z0), starting at 1. Escape is the first t with e_t ≥ 8.
- At level e the gap steps up exactly when d(a_t) ≤ e − 4. At level 1 that means exactly when the letter is −3.

**The lemma (PROVED).**
- f(z) mod 8^k depends only on z mod 8^(k+1): the letter d depends on z mod 8, and 9z + d is an exact multiple of 8.
- So the first T + 1 letters, and the whole tube history to step T, depend only on z0 mod 8^(T+1).
- The map from residues to letter words is a bijection. `verify491.py` checks this exhaustively at T = 3: 4,096 residues give 4,096 distinct words. In general, the step z mod 8^(k+1) → f(z) mod 8^k is 8-to-1 and the letter of z is its low digit.

Now draw z0 as a uniformly random 8-adic number, which is the honest meaning of "a random real" for a map that reads one base-8 digit per step. Then **the letters are i.i.d. uniform on {−3..4} at every step, forever.** The level-e step-up rate is exactly e/8 at every age, whatever the conditioning on survival, because the next letter is independent of everything before it. In a pure real there is no age effect at all.

`tie491.c` carries z0 as a 384-bit residue, which is exact for 127 steps; escapes past step 120 are censored. A matched integer run starts from z0 uniform in [4, 10⁹], with ages counted from the seam m* = ⌈log₈ z0⌉. Each run uses 10⁹ samples and takes 47 s.

**Level-1 hazard by age (MEASURED).** Each cell gives rate and z-score; the law is 0.125.

| age | 0–7 | 24–31 | 40–47 | 48–55 | 56–63 | 64–71 | 72–79 | 80–87 |
|---|---|---|---|---|---|---|---|---|
| pure real (`raw/E2_real_1e9.txt`) | 0.12500 (−0.8) | 0.12497 (−1.5) | 0.12495 (−0.8) | 0.12494 (−0.6) | 0.12492 (−0.4) | 0.12464 (−1.1) | 0.12596 (+1.7) | 0.12687 (+2.0) |
| integers ≤ 10⁹, age from seam (`raw/E2_int_1e9.txt`) | 0.12498 (−1.9) | 0.12500 (−0.1) | 0.12503 (+0.2) | 0.12549 (+2.2) | **0.12708 (+5.6)** | **0.12824 (+5.0)** | 0.12831 (+3.0) | 0.13046 (+2.8) |

Note that the real stream's bins are ages from t = 0, while the integer stream's are ages past the seam. For the real stream the whole run is "before the seam". In the real column, the two +1.7 and +2.0 cells at ages 72–87 are what you expect from 15 bins of noise. The lemma says the true value there is exactly 1/8.

Both streams reproduce the mean escape time 726/35 = 20.742857: 20.74326 for the real stream and 20.74271 for the integers.

**So the answer to 462's question:** the age-48 rise and the 0.79× deep-tail deficit come entirely from the integer boundary, the 0^∞ tail of base-8 digits that a finite seed shows after its seam. They do not come from any finite-θ correlation in the real map. This replaces 462's θ(9/8)^t heuristic with a sharper picture:
- after the seam an integer's letter stream is no longer a fresh digit stream, so the conditional hazard can drift;
- before the seam, and for every pure real, it cannot.

**How this matches 462's 80-bit run.** Integers with a later seam show the same onset by age. Integers and reals agree right up to the seam, and the integers then start to drift about 48 steps after it. The (9/8)^t picture from 462 still explains the timescale (HEURISTIC): the tail of zeros needs a few "digits' worth" of steps before it shows. The lemma explains why the real stream never shows it.

## Verification

`python3 -I -B scripts/verify491.py` gives **18/18 PASS** (`raw/verify.txt`). The checks:
- the gate inequalities for all 24 live rungs and the dead rung 24;
- an independent plain-integer rerun of b ≤ 970;
- the ladder file and a deep spot check at b = 2000;
- the exact drift product of 232789 → 341 → 1, and exact non-eligibility of every odd x below it;
- the backward-walk plateau and the smallest node;
- the bijection lemma, and the residue-dependence lemma;
- the step law;
- both E2 hazard profiles, and both mean escapes.

Lethal controls:
- with the rest budget cut to 1.4·10⁻⁶, 232789 drops out;
- the step law fails for the shifted alphabet {−4..3}.

The harness selftest is in `raw/harness.txt` and the name scan in `raw/namescan.txt`.

## Claim ledger

| claim | tag |
|---|---|
| a landing on rung j ≤ 23 forces the seed to be 2^a·3^b with b < N_j; rungs j ≥ 24 cannot be landed | PROVED |
| no integer lands on (971, 1539) | PROVED + COMPUTER-ASSISTED (b ≤ 970 walked twice) |
| no integer lands on any rung j = 1..23; the ladder's only tenant is 3⁶²…3⁶⁵ on (306, 485) | PROVED + COMPUTER-ASSISTED (b ≤ 15600) |
| smallest (971, 1539)-eligible branch of the 341 subtree is 232789 | COMPUTER-ASSISTED (exact Fractions) |
| eligible-branch density plateau 6.6·10⁻⁶ of odd integers | MEASURED (backward walk to 10¹⁵) |
| expected eligible hits for the 3^b family about 4·10⁻⁴ | HEURISTIC |
| tube history to step T depends only on z0 mod 8^(T+1); letters of a uniform 8-adic number are i.i.d. | PROVED |
| pure-real level-1 hazard is exactly 1/8 at every age | PROVED (lemma); MEASURED at 10⁹ to age 119 |
| integer hazard rises after the seam (+5.6σ at ages 56–63) | MEASURED (reproduces 462 with random sampling) |
| the deficit comes from the integers' tail of zeros, not from the real map | PROVED (real side) + MEASURED (integer side) |

## Next doors

1. **Other ladders.** The gate works for any pair with 3^N < 2^K < 5·3^N. The next family of best upper approximations past 15601 has its own rungs, and each one is again a finite 3^b walk. Walking b to 10⁵ with gmpy2 would take about 2 core-hours and would close every soft pair below N = 10⁵.
2. **Model the tail of zeros.** After the seam, an integer's z_t mod 8^k is a deterministic function of the few nonzero digits. Write the post-seam hazard as an exact average over the finitely many digit patterns at each age. That turns the 462/491 rise from MEASURED into a computed curve.
