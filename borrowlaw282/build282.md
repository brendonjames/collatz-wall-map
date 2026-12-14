# Build 282: The telescoping borrow law, the cross-base potential test, and #406 weight 8

**Bottom line.**

1. **The (b − 1) borrow law is true, and the proof is three lines (PROVED; checked on 50,004 integers in bases 2, 3, 4, 5, 6, 9).** For every positive integer v, S_b((b−1)v) = (b−1)·B_b(v), where B_b(v) counts the borrows in bv − v. All three specializations hold exactly: S₉(y) + 5 = 8B₉(y′) on the L channel of B₃,₂, S₉(y + 1) = 8B₉(y′) on L′, S₃(x) + [x odd] = 2B₃(Tx) on 3x+1, and S₃(2ⁿ) = 2B₃(2ⁿ⁻¹). **Your "only on finite positives" hunch is right, and it shows up as an actual number.** Cut the column sum off at N columns and a boundary term b_N − d_(N−1) appears. It's 0 for every positive integer once N passes the top digit. For every negative integer it's stuck at 2 − b. For a rational ghost it cycles forever. In R₀⁺ there's no top at all.
2. **Your in-line channel correction holds.** In the frame u = y + 7, ghost −5 is u ≡ 2 (mod 8), with u′ = (9u − 2)/8 and a borrow across 1 + v₉(u) zeros. Ghost −9 is u ≡ 6, with u′ = (9u + 2)/8 and zero carries. The header had the right two formulas attached to the wrong ghosts. Checked on 10,000 steps of each channel. u = 2 is the fixed point of ghost −5, and u = −2 is the fixed point of ghost −9.
3. **What B_b counts, exactly (PROVED, three closed forms checked on 30,000 integers).** Pad the digit string with a 0 at each end and cut it into plateaus (runs of equal digits). **B_b(v) is the number of columns whose plateau was entered from below by a step up.** The "weakly-increasing runs" guess is off, because those runs cover every digit. The real rule throws out every plateau that was entered by a step down. Along a 3x+1 orbit this gives an exact per-step law for the ternary digit sum: S₃(x_{t+1}) − S₃(x_t) = [x_t odd] + Δ(x_{t+1}), with Δ always in [−D, D − 1]. At the 2ᵀ − 1 seam, Δ hits its floor −T exactly.
4. **Cross-base digit-sum potentials are dead for fixed windows (PROVED for every window on the S₂ side, COMPUTER-ASSISTED on the S₉/B₉ side for W ≤ 12).** No log₂y + αS₂(y) + βS₉(y) + γB₉(y), for any real α, β, γ, decreases over a fixed window on B₃,₂. Your subadditivity catch is correct and gives S₂ a hard **speed limit**: it can at most double (plus 2) per step, unlike v₂-depth, which recharges to full in one step. But doubling is already fatal. The exact **Digit-Sum Doubling Lemma** S₂(3ᶜ(4ᵏ − 1)) = 2k, which is the 0101… mechanism you pointed at, turns a weight of k + 2 into 2k + 1 in a single L step. The LP measurement agrees: the best ε is negative for every window from 1 to 10, even when restricted to [16, 2¹⁶).
5. **The #406 forbidden-borrow automaton (PROVED; checked for every v < 3¹² and every n ≤ 3000).** Deleting e = 2 leaves 6 of 9 digit pairs from each borrow state. The 6×6 transfer matrix has characteristic polynomial x⁴(x − 1)(x − 2), so its growth rate is exactly 2. Inside the automaton every borrow lasts exactly one column. That gives a clean language: **2ⁿ has only trits 0 and 1 exactly when 2ⁿ⁻¹, written with a leading 0, splits into blocks `0` and `01…12`.** Then weight(2ⁿ) = 2 × (number of 2s in 2ⁿ⁻¹).
6. **#406 weight 8 is closed for every n (COMPUTER-ASSISTED).** 2ⁿ = 1 + seven distinct powers of 3 has no solution at all. The certificate has 12 rows. Eleven are small. The twelfth kills the last tail: pattern {1, 2} with five free exponents, using 13 primes plus 2⁴, a modulus of about 2¹⁰⁰ and L = 972. Every row is dead in two independently written engines, planted solutions survive their rows, and the engine reproduces Build 281's w = 4 and w = 6 results verdict for verdict. **The #406 weight floor goes from ≥ 8 to ≥ 10.** Weight 10 is OPEN: the engine stalls on the {2} tail with eight free exponents.

**Standing wall:** loop floor **10,781,274 ups** and #406 count **2N^(log₃2)**, both unchanged. **No wall break.** Theorem W8 is pointwise for all n, but its object has a six-plus-one-exponent description, so it lands in Bucket D on the closed side, like W4 and W6. Nothing enters the empty cell. What moved: **the weight floor (≥ 10)**, a **proved no-go for cross-base digit-sum potentials**, and **an exact regular-language description of "2ⁿ is in 𝒞₃" in terms of 2ⁿ⁻¹**.

Folder: `borrowlaw282/`.
- Scripts in `scripts/`:
  - `common282.py`: digits, borrow chains, closed forms, the B₃,₂ return map.
  - `p0_282.py`, `e1_282.py` (args `1` and `2`) and `e2_282.py`: one script per section.
  - `sieve282.py`: the sumset engine (`Engine`), the two-key engine for moduli past 2⁶² (`BigEngine`, `alive_peel`), and the prime harvest.
  - `e3_verify.py`: cross-verification against Build 281.
  - `w8_282.py`: the depth-first driver; it's the general-weight run, so `w8_282.py 10` is the weight-10 attempt.
  - `w8_cert.py` and `w8_cert2.py`: the W8 certificate, checked several ways.
- Output goes to `raw/`. Run each script with `python3 -I scripts/<name>.py` from `borrowlaw282/`. The scripts import Build 281's `pinsieve281.py` and `verify_w6.py` straight from `../emptycell281/scripts/` for the cross-checks.
- All arithmetic is exact: Python integers, `Fraction`, and numpy int64 only below 2⁶¹ per key. The LP in E1.2e is floating point and is labelled MEASURED.

Status tags as in Volume 4: **PROVED**, **COMPUTER-ASSISTED**, **MEASURED**, **CONDITIONAL**, **HEURISTIC**, **OPEN**. Nothing in this build is CONDITIONAL.

---

## P0. Premise checks

### P0.1 The law itself (PROVED; `raw/P0.txt`)

**The proof, from scratch.** Write v = Σ d_j b^j with d_j ∈ {0, …, b−1}, and pad with d₋₁ = d_(D+1) = 0. The number bv has digits d_(j−1) in column j. Subtract column by column with borrow b₀ = 0:

  e_j = d_(j−1) − d_j − b_j + b·b_(j+1), with e_j ∈ {0, …, b−1}.

Since bv − v > 0 and has at most D + 2 digits, nothing borrows out of the top, so b_(D+2) = 0. Now add up the columns j = 0 … D+1:
- Σ(d_(j−1) − d_j) telescopes to d₋₁ − d_(D+1) = 0. **That's where both cold zeros are used, the bottom one and the top one.**
- −Σ b_j + bΣ b_(j+1) = (b − 1)·Σ_(j=1)^(D+1) b_j.

So S_b((b−1)v) = (b−1)·B_b(v). ∎

**Checked:** 50,004 integers, up to 10⁴⁰, in bases 2, 3, 4, 5, 6 and 9. The chain's digits reproduce (b − 1)v exactly, the top borrow is always 0, and B ∈ {1, …, D+1}.

**Negatives, ghosts and R₀⁺: the boundary term.** Run the same chain on the first N digits of any b-adic number (an integer of either sign, or a rational with denominator prime to b). The windowed sum picks up an exact boundary term:

  Σ_(j<N) e_j = (b − 1)·Σ_(j=1)^N b_j + (b_N − d_(N−1)).

| input | b = 3: b_N − d_(N−1) at N = 10, 11, 12, 40, 41 | b = 9 |
|---|---|---|
| 5, 1234 | 0, 0, 0, 0, 0 | 0, 0, 0, 0, 0 |
| −1, −2, −5, −9, −17 | −1 every time (= 2 − b) | −7 every time (= 2 − b) |
| 76/5 | 0, 0, −1, −1, −1 | −6, −1, −6, −6, −1 |
| 251/13 | 0, 0, −1, 0, 0 | 0, −1, −5, 0, −1 |
| −5/7 | 0, 0, −1, 0, 0 | −6, −3, −5, −6, −3 |

**So your hunch is exactly right, and here it is as a formula.** A positive integer is the only kind of input whose top boundary eventually reads "0 digit, no borrow", so the boundary term dies. A negative integer has an infinite tail of (b−1)s with the borrow stuck on, so it leaks a constant 2 − b out of the top of every window. Both full sums are infinite. A rational ghost leaks a periodic amount. In R₀⁺, c + h·t has the digits of c in every window (t is divisible by every b^N) and no top at all, so the law has nothing to close on.

**But read what the law is, honestly.** It's an identity that holds for *every* positive integer v. Along an orbit it rewrites S_b of the number before a step as (b−1)·B_b of the number after it, because 2x′ *is* x or 3x + 1. That's the same S₃(2x′) read two ways. So the law doesn't distinguish orbits from non-orbits. It's a lens that splits a digit sum into borrow structure. Like Build 281's tautology lemma, it is the orbit renamed. The useful content is what the lens shows (P0.2, E1.1 and E2), not the identity itself.

### P0.1 The channel signs in u = y + 7: which version holds

| | header version | in-line correction | **checked** |
|---|---|---|---|
| ghost −5 (L, y ≡ 3 mod 8) | u ≡ 6, 8u′ = 9u + 2 | u ≡ 2, u′ = (9u − 2)/8 | **correction holds.** −5 + 7 = **+2**, and 2 → (18 − 2)/8 = 2 is a fixed point. S₉(u) + 8(1 + v₉(u)) − 2 = 8B₉(u′). |
| ghost −9 (L′, y ≡ 7 mod 8) | u ≡ 2, 8u′ = 9u − 2 | u ≡ 6, u′ = (9u + 2)/8 | **correction holds.** −9 + 7 = −2, the fixed point of (9u + 2)/8. S₉(u) + 2 = 8B₉(u′), zero carries. |

Both formulas in the header were right. They were attached to the wrong ghosts. The algebra in your HOLD EVERYTHING block is the correct one: (9(u − 7) + 5 + 56)/8 = (9u − 2)/8 and (9(u − 7) + 9 + 56)/8 = (9u + 2)/8.

**The y-frame is cleaner, as you said.** On L, 9y + 5 has no carries in base 9, so S₉(y) + 5 = 8B₉(y′) with no case split. On L′, 9y + 9 = 9(y + 1), so S₉(y + 1) = 8B₉(y′), and S₉(y + 1) = S₉(y) + 1 − 8v₉(y + 1). All four formulas (u and y, both channels) were checked on 10,000 steps of each channel with y ≥ 1, so u ≥ 8. The ghost −5 sitting at u = +2 > 0 is a nice catch: the midpoint shift drags one ghost into positive territory where the law applies. S₉(2) + 6 = 8 = 8·B₉(2), so the fixed point obeys its own law.

**Collatz and #406:** S₃(x) + [x odd] = 2B₃(Tx) holds on 11,993 steps from 200 random seeds. S₃(2ⁿ) = 2B₃(2ⁿ⁻¹) holds for n = 1 … 2000. That's the half-line proof that 2 | S₃(2ⁿ).

### P0.2 What B_b(v) counts (PROVED; three closed forms, 30,000 integers in bases 2, 3, 4, 5, 9, 10)

Read the borrow automaton you wrote down: it turns on at a strict ascent, stays on through ascents and plateaus, and turns off only at a strict descent. That means the state at column j only remembers **how the current plateau was entered**. That gives three equivalent closed forms:

1. **Shift comparison:** column j borrows ⇔ b·(v mod b^j) < (v mod b^(j+1)). Compare the bottom j+1 digits with themselves shifted up one place.
2. **Plateau rule:** pad as 0, d₀, …, d_D, 0 and cut into plateaus. **B_b(v) = number of columns 0 … D+1 whose plateau was entered from below by a step UP.**
3. **Carry form:** B_b(v) = S_b(v) − (total carry mass of the column multiplication (b − 1)·v). In base 3, that's B₃(v) = S₃(v) − carries(v + v).

**The guess "sum of lengths of maximal weakly-increasing runs" fails.** The runs partition the digits, so that sum is always D + 1. For example, v = 940016 in base 2 has B = 12, against 20 for the guess. A small hand example is trits 2, 1, 1, 2 (LSB first), which is v = 68. The plateaus are 2 (entered up), 1 1 (entered down) and 2 (entered up), so B = 2, while the weakly-increasing run 1, 1, 2 has length 3. Only its top column borrows.

**The ratio B/S isn't fixed. Here's the exact gap instead:**

  S_b(v) − (b−1)B_b(v) = (sum of digits on down-entered plateaus) − (sum of (b−1−d) on up-entered plateaus).

Over all D-digit v the range is exactly **[−(b−2)D, (b−2)(D−1)]**, checked exhaustively for b = 3 and 9 with D ≤ 6. The minimum is the all-1s string (one up-entered plateau of 1s). The maximum is a top digit (b−1) over a down-entered plateau of (b−2)s. In base 2 the gap is always 0, so S₂ = B₂.

### P0.3 The 5x+1 control and the asymmetry (PROVED; checked)

- In base 5, S₅(5x + 1) = S₅(x) + 1 always (no carries). When 4 | 5x + 1, **S₅(x) + 1 = 4B₅((5x+1)/4)**, checked on all 50,000 such odd x < 200,000. The plain step 2x′ = 5x + 1 has no base-5 law, because 2 ≠ 5 − 1.
- **The general family:** in base q, every step x ↦ (qx + c)/(q − 1) with 0 ≤ c < q obeys S_q(x) + c = (q − 1)B_q(x′). That was 19,074 checks for q = 3, 4, 5, 7, 10.
- **Your asymmetry is real, and here's its exact shape.** In 3x+1, the U step (3x + 1)/2 and the D step x/2 share the divisor 2 = q − 1, so **every letter of a 3x+1 orbit obeys the law in one base**. In 5x+1, the U step lives in base 5 and only when it's followed by a second halving (divisor 4), while the D step's divisor 2 is the base-3 divisor. The two letters live in different bases. One honest footnote: "the unique (qx+1)/2 map with q − 1 = 2" is unique for a cheap reason (q − 1 = 2 forces q = 3). The content is that the two letters share one base. Note that 5/4 > 1, so the base-5 law covers only an expanding composite.

---

## E1. Digit sums and borrows along orbits

### E1.1 The borrow chain on random digits: your ½ is right, the 2-state chain isn't (PROVED exactly; `raw/E1_1.txt`)

Neighbouring digit pairs share a digit, so the borrow on its own **isn't** a memoryless 2-state chain. The true chain lives on (borrow, previous digit), with 2b states. Solved exactly with fractions:

| base | P(borrow ON), stationary | P(OFF → ON) | P(ON → OFF) | your independent-pair guess | exact E[B] − D/2 (D ≥ 20) |
|---|---|---|---|---|---|
| 3 | **1/2** | 5/9 | 5/9 | 1/3 | 1/4 |
| 9 | **1/2** | 17/27 | 17/27 | 4/9 | 7/16 |

**Yes, and here's why the ½ survives anyway.** The flip d ↦ (b − 1) − d swaps up-entered and down-entered plateaus and preserves the uniform measure. So P(ON) = ½ exactly in the bulk, whatever the switching rates. Hence E[(b−1)B_b] = (b−1)D/2 + O(1) = E[S_b] + O(1), as you computed. Only the route was different.

### E1.1 The exact step law and the seam (PROVED; checked along every orbit below)

Combine S₃(x_t) + [odd] = 2B₃(x_{t+1}) with the gap formula:

  **S₃(x_{t+1}) − S₃(x_t) = [x_t odd] + Δ(x_{t+1}),  Δ(v) = S₃(v) − 2B₃(v) ∈ [−D, D − 1].**

So the per-step change of the ternary digit sum is a *local function of the new point's plateau structure*. Along x₀ = 2ᵀ − 1:

| T | t = 0 | t = T−1 | **t = T (top, 3ᵀ − 1 = 22…2)** | **t = T+1 ((3ᵀ−1)/2 = 11…1)** | t = 3T |
|---|---|---|---|---|---|
| 20 | S₃ 13, B₃ 8, S₂ 20 | S₃ 39 | **S₃ 40 = 2T, B₃ 20, Δ = 0** | **S₃ 20, Δ = −20 = −D** | S₃ 15 |
| 40 | 27, 13, 40 | 79 | **80, 40, 0** | **40, −40** | 26 |
| 80 | 59, 28, 80 | 159 | **160, 80, 0** | **80, −80** | 50 |

During the climb the ternary sum climbs by about 1 per U step, up to the maximal 2T at the top. Then **the first step past the seam hits the exact floor of Δ**: the all-2s plateau halves into the all-1s plateau, and S₃ halves in one step. S₃/log₃x goes 1.03 → 2.00 → 1.01. Meanwhile the binary weight S₂ just drifts down. The seam is perfectly visible in base 3 and invisible in base 2.

**B₃,₂ champion (y₀ = 3,566,845,947, 19 long steps, 6 handoffs):** S₉ wanders between 27 and 63, B₉ between 4 and 8 (about half the 11 digits), and S₂ between 16 and 25. **None of them shows the binge.** Steps 0–18 are indistinguishable from the H/S tail that follows (table in `raw/E1_1.txt`). Unlike the 3x+1 seam, which has one maximal-digit plateau, a B₃,₂ binge is driven by bits of y + 5 and y + 9 that live far below anything a base-9 digit sum sees.

**5x+1 from 7, 2000 steps (MEASURED):** S₅/log₅x = 1.78, S₃/log₃x = 1.02 and S₂/log₂x = 0.50 at t = 2000, against random values 2, 1 and ½. A runaway's digits look like noise in all three bases.

### E1.2 Cross-base potentials: the Digit-Sum No-Go (`raw/E1_2.txt`)

**Ψ(y) = log₂y + αS₂(y) + βS₉(y) + γB₉(y) on B₃,₂.** The question is whether any real (α, β, γ) and fixed window W give Ψ(R^W y) ≤ Ψ(y) − ε for all large y.

**E1.2a Your speed limit is real (PROVED; checked on every y < 2²⁰).** Since S₂(A + B) ≤ S₂(A) + S₂(B):
- H: S₂(y/2) = S₂(y).
- S: S₂(Sy) ≤ 2S₂(y) + 1.
- L and L′: S₂(R y) ≤ 2S₂(y) + 2.

So **S₂ can never jump from O(1) to N in one step.** That's a real difference from v₂-depth, which Build 281 showed recharges from 0 to N in one step at 2ᴺ − 10. And yes, Build 281's recharge witnesses 2ᴺ − 7, 2ᴺ − 10 and 2ᴺ − 18 already have S₂ = N − 2 *before* the recharge. The tank is visible in the binary weight.

**E1.2b But doubling is enough: the Digit-Sum Doubling Lemma (PROVED).** For every k and every c with 3ᶜ < 4ᵏ:

  **S₂(3ᶜ·(4ᵏ − 1)) = 2k.**

*Proof.* 3ᶜ(4ᵏ − 1) = (3ᶜ − 1)·4ᵏ + (4ᵏ − 3ᶜ), and the two pieces don't overlap. For 0 < z < 2ᵐ, S₂(2ᵐ − z) = m − S₂(z − 1) (complement the bits of z − 1). So the total is S₂(3ᶜ − 1) + 2k − S₂(3ᶜ − 1) = 2k. ∎ Checked for k < 160 and every admissible c.

That's exactly your 0101… mechanism. A = (4ᵏ − 1)/3 = 0101…01₂ has weight k, and 9A = 3(4ᵏ − 1) has weight 2k. **The lemma also says the weight stays at 2k under every further multiplication by 3**, which is what makes it a theorem and not a one-step trick.

**E1.2c The No-Go (PROVED for the S₂ directions at every W; COMPUTER-ASSISTED for the (β, γ) directions at W ≤ 12).**

**Theorem (Cross-Base Digit-Sum No-Go).** For every real (α, β, γ) and every fixed window W ≤ 12, there's no ε > 0 with Ψ(R^W y) ≤ Ψ(y) − ε for all large y. The (β, γ) = (0, 0) cases hold for every W.

*Proof by four families:*
- **(β, γ) ≠ 0: pure halving windows.** Take y = 2^W·v with v a periodic base-9 string of N blocks. The window is W halvings, so S₂ is *exactly* unchanged (α drops out), log₂ drops by exactly W, and S₉ and B₉ change by N·(fixed slope vector) + O(1). The slope is exact because multiplying a periodic string by 2^W runs a finite carry automaton, so its per-block output becomes periodic. Each slope was checked constant at two offsets. For each W ≤ 12, the slope vectors from all base-9 patterns of period ≤ 3 plus 800 of period 4 **positively span the plane**. That was checked exactly: every angular gap between consecutive directions is below π, by integer cross products. So every direction (β, γ) ≠ 0 has a family with ΔΨ ≥ cN − W → +∞. For example, at W = 12 three patterns suffice: (1,0,5,2) with slope (−192, −12), (0,8,3,1) with (−144, −12), and (7,3,8,4) with (168, 12), per 12 blocks.
- **β = γ = 0, α > 0:** y = 8·2^j·(4ᵏ − 1)/3 + 3 with j = 2W + 6. Then S₂(y) = k + 2, the first step is L, and S₂(R^w y) = 2k + 1 for **every** w = 1 … W (L, then H, H, then S steps that only multiply the high part by 3, which the lemma covers). So ΔΨ ≥ α(k − 1) − O(W) → +∞. Checked for W ≤ 12 and k up to 200.
- **β = γ = 0, α < 0:** y = 2ᴺ − 1. One L′ step lands on 9·2^(N−3), with S₂ = 2, and then come halvings. ΔΨ ≥ |α|(N − 2) − W → +∞.
- **α = β = γ = 0:** y = 2ᴹ − 5 runs long steps on ghost −5, and log₂ grows by log₂(9/8) per step. ∎

**E1.2e LP on a finite range (MEASURED).** I maximised ε subject to Ψ(R^W y) ≤ Ψ(y) − ε for every y ∈ [16, 2¹⁶), with |α|, |β|, |γ| ≤ 50:

| W | 1 | 2 | 3 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|---|
| best ε | −0.221 | −0.425 | −0.605 | −0.693 | −1.020 | −0.718 | −0.572 |

**Infeasible on the finite range already**, for every window tried. The best weights are tiny, about (0.1, 0, −0.1), and they still lose.

**So the verdict: no surviving LP potential. Instead, a proved Digit-Sum No-Go, built on the exact Doubling Lemma.** What's worth keeping is your speed limit. S₂ recharges at most geometrically, so **from a seed of weight s it takes at least log₂(N/s) steps to reach weight N**. Every killing family above starts already half-dense. That's a hint that a potential whose window grows like log of the bit length might behave differently from v₂-depth, which needs a window of about one step per bit (Build 270). HEURISTIC, and on the bench.

---

## E2. The #406 forbidden-borrow automaton (`raw/E2.txt`)

### E2.1 The 18 transitions and the growth rate (PROVED)

Running 3v − v = 2v column by column, the transitions that output e = 2 get deleted. The survivors, by borrow state:
- **From b = 0, six of nine pairs survive:** (0,0), (0,2), (1,0), (1,1), (2,1) and (2,2), written as (previous trit, current trit).
- **From b = 1, six of nine survive:** (0,1), (0,2), (1,0), (1,2), (2,0) and (2,1).

The 6×6 transfer matrix on (borrow, previous trit) has **characteristic polynomial x⁴(x − 1)(x − 2)**. Its top eigenvalue is exactly 2, which is the asserted sanity check: doubling is a bijection onto even {0,1}-strings.

### E2.1b The language: each borrow lasts one column (PROVED)

Follow only the reachable states:
- From borrow OFF, a plateau or a step down by 1 is allowed. A step up by 1 is forbidden (it would emit e = 2). The only allowed step up is 0 → 2, and it turns the borrow ON.
- From borrow ON the current trit is 2, so a step up is impossible and a plateau is forbidden. The borrow switches OFF at the very next column.

**Every borrow run has length exactly 1.** That gives the language:

  **2ⁿ ∈ 𝒞₃ ⇔ 2ⁿ⁻¹, written MSB-first with a leading 0, splits into blocks `0` and `0 1…1 2` (a ≥ 0 ones).**

Checked for every v < 3¹² (531,440 values) and every n ≤ 3000. Example: 2⁷ = 11202₃ → 0112 | 02, two blocks, so weight(2⁸) = 4. ✓

For 2ⁿ ∈ 𝒞₃, **B₃(2ⁿ⁻¹) = number of 2s in 2ⁿ⁻¹, and weight(2ⁿ) = 2 × (number of 2s).** The block generating function 1/(1 − z − z²/(1 − z)) has its pole at z = ½, which gives growth 2 again. With the new floor from E3 (weight ≥ 10 for n > 8), **any counterexample needs 2ⁿ⁻¹ to carry at least five 2s, each one an isolated borrow with a 0 directly below it.** One correction to the brief's wording: these aren't "4 distinct borrow runs plus more". Each borrow run has length 1, so the count of runs *is* the count of borrows.

### E2.2 Going k halvings back (PROVED; exact automata)

The set of v with 2ᵏv ∈ 𝒞₃ is recognised by the carry automaton of ×2ᵏ (2ᵏ states). For k = 1 … 6 the growth rate is exactly 2 every time. Only the constant thins: of the 2¹¹ ≈ 2048 scale, the counts of v < 3¹¹ are 2047, 1551, 1035, 1039, 771 and 516. **Going further back never changes the exponent.** This is a re-encoding of the 𝒞₃ condition. It's digit-local (Bucket A), and it doesn't, on its own, constrain where powers of 2 land.

---

## E3. #406 weight 8 with a sumset engine

### E3.0 The "with replacement" insight, and what was actually slow

**Your read is exactly right:** any r-tuple of residues mod L, repeats included, lifts to strictly increasing exponents > k by adding multiples of L. So the reachable free sums are exactly the r-fold sumset rA, A = {3^b mod M : b < L}. **Honest note:** Build 281's `pinsieve281` already counted residue tuples with repeats, and already had a shift-OR sumset for M ≤ 4·10⁷. So "with replacement" matches it by construction, and the cross-check below confirms it. What stalled Build 281 at weight 8 was three other things:
1. It rebuilt the sumset **for every pattern**. But rA doesn't depend on the pattern, only on (primes, J). The new engine builds it **once per modulus** and caches it. Each pattern then costs only a few target lookups.
2. Above 4·10⁷ it fell back to enumerating tuples (L⁴ or L⁵ per target). The new engine uses a **sorted meet-in-the-middle table** of hA (h = ⌈r/2⌉) for any M < 2⁶².
3. Some kills need moduli past 2⁶². The new **two-key engine** stores each sum as (x mod M₁, x mod M₂) with M₁, M₂ < 2⁶¹. It enumerates multisets without deduplication and peels off one free exponent when L is large. That reaches about 2¹²⁰.

Your size estimate holds for the dense path. A shift-OR round on a bitset of a few times 10⁷ entries takes seconds, and all of it is exact boolean arithmetic.

### E3.1 Cross-verification against Build 281 (COMPUTER-ASSISTED; `raw/E3_verify.txt`)

- **All 19 rows of the W6 certificate:** dead in the new engine. Targets, L and M are identical to `pinsieve281` row by row.
- **Full refinement runs at w = 4, 6 and 8 (levels 2, 5 and 6):** 266 (pattern, primes, J) verdicts compared with `pinsieve281`, with **0 mismatches**. w = 6 closes at level 6, as in Build 281.
- **Weight-4 control in the new engine alone:** with J = 8, exactly {1, 2, 5} survives, which is the true 2⁸ = 1 + 3 + 9 + 243. With J = 9, everything dies.
- **Planted solutions:** all 66 weight-6 and 305 weight-8 solutions of c·2ⁿ = 1 + powers of 3 (c < 60,000, n < 34) survive every engine test they fall under (2,968 tests). The engine never kills a true solution.

### E3.2 The weight-8 run (`raw/w8_run_driver.txt`)

A depth-first driver tries automatically generated prime menus at each level. For a target period L it takes every harvested prime with ord_ℓ(3) | L and 3-part of ord_ℓ(2) ≤ k, plus the largest J with 2^(J−2) | L. The prime harvest is every ℓ < 2·10⁶ whose ord_ℓ(2) is 2ᵃ3ᵇ: 71 primes, among them 5, 7, 13, 17, 19, 37, 73, 97, 109, 163, 193, 433, 487, 577, 769, 1297, 1459, 2593, 3889, 17497, 39367, 52489 and 139969. Patterns that don't die get refined one level.

In 19 minutes everything died except **one tail: pattern {1, 2} with five free exponents**, which never died through level 14 with moduli up to 2⁶¹. That's the weight-8 shadow of the true weight-4 solution. 2⁸ = 13 + 3⁵, and 3⁵ = 81 + 81 + 27 + 27 + 27 is the weight-8 anchor 2⁸ = 1 + 3 + 9 + 3·27 + 2·81 (exponents 1, 2, 3, 3, 3, 4, 4). Every prime whose order of 2 has 3-part ≤ 4 sees n ≡ 8, so it sees the target 2ⁿ − 13 ≡ 243.

**Why one separating prime wasn't enough: a cube-root ghost (PROVED, checked).** At level 5 only 487 (ord₂ = 3⁵) separates n from 8. With primes {7, 13, 19, 37, 109, 433, 487} and mod 8 (M ≈ 2⁴⁴), one target survived with residues (3, 165, 327, 328, 328) mod 486. Here's the mechanism. Mod 487, ω = 3¹⁶² ≡ 232 is a primitive cube root of unity, so 1 + ω + ω² ≡ 0. **The three 27s at exponents 3, 3 + 162 and 3 + 324 cancel to 0 mod 487**, while mod every prime with ord₃ | 162 they add to 81 as usual. Five free powers then act like two mod 487, and the sumset gets much easier to hit. The kill needs a second prime whose order of 2 carries 3⁵ or more. **139969** (ord₂ = 5832 = 8·3⁶, ord₃ = 972, so it's usable from level 6) does it.

### E3.3 Theorem W8 and its certificate (COMPUTER-ASSISTED; `raw/W8_cert.txt`, `raw/W8_cert2.txt`)

| level k | pattern E | free | primes | 2-adic J | L |
|---|---|---|---|---|---|
| 2 | ∅ | 7 | 5, 7, 13, 73 | — | 12 |
| 2 | {1} | 6 | 5, 7, 13, 19, 37, 73 | mod 8 | 36 |
| 4 | {2}, {2,3} | 6, 5 | 13, 109, 433, 3889 | — | 81 |
| 4 | {2,4}, {2,3,4} | 5, 4 | 7, 13 | mod 8 | 6 |
| 4 | {1,2,3}, {1,2,4}, {1,2,3,4} | 4, 4, 3 | 13, 109, 433, 3889 | — | 81 |
| 5 | {1,2,5} | 4 | 5, 7, 13, 19, 37, 73 | mod 8 | 36 |
| 6 | {1,2,6} | 4 | 5, 7, 13, 19, 37, 73 | mod 8 | 36 |
| **6** | **{1,2}** (the tail) | **5** | **5, 7, 13, 19, 37, 73, 109, 163, 433, 487, 1297, 3889, 139969** | **mod 16** | **972** (modulus ≈ 2¹⁰⁰) |

**Theorem W8.** No power of 2 equals 1 + seven distinct powers of 3.

**Verification:**
1. **Coverage:** every 7-subset of {1, …, 16} matches exactly one row, so the 12 patterns partition all exponent sets.
2. **Two engines per row.** The 11 small rows were re-run in the sumset engine, and 8 of them also in Build 281's own `pinsieve281` (0 survivors). The three that code can't answer (six or five free exponents with a big modulus) were re-run in the separately built two-key multiset engine (0 survivors). The tail row was run twice in the two-key engine with the primes split between the keys two different ways (0 survivors both times).
3. **Planted-solution control:** there are 874 weight-8 solutions of c·2ⁿ = 1 + seven powers of 3 with c < 4·10⁵ and n < 40. I ran 72 row tests on them, covering **all 12 rows**, and every solution survives the row it falls into. Six of those tests are tail-row cases run through the full 2¹⁰⁰ two-key engine with c ≠ 1. In each one, the engine's witness is the planted exponents themselves. For example, c = 4135, n = 6, exponents (1, 2, 7, 8, 9, 10, 11) gives the witness residues (7, 10, 11, 8, 9).
4. **Brute force:** 2ⁿ ∈ 𝒞₃ only for n = 0, 2, 8 (weights 1, 2, 4) up to n = 3000. The rows need n ≥ J ≤ 4, and smaller n are covered.

Combined with W4, W6 and the parity law (the weight is even), **any 2ⁿ ∈ 𝒞₃ with n > 8 has weight ≥ 10.**

### E3.4 Weight 10 (attempt; MEASURED; `raw/w10_run.txt`)

The same driver at w = 10 kills ∅ (nine free exponents, with 5, 7, 13, 17, 73, 97, 193, 577 and 769, L = 48, modulus ≈ 2⁵³) and {1} (eight free) at level 2. It then **stalls on the {2} tail with eight free exponents** at every level tried. Through level 12 only one of its sub-branches died, {2, 9}. The run hit its 50-minute limit, so the {1, 2} branch was never reached. The reason is structural. Weight-10 anchors live in {2} (for example 2⁶ = 1 + 7·9 with three more terms split off), and separating them 3-adically needs primes like 3889 (ord₃ = 81). But an 8-fold sumset with L ≥ 81 has about C(88, 8) ≈ 6·10¹⁰ elements, which fills every modulus the single-key engine can build. Killing it needs the two-key engine with a peel of two or three exponents. That's on the bench. **Weight 10 is OPEN.**

---

## Lethal-control gauntlet

| Control | Borrow law (P0) | Digit-sum No-Go (E1.2) | Automaton / sieve (E2–E3) |
|---|---|---|---|
| **5x+1** | Base-5 law only on (5x+1)/4. The two letters live in different bases (P0.3). | Densities sit at their random values along the runaway (E1.1). Ψ wasn't run on 5x+1. Only the pure-halving family would carry over, since 5x+1 has a halving letter. The S₂ families use B₃,₂'s L branch. | n/a |
| **Negative 3x+1 cycles −1, −5, −17** | Boundary term stuck at 2 − b (−1 in base 3, −7 in base 9). The law never closes. | They're real cycles. Ψ is undefined on them (no finite digit sums), which is correct. | n/a |
| **B₃** | Both B₃ branches are (3y+1)/4 or y/2, so the base-3 law needs a /2 and gets one only on halving letters. | **Silent:** log₂ alone certifies B₃ (every y ≥ 4 drops on its first return, Build 281). The No-Go uses an L branch, which B₃ lacks. Passes. | n/a |
| **B₃,₂** | The subject: S₉(y) + 5 = 8B₉(y′) on L, S₉(y+1) = 8B₉(y′) on L′. | **Fires** for every (α, β, γ) and W ≤ 12. | n/a |
| **Plain halving** | S₃(y) = 2B₃(y/2) on every step. | **Silent:** S₂ is frozen, so Ψ = log₂ + const certifies. The halving families only fire when β or γ ≠ 0, which is exactly when the potential itself breaks the certificate. Passes. | n/a |
| **Base 4** | — | — | 2ⁿ = 4^(n/2) is a single digit. The automaton is trivial and no sieve is needed. |
| **Base 5** | — | — | Base 5 anchors exist (2⁴ = 1+5+5+5, Build 281). A base-5 version of the sumset engine was **not run**. Still on the bench. |
| **76/5, 251/13** | Boundary term cycles with the digit period and never settles (table in P0.1). | Not positive integers, so Ψ is undefined. | Lifted anchors pass every prime that doesn't see the own places. The cube-root ghost of E3.2 is a new member of this family: a mod-487 coincidence that only a second 3-heavy prime breaks. |

---

## Verdict and Audit 269 placement

### 1. The Master (b − 1) Telescoping Borrow Law

PROVED, three lines. The two cold zeros (bottom and top) are exactly what make the sum telescope. The windowed boundary term b_N − d_(N−1) is 0 for positive integers, 2 − b for negatives, and periodic for rational ghosts, and there's no top in R₀⁺. Specializations: S₉(y) + 5 = 8B₉(y′) (L), S₉(y + 1) = 8B₉(y′) (L′), S₃(x) + [x odd] = 2B₃(Tx), S₃(2ⁿ) = 2B₃(2ⁿ⁻¹). The channel correction in u = y + 7 holds. The law is an identity on all positive integers, so it is the orbit renamed. Its value is the lens: the plateau rule, the exact digit-sum step law, and the #406 language.

### 2. Cross-base digit-sum potentials

**No surviving potential. PROVED: the Cross-Base Digit-Sum No-Go**, built on the **Digit-Sum Doubling Lemma** S₂(3ᶜ(4ᵏ − 1)) = 2k. For the S₂ and log directions it's by hand for every window. For the S₉/B₉ directions it's COMPUTER-ASSISTED (positive spanning) for W ≤ 12. The finite-range LP is infeasible for W = 1 … 10 (MEASURED). The one thing that survives is the S₂ speed limit (PROVED), which forces any S₂ recharge from a sparse seed to take at least log₂(N/s) steps.

### 3. #406

The forbidden-borrow automaton and its block language are PROVED, with growth exactly 2. **Theorem W8 is COMPUTER-ASSISTED, and the weight floor is now ≥ 10.** Weight 10 is OPEN, stalled on the {2} tail with eight free exponents.

### 4. Status, buckets, closure axis

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| (b−1) telescoping borrow law | PROVED | A (digit-local identity) | closed, finite strings only | No: it uses the top cold zero, the cold-feed weld in digit form |
| Windowed boundary term (2 − b on negatives, periodic on ghosts) | PROVED | A + B weld (it reads where the string *ends*) | separates ℤ_(>0) from ℤ_b and R₀⁺ | No: it marks the cell's wall |
| Channel signs in u = y + 7 | PROVED | A | — | No |
| Three closed forms for B_b; gap range [−(b−2)D, (b−2)(D−1)] | PROVED | A | — | No |
| Exact step law S₃(x_{t+1}) − S₃(x_t) = [odd] + Δ | PROVED | A | per step | No |
| P(borrow ON) = ½ by flip symmetry | PROVED | heuristic-model input (random digits) | — | No |
| S₂ speed limit (at most double + 2 per step) | PROVED | A (carries) | per step | No, but it's the one non-recharging fuel found here |
| **Digit-Sum Doubling Lemma** | **PROVED** | A | closed | No |
| **Cross-Base Digit-Sum No-Go** (fixed windows) | **PROVED / COMPUTER-ASSISTED (W ≤ 12 for β, γ)** | meta no-go on a candidate class | — | No: it shuts another door into the cell |
| #406 forbidden-borrow automaton, λ = 2, block language | PROVED | A (regular language) | closed | No |
| k-step back automata (growth stays 2) | PROVED | A | — | No |
| Cube-root ghost (1 + ω + ω² ≡ 0 mod 487) | PROVED | A | closed (a lifted-anchor relative) | No |
| **Theorem W8** | **COMPUTER-ASSISTED** | **D, bounded description** | closed (finite certificate for all n) | **No** |
| w = 10 | OPEN ({2} tail, 8 free) | — | — | — |
| B₃,₂ convergence / infinite relay | OPEN (unchanged) | — | aperiodic | **This is still the empty cell** |

### 5. Standing benchmarks

| Benchmark | Before | After Build 282 |
|---|---|---|
| Collatz loop floor | 10,781,274 ups | unchanged |
| #406 unconditional count | ≤ 2N^(log₃2) | unchanged |
| **#406 weight floor** | ≥ 8 (Build 281) | **≥ 10 (new, COMPUTER-ASSISTED)** |
| B₃,₂ convergence range | 2³² | unchanged |
| Fixed-window potential classes ruled out on B₃,₂ | any finite set of 2-adic ghost depths (Build 281) | **+ any (log, S₂, S₉, B₉) combination** |
| Wall break | — | **No** |

---

## Corrections recorded

1. The header attached the two u-frame channel formulas to the wrong ghosts. The in-line correction holds: ghost −5 ↔ u ≡ 2, (9u − 2)/8. Ghost −9 ↔ u ≡ 6, (9u + 2)/8.
2. "B_b = sum of lengths of maximal weakly-increasing runs" counts every digit. The right rule is up-entered plateaus only.
3. The borrow alone isn't a 2-state memoryless chain. The switching probabilities are 5/9 (base 3) and 17/27 (base 9), not 1/3 and 4/9. The stationary ½ is still right, by flip symmetry.
4. "Unique (qx+1)/2 map with q − 1 = 2" is unique trivially. The real asymmetry is that both letters of 3x+1 share the base.
5. In #406, "at least 4 distinct borrow runs" should read "at least 4 borrows, each a run of length 1". With W8 it's now at least 5.
6. "With replacement mod L" was already how `pinsieve281` counted. The w = 8 stall came from per-pattern recomputation, tuple enumeration above 4·10⁷, and the need for moduli past 2⁶², not from the counting rule.

## On the bench

1. **Weight 10.** Two-key engine with a two- or three-exponent peel on the {2} tail (eight free), using 3889-family primes. Does the certificate depth grow like log w?
2. **A log-window S₂ potential on B₃,₂.** S₂ can't recharge faster than doubling. Is there a window of about log log y steps over which a combination of S₂ and v₂-depth must fall?
3. **Base-5 sumset sieve** as the still-unrun Base 5 control.
4. **The cube-root ghost family.** Classify every prime ℓ where 3^(ord/3) and 2^(ord/3) are the same cube root of unity, as happens at 487. These are the primes where five-term tails masquerade as two-term ones.
