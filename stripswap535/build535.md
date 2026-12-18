# Build 535: the strip gets pinned at both ends, sweeps clean to L = 25,000 in seconds, and the cycle scan reaches L = 60

**Folder:** `stripswap535/`. **Read-only deps:** `allLgap495/` (the size lemma, the residue-hash strip scan to 5000, the cycle engine), `swapgap466/`, `swapwalk428/`, `reposync411/`, `harness294/`.

## Scripts

| script | what it does |
|---|---|
| `scripts/pins535.py` | four modes: `brute` (every slice L ≤ 40, every hit, both pins asserted), `lte` (the valuation formulas), `unit` (the \|k\| = 1 exclusion, exact to 25,000 and by interval arithmetic to 10^6), `sweep` (the close strip by odd k, O(1) big-integer steps per k) |
| `scripts/mitm535.c` | the 495 cycle engine rebuilt: residues only ever get ADDED (a table of m^(U−j)·2^p mod \|D\|), the two halves are split into hash segments so memory stays under a cap, radix sort and a merge-walk |
| `scripts/cycles535.py` | one slice through the engine; every hit rebuilt in big integers, re-run through the map, named, and the engine's peak memory read from the operating system |
| `scripts/verify535.py` | 16 checks, three of them lethal controls |

## Where we were

495 left the swap-gap like this. A distance-2 collision on slice (L, U), with D = 2^L − m^U, needs |D| to divide some m^a + s·2^b, where s = ±1, 1 ≤ a ≤ U − 1 and 1 ≤ b ≤ L − 2. The size lemma kills every slice where |D| is bigger than every candidate, which covers 45% of 3x+1 slices. The other 55% is the **close strip**: slices where 2^L and m^U nearly cancel, so |D| is small enough that a candidate could be a multiple of it. 495 cleared the strip by brute residue hashing to L = 5000 and left a hunch: write the hit as m^a + s·2^b = k·D, and squeeze the small k values with 2-adic and m-adic bookkeeping.

That's what this build does.

## P0. The double valuation pin (PROVED)

**The rewrite.** Take a strip hit m^a + s·2^b = k·D and expand D:

m^a + s·2^b = k·2^L − k·m^U.

Move the m-terms left and the 2-terms right, then pull out the smallest power on each side:

**m^a · (1 + k·m^(U−a)) = 2^b · (k·2^(L−b) − s).**

Now both sides are "a pure power times a cofactor", and the cofactors are rigid.

**Pin 0: k is odd (and nonzero).** The left side m^a + s·2^b is odd plus even, so it is odd and nonzero, so k ≠ 0. Suppose k were even. Then 1 + k·m^(U−a) is odd, so the left side of the boxed line is odd. But the right side carries 2^b with b ≥ 1, so it is even. That's a contradiction, so k is odd.

**Pin 1: v_2(1 + k·m^(U−a)) = b exactly.** Here v_2(x) means "how many times 2 divides x". Since k is odd and L − b ≥ 2, the number k·2^(L−b) is even, so k·2^(L−b) − s is odd. So the right side has exactly b factors of 2. The left side's m^a is odd, so all of its 2s live in 1 + k·m^(U−a). Hence that cofactor carries exactly b twos.

**Pin 2: v_m(k·2^(L−b) − s) = a exactly** (m prime). The cofactor 1 + k·m^(U−a) is ≡ 1 mod m, since U − a ≥ 1, so it has no factor m. So all the m's on the left are the a copies in m^a. The right side's 2^b has none, so k·2^(L−b) − s carries exactly a factors of m.

So a hit isn't just "D divides something". Each exponent is the exact valuation of a cofactor that involves the other side's leftover length. The 2-exponent is locked to the m-side tail, and the m-exponent is locked to the 2-side tail.

**Checked by brute force (COMPUTER-ASSISTED, `raw/P0_brute_L40.txt`).** Every slice with L ≤ 40 was checked for m = 3, 5, 7: all U, not just floor/ceil, and every (a, b, s). That gives **25 strip-type hits, every one with k odd and both pins exact**.

## E1a. |k| = 1 collapses to "is |D| tiny?" (PROVED reduction + COMPUTER-ASSISTED to L = 10^6)

With k = ±1, the pins become valuations of plain "power ± 1" numbers, and those have a rhythm we can pin down by hand.

**The 2-side rhythm.** For odd m and n ≥ 1:
- If n is odd, then m^n − 1 and m^n + 1 carry exactly the 2s of m − 1 and m + 1. For odd n the sum 1 + m + … + m^(n−1) has an odd number of odd terms, and the alternating sum likewise.
- If n is even, m^n + 1 ≡ 2 mod 4, so it carries one 2. Meanwhile m^n − 1 = (m^(n/2) − 1)(m^(n/2) + 1). Halve n repeatedly: each halving peels off one factor m^(…) + 1 worth exactly one 2, until an odd exponent is left. That gives v_2(m^n − 1) = v_2(m² − 1) + v_2(n) − 1.

So with n = U − a < U: **2^b ≤ 2^(v_2(m²−1)−1) · U ≤ 8U** for m = 3, 5, 7.

**The m-side rhythm.** Let o be the first exponent with 2^o ≡ 1 mod m (o = 2, 4, 3 for m = 3, 5, 7).
- m divides 2^n − 1 only when o | n.
- The key step: if x ≡ 1 mod m, then x^m − 1 = (x − 1)(1 + x + … + x^(m−1)). The second factor is ≡ m mod m², so it carries exactly one more m.
- Powers that are not multiples of m add nothing, because the sum is then ≡ (that power) mod m.

So v_m(2^n − 1) = 1 + v_m(n) when o | n. The same works for 2^n + 1 via 2^(2n) − 1: for m = 3 with n odd, and for m = 5 with n ≡ 2 mod 4. For m = 7, 2^n + 1 is never a multiple of 7. With n = L − b < L: **m^a ≤ m·L**.

Both rhythms were checked against direct factor counting for every n ≤ 3000 and every m (`raw/P0_lte_n3000.txt`, 0 mismatches).

**So a |k| = 1 hit forces |D| = |m^a ± 2^b| ≤ m·L + 8U**, which is linear in L. But the strip's |D| is 2^L times the cancellation error |1 − m^U/2^L|. That error would have to be smaller than about L/2^L, which means 2^L and m^U agree to roughly L − log L leading bits.

**Results (`raw/E1_unit_k1.txt`).**
- **Exact, 9 ≤ L ≤ 25,000, every floor/ceil slice, m = 3, 5, 7: |D| > mL + 8U everywhere (COMPUTER-ASSISTED).**
  - The tightest margins are all at the very bottom: log2(|D|/cap) = 0.64 at (11, 7) for m = 3, 0.55 at (9, 4) for m = 5, and 0.96 at (9, 3) for m = 7.
  - After that the gap opens fast.
- **Interval arithmetic, 25,000 < L ≤ 10^6 (COMPUTER-ASSISTED).**
  - log2 m is enclosed in a 256-bit interval.
  - On every floor/ceil slice, |U·log2 m − L| beats the needed 3(mL + 8U)/2^L by a mountain.
  - The closest approach anywhere is |U·log2 3 − L| ≈ 9.3·10⁻⁸ at (301994, 190537). The requirement there is around 2^(−301994).
- **Below L = 9 the |k| = 1 hits do exist** (`P0_brute_L40.txt`): there are 14 of them, the last at L = 8. One example is 3² + 2² = 13 = 2^8 − 3^5.

So the queue's "0 for L ≥ 9" is true as far as we can see. It is exact to 25,000 and interval-certified to a million.

**The honest edge (CONDITIONAL for all L).** Ruling out |k| = 1 for every L is exactly the statement that 2^L and m^U never agree to L − O(log L) leading bits. That's a "log2 m is not absurdly well approximated by fractions" property.

The weakest form we need is very weak. We only need the approximation error to stay above about L·2^(−L): exponentially small, not polynomially small. But it is a statement about every scale at once, and I couldn't build it from scratch here.

The tag is: **|k| = 1 finite for all L is CONDITIONAL on that exponential non-approximation; 0 hits for 9 ≤ L ≤ 10^6 is COMPUTER-ASSISTED.** The queue asked for it PROVED, and this is the line where the bare-hands version stops.

## E1b. The pinned strip sweep to L = 25,000 (COMPUTER-ASSISTED)

**The k-dial.** On a strip slice, any hit has |k·D| = |m^a + s·2^b| ≤ m^(U−1) + 2^(L−2). So |k| ≤ K = ⌊(m^(U−1) + 2^(L−2))/|D|⌋. Pin 0 halves the dial to odd k. For each odd k, the target T = k·D is a single fixed number, and solving m^a + s·2^b = T is O(1) work:
- **One term dominates.** If m^a ≥ |T|/2 or 2^b ≥ |T|/2, the bit length of T fixes that exponent to one or two choices. Then check whether the remainder is a pure power.
- **Near-cancellation.** If s = −1 and both m^a and 2^b are much bigger than |T|, then 2^b is the power of two just below m^a (T > 0) or just above it (T < 0). Precompute, once per m, the two "near-miss" numbers m^a − 2^(bitlen−1) and 2^bitlen − m^a for every a, and look T up.

So a slice costs O(K) big-integer steps, against 495's O(U + L) modular steps. On most strip slices K is single digits.

**Results (`raw/E1_sweep_m{3,5,7}_L25000.txt`).**

| m | floor/ceil slices 9 ≤ L ≤ 25,000 | close strip | odd k tested | largest K (where) | hits | time |
|---|---|---|---|---|---|---|
| 3 | 49,984 | 27,388 (54.8%) | 301,792 | 32,060 at (24727, 15601) | **none** | 2.7 s |
| 5 | 49,984 | 14,229 | 144,716 | 12,697 at (20087, 8651) | **none** | 1.3 s |
| 7 | 49,984 | 10,258 | 178,206 | 51,425 at (8321, 2964) | **none** | 1.5 s |

**d₀ ≥ 3 now holds on every floor/ceil slice 9 ≤ L ≤ 25,000 for 3x+1, 5x+1 and 7x+1.** That is 5× past 495's 5000, and the sweep is about 15× faster than 495 was at 5000.

The largest K lands where you'd expect. (24727, 15601) is the slice where 2^24727 and 3^15601 nearly kiss: |D| drops to about 2^24727/32,000, so the dial gets long. Even then it's 16,000 odd k at O(1) each.

**Checks on the solver.**
- It agrees with brute force (all a, b, s) on every floor/ceil slice 3 ≤ L ≤ 40, for every k with |k| ≤ K + 2.
- A fresh sweep to L = 5000 is empty, agreeing with 495's independent residue-hash scan.
- Lethal: on L ≤ 8 it finds all 12 m = 3 hits, including the (8, 5) one 495 used as its control.
- Lethal: 1,200 planted solutions m^a + s·2^b at L in [3000, 6000] are all recovered, across all solver branches, including near-miss cancellations.

## E2. The segmented cycle engine and the scan to L = 60 (COMPUTER-ASSISTED)

**What changed in the engine.**
1. **Adds only.** Each one in the word contributes m^(U−j)·2^p mod |D|, with j its rank from the bottom. Building half a word is a walk through a 64×64 table of those residues, one add-and-subtract-if-over per step. The 128-bit multiply/divide per node is gone.
2. **Hash segments.** A pass keeps only the low-half residues (and the high-half keys −r_high mod |D|) whose multiplicative hash lands in segment s. Equal keys share a hash, so every match shows up in exactly one pass.
   - Why a hash and not a residue range: with few ones, the half-sums don't wrap mod |D|, so they bunch up at the bottom. The first version, which used ranges, overflowed its buffer on exactly those splits. The hash spreads them evenly.
   - The segment count doubles until the estimated footprint is under the cap (1200 MB, with 30% slack).
3. **Radix sort plus a merge-walk** instead of a binary search per high item.

At L = 50 it runs 2.5× faster than 495's engine (5.1 s against 12.9 s on (50, 31)). On six slices with L = 22..44, forced down to 2 MB segments so that hundreds of passes run, it gives exactly 495's hit masks.

**Results (`raw/E2_cycles_L51_60.txt`).** All 40 floor/ceil slices of 3x+1 and 5x+1 with 51 ≤ L ≤ 60, both signs, were run four at a time. That took 2,505 engine-seconds in total, about 11 minutes of wall time. The two L = 60 slices of 3x+1 took 213 s and 198 s, with 108 and 102 hash passes.

| map | slices | words with D \| N(w) | what they are | primitive cycles |
|---|---|---|---|---|
| 3x+1 | 20 | 11 (at L = 55) | the −17 cycle (period 11) wound around 5 times | **0** |
| 5x+1 | 20 | 14 (at L = 56) | the 13 and 17 cycles (period 7) wound around 8 times | **0** |

- **Peak resident memory: 941 MB** (read from the operating system, not estimated), under the 1.5 GB ceiling on every slice.
- Every hit was rebuilt in big integers, re-checked for D | N(w), and run through the map for L steps back to itself.

**So there is no primitive cycle on any floor/ceil slice of 3x+1 or 5x+1 with 12 ≤ L ≤ 60, on either side of zero (COMPUTER-ASSISTED).**

**Against the yardstick (HEURISTIC).** 495 measured that 466's calibrated expectation grows by about 0.025 per L. These ten extra lengths add roughly 0.25 expected cycles on each side, on top of the 1.05 already passed by L = 40. Found: 0. Under independence, seeing nothing through L = 60 is about a 27% event, which is not surprising. The yardstick is not refuted. It is getting less and less paid.

## Verification

`python3 -I -B scripts/verify535.py` gives **16/16 PASS** (`raw/verify.txt`, about 7 s). It checks:
- the brute-force pin file, plus a fresh pin-asserting rerun;
- the valuation rhythms;
- the |k| = 1 certificate (exact and interval);
- the three 25,000 sweeps and the strip share against 495's;
- a fresh sweep to 5000 against 495's independent scan;
- all 40 E2 slices, 0 primitive cycles, only known cycles, and peak memory;
- the new engine against 495's engine at 2 MB segments.

Lethal controls:
- the (8, 5) hits;
- the 1,200 planted solutions;
- the engine forced into hundreds of segment passes and still matching mask for mask.

It also runs the harness selftest, the name scan and a .pyc check.

## Claim ledger

| claim | tag |
|---|---|
| strip hit ⇒ m^a(1 + k·m^(U−a)) = 2^b(k·2^(L−b) − s), k odd, v_2(1 + k·m^(U−a)) = b, v_m(k·2^(L−b) − s) = a | PROVED (and brute-checked on all slices L ≤ 40) |
| \|k\| = 1 ⇒ 2^b ≤ 8U, m^a ≤ mL ⇒ \|D\| ≤ mL + 8U | PROVED (valuation rhythms derived above; checked n ≤ 3000) |
| no \|k\| = 1 hit on floor/ceil slices 9 ≤ L ≤ 25,000 | COMPUTER-ASSISTED (exact) |
| no \|k\| = 1 hit on floor/ceil slices 25,000 < L ≤ 10^6 | COMPUTER-ASSISTED (256-bit interval arithmetic) |
| \|k\| = 1 has finitely many hits, the last at L = 8 | CONDITIONAL on 2^L, m^U never agreeing to L − O(log L) bits; OPEN from scratch |
| d₀ ≥ 3 on every floor/ceil slice 9 ≤ L ≤ 25,000, m = 3, 5, 7 | COMPUTER-ASSISTED |
| d₀ ≥ 3 for all L | OPEN |
| no primitive cycle on floor/ceil slices 51 ≤ L ≤ 60 of 3x+1 and 5x+1, either sign; engine peak 941 MB | COMPUTER-ASSISTED |
| found 0 against about 1.3 calibrated expectation through L = 60 | HEURISTIC |

## Next doors

1. **The k-dial for all L.** On a strip slice, K is about (1/m + 1/4)/(ln 2 · |U·log2 m − L|). Each odd k needs m^a + s·2^b = k·D. For a fixed k, pin 1 says m^(U−a) ≡ −1/k mod 2^b, and pin 2 says 2^(L−b) ≡ s/k mod m^a. So a and b are locked to discrete logs of 1/k at both primes. Bounding those discrete logs in terms of |k| would turn the sweep into a proof for each fixed k, and then "small k" for all L reduces to the same exponential non-approximation as |k| = 1.
2. **The cycle scan to L = 70.** The segmented engine is memory-flat. Time grows about √2 per L, so 3x+1 at L = 70 is about 32× the L = 60 cost, roughly 4 h on 4 cores.
