# Build 353: the 3-adic mirror ring, and the powers of two as an odometer

Folder: `dual32_353/`. The library is `scripts/dual32_lib.py`, the modes are in `scripts/dual32_353.py`, and the degree analysis is in `scripts/degree_structure353.py`. Raw output is in `raw/`, and the write-up is this file.

**Synced from disk first:**
- `skewadic347/` through `skewduality352/`. The brief names `skewseam352/` and `dualbase351/`, which don't exist; the 351 and 352 material is in `adelicskew351/` and `skewduality352/`.
- `walshcoin305/`, `mahlerz321/`, `spectral309/`, `padicsml296/` (the fake exponents), `xray322/UNIVERSAL_SEAM_SPEC.md`, `harness294/` (MASTER_BRIEF up to 345).

Everything here is exact integer or exact fraction arithmetic.

---

## The short version

1. **Your 4-line proof is right, and it's a real theorem (PROVED).** In the 3-adic ring x′ = (2x − τ)/3, the only integers whose digits are all 0 or 1 are **0 and −1**. Positive W strictly decrease and can never reach 0. Negative W ≤ −2 strictly increase and can never pass −2. Both run into the digit 2 and die.
   - I checked every W in [−10⁶, 10⁶]: the survivors are exactly {−1, 0}.
   - Every positive W dies within log_{3/2}W steps, with 0 exceptions.
   - The same box argument settles five other contracting rings in one shot.
   - One honest caveat: **contraction makes the answer finite and computable, not necessarily trivial.** For 3/4 with digits {0, 3}, the integer 1 survives by falling straight into 0.

2. **The mirror is literal: the 3-adic ring is the half tube's map run backward (PROVED).** (2x − e)/3 is the inverse of x ↦ (3x + e)/2. So for every binary word W, the same rational r_W = −C_W/(3ᴸ − 2ᴸ) has 2-adic ceiling-ring word W^∞ and 3-adic word **(reverse W)^∞**. That held for all 32,766 words with L ≤ 14, with 0 failures. No sign flip is needed, just a reversal.
   - The 2-adic ring reads an integer's future, and the 3-adic ring reads its past.
   - Pasts shrink (2/3 < 1), so the {0,1}-past question is closed.
   - Futures grow (3/2 > 1), so the {0,1}-future question (the half tube) is open.
   - **The wall is the direction of time.**

3. **The 2, 6, 18, 54 odometer is an exact triangular bijection (PROVED), with a normal form like 348's (MEASURED).** Write n = r₀ + 2Σa_j3ʲ. Then:
   - trit k of 2ⁿ depends only on n mod 2·3ᵏ;
   - each parent splits into 3 children with 3 different d_k;
   - n mod 2·3ᵏ ↔ (d₀..d_k) is one-to-one onto units. All checked for k ≤ 8.

   Over F₃ the structure is sharp: **d_k = u·a_{k−1} + g_k(r₀, a₀..a_{k−2})**, with u a unit. The top odometer digit enters **linearly** (PROVED). The rest, g_k, has **full degree** 1 + 2(k − 1) = 2k − 1, with a single top monomial r₀a₀²…a_{k−2}² (MEASURED, k ≤ 7). On even n it's 2(k − 1), exactly the number your brief predicted. The 5-adic tower 4, 20, 100, 500 does the same, with full degree 3 + 4(k − 1). This is the exact 3-adic twin of the 2-adic normal form ε_t = b_t ⊕ g_t(lower bits).

4. **The #406 census follows the volume law.** The tree keeps exactly 2ᴷ residues out of 2·3ᴷ at depth K (checked to K = 12). So the record depth among n ≤ X should be about log_{3/2}(X/2). The data:
   - prediction at X = 60,000: 25.4;
   - measured record: **27, at n = 25,458**;
   - the honest all-{0,1} powers 2⁰, 2², 2⁸ appear exactly where they should.

   That's 2.71 output trits per input trit, the #406 analogue of the half tube's 2.41 steps per bit.

**Wall break: No, but a clean new closure.** The contracting side of every {0,1}-digit problem is now closed by hand. The open side is the same problem run forward in time.

---

## P0. The ring and the closure (`raw/P0.txt`)

### P0.1 Construction (PROVED + 0 failures)

**The step.** τ = 2x mod 3 and x′ = (2x − τ)/3.

**Why the prefixes match one-to-one.** Shifting x₀ by 3ᵗδ shifts x_t by 2ᵗδ, so τ_t moves by 2^{t+1}δ mod 3, which is nonzero whenever δ isn't. Checks:
- exhaustive for k ≤ 10;
- decode(encode(x)) = x mod 3⁴⁰ on 5,000 random x;
- ring axioms (both associativities, both commutativities, distributivity, 0, 1, negatives) for the transported ⊕ and ⊗ on 5,000 random triples at depth 40;
- the shift law 3x₁ = 2x₀ − τ₀ on 5,000 integers up to 10³⁰.

**0 failures** in all of them. Zero is 0^∞, and one is T(1) = 2000….

**The series.** x₀ = Σ_{s<n}(τ_s/2)(3/2)ˢ + (3/2)ⁿxₙ. This is exact for n = 60 on 500 random x. The tail (3/2)ⁿxₙ goes to 0 in ℤ₃ (|3ⁿ|₃ = 3⁻ⁿ) and to infinity in ℝ.

### P0.2 The complete integer theorem (PROVED by hand + exhaustive check)

The digit is forced: W ≡ 0 gives τ = 0, W ≡ 2 gives τ = 1, and **W ≡ 1 gives τ = 2, which is death**.

- **Positive W ≥ 1.** W′ = (2W − τ)/3 ≤ 2W/3 < W, and W′ ≥ (2W − 1)/3 ≥ 1/3 > 0, so W′ ≥ 1. A strictly decreasing sequence of positive integers must die. The only way to stop dying is to keep W ≢ 1, and W = 1 itself is ≡ 1. After t steps W_t ≤ (2/3)ᵗW, so death comes by step log_{3/2}W.
- **W = 0** is fixed (0^∞). **W = −1** is fixed: 2(−1) ≡ 1, so τ = 1, and (−2 − 1)/3 = −1 (1^∞).
- **Negative W ≤ −2.** W′ ≤ 2W/3 ≤ −4/3, so W′ ≤ −2. And W′ ≥ (2W − 1)/3 > W because W < −1. So the sequence strictly increases while staying ≤ −2, and it must reach −2. But −2 ≡ 1 mod 3, which is death.

**So {W ∈ ℤ : T(W) ∈ {0,1}^ℕ} = {0, −1}.** Exhaustive check on [−10⁶, 10⁶]: survivors **[−1, 0]**, and positive W dying later than log_{3/2}W: **0**.

**Why this closes and the relay doesn't.** It's all in the real size. Here |x′| ≤ (2|x| + 2)/3, so every orbit enters the box |x| ≤ 2 and stays there. Then a finite check of the box plus its finitely many integer preimages finishes the job. On the 9/8 relay, |y′| ≈ (9/8)|y|, so there's no box and no finite check.

**The general contracting rule (PROVED + checked).** For p < q, every integer orbit enters |x| ≤ (q − 1)/(q − p). So the integer survivors of any digit restriction form a finite computable set. Survivors in [−20000, 20000]:

| p/q | allowed digits | integer survivors |
|---|---|---|
| 2/3 | {0, 1} | −1, 0 |
| 3/4 | {0, 1} | −1, 0 |
| 3/4 | {0, 3} | **−4, −3, 0, 1** |
| 2/5 | {0, 1} | 0 |
| 4/5 | {0, 1, 2} | −2, −1, 0 |
| 3/5 | {0, 2} | −1, 0 |

The 3/4, {0, 3} row matters: 1 ↦ (3 − 3)/4 = 0, so **a positive integer can survive in a contracting ring**, by landing on a fixed point. Contraction makes the question *decidable*. It doesn't automatically make the answer empty.

### P0.3 Periodic words (PROVED + 0 failures)

The periodic point of W^∞ is x = −C′_W/(3ᴸ − 2ᴸ), with C′_W = Σ_j 2^{L−1−j}3ʲτ_j. I checked every word over {0, 1, 2} with L ≤ 10, all 88,572 of them: each periodic point carries its own word. **0 failures.** Signs: 88,562 negative, 10 zero, **0 positive**. The sign law again: periodic ⟹ ≤ 0.

---

## E1. The bridge and the odometer (`raw/E1.txt`, `raw/E1_degree_structure.txt`)

### E1.1 One rational, two places, word reversed (PROVED + 0 failures)

The brief asked for the relation between T_{3/2}(r_W) and T_{2/3}(−r_W). The exact answer is cleaner: **no negation, just reversal**.

Take any binary W of length L and r_W = −C_W/(3ᴸ − 2ᴸ), with C_W = Σ_j 3^{L−1−j}2ʲε_j. Then:
- in ℤ₂, the ceiling ring x ↦ (3x + ε)/2 reads r_W as **W^∞**;
- in ℤ₃, the mirror ring x ↦ (2x − τ)/3 reads the same r_W as **(reverse W)^∞**.

Proof: substitute τ_j = ε_{L−1−j} into C′. That gives C′ = Σ_i 3^{L−1−i}2ⁱε_i = C_W, so the two periodic-point formulas give the same rational. The denominators match too, and 3ᴸ − 2ᴸ is prime to 6 (it's odd, and ≡ −2ᴸ ≢ 0 mod 3). So r_W lies in ℤ₂ ∩ ℤ₃.

Checked on all 32,766 binary words with L ≤ 14: **0 failures** on either side.

**What it means.** (2y − e)/3 = x is the inverse of y = (3x + e)/2. Checked on 20,000 integers: y = ⌈3x/2⌉ has mirror digit x mod 2 and steps back to x. So the mirror ring walks the ceiling orbit backward. A periodic cycle walked backward reads its word reversed. For integers:

- **"all-{0,1} mirror word"** = "x has an infinite integer past under ⌈3x/2⌉". Pasts shrink by 2/3 per step, so this is **closed: {0, −1}**.
- **"half tube"** = "x has an infinite future obeying the tail rule". Futures grow by 3/2 per step, so this is **open**.

The four sample integers in C4 show it: 690773's future word starts 10000000…, a half-tube champion, while its past word 1012… hits a 2 at digit 3.

### E1.2 The exponent odometer (PROVED structure + MEASURED degrees)

Write n = r₀ + 2Σ_{j≥0}a_j3ʲ, with r₀ ∈ {0, 1} and a_j ∈ {0, 1, 2}, and let d_k be trit k of 2ⁿ. For k = 1..8 (periods 6, 18, …, 13122):

- d_k depends only on n mod 2·3ᵏ: **yes** at every k;
- n mod 2·3ᵏ ↔ (d₀..d_k) is one-to-one onto unit residues: **yes**;
- each parent's 3 children (a_{k−1} = 0, 1, 2) carry 3 different d_k: **yes**.

**Why the top digit enters linearly (PROVED).** Raising a_{k−1} by s adds 2·3^{k−1}s to n. Now 2^{2·3^{k−1}} = 4^{3^{k−1}} ≡ 1 + c·3ᵏ mod 3^{k+1}, with c ≢ 0 (4 = 1 + 3, and each cubing adds exactly one factor of 3). So 2ⁿ gets multiplied by (1 + c·3ᵏ)ˢ ≡ 1 + sc·3ᵏ, and d_k shifts by s·c·d₀. That's linear in a_{k−1}, with the unit coefficient c·d₀.

**The degree over F₃.** Interpolated exactly on all 2·3ᵏ points:

| k | deg d_k | per-variable top exponents (r₀; a₀ … a_{k−1}) | single top monomial | at r₀ = 0 |
|---|---|---|---|---|
| 1 | 2 | 1; 1 | r₀a₀ | 1 |
| 2 | 3 | 1; 2, 1 | r₀a₀² | 2 |
| 3 | 5 | 1; 2, 2, 1 | r₀a₀²a₁² | 4 |
| 5 | 9 | 1; 2, 2, 2, 2, 1 | r₀a₀²…a₃² | 8 |
| 7 | 13 | 1; 2, …, 2, 1 | r₀a₀²…a₅² | 12 |
| 8 | 15 | — | — | 14 |

So **d_k = u·a_{k−1} + g_k(r₀, a₀..a_{k−2})**, and g_k has the **largest possible degree**, 1 + 2(k − 1), every time. Every lower digit appears squared in a unique top monomial.

- On even n (the half that matters for the {0,1}-trit set, since d₀ = 1 forces r₀ = 0), the degree is 2(k − 1), which is your brief's predicted maximum.
- **5-adic control (C3a):** d_k = u·a_{k−1} + g_k with deg g_k = 3 + 4(k − 1), again full, single top monomial r₀³a₀⁴…a_{k−2}⁴, for k ≤ 4.

This is the 3-adic twin of the 2-adic normal form (348: ε_t = b_t ⊕ g_t, with g_t of full degree on 3x+1). **Both towers are "one fresh linear digit plus a maximally tangled function of the past."** That's precisely why every digit is steerable (the linear part) and why no low-degree shortcut predicts the digits (the tangled part).

### E1.3 The powers-of-two census in odometer form (COMPUTER-ASSISTED + MEASURED)

- **Tree volume:** at depth K, exactly **2ᴷ** of the 2·3ᴷ residues n have d₀..d_K ∈ {0, 1}. Checked K = 1..12. d₀ = 1 forces n even, then 2 of 3 children survive per level.
- **Records:** the record depths (leading {0, 1} trits of 2ⁿ) for n ≤ 60,000 are (1, 0), (4, 1), (6, 3), (18, 4), (20, 7), (24, 10), (72, 11), (186, 13), (332, 15), (1134, 21), **(25458, 27)**, with all-{0,1} powers at **n = 0, 2, 8** only.
- **Prediction from volume:** X·(1/2)(2/3)ᴷ = 1 gives K = log_{3/2}(X/2) = 25.4 at X = 60,000. The measured 27 sits right on it.

In 350's language, n has about log₃n odometer digits of tape and survives about log_{3/2}n trits. That's a ratio of log 3/log(3/2) = **2.71 trits per tape trit**, the #406 counterpart of the half tube's 2.41 steps per bit.

---

## E2. Cross-transducer comparison

| | #406 odometer | B₃,₂ relay | 3/2 half tube | 3-adic mirror |
|---|---|---|---|---|
| place | ℤ₃ (output), exponent in (ℤ/2) × ℤ₃ | ℤ₂ | ℤ₂ | ℤ₃ |
| step | n ↦ n + 2·3ᵏ (odometer carry) | y ↦ (9y + e)/8 | x ↦ ⌈3x/2⌉ | x ↦ (2x − τ)/3 |
| real direction | 2ⁿ grows | expands, 9/8 | expands, 3/2 | **contracts, 2/3** |
| kept per level | 2 of 3 | 2 of 8 | ≈ 3/2 of 2 | 2 of 3 |
| new digit, normal form | u·a_{k−1} + g_k, g_k full degree (this build) | 1 fresh bit + carry function (305, 350) | b_t ⊕ g_t, deg g_t = t − 1 (348) | — (contracting: no growth to tangle) |
| ghosts | fake exponents n̂(K) ∈ ℤ₃ for every K in the {0,1}-trit set (296, C3b) | −5, −9 | −9/19, 0, … in [−1/2, 0] | 0, −1 |
| integer status | open (#406) | open | open | **PROVED: {0, −1}** |
| record law | log_{3/2} n trits, 2.71 per tape trit | κ = 1/2 (350) | 2.41 steps per bit (321, 350) | dies by log_{3/2}W |

The only closed column is the contracting one, and the proof is two inequalities. Every open column expands in the reals. **The half tube is literally the mirror ring run forward in time.** The relay should have a mirror of its own: the inverse step y ↦ (8y − e)/9 divides by 9, so it lives naturally on ℤ₃ and contracts. (305's base-(8/9) digit recursion is not that mirror. It still multiplies by 9/8 and stays open.)

---

## Controls (`raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`)

- **C1 (2/4 on ℤ₄):** 2 is not a unit mod 4. Only digits {0, 2} ever appear, and the chart hits 8, 32, 64 of 64, 1024, 4096 words at k = 3, 5, 6. No bijection, no ring.
- **C2 (full alphabet {0,1,2}):** 2001 of 2001 integers in [−1000, 1000] survive, because nothing is excluded.
- **C3a (5-adic tower 4, 20, 100, 500):** the same three structural facts hold for k ≤ 4. The degree is 4, 7, 11, 15, which is full (3 + 4(k − 1)) plus the linear top digit. The {0,1}-slice keeps exactly 2ᵏ residues, so 2 of 5 per level.
- **C3b (fake exponents, 296):** 300 random K from the {0,1}-trit set, 30 trits each, with K ≡ 1 mod 3. **Every one** has an exponent n̂ mod 2·3³⁰ with 2^n̂ ≡ K (asserted). The smallest found was 5.8·10¹¹, against a range of 4.1·10¹⁴. The honest cases K = 1, 4, 256 give n̂ = 0, 2, 8 exactly. The 3-adic place is blind; only size picks out the real ones.
- **C3c (planted solutions):** I picked a random n_p, a random {0,1}-trit K*, and c = K*·2^{−n_p} mod 3⁴⁰. The search over n ≤ 200,000 returns **exactly [n_p]** in 3 of 3 trials (expected random hits: 0.02). The search finds what's there and nothing else.
- **C4 (future vs past words):** for x = 1, 5, 53, 690773, the 2-adic future word and the 3-adic past word are listed side by side. Every past dies at digit 0, 3, 4 or 3.
- **Harness:** `blindspot_harness.py --selftest` → **SELFTEST PASSED**.

---

## Audit 269 table (Build 353)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | M_2/3 ring on ℤ₃ (bijection, axioms, shift law, series); complete integer theorem {0, −1}; general contracting-ring finiteness; periodic points ≤ 0; **r_W has word W^∞ in ℤ₂ and (rev W)^∞ in ℤ₃**; odometer bijection and linear top digit (all PROVED, 0 failures) |
| **B** (heights and size) | the closure is a pure size argument: \|x′\| ≤ (2\|x\| + 2)/3; the open problems are its time-reversal |
| **C** (statistics) | 2ᴷ of 2·3ᴷ tree volume; record depth ≈ log_{3/2}(n/2) (27 vs 25.4 predicted) |
| **D** (finite window) | F₃ degrees full to k = 8, F₅ to k = 4; #406 census to n = 60,000 (COMPUTER-ASSISTED) |
| **Closure axis** | contracting rings closed by hand (six examples, one with a positive survivor); C1 collapse; C2 everything survives |
| **Empty cell** | **Still empty for the expanding problems.** New in this build: the contracting mirror of the half tube is *closed*, so the empty cell sits exactly on the forward-time side. |

## Standing benchmarks after 353

| Benchmark | Before | Now |
|---|---|---|
| 3-adic skew ring | — | **built; {0,1}-integers = {0, −1}, PROVED** |
| Half tube ↔ 3-adic | — | **same rational, word reversed; mirror = backward ceiling map** |
| Contracting rings | — | **always finite and computable; not always empty (3/4, {0,3} has 1)** |
| #406 digit structure | carry automaton (309) | **d_k = unit·a_{k−1} + full-degree g_k (F₃, k ≤ 8; F₅, k ≤ 4)** |
| #406 record law | — | **≈ log_{3/2}(n/2) trits (27 at n = 25,458)** |
| Wall break | No | **No; closed on the contracting side** |

## What I'd weld next

- **Half tube with a past and a future.** An integer in the half tube for t steps has a 2-adic future word. Its 3-adic past word dies within log_{3/2}x steps. Glue them into one bi-infinite word ε_{−P}…ε_{−1}|ε₀ε₁… and ask what the half-tube condition says about the *past* digits. If the tail rule constrains how the past died, survivors might be counted from both ends at once.
- **The relay's own mirror.** Run the relay backward: y ↦ (8y − e)/9 with e ∈ {5, 9}, which needs 9 | 8y − e and so lives on ℤ₃. It contracts by 8/9, so the P0.2 box argument applies. Compute exactly which integers have an infinite relay *past*. It should come out finite, giving a second closed mirror next to the open forward relay.
- **Degree with the linear digit removed.** Strip u·a_{k−1} from d_k and study g_k alone. It has full degree with a single top monomial, so its top coefficient is a clean invariant. Track that coefficient's value (±1 in F₃) across k and see whether it follows a rule, the way 348 tracked top coefficients to t = 24.
