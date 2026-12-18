# Build 523: The shadow ray loses 18 zeros. The cone at s = 9 runs on all six moduli in under 6 minutes, and the new sum-set sieve kills every one of the 307 reverse-carry families (k = 2..12, 3·10¹³ lifted tuples) in 25 seconds. So a power 2ⁿ, n > 8, on the 2⁸ shadow ray has at least 19 zeros below its top trit. Your "1024 × 257 clash" turns out to be equidistribution, not a clash

Folder: `rayclash523/` (`scripts/`, `raw/`, this file). This is the #406 2⁸ shadow ray from 399/422/453/483. The question: can 2ⁿ, n > 8, sitting on the ray carry |Z| = 9 + k zeros below its top trit? 483 ruled out everything up to 17.

**Read-only deps used:** `ray16_483/` (`families483.py` imported; `cone483.c` compiled into `/tmp` for the regression; its driver, adapted), `carryjump371/` (`lib341.factor_3L`, imported with bytecode off), `coweight12full_453/` and `shadowray399/` (the equation and the s = 6 counts; context), `reposync411/`, `harness294/`. Nothing outside `rayclash523/` was written. I installed `sympy` into the container's system Python, since it had gone missing since 483. That touched no archive folder.

| file | what it does |
|---|---|
| `scripts/sieve523.py` | P0: the sum-set DP sieve and the meet-in-the-middle exact sieve, for any modulus set. |
| `scripts/cone523.c` | The cone engine with any a + b split. The stored side is fingerprint + rank, 8 bytes per slot. |
| `scripts/cone523.py` | The cone driver: 483's driver with the engine and the split swapped. |
| `scripts/verify523.py` | `raw/verify.txt`. |

---

## P0: the sieve without the grid (COMPUTER-ASSISTED, exact)

The pinned equation is

> 2⁹(2ᵃ − 1) = 3¹³·(3^E − 1 − 2S),  S = Σᵢ 3^(uᵢ),  a = n − 8 ≡ 0 mod M₆,

with each zero pinned uᵢ ≡ rᵢ mod 30,240 and lifted to the clock 241,920 (8 lifts per zero, 4 for E). 483 built the 4·8^k grid explicitly. That's fine at k = 8 (67 M tuples per family) and hopeless at k = 12 (2.7·10¹¹ per family).

Here's the mechanical trick. **Every lens only ever looks at S modulo itself.** So you never need the tuples, only how many tuples land on each residue, and that's a convolution over the zeros, one zero at a time.

1. **Sum-set DP for 1024 × 257.** Keep a 512 × 257 table of counts (S mod 512, S mod 257). Each zero adds its 8 lifts as 8 shifted copies of the table. After k zeros, one table read per E-lift gives the exact number of tuples that pass both 2¹⁰ (which wants S ≡ (3^E − 1 − 512·3⁻¹³)/2 mod 512) and 257 (which wants S ≡ (3^E − 1)/2 mod 257). The cost is k·8·131,584 per family.
2. **Meet-in-the-middle for the exact count on everything.** Split the zeros into two halves. Encode each half's lifted sums as one mixed-radix integer over 512, 257, 449, 641, 1153 and 23041 (the product is about 1.0·10¹⁸, under 2⁶³). A tuple passes all six iff the two codes add to the target code, which is a sorted-array count. Every joined pair is then checked, vectorised, against all 31 lens primes. Nothing is sampled.

**Result, all 307 families k = 2..12 (|Z| = 11..21), six moduli, a ≥ 1:**

| k (\|Z\|) | families | lifted tuples | pass 2¹⁰ | pass 2¹⁰ and 257 | alive on every lens |
|---|---|---|---|---|---|
| 2 (11) | 1 | 256 | 64 | 0 | **0** |
| 5 (14) | 5 | 6.6·10⁵ | 1.6·10⁵ | 642 | **0** |
| 9 (18) | 30 | 1.6·10¹⁰ | 4.0·10⁹ | 1.6·10⁷ | **0** |
| 10 (19) | 45 | 1.9·10¹¹ | 4.8·10¹⁰ | 1.9·10⁸ | **0** |
| 12 (21) | 111 | 3.1·10¹³ | 7.6·10¹² | 3.0·10¹⁰ | **0** |
| all | **307** | **3.05·10¹³** (k = 12 alone) | | | **0** |

The whole a ≥ 1 sweep takes **25 seconds**, and both targets together take 76 s.

**The control is clean.** With a = 0 (target 0, the padded 2⁸ itself), **every family keeps exactly one survivor on every lens, and it's the exact lift**, 307/307. So the sieve isn't over-killing. What kills is a ≥ 1.

The verifier enumerates every lifted tuple of the k = 2, 3, 4 families explicitly, 223,232 tuples in all. Its counts after 2¹⁰, after 2¹⁰ × 257 and after every lens match the DP and the meet-in-the-middle exactly.

### The 1024 × 257 question: no clash, just two fair dice

You asked whether 2¹⁰ and 257 alone could be *proved* to kill every family, since both read only the exponents mod 256. The DP gives the exact answer, and it's **no**:

- **2¹⁰ keeps exactly 1/4 of the lifted tuples, in every family at every k.** That's an exact count, not a rate.
- **257 then keeps 1/257 of what's left, to four digits** (ratio 1.0000 ± 0.01 for k ≥ 6). At k = 12 that leaves 3.0·10¹⁰ tuples alive after both.

So the two lenses don't clash at all. They behave like independent fair dice. The real reason the sieve works is counting. Six lenses with a modulus product near 10¹⁸ face at most 4·8^k ≤ 3·10¹¹ tuples per family. The expected number of accidental survivors is about 3·10¹¹/10¹⁸, which is essentially zero, and that's exactly what we see. Read loosely, this sieve will keep working until 4·8^k gets near the lens product, around k ≈ 19 (|Z| ≈ 28) for these six. That's HEURISTIC, but it says where the method's real wall is.

## E1: the cone at s = 9 (COMPUTER-ASSISTED, exact)

The cone has to show that any 2ⁿ on the ray with |Z| ≤ 9 + s has its zeros forming one of the families mod each L. 483 used a 4 + (s − 4) split with the 4-multisets stored. At s = 9 that means streaming 5-multisets × 2L, which is 1.7·10¹¹ lookups at L = 144, an hour-class job.

**The flip.** Store the 5-multisets and stream the 4-multisets. To make that fit at L = 144 (552,689,424 five-multisets), each slot holds only a 32-bit fingerprint of the sum and a 32-bit *rank* of the multiset in the combinatorial number system, which is **8 bytes per slot**. A 2³⁰-slot table is 8 GiB. A fingerprint match is unranked and re-checked exactly mod K and on the in-engine filters, so the search stays complete. The streamed side drops to 1.9·10⁷ four-multisets × 288 values of e.

**Regression:** unfiltered at s = 6, both the 4 + 2 and 3 + 3 splits give exactly 453/483's key-candidate counts on all six moduli: 886, 14, 66,048, 14, 46, 94,120.

| L | stored 5-multisets | lookups | survivors | off the exact ray | = the 30 families | time |
|---|---|---|---|---|---|---|
| 72 | 1.8·10⁷ | 1.8·10⁸ | 30 | **0** | yes | 2 s |
| 84 | 3.9·10⁷ | 3.7·10⁸ | 30 | **0** | yes | 6 s |
| 96 | 7.5·10⁷ | 7.2·10⁸ | 30 | **0** | yes | 118 s (34-bit key: lots of fingerprint noise) |
| 108 | 1.3·10⁸ | 1.3·10⁹ | 30 | **0** | yes | 20 s |
| 120 | 2.3·10⁸ | 2.2·10⁹ | 30 | **0** | yes | 36 s |
| 144 | 5.5·10⁸ | 5.4·10⁹ | 30 | **0** | yes | 156 s |

All six moduli together took about **5.6 minutes**.

**Verdict (COMPUTER-ASSISTED):** with |Z| = 18 on the R-ray, the cone pins n ≡ 8 mod M₆ and the zeros to one of the 30 k = 9 families mod 30,240, and the sieve kills all 30. So **a power 2ⁿ, n > 8, on the 2⁸ shadow ray has at least 19 zeros below its top trit.** The floor goes 11 → 14 → 16 → 18 → **19**.

## E2: s = 10 (|Z| = 19), partial (no claim)

- **The sieve side is already done.** P0 kills all 45 k = 10 families on the six-modulus pins.
- **The cone side is the cost.** At s = 10 even the 5 + 5 split streams 5-multisets × 2L, which adds up to about 2.7·10¹¹ lookups over the six moduli. I ran L = 72 and 84, and both came out exactly the 45 families, 0 off-ray. L = 96 had run 13 minutes, its weak 34-bit key making the fingerprint noise heavy, when I stopped it to keep the queue moving.
- **Could three moduli suffice?** I checked whether {72, 84, 96} alone could carry the proof, since their pairwise gcds are still ≥ 12. That would mean pins mod 2,016, clock 16,128 and 13 lenses. **They can't.** The k = 10 sieve leaves **40 lifted tuples alive on every lens** there. So the |Z| ≥ 20 step needs the cone on 108, 120 and 144 too, about 1.4 hours at this engine's rate. Equivalently, it needs a 6-way split that keeps the stored side under 8 GiB.

## Status ledger

| claim | tag |
|---|---|
| sum-set DP + meet-in-the-middle = explicit enumeration (all tuples of k ≤ 4, live) | COMPUTER-ASSISTED |
| all 307 families k = 2..12 killed for a ≥ 1 (six moduli); a = 0 keeps exactly the exact lift, 307/307 | COMPUTER-ASSISTED |
| 2¹⁰ keeps exactly 1/4; 257 then keeps 1/257 (equidistributed); the pair alone kills no family with k ≥ 5 | COMPUTER-ASSISTED |
| the sieve's real wall is lens product vs 4·8^k (k ≈ 19 for these six) | HEURISTIC |
| fingerprint + rank cone = 483's cone (s = 6 counts, both splits) | COMPUTER-ASSISTED |
| cone s = 9 on all six moduli: survivors = 30 families, 0 off-ray | COMPUTER-ASSISTED |
| **no 2ⁿ (n > 8) on the ray with 18 zeros: \|Z\| ≥ 19** | **COMPUTER-ASSISTED** |
| \|Z\| ≥ 20 | OPEN (cone s = 10 done on 72, 84 only; three moduli provably insufficient for the sieve) |
