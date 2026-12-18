# Build 455 — the moving-i twin falls: one-copy twins die at every (i, m), at weight 8 and weight 10

**Folder:** `twobit8inhom_455/` · **Read-only deps:** `twinclash424/` (the fixed-i size clash this build generalises), `twobit8_389/` (fixed-i states, split sieve), `twobit10split_454/` (the weight-10 one-copy twins), `harness294/`, `reposync411/`.
**Scripts:** `scripts/inhom455.py` (E2), `scripts/ss455.py` (E1 attempt: a variant with a factor of 5 added to the 2-clock), `scripts/verify455.py`.
**Raw:** `E2_inhom_D100.txt/json`, `E2_inhom_D1000.txt/json`, `E1_board.txt`, `E1_ss455_fix7_capped.txt`, `verify.txt` (8/8), `harness.txt`, `namescan.txt`.

## Short version

- **E2 (the brief's main ask): DONE, and it went further.** 424 killed the 65-family one-copy twin only at its base point i = 23. That twin is 2^i(1 + 2^m) = A + 3^y, A = 1 + 3⁴ + 3⁵ + 3⁶ + 3¹⁵ + 3¹⁷ + 3¹⁸. It now has **no solution with lifted exponent 31,119 ≤ y < 10¹⁰⁰⁰ at any i and any m** (COMPUTER-ASSISTED).
  - No 3-adic pin was needed.
  - The same engine also kills **all five weight-10 class-mode one-copy twins** that 454 left open, in their three (a₁) shapes.
- **E1 (prime lifts on the ≥ 4-copy splits at i = 6, 7, 8): OPEN.** The audit (`raw/E1_board.txt`) shows something the brief didn't anticipate:
  - Every listed prime that could read the lifted t (26113, 414721, 23041) has a factor 5 or 17 in its 2-clock, so it can only join the board after a lift of the global clock.
  - At the fixed-i state period L = 124,416, 414721 goes blind (t-period 1). Only 23041 (t-period 5) and 26113 (t-period 17) still see t.
  - A first lift by 5 (`ss455.py`) didn't finish a single i = 7 state inside the cap. That run is recorded as capped, with no claim made.

## E2 — the inhomogeneous size clash, from scratch

### Why i moving is harder than i fixed

With i fixed, 424 had 2^j − 3^Y = D, a homogeneous problem: Y·log₂3 has to land extremely close to an *integer*.

With i free there are two big exponents on the left: 2^i(1 + 2^m). Taking log₂ gives

  |Y·a − i − b_m| = log₂(1 + A′/3^Y) < 2A′/3^Y,  with a = log₂3, b_m = log₂(1 + 2^m), Y = a₁ + y, A′ = 3^{a₁}A.

So Y·a has to land extremely close to the *shifted* lattice point i + b_m. The shift b_m depends on m, and that is the inhomogeneous part.

### Three welds

**(0) Parity of m (PROVED).** In the weight-8 family, A ≡ 1 mod 3. For y ≥ 1 the right side is then ≡ 1 mod 3. For odd m, 1 + 2^m ≡ 0 mod 3, so odd m is dead outright. The generic engine doesn't need this, but it is a nice sanity anchor.

**(1) Large m collapses to the fixed case (PROVED).** b_m = m + log₂(1 + 2^−m), and the correction is < 2^−m/ln 2. So

  |Y·a − (i + m)| < 2A′/3^Y + 2^−m/ln 2.

By best approximation, for q_k ≤ Y < q_{k+1} the left side is > 1/(q_k + q_{k+1}). The 3^−Y term is below 10^−10000 for any lifted Y, so 2^−m must carry the load. That forces

  m < bitlen(q_k + q_{k+1}) + 2.

Over the window Y < 10¹⁰⁰⁰ this gives **m ≤ 3,326**. Twins with larger m simply don't exist in the window.

**(2) Each remaining m: an inhomogeneous reduction (elementary, PROVED).** Take any convergent p/q of a and any integers 0 ≤ Y ≤ Y_max and x. Then

  q(Y·a − x − b) = Y(q·a − p) + (Y·p − q·x) − q·b,

and the middle term is an integer, so

  |Y·a − x − b| ≥ (‖q·b‖ − Y_max·|q·a − p|)/q =: ε/q.

Pick the first convergent with q > 100·Y_max whose ε is positive. Then any solution needs 3^Y < 2A′q/ε. For every m that puts **Y below about 2,127**, far under the lifted minimum Y ≥ 31,119 (weight 8) or 124,426 (weight 10).

**(3) The two exceptional m (PROVED).** The reduction fails only when b_m is itself a multiple of a, i.e. when 1 + 2^m is a power of 3.
- **Which m:** 1 + 2^m = 3^c happens only for (m, c) = (1, 1) and (3, 2). For m ≥ 2, mod 4 forces c even, and then (3^{c/2} − 1)(3^{c/2} + 1) = 2^m is two powers of 2 that differ by 2, which leaves only 2 and 4.
- **What to do with them:** each becomes 2^i·3^c = A′ + 3^Y.
  - If v₃(A′) ≠ c, it is dead mod 3^{c+1}.
  - If v₃(A′) = c, it is a fixed-difference equation 2^i − 3^{Y−c} = A′/3^c, which 424's homogeneous clash kills.

### Results (`raw/E2_inhom_D1000.txt`; 7 min; 2,024 convergents of log₂3 certified by alternating brackets)

| twin | A′ | lifted Y ≥ | m forced ≤ | exceptional m | reduction needs Y < | verdict (Y < 10¹⁰⁰⁰) |
|---|---|---|---|---|---|---|
| weight 8, 65 family (ghost 2²³ + 2²⁹) | 530,910,613 | 31,119 | 3,326 | m = 1, 3 dead mod 9, 27 | 2,127 | **no twin at any (i, m)** |
| weight 10, a₁ = 0 (i = 23 class) | 16,718,167 | 124,426 | 3,326 | dead mod 9, 27 | 2,124 | **dead** |
| weight 10, a₁ = 1 (i = 24, 25 classes) | 50,154,501 | 124,427 | 3,326 | m = 1 by fixed clash, m = 3 mod 27 | 2,125 | **dead** |
| weight 10, a₁ = 2 (i = 24, 27 classes) | 150,463,503 | 124,428 | 3,326 | m = 1 mod 9, m = 3 by fixed clash | 2,126 | **dead** |

The 10¹⁰⁰ run gives the same verdicts (m ≤ 337, bounds near 239).

An exact search over y ≤ 200 at all (i, m) finds only the ghost (23, 6, 15) itself. That is the relaxed value with a doubled 15, not a real solution.

**What this kills:**
- **Weight 8:** together with 424, the 65 family's one-copy twins are gone for every i and m, at any lifted exponent below 10¹⁰⁰⁰. The brief's i = 23 + 1,458s strip is covered as a special case.
- **Weight 10:** combined with 454's i = 1 result, **every one-copy twin left by the weight-10 split sieve is now dead below 10¹⁰⁰⁰**.

What is left at both weights is splits with ≥ 2 lifted copies. Those are 4-term exponential equations, which a single best-approximation clash can't reach.

### Lethal control

I planted a genuine solution 2^i(1 + 2^10) = A′ + 3^300 (A′ < 3^300) and ran the same reduction. Its bound comes out as Y < 517, **above** the planted 300, so the method does not exclude a real solution. The verifier checks this every time it runs.

## E1 — the board audit (OPEN)

| prime | 2-clock | t-period at L = 31,104 | at L = 124,416 | joins the 2⁹·3⁶ board? |
|---|---|---|---|---|
| 26113 | 13,056 = 2⁸·3·17 | 34 | 17 | no (needs m mod 17) |
| 414721 | 160 = 2⁵·5 | 4 | **1 (blind)** | no (needs m mod 5) |
| 23041 | 480 = 2⁵·3·5 | 10 | 5 | no (needs m mod 5) |
| 97, 577, 769, 1153, … | fit | 1 | 1 | yes, but they can't read t |

**What fits the board can't see t, and what sees t doesn't fit the board.**
- The first attempt widened the board by 5 (`ss455.py`): m enumerated mod 5, t mod 7,680, adding 414721 and 23041.
- It made the 4-copy meet-in-the-middle 5.9·10⁷ rows per half and the globals 5× wider.
- It did not finish one i = 7 state in 10 minutes (`raw/E1_ss455_fix7_capped.txt`). No claim is made from it.
- The right tool is a C rewrite of the 4-copy join, then lifts by 5 and by 17.

## Controls (`raw/verify.txt`, 8/8)

| check | result |
|---|---|
| 10¹⁰⁰⁰ and 10¹⁰⁰ runs: certified brackets, 4/4 families dead, no generic-m failure | ✓ |
| reduction bounds (2,124 to 2,127) far below the lifted minima | ✓ |
| ghost identity 2²³·65 = A + 3¹⁵; A ≡ 1 mod 3 | ✓ |
| 1 + 2^m is a power of 3 only at m = 1, 3 (checked to 4,000, proved above) | ✓ |
| small-y exact search: only the ghost | ✓ |
| **lethal: planted solution not excluded** | ✓ |
| `harness294 --selftest` | PASSED |
| namescan | 0 hits |

## Ledger

| claim | tag |
|---|---|
| odd m dead for the weight-8 65 twin; exceptional m only 1, 3; reduction inequality | PROVED |
| 65-family one-copy twin: no solution for 31,119 ≤ y < 10¹⁰⁰⁰, any i, m | COMPUTER-ASSISTED |
| all five weight-10 class one-copy twins: same | COMPUTER-ASSISTED |
| ≥ 2-copy splits (weights 8 and 10); fixed i = 6, 7, 8 four-copy splits | OPEN |
| one-copy twins beyond 10¹⁰⁰⁰ | OPEN |
