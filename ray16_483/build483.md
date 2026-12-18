# Build 483: The shadow ray loses 16 and 17 zeros. Dropping two moduli was enough: {72, 84, 96, 108, 120, 144} already has every pairwise gcd ≥ 12, so the one-residue lemma now runs to k = 12

Folder: `ray16_483/` (`scripts/`, `raw/`, this file). This is the #406 2⁸ shadow ray from 399/422/453. The question: can a power 2ⁿ, n > 8, on the ray carry |Z| = 9 + k zeros below its top trit? 453 ruled out everything up to 15. It then showed its pinning lemma expires at k = 7, because two of its eight moduli (78, 90) have gcd 6 with the others.

**Read-only deps used:** `coweight12full_453/` (cone design, the s = 6 candidate counts for regression), `shadowray399/` (ray setup: R, the lens rule), `carryjump371/` (`lib341.factor_3L`), `coweight12_422/` (equation), `reposync411/`, `harness294/`. Nothing outside `ray16_483/` was written. 453's scripts default to writing into their own folder, so I didn't run them. Everything here is re-implemented.

| file | what it does |
|---|---|
| `scripts/families483.py` | Enumerates the reverse-carry families: start from the block {0..e−1}, then repeatedly break one 3^p into three 3^(p−1). Gives counts, the folding check, and the spreads. |
| `scripts/cone483.c` | The key-lock meet-in-the-middle cone in C. It splits A (4 tokens, hashed by sum mod K) against B (s − 4 tokens), with optional in-engine filters on the 2-part and small-coset lenses. |
| `scripts/cone483.py` | Driver: lens and key sets per L, full lens recheck, exact-ray test, comparison with the families. `NOFILTER=1` gives the raw key candidates (for regression). |
| `scripts/raysieve483.py` | The lifted lens sieve at clock 241,920 for k = 7, 8. |
| `scripts/verify483.py` | `raw/verify.txt` (13/13). |

---

## P0: no new factorizations needed. Drop two moduli instead

The queue suggested going up to L ∈ {132, 156, 168, 180} and factoring 3¹³² − 1 and 3¹⁵⁶ − 1. Before paying for that, I looked at what was already on the shelf. Remove 78 and 90 from 453's eight moduli, and what's left is

> {72, 84, 96, 108, 120, 144}:  every pairwise gcd is 12, 24, 36, 48 or 72. **The minimum is 12.** The lcm is 30,240.

All six are shadow-capable (128 ∤ L), and all were already factored for 399. The cone works one modulus at a time anyway. So the only thing 78 and 90 contributed was the *joint* pinning modulus (393,120 against 30,240). And they were exactly what killed the lemma.

**The one-residue lemma, extended (PROVED; checked on every family through k = 12):**
- A family with k upper zeros has e ≤ k, and its tokens spread over at most k − 1 positions.
- Two readings of the same zero under L₁ and L₂ agree mod gcd(L₁, L₂) ≥ 12. If the spread is ≤ 11 < 12, they must be the same residue.
- The shared e is fine for the same reason, since e ≤ 12 < 24 ≤ gcd(2L₁, 2L₂).

So **each zero has one residue mod 30,240 for every k ≤ 12, i.e. |Z| ≤ 21**. At k = 13 a family reaches spread 12 (checked), so the lemma's next expiry is |Z| = 22.

Family counts, k = 2..12: **1, 2, 3, 5, 7, 12, 18, 30, 45, 73, 111.** The first five match 453.

## E1: the cone at s = 7, 8 (COMPUTER-ASSISTED)

453's cone was numpy with a 3 + (s − 3) split. One more zero would have cost about 30× more. The C rewrite splits 4 + (s − 4), with a hash table on the A side. It also checks the 2-part and up to five small-coset lens primes inside the engine, so the weak-key modulus (L = 96: only 34 key bits) doesn't drown the output.

**Regression:** unfiltered at s = 6, the C cone gives **exactly** 453's key-candidate counts on all six shared moduli (886, 14, 66,048, 14, 46, 94,120). Filtered or not, the lens survivors are the 7 families.

| s (\|Z\| ≤) | L = 144 lookups | survivors per L (all six) | off the exact ray | survivors = reverse-carry families | time (all six L) |
|---|---|---|---|---|---|
| 5 (14) | 4.1·10⁴ | 5 | **0** | yes | 3 s |
| 6 (15) | 3.0·10⁶ | 7 | **0** | yes | 8 s |
| 7 (16) | 1.5·10⁸ | 12 | **0** | yes | 7 s |
| 8 (17) | **5.4·10⁹** | 18 | **0** | yes | 81 s |

**Cone, extended (COMPUTER-ASSISTED):** with |Z| ≤ 17 on the R-ray, 2ⁿ ≡ 256 mod 3^L − 1 for all six L. So n ≡ 8 mod M₆ = lcm(R, o_L), a 74-digit modulus, and the folded upper zeros form exactly one of the reverse-carry families, pinned mod 30,240.

## E2: the lifted lens sieve kills every family (COMPUTER-ASSISTED)

This is the same equation as 422/453:

  2⁹(2ᵃ − 1) = 3¹³·(3^E − 1 − 2·Σᵢ 3^{uᵢ}),  a = n − 8 ≥ 1, M₆ | a.

The setup:
- **Pins:** zeros uᵢ ≡ rᵢ mod 30,240, and E ≡ e mod 60,480.
- **Lift:** to the clock 241,920 = 8 · 30,240. That gives 8 lifts per zero and 4 for E: 8.4 M tuples per k = 7 family, 67 M per k = 8 family, **1.31·10⁹ tuples** in total.
- **Lenses:** 2¹⁰ (the left side is exactly 512 there), plus the 31 odd primes below 3·10⁶ that the ray can see. That means the 2-order divides M₆ and the 3-order divides the clock but not 30,240: 257, 449, 641, 1153, ….

**Result: all 12 + 18 families, every lifted tuple dead.** The kill pattern is 453's, unchanged:
- 1024 takes exactly 3/4;
- 257 takes almost everything else;
- 449 mops up about 1/1000;
- 641 finishes a few hundred.

One k = 8 family needed 23041 for its very last tuple. That's the first time anything past 641 has done work on this ray.

**Lethal control (a = 0, target 0, the padded 2⁸ itself):** exactly **one** survivor per family, the exact lift, in all 30 families. The sieve isn't over-killing. The thing that kills is a ≥ 1.

**Verdict (COMPUTER-ASSISTED):** a power 2ⁿ, n > 8, on the 2⁸ shadow ray has **at least 18 zeros below its top trit**. The ray's floor goes 11 → 14 → 16 → **18**.

## Status ledger

| claim | tag |
|---|---|
| {72, 84, 96, 108, 120, 144} shadow-capable, min pairwise gcd 12, lcm 30,240 | PROVED (arithmetic) |
| One residue per zero for k ≤ 12 (\|Z\| ≤ 21); expiry at k = 13 | PROVED (and checked on all families) |
| Reverse-carry family counts 1, 2, 3, 5, 7, 12, 18, 30, 45, 73, 111 | COMPUTER-ASSISTED (exact enumeration) |
| Cone s = 7, 8 on all six moduli: survivors = families, 0 off-ray | COMPUTER-ASSISTED |
| No 2ⁿ (n > 8) on the ray with 16 or 17 zeros, so ≥ 18 zeros | COMPUTER-ASSISTED |
| Factoring 3¹³² − 1, 3¹⁵⁶ − 1 | not needed (not done) |

## Next welds

1. **k = 9, 10 is now just compute.** The lemma holds through k = 12.
   - The cone at s = 9 needs a 4 + 5 split: 2.4·10⁸ B-tokens per e at L = 144. That's about 1.4·10¹¹ lookups, an hour-class C job. A 5 + 4 split with a 5-token hash table of 6·10⁸ entries would be faster but needs about 8 GB.
   - The sieve at k = 9 is 5.4·10⁸ tuples per family over 30 families. That's fine if it's rewritten as a two-lens sum-set count instead of an explicit grid, because 1024 and 257 both read only the exponents mod 256.
2. **Why the kill never changes.** In every family the 1024 lens takes exactly 3/4 and 257 takes all but about 1/250 of the rest. That smells like a proof: the 2-adic lens fixes the 2-part of E − e, and 257's 3-clock is 256. Writing that clash down for general k would kill **every** family at once. Then the cone, not the sieve, becomes the only cost.
