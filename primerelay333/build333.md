# Build 333: The three-bit weight-2 identity is closed for every exponent: 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ only for 28, 82, 84, 324. On the base-5 side, w ≡ 3 mod 4 dies by hand, and w = 4 and w = 5 are empty out to 10²⁷ but stay open in general

Folder: `primerelay333/`

Scripts (in `scripts/`):
- `census333.py` and `census3bit333.c`: the P0 censuses.
- `expsolve333.py`: an exact solver for A·2ᵏ + C = B·qᵛ.
- `jbound333.py`: the uniform bound on j.
- `abound333.py`: the bound on a in each slice, plus the slice solving.
- `lensB5_333.py`: the 5-adic lens.
- `slicesB5_333.py`: fixed-gap base-5 slices.
- `ctrl333.py`: the controls.

Everything they produce is in `raw/`.

Loaded from disk before starting:
- `milestone320/` (`cascade320.py`, `shortchain320.py`, `build320.md`);
- `twobit318/` (`lens318.py`);
- `mahlerfunc308/raw/E1_b3_w3_5000.txt` (the k ≤ 5,000 three-bit census);
- `xray322/UNIVERSAL_SEAM_SPEC.md`;
- `twobitfold331/` (`fold331.c` for reference);
- `harness294/`.

**Premise notes (P0).**
- The spec's base-5 {0,1} powers instance is **I5**, not I6. I6 is the 3/2 half tube.
- The brief's base-4 control `2ⁱ + 2ʲ + 2ᵏ = 4ᵃ + 4ᵇ` is **empty, not infinite**. The left side has binary weight 3 and the right side has binary weight 2, so they can never be equal. The live commensurable control is the two-bit form 2ⁱ + 2ʲ = 4ᵃ + 4ᵇ, which really is an infinite family.
- Everything else in the brief checks out, including the w ≡ 3 mod 4 trap you flagged: 2⁰ + 2¹ = 3, and 3 is the single base-5 digit "3", which is not in C₅.

---

## The short version

1. **Three-bit weight 2 is closed on all of ℕ⁵ (E2, PROVED + COMPUTER-ASSISTED).**
   The only solutions of 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ (i < j < k, a < b) are:

   | value | as powers of 2 | as powers of 3 |
   |---|---|---|
   | **28** | 4 + 8 + 16 | 1 + 27 |
   | **82** | 2 + 16 + 64 | 1 + 81 |
   | **84** | 4 + 16 + 64 | 3 + 81 |
   | **324** | 4 + 64 + 256 | 81 + 243 |

   The proof has three moves, and each is a finite check.
   1. **Pin i.** i ∈ {1, 2}, with i = 1 exactly when b − a is even (hand proof).
   2. **Bound j uniformly, j ≤ 17.** I use a 2-adic logarithm, together with the primes in which 3 has power-of-2 order: 5, 17, 41, 193, 257, 59393 and 65537. All 98,304 cells (i, a mod 2¹⁶) die.
   3. **Close each of the 32 bottom pairs.** For each pair (i, j), I bound a ≤ 5 with the mirror move: a 3-adic logarithm, together with the primes in which 2 has order dividing 486. Then I solve every (i, j, a) slice exactly.

   Planted solutions survive every engine.
2. **Your answer to "can a be bounded?" is yes, but not by the two-bit trick.** It doesn't come from "27 | … forces 19 | …". It comes from swapping the roles of 2 and 3.
   - Fix the bottom pair. Then the 2-side has one free exponent k, and it is 3-adically pinned to a ghost κ.
   - The 3-side's two exponents (a, b − a) only enter through residues.
   - The pairs (a, b − a) mod the orders of 3 die over a handful of primes.

   The mechanism needs exactly **one free cell dimension** on the side being pinned. That is the boundary (below).
3. **The a = 0 and a = 1 slices have one-page hand reductions.**
   - **a = 0:** two primes of the form 2^(2^s) + 1 (5 and 17) disagree about k − j mod 4. That collapses the slice to the two equations **3ᵇ − 17 = 2ᵏ** and **3ᵇ − 11 = 2ᵏ**. Their only solutions are b = 4 and b = 3, closed with primes {5, 7, 17, 19, 97, 109, 163} and {5, 7, 17}.
   - **a = 1:** the same 5/17 clash leaves only 3ᵇ − 17 = 2ᵏ again, so b = 4.
4. **Base-5 two-bit (E1).**
   - **Hand proofs:**
     - w = 1 gives only 5 = 1 + 4;
     - **every w ≡ 3 (mod 4) is empty**;
     - w ≡ 1, 2, 0 (mod 4) pin i = 0, i = 1, i ≥ 2 respectively;
     - for w = 5, the 5-adic size and the parity count are pinned: a₁ = 1 + v₅(j), j ≡ 2 (mod 4), and exactly 2 even and 3 odd exponents.
   - **The 5-adic lens never dies (PROVED).** Every class has exactly one digit-0 child and one digit-1 child, so each zero-path is a 5-adic ghost exponent. That means the lens can only do windows, and it does them well:
     - **w = 5 (i = 0):** nothing for j < 7.3·10²⁷;
     - **w = 4, i = 2:** nothing for j < 7.3·10²⁷;
     - **w = 4, 3 ≤ i ≤ 300:** only 16400 for j < 4.8·10¹⁶;
     - **w ≡ 2 (mod 4), i = 1:** only 6 and 130 for j < 1.9·10²².
   - **Fixed-gap slices** close for all exponents. I checked 1,001 gap patterns for w = 5 (top gap ≤ 14), 560 for w = 4 with i = 2 (top gap ≤ 16), and every pattern with top gap ≤ 6 for each 3 ≤ i ≤ 300. None hides a solution.
   - **Not closed: w = 4 and w = 5 for all exponents.** These are OPEN, and the reason is structural (below).
5. **The boundary, in one sentence.** The single-ghost move closes a problem when, after the valuation pins, the side being pinned p-adically has **one** free exponent beyond the cell variables. Three-bit weight 2 has exactly that. Base-5 w = 4 and w = 5 have three or four, which means 2⁴⁸ cells or more.

---

## P0. Premise checks and censuses (`raw/P0_census.txt`, `raw/P0_2_sync308.txt`; COMPUTER-ASSISTED)

### P0.1 Two-bit base-5 census, 0 ≤ i < j ≤ 5,000

- **Method.** A numpy filter on the low 26 base-5 digits (residues mod 5²⁶). Every survivor is then confirmed exactly with big integers.
- **Result.** There are exactly 4 values. One-bit check: 2ⁿ ∈ C₅ only for n = 0 when n ≤ 5,000. That matches the spec's I5 line.

| i | j | value | base-5 exponents | w | o (odd exponents) |
|---|---|---|---|---|---|
| 0 | 2 | 5 | {1} | 1 | 1 |
| 1 | 2 | 6 | {0, 1} | 2 | 1 |
| 1 | 7 | 130 | {1, 3} | 2 | 2 |
| 4 | 14 | 16400 | {2, 3, 4, 6} | 4 | 1 |

### P0.2 Three-bit weight-2 census, every 0 ≤ i < j < k ≤ 5,000, with no pin used

- **Method.** `census3bit333.c` tests all 2.08·10¹⁰ triples mod 3³⁹ (40 s on 4 cores). Five survive the filter, and exact confirmation gives:
  - **4 solutions:** (i, j, k, a, b) = (2, 3, 4, 0, 3) = 28, (1, 4, 6, 0, 4) = 82, (2, 4, 6, 1, 4) = 84, (2, 6, 8, 4, 5) = 324;
  - plus one weight-1 curiosity, 1 + 16 + 64 = 81 = 3⁴.
- **Pin check.** Every row has i ∈ {1, 2}, with i = 1 exactly when b − a is even.
- **Sync with Build 308.** Its 39 three-bit C₃ values have ternary weights {1:1, 2:4, 3:3, 4:10, 5:5, 6:9, 7:1, 8:6}. **The four weight-2 rows are exactly these four.**

---

## E2. Three-bit weight 2: the full classification

### E2.1 The pins (PROVED)

1. **i ∈ {1, 2}, and i = 1 exactly when c = b − a is even.**
   - The right side is 3ᵃ(1 + 3ᶜ).
   - If c is even, 3ᶜ ≡ 1 (mod 8), so 1 + 3ᶜ ≡ 2 (mod 8) and v₂ = 1.
   - If c is odd, 3ᶜ ≡ 3 (mod 8), so 1 + 3ᶜ ≡ 4 (mod 8) and v₂ = 2.
   - The left side is 2ⁱ(1 + 2ᵐ + 2ⁿ) with an odd bracket, so its v₂ is i.
2. **a = v₃(1 + 2ᵐ + 2ⁿ)**, where m = j − i and n = k − i.
   - (1 + 3ᶜ)/2ⁱ is prime to 3.
   - Mod 3, 1 + 2ᵐ + 2ⁿ ≡ 1 + (−1)ᵐ + (−1)ⁿ, which is 0 only when m and n are both even. So **a ≥ 1 ⟺ m, n both even.**

### E2.2 The uniform j-bound: j ≤ 17 for every solution (`raw/E2_jbound.txt`; PROVED reduction + COMPUTER-ASSISTED finite check)

**Setup.** Put R = 2ⁱ − 3ᵃ. Then 2ʲ + 2ᵏ = 3ᵇ − R, and since j < k, **j = v₂(3ᵇ − R)**.

**Step 1: when R mod 8 rules out j ≥ 3.** If R mod 8 isn't 1 or 3, then 3ᵇ − R ≢ 0 (mod 8), so j ≤ 2. This happens for i = 1 with a odd.

**Step 2: the ghost exponent.** Otherwise R is a power of 3 in the 2-adic integers: R = 3^β for one 2-adic number β. (The odd 2-adic numbers that are 1 or 3 mod 8 are exactly the powers of 3.)
- Then 3ᵇ − R = 3^β·(3^(b−β) − 1).
- Since v₂(3ˣ − 1) = 2 + v₂(x) for even x, **j = 2 + v₂(b − β)**.
- In words: j is large exactly when b hugs the 2-adic ghost exponent β.

**Step 3: carry that to a prime.**
- If j ≥ 18, then b ≡ β (mod 2¹⁶).
- For each prime p in which 3 has order 2ᵗ with t ≤ 16, the residue 3ᵇ mod p is then known.
- So ρ_p := 3ᵃ + 3^β − 2ⁱ must equal 2ʲ(1 + 2ᵏ⁻ʲ) mod p.

**What depends on what.**
- ρ_p depends on a only through a mod 2¹⁶.
- 2ʲ and 2ᵏ⁻ʲ depend on j and k − j only modulo the orders of 2.
- So the cells are (i, a mod 2¹⁶), and inside each cell I track the joint set of (j, k − j) residues prime by prime, combining them by CRT.

**Primes used** (p, ord_p(3), ord_p(2)): (5, 4, 4), (17, 16, 8), (41, 8, 20), (193, 16, 96), (257, 256, 16), (59393, 2048, 232), (65537, 65536, 32). Every one is verified from scratch with `n_order`.

**Result: all 98,304 live cells die.**
- 61,440 die at 257 and 36,786 at 65537 on the j-test alone.
- 36 more die at 193 or 59393.
- The last 42 cells die on the joint (j, k − j) test, 38 at 17 and 4 at 257.

Those last 42 include the three **rational** ghosts, where β is an ordinary integer:
- a = 0, i = 1: β = 0;
- a = 0, i = 2: β = 1;
- a = 1, i = 2: β = 0.

In those cells ρ_p = 0 for every p, so only the clash between 5 and 17 on k − j can kill them. It does.

**Therefore j ≤ 17 always.**

### E2.3 a-bound and exact slices for the 32 bottom pairs (`raw/E2_abound_and_slices.txt`; COMPUTER-ASSISTED, exact)

Now fix C = 2ⁱ + 2ʲ (i ∈ {1, 2}, j ≤ 17) and swap the roles of 2 and 3.

**Case 3 | C.** Then C + 2ᵏ is prime to 3, so **a = 0**. That covers 16 of the 32 pairs.

**Case 3 ∤ C.** Then −C is a 3-adic unit, so −C = 2^κ for one exponent κ, because 2 generates every unit of the 3-adic integers.
- v₃(C + 2ᵏ) = 1 + v₃(k − κ). So a ≥ 6 forces k ≡ κ (mod 486).
- That fixes 2ᵏ mod p for every p with ord_p(2) | 486. The primes used are 7, 19, 73, 163, 487, 2593, 87211 and 262657.
- So 3ᵃ(1 + 3ᶜ) ≡ C + 2^κ (mod p).
- I combined the pairs (a mod ord_p(3), c mod ord_p(3)) by CRT, and **all 16 of these pairs die**: 6 at 73, 4 at 19, 4 at 487.

So **a ≤ 5 in every slice**. Each (i, j, a) then gives the two-unknown equation 2ᵏ + (C − 3ᵃ) = 3ᵇ, which `expsolve333.py` solves completely. Every one of these 112 slices closed (asserted in the code).

**What `expsolve333.py` does, from scratch:**
1. If k ≥ 12, then 3ᵇ ≡ −C (mod 2¹²). That pins b to classes mod 2¹⁰.
2. If b ≥ 8, then 2ᵏ ≡ −C (mod 3⁸). That pins k to one class mod 4374.
3. Arc consistency over every prime whose orders of 2 and 3 divide the class moduli then kills the both-large case.
4. Small k and small b are checked one value at a time.

**Union of all slices: {28, 82, 84, 324}. That is the theorem.**

### E2.4 The a = 0 and a = 1 hand reductions (PROVED, residual equations COMPUTER-ASSISTED in `raw/E2_a0_a1_residuals.txt`)

**a = 0, i = 1** (b even): 3ᵇ = 1 + 2ʲ + 2ᵏ.
- j = v₂(3ᵇ − 1) = 2 + s, where s = v₂(b).
- Mod 3, j and k are both even.
- If s ≥ 2: 3ᵇ ≡ 1 (mod 5), so 2ᵏ⁻ʲ ≡ −1 (mod 5), so **k − j ≡ 2 (mod 4)**.
- If s ≥ 4: 3ᵇ ≡ 1 (mod 17), so **k − j ≡ 4 (mod 8)**.
- These clash, so s ≤ 3.
  - s = 1 gives 3ᵇ − 9 = 2ᵏ (impossible, since 9 divides the left side).
  - s = 3 gives 3ᵇ − 33 = 2ᵏ (impossible, since 3 divides the left side).
  - **s = 2 gives 3ᵇ − 17 = 2ᵏ**, whose only solution is b = 4, k = 6. That is 82.

**a = 0, i = 2** (b odd): 3ᵇ − 3 = 2ʲ + 2ᵏ.
- j = 2 + v₂(b − 1).
- Mod 3, k − j is odd.
- If 4 | b − 1, then mod 5, k − j ≡ 2 (mod 4), which is even: a clash.
- So j = 3 and **3ᵇ − 11 = 2ᵏ**, whose only solution is b = 3. That is 28.

**a = 1, i = 1** (b odd): 2ʲ + 2ᵏ = 3ᵇ + 1 ≡ 4 (mod 8), so j = 2. Then 2ᵏ = 3ᵇ − 3, which is impossible.

**a = 1, i = 2** (b even): 2ʲ + 2ᵏ = 3ᵇ − 1. This is the same 5/17 clash, so again **3ᵇ − 17 = 2ᵏ** and b = 4. That is 84.

The prime certificates for the two residual equations:
- 3ᵇ − 17 = 2ᵏ: 5, 7, 17, 19, 97, 109, 163 (the class counts fall 32 → 16 → 8 → 4 → 0);
- 3ᵇ − 11 = 2ᵏ: 5, 7, 17.

### E2.5 Where the relays stop: the boundary diagnosis

Here's the shape of what worked, stripped down.
- A move pins one side p-adically to a ghost.
- Cells are the residues of the other free exponents.
- Primes in which the *other* base has prime-power order turn the ghost into fixed residues.

That costs (2ᵀ)^(number of cell dimensions) cells.

| problem | side pinned | cell dimensions | cells at T = 16 | status |
|---|---|---|---|---|
| two-bit {2,3} weight 2 (320) | 3-side | 0–1 | tiny | closed (320) |
| **three-bit weight 2, j-bound** | 3-side (b on a) | 1 (a) | 98,304 | **closed here** |
| three-bit weight 2, a-bound per slice | 2-side (k on κ) | 0 (C fixed) | 1 per slice | **closed here** |
| two-bit {2,3} weight 4 (331) | 3-side | 2 + fold | heavy | closed (331), by fold + lift |
| three-bit weight 3 (2ⁱ+2ʲ+2ᵏ = 3ᵃ+3ᵇ+3ᶜ) | 3-side | 2 | 2³² | not run; within reach of a C engine |
| **base-5 w = 5** (1 + 2ʲ = Σ₅ 5^a_r) | 5-side | 4 (a₁ … a₄) | 2⁶⁴ | **OPEN** |
| **base-5 w = 4** (2ⁱ + 2ʲ = Σ₄ 5^a_r) | 5-side | 3 | 2⁴⁸ | **OPEN** |
| unbounded weight (#406, I5) | — | unbounded | — | the empty cell |

So "where fixed-gap relays stop" has a precise answer. **They stop when two or more gaps on the same side are free at once.** At that point the ghost is a surface rather than a point, and the cell count is a power of the clock. Three-bit weight 2 sits just inside the line.

---

## E1. Base-5 two-bit powers

### E1.1 Hand proofs (PROVED)

**The mod-4 law.** Every power of 5 is 1 (mod 4), so a sum of w distinct powers of 5 is ≡ w (mod 4). On the left, 2ⁱ + 2ʲ (i < j) mod 4 is:
- 3 for (i, j) = (0, 1);
- 1 for i = 0, j ≥ 2;
- 2 for i = 1;
- 0 for i ≥ 2.

So:
- **w ≡ 3 (mod 4): empty.** It would force (i, j) = (0, 1), so the value is 3. But 3 is the single base-5 digit 3, not a {0,1} string, and any three or more distinct powers of 5 sum to at least 1 + 5 + 25 = 31. This holds for every w ≡ 3 mod 4, including w = 3, 7, 11, ….
- w ≡ 1 (mod 4) forces i = 0. w ≡ 2 forces i = 1. w ≡ 0 forces i ≥ 2.

**w = 1 ⟺ 5 = 1 + 4.**
- i = 0, so 2ʲ = 5ᵃ − 1.
- v₂(5ᵃ − 1) = 2 + v₂(a). For odd a, 5ᵃ − 1 = 4·(odd). For even a, (5^(a/2) − 1)(5^(a/2) + 1) with the second factor ≡ 2 (mod 4); then induct.
- So 5ᵃ − 1 ≤ 2^(2 + v₂(a)) ≤ 4a, which forces a = 1.

**w = 2** is {6, 130}, recapped from Build 320. The lens below re-finds exactly these two and nothing else below 1.9·10²².

**w = 5 pins.**
- i = 0.
- a₁ = 0 would make the right side ≡ 1 (mod 5), so 2ʲ ≡ 0 (mod 5), which is impossible. So a₁ ≥ 1, 2ʲ ≡ −1 (mod 5), and **j ≡ 2 (mod 4)**.
- Since 4 ≡ −1 (mod 5), **a₁ = v₅(2ʲ + 1) = 1 + v₅(j)**.
- Mod 8 (j ≥ 6): the sum is 5 + 4o ≡ 1, so the number of odd exponents o is odd.
- Mod 3 (5 ≡ −1): e − o ≡ 1 + 2ʲ ≡ 2 with e + o = 5. So **(e, o) = (2, 3)**: exactly two even and three odd exponents.

**w = 4 pins.**
- i ≥ 2, and mod 8 the sum is 4 + 4o. So **o even ⟹ i = 2** and **o odd ⟹ i ≥ 3** (the brief's statement, confirmed).
- Mod 3 refines it:
  - i = 2 with m = j − 2 odd forces o = 2;
  - i = 2 with m even forces o = 4;
  - i ≥ 3 forces m even, with o = 1 when i is even and o = 3 when i is odd.
  - 16400 has i = 4, m = 10 and o = 1, as it should.
- a₁ = v₅(1 + 2ᵐ) is 0 unless m ≡ 2 (mod 4), and then it is 1 + v₅(m).

### E1.2 The 5-adic lens (`lensB5_333.py`, `raw/E1_lens_*.txt`)

**How it works.** The low k base-5 digits of V(m) = 2ⁱ(1 + 2ᵐ) depend on m mod 4·5^(k−1), because 2 generates the units mod 5ᵏ. The lens keeps every class whose low digits are in {0, 1} with at most W ones.

**The lemma (PROVED, and asserted at every one of the millions of nodes).** The five lifts of a class give the five different values of the next digit.
- 2^(4·5^(k−1)) = 1 + 5ᵏ·u with u a unit, so lifting by t adds t·u·2ⁱ·2^(m₀)·5ᵏ (mod 5^(k+1)), a different amount for each t.
- So **every class has exactly one digit-0 child and one digit-1 child, and the lens never dies.** Its width is exactly the binomial count Σ_{w ≤ W} C(k, w). For W = 5 at depth 40 that's 667,928 classes, as observed.
- Each infinite zero-path is a 5-adic ghost exponent: a 5-adic j with 1 + 2ʲ equal to a finite {0,1} sum.

That is the I5 wall in its rawest form. **No congruence on 5-adic digits alone can ever close w = 4 or w = 5.**

**Exhaustion.** At depth K, every m < 4·5^(K−1) is the least member of its class. So I continue each surviving class's own digits exactly until it either dies or reaches its top digit. Dying candidates never ran more than 10 extra digits.

| run | window | solutions found |
|---|---|---|
| w = 5 (i = 0, W = 5, K = 40) | all j < 4·5³⁹ = 7.3·10²⁷ | only j = 2 (the value 5, weight 1) |
| w = 4, i = 2 (W = 4, K = 40) | all j < 7.3·10²⁷ | **none** |
| w = 4, each 3 ≤ i ≤ 300 (W = 4, K = 24) | all m < 4·5²³ = 4.8·10¹⁶ | only i = 4, m = 10 (16400) |
| i = 1 (W = 6: w = 2 and w = 6) | all m < 4·5³¹ = 1.9·10²² | only 6 and 130 |

### E1.3 Fixed-gap slices for all exponents (`slicesB5_333.py`, `raw/E1_slices_*.txt`; COMPUTER-ASSISTED)

**How it works.** Fix the gaps of the base-5 exponents above a₁. Then the equation becomes 2ʲ + 2ⁱ = 5^(a₁)·G with G fixed, which has two unknowns, and `expsolve333.py` closes it for all (j, a₁). Here 2 and 5 swap roles: the 2-adic pin uses ord(5 mod 2ᴷ) = 2^(K−2), the 5-adic pin uses ord(2 mod 5ⱽ) = 4·5^(V−1), and the primes are those whose orders of 2 and 5 divide the class moduli.

- **w = 5:** all **1,001** gap vectors with top gap ≤ 14 are closed. **No solutions.**
- **w = 4, i = 2:** all **560** gap vectors with top gap ≤ 16 are closed. **No solutions.**
- **w = 4, 3 ≤ i ≤ 300:** every gap vector with top gap ≤ 6 (20 per i, 5,960 slices) is closed. **No solutions except 16400** (it shows up twice, once with the two bits swapped). See `raw/E1_slices_w4_i3_300.txt`.

### E1.4 What stays open

w = 4 and w = 5 for **all** exponents, with **unbounded** gaps. The lens can't close them (the lemma). Fixed gaps close only one slice at a time. And the cell method needs 2⁴⁸ cells for w = 4 or 2⁶⁴ for w = 5 (E2.5). The two-bit base-3 weight-4 problem was closed in Build 331 by a fold plus 2-adic lifting. Porting that fold to base 5 is the natural next lever, but it's a multi-hour C engine, not a reasoning step.

---

## Controls (`raw/CTRL.txt`; every one passes)

| control | result |
|---|---|
| **Planted large solutions in `expsolve333`**: 2ᵏ + C = 3ᵛ at (50, 40); 2ᵏ + C = 7·5ᵛ at (60, 30); 7·2ᵏ + C = 11·3ᵛ at (70, 33) | the sieve **refuses to close** in all three (1 class left on each side): no false theorem |
| **Planted three-bit identities with j ≥ 18** (via an offset E): (1, 25, 40, 6, 30), (2, 19, 33, 9, 21), (1, 40, 41, 0, 26) | the planted cell **survives** in `jbound333`, with the planted (j, k − j) in its state |
| **Planted large a in `abound333`**: C = 3⁸ + 3²⁰ − 2³⁰, 3¹¹ + 3¹³ − 2⁵⁰, 3⁶ + 3⁴⁰ − 2⁶⁴ | no prime kills any of them |
| **Planted base-5 value** 1 + 2⁷⁷⁷ − E = 5³ + 5⁴⁰ + 5¹⁰⁰ + 5²⁰⁰ + 5³⁰⁰ | the lens **finds m = 777** |
| **Recovery of all true small solutions** | P0 censuses: {5, 6, 130, 16400} and {28, 82, 84, 324}, every one re-found by the engines |
| **Base 4, two-bit**: 2ⁱ + 2ʲ ∈ C₄ with weight 2 | 4,950 pairs below 200, all with i, j even: the infinite family 4ᵃ + 4ᵇ |
| **Base 4, three-bit** | empty (binary weight 3 vs 2), a premise slip in the brief |
| **Where base 4 dies** | every engine needs the other base to be a **unit** at each prime used. 4 isn't a 2-adic unit, so 4ᵛ ≡ C (mod 2^K0) pins nothing, and the 2-adic log behind the j-bound doesn't exist. `expsolve333` refuses q = 4 (assertion). This is the lethal control from the spec doing its job: the closure above really uses gcd(2, 3) = 1. |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** (`raw/SELFTEST.txt`) |

---

## Audit 269 table

| Result | Tag | Bucket | Moves the wall? |
|---|---|---|---|
| **2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ ⟺ {28, 82, 84, 324}, all of ℕ⁵** | PROVED (pins, reductions) + COMPUTER-ASSISTED (finite cell checks, 112 exact slices) | A / D | No: fixed weight |
| i ∈ {1, 2}, a = v₃(bracket), j ≤ 17, a ≤ 5 | PROVED + COMPUTER-ASSISTED | A | No |
| a = 0 and a = 1 hand reductions to 3ᵇ − 17 and 3ᵇ − 11 | PROVED + COMPUTER-ASSISTED | A | No |
| Base-5: w ≡ 3 mod 4 empty; w = 1 only 5; w = 5 and w = 4 pins | PROVED | A | No |
| 5-adic lens never dies (one child per digit) | PROVED | A (meta no-go on digit lenses) | No: it explains why I5 needs size |
| w = 5 and w = 4 (i = 2) empty for j < 7.3·10²⁷; w = 4, i ≤ 300 only 16400 below 4.8·10¹⁶; i = 1 only 6, 130 below 1.9·10²² | COMPUTER-ASSISTED | D | No |
| Fixed-gap base-5 slices (1,001 + 560 + 5,960) closed for all exponents | COMPUTER-ASSISTED | D | No |
| The cell-dimension boundary | HEURISTIC (the cost law) + MEASURED | A | No |
| w = 4 and w = 5 for all exponents | OPEN | — | — |
| **Empty cell** | — | — | **Still empty** |

## Multi-bit and base-5 benchmarks (updated)

| statement | status |
|---|---|
| 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ ⟺ {10, 12, 36} | closed (320) |
| 2ⁱ + 2ʲ = 5ᵃ + 5ᵇ ⟺ {6, 130} | closed (320) |
| two-bit ternary weight 4 ⟺ {40, 768, 1056, 2304} | closed (331) |
| **2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ ⟺ {28, 82, 84, 324}** | **closed (333)** |
| two-bit base-5: w ≡ 3 mod 4 empty; w = 1 only 5 | **closed (333)** |
| two-bit base-5 w = 5 | empty for j < 7.3·10²⁷; fixed gaps ≤ 14 closed (333); OPEN |
| two-bit base-5 w = 4 | only 16400 in every window and slice tried (333); OPEN |
| two-bit ternary weight 6 | empty for i ≤ 300 (331); OPEN |

## Where this leaves your prime-relay program

You asked whether fixed-gap relays extend. They extend further than the brief hoped: a whole new identity, three bits against two trits, falls for every exponent. But it doesn't fall the way two-bit fell. It falls by a pair of mirror moves:
- pin the 2-side's middle exponent with a 2-adic logarithm, and read it through the primes where 3 has power-of-2 order;
- then pin the 3-side's bottom exponent with a 3-adic logarithm, and read it through the primes where 2 has order dividing 2·3⁵.

Each move works because, at that moment, only **one** exponent is free on the side being pinned. Count free exponents per side after the pins, and you know in advance whether a finite cell census can close the problem. Three-bit weight 3 should be next in line, with 2³² cells. Base-5 weights 4 and 5 are past the line.
