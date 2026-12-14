# Build 362: both bolts turned. Halving machines kill every window potential in odd bases with no conditions, and the power-of-2 survivors are exactly the 2^g-block window sums

Folder: `oddwrap362/` (`scripts/`, `raw/`, this file).

Synced from disk:
- `basedichotomy336/` (build, `rank336.py`, `verify336.py`);
- `invariance323/` (the rank engine and window helpers);
- `carrymix312/` (the wrap identity and Steps 1–6);
- `base6_291/scripts/base6_291.py` (the machine definitions for 3x+1, 5x+1, B₃, B₃,₂);
- `xray322/` (Theorem 2 and C1);
- `harness294/MASTER_BRIEF_278_360.md`.

**Scripts:**
- `p0_362.py`: P0 and the step-by-step replay of the odd-base proof.
- `lp362.py`: exact rational simplex, with strictly-positive dependency certificates.
- `drains362.py`: the λ·D_B kills plus the machine controls.
- `null362.py`: the power-of-2 nullspace theorem, checked row by row against the rank engine.

**Setting, as in 312/336.**
- Ψ = Ψ_B is a sum of weights w over the length-r windows of the zero-padded base-B digits of x, with w(0^r) = 0.
- It satisfies (F1) Ψ(Bx) = Ψ(x) and (F2) Ψ(B^K y + z) = Ψ(y) + Ψ(z) when z < B^(K−r+1).
- ψ is the cyclic window sum on ℤ/(B^L − 1) = ℤ/M.
- T is multiplication by 2^W on ℤ/M.
- A machine has **halving seeds** if 2^W x ↦ x is a legal W-step move for every large x. That covers the halving wire, 3x+1, 5x+1, B₃ and B₃,₂.
- A potential K = λ·D_B + Ψ_B **certifies** the machine at W if K(f^W(y)) ≤ K(y) − ε for every large y.

---

## The headline, in plain words

1. **Bolt 1 is closed (PROVED, every odd base B ≥ 3, every r ≥ 1, every W ≥ 1).** On any machine with halving seeds, a certifying K = λ·D_B + Ψ_B forces Ψ_B ≡ 0. Then K = λ·D_B, which dies on 3x+1 and B₃,₂ by its ghost drains. **Build 336's CONDITIONAL tag is gone.** Together with 312's permutation argument (even B, where B^L − 1 is odd) and 336's theorem, window-plus-length potentials are now unconditionally dead in every base that isn't a power of 2.
2. **Your proof runs, with one repair, and the splice is exactly right.** The inequality ψ(b) ≤ ψ(2^W b), the equality on the attractor, ψ ≤ 0 and the B^K·y + m splice all go through as you wrote them.
   - One step doesn't. Additivity *inside* the attractor 2^v·ℤ/M at a single length L can't reach every class: the separated sums 2^v(B^s y + 1) cover only about a B^(−(s+r−1)) slice of ℤ/N.
   - **The fix is to decouple the two jobs of v.** Odd lengths L have v₂(B^L − 1) = v₂(B − 1) =: u, a **fixed** small 2-power (u = 1 for B = 3, 7, 15; 2 for B = 5; 3 for B = 9). The attractor there *is* 2^u·ℤ/M, so the cycle argument gives exact invariance on all multiples of 2^u.
   - Even lengths L = 2^t are then used only for **room**, where 2^(v−u) grows. That is 336's Lemma 3 doing exactly what your size comparison was reaching for.
   - Your splice then closes it word for word, with 2^u in place of 2^v.
3. **Exact LP certificates (COMPUTER-ASSISTED).** For B = 3 and 5, r = 1, 2 and W = 1, 2, 3, **12 of 12** cases have a strictly positive rational dependency among the halving rows Ψ(2^W x) − Ψ(x) ≥ 0 for x = 1..X, exact to the last window coordinate. A positive sum of non-negative numbers that totals 0 forces every term to 0, and the rows have full rank. So **finitely many halving seeds already force Ψ ≡ 0**, with no limits and no cyclic strings. The largest needs X = 640 (B = 5, r = 2).
4. **Bolt 2 is closed (PROVED): the power-of-2 nullity formula.** For B = 2^k, put g = gcd(W, k) and β = 2^g. The ×2^W-invariant base-B window sums of radius r are **exactly** the base-β window sums of length ℓ = (k/g)(r − 1) + 1, and nothing else. So the nullity is (β − 1)·β^(ℓ−1) = **(2^gcd(W,k) − 1)·B^(r−1)**.
   - The lower bound is your sub-block construction.
   - The upper bound comes from one trick: **slide the number so its top β-digit sits alone at the bottom of its base-B digit.** The windows that notice that digit then see exactly ℓ β-digits.
   - **156 of 156** (B, r, W) rows match exactly: B = 2, 4, 8, 16, 32, r ≤ 3 (r ≤ 2 for 16 and 32), W = 1..12. In 150 of them the explicit basis has rank equal to the formula, and the other 6 are full-space rows.
5. **Controls all pass.**
   - λ·D_B certifies the halving wire from 2^W ≥ B (PROVED) and B₃ from W = 4 / 6 / 7 / 8 / 9 in bases 3 / 5 / 7 / 9 / 15 (MEASURED, 0 violations in 4,000 seeds).
   - 5x+1 has its cycle 13 → 33 → 83 → 208 → 104 → 52 → 26 → 13.
   - `verify_threeswitch.py --verify` gives **50/50**, `universal_seam.py --verify` 45/45, and the selftest passes.

---

## P0. The machine-to-cyclic inequality (PROVED, every base B ≥ 2; `raw/P0_E1_replay.txt`)

**Statement.** If K = λ·D_B + Ψ_B certifies a machine with halving seeds at W, then for every L ≥ 2r and every b ∈ ℤ/M:

**ψ(b) ≤ ψ(T b)**, using only the one-way inequality.

**Proof.**
1. **The seed.** Let P_k(b) be k copies of the string b. The seed y = 2^W·P_k(b) is legal and lands on P_k(b).
2. **The wrap (312, and 336's Lemma 1, any base).** Write 2^W b = q·M + b″ with b″ ∈ [1, M]. Then 2^W P_k(b) = q·B^(Lk) + P_k(b″) − q, so Ψ(2^W P_k(b)) = k·ψ(b″) + O(1) and Ψ(P_k(b)) = k·ψ(b) + O(1).
3. **The length term is bounded.** D_B(2^W P_k(b)) − D_B(P_k(b)) ∈ [0, ⌈W·log_B 2⌉ + 1], independent of k.
4. **The certificate.** It demands k(ψ(b″) − ψ(b)) + O(1) ≥ ε for every k. Divide by k and let k → ∞: ψ(b) ≤ ψ(b″) = ψ(T b). ∎

**Its integer shadow.** Take L so large that x and 2^W x both have at least r − 1 leading zeros. Then ψ = Ψ on both, so **Ψ(x) ≤ Ψ(2^W x) for every x ≥ 1**.

**Checks.**
- **S1:** the length drift is at most W + 2 and exactly the same for k = 3, 5, 8, with 0 failures on 300 random (B, r, L, W, b) across B ∈ {2, …, 16}. The largest drift seen is 12, at B = 2, W = 12.
- **S2:** Ψ(2^W P_k(b)) − k·ψ(b″) is exactly independent of k under arbitrary weights, 300 of 300.

---

## E1. The odd-base proof, step by step (PROVED; each step replayed in `raw/P0_E1_replay.txt`)

Fix B odd, r, W. Put **u = v₂(B − 1) ≥ 1**.

**Step 1: equality on the attractor.**
- Let v = v₂(M) and A_L = 2^v·ℤ/M ≅ ℤ/N with N = M/2^v odd.
- Since gcd(2^W, N) = 1, T permutes A_L.
- Around any cycle a → Ta → … → a, the non-negative differences ψ(T^(i+1)a) − ψ(T^i a) sum to 0, so each is 0. **ψ(Ta) = ψ(a) on A_L.**
- (S4: T permutes A_L, and every residue enters A_L within ⌈v/W⌉ doublings, in 84 (B, L, W) cases.)

**Step 2: a fixed 2-power from odd lengths.**
- For odd L, B^L − 1 = (B − 1)(B^(L−1) + … + 1), and the second factor is a sum of L odd terms, so it is odd. So v₂(B^L − 1) = u. (S3, L < 40, all five odd bases.)
- Take any positive multiple x of 2^u and an odd L with 2^W x < B^(L−r+1). Then x ∈ A_L, and both x and 2^W x are small strings.
- So **Ψ(2^W x) = Ψ(x) for every x ≡ 0 mod 2^u.** This is exact invariance, on a sublattice whose index doesn't depend on L.

**Step 3: lift that to every length.** For any L and any b ∈ [1, M] with 2^u | b, the integer P_k(b) is a multiple of 2^u. Step 2 and the wrap give k·ψ(b) = k·ψ(Tb) + O(1), so **ψ(Tb) = ψ(b) on 2^u·ℤ/M** for every L.

**Step 4: the sink gives a period (336's Lemma 2, restricted).**
- Take L = 2^t with v = v(L) = v₂(B² − 1) + t − 1 ≥ u (S3, t ≤ 7).
- For b ∈ 2^u·ℤ/M and 2^u | j: T^k(b + jN) = T^k b once kW ≥ v. Both orbits stay inside 2^u·ℤ/M, where Step 3 applies.
- So ψ(b + jN) = ψ(b), and **f(z) := ψ(2^u z) is a well-defined function on ℤ/N.**

**Step 5: additive on all of ℤ/N.**
- Let c = 2^u have d_c base-B digits, and put s₀ = d_c + r − 1.
- For 1 ≤ y < B^(L−s₀−r+1)/2^u, the cyclic strings of 2^u·y (shifted up by s₀) and of 2^u are separated by r − 1 zeros on both sides. So ψ(B^(s₀)·2^u y + 2^u) = ψ(2^u y) + ψ(2^u). (S5: exact under random weights.)
- With rotation this reads f(z + 1) = f(z) + f(1) for z = B^(s₀)y mod N.
- **Room:** the y-range holds more than N consecutive integers as soon as 2^(v−u) > B^(s₀+r−1). The left side grows with t; the right side is a constant.
- Since B^(s₀) is invertible mod N, z covers **all of ℤ/N**.
- The first L = 2^t with enough room: B = 3: 2 / 16 / 128 (r = 1 / 2 / 3); B = 5: 8 / 128 / 4096; B = 9: 16 / 1024 / 65536.

**Step 6: zero on the sublattice.**
- Summing f(z + 1) − f(z) = f(1) over ℤ/N gives N·f(1) = 0. So f is constant, and the constant is f(1) = 0.
- Hence Ψ(x) = 0 for every multiple of 2^u below B^(L−r+1). Letting t → ∞, **Ψ = 0 on 2^u·ℤ_(>0)**.

**Step 7: Ψ ≤ 0 everywhere.** For any m ≥ 1, Ψ(m) ≤ Ψ(2^W m) ≤ … ≤ Ψ(2^(jW) m) = 0 once jW ≥ u.

**Step 8: your splice.**
- For any m ≥ 1, let K = D_B(m) + r − 1, so m < B^(K−r+1).
- B is odd, so B^K is invertible mod 2^u. Pick 1 ≤ y ≤ 2^u with 2^u | B^K y + m.
- Then 0 = Ψ(B^K y + m) = Ψ(y) + Ψ(m) by Step 6 and (F2).
- Both terms are ≤ 0 by Step 7, so **Ψ(m) = 0**. (S6: for every m < 10⁴ in all five odd bases and r = 1, 2, the y exists and the split holds exactly.) ∎

**Where your version needed the repair.** You had the attractor at the growing 2^v of L = 2^t, and asked additivity to sweep all of it. At one L, the separated sums 2^v(B^s y + 1) need y < B^(L−s−r+1)/2^v. That is about B^(−(s+r−1)) of the N classes, and s itself grows, because 2^v gets more digits. So one length can't do both jobs, giving exact invariance on 2^v-multiples and giving room. Odd lengths do the first job at a fixed u. Power-of-2 lengths do the second. Everything else is your argument: the one-sided inequality, cycle equality, "Ψ ≤ 0 by draining into the sink", and the splice that turns "≤ 0 and sums to 0" into "= 0".

**Your aside, ψ(B^L − 1) = L·w((B−1)^r).** It is true, and since B^L − 1 is the zero class of A_L it gives w((B−1)^r) = 0 directly. The proof never needs it, but it is a nice one-line corollary of Step 1.

### E1.1 Exact LP certificates (COMPUTER-ASSISTED; `raw/E1_LP_certificates*.txt`)

**What is certified.**
- Rows: a_x = counts(2^W x) − counts(x), for x = 1..X.
- The exact simplex finds the largest t with λ_x ≥ t > 0, Σλ_x = 1 and Σλ_x a_x = 0. The sum is re-checked as an exact zero in **every** window coordinate, not just a basis.
- t > 0 means every row carries positive weight. Then any weights with Ψ(x) ≤ Ψ(2^W x) on x ≤ X have Ψ(2^W x) = Ψ(x) on all of them, and rank = B^r − B^(r−1) forces Ψ ≡ 0.

| B | r | W | X | rank | t* | integer weights λ_x |
|---|---|---|---|---|---|---|
| 3 | 1 | 1 | 20 | 2/2 | 1/30 | 1..9, sum 30 |
| 3 | 1 | 2 | 20 | 2/2 | 1/68 | 1..31 |
| 3 | 1 | 3 | 80 | 2/2 | 1/180 | 1..81 |
| 3 | 2 | 1 | 80 | 6/6 | 2/567 | 2..160 |
| 3 | 2 | 2 | 80 | 6/6 | 5/2491 | 5..657 |
| 3 | 2 | 3 | 160 | 6/6 | 2/1059 | 4..523 |
| 5 | 1 | 1 | 40 | 4/4 | 3/187 | 3..54 |
| 5 | 1 | 2 | 40 | 4/4 | 1/102 | 1..23 |
| 5 | 1 | 3 | 80 | 4/4 | 3/694 | 3..199 |
| 5 | 2 | 1 | 320 | 20/20 | 5/7524 | 5..1049 |
| 5 | 2 | 2 | 640 | 20/20 | 121/1146556 | 121..184868 |
| 5 | 2 | 3 | 640 | 20/20 | 15/1083032 | 15..343609 |

For B = 3, r = 1, W = 1 the whole certificate fits in a line. The weights are 1 on every x ≤ 20 except 3 on x = 13 and 9 on x = 14. Base 3's nonzero-digit counter, for example, is caught by x = 14 = 112₃ → 28 = 1001₃.

**This is stronger than the proof needs.** The proof uses cyclic strings and k → ∞. The certificates show that a finite, explicit set of halving seeds already pins Ψ to zero, with no limiting process. In shop language: about 20 to 640 halvings, weighted correctly, cancel exactly, and that leaves no room for any window sum to pay for them.

### E1.2 λ·D_B on the ghost drains (PROVED + checked; `raw/E1_2_drains_controls.txt`)

With Ψ_B ≡ 0, K = λ·D_B:
- **λ ≤ 0** fails on the halving seed itself, because D_B(2^W x) ≥ D_B(x). (Checked: seeds 2^W·B^N → B^N on all five machines, W ≤ 12, N < 40, 0 failures.)
- **λ > 0 on 3x+1:** T^W(2^W u − 1) = 3^W u − 1 > 2^W u − 1, so D_B can't drop. (0 failures across 5 bases, W ≤ 12 and five u values.)
- **λ > 0 on B₃,₂:** 2^(3W+3)·t − 5 rides the −5 ghost, growing ×(9/8) per return. For example 32763 → 52483 at W = 4 (ratio 1.6019 against (9/8)⁴ = 1.6018), and 549755813883 → 2259436291843 at W = 12. 0 failures.

**So K = λ·D_B + Ψ_B is dead on 3x+1 and B₃,₂ for every odd base, every r and every W (PROVED, no conditions).** Combined with 312 (the even-base machine step, where ×2^W permutes ℤ/M because M is odd) and 336 (even non-2-power bases), the window-plus-length program is closed in **every base that isn't a power of 2**.

---

## E2. The power-of-2 nullspace theorem (PROVED; `raw/E2_nullspace.txt`)

**Theorem.** Let B = 2^k, g = gcd(W, k), β = 2^g, e = k/g and ℓ = e(r − 1) + 1. A base-B window sum of radius r satisfies Ψ(2^W x) = Ψ(x) for all x ≥ 1 **if and only if** it is a base-β window sum of length ℓ. Every such sum equals Φ_u(x) = Σ_j u(β-window of length ℓ with top digit at position j) for a unique u supported on words with nonzero top digit. So the invariants form a space of dimension

**(β − 1)·β^(ℓ−1) = (2^g − 1)·2^(g·e(r−1)) = (2^gcd(W,k) − 1)·B^(r−1).**

**Proof.**

*(a) Reduce W to g (your one-line gcd trick, checked).*
- Since g = gcd(W, k), there are positive a, b with aW − bk = g: take any integer solution and add multiples of (k/g, W/g).
- Then Ψ(2^g x) = Ψ(B^b·2^g x) = Ψ(2^(bk+g) x) = Ψ(2^(aW) x) = Ψ(x), using (F1) and then the invariance a times.
- Conversely g | W, so ×2^g-invariance gives ×2^W-invariance. **So the invariants under ×2^W and under ×β are the same.**

*(b) Every Φ_u is in the space (the lower bound, your sub-block construction).*
- A β-window of length ℓ starting at β-position j = e·i + o, with 0 ≤ o < e, ends at e·i + o + e(r − 1) ≤ e(i + r) − 1. So it lies inside the base-B window at B-positions i … i + r − 1.
- Assign it to that window and to offset o. Every β-window is assigned to exactly one (B-window, offset) pair. So Φ_u = Ψ_w with w(B-window) = Σ_(o<e) u(sub-window at offset o): a genuine base-B radius-r window sum.
- ×β shifts the β-tape by one place, so Φ_u is invariant.
- (Checked: for every basis word in 150 rows, Φ_ω(2^W x) = Φ_ω(x) and Φ_ω = Ψ_(w_ω) for every x ≤ 1500, with 0 failures.)

*(c) Nothing else is in the space (the upper bound, the aligned-top-digit trick).*
- Let F = Ψ_w be invariant, and let a be a β-string whose top digit d ≠ 0 sits at β-position p. Write a⁻ for a with that digit removed.
- By invariance, F(a) = F(β^s a) and F(a⁻) = F(β^s a⁻) for every s. Choose s with p + s ≡ 0 mod e. Then d is the *lowest* sub-digit of its base-B digit, and the rest of that B-digit is zero.
- β^s a and β^s a⁻ now differ in exactly one B-digit, the top one, which drops from d to 0. So F(a) − F(a⁻) is a sum over the r base-B windows that contain that top B-digit.
- Those windows see the top B-digit, which carries only d, plus the r − 1 B-digits below it. That is **exactly ℓ = 1 + e(r − 1) β-digits**: the top ℓ β-digits of a.
- So **F(a) − F(a⁻) depends only on the top ℓ β-digits of a.** Call it u(top ℓ digits), with u = 0 on words with zero top digit.
- Peel a one top digit at a time: F(a) = Σ over the β-positions of a of u(the length-ℓ window topped there) = Φ_u(a).

*(d) Uniqueness and dimension.*
- For u supported on nonzero-top words, Φ_u(c) − Φ_u(c⁻) = u(c) for every ℓ-word c with nonzero top. Only the window topped at the top digit changes, and above it every window has a zero top digit.
- So u ↦ Φ_u is injective on that support, and the dimension is (β − 1)·β^(ℓ−1). ∎

336's HEURISTIC mechanism, "functions of the base-2^g blocks", is the right idea, now with the exact length. A base-B window of r digits is e·r β-digits, but the invariant part can only use **e(r − 1) + 1** of them: one β-digit of the top B-digit, plus everything below. The other e − 1 sub-digits of the top digit are what the alignment trick slides away.

**Checks (156 rows: B = 2, 4, 8 with r ≤ 3; B = 16, 32 with r ≤ 2; W = 1..12):**
- the rank of the rows Ψ(2^W x) − Ψ(x) (mod 2^61 − 1) reaches exactly B^r − B^(r−1) minus the formula, and 300 further rows never push it higher, in **156 of 156** rows;
- in the 150 rows with a tabulated basis, the β-word counts have function rank exactly equal to the formula. The other six (k | W, the whole space invariant) are trivial;
- samples:
  - B = 8, r = 3, W = 1: nullity 64 (rank 384/448 by x = 511);
  - B = 16, r = 2, W = 2: nullity 48 = 3·16;
  - B = 32, r = 2, W = 1..12 with gcd 1: nullity 32 (rank 960/992 by x = 1023).

**What survives on the machines.** These are the base-β block counts, with the binary weight as the r = 1, g = 1 case. They are the finite-state binary meters that the two-link drain cycle (spec Theorem 2) already kills on 3x+1 and B₃,₂, unchanged from 336.

---

## Controls (`raw/E1_2_drains_controls.txt`, `raw/E2_nullspace.txt`, `raw/CTRL_*.txt`)

| control | result |
|---|---|
| **Halving wire** (x ↦ ⌊x/2⌋), λ·D_B | certifies from 2^W ≥ B, because ⌊x/2^W⌋ ≤ ⌊x/B⌋ drops a digit (PROVED): W = 2, 3, 3, 4, 4 for B = 3, 5, 7, 9, 15. Sampled, 0 failures |
| **B₃** (positive control), λ·D_B | violations per W fall to 0: B = 3 clean from W = 4, B = 5 from 6, 7 from 7, 9 from 8, 15 from 9 (4,000 seeds of 25–40 digits each; MEASURED). Bigger bases need more halvings to buy one digit, exactly as log_B(4/3) predicts |
| **3x+1, B₃,₂** | λ·D_B dies (E1.2) |
| **5x+1** | cycle 13 → 33 → 83 → 208 → 104 → 52 → 26 → 13: no K at all certifies it. This is the lethal control: the theorem must not "prove" 5x+1, and it doesn't. It only removes the window part, and λ·D_B dies on the cycle |
| **Powers of 2** B = 2, 4, 8, 16, 32 | survivors exactly (2^g − 1)B^(r−1) in 156 of 156 rows; the odd-base proof breaks at Step 2 (B − 1 is odd, so u = 0 and the sink is empty) and at Step 8 (no odd unit to splice with) |
| **Odd bases** 3, 5, 7, 9, 15 | every step replayed (S3–S6); LP certificates for 3 and 5; 336's full-rank tables cover 7, 9, 15 to W = 20 |
| `verify_threeswitch.py --verify` | **VERIFY PASSED: 50 of 50** (35 in 335; it imports the 45-check x-ray now) |
| `universal_seam.py --verify` | **45 of 45** |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** |

---

## Audit 269

| Result | Tag | Bucket | Moves the wall? |
|---|---|---|---|
| Machine-to-cyclic inequality ψ(b) ≤ ψ(2^W b), any base | PROVED | A | No |
| Odd bases: halving machine ⇒ Ψ_B ≡ 0, all r, all W (fixed sink 2^u from odd lengths, room from 2^t lengths, splice) | **PROVED** (336's CONDITIONAL removed) | A (meta no-go) | No: closes a tool class |
| λ·D_B dead on 3x+1 and B₃,₂ in every odd base | PROVED | A | No |
| **Window-plus-length potentials dead in every non-2-power base, unconditionally** | **PROVED** | A | No |
| Finite halving-seed certificates (12 of 12, B = 3, 5) | COMPUTER-ASSISTED | D | No |
| **Power-of-2 invariants = base-2^g window sums of length (k/g)(r−1)+1; nullity (2^gcd(W,k) − 1)B^(r−1)** | **PROVED** (336's HEURISTIC removed) | A | No |
| 156 of 156 nullity rows, explicit bases | COMPUTER-ASSISTED | D | No |
| **Empty cell** | — | — | **Still empty** |

## Standing benchmarks after 362

| statement | status |
|---|---|
| ×2^W-invariant window sums vanish in every non-2-power base | closed (323, 336) |
| **halving machines kill window-plus-length potentials in every non-2-power base** | **closed, unconditionally (312 + 336 + 362)** |
| **power-of-2 invariants** | **exactly the 2^g-block window sums of length (k/g)(r−1)+1 (362)** |
| finite certificates | 20–640 halving seeds suffice in bases 3 and 5 for r ≤ 2, W ≤ 3 |
| verifiers | 50/50, 45/45, SELFTEST PASSED |

---

## Where this leaves things

The whole window-potential story is now closed in both directions, with every tag at PROVED:
- **Not a power of 2:** halvings force the window part to zero, and the length part dies on the ghost drains. In odd bases that runs through the even part of B^L − 1, an odd-length sink at a fixed 2-power u, and your splice. In even bases it runs through 312's permutation and 336's near-collision.
- **Power of 2:** exactly the base-2^g block meters survive, and the drain-cycle wall kills those.

What made the odd case work is worth keeping for the shop. **Use two different cycle lengths for two different jobs.** The odd lengths give a sink whose size never grows, so the invariance it buys lives on one fixed sublattice. The power-of-2 lengths give room that grows without the sink growing with it. That split between "where the equality lives" and "how much room you have" might travel. #406's 3-adic questions have the multiplier 2 acting on an odd modulus 3^m, so there is no sink there. But a product modulus like 3^m(3^m − 1), or 2·3^m, has a 2-part, and that is where I'd look next.
