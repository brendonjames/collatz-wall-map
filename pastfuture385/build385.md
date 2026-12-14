# Build 385: the relay's past mirror, past | future words, and the top-coefficient law

Folder: `pastfuture385/` (`scripts/`, `raw/`, this file). Synced from `dual32_353/` (lib, main script, degree structure), `halftube334/` (cell rules, champions) and `harness294/`. Everything is exact integer, rational or finite-field arithmetic. No imported bounds.

---

## The short version

1. **The relay's past mirror closes exactly where you guessed: {−5, −9} (PROVED, 0 exceptions on [−10⁶, 10⁶]).** Your digit table e(0) = 9, e(r) = r is the right one. It makes y ↦ (8y − e)/9 an exact prefix bijection ℤ/9ᵏ ↔ {1..9}ᵏ (digit 9 plays the role of 0), and it is the literal inverse of the forward relay. The B₅ twin (4y − e)/5 closes on **{−1, −3}**. In both mirrors the only integers with an infinite allowed past are the two fixed points y = −e, and nothing else feeds into them.

2. **Word reversal holds on all 8,190 relay words and all 8,190 B₅ words (PROVED + checked, 0 failures).** The same rational r_W runs W forward in ℤ₂ and rev W backward in ℤ₃ (or ℤ₅), and returns to itself exactly after each period. Every r_W is negative. The only integers among them are the constant words.

3. **Your record law is true, and the census found a cute bonus: the decade-17 champion is the child of the decade-16 champion.**
   - τ₀ = 0 (x₀ ≡ 0 mod 3): the parent x₋₁ = 2x₀/3 lives **exactly** one step longer, T(x₋₁) = T(x₀) + 1 (PROVED; 333,333 of 333,333).
   - τ₀ = 1 (x₀ ≡ 2 mod 3): the parent lives one step longer **iff** Φ₀(T − 1) < 3/4, where Φ₀ is x₀'s own tail sum at 0. Otherwise it lives less (PROVED; criterion agrees on 333,333 of 333,333).
   - So a record must have P = 0, or τ₀ = 1 with Φ₀ ≥ 3/4. All 8 records to 10⁶ obey this, and so do all 16 true decade champions. **No champion has τ₀ = 0.**
   - 14,775,104,182,023,056 (the 136 of decade 17) is exactly ⌈3/2 · 9,850,069,454,682,037⌉. It's the τ₀ = 1, Φ₀ < 3/4 case: its parent is the 137 champion. That's why 334 saw the record "fall back" by exactly one.

4. **The 𝔽₃ top-monomial law is now PROVED for every k ≥ 2: c_k = (−1)ᵏ, and c_k^even = (−1)^(k−1).** The proof is a page of carry bookkeeping. The unsigned trit sum is frozen at 1 mod 3 from k = 2 on, because (4^(3^(k−1)) − 1)/3ᵏ ≡ 7 mod 9 for every k ≥ 2. All the sign flipping comes from Σ_{x∈𝔽₃} x² = −1, once per odometer variable. So deg g_k = 2k − 1 and deg g_k|even = 2(k − 1), all the way to infinity.
   - One premise slip: at k = 1, c₁ = 0, not ±1. That's because g₁ ≡ 0: d₁ is pure u·a₀, with no a-free part.
   - **𝔽₅ twin (PROVED):** c_k^(5) = 2·(−1)^(k−1), and the even-slice coefficient is 4·(−1)^(k−1) = (−1)ᵏ, for every k ≥ 2. The same freeze happens mod 25.

---

## P0. The contracting mirrors (`raw/P0_E11.txt`, `scripts/mirror385.py`)

### P0.1 The machine (PROVED)

Forward relay: y′ = (9y + e)/8, with e = 5 when y ≡ 3 mod 8 and e = 9 when y ≡ 7 mod 8. Run it backward: y = (8y′ − e)/9. For that to be a 3-adic integer we need 8y′ ≡ e mod 9. Since 8 ≡ −1, that reads **e ≡ −y′ mod 9**. So the past digit is forced by the residue τ = (−y′) mod 9, and your table e(0) = 9, e(r) = r just picks the representative in {1..9}. With that choice:

- e = 5 ↔ τ = 5, and e = 9 ↔ τ = 0. Those are the two relay digits. The other seven residues are pasts the relay never produces.
- **Prefix bijection.** Shifting y by 9ᵗd shifts the t-th iterate by 8ᵗd, which moves the t-th digit by a unit multiple of d. So y mod 9ᵏ ↔ first k digits is triangular and bijective. Checked: exhaustive for k ≤ 5 (59,049 words), words depend only on y mod 9ᵏ, decode(encode) round-trips mod 9³⁰, and the transported ring axioms (both associativities, distributivity, both commutativities) pass on 2,000 random triples at depth 30. 0 failures.
- **B₅ twin:** y = (4y′ − e)/5, e ≡ −y′ mod 5, e(0) = 5, allowed digits {1, 3}. Same checks, k ≤ 7, 0 failures.

### P0.2 Integer closure: {−5, −9} and {−1, −3} (PROVED)

**The box.** |(8y − e)/9| ≤ (8|y| + 9)/9, which is strictly smaller than |y| once |y| > 9. So every integer orbit drops into [−9, 9] and stays there.

**What lives in the box.** Each y = −e is a fixed point with digit e: (8(−e) − e)/9 = −e. So the full nine-digit mirror has nine fixed points, −1 … −9. The exhaustive run confirms that every integer in [−10⁶, 10⁶] ends on one of them after 200 steps, with no other cycles. Positive y slide down to 0, and then 0 → −1 (digit 9 then 1).

**Which survive on {5, 9}.** Only the fixed points −5 (digit 5) and −9 (digit 9) carry allowed digits. Every other box point uses a forbidden digit within two steps:

| y | past | fate |
|---|---|---|
| 9 | digit 9 → 7, then digit 2 | dies |
| 4 | digit 5 → 3, then digit 6 | dies |
| 0 | digit 9 → −1, then digit 1 | dies |
| −5 | digit 5, fixed | **lives** |
| −9 | digit 9, fixed | **lives** |
| anything else in [−15, 10] | forbidden first digit | dies |

**Nothing feeds the survivors.** An allowed-digit integer preimage of −5 is a forward relay image (9(−5) + e)/8. With e = 5 that's −5 itself; with e = 9 it's −36/8, not an integer. The same holds for −9: e = 9 gives −9, and e = 5 gives −76/8. So an integer with an infinite {5, 9} past has to *be* −5 or −9. **{y ∈ ℤ : infinite relay past} = {−5, −9}.** The exhaustive [−10⁶, 10⁶] sweep returns exactly [−9, −5]. ∎

B₅: the box is |y| ≤ 5. The fixed points are −1 … −5. The allowed ones are −1 (digit 1) and −3 (digit 3), and their other preimages (5(−1) + 3)/4 and (5(−3) + 1)/4 aren't integers. **{−1, −3}**, which matches the exhaustive sweep. ∎

A premise footnote: the brief says orbits enter "[−9, 1]". The box argument gives [−9, 9]. But positive orbits only fall (to 0 and then −1), so in the end every orbit sits on [−9, −1], and your picture is right.

**Mechanism in one line:** a contracting mirror with digit set D has integer survivors = {−e : e ∈ D} ∪ (their D-preimages that happen to be integers). The C3 control below tests that prediction on three other digit sets.

---

## E1.1 Word reversal (`raw/P0_E11.txt`) (PROVED + COMPUTER-ASSISTED)

**Why it's true.** Running the forward relay through W = e₀…e_{L−1} gives

  y_L = (9ᴸ y₀ + C_W)/8ᴸ,  C_W = Σ_j 9^(L−1−j) 8ʲ e_j.

The fixed point is r_W = −C_W/(9ᴸ − 8ᴸ). The denominator is odd, and it is ≡ −8ᴸ mod 3, a unit. So r_W lives in ℤ₂ ∩ ℤ₃. In ℤ₂ the forward digits are forced by the residue mod 8, so r_W reads W, W, W, … In ℤ₃ the past digits are forced by the residue mod 9. Undoing the last step first, the past reads e_{L−1}, e_{L−2}, …, which is rev W repeated. ∎

**Check.** Every W ∈ {5, 9}ᴸ, L = 1..12 (8,190 words): exact Fraction iteration two full periods in each direction, demanding the right digit at every step and an exact return to r_W. **0 failures forward, 0 backward, 0 integrality failures.** B₅ (e ∈ {1, 3}, denominator 5ᴸ − 4ᴸ): 8,190 words, the same three zeros.

Side facts: all 16,380 r_W are **negative**, which is the sign law again. The only integer r_W come from the 24 constant words, and they are −5, −9 (relay) and −1, −3 (B₅). This is the periodic-point face of P0.2.

---

## E1.2 Past | future (`raw/E12.txt`, `scripts/pastfuture385.py`, `scripts/pbound385.py`)

Conventions: F(x₀) = T_cell(x₀) is the half-open cell depth with exactly the 334 engine's rules. The past is x ↦ (2x − τ)/3 with τ = 2x mod 3. τ = 2 (x ≡ 1 mod 3) means no integer parent. The engine was cross-checked against the 383 tree sieve on [1, 10⁶], T ≥ 38: the same 30 cells and the same depths (C5).

### The past side (PROVED)

- **P(x₀) ≤ log_{3/2} x₀.** This is a hair sharper than the brief's +1. Each {0,1} past step multiplies by at most 2/3, and the head is still ≥ 1. Checked: 0 violations to 10⁶. The maximum P is 32.
- **Exact density.** The past digits are the 3-adic mirror's digits, so the prefix bijection makes the first j of them uniform over the 3ʲ residue classes. P ≥ j is exactly 2ʲ of those classes, which gives density (2/3)ʲ. The counts to 10⁶ are 666,666, 444,444, 296,296, …, on the nose.

### Gluing one past step onto the future (PROVED)

Take x₀ with an integer parent x₋₁.

**τ₀ = 0.** x₋₁ = 2x₀/3 is even, so its first step is ×3/2 with no shift. Its cell [0, 1/2) maps onto [0, 3/4), and the cut to [0, 1/2) keeps the whole of x₀'s cell. So T(x₋₁) = T(x₀) + 1 **exactly**. Check: 333,333 of 333,333.

**τ₀ = 1.** x₋₁ is odd, and its cell maps to (3/2)δ − 1/2. That covers only **[0, 1/4)** of x₀'s cell. The parent therefore lives T(x₀) + 1 steps iff x₀'s last-alive interval reaches below 1/4. The lower edge of that interval after m steps is Φ₀(m)/3, where Φ₀(m) = Σ_{s<m} ε_s (2/3)ˢ. So:

  **T(x₋₁) = T(x₀) + 1 ⇔ Φ₀(T(x₀) − 1) < 3/4**, and otherwise T(x₋₁) ≤ T(x₀).

This is your 1 + (2/3)Φ ≥ 3/2 fresh-birth condition, rewritten in the cell's own coordinate. Check: the criterion agrees with the directly computed T(x₋₁) on 333,333 of 333,333. The deficit T(x₀) + 1 − T(x₋₁) has a long tail (up to 46). The parent usually sees only the short-lived quarter of the cell.

**Record law (PROVED corollary).** If x₀ is a record, then no smaller integer lives as long. Its parent is smaller, so either there is no parent (P = 0), or τ₀ = 1 and Φ₀(T − 1) ≥ 3/4. A τ₀ = 0 integer can **never** be a record.

### The census

| x₀ ≤ 10⁶ | count |
|---|---|
| P = 0 | 333,334 |
| P ≥ 1, τ₀ = 0 | 333,333 |
| P ≥ 1, τ₀ = 1 | 333,333 |
| whole stitched word lives (T(head) − T(x₀) = P) | 309,820 of 666,666 (46.5%) |

The head gain T(head) − T(x₀) has a two-humped shape for every P. There's a spike at exactly +P (the whole past glues on) and a broad hump around 0 (the first τ = 1 with a high Φ cuts it). This is the "fresh birth" picture seen from the past side. Half of all P ≥ 1 integers are just shifted copies of their head's cell.

**Records to 10⁶** (8 of them): 1, 4, 8101 have P = 0. 53, 149, 314633, 640973 and 690773 have τ₀ = 1 with Φ₀ ≥ 3/4, and their parent dies at T = 2. **0 violations.**

**Champions (321/334 decade list)**

| x₀ | T | P | τ₀ | parent T | verdict |
|---|---|---|---|---|---|
| 4, 8101, 396683704, 27255143437, 8255931584461, 62715017180782, 119619616250377, 9850069454682037 | 12 … 137 | 0 | — | — | no parent |
| 53, 149, 690773, 13272845, 60983717, 704731028141 | 25 … 99 | 1–9 | 1 | 2 | Φ₀ ≥ 3/4 |
| 9547742 | 58 | 1 | 1 | 6 | Φ₀ ≥ 3/4 |
| 5328275054 | 77 | 4 | 1 | 7 | Φ₀ ≥ 3/4 |
| **14775104182023056** | 136 | 1 | 1 | **137** | Φ₀ < 3/4: its parent is the decade-16 champion |

8 champions have P = 0, 8 have τ₀ = 1 with Φ₀ ≥ 3/4, and **none has τ₀ = 0**. The 17th entry isn't a global record (decade 16 already holds 137). Now we know exactly why: it is one ⌈3k/2⌉ step downstream of 9,850,069,454,682,037. 334's "lucky straggler falls back by one" was a single orbit seen twice.

---

## E2. The top-coefficient law (`raw/E2.txt`, `scripts/topcoef385.py`)

### Extraction (PROVED)

Write n = r₀ + 2Σ_{j<k} a_j 3ʲ, and let d_k be trit k of 2ⁿ. Over 𝔽₃ a function on {0,1} × 𝔽₃^(k−1) has a unique polynomial of degree ≤ 1 in r₀ and ≤ 2 in each a_j. Two facts give the coefficients we need:

- The r₀ coefficient is f(1) − f(0).
- The a² coefficient is −Σ_a f(a), because Σ_{x∈𝔽₃} 1 = Σ x = 0 and Σ x² = −1.

As (r₀, a₀..a_{k−2}) runs over the box with a_{k−1} = 0, n runs over 0 … 2·3^(k−1) − 1 exactly once, and r₀ = n mod 2. So:

  c_k = (−1)ᵏ S_k,  S_k = Σ_{n<2N} (−1)ⁿ d_k(2ⁿ);  c_k^even = (−1)^(k−1) E_k,  E_k = Σ_{n even <2N} d_k(2ⁿ);  N = 3^(k−1).

### Evaluating the sums (PROVED)

**Step 1, the freeze.** Write 4ᴺ = 1 + 3ᵏw_k. Then w₁ = 1. Cubing gives

  w_{k+1} = w_k + 3ᵏw_k² + 3^(2k−1)w_k³.

So w₂ = 7, and for k ≥ 2 the extra terms are multiples of 9. Hence **w_k ≡ 7 mod 9 for every k ≥ 2.** Every bit of the sign law comes from this one frozen number.

**Step 2, units.** 2 has order 2N mod 3ᵏ: 4ᴺ ≡ 1, 4^(N/3) = 1 + 3^(k−1)w_{k−1} ≢ 1, and 2 itself is −1 mod 3. So u_n = 2ⁿ mod 3ᵏ runs over every unit in (0, 3ᵏ) exactly once, with (−1)ⁿ = +1 for u ≡ 1 mod 3 and −1 for u ≡ 2 mod 3. That's your observation, and it is exactly right.

**Step 3, read the top trit off a geometric sum.** 2ⁿ mod 3^(k+1) = u_n + 3ᵏd_n. Weight by (−1)ⁿ and sum:

- Left side: Σ(−2)ⁿ = (1 − 4ᴺ)/3 = −3^(k−1)w_k, exactly.
- Unit part: Σ(±1)·u = (sum of the u ≡ 1 units) − (sum of the u ≡ 2 units) = −N = −3^(k−1), exactly.

So 3ᵏS_k ≡ 3^(k−1)(1 − w_k) mod 3^(k+1), which gives **S_k ≡ (1 − w_k)/3 ≡ (1 − 7)/3 = −2 ≡ 1 mod 3** for k ≥ 2.

Even branch: Σ_{n even} 2ⁿ = (4ᴺ − 1)/3 = 3^(k−1)w_k. The u ≡ 1 units sum to N(3(N − 1)/2 + 1). For k ≥ 2, (N − 1)/2 ≡ 1 mod 3. So 3E_k ≡ w_k − 1 − 3 ≡ 3 mod 9, which gives **E_k ≡ 1**.

**Result.** c_k = (−1)ᵏ and c_k^even = (−1)^(k−1) for all k ≥ 2. So g_k has full degree 2k − 1 and its even slice has full degree 2(k − 1), for every k. ∎

At k = 1, w₁ = 1, so S₁ = E₁ = 0 and **c₁ = 0** (the premise slip in point 4 of the short version).

**Checks (COMPUTER-ASSISTED):**
- The direct sums for k = 1..13 (1,062,882 points at k = 13; 0.25 s total) match the closed form at every k.
- The closed form runs out to k = 400 with S = E = 1 and w ≡ 7 mod 9, 0 exceptions.
- Full tensor interpolation over {0,1} × 𝔽₃ᵏ for k ≤ 7 agrees on every point:
  - d_k is linear in a_{k−1};
  - g_k has the single top monomial r₀a₀²…a_{k−2}², with exactly the predicted coefficient;
  - the even slice has the single top monomial a₀²…a_{k−2}², again with the predicted coefficient.

### The 𝔽₅ twin (PROVED + checked)

n = r₀ + 4Σa_j5ʲ with r₀ ∈ {0,1,2,3}. The r₀³ coefficient on four points uses the weights 1/Π(c − c′), which are (4, 3, 2, 1) mod 5. The a⁴ coefficient is −Σ_a, since Σ_{x∈𝔽₅} x⁴ = −1.

The same geometric-sum trick works with 16ᴺ = 1 + 5ᵏv_k. Expanding the fifth power shows v_k is frozen mod 25 for k ≥ 2. Also 5(N − 1)/2 mod 25 is fixed once N ≡ 0 mod 5. So the unsigned weighted sums are frozen at (2, 4), and:

  **c_k^(5) = 2·(−1)^(k−1), even slice 4·(−1)^(k−1) = (−1)ᵏ, for every k ≥ 2.**

Checks:
- Direct sums match the closed form for k = 1..8.
- The closed form is constant to k = 300.
- Tensor interpolation for k ≤ 4 shows a single top monomial r₀³a₀⁴…a_{k−2}⁴ with coefficients 3, 2, 3 (k = 2, 3, 4). That matches the formula, and the degree is the maximum, 3 + 4(k − 1).
- k = 1: the top coefficient is 1 and the even slice is 0.

**The picture.** In both primes the "carry digit" sum is a constant from the second level on. The alternating sign is pure bookkeeping, one −1 per odometer variable. The odometer digit is as nonlinear as the box allows, at every depth, for the same reason in every prime: the top trit of a geometric series freezes.

---

## Controls (`raw/CTRL.txt`, `scripts/ctrl385.py`)

| Control | Expected | Got |
|---|---|---|
| C1 2/4 on ℤ₄ | collapse, digits {0, 2} only | 8/64, 32/1024, 64/4096 words; digits {0, 2} |
| C1 8/16 on ℤ₁₆ | collapse | 4/256, 8/4096, 16/65536 words; digits {0, 8} |
| C2 3/4 with {0, 3} | positive survivor 1 → 0 | survivors {−4, −3, 0, 1}; 1 → 0 with digit 3 |
| C3 mirror (8y − e)/9 with other digit sets | {−e} ∪ integer D-preimages | D = {1, 2}: {−2, −1}; D = {9}: {−9}; D = {1, 9}: {−10, −9, −1, 0} (0 → −1, −10 → −9) |
| B₅ mirror | {−1, −3} | {−1, −3} (P0) |
| C4 5-adic odometer 4, 20, 100, 500, … | exact triangular bijection | k ≤ 6: all units hit once, 5 lifts carry 5 distinct digits |
| C5 cell engine vs 383 sieve | identical | same 30 cells with T ≥ 38 on [1, 10⁶], 0 depth mismatches |
| C6 harness selftest | pass | SELFTEST PASSED |

The positive survivors in C2 and C3 (1 and 0) are the honest reminder that contraction makes the question decidable, not automatically empty. The relay's {5, 9} just happens to admit no positive one.

---

## Status ledger

| Claim | Tag |
|---|---|
| (8y − e)/9 with e(0) = 9 is a prefix bijection ℤ/9ᵏ ↔ {1..9}ᵏ, ring transported | PROVED (checked k ≤ 5, axioms at depth 30) |
| Integers with infinite {5, 9} past = {−5, −9}; B₅ {1, 3} = {−1, −3} | PROVED (exhaustive ±10⁶) |
| Full mirror: all integer orbits end on the fixed points −1 … −9 | PROVED (box) + COMPUTER-ASSISTED (±10⁶) |
| r_W reads W^∞ forward in ℤ₂, (rev W)^∞ backward in ℤ₃ / ℤ₅ | PROVED; 16,380 words, 0 failures |
| All periodic relay points r_W < 0; integer ones only constant words | PROVED (r_W = −C_W/positive) + checked |
| P(x₀) ≤ log_{3/2}x₀; P ≥ j has density exactly (2/3)ʲ | PROVED |
| τ₀ = 0 ⇒ T(x₋₁) = T(x₀) + 1 | PROVED; 333,333/333,333 |
| τ₀ = 1: T(x₋₁) = T(x₀) + 1 ⇔ Φ₀(T − 1) < 3/4, else ≤ T(x₀) | PROVED; 333,333/333,333 |
| Record ⇒ P = 0 or (τ₀ = 1 and Φ₀ ≥ 3/4); τ₀ = 0 never a record | PROVED; 8/8 records, 16/16 champions |
| Decade-17 champion = ⌈3/2 · decade-16 champion⌉ | COMPUTER-ASSISTED (exact) |
| Two-humped head-gain law, 46.5% of glued pasts live whole | MEASURED |
| c_k = (−1)ᵏ, c_k^even = (−1)^(k−1) over 𝔽₃, all k ≥ 2; c₁ = 0 | PROVED (+ direct k ≤ 13, closed form k ≤ 400, interpolation k ≤ 7) |
| 𝔽₅: c_k = 2(−1)^(k−1), even slice (−1)ᵏ, all k ≥ 2 | PROVED (+ direct k ≤ 8, interpolation k ≤ 4) |
| deg g_k = 2k − 1, even 2(k − 1) (𝔽₃); 3 + 4(k − 1) (𝔽₅), all k | PROVED |

## Audit 269 table (Build 385)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | relay and B₅ past mirrors (bijection, closure {−5, −9}, {−1, −3}); word reversal; one-step past/future gluing law; record law; top-coefficient law in 𝔽₃ and 𝔽₅ for all k (all PROVED) |
| **B** (heights and size) | Untouched. The top-coefficient law says the odometer digit is maximally nonlinear. It says nothing about how small a {0,1}-trit power of 2 can be. |
| **C** (statistics) | past depth density (2/3)ʲ (PROVED); head-gain two-hump shape and the τ₀ = 1 deficit tail (MEASURED) |
| **D** (finite window) | ±10⁶ mirror sweeps; past/future census to 10⁶; champions to 1.5·10¹⁶; direct sums k ≤ 13 (COMPUTER-ASSISTED) |
| **Closure axis** | contracting mirrors always close to finite sets ({−e} plus integer preimages; C3 confirms on three digit sets); C1 collapses; 3/4 {0, 3} keeps its positive survivor |
| **Empty cell** | Untouched, but cornered from a new side. A half-tube record can now only be born on P = 0 or on a τ₀ = 1 high-Φ slot. Records are fresh births, full stop, so the search for long survivors may skip two-thirds of the integers outright: every τ₀ = 0 integer, plus the τ₀ = 1 ones with Φ₀ < 3/4. |

## Standing benchmarks after 385

| Benchmark | Before | Now |
|---|---|---|
| Relay past mirror integer closure | — | **{−5, −9}** (B₅: {−1, −3}) |
| Word reversal checks | 32,766 binary words (353) | + 16,380 relay/B₅ words, 0 failures |
| 𝔽₃ top coefficient | measured, k ≤ 7 | **PROVED all k: (−1)ᵏ; even (−1)^(k−1)** |
| 𝔽₅ top coefficient | degree measured | **PROVED all k: 2(−1)^(k−1); even (−1)ᵏ** |
| Record birth law | fresh births (321, heuristic skip) | **PROVED: P = 0 or (τ₀ = 1, Φ₀ ≥ 3/4)** |
| Decade 16 → 17 | "137 then 136, a fallback" | **one orbit: the 136 is the 137's child** |

## What I'd weld next

1. **A record sieve that only visits legal births.** The law prunes every τ₀ = 0 integer for free, which is a third of them. It also prunes τ₀ = 1 integers whose cell edge Φ₀ sits low. A sieve that walks residue classes mod 2ʳ·3 and checks Φ on the fly should cut the 10¹⁷ decade's wall time roughly in half. It's also a clean test of whether the "lucky straggler" 137 has hidden siblings.
2. **Iterate the glue.** The one-step law has an exact j-step version: the head lives T(x₀) + P iff every τ = 1 slot along the past has its own Φ below 3/4. The two-hump histogram says that event has a stable probability near 0.46. Turn it into a renewal number and compare it with c_open.
3. **Freeze constants for every prime.** In 𝔽₃ the frozen number is 7 mod 9, and in 𝔽₅ it's the mod-25 residue of (16ᴺ − 1)/5ᵏ. For a general odd prime p with 2 a primitive root, the same geometric-sum trick should give c_k = (frozen constant)·(−1)^(k−1) from k = 2. A five-line script over p = 11, 13, 19, 29 would turn it into a family theorem.

## Files

| file | what it does |
|---|---|
| `scripts/mirror385.py` | P0 (both mirrors: bijection, axioms, box, exhaustive ±10⁶, hand table) and E1.1 (word reversal, 16,380 words) |
| `scripts/pastfuture385.py` | E1.2 census to N, gluing laws, records, champions |
| `scripts/pbound385.py` | P(x₀) ≤ log_{3/2}x₀ check |
| `scripts/topcoef385.py` | E2: direct sums, closed form, tensor interpolation over 𝔽₃ and 𝔽₅ |
| `scripts/ctrl385.py` | controls C1–C6 |
| `raw/` | P0_E11.txt, E12.txt, E2.txt, CTRL.txt |
