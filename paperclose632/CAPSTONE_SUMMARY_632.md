# Capstone summary, builds 631 and 632: where the wall stands

This is the one-page close-out of the two capstone builds, written to be read cold. It lists every headline result the archive now stands on, every decoupled no-go wall (the theorems about *tools* that tell us which kinds of argument can't reach the empty cell), how each was checked, and the live showcase that re-checks the lot in a few seconds.

Tags mean what they've always meant here: **PROVED** (a hand argument, possibly given exact tables), **COMPUTER-ASSISTED** (exact or outward-rounded computation, regression- and control-checked), **MEASURED** (exact per instance, no uniform claim), **OPEN**. The Key 7.x strict score is **5/7** and neither build moves it.

## What the two capstones added

| # | result | tag | build |
|---|---|---|---|
| 1 | k = 6 block multipliers over all 2^33 window states; **θ\*_6 = 0.49341** < 1/2 (B₃,₂), 0.39155 (B32P); k ≤ 5 identical to 601 | COMPUTER-ASSISTED (exact) + PROVED given tables | 631 |
| 2 | one-digit window states exist for k ≤ 6 and die at exactly k = 7 (B₃,₂); die at k = 3 (B32P); lifting and monotone theorems | PROVED | 631 |
| 3 | one-digit windows reachable inside stratum 1 and stratum 2 for every k = 1..6 (explicit words, exact re-walk) | PROVED | 631 |
| 4 | worst window E_k ≥ 6.9997 through k = 10; B32P's worst windows are lower (the instrument ranks the machines backwards) | COMPUTER-ASSISTED | 631 |
| 5 | **No-Go Wall #9**: finite-memory carry truncation on fixed strata (below) | PROVED + COMPUTER-ASSISTED | 631 |
| 6 | character split of E(1 \| d), E(2 \| d): shares near 4/7 : 1/7 : 2/7, no single character family governs the decay | MEASURED | 631 |
| 7 | lattice pieces m = 5..8 ≤ 0.643484 (were 0.898); **κ(d) ≤ 0.750337 for d ≥ 10, ≤ 0.749427 for d ≥ 21** | COMPUTER-ASSISTED (outward-rounded) | 632 |
| 8 | 545's prefactors 1.2852 / 2.5705 and the rate 0.8927645 unchanged (the window piece 0.970415 dominates) | PROVED given 545 | 632 |
| 9 | **three-bit weight 4 with one odd trit exponent: exactly 6 solutions on all of ℕ⁷** (6, 6, 14, 22, 38, 262) | COMPUTER-ASSISTED (exact) | 632 |
| 10 | Key 7.5 referee 415/415 (`--full`), faults 4/4; showcase 19/19 GREEN in about 4 s | COMPUTER-ASSISTED | 632 |

## Headline theorems the archive stands on

| area | headline | tag | builds |
|---|---|---|---|
| #406, one power of 2 | any counterexample 2^n (n > 8, base-3 digits 0 and 1 only) has at least 52 base-3 ones | COMPUTER-ASSISTED | 482 |
| #406, one power of 2 | co-weight ceiling wt₃(2ⁿ) ≤ D − 13 (hot-leaf cover closed); co-weight 13 dead for first zero j ≥ 5 | COMPUTER-ASSISTED + PROVED | 524, 575, 597, 608, 609 |
| #406, one power of 2 | off the 2^8 shadow ray: wt₃(2ⁿ) ≤ D − 46 | COMPUTER-ASSISTED | 596, 606, 607 |
| #406, one power of 2 | weight ≥ 54 certified on 11,000 of 30,465 parent cells | COMPUTER-ASSISTED | 610, 615, 626 |
| #406, several powers | two-bit and eight-bit weight-3 families closed | PROVED + COMPUTER-ASSISTED | 582, 583 |
| #406, several powers | six-bit weight 3 (22 values); seven-bit weight 3, a = 0 branch closed (57 census values) | PROVED + COMPUTER-ASSISTED | 506, 550, 611..614 |
| #406, several powers | **three-bit weight 4, o = 1: exactly 6 solutions** | COMPUTER-ASSISTED | 625, 632 |
| #406, several powers | eight-term signed reach: every residue mod 65537 | PROVED | 584, 623 |
| Rung 3a | one carry machine for every even moment; sixth moment 13 ± √79, eighth (99 ± 9√65)/2 | PROVED | 590, 600, 621 |
| Rung 3a | rate 0.8927645 per trit for every primitive h | PROVED + COMPUTER-ASSISTED | 545 |
| Rung 3a | **lattice decay κ(d) ≤ 0.750337 for every d ≥ 10** | COMPUTER-ASSISTED | 622, 632 |
| {2,3}-units | w_min(2^69) = 11 → 10 at 70; w_min(2^71) = 11 → 10 at 72; no third dip at 74..76; n = 78 is 10 or 11 | COMPUTER-ASSISTED | 547, 585, 586, 598, 620 |
| 3/2 half tube | H_max(25) = 279 over all 557,408,600,212 weight-25 integers | COMPUTER-ASSISTED | 536, 587, 599, 616..618 |
| cycles | no primitive cycle of 3x+1 or 5x+1 with L ≤ 64 | PROVED + COMPUTER-ASSISTED | 535, 589, 624 |
| the seam | input-octal bijection, 2/9-arc circle law, 1/7 block-jump law | PROVED | 554, 555, 561 |
| the seam | bit-desert equivalence; the bi-base 9 ↔ 8 automaton | PROVED | 562, 563 |
| the seam | proportional tail and two-copy weld; **θ\*_6 = 0.49341** | PROVED + COMPUTER-ASSISTED | 595, 601, 631 |
| referees | τ₈₉ = 55, τ₉₀ = τ₉₁ = 56; Key 7.4 clean gate 416..629; **Key 7.5 clean gate through 632** | COMPUTER-ASSISTED | 591, 599, 602, 629, 632 |

## The no-go walls, I.1 through Wall #9

Each wall says a whole family of arguments can't reach the empty cell on its own, and why.

| # | wall | what it rules out | tag | build |
|---|---|---|---|---|
| I.1 | real-shadow overlap | the two ±2 letter maps cover [−2, 2] with overlap (contraction 8/9 > 1/2), so no real-interval argument forces an exit; every exit is 8-adic | PROVED + C-A | 401 |
| I.2 | 3-adic countdown | every step loses exactly two 3s from a power-of-3 denominator, so 3-adic denominators carry no information; all randomness is one 2-adic kick bit per step | PROVED | 393 |
| I.3 | product-modulus surjectivity | the product modulus is onto the low {0, 1} trits, so no congruence obstruction exists at any weight | PROVED | 394 |
| I.4 | rational-cycle reduction | a rational cycle exists for every (L, U) with 2^L > 3^U, so a height oracle only helps through one size link x_min < U·2^L/(3B) | PROVED | 396 |
| I.5 | window potentials dead | an exact halving seed forces Ψ(2^W x) = Ψ(x) and then Ψ(x) < Ψ(x); dead in every non-power-of-2 base too | PROVED | 312, 362 |
| I.6 | fiber-sum wall | top-3-bit fiber sums of the age kernel never vanish (0 of 175 phases, every age ≤ 7): ancient noise can't be cancelled by fibers | C-A | 416 |
| I.7 | zero-sector blindness | the a ≡ 0 sub-class of the base-3 run-count equation is blind to every odd lens of every clock: no residue sieve alone finishes it | PROVED | 451 |
| I.8 | √288 bundling | grouped pairing grows at exactly √288 for every bundle depth: bundling buys a constant, never a base below 0.89969 | PROVED | 406 |
| I.9 | fourth-moment identity | Σ_t \|G_t\|⁴ = 3^(k−1)6^(k−1) exactly, pinning the flat-line ratio; the eighth moment has one unknown | PROVED | 530 |
| I.10 | compression threshold δ\* | denominator counting rules out an eternal run only above δ\* = 1 − log 8 / log 9; records sit at δ ≈ 0.5 | PROVED | 515 |
| **#9 (I.11 candidate)** | **finite-memory carry truncation on fixed strata** | an operator that reads only the carry mod 8^(k+1) and the clock can't prove E(1 \| d) → 0 or E(2 \| d) → 0: one-digit windows (E_k = 7) are reachable inside both strata for k ≤ 6, and past k = 7 the worst window still sits at ≥ 6.9997 through k = 10, while ranking B32P (whose real energy never decays) as the *better* machine | PROVED (exactness, monotonicity, reachability) + C-A (the 6.9997 floor) | 631 |

(C-A = COMPUTER-ASSISTED.) A proof of Lock 5b has to read where the mass sits in the full base-9 register, which grows with d. That's the lesson of Wall #9, and the next weld.

## Verification counts

| item | result |
|---|---|
| `capstone5b_631/scripts/verify631.py` | 14 PASS, 0 FAIL (V1–V8 plus planted faults F1–F4; about 5 minutes) |
| `paperclose632/scripts/verify632.py` | 18 PASS, 0 FAIL (V1–V14 plus planted faults F1–F4; about 9 s) |
| `key74arena629/scripts/key74_arena.py --verify` | 386/386 |
| `paperclose632/scripts/key75_arena.py --verify` | 406/406 (about 1.3 s CPU) |
| `paperclose632/scripts/key75_arena.py --verify --full` | 415/415 (includes the name scan of this build's .md files) |
| `paperclose632/scripts/key75_arena.py --fault-test` | 4/4 planted faults caught |
| `paperclose632/scripts/showcase_verify632.py` | ALL PASS: 19/19 headlines GREEN, 0 archive changes, about 4 s (limit 30 s) |
| name scan (`reposync411/scripts/namescan411.py`) | 0 hits on `build631.md`, `build632.md`, this file |
| harness self-test (`harness294 --selftest`) | passed at both exit gates |
| archive 1..630 | 12,475 files: 0 bytes and 0 modification times changed (both gates); 631 sealed by SHA-256 before 632 started, unchanged at 632's gate |
| scratch | `/tmp/b631_*` and `/tmp/b632_*` deleted at their gates |

## Showcase output (verbatim)

```
THE WALL: 3x+1 and #406 obstruction archive, showcase verifier (Build 632)

1. Key 7.5 referee: KEY 7.5 ARENA: 415/415 passed;  FAULT TEST: 4/4 planted faults caught
  [GREEN] C1-C4 lethal gauntlet (full 3/2 relay, TWIN98, B5, 5x+1) and every inherited key layer  (385 referee checks)
  [GREEN] Key 7.5 layer 10 (builds 629..632) and its four planted faults  (30 referee checks, live check agrees)

2. #406 with one power of 2  (2^n written in base 3 with digits 0 and 1 only, n > 8)
  [GREEN] weight floor: any counterexample has at least 52 base-3 ones  (1 referee checks, live check agrees; live: 2^n has a base-3 digit 2 for every n = 9..3000)
  [GREEN] co-weight ceiling wt_3(2^n) <= D - 13 (hot-leaf cover closed)  (1 referee checks)
  [GREEN] off the 2^8 shadow ray: wt_3(2^n) <= D - 46  (5 referee checks)

3. #406 with several powers of 2: closed exponential-equation families
  [GREEN] two-bit and eight-bit weight-3 families (582, 583)  (2 referee checks)
  [GREEN] six-bit weight 3 (22 values) and seven-bit weight 3 (57 census values, a = 0 branch closed)  (4 referee checks)
  [GREEN] NEW: three-bit weight 4 with one odd trit exponent, all of N^7: exactly 6 solutions  (4 referee checks, live check agrees; live: 6, 6, 14, 22, 38, 262 re-summed on both sides)

4. Rung 3a
  [GREEN] one carry machine for every even moment (621)  (2 referee checks)
  [GREEN] rate 0.8927645 per trit for every primitive h (545)  (1 referee checks)
  [GREEN] NEW: lattice decay kappa(d) <= 0.750337 for every d >= 10 (every piece m >= 2)  (1 referee checks, live check agrees; live: max over the 9 pieces = 0.750337)

5. {2,3}-units, the 3/2 half tube, eight-term reach, cycles
  [GREEN] unit dips: w_min(2^69) = 11 -> 10 at 70, w_min(2^71) = 11 -> 72, no third dip at 74..76  (5 referee checks)
  [GREEN] half tube: H_max(25) = 279 over all 557,408,600,212 weight-25 integers  (2 referee checks)
  [GREEN] signed reach: r = 7 and r = 8 rows, every residue mod 65537 reached  (3 referee checks)
  [GREEN] no primitive cycle of 3x+1 or 5x+1 with L <= 64  (3 referee checks)

6. The seam: exact laws of the free/forced boundary
  [GREEN] input-octal bijection, 2/9-arc circle law, 1/7 block-jump law (554, 555, 561)  (3 referee checks)
  [GREEN] bit-desert equivalence and the bi-base 9 <-> 8 automaton (562, 563)  (2 referee checks)
  [GREEN] proportional tail, two-copy weld (601)  (2 referee checks)
  [GREEN] NEW: theta*_6 = 0.49341 and No-Go Wall #9 (631)  (6 referee checks, live check agrees; live: theta*_6 = 0.49341 from the stored numerators)

7. archive untouched: 12542 files, 0 changed, 0 added (size + modification time)

SHOWCASE: 19/19 headlines GREEN, referee 415/415 passed, faults 4/4 planted faults caught, 0 archive changes, 4.4 s (< 30 s: True)  ->  ALL PASS
```

## Reproduce

```
PYTHONDONTWRITEBYTECODE=1 python3 -I -B paperclose632/scripts/showcase_verify632.py          # the whole showcase, read-only, < 30 s
PYTHONDONTWRITEBYTECODE=1 python3 -I -B paperclose632/scripts/key75_arena.py --verify --full  # the referee
PYTHONDONTWRITEBYTECODE=1 python3 -I -B paperclose632/scripts/key75_arena.py --fault-test     # its four planted faults
PYTHONDONTWRITEBYTECODE=1 python3 -I -B paperclose632/scripts/verify632.py                    # Build 632's verifier
PYTHONDONTWRITEBYTECODE=1 python3 -I -B capstone5b_631/scripts/verify631.py                   # Build 631's verifier
```

## What's still open

- Lock 5b: a bound on E(1 | d), E(2 | d) that decays with d. Wall #9 says the window alone can't give it.
- The Rung 3a rate: the lattice is no longer the bottleneck (0.750337 against the window piece's 0.970415); any improvement now has to come from the window piece.
- #406: three-bit weight 4 shapes o = 0, 2, 3, 4; weight 54 on the remaining parent cells; co-weight 13's last four leaves; the off-ray ceiling D − 48.
- τ₉₂, the dips past n = 76, the leftover half-tube and cycle sweeps (atlas Chapter VI).
