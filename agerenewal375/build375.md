# Build 375: the B = 7 rebase bug, the age-lattice renewal model, and where the 34/t constant comes from

Folder: `agerenewal375/` (`scripts/`, `raw/`, this file).

**Synced from disk:** `tuberenewal346/` (build346.md; `windowtube346.c`, `renewal346.py`, `hist346.py`, `steps346.py`; `raw/E1_tails.txt`, `raw/E2_hist_*`, `raw/E2_B5_steps.txt.gz`), `windowtube330/` (build330.md and the B₅ holdout file), `holdout317/` (build317.md, `shardedtube317.c`, the B₅ fresh-cell sweep over (4096, 108253]), `supermart295/`, `lockstep307/` and `harness294/` (master brief and `blindspot_harness.py`).

**Scripts**

| File | What it does |
|---|---|
| `windowtube375.c` | The 346 window engine with the rebase fix, plus three additions: exact 256-bit widths in the STEPS file, the DUMPT/DUMPMOD/DUMPSHORT piece dumps, and counters for the bug trigger. `BUGGY=1` switches the old rebase back on. |
| `shardedtube375ref.c` | Build 317's engine with only the same exact width added. It is the reference. |
| `dumpdiff375.py` | Exact rational diff of two piece dumps. |
| `regress375.sh` | The all-block-size regression. |
| `unfixed375.sh` | Runs the old rebase at small B. |
| `agemc375.c` | The age-lattice model: POP (stationary law) and TAIL (fresh-cell lifetimes). |
| `e1pop375.sh` | Drives the POP runs. |
| `tail375.sh` | Drives the TAIL runs. |
| `ana375.py` | Builds the E1 table. |
| `atoms375.py` | Exact length atoms of a real snapshot, set against the model. |
| `e2theory375.py` | The variance formula v(ℓ) and its proof check, plus C under uniform phase. It uses `renewal346.py`. |
| `tail375.py` | x·P(T > x) for the model runs. |
| `b5tail375.py` | The same for the real B₅ sweep. |
| `sigreal375.py` | Step variance along real trajectories. |
| `shared375.py` and `shared375.sh` | Splits the step variance into the shared-digit and independent-digit parts on real snapshots. |

**Raw (`raw/`)**
- P0: `P0_regression.txt`, `P0_dump_diff_B7.txt`, `P0_unfixed_engine.txt`.
- E1: `E1_TABLE.txt`, `E1_POP_*_A*.txt` (each holds a 2,000-bin histogram), `E1_atoms_B5.txt`, `E1_atoms_B32.txt`.
- E2: `E2_theory_A0.txt`, `TAIL_*.txt` (100,000 lifetimes each), `E2_tail_model.txt`, `E2_B5_tail_317sweep.txt`, `E2_sigreal.txt`, `E2_shared_*.txt`, `E2_shared_check.txt`.
- Controls: `CTRL375.txt`.

**Words.** A *tube* is the map x ↦ λx with λ = p/q, keeping only points whose orbit never lands in a gap (k + a/p, k + (a+1)/p) of width g = 1/p. There are three tubes:

| Tube | (p, q, a) |
|---|---|
| B₃,₂ | (9, 8, 4) |
| B₅ | (5, 4, 2) |
| C2 | (3, 2, 1) |

A *piece* is one surviving closed interval. N is the number of pieces and W their total post-cut width. An edge's *age* is the number of steps since the cut that made it. The *digit* of a piece is d = (integer part of its left end) mod q.

---

## The short version

1. **The B = 7 bug is found, explained and fixed. It was hitting every small block size, not only 7 (PROVED mechanism; COMPUTER-ASSISTED regression).**
   - *What went wrong.* At a block rebase the engine rebuilds an edge's window integer as (R shifted left by the fraction width) OR (the edge's fraction bits), where R = ⌊x_L⌋ mod q^B. The shift helper trims leading zero limbs from its result. When R = 0 that leaves one limb, the copy kept only that limb, and any fraction bits above bit 63 were thrown away.
   - *When it fires.* It needs ⌊x_L⌋ to be divisible by q^B, and an edge old enough that its fraction spills past 64 bits: age ≥ 22 on B₃,₂, age ≥ 32 on B₅.
   - *Why B = 7 and not B = 128.* At B = 7 the divisibility chance is 2⁻²¹ per rebase; at B = 128 it is 2⁻³⁸⁴. On 454000 it fired once, at t = 21,281, on an edge of age 34. Its fraction collapsed from 0.1459 to 3.9·10⁻¹², which widened the piece from 0.0499 to 0.1958. Nine steps later that fat piece split where the true one didn't.
   - *How bad it was.* The same bug wrecks B = 1, 2, 3 and 5. At B = 1 the run diverges at t = 41 and has 894,833 pieces at t = 558, where the true count is 19.
   - *After the fix.* All 18 runs are bit-identical to Build 317's engine at every step: B ∈ {1, 2, 3, 5, 7, 16, 37, 128, 223} on [454000, 454001] to t = 30,000 and on [4171, 4172] to its extinction at 226,797. "Identical" now covers exact widths as well as counts. B = 1 alone survived 3.3 million trigger events on 4171.

2. **The age-lattice model reproduces the real tubes with zero fitted parameters (MEASURED, with a PROVED mechanism).** Because p = q + 1, stretching a point at y + I gives fractional part frac(λy + d/q), where d = I mod q. So a fresh edge (y = a/p or b/p) lands on the 1/q lattice, and everything about the next cut depends on the exact phase plus one digit. Make d a fresh uniform digit each step and you get a model with no free parameters. Here it is against the measurements:

   | | full model | real tube |
   |---|---|---|
   | B₃,₂ W/N | 0.10138 | 0.10135 |
   | B₃,₂ count deficit | 0.292% | 0.29% |
   | B₃,₂ share in the sliver bin [0, 1/18) | 0.372 | 0.374 |
   | B₅ W/N | 0.17613 | 0.17607 |
   | B₅ count deficit | 2.014% | 2.009% |
   | B₅ share in [0, 0.05) | 0.145 | 0.143 |
   | C2 | exactly 1/3, no splits, no deaths | exactly 1/3, no splits, no deaths |

3. **The B₅ "bumps" are exact atoms (COMPUTER-ASSISTED on the real tube, MEASURED in the model).** About 43% of B₅'s pieces have lengths that are exact lattice numbers:
   - 3/20 = 2/5 − 1/4 holds 9.74% of the real pieces against 9.72% in the model;
   - 3/16 holds 4.82% against 4.88%;
   - 7/80 holds 3.11% against 3.11%;
   - 2/5 holds 2.83% against 2.57%.

   Each atom is born at a cut and then rides the stretch ladder: 3/20 → 3/16 → 15/64 → 75/256, multiplying by λ each step until the next cut. The 346 histogram bumps at [0.10, 0.15) and [0.35, 0.40) are the 3/20 and 2/5 atoms, nudged one bin down by float rounding at the bin edges.

4. **The truncated operators K^(A) overshoot before they settle (MEASURED).** On B₃,₂, W/N runs 0.09876, 0.10031, 0.10183, 0.10192, 0.10188, 0.10154, 0.10132, 0.10130 for A = 0, 1, 2, 3, 4, 8, 16, 32. So it does not go "straight to 0.10135". A = 2–4 overshoots by half a percent, and the sequence lands on the full-model value only around A = 16. B₅ behaves the same way. The reason is that an old edge still remembers where it sits inside its allowed stretch, and λ·(that position) mod 1/q is not uniform. Treating the old bulk as uniform phase is a separate approximation from the lattice, and costs about as much as the lattice gains (HEURISTIC mechanism, MEASURED size).

5. **The tail constant is C = 2h₀/σ², with σ² the step variance of the total width per unit width, and h₀ = 1/p (PROVED: the variance formula and h₀; HEURISTIC: the critical-diffusion step; MEASURED: every number).**
   - **The variance of one piece is exact.** Under uniform phase it has three branches. The first, at g = 1/9, is exactly Build 307's 8w²/81 − w³/3.
   - **The independent-digit model.** Uniform phase gives C = 30.6 on B₃,₂ and 21.4 on B₅. The full age-lattice model gives 31.8 and 24.6, and its own simulated tails agree with that.
   - **The real tubes.** The step variance measured along real exact trajectories gives **C = 35.1 on B₃,₂** (225,798 steps of 4171, 29,001 of 454000) and **25.9 on B₅** (399,001 steps of 108252). The measured plateaus are about 34 on B₃,₂ (33–36) and about 25 on B₅ (24.7–26.4).
   - **The real pieces, one at a time, follow the model exactly; the gap is covariance.** On exact real snapshots each piece's own variance over its q possible digits is 0.006996 per unit width on B₃,₂, against the model's 0.006999. On B₅ it is 0.016269 against 0.016261.
   - **The difference is that a real family shares one digit.** Shift a whole family by an integer and every piece's next phase moves by the same 1/q. The variance of the family total over those q common shifts is **8–11% lower** on B₃,₂: 0.006463 on 4171 (2,251 snapshots) and 0.006220 on 454000 (1,991 snapshots). That gives **C = 34.4 and 35.7**. On B₅ it is only 3% lower, 0.015773 over 3,991 snapshots, which gives **C = 25.4**. That is why the independent model already fits B₅ and is short on B₃,₂.

---

## P0. Premises and the block-size bug

### P0.0 What the brief claims, checked

| Claim | Status |
|---|---|
| A fresh edge sits at (pk + c)/q ≡ (k + c)/q mod 1 (since p ≡ 1 mod q): q phases on the 1/q lattice | **PROVED** |
| An age-j edge sits on the q⁻ʲ lattice: x = p^(j−1)(pk + c)/q^j | **PROVED**, and the digit picture below gives the mechanism |
| Uniform phase gives μ* = q/p² | **PROVED in 346**; reproduced here by the A = 0 runs (0.098758, 0.160070, 0.222240) |
| The fresh-cell starting mass h₀ | **Corrected.** The brief wavers between 8/9 and 1/8. The right number in post-cut units is **h₀ = 1/p**. A fresh cell is [j/q, (j+1)/q] in its frame, with j uniform. On B₃,₂ six phases survive whole (1/8) and two lose a slice to the gap (5/72 each), so the average is (6/8 + 10/72)/8 = **1/9**. On B₅ it is (2/4 + 6/20)/4 = **1/5**. The cut slices, 5/72 and 3/20, are the heaviest atoms in item 3. |
| The c_d hazard table of Build 295 | Not re-derived here; the model makes it unnecessary |

### P0.1 Finding the extra piece (`raw/P0_dump_diff_B7.txt`)

I dumped every post-cut piece in exact window form (H, p- and q-exponents, both edge integers and ages), rebuilt each as an exact rational, and diffed the B = 7 and B = 128 sets step by step:

- up to t = 21,280 the two sets are **identical**;
- at **t = 21,281** exactly one piece differs. Its right edge is the same (frac 0.195831298828125, age 5). Its left edge has age 35, and it sits at frac **3.9·10⁻¹²** under B = 7 against **0.1459** under B = 128. The B = 7 piece is 0.1958 wide; the true one is 0.0499;
- the counts agree for nine more steps (the fat piece just rides along), and at t = 21,290 the fat piece takes a cut the true piece never sees. That is 346's extra piece, which lives until t = 21,317.

21,281 = 1 + 7·3040 is a **block start**, and the bad piece is at step s = 0 of its block. So the fault is in the rebase, not in the stepping.

### P0.1 Root cause (PROVED by reading the code against the dump)

At a block end, a piece's edges are x = p^B·H + λ. The rebase picks H′ = ⌊x_L / q^B⌋ and keeps λ′ = x − q^B·H′. For the left edge, λ′ = R + frac(x_L), with R = ⌊x_L⌋ mod q^B. The code builds the new window integer as

  M′ = (R ≪ fb) | (M_L mod 2^fb),  fb = s·age.

The shift helper **trims leading zero limbs** from its result. If R = 0 it returns one limb. The fraction bits were then ORed into the buffer up to limb ⌊fb/64⌋, but the final copy kept only the trimmed limb count. **Every fraction bit from 64 up was dropped.**

Two things have to happen together:
1. R = 0, which means ⌊x_L⌋ ≡ 0 mod q^B. Its chance is q^(−B): 2⁻²¹ at B = 7, 2⁻³⁸⁴ at B = 128.
2. fb ≥ 64, which means an edge of age ≥ 22 on B₃,₂ (s = 3) or ≥ 32 on B₅ (s = 2).

At t = 21,281 the left edge had age 34 at the rebase, so fb = 102 and bits 64–101 were lost. What survived was a fraction below 2⁻³⁸, which matches the 3.9·10⁻¹² in the dump after one more stretch.

**The fix** is one line: keep at least ⌊fb/64⌋ + 1 limbs. The right-edge rebase never had the problem, because its limb count is the maximum of three operands, one of which is the edge itself.

### P0.1 How far the bug reached (`raw/P0_unfixed_engine.txt`)

The old rebase is still in the code behind `BUGGY=1`. I ran it on [454000, 454001] to t = 30,000, with a 120 s cap and a 3 GB cap:

| B | first exact-width difference | first count difference | what happened |
|---|---|---|---|
| 1 | t = 41 | t = 41 | 894,833 pieces at t = 558 (true: 19), then crashed |
| 2 | 237 | 242 | 729,019 pieces at t = 3,953 (true: 138), timed out |
| 3 | 1,087 | 1,087 | 78,945 pieces at t = 20,792 (true: 2,685), timed out |
| 5 | 13,091 | 13,096 | finished; N(30000) = 3,418 against 3,398 |
| 7 | 21,281 | 21,290 | finished; recovered by t = 21,318 (346's finding) |
| 16 | — | — | clean |

So 346 saw only the B = 7 case because 7 was the smallest size it tried. The bug was always there for small blocks. A wrong left edge makes a piece too wide, and too-wide pieces split, so the errors compound. Production runs (B = 128, 37, 223) were never exposed. Over the regression the fixed engine counts zero R = 0 events at B ≥ 16.

### P0.1 Regression after the fix (`raw/P0_regression.txt`; COMPUTER-ASSISTED)

**Exact widths are new.** Build 346 compared counts only, because W was a floating sum whose rounding depends on thread order and block grouping. Both engines now also add up, for every piece, the integer cross·2¹²⁸ + ⌊2¹²⁸·frac(R)⌋ − ⌊2¹²⁸·frac(L)⌋ into a 256-bit total. Integer addition doesn't care about order, so the total depends only on the **set** of pieces. Each STEPS line is `t N(t) W(t)` with W in hex.

| cell | horizon | reference (317 engine) | block sizes | result |
|---|---|---|---|---|
| [454000, 454001] | t = 30,000 | md5 112a8f25…, N(30000) = 3,398 | 1, 2, 3, 5, 7, 16, 37, 128, 223 | **all 9 identical** |
| [4171, 4172] | extinction | md5 e9f2d46c…, **EXTINCT 226,797**, peak 4,986 | 1, 2, 3, 5, 7, 16, 37, 128, 223 | **all 9 identical**, all extinct at 226,797 |

How often the fixed path did real work on 4171:

| B | R = 0 rebases | of which would have hit the bug |
|---|---|---|
| 1 | 39,742,938 | **3,330,376** |
| 2 | 2,483,462 | 207,972 |
| 3 | 206,725 | 17,381 |
| 5 | 2,031 | 166 |
| 7 | 23 | 2 |
| 16, 37, 128, 223 | 0 | 0 |

The counts fall by about q^(−B) per block size, as they should. The B₅ snapshot at t = 50,049 (B = 128) reproduces 346's first B₅ histogram bin for bin, so the fix leaves production runs alone.

---

## E1. The age-lattice renewal model

### E1.1 The mechanism, from scratch

Take a point x = I + y, with integer part I and phase y. One step sends it to

  λx = (q+1)/q · (I + y) = I + I/q + λy,

so **frac(λx) = frac(λy + d/q), with d = I mod q.** Two consequences:
- **The phase update needs one digit and nothing else.** Where the next cut falls is a function of the exact phase y and of d.
- **Fresh edges are lattice points.** An edge born at a gap boundary has y = a/p or b/p. Then λy = a/q or b/q, and one step later it sits at (a + d)/q or (b + d)/q: the 1/q lattice. After j steps it is on the q⁻ʲ lattice. This is 346's g/2 dead zone written as dynamics. j/q never comes closer than g/2 to a gap edge, so a one-step-old edge cannot leave a sliver.

**The model (zero parameters):**
- *State.* A post-cut piece is (y, ℓ, age_L, age_R).
- *Step.* Draw d uniform on {0, …, q−1}, fresh each step. Stretch to [u, u + λℓ] with u = frac(λy + d/q), cut against the open gaps, and keep the closed survivors, degenerate points included.
- *K^(A).* If the piece's youngest edge is younger than A, use this exact phase. Otherwise draw u uniform on [0, 1), which is the "continuous bulk".
- *Special values of A.* A = 0 is exactly 346's uniform-phase law. A = ∞ means no truncation.

The phases are doubles. That is exact for young edges, because their phases are dyadic and the gap edges are not, so they never collide. For old edges it is continuous.

**The stationary law.** `agemc375 POP` runs a population of 10⁶ pieces and resamples back to 10⁶ uniformly after every step. That iterates νK/|νK|. Each run has 200–300 burn-in steps, then 800 measured steps. One-step moments are computed exactly on subsamples: by enumerating the q digits for lattice pieces, and by 4096-point quadrature for bulk pieces.

### E1.2 Results (`raw/E1_TABLE.txt`)

"Deficit" is 346's definition: law minus actual count, per piece per step, (1 − g) + λ·W/N − ρ.

**B₃,₂ (9, 8).** Law μ* = 0.098765. Measured W/N **0.10135**, sliver share 0.365 (one snapshot) or 0.374 (average of 7), deficit **0.29%**.

| A | W/N | ρ | deficit | [0, 1/18) share | deaths/step | splits/step | σ² = ⟨Var S⟩/⟨ℓ⟩ | C = 2(1/9)/σ² |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.098758 | 1.00000 | 0.000% | 0.416 | 0.0396 | 0.0396 | 0.007270 | 30.57 |
| 1 | 0.100314 | 0.99996 | 0.178% | 0.385 | 0.0385 | 0.0385 | 0.007076 | 31.40 |
| 2 | 0.101831 | 0.99989 | 0.356% | 0.371 | 0.0378 | 0.0377 | 0.007030 | 31.61 |
| 3 | 0.101919 | 0.99991 | 0.364% | 0.369 | 0.0375 | 0.0375 | 0.007020 | 31.65 |
| 4 | 0.101878 | 0.99992 | 0.358% | 0.369 | 0.0375 | 0.0374 | 0.007014 | 31.68 |
| 8 | 0.101537 | 0.99997 | 0.315% | 0.371 | 0.0374 | 0.0374 | 0.007002 | 31.74 |
| 16 | 0.101319 | 0.99995 | 0.292% | 0.372 | 0.0374 | 0.0373 | 0.007001 | 31.74 |
| 32 | 0.101296 | 0.99993 | 0.292% | 0.373 | 0.0374 | 0.0373 | 0.006997 | 31.76 |
| **∞** | **0.101379** | 1.00002 | **0.292%** | **0.372** | 0.0373 | 0.0374 | **0.006999** | **31.75** |

**B₅ (5, 4).** Law 0.16. Measured W/N **0.17607**, [0, 0.05) share **0.146**, deficit **2.009%**.

| A | W/N | ρ | deficit | [0, 0.1) share | [0, 0.05) share | σ² | C = 2(1/5)/σ² |
|---|---|---|---|---|---|---|---|
| 0 | 0.160070 | 1.00008 | 0.00% | 0.437 | 0.246 | 0.018667 | 21.43 |
| 1 | 0.167978 | 1.00010 | 0.99% | 0.361 | 0.195 | 0.016967 | 23.58 |
| 2 | 0.175042 | 0.99944 | 1.94% | 0.318 | 0.160 | 0.016420 | 24.36 |
| 3 | 0.176023 | 0.99956 | 2.05% | 0.315 | 0.151 | 0.016367 | 24.44 |
| 4 | 0.176567 | 0.99963 | 2.11% | 0.313 | 0.146 | 0.016339 | 24.48 |
| 8 | 0.176128 | 0.99994 | 2.02% | 0.314 | — | 0.016276 | 24.58 |
| 16 | 0.176048 | 0.99995 | 2.01% | 0.314 | — | 0.016267 | 24.59 |
| **∞** | **0.176133** | 1.00003 | **2.014%** | **0.314** | **0.145** | **0.016261** | **24.60** |

**C2 (3, 2).** Law 2/9. Measured exactly 1/3 with no splits.

| A | W/N | ρ | deficit | deaths | splits |
|---|---|---|---|---|---|
| 0 | 0.222240 | 1.00003 | 0 | 0.108 | 0.108 |
| 1, 2, 3, 4, ∞ | **0.333333** | **1.000000** | **1/6** | **0** | **0** |

How to read this:
- **The full model lands on all three tubes.** W/N 0.10138 against 0.10135, 0.17613 against 0.17607, and 1/3 against 1/3. The count deficit (0.292%, 2.014%, 1/6 against 0.29%, 2.009%, 1/6) and the sliver shares match too. The statistical noise on W/N is about ±5·10⁻⁵ (compare the A = 16, 32 and ∞ rows).
- **ρ = 1 to within 10⁻⁴ at every A on B₃,₂ and B₅** (MEASURED). The lattice moves width around without changing the critical growth rate. That is why the deficit is just λ(μ − μ*): the count law (1 − g) + λμ overshoots by exactly as much as μ sits above q/p².
- **A = 1 already gets 60% of the way** on B₃,₂ (0.10031) and half the way on B₅ (0.16798). That is the fresh-edge dead zone alone.
- **The overshoot at A = 2–4 is real**: 0.1019 against 0.1014, which is 10 standard errors on B₃,₂, and the same pattern on B₅.

**Why the overshoot (HEURISTIC mechanism, MEASURED size).** Truncation replaces an old piece's next phase with a uniform draw. In the full model that phase is still frac(λy + d/q). A post-cut piece of length ℓ has y confined to an allowed stretch of length 1 − g − ℓ. Then λy covers a window of length 1 − λℓ, which is not a whole number of 1/q periods, so u mod 1/q is not uniform even for very old edges. "Old means uniform" is a second approximation, separate from the lattice, and it pushes the other way. It washes out only once A is large enough that pieces with both edges older than A are rare. Here that is A ≈ 16; the fresh-edge share is 0.228 per step.

### E1.3 C2: the closed two-state orbit (PROVED)

In the model on (3, 2, 1), take the piece (y, ℓ) = (0, 1/3), the lock piece [m + 1, m + 4/3]. Then u = frac(0 + d/2) ∈ {0, 1/2} and L = 1/2:
- d = 0: [0, 1/2] is cut at 1/3, leaving (0, 1/3) again. Its right edge is fresh.
- d = 1: [1/2, 1] is cut at 2/3, leaving (2/3, 1/3). Its left edge is fresh.

From (2/3, 1/3): u = frac(3/2·2/3 + d/2) = frac(1 + d/2) ∈ {0, 1/2}, so the same two outcomes follow.

So {(0, 1/3), (2/3, 1/3)} is closed under every digit. Each piece has exactly one daughter of length exactly 1/3. W/N = 1/3, there are no splits and no deaths, ρ = 1, and the count law over-predicts by (1 − g) + λ/3 − 1 = **1/6** per piece per step, 346's number. From a generic start the model falls into this pair within the burn-in at every A ≥ 1 (MEASURED).

The real engine agrees exactly: [4, 8], [5, 6] and [8, 16] hold N = 4, 1, 8 to t = 5,000 at B = 7 and B = 128. Their exact 256-bit widths are exactly 2¹²⁷·N, which means every stretched piece is exactly 1/2 long with zero rounding residue (`raw/CTRL375.txt`).

### E1.4 The B₅ histogram is a forest of atoms (`raw/E1_atoms_B5.txt`, `raw/E1_atoms_B32.txt`)

I re-ran [108252, 108253] (B₅) and [454000, 454001] (B₃,₂) to t = 50,049 with the fixed engine, read every post-cut length as an exact rational, and compared with 10⁶-piece samples of the full model.

**B₅ at t = 50,049 (9,393 pieces):**

| length | where it comes from | real | model |
|---|---|---|---|
| 3/20 | 2/5 − 1/4: a 1/4-lattice edge cut at the gap's left edge | **0.0974** | **0.0972** |
| 3/16 | λ·3/20 | 0.0482 | 0.0488 |
| 7/80 | | 0.0311 | 0.0311 |
| 2/5 | a whole stretch from 0 to the gap | 0.0283 | 0.0257 |
| 15/64 | λ²·3/20 | 0.0263 | 0.0246 |
| 7/64 | λ·7/80 | 0.0234 | 0.0239 |
| 17/80 | | 0.0225 | 0.0234 |
| 35/256 | λ²·7/80 | 0.0166 | 0.0158 |
| 17/64 | λ·17/80 | 0.0132 | 0.0114 |
| 75/256 | λ³·3/20 | 0.0120 | 0.0125 |
| 3/320 | | 0.0101 | 0.0091 |

The share of pieces on an atom of mass ≥ 0.5% is **0.425 (real) against 0.431 (model)**.

Here is the histogram with bin edges nudged up by 10⁻⁶, so each atom counts in the bin where it sits:

| bin | real | model |
|---|---|---|
| [0, 0.05) | 0.138 | 0.145 |
| [0.05, 0.10) | 0.166 | 0.169 |
| [0.10, 0.15) | 0.246 | 0.241 |
| [0.15, 0.20) | 0.124 | 0.127 |
| [0.20, 0.25) | 0.107 | 0.105 |
| [0.25, 0.30) | 0.066 | 0.066 |
| [0.30, 0.35) | 0.032 | 0.032 |
| [0.35, 0.40) | 0.056 | 0.053 |
| [0.40, 0.45) | 0.011 | 0.013 |
| [0.45, 0.50) | 0.027 | 0.025 |
| [0.50, 0.55) | 0.006 | 0.006 |
| [0.55, 0.60) | 0.008 | 0.007 |
| ≥ 0.60 | 0.013 | 0.012 |

So the bumps at [0.10, 0.15), [0.35, 0.40) and [0.45, 0.50) are reproduced to within 0.005. They are the 3/20 atom, the 2/5 atom and the 1/2 atom, sitting just inside the top edge of their bins.

**B₃,₂ at t = 50,049 (2,761 pieces).** The atoms are smaller, because q = 8 spreads the lattice finer. They are 5/72 = 4/9 − 3/8 (2.3% real, 2.0% model), its ladder 5/64, 45/512 and 405/4096, and 7/36 = 4/9 − 1/4. Only 8% of the pieces sit on heavy atoms (7.8% real, 7.6% model). That is why B₃,₂'s histogram looks smooth and B₅'s looks lumpy. The two heaviest atoms in each tube, 5/72 and 3/20, are exactly the slices a fresh cell loses at step 0 (P0.0).

---

## E2. The 34/t constant

### E2.1 The one-step width variance (PROVED; `raw/E2_theory_A0.txt`)

A post-cut piece of length ℓ is stretched to L = λℓ ≤ 1 and placed at uniform phase u. Its daughters' total width is L − G(u), where G(u) = |[u, u + L] ∩ gaps|. As u moves, G is a trapezoid:
- if L ≤ g, it ramps up over a length L, holds at L for a length g − L, and ramps back down;
- if L > g, it ramps over g, holds at g for a length L − g, and ramps back down;
- if L > 1 − g, the complement of the piece (length 1 − L) plays the piece's role against the allowed set.

Squaring the trapezoid and integrating gives

| range | v(ℓ) = Var_u(Σ daughter widths) |
|---|---|
| L ≤ g | g(1 − g)L² − L³/3 |
| g ≤ L ≤ 1 − g | g²L(1 − L) − g³/3 |
| 1 − g ≤ L ≤ 1 | g(1 − g)(1 − L)² − (1 − L)³/3 |

with L = λℓ. The branches join continuously at L = g and at L = 1 − g. The mean is always L(1 − g) = ℓ, which is the exact criticality from 346.

**Checks:**
- exact rational integration over u, splitting at every breakpoint {g, g − L, 1 − L, 1 + g − L}, on 3,004 lengths for each of (9, 8), (5, 4) and (3, 2): **0 failures**;
- the first branch at g = 1/9 is **8L²/81 − L³/3**, Build 307's g(w), exactly.

### E2.2 From variance to tail (critical diffusion picture)

H_t = total post-cut width is a martingale: each piece's daughters have mean width equal to its own. When the population is large and spread over its stationary law, one step adds variance σ²·H, where σ² = ⟨ν, v⟩/⟨ν, ℓ⟩ is the variance per unit width.

A width that moves with zero drift and variance proportional to itself dies like this. If you start it at h, it is still alive at time t with chance ≈ 2h/(σ²t), because conditioned on survival it has grown to about σ²t/2, and the expected width stays h. So

  **t·P(T > t) → C = 2h₀/σ², with h₀ = 1/p** (P0.0).

That is the brief's formula with the right h₀. The step from "zero-drift width with variance ∝ width" to the 2h/(σ²t) law is the HEURISTIC link; everything on either side of it is measured or proved.

### E2.3 The numbers

**Uniform phase (A = 0), exact ν on a grid (1,000/2,000/4,000 bins, extrapolated):**

| tube | σ² | C |
|---|---|---|
| B₃,₂ | 0.0072718 | **30.56** |
| B₅ | 0.0186915 | **21.40** |

**Full age-lattice model, A = ∞:** σ² = 0.006999 gives **C = 31.75** on B₃,₂; σ² = 0.016261 gives **C = 24.60** on B₅.

**The model's own tails (`agemc375 TAIL`, 100,000 fresh cells each, cap 30,000; `raw/E2_tail_model.txt`).** Each cell starts at a uniform 1/q-lattice phase.

x·P(T > x), ± one standard error:

| run | median | x = 10 | 100 | 300 | 1,000 | 3,000 | 10,000 | 30,000 |
|---|---|---|---|---|---|---|---|---|
| model B₃,₂, A = 0 | 38 | 8.51 | 24.31 | 27.76 | 29.51 ± 0.54 | 29.64 ± 0.94 | 32.3 ± 1.8 | 33.6 ± 3.2 |
| model B₃,₂, A = ∞ | 39 | 8.54 | 25.02 | 28.66 | 30.21 ± 0.54 | 30.12 ± 0.95 | 32.9 ± 1.8 | 31.2 ± 3.1 |
| **real B₃,₂, three octaves (346)** | **40** | 8.5–8.6 | 25.8–26.4 | 31.0–31.2 | **33.4–34.8** | 33.0–36.2 | 30.2–36.0 | 22.7–36.6 |
| model B₅, A = 0 | 24 | 7.53 | 17.41 | 19.65 | 20.85 ± 0.45 | 21.69 ± 0.80 | 22.7 ± 1.5 | 22.2 ± 2.6 |
| model B₅, A = ∞ | 27 | 7.87 | 19.45 | 22.41 | 23.89 ± 0.48 | 24.21 ± 0.85 | 25.0 ± 1.6 | 25.8 ± 2.8 |
| **real B₅, (4096, 108253], 20,832 cells** | **27** | **7.87** | 19.73 | 23.27 | **24.72 ± 1.08** | 25.78 ± 1.92 | 26.4 ± 3.6 | 34.6 ± 7.1 |

Three things stand out:
- **Each model's tails climb to its own σ²-prediction.** Uniform phase heads for 30.6 and 21.4; A = ∞ heads for 31.8 and 24.6. The climb is slow because a fresh cell starts far from ν.
- **B₅ is reproduced from start to finish by the independent-digit model.** The median is 27 and 27, and x·P at x = 10 is 7.87 and 7.87. Every later value agrees within the real sweep's error bars.
- **B₃,₂'s model matches the real tube up to about x = 30** (8.54 against 8.5–8.6, and 17.2 against 17.4), but runs about 10% short from x ≈ 300 on: 30 against 34.

### E2.4 Where B₃,₂'s missing 10% comes from: one digit per family (`raw/E2_sigreal.txt`, `raw/E2_shared_*.txt`)

**First, measure σ² on the real tube directly.** Along an exact trajectory, Σ(H_{t+1} − H_t)² / ΣH_t is the step variance per unit width. The drift per unit width is 10⁻⁷ to 10⁻⁶ per step on the two long runs and 6·10⁻⁵ on the short 454000 window, so H really behaves as a martingale (MEASURED).

| run | steps | σ²_real | 2(1/p)/σ² |
|---|---|---|---|
| B₃,₂ [4171, 4172], t ≥ 1000 to extinction | 225,798 | 0.006328 | **35.12** |
| B₃,₂ [454000, 454001], t ≥ 1000 | 29,001 | 0.006311 | **35.21** |
| B₅ [108252, 108253] (346's STEPS file), t ≥ 1000 | 399,001 | 0.015422 | **25.94** (each 100k window: 25.8–26.1) |

So **plugging the real tube's own step variance into C = 2h₀/σ² gives 35 on B₃,₂ and 26 on B₅. The measured plateaus are about 34 and about 25.** The formula works; what the model gets wrong on B₃,₂ is σ².

**Why the real σ² is lower.** In the model every piece draws its own digit. In the real tube a family has **one** integer offset per step. Shift the whole family by an integer j at time t and every piece's next phase moves by the same j/q (λj = j + j/q). So the right alternative outcomes are the q common shifts, not q^N independent ones.

`shared375.py` reads exact snapshots streamed out of the engine every 100 steps. The dumped pieces are already stretched to x_{t+1}, so frac(x_L) = frac(M_L/2^(s·age)) exactly. For each snapshot it computes three things:
- **shared** = Var over j of Σ_i S_i(j), where S_i(j) is piece i's surviving width under the common shift j;
- **independent** = Σ_i Var_j(S_i(j));
- **realized** = (Σ_i S_i(0) − H)², where j = 0 is the digit the real tube actually got.

Each is divided by H, the total post-cut width.

**Check first** (`raw/E2_shared_check.txt`). Σ_i S_i(0) reproduces the engine's exact next-step width W(t+2)/λ to within 6·10⁻¹² at all 19 snapshots tested.

*(A first version of this script stretched the dumped pieces a second time. Its numbers, which happened to land near 34 as well, are void and were overwritten. The table below is the corrected run.)*

| family | snapshots | shared σ² | independent σ² | model σ² (A = ∞) | realized | C from shared | C from independent |
|---|---|---|---|---|---|---|---|
| B₃,₂ 4171, t = 1,000–226,000 | 2,251 | **0.006463** | 0.006996 | 0.006999 | 0.006711 | **34.38** | 31.76 |
| B₃,₂ 454000, t = 1,000–200,000 | 1,991 | **0.006220** | 0.006996 | 0.006999 | 0.006357 | **35.72** | 31.76 |
| B₅ 108252, t = 1,000–400,000 | 3,991 | **0.015773** | 0.016269 | 0.016261 | 0.015857 | **25.36** | 24.59 |

Three readings:
- **The independent column equals the model to four digits on both tubes.** The age-lattice model's per-piece law is right: its ν, its phases and its lattice are the real ones, as seen one piece at a time.
- **The shared column is lower: by 7.6% and 11.1% on B₃,₂, and by 3.0% on B₅.** Pieces of one family are negatively correlated. They are packed with the stretched images of old gaps between them, so a shift that pushes gap mass off one piece tends to push it onto a neighbour (HEURISTIC mechanism). On B₅, with only q = 4 shifts and pieces 75% longer, the packing effect is weaker.
- **The realized steps fall below the independent value.** At the snapshots they are noisy (0.00671 and 0.00636 on B₃,₂). The full trajectories use every step rather than every 100th, and there the realized σ² is 0.00633 and 0.00631, at or below the shared values; that gives C = 35.1 and 35.2 on B₃,₂ and 25.9 on B₅.

**So the constant is C = 2h₀/σ²_family. It comes to 34.4–35.7 on B₃,₂ against a measured plateau of 33–36, and 25.4 on B₅ against 24.7–26.4.** The independent-digit model's 31.8 and 24.6 are what you get by ignoring the family covariance. That gap is small on B₅ and about 10% on B₃,₂.

**Status of the 34/t derivation:**
- σ² formula: PROVED.
- h₀ = 1/p: PROVED.
- C = 2h₀/σ²: HEURISTIC (critical diffusion).
- Independent-digit C = 31.75 / 24.60: MEASURED.
- Real-family C = 34.4 / 35.7 on B₃,₂ and 25.4 on B₅; trajectory C = 35.1 / 35.2 / 25.9: MEASURED.
- The family covariance, −8 to −11% on B₃,₂ and −3% on B₅: MEASURED.

A zero-parameter derivation of the covariance factor (about 0.90 on B₃,₂ and 0.97 on B₅) is OPEN. It needs the joint law of positions inside a family, not just ν.

---

## Controls (`raw/CTRL375.txt`)

| control | must show | result |
|---|---|---|
| ξ = 0 ghost, cell [0, 1] | refused | **GHOST REFUSED, exit 7** (375 engine) |
| [5, 6] on B₃,₂ | dies at 33 | **EXTINCT 33, peak 2** at B = 1, 7, 128, and in the 317 engine |
| all-B invariance | bit-identical N and exact W | **18/18 identical** (P0.1) |
| C2 lockstep (3, 2, 1) | constant N, W/N = 1/3 | N = 4, 1, 8 to t = 5,000 at B = 7 and 128; exact width 2¹²⁷·N every step; model: 1/3, ρ = 1, 0 splits at every A ≥ 1 |
| subcritical 3/2 half tube | ρ = 3/4, μ = 1/6 | **0.7499996 and 0.1666664** |
| uniform-phase reduction | A = 0 reproduces q/p² | 0.098758, 0.160070, 0.222240 (q/p² = 0.098765, 0.16, 0.22222); σ² matches the exact grid value (0.0072703 against 0.0072718) |
| v(ℓ) formula | exact | 0 failures in 9,012 exact rational integrals; equals 307's g(w) |
| `blindspot_harness.py --selftest` | pass | **SELFTEST PASSED** |

---

## Status ledger

| Result | Tag |
|---|---|
| Rebase bug root cause: trimmed limb count when R = 0 drops fraction bits ≥ 64 | **PROVED** (code path plus exact dump) |
| Fixed engine bit-identical to 317 (N and exact W) for B ∈ {1, 2, 3, 5, 7, 16, 37, 128, 223} on 454000 (t ≤ 30k) and 4171 (to 226,797) | **COMPUTER-ASSISTED** |
| The unfixed engine fails at B = 1, 2, 3, 5, 7 (first divergence t = 41, 237, 1087, 13091, 21281) | **COMPUTER-ASSISTED** |
| Phase update frac(λy + d/q), fresh edges on the 1/q lattice, age-j edges on the q⁻ʲ lattice | **PROVED** |
| h₀ = 1/p for a fresh cell | **PROVED** |
| C2: {(0, 1/3), (2/3, 1/3)} closed under every digit, W/N = 1/3, deficit 1/6 | **PROVED** |
| Full age-lattice model: W/N 0.10138 / 0.17613, deficit 0.292% / 2.014%, sliver shares | **MEASURED** (model, from a HEURISTIC fresh-digit assumption) |
| B₅ length atoms (3/20 at 9.7%, 43% of pieces on atoms), real against model | **COMPUTER-ASSISTED** (real, exact) / **MEASURED** (model) |
| K^(A) overshoot at A = 2–4, convergence by A ≈ 16 | **MEASURED**; mechanism **HEURISTIC** |
| v(ℓ) three-branch formula | **PROVED** |
| C = 2h₀/σ² | **HEURISTIC** |
| C values: 30.56 / 21.40 (uniform), 31.75 / 24.60 (full model), model tails agree | **MEASURED** |
| Real trajectory σ² gives C = 35.1 (B₃,₂) and 25.9 (B₅) | **MEASURED** |
| Real per-piece variance equals the model's (0.006996 against 0.006999; 0.016269 against 0.016261) | **MEASURED** |
| Family-shared variance 8–11% below independent on B₃,₂ (C = 34.4, 35.7) and 3% below on B₅ (C = 25.4) | **MEASURED** |
| Zero-parameter derivation of the family covariance factor | **OPEN** |

## Audit 269 table (Build 375)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | Rebase bug and fix. Exact order-independent width. Phase update frac(λy + d/q), lattice ages, h₀ = 1/p, v(ℓ), C2 closed pair (all PROVED). |
| **B** (heights and size) | none new |
| **C** (statistics) | The age-lattice model reproduces W/N, deficits, sliver shares and B₅ atoms with no fitted parameter. The K^(A) overshoot. C = 2h₀/σ² checked three ways. The family covariance (−8 to −11% on B₃,₂, −3% on B₅) explains 34 against 31.75 (MEASURED / HEURISTIC). |
| **D** (finite window) | 18 exact regressions. [4171, 4172] extinct at 226,797 at every block size (COMPUTER-ASSISTED). |
| **Closure axis** | ξ = 0 refused. C2 is a closed two-state lattice orbit, so it is never in the branching regime. |
| **Empty cell** | **Still empty.** The model explains *how* populations live (mean length, atoms, tail constant), and every number says critical: ρ = 1 to within 10⁻⁴ at every A, and the width is a driftless martingale on real trajectories. Critical means every single cell dies with probability one under the model, but the real tube is deterministic. Nothing here rules out one exceptional ξ whose digits keep its family alive forever. |

## Standing benchmarks after 375

| Benchmark | Before | Now |
|---|---|---|
| Window engine | exact at B ≥ 37; B = 7 has one unexplained piece | **exact at every B ≥ 1**, checked to the exact width; the bug and its trigger counts are documented |
| W/N | measured 0.10135 / 0.17607 / 1/3; law 8/81, 4/25, 2/9 | **predicted 0.10138 / 0.17613 / 1/3 with zero parameters** |
| B₅ histogram bumps | unexplained | **exact atoms 3/20, 2/5, 1/2 and their λ-ladders**, real and model within 0.005 per bin |
| Tail constant | C ≈ 34 measured, no theory | **C = 2h₀/σ²**: 31.75 from independent digits, **34.4–35.7** with the family's shared digit, 35.1 from the trajectory variance |
| B₅ tail constant | exponent 1.20 reported | x·P(T > x) plateau ≈ 24–26; model 24.6; shared digit 25.4; trajectory 25.9 |
| Wall break | No | **No** |

## What I'd weld next

- **Derive the family-covariance factor (0.90 on B₃,₂, 0.97 on B₅).** The covariance lives in how a family's pieces are packed. Track pairs of neighbouring pieces with their exact gap between them (a two-piece age-lattice state) and see whether the pair covariance alone accounts for the −10%.
- **A family-level model.** Give a whole simulated family one shared digit per step, with exact relative offsets kept modulo q^K. If the drop is a packing effect it should show up at small K. If not, it is long-range.
- **Use the atoms.** On B₅ almost half the population sits on finitely many exact lengths. A finite-state chain on the atom ladder plus a continuous remainder might give W/N = 0.17607 in closed form.
- **Audit old small-block runs.** 346 used B = 128 throughout, and its B = 7 control is now explained. I have not audited every older note; any result quoted from a run with B ≤ 7 should be rerun on the fixed engine.
