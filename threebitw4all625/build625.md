# Build 625: three-bit weight 4 off the o = 2 road. A mod 8 pin kills every big case, and o = 1 shrinks to "four trits = 6 + one power of 2"

**Short version.** Every build so far on three-bit weight 4 worked the o = 2 shape: exactly two odd exponents among the four powers of 3. That's because it's the only shape where all three powers of 2 can be big. This build goes after the other four shapes, o = 0, 1, 3 and 4, and finds they're much more boxed in than o = 2 ever was.

The equation is

  2^i + 2^j + 2^k = 3^a + 3^b + 3^c + 3^d,  with i ≤ j ≤ k and a ≤ b ≤ c ≤ d (repeats allowed on both sides, as in 580),

and o = how many of a, b, c, d are odd.

1. **P1, the mod 8 pin (PROVED by hand).** 3^odd ≡ 3 and 3^even ≡ 1 (mod 8). So the four trits add to 4 + 2o mod 8, which is 4, 6, 0, 2, 4 for o = 0..4. If every 2-exponent is 3 or more, the left side is 0 mod 8. So **only o = 2 can have all three powers of 2 big**. For every other o, stage A, the part every earlier build had to sieve, is **empty**: the smallest 2-exponent is at most 2.
2. **P2, the mod 2¹² table (COMPUTER-ASSISTED, exact residues).** Push the same idea to 2¹². For each o, take every residue the four trits can hit mod 4096 (512 of them in each case). Then ask which patterns of small 2-exponents (below 12) can match, with the big ones vanishing mod 4096. What survives:

| o | patterns with no small 2-exponent | with one small | with two small | with three small (tiny box) |
|---|---|---|---|---|
| 0 | 0 | 1: i = 2 | 10: (1,1) ≡ (2), and (2, 3..11) | 56 |
| **1** | 0 | **0** | **1: (1, 2)** | 11 |
| 2 | 1 | 9 | 46 | 175 |
| 3 | 0 | 1: i = 1 | 10: (0,0) ≡ (1), and (1, 3..11) | 55 |
| 4 | 0 | 1: i = 2 | 10: same as o = 0 | 56 |

**o = 1 is the tightest of all.** Outside the tiny box, the only way through is 2 + 4 small and one big power of 2. So o = 1 is exactly the **one-bit equation**

  3^a + 3^b + 3^c + 3^d = 6 + 2^k  (one odd trit exponent, k ≥ 12),

and nothing else. For o = 0, 3 and 4 the smallest 2-exponent is pinned to a single value (2, 1 and 2). The other two can be big. So those three are "two-bit" equations with a fixed small bit, the same kind of thing as 580's stage B jobs.

3. **E1, the exact census (COMPUTER-ASSISTED).** Every multiset of four trit exponents below 160 was summed, and every way to write the sum as three powers of 2 was listed. That's about 28.6 million sums, in exact integers.

| o | solutions | largest value | largest trit exponent |
|---|---|---|---|
| 0 | 13 | 1,540 = 3⁰ + 3⁴ + 3⁶ + 3⁶ = 2² + 2⁹ + 2¹⁰ | 6 |
| 1 | 6 | 262 = 3⁰ + 3² + 3² + 3⁵ = 2¹ + 2² + 2⁸ | 5 |
| 2 | 63 | 65,856 | 10 |
| 3 | 20 | 1,026 | 6 |
| 4 | 9 | 516 | 5 |

Every o ≠ 2 solution is tiny. None has a power of 2 at 2¹² or above, and every one obeys P1 and P2. The o = 1 ones are 6 + 2³, 6 + 2⁴, 6 + 2⁵ and 6 + 2⁸ (14, 22, 38 and 262), plus the two ways to write 6 itself. That's the one-bit picture exactly.

**The regression.** The o = 2 solutions with exactly one odd 2-exponent are exactly 580's box. 580 listed 22 ordered (pair, pair) solutions, which are 15 multisets, and the census finds the same 15.

**Not done, and honest about it:**
- Closing o = 0, 1, 3 and 4 across all of ℕ needs a join engine on the one-bit and two-bit equations above. For o = 1, that's a power of 2 against four trits: one 2-adic lock and a lens, the lightest job in the whole three-bit family.
- The census says no solution exists with trit exponents below 160 beyond the ones listed. That's a box, not ℕ.

So **three-bit weight 4 across ℕ stays OPEN** for every o, but the four new shapes are now cut down to their thin cases.

Folder: `threebitw4all625/`. Read-only deps:
- `threebitw4_580/` (the regression box)
- `reposync411/` and `harness294/`

Python only, run as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. The verifier's scratch went to `/tmp/b625_verify`, which was deleted. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/census625.py` | P1, P2 and E1. |
| `scripts/verify625.py` | Verifier. |
| `raw/E1_census625.txt`, `.json` | Every solution, the pattern tables, and the mod 8 values. |

## Checks (verifier, `raw/verify.txt`)

- P1 is re-checked on 200 exponents.
- P2 is recomputed by independent code and matches for all five o.
- Every census line re-sums exactly on both sides, with the right odd count, and obeys P1 and P2.
- The o = 2 regression matches 580.
- A fresh census below 40 equals the stored one cut at 40.
- Planted faults: a line off by one, an o = 1 line with smallest 2-exponent 3, and a dropped o = 2 line. Each is caught.

## Honest tag table

| claim | status |
|---|---|
| stage A empty for o = 0, 1, 3, 4 (mod 8) | PROVED |
| o = 1 outside the tiny box is 4 trits = 6 + 2^k; o = 0, 3, 4 pin their smallest 2-exponent | COMPUTER-ASSISTED (exact residues mod 2¹²) |
| census with trit exponents below 160: 13 / 6 / 63 / 20 / 9 solutions | COMPUTER-ASSISTED |
| three-bit weight 4 closed across ℕ, any o | OPEN |
