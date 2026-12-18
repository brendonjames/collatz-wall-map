# Build 428: the 56-sigma evenness is a collision gap: nearby words never share a residue. The 0.55 yardstick gap was small-D slices all along

**Headline.**

1. **The swap lemma (PROVED, 294,915 checks, 0 failures).** Sliding the j-th one from position k to k + 1 moves N by exactly **+m^(U−j)·2^k**. Since D is coprime to 2m, **two words one swap apart can never share a residue mod |D|.**
2. **The collision gap (COMPUTER-ASSISTED, exhaustive on all four slices).** Words that share a residue are never close in swap distance:

   | slice | \|D\| | closest colliding pair | collisions the coin model expects below that distance |
   |---|---|---|---|
   | (8, 5), 3x+1 | 13 | **d = 3** | 24 |
   | (19, 12), 3x+1 | 7,153 | **d = 5** | 1,723 |
   | (27, 17), 3x+1 | 5,077,565 | **d = 7** | 10,839 |
   | (30, 13), 5x+1 | 146,961,301 | **d = 9** | 71,240 |

   Past the gap, collisions come back gradually (at (27, 17): ratio 0.03 at d = 7, 0.19 at 8, 0.49 at 9, 0.67 at 10) and settle near the coin rate.
3. **That gap is the 56 sigma, quantitatively.** It removes 3.6% of all colliding pairs at (27, 17). Fewer collisions means less variance in how many words land on each residue. A second-order formula turns that variance into an empty-residue count:
   - **predicted 917,669 empty residues, observed 913,567, random 964,013.**
   - So the collision deficit accounts for **92% of the evenness** (67 of 73 sigma in my convention; 379 quoted 56 sigma with its own spread).
   - On 5x+1's (30, 13): predicted 64,401,595, observed 64,393,523, which is **99%**.
4. **The 0.55 yardstick factor came from small-D slices (E2).** I replaced the coin flip with **exact divisibility counts** wherever |D| is small (≤ 20,000, done exactly by a DP over positions; non-primitive words removed by direct enumeration), and kept the coin only for the large prime part of |D|.
   - On the controls this takes the pooled expectation from 16.43 to **10.15, against 9 found (0.89)**.
   - **On 3x+1's positive side the expectation drops from 3.57 to 0.87.** Seeing 0 is then a **42%** event, not 2.8% (379) or 14% (379's recalibration). The suspicious zero is gone.

Folder: `swapwalk428/`.

| file | what it does |
|---|---|
| `scripts/p0_428.py` | the swap lemma, every legal swap, m = 3, 5, 7, L ≤ 14 |
| `scripts/slice428.c` | one slice, exhaustive: residues, occupancy, and the swap distance of every colliding pair |
| `scripts/e1_428.py` | the exact pair counts by distance (lattice-path DP), the collision table, and the variance-to-empties link |
| `scripts/e2_428.py` | the calibrated yardstick (exact DP mod small D, primitive-word correction, coin only on large cofactors) |
| `scripts/verify428.py` | writes `raw/verify.txt` |

The raw files are P0_swap.txt, E1_slices_raw.txt, E1_collisions.txt/.json, E2_yardstick.txt/.json and verify.txt. Necklace counts come from 379's `e1an379_lib.P`, imported read-only.

---

## P0. The swap lemma (PROVED; `raw/P0_swap.txt`)

N(w) = Σⱼ m^(U−j)·2^(kⱼ) over the positions kⱼ of the ones (379's convention: scan k = 0…L−1, and on a 1 set N ← mN + 2^k).

Swapping wₖwₖ₊₁ = 10 into 01 moves the j-th one from k to k + 1. Its term goes from m^(U−j)·2^k to m^(U−j)·2^(k+1), so **ΔN = +m^(U−j)·2^k**, and nothing else changes. ∎

I checked every legal swap of every word for m = 3, 5, 7 and L = 2…14: **294,915 swaps, 0 failures.**

**Corollary (PROVED).** D = 2^L − m^U is odd and coprime to m, so it's coprime to every step m^(U−j)·2^k. **A single swap always changes the residue.** Distance-1 pairs never collide.

## E1. Collisions by swap distance (`raw/E1_slices_raw.txt`, `raw/E1_collisions.txt`)

**Swap distance.** Between two words with the same number of ones it is d = Σⱼ|kⱼ − k′ⱼ|, the fewest adjacent swaps. It's also the area between the two counting staircases, d = Σ_p |c(p) − c′(p)|. That second form gives an **exact DP for the number of pairs at each distance** (state: ones so far in each word, area so far). Its total is checked against C(L, U)² on every slice.

**The slices** (`slice428.c`, every word) reproduce 379: 7,152 of 7,153 residues hit at (19, 12); 913,567 empties at (27, 17); 0 words on residue 0 everywhere.

**Collisions at (27, 17), 3x+1** (|D| = 5,077,565, 8,436,285 words):

| d | pairs at distance d | coin expectation | observed | ratio |
|---|---|---|---|---|
| 1 | 53,117,350 | 10.5 | **0** | 0 |
| 2 | 345,262,775 | 68.0 | **0** | 0 |
| 3 | 1,531,740,936 | 301.7 | **0** | 0 |
| 4 | 5,196,266,053 | 1,023.4 | **0** | 0 |
| 5 | 14,347,319,558 | 2,825.6 | **0** | 0 |
| 6 | 33,560,645,421 | 6,609.6 | **0** | 0 |
| 7 | 68,423,546,092 | 13,475.7 | 360 | 0.027 |
| 8 | 124,236,932,195 | 24,467.8 | 4,522 | 0.185 |
| 9 | 204,361,696,998 | 40,248.0 | 19,675 | 0.489 |
| 10 | 308,858,920,379 | 60,828.2 | 41,010 | 0.674 |

In total: 6,758,206 colliding pairs observed against 7,008,369 expected, a ratio of 0.964 and a **deficit of 250,163 pairs**. **80% of that deficit sits at d ≤ 14**, and the rest is spread thin.

The other slices show the same pattern (full tables in the raw file):
- (19, 12): gap below d = 5, ratio 0.988;
- (30, 13) on 5x+1: gap below d = 9, ratio 0.970, with 64% of the deficit at d ≤ 18;
- (8, 5): gap below d = 3. It's too small to say much about the variance, but the gap is there.

**Why there's a gap (PROVED for d = 1, HEURISTIC beyond).** A pair at distance d differs by a signed sum of d swap steps ±m^(U−j)·2^k. For it to collide, that sum has to be ≡ 0 mod |D|. With d = 1 that's impossible. With small d, there are only about (U·L)^d such sums, and they're structured: the same few powers of 2 and m keep appearing. They miss 0 mod |D| far more often than random residues would. The gap edge grows with |D| (3, 5, 7, 9 as |D| goes 13 → 1.5 × 10⁸), about as you'd expect if (U·L)^d has to reach |D| before the structured sums start hitting 0.

### From collisions to the 56 sigma (the quantitative link)

The occupancy counts c_r (words per residue) satisfy Σ c_r² = n + 2·(colliding pairs). So the collision deficit **is** a variance deficit.

For counts with mean λ and variance s², the empty-residue probability to second order is exp(−λ + (s² − λ)/2). That's the first two factorial cumulants, and it reduces to e^(−λ) when s² = λ, which is the random case.

| slice | λ | variance (obs / random) | empties observed | random | **predicted from the variance** | share explained |
|---|---|---|---|---|---|---|
| (27, 17), 3x+1 | 1.6615 | 1.5630 / 1.6615 | 913,567 | 964,013 | **917,669** | 92% |
| (30, 13), 5x+1 | 0.8149 | 0.7947 / 0.8149 | 64,393,523 | 65,056,876 | **64,401,595** | 99% |

**So the evenness 379 measured is explained: nearby words, in the swap sense, are forbidden from colliding,** and that one fact predicts the empty count to within 0.5%.

That answers 379's guess. The words really do behave like a low-discrepancy sweep, and the mechanism is the step menu. Like 379 said, though, it **doesn't touch residue 0**. Under-dispersion fills holes evenly, and 0 is still missed at about the coin rate.

## E2. The yardstick and residue 0

### (a) A calibrated expectation (`raw/E2_yardstick.txt`). Exact where small, HEURISTIC where large

The coin model expects necklaces/|D| integer cycles per slice. The calibrated model works per slice:
- **If |D| ≤ 20,000:** the exact share of *primitive* weight-U words with |D| | N. A DP over positions gives all words. The non-primitive words, the repeats v^d, are enumerated and removed. That share, times the necklace count, is the exact number of integer necklaces.
- **Otherwise:** the exact share for every prime power ≤ 20,000 dividing |D|, times 1/R for the large part R. The only model step is independence across different primes.

| ring, side | L range | coin flip | calibrated | found |
|---|---|---|---|---|
| **3x+1 positive** | 3…34 | 3.572 | **0.868** | **0** |
| 3x+1 negative | 3…34 | 2.106 | 2.120 | 2 |
| 5x+1 positive | 3…34 | 3.595 | 3.437 | 3 |
| 5x+1 negative | 3…34 | 0.746 | 0.198 | 0 |
| 7x+1 (P / N) | 3…30 | 1.677 / 0.879 | 1.088 / 0.082 | 1 / 0 |
| 9x+1 (P / N) | 3…30 | 0.508 / 1.546 | 0.028 / 1.045 | 0 / 1 |
| 11x+1, 13x+1 (all) | | 2.404 | 0.127 | 0 |
| 15x+1 (P / N) | 3…25 | 1.268 / 0.251 | 1.009 / 0.004 | 1 / 0 |
| 17x+1 (P / N) | 3…24 | 0.153 / 1.298 | 0.005 / 1.007 | 0 / 1 |
| **controls pooled** | | **16.43** | **10.15** | **9** |

**What closed the gap.** The big corrections all come from tiny-D slices where the coin is simply wrong:
- 3x+1 (8, 5), |D| = 13: coin 0.54, exact 0;
- 11x+1 (7, 2), |D| = 7: coin 0.43, exact 0;
- 7x+1 (14, 5), |D| = 423: coin 0.34, exact 0;
- the found cycles' own slices go the other way, e.g. 5x+1 (5, 2), |D| = 7: coin 0.29, exact 1.

Slices with a large prime part carry very little expectation: **0.53 across all controls and 0.44 on 3x+1's positive side.** There, calibration and coin agree to 1%.

**The honest reading.**
- The 0.55 factor wasn't a mysterious global bias. **The coin model is wrong exactly where |D| is small**, and that's where almost all the expected count lives at L ≤ 34. Replace those slices with exact counts and found/expected goes to **0.89**.
- **3x+1's positive side now expects 0.87 integer necklaces and shows 0: a 42% event.** In 379 the headline went 2.8% → 14%. Now it's simply unremarkable. (The exact part, 0.43, is "exact per slice", so it's a count of what *could* have happened at small L if independence held across primes. Most of it is the near-misses at (8, 5) and (5, 3) that turn out to be exactly 0.)
- Caveat: inside the exact slices this is close to tautological, since calibrated = found there by construction. The non-trivial statement is about the *model part*: slices with a large prime factor in |D| expected 0.53 (controls) and 0.44 (3x+1 positive) and showed 0 and 0. That's fine.

### (b) "Swap distance to 0" on (19, 12)

Inside the slice this is **infinite**: no word lands on residue 0 (exhaustive), so no chain of swaps reaches it. What I can say exactly:
- every word's distance-1 neighbours are on *other* residues (PROVED);
- **no two words within swap distance 4 of each other share a residue** at all (the collision gap, exhaustive);
- 0 is missed at the coin rate (2,652/7,153 = 0.37 expected integer necklaces in this slice), so the gap doesn't explain the miss.

A meaningful finite version would let ones stack (a relaxed lattice) and measure how many un-stacking moves separate the nearest N ≡ 0 configuration from a real word. That's 86 million relaxed states. I didn't run it (OPEN).

## Controls

| control | result |
|---|---|
| swap lemma | 294,915 / 294,915 ✓ |
| slice engine vs 379 | 7,152 / 7,153 hit at (19, 12); 913,567 empties at (27, 17); 82,567,778 hit at (30, 13) ✓ |
| pair-count DP | totals = C(L, U)² on every slice ✓ |
| Σ c_r² = n + 2·collisions | holds on every slice (it's how the variance is computed) ✓ |
| variance formula on random variance | returns the random empties exactly (964,013 and 65,056,876) ✓ |
| yardstick: coin column | reproduces 379's 3.572 / 2.106 / 3.595 / 0.746 and the 16.43 pooled ✓ |
| primitive correction | rings whose only expectation sits in exact slices come out close to the integer found (15x+1 P 1.009, 17x+1 N 1.007) ✓ |
| `blindspot_harness.py --selftest` | SELFTEST PASSED (`raw/verify.txt`) ✓ |

## Status ledger

| finding | tag |
|---|---|
| swap shifts N by m^(U−j)·2^k; distance-1 pairs never collide | PROVED |
| collision gap: none below d = 3, 5, 7, 9 on the four slices | COMPUTER-ASSISTED (exhaustive) |
| collision deficit predicts 92% / 99% of the empty-residue deficit | COMPUTER-ASSISTED (exact counts) + second-order formula (HEURISTIC truncation) |
| why the gap grows with \|D\| | HEURISTIC |
| calibrated yardstick: 16.43 → 10.15 vs 9 found | COMPUTER-ASSISTED (exact small-D) + HEURISTIC (cross-prime independence) |
| 3x+1 positive: 0 found vs 0.87 expected (42%) | HEURISTIC |
| relaxed "distance to 0" | OPEN |

## What I'd weld next

1. **Prove the gap edge.** "No collision below distance d₀(|D|)" is a statement about short signed sums of m^a·2^b missing 0 mod |D|. For convergent slices |D| is tiny compared with 2^L, so short sums are small integers and can only be ≡ 0 if they *equal* a multiple of |D|. That makes it a size argument.
2. **Use the gap as a discrepancy bound.** A residue set with no close collisions is spread out. Turning the gap into a quantitative bound on how many words share any residue might feed straight into the cycle counts.
3. **Push the calibrated yardstick to L = 38.** The exact-slice machinery is cheap. The open question is how the model part (large-prime slices) grows. That's where any real 3x+1 vs 5x+1 difference has to live.
