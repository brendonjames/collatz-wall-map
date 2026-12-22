# Build 590: the sixth moment of the rung-3a product has an exact closed form, driven by 13 + √79

**Short version.** 530 proved that the fourth moment is flat: Σ|G_t|⁴ over a unit class is exactly 3^(k−1)·6^(k−1). That works because the sign digits can't carry. At the sixth power they can, and the answer is no longer a pure power. It is still exact.

**The 6th moment (PROVED + COMPUTER-ASSISTED to k = 11).** Over a unit class, with x ≡ 1 or x ≡ 2 mod 3 and x mod 3^k:

> **Σ |G(x)|⁶ = 3^(k−1)·(a_k − b_k)**, where
> - a_(k+1) = 20a_k + 30b_k and b_(k+1) = a_k + 6b_k, with a₁ = 1 and b₁ = 0;
> - so a_(k+1) = 26a_k − 90a_(k−1), the roots are **13 ± √79**, and
> - a_k = [(7 + √79)(13 + √79)^(k−1) + (√79 − 7)(13 − √79)^(k−1)] / (2√79).

The sum over all x mod 3^k is 3^k·a_k, and over the zero class it is 3^(k−1)(a_k + 2b_k).

| k | a_k | b_k | class sum Σ_(x≡1) \|G\|⁶ |
|---|---|---|---|
| 2 | 20 | 1 | 57 |
| 3 | 430 | 26 | 3,636 |
| 5 | 205,180 | 12,896 | 15,575,004 |
| 8 | 2,151,300,080 | 135,401,176 | 4,408,770,903,048 |
| 11 | 22,559,547,424,480 | 1,419,893,629,856 | 1,248,275,416,918,752,576 |

The growth is **13 + √79 = 21.8882 per trit** against the 4th moment's 6. So the per-trit RMS of |G| measured at sixth power is (13 + √79)^(1/6) = 1.67251, against 6^(1/4) = 1.56508 at fourth power. That's the spikes showing up: the higher the moment, the more it is run by the rare x where |G| is big.

**Bonus, same machine:** the **8th moment** has a closed form too, with a 3-state carry machine and weights C(8, 4 + ε). The values are tabled to k = 11 in `raw/E1_moments.txt`. The exact-polynomial check runs to k = 9 there, because the coefficients pass 2⁶² beyond that.

The other half of the brief was to tighten 545's lattice prefactor 0.909686 by unrolling 10–11 trits. That is **not done** here (OPEN). It needs 545's rigorous interval cells, and this build's box went to the moments.

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `rung3amoment590/`. Read-only deps: `eighthmoment530/` (the definition of G and the 4th-moment identity), `rung3aclose545/` (context), `reposync411/`, `harness294/`. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. No C was needed. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/sextic590.py` | Three independent methods for p = 2, 3, 4: the carry machine, the exact folded polynomial, and a floating direct sum. |
| `scripts/verify590.py` | Fresh-code verifier: its own carry machine, the closed form in exact ℚ(√79) arithmetic, and a pure-Python polynomial at k = 7. |
| `raw/E1_moments.txt`, `.json` | All rows, p = 2, 3, 4 and k = 1..11. |

## The machine, from scratch

**Expand.** |1 + e(y)|² = 2 + e(y) + e(−y), so |1 + e(y)|⁶ = (2 + e(y) + e(−y))³ = Σ_(ε = −3..3) C(6, 3 + ε)·e(εy). The weights are 1, 6, 15, **20**, 15, 6, 1.

**Multiply out.** Then

|G(x)|⁶ = Σ over strings (ε₂, …, ε_k) of Π C(6, 3 + ε_s) · e(x·m/3^k), with m = Σ_s ε_s·3^(k−s).

**Sum over a class.** For x = c + 3v with v running over 3^(k−1) values, Σ_v e(3vm/3^k) = 3^(k−1) if 3^(k−1) divides m, and 0 otherwise. The digits sit at the places 3⁰ … 3^(k−2), with |ε| ≤ 3, so |m| ≤ 3·(3^(k−1) − 1)/2 < 2·3^(k−1). Only **m = 0 and m = ±3^(k−1)** survive. In the class c = 1 or 2, those last two pick up e(±c/3), and e(1/3) + e(−1/3) = −1. That gives the a − b.

**This is where the 4th moment was lucky.** There |ε| ≤ 2, so |m| < 3^(k−1) and only m = 0 survives. Then the lowest non-zero digit can't be cancelled, every ε must be 0, and you get the pure 6^(k−1). At the 6th power a digit ±3 **carries** into the next place, so non-zero strings can sum to zero. For example, 3·3⁰ − 1·3¹ = 0.

**Count the strings.** Read the digits from the bottom with a carry c ∈ {−1, 0, 1}, using the rule ε + c_in = 3c_out. The carry can never reach ±2, because |ε + c| ≤ 4 < 6. Two strings are counted separately: a_k ends at carry 0 (m = 0), and b_k ends at carry +1 (m = +3^(k−1)). From the weights:
- from carry 0: stay at 0 with ε = 0 (weight 20), or move to ±1 with ε = ±3 (weight 1 each);
- from carry +1: go to 0 with ε = −1 (weight 15), or stay at +1 with ε = 2 (weight 6). Reaching −1 would need ε = −4, which is not allowed.

By symmetry b = b₋, so (a, b) → (20a + 30b, a + 6b). The matrix [[20, 30], [1, 6]] has trace 26 and determinant 90, which gives the recurrence and the roots 13 ± √79. (PROVED)

**Checks.**
- The exact folded polynomial, P(z) = Π (z^(−d) + 2 + z^d)³ mod z^(3^k) − 1, is a completely different route. Its coefficients at 0 and ±3^(k−1) equal (a_k, b_k, b_k) at every k = 1..11. Its total is 64^(k−1).
- Direct floating sums agree to 10⁻¹² for k ≤ 9.
- The verifier rebuilds the machine, checks the closed form exactly in ℚ(√79), and redoes k = 7 with a pure-Python exact polynomial.

## What it says for the rung

The moment ladder is now exact through the 8th power:
- 2nd moment: flat 2 per trit;
- 4th: 6 per trit (530);
- 6th: 21.888 per trit;
- 8th: the larger root of its machine.

In 530's language, the "pair-locked share" that grows with p is exactly the carry traffic. Strings with digit ±3 (or ±4 at p = 4) let non-zero patterns cancel, and every such cancellation is an x where the factors line up. The machine counts them exactly. (HEURISTIC reading; the counts are PROVED.)

## Tags

| claim | tag |
|---|---|
| Class sum of \|G\|⁶ = 3^(k−1)(a_k − b_k), with the (a, b) recurrence and the closed form in 13 ± √79 | PROVED |
| The same, checked by exact polynomial (k ≤ 11), floating sums (k ≤ 9) and a fresh pure-Python polynomial (k = 7) | COMPUTER-ASSISTED |
| 8th-moment machine values for k = 1..11 (exact polynomial check to k = 9) | PROVED + COMPUTER-ASSISTED |
| p = 2 regression: 3^(k−1)·6^(k−1) | PROVED (530), re-checked |
| Tightening 545's 0.909686 by 10–11 trit unrolling | OPEN (not attempted) |
| Any 6/7 claim | none made |
