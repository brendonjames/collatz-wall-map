# Build 379: how close does the cycle equation get to an integer? Exact reduced denominators on every necklace to L = 34

Folder `divgap379/`. Everything here is exact integer arithmetic: the C scanner carries N(w) in 128-bit integers, factors every denominator from an exact table, and a Python big-integer checker re-derives every witness and re-runs every claimed cycle through the map.

| File | What it does |
|---|---|
| `scripts/divgap379.c` | The necklace scanner. Walks every primitive necklace of length L (least-rotation leaders, built one letter at a time), carries N and U along the walk, and at each leaf computes r = N mod \|D\|, gcd(N, \|D\|) from the exact prime table, D_red, and then walks the whole orbit of that necklace (all L rotations) with a division-free residue update to find the closest approach to an integer and to a *nonzero* integer. 4 OpenMP threads. Compile flag `-DPLANT=<bits>` plants a fake integer hit for the harness test. |
| `scripts/factors379.py` | Exact factor table of \|2^L − m^U\| for every (L, U); each row is multiplied back out and checked. The scanner checks it again and refuses to run on a mismatch. |
| `scripts/check379.py` | Regression against 348, map re-run of every integer hit, and a brute-force recomputation of every STAT field (all rotations of all words, exact fractions) for L ≤ 17. |
| `scripts/e1an379.py`, `e1an379_lib.py`, `e1sum379.py` | E1 tables, the coin-flip count of expected integer necklaces, near-miss statistics. |
| `scripts/e2slice379.c`, `scripts/e2an379.py` | One (L, U) slice: every word (or a uniform sample), residue coverage mod \|D\|, multiplicity histogram, per-prime divisibility, and a shuffled baseline. |
| `scripts/ctrl379.py` | P0 numbers, the rotation-identity check, every control cycle and ghost, the 4/2 ring, and the harness self-test (corrupted table, planted hit). |
| `raw/` | `E1_m3.txt`, `E1_m5.txt` (scanner output), `E1_check_m*.txt`, `E1_tables_m*.md` (full tables, both sides), `E1_summary.txt`, `E1_ext_*.txt` (L = 35 and beyond), `E2_slices.txt`, `E2_multiplicity.txt`, `CTRL.txt`, `CTRL_m7.txt` … `CTRL_m17.txt`, `CTRL_yardstick.txt`, `CTRL_harness_selftest.txt`. |

## The short version

1. **Your shift lemma is right, and it carries the whole build (PROVED).** A rotation multiplies N by m^{w₀}/2 modulo D, and both of those are units because D is odd and coprime to m. So gcd(N, D) and D_red are properties of the *necklace*, not of the word. That is what lets one leaf per necklace stand in for L words: 1,043,325,198 necklaces per ring cover all 34,359,738,366 words of length 1 … 34. The full sweep takes about 10 seconds per ring.

2. **Nothing new to L = 34.** The integer cycles are exactly the known ones:
   - 3x+1: 0, {1, 2}, −1, −5 and −17;
   - 5x+1: 0, {1, 3, 8, 4, 2}, 13, 17 and {−1, −2}.
   
   The scanner matches 348's L ≤ 22 census to the word (7,286,512 positive-side words with 18 integer hits; 2,368,164 with 22). It also matches a brute-force recomputation of every field to L = 17 with 0 mismatches. A bonus run reaches L = 37 on 5x+1 and L = 38 on 3x+1 (see E1.5).

3. **"Beating 5" is impossible, and 5 gets tied (PROVED, then MEASURED).** On 3x+1, D is coprime to 6, and D_red divides D. So the smallest D_red above 1 is 5, full stop. It is reached at L = 3 (x₀ = 4/5), at L = 5 (the 19/5 ghost plus one more necklace), and again at **L = 27**, where two necklaces have x₀ = 2872/5. There the cancellation is gcd = 1,015,513 = 71 · 14303 out of D = 5,077,565. On 5x+1 the floor is 3 (D is coprime to 10), and it is hit at L = 3 and L = 7.
   - The per-length minimum of D_red does **not** grow with L. For L ≥ 20 on the 3x+1 positive side it reads 41, 103, 145, 31, 13, 119, 131, 5, 47, 53, 67, 17, 337, 125, 115.
   - There is no widening gap in this meter at all.

4. **Your "distance to ℤ" meter has a trapdoor, the zero ghost (PROVED).** On the positive side, the necklace 0^{L−1}1 has the orbit point 1/(2^L − m), which sits next to the fixed point 0. Nothing can beat that, because every distance is at least 1/D_red ≥ 1/|D| ≥ 1/(2^L − m). So min_t ‖x_t‖ is *exactly* 1/(2^L − m) at every L, and that says nothing about cycles.
   - I re-aimed the meter at the **nonzero** integers, which is what "distance to ℤ≥1" was after.
   - With that meter, the closest approach is still essentially the floor. On 3x+1's positive side it is a numerator of exactly 1 over that word's own |D| at 23 of the 32 lengths. For example, at L = 33 the orbit point is 8575585684/8575585685, which is 1 − 1/D.
   - The cycle equation misses the integers by the smallest margin its denominator allows, over and over. This is a **saturation** picture, not a gap picture.

5. **The count is where 3x+1 looks odd, and a control mostly deflates it.**
   - Treat every necklace as a coin with chance 1/|D| of landing on an integer. The 3x+1 positive side for L = 3 … 34 should then have shown about **3.57** nontrivial integer necklaces. It showed **0**, which on its own is a 2.8% shot.
   - The same yardstick run on 3x+1's negative side and on 5x+1, 7x+1, 9x+1, 11x+1, 13x+1, 15x+1 and 17x+1 predicts **16.43** and finds **9**. So the yardstick over-predicts across the board by a factor of about 0.55.
   - Recalibrated, 3x+1's expected count is about 1.96, and zero hits is a 14% event (HEURISTIC). It is suggestive, not a signal.

6. **The convergent slices are *more evenly covered than random*, and 0 still goes missing (MEASURED).**
   - At (19, 12) the 50,388 words hit **every one of the 7,152 nonzero residues mod 7,153 and miss only 0**. A uniform random draw of the same size would leave about 6 holes; a shuffled run left 10.
   - At (27, 17) the words cover 82.01% of residues against a random 81.02%. That is about 50,000 more residues than chance, roughly 56 standard deviations. A shuffled baseline sits right on the random model.
   - 5x+1's (30, 13) slice shows the same excess.
   - So the residues N(w) mod D are spread *smoother* than random draws. That is real structure, and it is not what keeps 0 out: 0 is missed at about the rate the counting predicts. The mechanism is OPEN.

7. **The entropy deficit is the right story for the decay of the expected count, but this window cannot see the 3x+1 versus 5x+1 gap.**
   - The fitted slope of log₂ of the expected count over L = 10 … 34 is −0.099 per letter on 3x+1 and −0.115 on 5x+1.
   - Both are dominated by the 1/L factor (about −0.074 per letter across this window) and by which U happen to land near a convergent.
   - The −0.050 versus −0.014 separation is a long-range statement. At L ≤ 34 it is drowned by how lumpy |2^L − m^U| is (HEURISTIC).
   - The two 5x+1 cycles at L = 7 sit exactly where one slice carries 1.7 expected hits (D = 3).

8. **The conjugacy pairs are now explicit at the word level (COMPUTER-ASSISTED).** 5x+1's cycles 1, 13 and 17 have the *same necklaces* as the 3x+1 rationals 5/23, 19/101 and 31/101. Same word, same N up to the multiplier, different denominators:
   - 2^5 − 5^2 = 7 against 2^5 − 3^2 = 23;
   - 2^7 − 5^3 = 3 against 2^7 − 3^3 = 101.
   
   348's line "divisibility does all the work" now has a concrete face: the same combinatorial object meets a denominator of 3 on one ring and 101 on the other.

## P0. Premises

### P0.1 The shift lemma (PROVED)

Build the word left to right. Set N₀ = 0 and N_{k+1} = m^{w_k} N_k + w_k 2^k. Then after k letters, 2^k x_k = m^{U_k} x₀ + N_k. A cycle of length L closes when x_L = x₀, which is (2^L − m^U) x₀ = N. With D = 2^L − m^U ≠ 0, the cycle point is x₀ = N/D, and it is the *only* fixed point of the composed affine map, since its slope m^U/2^L is not 1.

Now rotate the word: σw = w₁ … w_{L−1} w₀. The cycle point of σw is the next point on the same cycle, x₁ = (m^{w₀} x₀ + w₀)/2. Write both as N/D with the same D (rotation does not change U) and clear denominators:

  **2 N(σw) = m^{w₀} N(w) + w₀ D.**

- Anything dividing both N(w) and D divides the right side, hence 2N(σw), hence N(σw), because D is odd.
- Anything dividing both N(σw) and D divides m^{w₀} N(w), hence N(w), because gcd(D, m) = 1. That holds since D ≡ 2^L mod m and m is odd.

So gcd(N(σw), D) = gcd(N(w), D), and D_red(σw) = D_red(w). This is true for every odd m ≥ 3 and every word with D ≠ 0.

- Checked: 3,000 random words each for m = 3, 5 and 7, up to L = 40. Every rotation agreed and the identity held, with 0 failures.
- For m = 4 it fails 2,922 times out of 3,000 (`raw/CTRL.txt`). Exactly the coprimality is doing the work.

**Bonus from the same identity.** Reduced mod |D|, a rotation is r ↦ m^{w₀} · r · 2⁻¹. That is a division-free update: a 1-letter is a multiply by m with at most m − 1 subtractions, and halving mod an odd number is a shift. That is how the scanner walks every orbit point of every necklace for almost nothing.

### P0.2 Why 2-adic distance is useless here (PROVED)

D is odd, so x₀ = N/D is a 2-adic integer. The positive integers are dense in the 2-adic integers, since any 2-adic integer is a limit of its own truncations. So the 2-adic distance from x₀ to ℤ≥1 is 0 for *every* word. The meters that can tell anything apart are the archimedean ones: D_red, and how close the real number x_t gets to an integer.

### P0.3 The zero ghost: the brief's ‖x_t‖ meter is degenerate (PROVED)

- On the positive side, take the necklace 0^{L−1}1. Its N is 2^{L−1}, its D is 2^L − m, and its orbit contains the point 1/(2^L − m). Run it forward: L − 1 halvings get there from 2^{L−1}/(2^L − m), and one odd step brings it back.
- That point is 1/(2^L − m) away from the integer 0.
- Conversely, every non-integer orbit point is at least 1/D_red ≥ 1/|D| from any integer, and on the positive side |D| = 2^L − m^U ≤ 2^L − m.
- So **min over all necklaces and all t of ‖x_t‖ equals 1/(2^L − m), exactly, at every L**. The scanner shows 1/(2^L − 3) for every L from 3 to 34 on 3x+1, with no exceptions.
- This is the fixed point 0 casting a shadow, not a near-cycle. The meter I actually report is **the distance from |x_t| to the nearest nonzero integer** (to 1 when |x_t| < 1), minimised over all L orbit points of every necklace. The scanner tracks the exact pair (⌊|x_t|⌋, residue) along the orbit to get it, and the checker reproduces it by brute force.

### P0.4 Corrections to the brief's numbers (COMPUTER-ASSISTED; `raw/CTRL.txt`)

| Item | Brief | Exact |
|---|---|---|
| Necklaces at (19, 12) | 6,603 | **2,652** = C(19, 12)/19 (gcd(19, 12) = 1, so every word is primitive) |
| D at (27, 17) | +5,077,589 | **+5,077,565** = 5 · 71 · 14,303 |
| Necklaces at (27, 17) | 312,455 | 312,455 ✓ |
| D at (46, 29) | (none given) | +1,738,366,812,781 = 39,409 · 44,110,909; 38,036,848,410 necklaces |
| "Does anything beat D_red = 5?" | open question | **No, by arithmetic.** D_red divides D, and D is coprime to 6, so D_red ≥ 5. The question becomes how often 5 is tied. On 5x+1, D is coprime to 10, so the floor is 3. |
| Necklaces to L = 34 | ~10⁹ | **1,043,325,198** per ring (34,359,738,366 words) |
| Entropy rates | 0.9500 and 0.9861 | H₂(log₃2) = 0.94996, H₂(log₅2) = 0.98609 ✓ |
| Time | under a minute on 3 cores | about 10 s per ring on 4 threads, including the orbit walk |

### P0.5 Regression against 348 (COMPUTER-ASSISTED; `raw/E1_check_m3.txt`, `raw/E1_check_m5.txt`)

348 counted *every* word of length 1 … 22, primitive or not. A repeated word has the same sign of D as its primitive root, so 348's positive-side count is Σ_L Σ_{d | L} d · (positive primitive necklaces of length d).

| Ring | 348 positive-side words | Scanner, rebuilt | 348 integer primitive words | Scanner |
|---|---|---|---|---|
| 3x+1 | 7,286,512 | **7,286,512** | 18 | **18** = 1 (0) + 1 (−1) + 2 ({1, 2}) + 3 (−5) + 11 (−17) |
| 5x+1 | 2,368,164 | **2,368,164** | 22 | **22** = 1 (0) + 2 ({−1, −2}) + 5 ({1 …}) + 7 (13) + 7 (17) |

- On top of that, a brute force over every word of length ≤ 17 recomputes every STAT field exactly: count, integer count, min D_red and its multiplicity, max gcd, min ‖x₀‖, the orbit minimum and the nonzero-integer minimum. Using fractions on every rotation, it gives **0 mismatches** on both rings and both sides.
- The rotation invariance of D_red was asserted on every one of those rotations as well.

## E1. Every primitive necklace, L = 1 … 34, both rings, both signs

### E1.1 Integer cycles, certified (COMPUTER-ASSISTED; `raw/E1_m3.txt`, `raw/E1_m5.txt`)

Every hit below was re-derived from its word and re-run through the map by `check379.py` (map-verified = True). There are no others for L ≤ 34.

| Ring | Positive side | Negative side |
|---|---|---|
| 3x+1 | 0 (L = 1); {1, 2} (L = 2) | −1 (L = 1); −5 cycle (L = 3, x₀ = −10); −17 cycle (L = 11, x₀ = −136) |
| 5x+1 | 0 (L = 1); {1, 3, 8, 4, 2} (L = 5, x₀ = 8); 13 cycle (L = 7, x₀ = 208); 17 cycle (L = 7, x₀ = 108) | {−1, −2} (L = 2) |

The x₀ shown is the cycle point of the least rotation (the necklace leader), so it is whichever cycle member that rotation lands on.

### E1.2 The tables (COMPUTER-ASSISTED; exact witnesses re-derived in Python)

"Closest |x_k| to a nonzero integer" is minimised over every orbit point of every necklace of that length, written as (distance numerator)/(that word's |D|). The full tables for both sides, including expected counts, the any-integer meter and the share of necklaces with gcd > 1, are in `raw/E1_tables_m3.md` and `raw/E1_tables_m5.md`.

**3x+1, positive side (2^L > 3^U)**

| L | necklaces | integer | min D_red > 1 (how many) | a witness x₀ | biggest cancellation gcd | closest |x_k| to a nonzero integer |
|---|---|---|---|---|---|---|
| 3 | 1 | 0 | 5 (1) | 4/5 | 1 | 1/5 (next to 1) |
| 4 | 2 | 0 | 7 (1) | 20/7 | 1 | 1/7 (next to 3) |
| 5 | 5 | 0 | 5 (2) | 58/5 | 1 | 1/23 (next to 1) |
| 6 | 6 | 0 | 11 (1) | 16/11 | 5 | 1/55 (next to 1) |
| 7 | 14 | 0 | 17 (1) | 16/17 | 7 | 1/101 (next to 3) |
| 8 | 26 | 0 | 13 (7) | 908/13 | 7 | 3/229 (next to 1) |
| 9 | 42 | 0 | 97 (1) | 104/97 | 5 | 1/485 (next to 1) |
| 10 | 82 | 0 | 59 (6) | 868/59 | 11 | 2/943 (next to 1) |
| 11 | 135 | 0 | 19 (1) | 56/19 | 95 | 1/1,805 (next to 1) |
| 12 | 271 | 0 | 55 (1) | 128/55 | 73 | 1/3,367 (next to 3) |
| 13 | 546 | 0 | 233 (15) | 7864/233 | 23 | 2/6,005 (next to 1) |
| 14 | 915 | 0 | 11 (1) | 124/11 | 893 | 1/16,303 (next to 1) |
| 15 | 1,853 | 0 | 73 (1) | 404/73 | 359 | 1/32,039 (next to 1) |
| 16 | 3,652 | 0 | 25 (1) | 176/25 | 2,359 | 1/58,975 (next to 3) |
| 17 | 6,429 | 0 | 29 (1) | 88/29 | 3,841 | 2/124,511 (next to 3) |
| 18 | 12,808 | 0 | 47 (1) | 88/47 | 5,531 | 1/242,461 (next to 2) |
| 19 | 22,637 | 0 | 215 (2) | 496/215 | 2,347 | 1/504,605 (next to 1) |
| 20 | 45,487 | 0 | 41 (1) | 256/41 | 25,415 | 2/1,042,015 (next to 3) |
| 21 | 90,410 | 0 | 103 (1) | 320/103 | 20,297 | 1/2,038,103 (next to 3) |
| 22 | 163,293 | 0 | 145 (1) | 656/145 | 28,519 | 2/2,599,981 (next to 7) |
| 23 | 326,419 | 0 | 31 (1) | 104/31 | 253,457 | 1/3,605,639 (next to 11) |
| 24 | 645,920 | 0 | 13 (1) | 2096/13 | 249,935 | 5/16,600,069 (next to 3) |
| 25 | 1,188,146 | 0 | 119 (1) | 2392/119 | 241,777 | 1/19,205,525 (next to 6) |
| 26 | 2,363,201 | 0 | 131 (2) | 208/131 | 500,111 | 2/66,577,423 (next to 3) |
| 27 | 4,667,586 | 0 | 5 (2) | 2872/5 | 1,153,247 | 1/133,686,287 (next to 1) |
| 28 | 8,700,043 | 0 | 47 (1) | 400/47 | 4,795,505 | 1/139,295,293 (next to 40) |
| 29 | 17,253,495 | 0 | 53 (1) | 700/53 | 7,693,033 | 1/536,811,863 (next to 1) |
| 30 | 32,202,558 | 0 | 67 (1) | 368/67 | 15,383,509 | 1/1,030,695,103 (next to 3) |
| 31 | 64,091,553 | 0 | 17 (1) | 280/17 | 103,533,127 | 1/2,133,134,741 (next to 3) |
| 32 | 126,821,561 | 0 | 337 (3) | 944/337 | 12,616,975 | 1/3,132,705,829 (next to 13) |
| 33 | 239,118,269 | 0 | 125 (2) | 1528/125 | 59,421,385 | 1/8,575,585,685 (next to 1) |
| 34 | 474,603,434 | 0 | 115 (1) | 272/115 | 146,021,293 | 2/17,136,822,463 (next to 1) |

**5x+1, positive side (2^L > 5^U)**

| L | necklaces | integer | min D_red > 1 (how many) | a witness x₀ | biggest cancellation gcd | closest |x_k| to a nonzero integer |
|---|---|---|---|---|---|---|
| 3 | 1 | 0 | 3 (1) | 4/3 | 1 | 1/3 (next to 1) |
| 4 | 1 | 0 | 11 (1) | 8/11 | 1 | 3/11 (next to 1) |
| 5 | 3 | 1 | 7 (1) | 36/7 | 1 | 1/7 (next to 5) |
| 6 | 3 | 0 | 13 (1) | 24/13 | 3 | 2/39 (next to 1) |
| 7 | 9 | 2 | 3 (3) | 244/3 | 1 | 1/103 (next to 1) |
| 8 | 11 | 0 | 33 (1) | 64/33 | 7 | 2/131 (next to 1) |
| 9 | 14 | 0 | 9 (1) | 32/9 | 43 | 1/387 (next to 1) |
| 10 | 37 | 0 | 19 (1) | 352/19 | 21 | 1/399 (next to 9) |
| 11 | 51 | 0 | 289 (2) | 192/289 | 7 | 2/1,423 (next to 1) |
| 12 | 130 | 0 | 89 (1) | 152/89 | 39 | 1/971 (next to 2) |
| 13 | 183 | 0 | 23 (1) | 64/23 | 329 | 5/5,067 (next to 2) |
| 14 | 458 | 0 | 11 (1) | 1128/11 | 69 | 1/13,259 (next to 1) |
| 15 | 662 | 0 | 79 (2) | 872/79 | 217 | 4/29,643 (next to 1) |
| 16 | 925 | 0 | 127 (1) | 1216/127 | 393 | 3/62,411 (next to 1) |
| 17 | 2,425 | 0 | 111 (4) | 1888/111 | 477 | 1/52,947 (next to 6) |
| 18 | 3,492 | 0 | 91 (1) | 768/91 | 2,709 | 1/184,019 (next to 27) |
| 19 | 8,935 | 0 | 73 (1) | 1804/73 | 2,281 | 1/133,663 (next to 35) |
| 20 | 13,178 | 0 | 17 (1) | 176/17 | 38,703 | 7/657,951 (next to 26) |
| 21 | 33,133 | 0 | 9 (1) | 2872/9 | 16,003 | 1/1,706,527 (next to 2) |
| 22 | 49,874 | 0 | 251 (3) | 3248/251 | 8,929 | 1/2,241,179 (next to 8) |
| 23 | 73,833 | 0 | 41 (1) | 368/41 | 156,963 | 1/7,997,983 (next to 7) |
| 24 | 189,113 | 0 | 87 (3) | 2416/87 | 113,161 | 1/14,824,091 (next to 19) |
| 25 | 284,780 | 0 | 2767 (1) | 65536/2767 | 12,121 | 7/23,788,807 (next to 9) |
| 26 | 719,002 | 0 | 521 (2) | 1888/521 | 125,059 | 1/18,280,739 (next to 43) |
| 27 | 1,098,762 | 0 | 999 (1) | 7552/999 | 132,397 | 1/124,452,103 (next to 15) |
| 28 | 2,739,671 | 0 | 23 (1) | 12064/23 | 3,671,847 | 2/258,669,831 (next to 1) |
| 29 | 4,241,820 | 0 | 643 (2) | 1904/643 | 759,009 | 5/488,042,787 (next to 3) |
| 30 | 6,470,643 | 0 | 93 (1) | 3904/93 | 8,920,443 | 1/1,024,913,699 (next to 13) |
| 31 | 16,387,713 | 0 | 123 (1) | 20384/123 | 7,534,801 | 2/2,098,655,523 (next to 7) |
| 32 | 25,305,320 | 0 | 293 (1) | 1344/293 | 13,825,347 | 1/4,050,826,671 (next to 2) |
| 33 | 63,363,797 | 0 | 201 (1) | 448/201 | 42,493,067 | 1/8,541,106,467 (next to 1) |
| 34 | 98,916,509 | 0 | 333 (2) | 16064/333 | 33,262,323 | 2/11,076,353,559 (next to 5) |

**What I read off these.**

- **D_red has a hard floor and keeps bouncing off it.** On 3x+1 the floor 5 is touched at L = 3, 5 and 27. Next to it, 11 at L = 6 and 14, 13 at L = 8 and 24, and 17 at L = 7 and 31.
  - On 5x+1 the floor 3 is touched at L = 3 and 7 (three non-integer necklaces at (7, 3) sit beside the two integer ones). Then come 9 at L = 9 and 21, 11 at L = 14, and 17 at L = 20.
  - Neither ring shows the minimum drifting upward. If there were a "divisibility gap" opening with L, this is where it would show, and it does not (MEASURED).
- **The cancellation can be enormous.** The biggest gcd is |D|^{0.87} at L = 31 on 3x+1 (gcd 103,533,127) and |D|^{0.86} on the negative side at L = 34. Typical lengths sit near |D|^{0.7 … 0.8} (MEASURED).
- **How often there is any cancellation at all depends on the smallest available prime.** On 3x+1, 8% to 15% of non-integer necklaces have gcd > 1. On 5x+1 it is 13% to 38%.
  - The reason is mechanical. On 5x+1, 3 divides 2^L − 5^U exactly when L and U have the same parity, which is half of all (L, U). When it does, about a third of those words pick up the factor 3.
  - 3x+1 can never use 3, and its smallest possible prime is 5 (PROVED parity rule, MEASURED shares).
- **The near-misses hit the floor.** On 3x+1's positive side the closest approach to a nonzero integer has numerator exactly 1 at 23 of 32 lengths, and the target integer is 1 at 16 of them. 5x+1 is the same story: 19 of 32 and 15 of 32.
  - The witnesses are *not* near the zero-drift weight. At L = 29 the winner has U = 10, where |D| ≈ 2^L.
  - So the near-misses come from sheer numbers: about 2^L orbit points spread over residues mod roughly 2^L, and the best of them lands one residue away. That is exactly what "no structure, just counting" predicts.

### E1.3 The two meters side by side

| Meter | Behaviour to L = 34 | Tag |
|---|---|---|
| min ‖x_t‖ to any integer | exactly 1/(2^L − m) at every L, the zero ghost | **PROVED** (P0.3) and seen at every L |
| min distance of \|x_t\| to a nonzero integer | at or next to the floor 1/\|D\| of its own word, no gap | **MEASURED** |
| min D_red > 1 | floor 5 (3x+1) or 3 (5x+1), retouched at large L, no drift | **PROVED** floor, **MEASURED** recurrence |

### E1.4 Counting: how many integer necklaces "should" there be? (HEURISTIC, with a lethal control)

The model treats each necklace of weight U as a coin with chance 1/|2^L − m^U| of D_red = 1. The expected count at length L is then Σ_U P(L, U)/|D_U|, where P(L, U) is the exact number of primitive necklaces of length L with U ones. Summed over L = 3 … 34 (`raw/E1_summary.txt`):

| Ring, side | Expected | Found (nontrivial) | Chance of ≤ found, if independent |
|---|---|---|---|
| 3x+1 positive | **3.572** | **0** | **0.028** |
| 3x+1 negative | 2.106 | 2 (−5, −17) | 0.65 |
| 5x+1 positive | 3.595 | 3 (1, 13, 17) | 0.52 |
| 5x+1 negative | 0.746 | 0 | 0.47 |

On its own, the first line looks like a 1-in-36 event. Before believing it, I ran the same yardstick on six more rings, from 7x+1 to 17x+1 (`raw/CTRL_yardstick.txt`). L was capped where N still fits in 128 bits: 30, 30, 28, 27, 25 and 24.

| Ring | Expected (both sides) | Found |
|---|---|---|
| 7x+1 | 2.556 | 1 |
| 9x+1 | 2.054 | 1 |
| 11x+1 | 1.390 | 0 |
| 13x+1 | 1.014 | 0 |
| 15x+1 | 1.519 | 1 |
| 17x+1 | 1.451 | 1 |
| 3x+1 negative + 5x+1 both sides | 6.447 | 5 |
| **All controls pooled** | **16.43** | **9** |

- The coin-flip yardstick over-predicts everywhere, by a factor of about 0.55. The likely reason is the small-L slices, where D is tiny and the residues are anything but random coins.
- Recalibrated by that factor, 3x+1's positive side should have shown about 1.96 hits. Seeing 0 is then about a 14% event. **Suggestive, not significant** (HEURISTIC).
- The lethal control did its job: it took a 2.8% headline down to 14%.

### E1.5 Bonus lengths: L = 35 … 38 on 3x+1 and L = 35 … 37 on 5x+1 (COMPUTER-ASSISTED; `raw/E1_ext*.txt`, `raw/E1_ext_summary.md`)

Same scanner, one length per run, checkpointed per length. These add 13,838,755,409 more necklaces on 3x+1, for a total of 14,882,080,607 necklaces covering all 549,755,813,886 words of length ≤ 38. On 5x+1 they add 6,605,140,076, for a total of 7,648,465,274 covering every word of length ≤ 37.

| ring | L | side | necklaces | integer | min D_red > 1 (count) | witness x₀ | max gcd | closest |x_k| to a nonzero integer |
|---|---|---|---|---|---|---|---|---|
| 5x+1 | 35 | N | 736,496,163 | 0 | 41879 (1) | -809008/41879 | 454,622,283 | 27/728,579,714,757 |
| 5x+1 | 35 | P | 245,210,643 | 0 | 7 (1) | 256/7 | 4,036,603,249 | 5/28,256,222,743 |
| 5x+1 | 36 | N | 1,522,290,920 | 0 | 149 (1) | -2768/149 | 10,172,613,423 | 41/19,004,766,851,389 |
| 5x+1 | 36 | P | 386,576,040 | 0 | 49 (1) | 192/49 | 1,397,455,839 | 1/38,201,898,611 |
| 5x+1 | 37 | N | 3,112,790,595 | 0 | 623 (12) | -193856/623 | 687,645,719 | 1227/95,229,992,687,153 |
| 5x+1 | 37 | P | 601,775,715 | 0 | 97 (1) | 256/97 | 1,416,795,751 | 16/131,335,437,847 |
| 3x+1 | 35 | N | 43,946,634 | 0 | 278644409 (2) | -1784043422/278644409 | 81,977 | 11/59,783,440,459 |
| 3x+1 | 35 | P | 937,760,172 | 0 | 485 (1) | 2224/485 | 70,578,553 | 2/23,899,385,165 |
| 3x+1 | 36 | N | 126,460,286 | 0 | 2015 (1) | -133364/2015 | 106,059,583 | 17/25,423,702,091 |
| 3x+1 | 36 | P | 1,782,406,674 | 0 | 133 (1) | 704/133 | 513,774,859 | 1/68,714,693,767 |
| 3x+1 | 37 | N | 183,632,835 | 0 | 2087 (3) | -172964/2087 | 218,723,449 | 4/144,990,583,009 |
| 3x+1 | 37 | P | 3,530,933,475 | 0 | 127 (2) | 512/127 | 1,079,145,929 | 1/136,276,692,005 |
| 3x+1 | 38 | N | 518,311,116 | 0 | 131 (5) | -217256/131 | 329,160,841 | 23/2,266,987,921,385 |
| 3x+1 | 38 | P | 6,715,304,217 | 0 | 49 (1) | 800/49 | 4,969,323,415 | 3/274,748,766,781 |

- **No new integer cycle at any of these lengths, on either ring or either side.**
- The 3x+1 positive-side minimum D_red keeps bouncing (485, 133, 127, 49) with no upward drift.
- The near-miss numerators stay at 1 to 3 over |D|.
- At L = 38 the biggest cancellation on 3x+1 is gcd = 4,969,323,415.

## E2. Anatomy of the slices where |2^L − 3^U| is small

### E2.1 Residue coverage and why 0 is missed (COMPUTER-ASSISTED; `raw/E2_slices.txt`, `raw/E2_multiplicity.txt`)

For a slice, take every word with U ones (all rotations of all necklaces) and record r = N(w) mod |D|. By P0.1, a rotation multiplies r by a unit, so 0 is hit by all of a necklace's rotations or by none of them.

| Slice | \|D\| | Words | Residues hit | Random draw of the same size | Words on 0 |
|---|---|---|---|---|---|
| 3x+1 (8, 5) | 13 (prime) | 56 | **12 of 13: every nonzero residue** | 12.8 expected | 0 |
| 3x+1 (19, 12) | 7,153 = 23 · 311 (negative side) | 50,388 | **7,152 of 7,153: every nonzero residue** | 7,146.8 expected; a shuffled run gave 7,143 | 0 |
| 3x+1 (27, 17) | 5,077,565 = 5 · 71 · 14,303 | 8,436,285 | 4,163,998 (**82.01%**) | 81.01% (shuffled run: 81.02%) | 0 |
| 3x+1 (46, 29), sampled | 1,738,366,812,781 = 39,409 · 44,110,909 | 5 × 10⁷ sampled | (sample too small for coverage) | n/a | 0 |
| 5x+1 (7, 3) | 3 | 35 | 3 of 3 | 3 | **14 = the 13 and 17 cycles × 7 rotations** |
| 5x+1 (30, 13) | 146,961,301 = 199 · 738,499 (negative side) | 119,759,850 | **56.18%** | 55.73% | 0 |

**Why is 0 missed?** In the three exhaustive 3x+1 slices, the honest answer is that 0 is missed at the rate counting predicts.
- The coin-flip expectation of integer necklaces on those slices is 7/13 = 0.54, 2,652/7,153 = 0.37 and 312,455/5,077,565 = 0.062.
- Missing all three has probability about 0.58 · 0.69 · 0.94 ≈ 0.38.
- There is no residue-level obstruction visible. At (8, 5) and (19, 12), *every other* residue is hit, so 0 is not sitting in some forbidden zone. It is just the one class nobody landed on. That is the slice-level face of E1's "saturation, not gap" (MEASURED).

**Something else is going on, though: the residues are too even.** The multiplicity histogram (how many residues are hit k times) is narrower than random draws:

| (27, 17) | k = 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | ≥ 8 |
|---|---|---|---|---|---|---|---|---|---|
| observed | 913,567 | 1,619,970 | 1,379,599 | 752,056 | 295,228 | 89,465 | 22,153 | 4,618 | 909 |
| random model | 964,013 | 1,601,690 | 1,330,590 | 736,917 | 306,094 | 101,714 | 28,166 | 6,685 | 1,695 |
| shuffled draw | 963,645 | 1,601,092 | 1,331,904 | 736,255 | 306,934 | 101,659 | 27,945 | 6,487 | 1,644 |

- There are 50,446 fewer empty residues than chance. The random spread is about ±900, so this is around 56 standard deviations.
- The shuffled draw, run through the same counting code, lands right on the model, so it is not a harness artefact.
- 5x+1's (30, 13) slice shows the same thing: 663,353 fewer empties than chance.
- What it is *not*:
  - It is not the "rotations never collide inside a necklace" effect. That accounts for about 22 residues at (27, 17), not 50,000.
  - It does not help 0: under-dispersion fills holes *evenly*, and 0 still gets no hit.
- My guess is that neighbouring words (one 01 ↔ 10 swap apart) land on residues that differ by a small fixed menu of shifts. That makes the whole set behave like a low-discrepancy sweep rather than independent throws (HEURISTIC; the mechanism is **OPEN**).

**The gcd distribution follows the primes of D, at close to 1/p per prime.**

| Slice | Prime p of \|D\| | Share of words with p \| N | 1/p |
|---|---|---|---|
| (19, 12) | 23 | 4.41% (117 necklaces) | 4.35% |
| (19, 12) | 311 | 0.302% (8 necklaces) | 0.322% |
| (27, 17) | 5 | 19.63% | 20.00% |
| (27, 17) | 71 | 1.363% | 1.408% |
| (27, 17) | 14,303 | 621 words (23 necklaces) | 590 expected |
| (27, 17) | 71 and 14,303 together | **54 words = 2 necklaces**: these are the two D_red = 5 necklaces of E1 (x₀ = 2872/5) | about 0.31 necklaces expected |
| (46, 29), sample | 39,409 | 1,281 of 5 × 10⁷ | 1,269 expected |
| (46, 29), sample | 44,110,909 | 0 | 1.1 expected |

- The 5-share at (27, 17) is slightly *below* 1/5 (19.63%, about 5 standard deviations low, counting necklaces as the independent unit since p | N is a necklace property when p | D). That is the same "too even" effect showing up modulo 5.
- The (46, 29) residue deciles are flat to ±0.1%.
- The full slice has 38,036,848,410 necklaces against D ≈ 1.74 × 10¹², so the coin-flip expectation of an integer necklace there is 0.022.

### E2.2 The entropy deficit, measured where it can actually be seen (COMPUTER-ASSISTED numbers, HEURISTIC model; `raw/E2_longrange.txt`)

The expected number of integer necklaces on one slice is P(L, U)/|D|. On the zero-drift slice that splits cleanly into three mechanical factors:

  **expected ≈ 2^{(H₂(U/L) − 1) L} × (polynomial factor ~ L^{−3/2}) × 1/δ,   δ = |D|/2^L.**

- The first factor is the entropy deficit.
- The polynomial factor is 1/L for the necklace count times 1/√L from the binomial's width.
- The last factor is how close m^U happens to sit to 2^L.

At L ≤ 34 the last two factors dominate. That is why fitting slopes over the E1 window gives −0.099 per letter (3x+1) and −0.115 per letter (5x+1), the *wrong order*. So I pushed the same exact computation out to L = 400 on the best slice of each length. After stripping L^{−3/2} and δ, the leftover slope is:

| Ring | Fitted slope, L = 40 … 400 | Entropy deficit H₂(log_m 2) − 1 |
|---|---|---|
| 3x+1 | **−0.05001** | −0.05004 |
| 5x+1 | **−0.01388** | −0.01391 |

So your 0.9500 L versus 0.9861 L picture is exactly right as the long-run law. Along the record-close slices it looks like this:

| 3x+1 slice | δ | expected integer necklaces | | 5x+1 slice | δ | expected |
|---|---|---|---|---|---|---|
| (8, 5) | 0.0508 | 0.54 | | (7, 3) | 0.0234 | **1.67, and 2 were found** |
| (19, 12) | 0.0136 | 0.37 | | (65, 28) | 0.0097 | 0.084 |
| (65, 41) | 0.0114 | 0.0145 | | (137, 59) | 0.0043 | 0.031 |
| (84, 53) | 0.0021 | 0.028 | | (339, 146) | 0.0010 | 0.0047 |

5x+1 had its one lucky box at L = 7, where 2^7 − 5^3 = 3 and five necklaces share a denominator of 3. 3x+1's luckiest boxes, (8, 5) and (19, 12), carried about half a coin each and came up empty. Past that, both rings are on a slope downhill, and 3x+1's is 3.6 times steeper. Summed over all L > 34, the remaining coin-flip expectation is finite on both rings (HEURISTIC). That is the "heuristically no more cycles" statement in its own clothes, not a proof.

## Controls (`raw/CTRL.txt`, `raw/CTRL_yardstick.txt`, `raw/CTRL_harness_selftest.txt`)

| Control | Expected | Result |
|---|---|---|
| 5x+1 positive cycles 1, 13, 17 | found at L = 5, 7, 7 | **found** by the scanner (`E1_m5.txt`), map-verified; necklaces 11000, 1110000, 1100100 |
| 3x+1 negative cycles −1, −5, −17 | found at L = 1, 3, 11 | **found**, map-verified; −17 sits at (11, 7) with D = −139 |
| Ghost 19/5 (3x+1) | rational cycle, D_red = 5 | cycle L = 5, word 11100, D = 5, **D_red = 5** (this is one of the two L = 5 floor necklaces; 76/5 is the same necklace) |
| Ghost 251/13 (3x+1) | rational cycle, D_red = 13 | cycle L = 8, word 11101100, D = 13, **D_red = 13** (all seven (8, 5) necklaces have D_red = 13) |
| 19/101 and 31/101 (3x+1) | the pull-backs of 13 and 17 | both cycle at L = 7, U = 3, D = 101, **D_red = 101**; **same necklaces as 5x+1's 13 and 17** |
| 5/23 (3x+1) | the pull-back of 1 | cycle L = 5, U = 2, D = 23, **D_red = 23**; same necklace as 5x+1's {1, 3, 8, 4, 2} |
| C1, the 4/2 ring | the lemma must break | D = 2^L − 4^{L/2} = **0** for every balanced word (no cycle point at all), and D is even otherwise; D_red changes under rotation in **2,922 of 3,000** random words (word 01101: D_red ∈ {1, 2, 4}) |
| Yardstick on 7x+1 … 17x+1 | the coin-flip count should be roughly right if it means anything | over-predicts everywhere (16.43 expected against 9 found, pooled); used to recalibrate E1.4 |
| Zero ghost (P0.3) | min ‖x_t‖ = 1/(2^L − m) exactly | **seen at every L = 3 … 34** on 3x+1 (1/(2^L − 3)) |
| Harness (a): corrupted factor table (311 → 313 at L = 19) | scanner must refuse | **exit 3**, "factor mismatch L=19 U=12" |
| Harness (b): planted fake integer at word 000000000001 | checker must catch it | scanner flagged it, exact x₀ = 2048/4093, map re-run fails, **caught** |
| Harness (c): scanner thread-count independence | identical output | 2, 3 and 4 threads give byte-identical sorted output (after making ties deterministic) |
| `blindspot_harness.py --selftest` | pass | **SELFTEST PASSED** |

## Status ledger

| Result | Tag |
|---|---|
| D_red(σw) = D_red(w) for every odd m ≥ 3 (2N(σw) = m^{w₀}N(w) + w₀D, with D coprime to 2m) | **PROVED** |
| Rotation acts on r = N mod \|D\| as r ↦ m^{w₀} r / 2 (division-free orbit walk) | **PROVED** |
| 2-adic distance from x₀ to ℤ≥1 is 0 for every word | **PROVED** |
| min_t ‖x_t‖ over the positive side equals 1/(2^L − m) exactly (the zero ghost) | **PROVED** |
| D_red > 1 implies D_red ≥ 5 on 3x+1 and ≥ 3 on 5x+1 | **PROVED** |
| On 5x+1, 3 \| 2^L − 5^U ⟺ L ≡ U (mod 2); 3 never divides 2^L − 3^U | **PROVED** |
| Integer cycles to L = 34: only the known ones on both rings, both signs | **COMPUTER-ASSISTED** |
| 348 census reproduced exactly; brute-force cross-check to L = 17 with 0 mismatches | **COMPUTER-ASSISTED** |
| min D_red per L does not grow (floor 5 retouched at L = 27 on 3x+1) | **MEASURED** |
| Closest approach to a nonzero integer sits at or next to the floor 1/\|D\| (23 of 32 lengths exact) | **MEASURED** |
| Largest cancellation gcd ≈ \|D\|^{0.87} (L = 31) | **COMPUTER-ASSISTED** |
| (8, 5) and (19, 12): every nonzero residue hit, only 0 missed | **COMPUTER-ASSISTED** |
| Residues are under-dispersed against random (about 56 standard deviations at (27, 17)) | **MEASURED**; mechanism **OPEN** |
| Coin-flip count: 3x+1 positive side 0 found against 3.57 expected; about 1.96 after the yardstick recalibration (a 14% event) | **HEURISTIC** |
| Long-run decay of the expected count matches the entropy deficit (−0.05001 vs −0.05004; −0.01388 vs −0.01391) | **COMPUTER-ASSISTED** numbers, **HEURISTIC** model |
| No positive 3x+1 cycle beyond {1, 2} at any length | **OPEN** (that is the question) |

## Audit 269 table (Build 379)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | The shift lemma and its division-free orbit walk; the zero-ghost theorem; the D_red floors 5 and 3; the mod-3 parity rule (PROVED). |
| **B** (heights and size) | **The brief's target.** Archimedean integrality distance of x₀ = N/D, measured on every necklace to L = 34. Verdict: no gap. D_red bounces off its floor and the nonzero-integer distance sits at 1/\|D\|. Bucket B gains a clean meter and a clean null (COMPUTER-ASSISTED / MEASURED). |
| **C** (statistics) | Coin-flip counts with a cross-ring yardstick; residue under-dispersion; the entropy-deficit law confirmed out to L = 400 (MEASURED / HEURISTIC). |
| **D** (finite window) | Cycle certificate to L = 34 on both rings, both signs, plus the extension in E1.5 (COMPUTER-ASSISTED). |
| **Closure axis** | 4/2: the lemma dies (D even or 0). 3x+1 versus 5x+1: the same necklaces meet D = 3 on one ring and D = 101 on the other. |
| **Empty cell** | **Still empty.** Integrality distance is saturated, not gapped. Nothing in the reduced-denominator data separates "no cycle" from "unlucky so far". The separation lives in the count, which is a heuristic. |

## Standing benchmarks after 379

| Benchmark | Before | Now |
|---|---|---|
| Cycle census | all words L ≤ 22 (348) | **every necklace L ≤ 34 on both rings, both signs** (plus the extension in E1.5) |
| Smallest reduced denominator on 3x+1, positive side | 5 (19/5) and 13 (251/13) as ghosts | **5 is a proved floor**, retouched at L = 27 (x₀ = 2872/5) |
| Closest positive-side approach to a nonzero integer, 3x+1 | none | **1/8,575,585,685 at L = 33** (x = 1 − 1/D) and 2/17,136,822,463 at L = 34 |
| Biggest cancellation | none | gcd = 103,533,127 at L = 31 (\|D\|^{0.867}) |
| Wall break | No | **No** |

## What I'd weld next

- **Chase the under-dispersion.** N(w) mod D is spread more evenly than random, by tens of standard deviations, on both rings. If that comes from the 01 ↔ 10 swap structure (N = Σ_j m^{U−j} 2^{k_j} over the positions k_j of the ones, so sliding the j-th one from k to k + 1 moves N by exactly m^{U−j} 2^{k}), then the residues are a structured walk on ℤ/D. A walk like that can have provable discrepancy bounds.
  - A discrepancy bound on the slice would be a *real* statement about how often 0 can be hit. That would be the first route I can see from this meter to something PROVED rather than counted.
- **Move the meter onto the count.** The archimedean meters are saturated, so integrality distance is a dead end as a gap. The coin-flip count is where 3x+1 and 5x+1 actually differ. A calibrated version that uses the exact small-prime structure of each D (the 3 | D rule on 5x+1, the forced 5-floor on 3x+1) might close most of the 0.55 yardstick gap, and then 3x+1's empty positive side could be scored honestly.
- **Push the certificate further.** Width is not the limit: the 128-bit carry already reaches L = 49 on 3x+1 and L = 38 on 5x+1. Runtime is the limit, because it doubles per letter.
  - L = 40 is about an hour on four cores.
  - Past that, the right move is a weight-restricted sweep around the zero-drift line, which is where all the expected hits live.
