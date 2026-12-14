# Build 308: Cantor generating functions, multi-bit #406, and the exponential Hankel matrix

Folder: `mahlerfunc308/`. Scripts are `scripts/multibit406.c` (the C scanner) and `scripts/mahlerfunc308.py` (modes `P0`, `VERIFY`, `HANKEL`, `W2`). Outputs are in `raw/`.

Synced from disk:
- Build 305's base-(8/9) equivalence: −(y₀+5)/4 has only digits 0 and 1;
- Build 306's census: only n = 0, 2, 8 up to 10¹¹;
- Build 307's report.

## The short version

1. **Your two-bit and three-bit cousins of #406 behave exactly like #406 itself: a short burst of small solutions, then nothing (COMPUTER-ASSISTED).**
   - **2ⁱ + 2ʲ ∈ C₃:** exactly **9 solutions** for all 0 ≤ i < j ≤ **100,000** (5·10⁹ pairs, 19 s of C). The largest is **2⁸ + 2¹¹ = 2304 = 10011100₃**. After j = 11 there are 99,989 empty levels.
   - **2ⁱ + 2ʲ + 2ᵏ ∈ C₃:** exactly **39 solutions** for all k ≤ **5,000** (2·10¹⁰ triples, 74 s). The largest is **2⁸ + 2¹⁴ + 2¹⁹ = 540928**.
   - **The base-5 control is sparser still:** 4 pairs (last 2⁴ + 2¹⁴) and 6 triples (last 2⁰ + 2⁴ + 2¹⁴).
   - Your chance count nails the totals. It predicts 2.95, 10.1 and 34.8 for binary weights 1, 2 and 3, against 3, 9 and 39 found. And it predicts essentially 0 beyond the scan ranges.
2. **The weight-2 classification is pushed to astronomically far, though not to forever.** 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ has **only** 2+8 = 1+9, 4+8 = 3+9 and 4+32 = 9+27, for every j below **10¹⁵³¹** (COMPUTER-ASSISTED).
   - Two lemmas are PROVED: i ∈ {1, 2}, and a = 0 or a = 1 + v₃(j − i). Together they force 2ʲ and 3ᵇ to land within 3j of each other.
   - A continued-fraction size argument then turns that into a statement about log₂3. I checked that statement against 2,998 exact partial quotients.
   - Your four-line sketch has one broken step: "a = 1 only" fails at 4 + 32 = 9 + 27, which has a = 2. The 3-adic lemma (B) below is the right replacement.
   - Going all the way to infinity needs a permanent lower bound on |2ʲ − 3ᵇ|. That is OPEN by anything elementary.
3. **Generating functions and Hankel matrices restate #406 but don't grip it.**
   - The Hadamard product M₃ ⊙ P₂ being a polynomial *is* #406, renamed.
   - The exponential Hankel matrix H⁽³⁾ has rank 9, and all its support sits inside the 12×12 corner. Finite rank is just the census again.
   - The base-4 matrix H⁽⁴⁾ is **full rank 41**, not rank 3: you forgot that its even diagonal is zero.
   - The classical Hankel determinants of the C₃ indicator are nonzero at every size n ≤ 100. That's what you'd expect from a non-rational series, and it carries no 2-into-3 information.

---

## P0. Premise checks (`raw/P0.txt`)

### P0.1 Your chance count (PROVED convergence, MEASURED fit)

Each extra binary digit adds log_b 2 base-b digits. Each of those lands in {0, 1} with chance 2/b. So the per-bit survival factor is x = (2/b)^(log_b 2):
- base 3: **x = 0.774 = 2^−0.369**
- base 5: **x = 0.674 = 2^−0.569**

The count of weight-w binary numbers with N bits is about C(N, w). Then Σ_N C(N, w)·x^N = x^w/(1 − x)^(w+1) is finite for **every** w, so the chance model predicts finitely many solutions at each fixed binary weight.

Expected totals (top bit n, digit count n·log_b 2 + 1):

| binary weight w | base 3 expected | base 3 found | base 5 expected | base 5 found |
|---|---|---|---|---|
| 1 (#406 itself) | 2.95 | 3 (n = 0, 2, 8) | 1.23 | 1 (n = 0) |
| 2 | 10.13 | **9** | 2.54 | **4** |
| 3 | 34.75 | **39** | 5.24 | **6** |
| 4 | 119.2 | — | 10.8 | — |

- The expected number beyond j = 100,000 (pairs) or k = 5,000 (triples) is 0 to machine precision.
- **Base 4** (PROVED, trivial): any sum of distinct powers 4^a has base-4 digits {0, 1}, so every binary weight has infinitely many solutions. A base-4 check up to j ≤ 40 found 210 pairs, exactly C(21, 2), all with i and j even.

### P0.2 The base-(8/9) series and its family resemblance to M₃

- Z = Σ σ_j·8ʲ·9^−(j+1). The all-0 string gives Z = 0 (y₀ = −5). The all-1 string gives Z = 1 (y₀ = −9), both mod 2⁶⁴ and as a real geometric series (PROVED).
- **The digit set is self-similar.** Peeling off the first digit gives K = {0, 1/9} + (8/9)·K.
- That has the same shape as C₃ = {0, 1} + 3·C₃, which is exactly the functional equation **M₃(z) = (1 + z)·M₃(z³)**. I checked it coefficientwise below 3⁸, and Π(1 + z^(3^k)) is the 0/1 indicator of C₃.
- The difference: the relay set is a *scaling* copy (× 8/9 on numbers), while C₃'s equation is a *power* map (z ↦ z³) on the generating variable. The relay's 2-adic set has no power-series generating function of the same kind, because its "exponents" are not integers.
- P₂(z) = z + P₂(z²) holds trivially.

**The Hadamard product is a tautology (PROVED).** (M₃ ⊙ P₂)(z) = Σ_{2ⁿ ∈ C₃} z^(2ⁿ). Asking for it to equal z + z⁴ + z²⁵⁶ is #406 word for word. In base 4, (M₄ ⊙ P₂)(z) = Σ z^(4^k) obeys H(z) = z + H(z⁴): a genuine ×4 equation with infinitely many terms. The coupling between ×2 and ×3 is the whole problem. The Hadamard product just hides it under a new name and adds no equation of its own.

---

## E1. The multi-bit census (`raw/E1_*.txt`, `raw/E1_verify.txt`)

### How the scanner works

- **Stage 1.** A 43 MB table marks the residues mod 3¹⁶ whose 16 digits are all 0 or 1 (49 MB mod 5¹¹ for base 5). The inner loop is one 32-bit add and one table read.
- **Stage 2.** Survivors are re-tested mod 3³⁹ in 64-bit arithmetic.
- **Stage 3.** Then mod 3⁷⁹ in 128-bit arithmetic.
- The filter is one-sided: a true solution has {0, 1} low digits at every stage, so it always survives.
- Every stage-3 survivor was then expanded **exactly** in Python big integers. There were zero false positives at stage 3.

| scan | pairs or triples | stage 1 / 2 / 3 survivors | exact solutions | largest | cpu |
|---|---|---|---|---|---|
| 2ⁱ + 2ʲ, base 3, j ≤ 100,000 | 5.0·10⁹ | 8,557,812 / 801 / 9 | **9** | **2⁸ + 2¹¹** | 18.7 s |
| 2ⁱ + 2ʲ + 2ᵏ, base 3, k ≤ 5,000 | 2.1·10¹⁰ | 29,728,137 / 2,631 / 39 | **39** | **2⁸ + 2¹⁴ + 2¹⁹** | 73.9 s |
| 2ⁱ + 2ʲ, base 5, j ≤ 25,000 | 3.1·10⁸ | 14,250 / 4 / 4 | **4** | 2⁴ + 2¹⁴ = 16400 = 1011100₅ | 1.0 s |
| 2ⁱ + 2ʲ + 2ᵏ, base 5, k ≤ 1,500 | 5.6·10⁸ | 22,933 / 6 / 6 | **6** | 2⁰ + 2⁴ + 2¹⁴ | 1.9 s |

**The complete two-bit catalog in base 3** (j ≤ 100,000):

| X | base 3 | ternary weight |
|---|---|---|
| 2⁰ + 2¹ = 3 | 10 | 1 |
| 2⁰ + 2³ = 9 | 100 | 1 |
| 2¹ + 2³ = 10 | 101 | 2 |
| 2² + 2³ = 12 | 110 | 2 |
| 2² + 2⁵ = 36 | 1100 | 2 |
| 2³ + 2⁵ = 40 | 1111 | 4 |
| 2⁸ + 2⁹ = 768 | 1001110 | 4 |
| 2⁵ + 2¹⁰ = 1056 | 1110010 | 4 |
| 2⁸ + 2¹¹ = 2304 | 10011100 | 4 |

Notice how often 2⁸ = 256 shows up: in 768, 2304 and 7 of the 39 triples. The lone #406 survivor seeds the multi-bit survivors. It's the same "ghost" flavor as Build 302: a near-solution with small exponents gets reused.

**The three-bit catalog** has 39 solutions; the full list is in `raw/E1_verify.txt`. They thin out the way the chance model predicts. The top bits are 3–6 (7 solutions), 8–11 (14), 13–14 (3), 16 (8), 18 (6) and 19 (1). Then there is nothing from 20 to 5,000.

**The gaps, MEASURED.** Pairs stop at j = 11, triples at k = 19, and #406 at n = 8. The chance model's "last solution" scales like (weight)·(a constant), consistent with 8, 11, 19.

---

## E2. Hankel matrices and the weight-2 classification

### E2.1 The exponential Hankel matrix H⁽ᵇ⁾ᵢⱼ = 1[2ⁱ + 2ʲ ∈ C_b], 0 ≤ i, j ≤ 40 (`raw/E2_hankel.txt`)

| b | ones | diagonal ones (#406 itself) | support | rank over ℚ | det | rank over F₂ |
|---|---|---|---|---|---|---|
| 3 | 20 | i = 1, 7 (2², 2⁸) | inside 0…11 | 9 | 0 | 9 |
| 4 | 440 | every odd i | everywhere | **41 (full)** | **20** | 40 |
| 5 | 8 | none | inside 0…14 | 6 | 0 | 6 |

**You were right that the diagonal is #406 itself.** H⁽³⁾ᵢᵢ = 1[2^(i+1) ∈ C₃], and it lights up exactly at i = 1 and i = 7. The i = −1 entry (2⁰) falls off the index range.

**Base 4 (PROVED).** Off the diagonal, the ones sit exactly at (even, even). On the diagonal, they sit exactly at odd i.
- So the matrix splits into an even block J − I (21×21: ones everywhere except a zero diagonal) and an odd block I (20×20).
- J − I has eigenvalues 20 and −1, so it is invertible over ℚ: rank 41, and the determinant works out to 20.
- Over F₂, the all-ones vector is in the kernel (21 is odd), so the rank is 40.
- The "rank 3" guess treats the even block as rank-1 J and forgets that 2ⁱ + 2ⁱ = 2·4^(i/2) is *not* in C₄.

**What finite rank means here.** H⁽³⁾ being "compactly supported" over all i, j is exactly the statement that the two-bit catalog is finite, plus #406 on the diagonal. So the rank is a census in matrix form: it adds no leverage. Over j ≤ 100,000 the support never leaves the 12×12 corner (COMPUTER-ASSISTED, from the scan).

**The classical Hankel determinants det(c_(i+j)), c_m = 1[m ∈ C_b], n ≤ 100** (exact, fraction-free elimination):
- **b = 3:** nonzero at all 100 sizes. They start 1, −1, −2, 2, 1, −1, −2, −4, 16, −16, …, and |det| reaches 2·10¹⁵.
- **b = 4:** nonzero at only 8 of the 100 sizes, and always ±1.
- **b = 5:** nonzero at 24 sizes, with |det| ≤ 112.

These describe the single digit set. A rational series would have its determinants vanish from some size on, and C₃'s never do. But all three bases have the same kind of self-similar series, and none of this looks at powers of 2. So no property of these determinants can separate #406 from its base-4 twin. That's the lethal base-4 control, exactly as you set it up. **MEASURED, bucket C.**

### E2.2 Weight-2 classification: 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ (`raw/E2_weight2.txt`)

**Weight 1 first (PROVED).** 2ⁱ + 2ʲ = 3ᵃ forces i = 0 (the right side is odd). So 1 + 2ʲ = 3ᵃ, that is 3ᵃ − 1 = 2ʲ.
- a odd: 3ᵃ ≡ 3 mod 8, so 3ᵃ − 1 ≡ 2 mod 8, so j = 1 (the solution 3).
- a even: 3ᵃ − 1 = (3^(a/2) − 1)(3^(a/2) + 1) is two powers of 2 that differ by 2, so they are 2 and 4, giving 9.
- So the weight-1 solutions are exactly 3 and 9.

**Lemma A (PROVED).** With c = b − a:
- v₂(3ᵃ(1 + 3ᶜ)) = v₂(1 + 3ᶜ), and since 3ᶜ ≡ 1 or 3 mod 8, that is 1 when c is even and 2 when c is odd;
- v₂(2ⁱ(1 + 2^(j−i))) = i.

**So i ∈ {1, 2}.** The small exponent on the binary side is pinned.

**Lemma B (PROVED).** Put m = j − i.
- If a ≥ 1, then 3 divides 1 + 2ᵐ, so m is odd.
- Write 2 = 3 − 1. Then (3 − 1)ᵐ + 1 = 3m − C(m,2)·9 + … carries exactly 3^(1 + v₃(m)): each factor of 3 in m buys exactly one more 3. This was checked for every odd m < 2000.
- So **a = 0, or a = 1 + v₃(m), and then 3^(a−1) ≤ m.**

**Consequence (PROVED).** 2ʲ − 3ᵇ = 3ᵃ − 2ⁱ, and |3ᵃ − 2ⁱ| ≤ max(3, 3ᵃ) ≤ 3j. Two huge powers have to land within 3j of each other.

**Lemma C (PROVED: sizes plus continued fractions).** Suppose b ≥ 7.
- Then |log₂3 − j/b| ≤ 2·|δ|/(3ᵇ·b·ln 2) ≤ 18/3ᵇ, and this is < 1/(2b²).
- A fraction that close to a number must be one of its continued-fraction convergents p_n/q_n, with q_n ≤ b.
- Every convergent satisfies |log₂3 − p_n/q_n| > 1/(q_n(q_n + q_(n+1))).
- So **q_(n+1) > 3^(q_n)/(18·q_n) − q_n**: the next denominator would have to be absurdly large.
- For q_n ∈ {1, 2, 5}, the only small cases where that inequality isn't automatic, q_(n+1) ≤ 12. Then 1/(q_n(q_n + q_(n+1))) ≥ 1/85 > 18/3⁷, so they are excluded too.

**Computation (COMPUTER-ASSISTED).** I computed log₂3 to 6,000 and to 8,000 digits and kept the **2,998 partial quotients** on which the two agree. They start 1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, …, and the largest is 4,878. The convergent denominators reach a **1,532-digit q_N**. None of them has the absurd successor Lemma C demands. An exhaustive search over b < 40 handles b ≤ 6.

> **Theorem (COMPUTER-ASSISTED).** For all b < q_N (≈ 10¹⁵³¹, so j < 10¹⁵³¹), the only solutions of 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ are 2 + 8 = 1 + 9, 4 + 8 = 3 + 9 and 4 + 32 = 9 + 27.

**What's OPEN.** Going all the way to infinity needs a guarantee that log₂3 never has a partial quotient as big as about 3^q at its q-th denominator. That is a permanent lower bound on |2ʲ − 3ᵇ|. Nothing elementary gives it.

Note the structure: weight 2 is a *near collision* of 2ʲ and 3ᵇ, while #406 at weight w has w terms to share the blame. So the higher weights should be harder, not easier. For the weight-3 and weight-4 rows (ternary weight of the *pair* solutions) the scan is the only tool here.

**The four-line sketch, repaired.** "Since i ≤ 2 … a = 1 only" breaks at 4 + 32 = 36 = 9 + 27, where a = 2 because v₃(m = 3) = 1. Lemma B is the correct version: a is tied to the 3-adic size of j − i, not fixed. That's why the closure needs Lemma C and isn't four lines long.

---

## Controls

| control | result |
|---|---|
| Base 4 | infinitely many at every binary weight (PROVED); H⁽⁴⁾ is full rank; M₄ ⊙ P₂ obeys a real ×4 equation |
| Base 5 {0, 1} | 4 pairs and 6 triples, then nothing to 25,000 / 1,500; chance predicts 2.5 and 5.2 |
| #406 itself (w = 1) | scanner returns exactly n = 0, 2, 8 for n ≤ 100,000 (sanity) |
| Ghosts −5, −9 | Z = 0 and Z = 1: the constant digit strings, the fixed points of K = {0, 1/9} + (8/9)K |
| Scanner one-sidedness | every exact solution was found at stage 1 and survived all three stages; 0 stage-3 false positives |

## Audit 269 placement

| finding | tag | bucket | closure axis | touches the empty cell? |
|---|---|---|---|---|
| Chance sum finite for every binary weight; base 4 infinite | PROVED | C (heuristic count) | multi-bit census | No |
| 2ⁱ + 2ʲ ∈ C₃: 9 solutions for j ≤ 10⁵, largest 2⁸ + 2¹¹ | COMPUTER-ASSISTED | D | multi-bit census | No |
| 2ⁱ + 2ʲ + 2ᵏ ∈ C₃: 39 solutions for k ≤ 5000, largest 2⁸ + 2¹⁴ + 2¹⁹ | COMPUTER-ASSISTED | D | multi-bit census | No |
| Weight-1 pairs: only 3 and 9 | PROVED | A | weight slices | No |
| Weight-2 pairs: i ∈ {1,2}, a = 0 or 1 + v₃(j−i) | PROVED | A | weight slices | No |
| Weight-2 pairs: only (1,3), (2,3), (2,5) for j < 10¹⁵³¹ | COMPUTER-ASSISTED | A/D | weight slices | No |
| Weight-2 pairs for all j | OPEN (needs a permanent lower bound on \|2ʲ − 3ᵇ\|) | — | — | No |
| M₃ ⊙ P₂ polynomial ⟺ #406 | PROVED tautology | C | — | No |
| H⁽³⁾ rank 9 with 12×12 support; H⁽⁴⁾ full rank 41 | COMPUTER-ASSISTED / PROVED | C | — | No |
| Classical Hankel dets of C_b nonzero (b = 3) | MEASURED | C (base-4 control kills it) | — | No |
| Base-(8/9) digit set self-similar like C₃ | PROVED | A (bridge) | — | No |

## Standing benchmarks after 308

- #406: only n = 0, 2, 8 up to 10¹¹ (Build 306).
- Two-bit #406: 9 solutions, nothing above j = 11 up to 100,000. Three-bit: 39 solutions, nothing above k = 19 up to 5,000.
- Weight-2 identity 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ: closed below 10¹⁵³¹, with three solutions.
- The ×2/×3 coupling is still the whole problem. Generating-function repackaging (Hadamard products, Hankel ranks) restates it without adding an equation.
