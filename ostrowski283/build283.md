# Build 283: The oracle stress-test and convergent coordinates along log₃2

**Baseline from Build 282:** #406 weight floor **≥ 10** (W4, W6, W8 closed for all n; w = 10 OPEN). Loop floor **10,781,274 ups**. #406 count **2N^(log₃2)**. The borrow law S_b((b−1)v) = (b−1)B_b(v) is PROVED, and the cross-base digit-sum No-Go is PROVED.

**Bottom line.**

1. **The continued fraction of log₃2 is exact (PROVED; integer comparisons 3ᵖ vs 2^q only).** a = [0; 1, 1, 1, 2, 2, 3, 1, 5, 2, **23**, 2, 2, 1, 1, **55**, 1, 4, 3, 1, 1, 15, …]. Convergents: 0/1, 1/1, 1/2, 2/3, 5/8, 12/19, 41/65, 53/84, 306/485, 665/1054, 15601/24727, 31867/50508, 79335/125743, 111202/176251, 190537/301994, 10590737/16785921, **10781274/17087915**, ….

   Two index corrections:
   - **The 23 is a₁₀.** The near-miss it creates sits at q₉ = **1054**, which is an *odd* convergent (3⁶⁶⁵ > 2¹⁰⁵⁴). So the sharpest early near-miss is a **run of nine 2s**, not a zero desert at 24727.
   - **The 55 is a₁₅,** so its near-miss sits at q₁₄ = 301994.

   The odd-q list is 3, 19, 84, 1054, **50508**, not 48400. Also notice that the standing loop floor 10,781,274 is the numerator p₁₆.
2. **The top of 2^q at every convergent, exactly (PROVED, checked k ≤ 12).**
   - At odd k, 2^q = 3ᵖ − d has a leading run of 2s of length exactly p − len₃(d − 1). The lengths are 2, 3, 5, 9 and 10 at q = 3, 19, 84, 1054 and 50508.
   - At even k, 2^q = 3ᵖ + d has top trit 1 and then a zero desert of exactly p − len₃(d) trits. The lengths are 2, 4, 6, 9 and 11 at q = 8, 65, 485, 24727 and 125743.
   - **Both lengths track log₃(q_(k+1)/ln 3) to within one.** One correction: for 2⁶⁵, d/3⁴¹ = 0.0115, not 0.0258, and the desert is **four** zeros (trits 37–40), one more than claimed.
3. **Every #406 slice is non-degenerate (PROVED, two lines).** A vanishing proper subsum leaves a vanishing complement, and one of the two is a nonempty sum of negative terms.
4. **The "exponential height" premise is wrong, and the truth is more useful.** I built explicit, non-degenerate, low-term {2,3} identities 3^N = Σ ±2ᵘ3ᵛ by a nearest-{2,3}-number cascade. Every one is exact and super-increasing, which is what makes it non-degenerate. Their height grows like **w·log w**: N/(w log₂ w) ≈ 0.9–1.1 out to N = 3200, w = 413 (COMPUTER-ASSISTED instances). The counting heuristic predicts the same w log w scale. So:
   - **(a)** An oracle bound for *general* (w+1)-term {2,3} equations can't be polynomial of degree below 1+. It can't be linear, either: every instance above violates Φ(w) ≤ 1.585w.
   - **(b)** #406 needs exactly a linear Φ (below about 1.585w) to eliminate every weight up to 0.63n.
   - **So no oracle for general {2,3} equations can ever close #406. That's a COMPUTER-ASSISTED refutation at every tested w, and HEURISTIC asymptotically.** The gap isn't about "the dimension blows up exponentially". It's about **the count of mixed terms 2ᵘ3ᵛ (about n² per slot) beating the count of pure terms 3ᵃ (about n per slot) by a log factor.**
5. **The conditional floors from the oracle table come out small.** A double-exponential oracle gives weight ≥ 11 even at n = 10^(10⁶). A 2^w oracle gives about log₂n. Build 282's unconditional floor of 10 already beats the double-exponential oracle for every n up to Φ(10) = 2^(2²⁰) ≈ 10^315,653. The radical-bound oracle is vacuous on one 3x+1 step and on monolithic words. The fixed-order recurrence oracle can't see the seam, whose order grows like 4·3^(k−1) + 1 (Build 277).
6. **The decoupling lemma is true (PROVED). It's exactly the top-trit sieve in new clothes.** 2^(q+r) splits into an upper block 2ʳ (or 2ʳ − 1 at odd K) and a lower block, with no carry, throughout the window 2ʳ|d| < 3ᵖ. Checked exactly at every convergent K = 2…12 for every r in its window. Only n = 2 and n = 8 survive any window. But the upper block is just ⌊2ⁿ/3ᵖ⌋, the top trits of 2ⁿ, so the multi-scale sieve keeps a share that falls like (2/3)^j per trit read. Measured on n ≤ 10⁵ against the exact log-measure (0.63092 vs 0.63093, …, 0.00379 vs 0.00382). That's Bucket B and gives back exactly 2N^(log₃2).
7. **Convergent ghosts (PROVED/COMPUTER-ASSISTED).** All six archive objects sit at convergents or semiconvergents of log₃2: −1 (1/1), {1, 2} (1/2), −5 (2/3), −17 (7/11), 76/5 (3/5) and 251/13 (5/8). The 5x+1 control does the same with *its* log₅2 (cycles {1, …} at 2/5 and {13, …}, {17, …} at 3/7). So it's a small-denominator effect, not a 3x+1 law.
   - **Exhaustive scan at (12, 19):** of all 50,388 words, none has 7153 | S_w, so there is **no integer cycle with 19 steps and 12 ups**. The control at (7, 11) finds exactly the 11 rotations of −17.
   - **Shadowing:** no positive x < 10⁷ runs a (12,19) word twice, and it's PROVED that none below **38,418,903** can. Every such ghost is negative, so a second pass needs 7153x + S_w ≥ 2³⁸. That's the cold-feed weld.

**Standing wall:** loop floor **10,781,274 ups**, #406 count **2N^(log₃2)**, weight floor **≥ 10**, all unchanged. **No wall break.** What moved: the exact convergent table, the reason oracles for general {2,3} equations can't close #406 (term counting, not dimension), and a PROVED identification of the decoupling sieve with the top-trit sieve.

Folder: `ostrowski283/`.
- Scripts in `scripts/`:
  - `cf283.py`: the exact continued-fraction engine.
  - `p0_283.py`, `e1_283.py`, `e2_283.py`, `e3_283.py`.
- Output in `raw/`. Run `python3 -I scripts/<name>.py` from `ostrowski283/`.
- Exact integers and fractions throughout, except where tagged MEASURED. The top-trit extraction in E2.2 uses 60-digit arithmetic, cross-checked against exact integers for n ≤ 3000.

**About names.** The brief's oracle labels come from the literature. Per this project's rules I use plain names:
- the **radical oracle** (a sum A + B = C is bounded by a power of the product of its distinct primes);
- the **many-term oracle ES(Φ)** (non-degenerate (w+1)-term {2,3} equations have height ≤ Φ(w));
- the **recurrence-zero oracle** (decides whether a fixed-order linear recurrence ever hits 0).

"Convergent coordinates" means the brief's greedy expansion of n in the convergent denominators q_k. All oracle material is fenced under **CONDITIONAL** headers.

---

## P0. Premise checks (`raw/P0.txt`)

### P0.1 The continued fraction (PROVED)

**The engine is exact.** Each partial quotient a_(k+1) is the largest m for which (p_(k−1) + m·p_k)/(q_(k−1) + m·q_k) stays on the same side of log₃2 as p_(k−1)/q_(k−1). "Which side" is decided only by comparing 3ᵖ with 2^q as integers. That gave a₀ … a₁₃ for q ≤ 200,000, and they agree with a 400-digit reference expansion, which supplies a₁₄ … a₂₁. Every convergent with q ≤ 10⁶ has its side re-checked by exact comparison: even k below (2^q > 3ᵖ), odd k above. Consecutive convergents have determinant ±1.

| k | a_k | p_k/q_k | side |
|---|---|---|---|
| 0–3 | 0, 1, 1, 1 | 0/1, 1/1, 1/2, 2/3 | alternating |
| 4 | 2 | 5/8 | 2⁸ > 3⁵ (d = 13) |
| 5 | 2 | 12/19 | 2¹⁹ < 3¹² (d = −7153) |
| 6 | 3 | 41/65 | below |
| 7 | 1 | 53/84 | above |
| 8 | 5 | 306/485 | below |
| 9 | 2 | 665/1054 | above |
| **10** | **23** | 15601/24727 | below |
| 11 | 2 | 31867/50508 | above |
| 12 | 2 | 79335/125743 | below |
| 13, 14 | 1, 1 | 111202/176251, 190537/301994 | above, below |
| **15** | **55** | 10590737/16785921 | above |
| 16 | 1 | **10781274**/17087915 | below |

The standing loop floor of 10,781,274 ups is p₁₆ (as Build 273 noticed). Build 268's first surviving length, 125,743, is q₁₂.

**How big a near-miss a_k buys:** |q_k θ − p_k| < 1/q_(k+1), and q_(k+1) ≈ a_(k+1)·q_k. So the near-miss at q_k is controlled by the *next* quotient. The 23 sharpens q₉ = 1054, and the 55 sharpens q₁₄ = 301994.

### P0.1b Digit structure at the convergents (PROVED; exact for k ≤ 12)

- **Odd k:** 2^q = 3ᵖ − d with 0 < d < 3ᵖ. The trits of 3ᵖ − d are 2 minus the trits of d − 1, so the leading 2-run has length **exactly p − len₃(d − 1)**. In particular the top trit (at p − 1) is 2, which confirms the brief's (2/3, 1) argument for every odd k ≥ 3.
- **Even k:** 2^q = 3ᵖ + d. The top trit is 1 at position p, followed by **exactly p − len₃(d) zeros**.

| q | 3 | 8 | 19 | 65 | 84 | 485 | 1054 | 24727 | 50508 | 125743 |
|---|---|---|---|---|---|---|---|---|---|---|
| top | 2-run 2 | 0-desert 2 | 2-run 3 | 0-desert **4** | 2-run 5 | 0-desert 6 | 2-run **9** | 0-desert 9 | 2-run 10 | 0-desert 11 |
| log₃(q_(k+1)/ln 3) | 1.81 | 2.59 | 3.71 | 3.95 | 5.54 | 6.25 | 9.12 | 9.77 | 10.60 | 10.91 |

**Your "over-shooting convergent kill" is right:** every odd convergent q ≥ 3 has 2^q ∉ 𝒞₃ on the spot, because the top trit is 2. The brief's run-length formula ⌊−log₃(1 − 2^q/3ᵖ)⌋ is the right size, and the exact length is the one above.

### P0.2 Non-degeneracy (PROVED)

Take 2ⁿ − Σ_(i<w) 3^(aᵢ) = 0 with 0 = a₀ < … . If a nonempty proper subsum Z vanished, its complement Z′ would vanish too. One of Z, Z′ omits the term 2ⁿ, so it's a nonempty sum of terms −3^(aᵢ), which is negative. That's a contradiction. The gcd of the terms is 1 because 3⁰ is one of them. ∎

### P0.3 Can (w+1)-term {2,3} equations have exponential height? What the data says

**I couldn't build exponential height, and the evidence says it's the wrong scale.** Your instinct mid-brief ("how do you jump multiplicatively with only + and −?") was the right worry. Squaring a sum multiplies the number of terms, and the two-term equations are finite. What *does* work is a **cascade**: subtract the nearest {2,3}-number, repeat. Near-ties between powers of 2 and 3 let each step shave about log₂(height) bits, so

  **height N with w ≈ N/log N terms, i.e. N ≈ w log w.**

**E1.0 instances (COMPUTER-ASSISTED; `raw/E1.txt`).** Each is an exact identity 3^N = Σ ±2^(uᵢ)3^(vᵢ) whose terms are **super-increasing** (each exceeds the sum of all later ones). That forces every signed subsum to be nonzero, so the (w+1)-term equation is non-degenerate by the P0.2 argument:

| N | terms w | max exponent | N/w | N/(w log₂ w) |
|---|---|---|---|---|
| 20 | 5 | 20 | 4.0 | 1.72 |
| 100 | 22 | 117 | 4.6 | 1.02 |
| 400 | 67 | 505 | 6.0 | 0.98 |
| 1600 | 218 | 2401 | 7.3 | 0.95 |
| 3200 | 413 | 4887 | 7.8 | 0.89 |

Example: 3²⁰ = 2¹⁹·3⁸ + 2¹⁶·3⁶ − 2⁷·3⁸ − 2⁶·3⁴ + 3⁴. Divide by 3⁴ and it's primitive with height 16 at w = 6 terms.

**E1.1 Counting heuristic (HEURISTIC).** There are about (2n²)ʷ signed (w+1)-term equations with exponents ≤ n, and a random one vanishes with chance about 6⁻ⁿ. So solutions stop near n ≈ 2w·log₂n/log₂6: about 4.7w at w = 10, 7.8w at w = 100, and 13.6w at w = 10⁴. **That's the same w log w scale as the cascades, and it isn't exponential.** The brief's two counts ((0.63n choose w) for pure powers, and n² per slot for mixed terms) are both right. The point is that they differ: pure terms cost about log n bits per slot, mixed terms about 2 log n.

---

## E1. The oracle scorecard

### CONDITIONAL (on the many-term oracle ES(Φ))

**Corollary E1.2.** If every non-degenerate (w+1)-term {2,3} equation has height ≤ Φ(w), then every #406 slice of weight w is one (P0.2), so wt₃(2ⁿ) ≥ min{even w : Φ(w) ≥ n}.

| Φ(w) | floor at n = 10⁶ | n = 10¹⁰⁰ | n = 10^(10⁶) |
|---|---|---|---|
| 2^(2^(2w)) (double-exponential) | 3 | 5 | 11 |
| 2^(w²) | 5 | 19 | 1,823 |
| 2^w | 20 | 333 | 3.3·10⁶ |
| w³ | 100 | 10^33.3 | 10^333333 |
| w log₂ w (the heuristic truth) | 62,747 | 10^97.5 | 10^999993.5 |
| 1.585w (what #406 needs) | 630,915 | 10^99.8 | 10^999999.8 |

**What #406 needs is a floor above 0.6309n + 1**, the maximum possible weight. That means Φ(w) < 1.585w at the relevant w.

### Theorem E1.3 (no general {2,3} oracle can close #406): COMPUTER-ASSISTED at each tested w, HEURISTIC in the limit

The cascades are non-degenerate (w+1)-term {2,3} equations with height ≥ N > 1.585·(w + 1) at every tested size (3.3w at w = 6, up to 7.7w at w = 414). So **any true ES(Φ) has Φ(w) > 1.585w at those w**. An oracle covering *all* {2,3} equations can at best deliver a floor of about n/log n, never 0.63n. To close #406 an oracle would have to be about **pure-3 equations 2ⁿ = Σ 3^(aᵢ) specifically**. That's #406 itself.

**About your "dimension blow-up seam":** I can't verify claims about how existing proof engines scale without importing them, so I don't. What's provable here is the floor any *true* oracle has to respect, and it sits at w log w. So the seam between "fixed w" and "w ≍ 0.315n" is a **term-count seam** (n² choices per mixed slot), not a dimension seam. The double-exponential row shows how little a realistic oracle buys: Build 282's unconditional floor of 10 already beats it for every n up to 2^(2²⁰) ≈ 10^315,653.

### CONDITIONAL (on the radical oracle): vacuous on both 3x+1 shapes (PROVED)

- **One step 3x + 1 = 2ᵛx′.** The oracle gives 2ᵛx′ ≤ K_ε·rad(3x·2ᵛx′)^(1+ε) ≤ K_ε(6xx′)^(1+ε). But 2ᵛx′ = 3x + 1 exactly, so the trivial bound 2ᵛ ≤ 3x + 1 is already stronger for every ε > 0, x ≥ 1. **Vacuous.**
- **Monolithic word 3ᵁx + S_W = 2ᴷT^K x.** S_W is an integer of size about 3ᵁ2ᴷ with uncontrolled primes ≥ 5, so the radical is as large as the terms and the oracle says nothing. On a closed loop, (2ᴷ − 3ᵁ)x = S_W, and the oracle applied to 2ᴷ − 3ᵁ = D gives |D| ≥ c_ε·2^((1−ε)K). Then x ≤ S_W/|D| ≤ C·K·2^(εK)·(3ᵁ/2ᴷ). That's a polynomial-times-2^(εK) ceiling. It never says "no loop", and it's weaker than the census floor of 10,781,274 ups (same shape as Build 273's ceiling).

### CONDITIONAL (on the recurrence-zero oracle): can't see the seam

The oracle decides zeros only for a linear recurrence of **fixed** order d. Build 277 PROVED the exact orders: the step-k parity observable of 3x+1 has order 2ᵏ + 1, and the #406 digit observable at depth k has order 4·3^(k−1) + 1. Both are unbounded in k. So:
- any encoding of "Tᵏx", or of "2ⁿ ∈ 𝒞₃ through depth k", has order growing with k;
- a single question about all k is a question about a sequence of infinite order, outside the oracle's input class;
- for each fixed k the oracle answers a finite question we can already answer by census.

**Untouched:** #406's 2N^(log₃2), the forced middle-weight zone, the aperiodic B₃,₂ relay u ↦ round(9u/8), and aperiodic 3x+1. Build 277's own warning applies too: plain halving has the same orders, so order is blind to the dynamics.

### Grand-oracle scorecard

| Oracle | What moves | What stays locked |
|---|---|---|
| Radical | nothing (one step and words are vacuous; loops get a polynomial·2^(εK) ceiling below the census floor) | everything |
| Many-term ES(Φ), any true Φ | a growing weight floor Φ⁻¹(n), at best about n/log n | weights from n/log n up to 0.63n, so #406 stays open; Collatz is untouched (no fixed number of terms) |
| Recurrence-zero (fixed order) | each fixed depth k, already decidable by census | every all-k statement (order 2ᵏ + 1 and 4·3^(k−1) + 1 → ∞) |
| All three combined | the union of the above | #406 count, the forced middle zone, the aperiodic B₃,₂ relay, aperiodic 3x+1 |

---

## E2. Convergent coordinates on #406 (`raw/E2.txt`)

### E2.1 The decoupling lemma (PROVED; checked exactly at K = 2…12, every r in the window)

- **Even K** (2^q = 3ᵖ + d, d > 0), while 2ʳd < 3ᵖ: 2^(q+r) = 2ʳ·3ᵖ + 2ʳd. Division by 3ᵖ is unique, so **trits ≥ p are the trits of 2ʳ, and trits < p are the trits of 2ʳd.** Hence 2^(q+r) ∈ 𝒞₃ ⇔ 2ʳ ∈ 𝒞₃ and 2ʳd ∈ 𝒞₃. Your hand check at q = 8 (r = 0 alive, r = 1, 3, 4 killed by the upper block, r = 2 killed by 52 = 1221₃) is exactly what the script prints.
- **Odd K** (2^q = 3ᵖ − d), while 2ʳd ≤ 3ᵖ: 2^(q+r) = (2ʳ − 1)·3ᵖ + (3ᵖ − 2ʳd). The lower block starts with the 2-run of P0.1b whenever 2ʳd < 3^(p−1), so it's killed on the spot.

Window by window, only **n = 2 (K = 2, r = 0) and n = 8 (K = 4, r = 0)** survive. At q = 24727, for example, every r = 0 … 15 dies: r = 0, 2 and 8 by the lower block, and the rest by the upper block.

### E2.2 Why it doesn't climb: the upper block *is* the top trits

When the window closes (2ʳd ≥ 3ᵖ), the carry m = ⌊2ʳd/3ᵖ⌋ enters and the upper block becomes 2ʳ + m = ⌊2ⁿ/3ᵖ⌋. That's exactly the top trits of 2ⁿ. So the convergent sieve at depth j is the **top-j-trit sieve**, and it's governed by the fractional part of nθ. That's real size, Bucket B:

| top trits read | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 12 | 14 |
|---|---|---|---|---|---|---|---|---|---|
| survivors, n ∈ [9, 10⁵] | 0.63092 | 0.46498 | 0.32297 | 0.21852 | 0.09779 | 0.04348 | 0.01918 | 0.00837 | 0.00379 |
| exact log-measure | 0.63093 | 0.46497 | 0.32297 | 0.21853 | 0.09778 | 0.04349 | 0.01933 | 0.00859 | 0.00382 |

The ratio to (2/3)^j settles at 1.1148. **Every trit read costs exactly a factor 2/3.** Killing every n ≤ N takes j ≈ log₃N trits, and the survivor count is 2N^(log₃2) again, as in Builds 268 and 273. Build 280's 63.1% is the limiting condition "mantissa ≤ 1.5" (2ⁿ ≤ 11…1₃), with share log₃1.5 = 0.369. The table's first column is the weaker "top trit is 1" check.

**Placement:** the decoupling lemma is a clean PROVED device (Bucket B, real size). The windows where it decouples have length about log₂q_(K+1), so they cover a vanishing share of n. Outside them it's the known sieve. **No multi-scale induction appears.** The only inductive content is "2ʳ ∈ 𝒞₃ for small r", which is the census itself.

---

## E3. Convergent ghosts and the (12, 19) scan (`raw/E3.txt`)

### E3.1 The ghost table (PROVED by exact enumeration of the words)

For every parity word w of length q with p ups, T^q x = (3ᵖx + S_w)/2^q, and the ghost is g_w = S_w/(2^q − 3ᵖ). For each (p, q) I listed every self-consistent ghost (one that runs its own word 2-adically):

| p/q | D = 2^q − 3ᵖ | what lives there | type |
|---|---|---|---|
| 1/1 | −1 | cycle −1 | convergent |
| 1/2 | +1 | cycle {1, 2} | convergent |
| 2/3 | −1 | cycle {−5, −7, −10} | convergent |
| 3/5 | +5 | ghost 76/5 (one of 10) | semiconvergent (mediant of 1/2, 2/3) |
| 5/8 | +13 | ghost 251/13 (one of 56) | convergent |
| 7/11 | −139 | cycle −17 (S_w = 2363), the only integer cycle among 330 | semiconvergent |

**Yes, every archive object sits at a convergent or semiconvergent. Here's the honest reading.** *Every* word gives a rational ghost, so the archive kept the small-denominator ones, and a small |2^q − 3ᵖ| *is* the near-tie condition. **The 5x+1 control shows the same law for log₅2:** cycle {1, 3, 8, 4, 2} at 2/5 (D = 7, a semiconvergent), and cycles {13, …} and {17, …} at 3/7 (D = 3, a convergent).

### E3.2 Exhaustive (12, 19) scan (COMPUTER-ASSISTED)

D = 2¹⁹ − 3¹² = −7153. **All C(19, 12) = 50,388 words: none has 7153 | S_w.** So there's no integer cycle, of either sign, with 19 steps and 12 ups. The same code at (7, 11) finds exactly 11 words with 139 | S_w, the 11 rotations of −17, which confirms it would have seen one. Every (12, 19) ghost is negative and non-integral. The smallest is −527345/7153 ≈ −73.7.

### E3.3 Shadowing at q₅ = 19

Of the x < 10⁷, 961,080 start with a 12-up, 19-step word. **None repeats it, not even once.**

**PROVED:** two passes need 2³⁸ | 7153x + S_w. Since 7153x + S_w > 0, that forces 7153x + S_w ≥ 2³⁸, so x ≥ (2³⁸ − max S_w)/7153 = **38,418,903**. Here max S_w = 67,500,160. The zero isn't luck. It's the cold-feed weld again: these ghosts are negative, so a positive integer can only agree with one to 38 bits once it's at least that big.

---

## Lethal-control gauntlet

| Control | Oracle scorecard (E1) | Decoupling / top-trit sieve (E2) | Convergent ghosts (E3) |
|---|---|---|---|
| **5x+1** | Radical oracle is equally vacuous on one 5x+1 step | n/a | **Fires the same way:** its cycles sit at 2/5 and 3/7, (semi)convergents of log₅2. So the ghost law is generic |
| **Negative cycles −1, −5, −17** | n/a | n/a | At 1/1, 2/3 and 7/11, as listed |
| **B₃** | n/a | n/a | B₃'s return slopes are ¾ and ½, never near 1, so it has no near-tie ghosts. Silent, correct |
| **B₃,₂** | aperiodic relay untouched by every oracle | n/a | Its ghost −5 is the 3x+1 cycle −5 itself (word UUD, at the convergent 2/3, slope 9/8 = 3²/2³). Its ghost −9 belongs to the cooldown branch, which has no 3x+1 counterpart |
| **Plain halving** | the recurrence oracle sees the same orders (Build 277), so it's blind | n/a | no odd steps, no ghosts but 0 |
| **Base 4** | n/a | 2ⁿ = 4^(n/2) is a single digit. log₄2 = ½ is rational, so the continued fraction stops, there are no near-ties, and the decoupling is exact forever (the upper block is 1) | n/a |
| **Base 5** | n/a | Same lemma with log₅2 = [0; 2, 3, 9, 2, …]. It's generic real-size reading (Bucket B), not specific to base 3 | n/a |
| **76/5, 251/13** | n/a | n/a | At 3/5 and 5/8, with D = 5 and 13 |

---

## Verdict and Audit 269 placement

1. **Grand-oracle scorecard:** see the E1 table. The conditional floor is wt₃(2ⁿ) ≥ Φ⁻¹(n). The refuting fact is that true heights of mixed {2,3} equations are about w log w (COMPUTER-ASSISTED instances, HEURISTIC limit), so no oracle covering general {2,3} equations reaches 0.63n. The seam is the term count, not the dimension.
2. **Decoupling lemma and sieve scorecard:** PROVED lemma. Only n = 2 and n = 8 survive any window. The depth-j sieve is the top-trit sieve with survival (2/3)^j·1.1148, which gives back 2N^(log₃2).
3. **Convergent ghost table and the (12, 19) scan:** as above, with no cycle at (12, 19). The shadowing bound is x ≥ 38,418,903 for a double pass (PROVED).

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Exact continued fraction of log₃2, index corrections | PROVED | B (real size) | — | No |
| 2-runs and zero deserts at convergents | PROVED | B | closed, per convergent | No |
| Non-degeneracy of #406 slices | PROVED | A | — | No |
| Cascade identities of height about w log w | COMPUTER-ASSISTED (each identity) / HEURISTIC (rate) | A + B | finite objects | No |
| No general {2,3} oracle closes #406 | CONDITIONAL framing, COMPUTER-ASSISTED refutation of linear Φ | meta no-go on oracle class | — | No: it shuts the oracle door |
| Radical oracle vacuous on 3x+1 steps and words | PROVED (given the oracle's form) | meta | — | No |
| Recurrence-zero oracle blind past fixed depth | PROVED (from Build 277's orders) | C/D (order) | — | No |
| Decoupling lemma = top-trit sieve | PROVED | B | closed | No |
| Ghost law at (semi)convergents | PROVED (enumeration) | B (near-ties) | closed (finite words) | No |
| No (12, 19) cycle | COMPUTER-ASSISTED | D | closed | No |
| Double-pass shadowing bound 38,418,903 | PROVED | A + B weld | closed words | No: it's the cold-feed weld |
| B₃,₂ infinite relay / aperiodic 3x+1 | OPEN | — | aperiodic | **Still the empty cell** |

### Standing benchmarks

| Benchmark | After Build 282 | After Build 283 |
|---|---|---|
| Collatz loop floor | 10,781,274 ups (= p₁₆ of log₃2) | unchanged |
| #406 unconditional count | ≤ 2N^(log₃2) | unchanged (the convergent sieve reproduces it) |
| #406 weight floor | ≥ 10 | unchanged |
| Integer cycles at (12, 19) | — | none (all 50,388 words) |
| Wall break | No | **No** |

## Corrections recorded

1. a = 23 is a₁₀ and a = 55 is a₁₅. The sharp near-misses they create are at q₉ = 1054 (a 2-run, odd) and q₁₄ = 301994, not at 24727.
2. The odd convergent denominators are 3, 19, 84, 1054, 50508, not 48400.
3. δ₆/3⁴¹ = 0.0115, not 0.0258. The zero desert under the top of 2⁶⁵ is 4 trits (37–40), not 3.
4. "Even the sharpest oracle must blow up exponentially in w" isn't what the evidence shows. True heights look like w log w. What's PROVED-by-instance is that they're superlinear, and that's already enough to stop any general oracle short of 0.63n.
5. Build 280's "63.09%" is the share killed by the mantissa ≤ 1.5 test, not by the top-trit test alone (that one kills 36.9%).

## On the bench

1. A rigorous version of the cascade rate (every X has a {2,3}-number within X/(log X)^c, proved from the continued fraction alone), which would turn the w log w lower bound into a theorem.
2. An oracle for **pure-3** equations only. That's where #406 lives, and the term-count argument says its heuristic height is linear (about n per slot), right at the edge.
3. The (12, 19)-type scans at (41, 65) and beyond need a smarter method than word enumeration: C(65, 41) is about 10¹⁸.
