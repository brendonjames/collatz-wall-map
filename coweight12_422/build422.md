# Build 422 — welding the shadow-ray cone to an exact lens: the 2⁸ ray carries nothing with 11, 12 or 13 zeros

**Result:** the 78-digit shadow ray is **closed for |Z| = 11, 12 and 13 zeros** (COMPUTER-ASSISTED, on top of Build 399's cone). Once the cone's pins are written as one exponential equation, every residue lift dies.
- **Main killers:** mod 1024 together with 257, with 449 finishing a handful.
- **Mechanism:** this is the same 257 mechanism that killed the padding equation in 405, now applied with two to four free upper zeros.

On the off-ray side, co-weight 12 is only **sampled**:
- **Tail:** 24 of 24 sampled tail residues die at the first stage, all to the single lens 530713. That is the same one-prime wall as at co-weight 10 and 11.
- **Not done within the cap:** the full 432-residue tail and the leaf tree.
- **Verdict:** global wt₃(2ⁿ) ≤ D − 13 stays OPEN.

## P0 — the pinned equation (PROVED from 399's cone)

**The rewrite.** On the R-ray the low 13 trits are 256's, and 256 + Σ_{z∈{3,4,6..12}} 3^z = (3¹³ − 1)/2. So with a = n − 8 and E = D − 13, the defining identity 2ⁿ⁺¹ + 1 + 2Σ_Z 3^z = 3^D becomes

  2⁹(2ᵃ − 1) = 3¹³ · (3^E − 1 − 2 Σᵢ 3^{uᵢ}),  where the upper zeros sit at 13 + uᵢ.

**What 399's cone gives** for |Z| = 9 + k ≤ 13:
- n ≡ 8 mod M_ray, so a ≡ 0 mod M_ray.
- For each of the 8 shadow moduli L, the k upper zeros fold mod 3^L − 1 to Q_e = 3¹³ + … + 3^(12+e), with e = E mod 2L.

**Two token facts turn that into per-zero pins (PROVED here):**
1. **One residue per zero.** Each zero's residue mod L lies in {12, …, 16}. Every pair of the 8 moduli has gcd ≥ 6, which is larger than the spread of 4. So each zero has a single residue r mod lcm = 393,120, the same for every L.
2. **Carries come in threes.** Folding k tokens to digit sum e needs (k − e)/2 carries, and each carry merges three equal tokens. With k ≤ 4 the only token families are:

| zeros \|Z\| | upper residues r (mod 393,120) | E (mod 786,240) |
|---|---|---|
| 11 | (0, 1) | 2 |
| 12 | (0, 1, 2) | 3 |
| 12 | (−1, −1, −1) | 1 |
| 13 | (0, 1, 2, 3) | 4 |
| 13 | (−1, −1, −1, 1) | 2 |
| 13 | (0, 0, 0, 0) | 2 |

**Why lenses can't see the families directly (PROVED).** At every odd lens whose 3-clock divides 393,120, the right side of each family vanishes *identically*. That is the shadow again, and the padded 2⁸ (a = 0) is an exact integer solution. Only two kinds of lens carry new information:
- the 2-adic lens, which knows a ≥ 1: the left side is 512 mod 1024, not 0;
- odd primes whose 3-clock has more 2-power than 393,120 = 2⁵·12,285.

## E1 — the lens sieve (`scripts/raysieve422.py`, `scripts/rayctrl422.py`)

**Setup.**
- **Clock:** 3,144,960 = 2⁸·12,285. Each zero lifts 8 ways and E lifts 4 ways, so every residue tuple of the family is enumerated, not sampled.
- **Lenses:** mod 1024, plus the 45 odd primes below 3·10⁶ with ord_p(2) | M_ray (so the left side is 0 mod p) and a 3-clock dividing the clock but not 393,120. The list starts 257, 449, 641, 1153, 2689, ….

**Result.**

| family | lifted tuples | survivors | first killer |
|---|---|---|---|
| 11: (0,1), E ≡ 2 | 256 | **0** | 1024: 192, 257: 64 |
| 12: (0,1,2), E ≡ 3 | 2,048 | **0** | 1024: 1536, 257: 510, 449: 2 |
| 12: (−1,−1,−1), E ≡ 1 | 2,048 | **0** | 1024: 1536, 257: 512 |
| 13: (0,1,2,3), E ≡ 4 | 16,384 | **0** | 1024: 12288, 257: 4076, 449: 20 |
| 13: (−1,−1,−1,1), E ≡ 2 | 16,384 | **0** | 1024: 12288, 257: 4078, 449: 18 |
| 13: (0,0,0,0), E ≡ 2 | 16,384 | **0** | 1024: 12288, 257: 4096 |

**How the kill works.**
1. The 2-adic lens says the bracket has 2-part exactly 2⁹. For the exact-pattern lift that forces v₂(E − e) = 7.
2. 257 has 3-clock 256. It demands 256 ∣ E − e, which contradicts step 1.
3. The non-trivial lifts die the same way. The 2-adic lens and 257 see the same 2-part of the exponents and can't both be satisfied. 449 (3-clock 448 = 2⁶·7) cleans up the last few.

**Lethal control.** Set the 2-adic target to 0, which is the case a = 0, the padded 2⁸ itself. Then the exact solution survives every odd lens in all 4 families that have one: (0,1), (0,1,2), (0,1,2,3) and (0,0,0,0). The two carry-to-12 families have no exact integer analogue, so their controls read False, as they should. So the kill comes from a ≥ 1, not from a broken lens.

**Verdict:** a power 2ⁿ with n > 8 on the 2⁸ shadow ray has **at least 14 zeros below its top trit** (COMPUTER-ASSISTED).
- **Depends on:** 399's cone (COMPUTER-ASSISTED) and M_ray (exact).
- **Coverage:** the 1024 and 257 arguments are a finite exact check over all lifts.

This was 399's weld #1. It worked, and it went two rungs further than the brief asked.

## P0 (brief item) — the L = 128 mirror and the hybrid sub-modulus

399 already proved that the L = 128 leftover is (3¹²⁸ − 1)/2, a half-turn of the D-clock with floor 10. That makes 394's weld #1 at L = 128 a dead end for the ray. The exact lens above replaces it.

I didn't rebuild the hybrid L = 1152 sub-modulus check. Once the ray is closed through 13 it isn't needed.

## E2 — the co-weight 12 tail (`scripts/tail12_422.py` on 399's split engine, imported read-only)

**Setup:** tail = first zero j ≥ 23, folded mod 432. Hot stages 36 → 72 → 144 → 432.

**Sample: 24 residues in 8 minutes on 2 workers.**
- **First pass:** j ≡ 0 mod 36 for 12 values. These share one stage-36 class, so they all have the same base, 12,682,504.
- **Second pass:** 12 residues covering 12 distinct classes mod 36, with bases from 9.2 M to 20.0 M.
- **All 24 die at stage 36.** 530713 kills everything except 1432 rows per residue, which 757 takes on 4 of them.
- **Peak memory:** 721 MB per worker.

**Extrapolation (HEURISTIC):** the full tail is about 432 × 40 s / 2 ≈ 2.4 hours. It is very likely to close the same way, since the one-prime wall at 530713 held at s = 10, 11 and now on every sampled s = 12 residue. Not run inside this build's cap.

**The leaf tree at co-weight 12** (j = 1..22): not started. 399's s = 11 tree took 4.8 hours.

## Ledger

| claim | tag |
|---|---|
| Pinned equation and the six token families for \|Z\| ≤ 13 on the ray | PROVED (given 399's cone) |
| Every lift of every family dies (1024 + 257 + 449) | COMPUTER-ASSISTED (exact, complete over lifts) |
| ⇒ no 2ⁿ, n > 8, on the shadow ray with 11–13 zeros | COMPUTER-ASSISTED |
| a = 0 control survives | COMPUTER-ASSISTED |
| Co-weight 12 tail: 24/24 sampled dead | MEASURED (sample) |
| wt₃(2ⁿ) ≤ D − 13 globally | OPEN (full tail + tree needed) |

## Checks

- `scripts/verify422.py` → `raw/verify.txt`.
- `harness294 --selftest`: PASSED.
- Name scan: clean.
- Nothing was written into 394, 399 or 324. The 399 engine was imported with bytecode off.
