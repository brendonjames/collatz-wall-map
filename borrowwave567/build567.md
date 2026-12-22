# Build 567: the two-copy borrow-wave collision operator (Lock 5b)

**Short version: the collision operator is built, and every identity it needs is PROVED and checked in exact arithmetic. Running two independent weighted copies through the base-9 borrow wave, the excess chance that they agree on a column (or on B mod 8^r, or on a block of digits) is exactly that object's character energy. So every "contraction factor" here is an exact rational number. The cleanest new fact is the 1/9 law: one uniform base-9 digit kills every mod-8 character by exactly 1/9, because the digit alphabet has one more symbol than the borrow alphabet. L uniform digits therefore contract the energy by exactly 7/81^L. Then the honest part. On the real ρ²-weighted law at d = 16 the block contraction is nowhere near 7/81^L. It sits at 0.02–0.15 and does not fall with L. The reason is PROVED and simple: two copies that pick the same corner agree in every column, so κ_L ≥ 8·c_d − 1, where c_d = Σ π_w² is the corner self-collision rate. On B32P that floor is about +4.3 at every depth (the ghost corner w = 3 holds 75–83% of all weight), so B32P is rejected outright. On B₃,₂ the floor is negative, and c_d falls from 0.113 to 0.0076 between d = 6 and d = 16. The column-mixing question has turned into a question about the weighted corner law itself.**

No 6/7 claim. Lock 5b is still OPEN. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `borrowwave567/`. Read-only deps: `bibase563/` (the automaton and the register), `switchreg566/` (the 9-adic register formula), `reposync411/`, `harness294/`. Nothing outside this folder was written, Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, and nothing was committed.

| file | what it does |
|---|---|
| `scripts/p567.py` | Everything, exact: Parseval and two-copy collision, the binomial-moment identity, the 1/9 law, the one-step dilation of weighted laws, block contractions κ_L, the B32P ghost, the corner self-collision floor. Writes `raw/A.txt`, `raw/A.json`. |
| `scripts/verify567.py` | Fresh-code verifier, writes `raw/verify.txt`. |

---

## A1. Two copies, one number (PROVED)

Take any weighted law P on Z/M. The sum of |character|² over the nonzero frequencies equals M·Σ P(b)² − 1. That's Parseval with the books balanced. The left side is the character energy E. The right side is M times the chance that two independent copies land on the same residue, minus 1.

So **"the two-copy collision operator" and "the character energy" are the same object**, and the energy is always rational even though each character is a cyclotomic number. Every contraction factor below is computed as an exact Fraction this way. No floats touch it.

## A2. B mod 8^r is a stack of binomial moments of the base-9 digits (PROVED)

9^j = (1 + 8)^j = Σ_i C(j, i) 8^i. So for B = Σ b_j 9^j:

  **B ≡ Σ_(i<r) 8^i · S_i(B) (mod 8^r),  S_i(B) = Σ_j C(j, i)·b_j.**

- r = 1 is the old rule B ≡ (digit sum) mod 8.
- r = 2 adds 8·Σ j·b_j, a "center of mass" of the digits.
- The mod-8^r character factors over columns. Column j enters with the multiplier 9^j mod 8^r, which repeats with period 8^(r−1) in j.

Checked on 3,000 random B < 9^12 at r ≤ 6, and again by the build script, with 0 failures.

## A3. The 1/9 law (PROVED)

Sum ω^(hb) over a base-9 digit b = 0..8 with ω = e^(2πi/8) and h ≢ 0 mod 8. The first eight terms are a full turn and cancel. Only b = 8 is left, and 8 ≡ 0, so the sum is exactly 1.

**One uniform base-9 digit contracts every mod-8 character by exactly 1/9.** L independent uniform digits give exactly 9^(−L), so the block energy is exactly **7/81^L**. Checked by enumerating all 9^L blocks for L ≤ 5.

This is the base mismatch, stated in its sharpest form. The digit alphabet is one symbol bigger than the borrow alphabet, and that one extra symbol is where all the mixing comes from. (It's special to the bottom layer: for mod 8^r with r ≥ 2 a uniform digit is not flat.)

## A4. One step moves the law down one 2-adic level (PROVED)

B' = (9B + e + 9^s·Q)/8, and Q = (−B − e) mod 8 depends only on B mod 8. So B' mod 8^r is a function of (B mod 8^(r+1), e). The weighted law obeys

  P_(s+1)^(r)(b') = Σ_(e, a ↦ b') x^pop(Q(a,e)) · P_s^(r+1)(a).

In character form, a nonzero frequency h at level r is fed by the 8 frequencies 9h + c·8^r (c = 0..7) at level r + 1, and none of them is 0. Reading the law L steps into the past needs level r + L. Once 8^(r+L) passes 9^s, that's the whole carry.

Checked as an exact equality of weighted laws (B₃,₂, d = 6..12, r = 1..3, 21 cases) here, and again at d = 7, 9, 11 by the verifier. **This is why the collision operator has to be run on columns and not on 2-adic levels.** Running on levels, the 2-adic future is the entire register.

## A5–A7. Exact block contractions on the real weighted law

The borrow at column j is r_j = −(d_0 + … + d_(j−1)) mod 8 (because 9 ≡ 1 mod 8). So its character factors over the input digits, and an L-column block moves the borrow by its digit sum. Define

  κ_L(i; d) = 8·Σ_a P(b_i + … + b_(i+L−1) ≡ a mod 8)² − 1,

over the exact ρ²-weighted law of B_d (x = 16/49), keeping only corners whose first switch is early enough that the whole block sits inside the filled register. At d = 16, with the block starting at column 3:

| L | κ_L on B₃,₂ | κ_L on B32P | uniform 7/81^L |
|---|---|---|---|
| 2 | 0.1192 | 4.363 | 1.1e−3 |
| 3 | 0.0716 | 4.378 | 1.3e−5 |
| 4 | 0.0370 | 4.425 | 1.6e−7 |
| 5 | 0.1290 | 4.491 | 2.0e−9 |
| 6 | 0.1543 | 4.432 | 2.5e−11 |
| 7 | 0.0362 | 4.522 | 3.1e−13 |

Sliding a 3-block up the register (A7), B₃,₂ goes 1.40, 0.31, 0.40 in the switch-register zone (columns 0–2) and then 0.02–0.10 from column 3 up. B32P stays between 4.35 and 6.0 everywhere.

So the measured B₃,₂ contraction is real but tiny next to 7/81^L, and it does **not** improve with L. That flat floor needed an explanation, and A8 gives one.

## A6. B32P's ghost owns the weighted law (PROVED)

B32P's all-ones word has corner w = 3 and carry B = 3 = (3, 0, 0, …)_9 at every depth (checked to depth 40). Its weight is x^(S_2(1)) = x, forever. Its exact share of the whole corner sum is 0.754, 0.821, 0.819, 0.827, 0.784, 0.810 at d = 6, 8, …, 16.

On B₃,₂ the all-ones carry is the full-width −1 = (8, …, 8)_9 block from Build 566. Its block sums 8L ≡ 0 are also a point mass, but its corner grows with d, so its share collapses: 2.1e−5 at d = 6, 1.6e−17 at d = 16.

## A8. The corner self-collision floor (PROVED)

Two copies that pick the **same corner** agree in every column. So for every block and every L:

  **(1 + κ_L)/8 ≥ c_d := Σ_w π_w²,  i.e.  κ_L ≥ 8·c_d − 1.**

| d | c_d on B₃,₂ | floor | c_d on B32P | floor |
|---|---|---|---|---|
| 6 | 0.1134 | −0.09 | 0.5824 | +3.66 |
| 8 | 0.0625 | −0.50 | 0.6837 | +4.47 |
| 10 | 0.0604 | −0.52 | 0.6809 | +4.45 |
| 12 | 0.0404 | −0.68 | 0.6935 | +4.55 |
| 14 | 0.0148 | −0.88 | 0.6291 | +4.03 |
| 16 | 0.0076 | −0.94 | 0.6660 | +4.33 |

- **B32P is rejected by this floor alone.** A frozen one-column register with a fixed weighted share can't contract, at any L.
- **On B₃,₂ the floor is no obstruction.** c_d is falling, roughly halving every two depths at the end (MEASURED trend, not a bound).
- At d = 16, κ_L is still set by a handful of heavy corners (the heaviest has 5.7% of the weight), not by column mixing.

## Where it broke

The ask was to prove exact contraction factors for L-column blocks and use them as a 5b engine. The factors are exact, and the uniform-digit law 7/81^L is a clean theorem. But on the actual weighted law, **column mixing is capped by corner collisions.** You can't contract a block below 8c_d − 1 by any digit argument. So the statement Lock 5b needs comes first, and it is about the corner law: **c_d → 0 geometrically on B₃,₂**, while B32P keeps c_d > 1/2 forever. That's a sharper and smaller target than "the columns mix".

## Honest tag table

| claim | status |
|---|---|
| Parseval: energy = two-copy excess collision, every κ rational | PROVED |
| binomial-moment identity for B mod 8^r | PROVED + checked |
| 1/9 law for one uniform base-9 digit, 7/81^L for L digits | PROVED + enumerated |
| one-step dilation of weighted laws (level r + 1 → r) | PROVED + exact check |
| κ_L(i; 16) tables on B₃,₂ and B32P | COMPUTER-ASSISTED (exact Fractions) |
| B32P ghost w = 3, B = 3, share > 3/4 at d = 6..16 | PROVED (structure) + exact shares |
| corner self-collision floor κ_L ≥ 8c_d − 1 | PROVED |
| c_d decreasing on B₃,₂ to d = 16 | MEASURED (exact values, trend only) |
| geometric decay of c_d on B₃,₂ (the reduced 5b target) | OPEN |

## Next weld

Price c_d directly. c_d is a two-copy sum over pairs of *identical* switch words, Σ_w x^(2S(w))/Zc_d², so it is the ρ⁴-weighted corner sum divided by the square of the ρ²-weighted one. Build 558's bootstrap already controls ρ⁴-free quantities. If the ρ⁴ sum grows strictly slower than the square of the ρ² sum, then c_d → 0 geometrically and the corner floor disappears. On B32P it can't, because the ghost contributes x² to the numerator and x to the root of the denominator at every depth.
