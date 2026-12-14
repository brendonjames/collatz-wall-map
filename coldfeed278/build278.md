# Build 278: The cold-feed slice, post-seam coalescence, and block equidistribution of E_(r+g)

**Bottom line.**

1. **The cold-feed slice is a fate table, and its degree never collapses (E1, PROVED + COMPUTER-ASSISTED).** Pinning every bit above L to 0 doesn't create a new object. It *is* the parity of T^t evaluated on the integers 0 … 2^(L+1) − 1. Once every seed in the box has reached its loop, the slice freezes into a period-2 flicker, b̃(x) = 1 ⊕ χ(x) ⊕ (t mod 2), where χ(x) is the parity of the arrival time at 1. The brief's χ ⊕ t is off by one complement. That arrival-parity bit is a coin flip (P(χ = 1) = 0.497 to 0.528) and has degree L or L + 1 on every box from L = 4 to 14, so **single-bit degree is pinned at the ceiling forever**. It reads the same on 5x+1, on the warm feed, on both ghost feeds and on B₃. Only the wire collapses (to 0 at t = L + 1). **Bucket D, killed by B₃.**
2. **Coalescence starts at step 1 and the seam is invisible to it (E2, PROVED for t = 1, 2; MEASURED after).** Two seeds merge in one step exactly when they are {x, 3x + 1} with x odd. That covers both 4m+1 ↔ 12m+4 *and* 4m+3 ↔ 12m+10, so the first-step merge rate is **1/6, not 1/12** (5x+1: 1/10, not 1/20). The image fractions are 5/6 after one step and 3/4 after two (5x+1: 9/10 and 17/20; wire: 1/2, 1/4). There is no plateau and no cliff. At the seam the image shrinks by 0.94 per step, the same as on either side of it. 3x+1 ends at 3 words, B₃ at 4, the warm feed at 15 = 1 + 3 + 11 (one word per phase of the −1, −5, −17 loops), and 5x+1 keeps about 56% of the box.
3. **Bench #2 is closed in the limit: the (2/3)^g law is now a theorem for every fixed g (E3, PROVED from scratch).**
   - The block identity is exact. Frequencies divisible by 3^g cancel identically, as the brief said.
   - The new ingredient is a bound on the primitive multiplicative sums over the Cantor set: **max over 3 ∤ h of |F_s(h)|/|E_s| ≤ √(2/3)·(3/4)^(⌊s/2⌋/2)**. The engine: above the halfway trit, multiplying by a unit is the same as adding, so the top half of the digits turns into an additive digit product, and a square-root averaging step plus an exact energy count finish it.
   - Result: **| |E_(r+g) ∩ [0, P_r)| − 2^(r−1)(2/3)^g | ≤ 2^(r+g−1)·√(2/3)·(3/4)^(⌊(r+1)/2⌋/2)·(1 + (r+g−1) ln 3)**, so |E_(r+g) ∩ [0, P_r)|/|E_r| → (2/3)^g for every fixed g. The bound holds uniformly while g ≤ 0.065 r.
   - **Honest size:** the proved rate is 0.931 per level, but the measured rate is 0.793 (random would be 0.707). The bound only beats the main term from r ≈ 85 (g = 1). It's a real theorem with a useless constant in the range we can compute. It's **Bucket C**: it reads magnitudes, and #406 needs g ≈ 0.63n − r, far outside g ≤ 0.065 r.
4. **Lethal controls:** the proof needs |D|² > base (4 > 3). For base 5 with digits {0,1} it fails (4 < 5). Base 4 has nothing to act on, because 2 isn't a unit.

**Standing wall:** loop floor **10,781,274 ups**, #406 bound **2N^(log₃2)**. Both unchanged. **Not a wall break.**

Folder: `coldfeed278/`. Script: `scripts/coldfeed278.py`, run as `python3 -I scripts/coldfeed278.py <P0|E1|E2|E3|CTRL|ALL>` (needs numpy; about 40 s for ALL, mostly E2.4). Output: `raw/P0.txt`, `raw/E1.txt`, `raw/E2.txt`, `raw/E3.txt`, `raw/CTRL.txt`, and `raw/all278.txt`. Every `assert` in the script is a checked claim.

Status tags: **PROVED** (argument written out here), **COMPUTER-ASSISTED** (argument plus exhaustive exact computation), **MEASURED** (numbers, no proof), **CONDITIONAL** (on a named input), **HEURISTIC** (a model).

Arithmetic: the dynamics are exact integers, and rational feeds run on numerators (y = N/d iterates as N → N/2 or (3N + d)/2). E3's counts are exact. The frequency sums are float FFTs, cross-checked three ways: by a direct compensated sum at every reported maximum (agreement < 10⁻⁹), by an exact transform in F_q with q ≡ 1 mod P_R (R ≤ 8), and by the identity holding to < 10⁻¹².

Vocabulary, mapped once to the brief's words, with no names attached:
- **Frequency expansion** = the brief's discrete Fourier inversion.
- **Multiplicative character** = the brief's Dirichlet character.
- **Additive digit product** = the brief's Riesz product.
- **Energy count** = sum of squared magnitudes over all frequencies equals (modulus) × (set size).
- **Square-root averaging** = Σ|a_i| ≤ √(count · Σ|a_i|²).
- **Linear-mask correlation** = the brief's Walsh correlation.
- **Collision entropy H₂** = −log₂ Σ p_w².

Conventions:
- T(x) = x/2 for even x and (3x + 1)/2 for odd x.
- B₃ is the Build 235 state machine: after a 3x+1-type step, the next odd step is (y + 1)/2.
- The box is B = [0, N), N = 2^(L+1).
- P_r = 2·3^(r−1), and E_r is as in Build 276, with trits LSB-first.

---

## P0. Premise checks

| # | Brief's claim | Status |
|---|---|---|
| 1 | Once the whole box sits in {1, 2}, b̃_(L,t) = χ_∞(x) ⊕ (t mod 2) | **Right mechanism, wrong sign.** T^t(x) = 1 iff t ≡ τ(x) (mod 2), so **b̃ = 1 ⊕ χ ⊕ (t mod 2)** on x ≥ 1, and b̃(0) = 0. Asserted at t = 300 for L = 6, 8, 10. Also asserted: b̃ at 300 equals b̃ at 298 and is the complement of b̃ at 299 on x ≥ 1. The box's last arrival is at t* = 70, 75, 91, 115, 165, 194 for L = 4, 6, 8, 10, 12, 14. |
| 1b | Degree stays near L forever because of arrival parity | **Confirmed.** deg χ ∈ {L, L+1} for L = 4…14 (table in E1.3). The flicker b̃ has degree L at one parity of t and L + 1 at the other, or both L + 1. **deg = L + 1 exactly when the Hamming weight is odd (PROVED):** the top coefficient of the algebraic normal form is the XOR of all 2^(L+1) values. Asserted on every row. |
| 1c | Only the 2-step image collapses to 3 (`00`, `01`, `10`) | **Confirmed for 3x+1:** the final window image is exactly 3. **Not for B₃:** it ends at 4, because B₃ has a second terminal loop (row 5). |
| 2 | The four tail slices give completely distinct post-seam dynamics | **Not at the seam step itself.** For t ≤ L all four slices are identical (PROVED: b_t reads bits 0…t only; asserted). At t = L + 1 each slice equals **cold ⊕ (its tail bit x_(L+1))** (PROVED by the flip identity b(x + 2^(L+1)) = 1 − b(x); asserted at L = 8). The warm slice is the exact complement, the 76/5 slice is an exact copy (its bit 9 is 0), and the 251/13 slice is the complement. Distinct dynamics start at t = L + 2. After that, no two slices agree at more than 1 of 120 post-seam steps. |
| 2b | Halving collapses to 0 at t = L + 1 | **Confirmed** (asserted to t = 16L). |
| 2c | Attractors of the four slices (L = 8) | Cold: {0} and {1, 2}. Warm: −1, the −5 loop and the −17 loop (189 / 157 / 166 seeds). The 76/5 feed: five loops of the numerator map N → (3N+5)/2, with 76/5's own loop catching 186 seeds. The 251/13 feed: nine loops of N → (3N+13)/2, with 251/13's own loop catching 5 seeds. 76/5 is a 5-cycle of T, and 251/13 is an **8-cycle** (251, 383, 581, 878, 439, 665, 1004, 502 over 13). |
| 3 | Block-discrepancy identity | **Confirmed exactly** (PROVED in E3.1; checked in F_q for r + g ≤ 8 and in floats, error < 10⁻¹², for all nine (r, g) cases). |
| 3b | The kernel mass Σ_(3^g∤h) \|S(h)\|/P_R ≪ g log 3 | **Wrong.** It grows with the **total** level, like log P_R: it is 2.1 at (r, g) = (4, 1) and 6.0 at (12, 2), and the proved ceiling is 1 + (R − 1) ln 3 (E3.3). This doesn't hurt the argument, since the character sums decay exponentially and the kernel grows only linearly in R. |
| 4 | T(4m+1) = T(12m+4) gives image ≤ 11/12 at t = 1 | **True but only half the merges.** T(4m+3) = 6m+5 = T(12m+10) too. Every odd x merges with 3x+1. The image at t = 1 is **5/6** (PROVED, E2.1). For 5x+1 it is 9/10, not 19/20. |
| 4b | Seeds merged at t = 1 share their whole future | **True (PROVED):** T(a) = T(b) forces T^t(a) = T^t(b) for all t ≥ 1. |
| 5 | B₃ runs into the 1 ↔ 2 loop | **Incomplete. B₃ has a second terminal 2-cycle, (3, cooled) ↔ (5, hot), with parities 1, 1.** It catches **62–63% of all seeds** (L = 6…14, E1.3). Check: 3 is odd in the cooled state, so it goes to (9 + 1)/2 = 5, now hot. 5 is odd in the hot state, so it goes to (5 + 1)/2 = 3, cooled again. Volume 4 §3's "into the 1 ↔ 2 loop" is true for 27 but not in general. |
| 6 | The image stays near 2^(L+1) until a cliff near 4.8L | **Wrong.** The image falls from t = 1 (5/6, 3/4, 5/8, …), stands at about 0.22 to 0.29 of the box at the seam, and never has a cliff (E2.3). |
| 7 | F_R is a Riesz product | **No, as the brief suspected.** It is a multiplicative character sum over the Cantor set. But E3's proof shows an additive digit product hiding inside it: the top half of the digits. |
| 8 | Build 260 lives in `riesz260/` | **It's `twinlab260/`.** Its level tower and its primitive maxima (0.303 at s = 6, 0.133 at s = 10, 0.049 at s = 14) are re-derived from scratch here and match to 3 decimals. |
| 9 | Standing benchmarks | Unchanged: 10,781,274 ups (Build 118) and 2N^(log₃2) (Build 268). |

---

## E1. The cold-feed slice is the fate table

### E1.0 What the slice is (PROVED)

b_t(x₀, …, x_t) is T^t(x) mod 2, where x is the 2-adic number with those bits. Setting bits L+1 … t to 0 makes x the ordinary integer Σ x_i 2^i < 2^(L+1). So

  **b̃_(L,t)(x) = T^t(x) mod 2 for the integer x in the box,**

and the warm feed is T^t(x − 2^(L+1)) mod 2 on the negative integers [−2^(L+1), 0). The ghost feeds are T^t on the rationals y = a + (τ − (τ mod 2^(L+1))), all with the ghost's denominator. Every statement about these slices is a statement about T on a finite list of specific numbers. That's the definition of Bucket D. Below I check whether anything *uniform in L* comes out anyway.

### E1.1 The phase lock (PROVED + COMPUTER-ASSISTED)

**Theorem 1.1.** Let t* = max τ(x) over 1 ≤ x < 2^(L+1). For every t ≥ t*, b̃_(L,t)(x) = 1 ⊕ χ(x) ⊕ (t mod 2) on x ≥ 1, where χ = τ mod 2, and b̃(0) = 0. In particular b̃ has period exactly 2 in t from t* on, and deg b̃ = L + 1 iff its weight is odd.

*Proof.* After arrival the orbit alternates 1, 2, 1, 2, …, so T^t(x) is odd iff t − τ(x) is even. The ANF top coefficient is ⊕_x f(x) (the transform's last entry sums all values), so it is 1 iff the weight is odd. ∎

**COMPUTER-ASSISTED (exhaustive, L = 4…14):** deg χ ∈ {L, L+1}, and P(χ = 1) runs 0.4784 to 0.5276, drifting toward ½. The monomial count stays close to 2^L (17 of 16 at L = 4, 16,375 of 16,384 at L = 14), the count expected of a random function. The eventual period starts at t = 114 for L = 10, matching t* = 115.

### E1.2 Degree across the seam, all machines (COMPUTER-ASSISTED)

From `raw/E1.txt`, L = 12, entries are degree / linear-mask correlation:

| machine | t = L | L+1 | L+2 | 2L | 4L | 8L | 16L | 25L |
|---|---|---|---|---|---|---|---|---|
| halving | 1 / 1.000 | **0** | 0 | 0 | 0 | 0 | 0 | 0 |
| B₃ | 11 / .137 | 12 / .134 | 12 / .149 | 13 / .199 | 12 / .124 | 12 / .124 | 12 / .124 | 12 / .124 |
| 3x+1 | 12 / .092 | 13 / .085 | 13 / .069 | 13 / .078 | 13 / .137 | 12 / .091 | 13 / .077 | 13 / .077 |
| 5x+1 | 12 / .059 | 13 / .049 | 12 / .045 | 13 / .042 | 13 / .045 | 13 / .048 | 13 / .064 | 13 / .054 |
| warm 3x+1 | 12 / .092 | 13 / .085 | 12 / .095 | 13 / .073 | 13 / .076 | 13 / .060 | 12 / .059 | 12 / .067 |
| 76/5 feed | 12 / .092 | 13 / .085 | 13 / .069 | 12 / .100 | 12 / .182 | 12 / .181 | 12 / .243 | 13 / .097 |
| 251/13 feed | 12 / .092 | 13 / .085 | 12 / .095 | 12 / .083 | 13 / .113 | 12 / .108 | 13 / .102 | 13 / .102 |

(Here "0" means identically zero.) L = 8 and L = 10 look the same (`raw/E1.txt`). Over all t in (L, 25L] at L = 10, every non-wire machine stays at degree 10 or 11. **The degree never collapses** on any machine except the wire, and nothing separates 3x+1 from 5x+1, the negative cycles, the ghost feeds or the provably convergent B₃. The linear-mask correlations order the machines the way Build 277 found (5x+1 flattest), which reads scrambling, not fate.

### E1.3 Arrival phase for B₃

B₃ splits between its two terminal loops: 37–38% of the box ends in {1, 2} and 62–63% in {3, 5} (L = 6…14). On the {1, 2} part the phase bit is again a coin flip (0.48 to 0.54), and its degree is L or L + 1. On {3, 5} the slice is constant 1, since both loop states are odd. The flicker still has degree L to L + 1 at both time parities. **B₃ reproduces every feature of the 3x+1 phase lock, so the phase lock carries no Collatz-specific information.**

**Verdict E1:** single-bit algebra on the cold slice is a random-looking arrival-time parity, frozen at the ceiling. It's a fate restatement (Bucket D) dressed in maximal degree.

---

## E2. Coalescence: kinematic merges vs attractor collapse

### E2.1 The merge rule and the first two steps (PROVED; brute force asserted for L = 3…16)

**Lemma 2.1 (merge rule).** For a ≠ b, T(a) = T(b) iff {a, b} = {x, 3x + 1} with x odd.

*Proof.* T(a) = T(b) = y with a ≠ b forces one of them odd and one even, since each branch is injective. The even one is 2y, and the odd one x satisfies 3x + 1 = 2y. ∎ (5x+1: {x, 5x+1}.)

**Theorem 2.2 (first two steps).** Let N = 2^(L+1), B = [0, N), and O(X) = ⌊(X+1)/2⌋, the number of odd integers in [1, X].
- |T(B)| = N − O(⌊(N−2)/3⌋).
- T(B) = [0, N/2) ∪ {y ≡ 2 (mod 3) : y ≤ 3N/2 − 1}.
- |T²(B)| = |T(B)| − O(⌊(N/2 − 2)/3⌋).

So |T(B)|/N → 5/6 and |T²(B)|/N → 3/4.

*Proof.* At step 1, the merges are the odd x with 3x + 1 < N. The image is the halves of the evens, [0, N/2), together with (3x+1)/2 = 3k + 2 for odd x = 2k + 1 < N. At step 2, a merge needs an odd s and 3s + 1 both in T(B). Since 3s + 1 ≡ 1 (mod 3), it can't be in the upper part, so we need 3s + 1 < N/2. Limits: 1 − 1/6, then ½ + ⅓ − 1/12. ∎

For 5x+1 the same argument gives 9/10 and 17/20 (formula asserted). For halving the map is exactly 2-to-1: ½ and ¼ (asserted). B₃ has **no** merges at step 1, because the state bit separates x from 3x + 1. Its step-2 and step-3 fractions are 5/6 and 2/3 (COMPUTER-ASSISTED, L ≤ 16, converging like 2^(−L)).

| L | 3x+1: t=1, 2, 3 | 5x+1: t=1, 2, 3 | B₃: t=1, 2, 3 | halving |
|---|---|---|---|---|
| 8 | .83398 .75195 .62695 | .90039 .85156 .82617 | 1 .83398 .66797 | .5 .25 |
| 16 | .83334 .75001 .62501 | .90000 .85001 .82500 | 1 .83334 .66667 | .5 .25 |

### E2.2 No seam event (MEASURED)

Two measures of the image:
- **True image** |T^t(B)|. It never increases, since T^(t+1)(B) = T(T^t(B)) (PROVED).
- **Window image** I(L, t) = |Im Φ_(L,t,L+4)|, which counts T^t(x) mod 2^(L+4), because an m-letter parity word and a residue mod 2^m determine each other.

At L = 12:

| | I(t)/N at t = L−1, L, L+1, L+2, L+3 | I(L+1)/I(L) | increases over t ≤ 16L | final words |
|---|---|---|---|---|
| 3x+1 | .266 .250 .235 .220 .207 | 0.940 | 0 | **3** |
| B₃ | .116 .094 .077 .063 .052 | 0.823 | 0 | **4** |
| 5x+1 | .700 .688 .681 .675 .666 | 0.989 | 72 | 4577 (true image 4753) |
| halving | | 0.500 | 0 | 1 |
| warm 3x+1 | .267 .250 .234 .221 .208 | 0.938 | 0 | **15 = 1 + 3 + 11** |
| 76/5 feed | .393 .368 .346 .325 .307 | 0.941 | 0 | 60 |

Box-free profile (N = 2^21, `raw/E2.txt` E2.4): the 3x+1 image fraction runs 0.833, 0.750, 0.625, 0.521, 0.448, … 0.149 at t = 21. The step ratio climbs smoothly, 0.90 → 0.95, with no feature at any particular t. The seam ratio 0.94 at L = 12 is just the box-free ratio at t ≈ 13. 5x+1's step ratio climbs to 0.994, and its image levels off near 0.56–0.58 of the box. The window image of 5x+1 can increase, because values grow past the window and fold mod 2^(L+4). That's a window artifact, not dynamics.

Collision entropy H₂ tells the same story. At L = 14 and t = 16L: 3x+1 is at 1.00 bit (the two phases), warm at 2.70, the 76/5 feed at 2.57, and 5x+1 at 11.83 of 15.

**Kinematic merges vs global collapse.** Local merging ({x, 3x+1}) is present on every machine, even fastest on the wire (½ per step), and on 5x+1. What separates 3x+1 and B₃ from 5x+1 is only *where the image ends*: a handful of loop phases against a positive fraction of the box. That endpoint is the fate census itself. **Bucket D.** Inside it, 3x+1 and B₃ are indistinguishable, so it doesn't even separate Collatz from a machine whose convergence is already a two-line proof.

---

## E3. Block equidistribution of E_(r+g): Bench #2

Notation: R = r + g. F_R(h) = Σ_(n ∈ E_R) e(hn/P_R) and S(h) = Σ_(0 ≤ n < P_r) e(hn/P_R).

### E3.1 The identity (PROVED; asserted)

Count with the frequency expansion of the two indicator functions:

  |E_R ∩ [0, P_r)| = (1/P_R) Σ_h F_R(h)·conj(S(h)).

- **h = 0** gives |E_R|·P_r/P_R = 2^(R−1)/3^g = 2^(r−1)(2/3)^g.
- **h = 3^g k with k ≢ 0 (mod P_r):** e(hn/P_R) = e(kn/P_r), and summing a non-trivial frequency over a full period gives S(h) = 0 exactly.

So

  **Δ(r, g) = (1/P_R) Σ_(3^g ∤ h) F_R(h)·conj(S(h)).**

The brief's identity is right, verified exactly in F_q for R ≤ 8 and in floats to 10⁻¹² for r = 4, 5, 6 and g = 1, 2, 3.

### E3.2 The level tower (PROVED, re-derived from Build 260)

If v = v₃(h), then e(hn/P_R) depends only on n mod P_(R−v), and each element of E_(R−v) has exactly 2^v lifts in E_R (two-of-three lifting). Hence |F_R(h)|/|E_R| = |F_(R−v)(h/3^v)|/|E_(R−v)|. Here 3^g ∤ h means v ≤ g − 1, so these frequencies live at levels s = R − v ∈ [r + 1, R], the deepest rungs, as the brief said. Write

  **M_s = max over 3 ∤ h of |F_s(h)|/|E_s|.**

Then max over 3^g ∤ h of |F_R(h)|/|E_R| = max over s ∈ [r+1, R] of M_s.

### E3.3 The primitive bound (PROVED from scratch; every step also checked numerically)

**Setup.** Every n ∈ E_s is even, because 2^n ≡ 1 (mod 3) is forced by a bottom trit of 1. Write n = 2j. Then e(hn/P_s) = e(hj/3^(s−1)) = χ(4^j), where χ is a multiplicative character on U = {x ≡ 1 (mod 3)} mod 3^s. That group is cyclic of order 3^(s−1), generated by 4. For 3 ∤ h, χ has order 3^(s−1), so **χ is faithful: it's 1 only at x = 1.** The map n ↦ 2^n mod 3^s carries E_s onto

  C_s = {x = 1 + Σ_(i=1)^(s−1) ε_i 3^i : ε_i ∈ {0, 1}},

so F_s(h) = Σ_(x ∈ C_s) χ(x).

**Step 1: split the digits.** Take m = ⌊s/2⌋ and k + 1 = s − m ≥ m. Write x = A + 3^(k+1)B, with A ∈ C_(k+1) (the bottom k + 1 trits) and B ∈ D_m (any m-trit number with digits in {0, 1}). Then x = A·(1 + 3^(k+1)·B·A⁻¹), with A⁻¹ taken mod 3^m.

**Step 2: above the halfway trit, multiplying is adding (Lemma 3.1).** Because 2(k + 1) ≥ s,

  (1 + 3^(k+1)w)(1 + 3^(k+1)w′) = 1 + 3^(k+1)(w + w′) + 3^(2k+2)ww′ ≡ 1 + 3^(k+1)(w + w′) (mod 3^s).

So w ↦ ψ(w) = χ(1 + 3^(k+1)w) is an additive character of ℤ/3^m. It's the restriction of the faithful χ to a subgroup of order 3^m, so it's faithful too: ψ(w) = e(βw/3^m) with 3 ∤ β. Hence

  F_s(h) = Σ_(A) χ(A) · G_m(β·A⁻¹),

where G_m(b) = Σ_(B ∈ D_m) e(bB/3^m) = Π_(i<m) (1 + e(b·3^i/3^m)) is the additive digit product. (Asserted numerically for s = 4…12 and h ∈ {1, 2, 4, 5, 7}: β is a unit, ψ is additive, and the decomposition reproduces F_s to 10⁻⁷.)

**Step 3: energy count over units (Lemma 3.2).**
- Over all b mod 3^m, Σ|G_m(b)|² = 3^m·2^m, because the 2^m elements of D_m are distinct mod 3^m.
- On multiples b = 3b′, the top digit drops out, so G_m(3b′) = 2·G_(m−1)(b′). Those terms total 4·6^(m−1).
- So **Σ over units of |G_m(b)|² = 2·6^(m−1)** (asserted m = 1…8).

**Step 4: square-root averaging.** The values βA⁻¹ mod 3^m depend only on A mod 3^m. Since k + 1 ≥ m, each residue in C_m comes from exactly 2^(k+1−m) values of A, and distinct residues give distinct units βA⁻¹. So

  |F_s(h)| ≤ Σ_A |G_m(βA⁻¹)| ≤ √(2^k · 2^(k+1−m) · 2·6^(m−1)).

Divide by |E_s| = 2^(k+m):

  **M_s ≤ √(2/3)·(3/4)^(m/2), with m = ⌊s/2⌋.** ∎

The bound is asserted against the exact M_s for s = 2…16.

| s | M_s (exact to 12 places) | proved bound | κ = −log₃M_s / s |
|---|---|---|---|
| 2 | 0.500000000000 | 0.707 | 0.316 |
| 6 | 0.303362680020 | 0.530 | 0.181 |
| 10 | 0.133446698408 | 0.398 | 0.183 |
| 14 | 0.049262304974 | 0.298 | 0.196 |
| 16 | 0.031513426284 | 0.258 | 0.197 |

The fit for s ≥ 6 is M_s ≈ 1.32 × **0.793^s**. The proved rate is (3/4)^(1/4) = **0.931**, and random cancellation would give 2^(−1/2) = 0.707 (times a log). So the truth sits between the proof and the random model, about where a random set with a slow log factor would be. **No coherent spikes:** the 0.5 spike Build 260 saw lives at an imprimitive frequency (order 3), which the block sum discards.

### E3.4 The kernel (PROVED)

|S(h)| = |sin(πhP_r/P_R)| / |sin(πh/P_R)| ≤ 1/(2‖h/P_R‖), using sin(πu) ≥ 2u on [0, ½]. Summing over h gives

  (1/P_R) Σ_(h≠0) |S(h)| ≤ H_(⌊P_R/2⌋) ≤ 1 + (R−1) ln 3.

Measured, it is 0.6 to 0.7 of (2/π) ln P_R (E3.3 of the raw file).

### E3.5 Theorem (PROVED): block equidistribution for every fixed g

For all r, g ≥ 1:

  **| |E_(r+g) ∩ [0, P_r)| − 2^(r−1)(2/3)^g | ≤ 2^(r+g−1) · √(2/3) · (3/4)^(⌊(r+1)/2⌋/2) · (1 + (r+g−1) ln 3).**

Hence **P(offset ≥ g) = |E_(r+g) ∩ [0, P_r)| / |E_r| → (2/3)^g as r → ∞, for every fixed g.** The error is o of the main term whenever g ≤ c·r with c < ln(4/3)/(4 ln 3) ≈ 0.0655.

*Proof.* Combine E3.1, E3.2, E3.3 (the bound is non-increasing in s, so the worst level is s = r + 1) and E3.4. ∎

This promotes Build 276 §E2.3 / Volume 4 §5.4's MEASURED (2/3)^g row to **PROVED in the limit**. It's the first all-level statement about the aperiodic part of the survivor tree that isn't a census.

**How strong is it in practice?** Not at all, in the computable range.

| r (exact rows, g = 1) | 9 | 11 | 13 | 14 | 15 |
|---|---|---|---|---|---|
| \|Δ\|/\|E_r\| measured | 0.0065 | 0.0016 | 0.0004 | 0.0008 | 0.0010 |
| bound with measured M_s | 2.91 | 1.99 | 1.51 | 1.35 | 1.10 |
| proved bound | 8.66 | 9.01 | 9.12 | 9.77 | 9.03 |

The proved bound first certifies half the main term at **r ≥ 85, 103, 121, 139, 155** for g = 1…5. Even the measured M_s, run through this crude max-times-kernel step, is still above 1 at r = 15. The real discrepancies are 10³ times smaller: they cancel across frequencies, which a max-times-mass bound can't see.

**A bias worth knowing (COMPUTER-ASSISTED):** the three solutions 0, 2, 8 lie in E_R at every level, and all of them sit in block 0. So block 0 carries a permanent excess of about 3(1 − (2/3)^g) survivors. That's why every small-r Δ is positive.

**What it doesn't do.** An integer solution n > 8 needs offset g = L(n) − r ≈ 0.63n − r with n < P_r, so g is exponentially larger than r. The theorem stops at g ≈ 0.065r. And it's a magnitude bound (energy count plus square-root averaging), which is **Bucket C** by construction: it can reach "almost all" and "in proportion", never a pointwise statement about the window [9, 1.585m].

---

## Lethal-control gauntlet

| Control | What happened | Verdict |
|---|---|---|
| **Plain halving** | The slice is identically 0 from t = L + 1. The image halves exactly at every step and ends at 1 word. | **The only degree collapse in the build belongs to the wire.** Any "post-seam collapse" invariant measures this, not Collatz. Kills E1's degree question. |
| **B₃** | The same phase lock (deg L to L+1 forever), the same smooth coalescence, and a final image of 4 words. It has a second terminal loop {3, 5}, holding 62% of seeds. | **Indistinguishable from 3x+1** on every E1/E2 instrument. Bucket D. |
| **5x+1** | Degree L to L+1 throughout. Kinematic merges are present (1/10 of the box at step 1). The image levels off near 56–58% of the box. | Separates only by *ending somewhere else*, which is the fate itself. |
| **Negative cycles −1, −5, −17** (warm feed) | At t = L + 1 the slice is the exact complement of the cold slice. Distinct from L + 2 on. The final image is 15 = 1 + 3 + 11 words, one per loop phase. The slice has eventual period 33 in t, from t ≈ 10L. | The sign enters only through the feed bits. Every instrument is sign-blind given the feed. Bucket A on the slice, D on the fate. |
| **Ghost feeds 76/5, 251/13** | At t = L + 1 each is a copy or the complement of the cold slice, set by its tail bit (at L = 8: copy for 76/5, complement for 251/13). They end in 5 and 9 loops of the numerator maps (3N + 5)/2 and (3N + 13)/2. Final window images at L = 12, t = 16L: 60 (76/5) and 21 (251/13, one script call outside the raw run). | Same story: the closed loops are visible only as a census. |
| **Base 4 #406** | 2 isn't a unit. The bottom s base-4 digits of 2^n are {0, 1} for every even n and every odd n ≥ 2s + 1 (listed for s ≤ 6), so survival tends to 1. There are no multiplicative characters and no level tower. | **Passed.** E3's machinery needs 2 to be a unit, and here it has nothing to act on. |
| **Base 5 #406, digits {0, 1}** | 2 is a primitive root mod 5^s. Measured primitive maximum: 0.81, 0.80, 0.76, 0.69, 0.69, 0.61, 0.52 for s = 2…8. The proof's energy count gives ratio² ≈ (5/4)^m, which grows. | **The proof fails here, as it should.** The engine needs **\|D\|² > base**: the top-half digit product must be denser than the square root of the modulus. Base 3 with {0, 1} passes because 4 > 3. |
| **Base 5, digits {0, 1, 2}** | Measured 0.37 → 0.052 for s = 2…8. The count passes (9 > 5). | Two residue classes mod 5 are needed (digit 0 can be 1 or 2). The two-coset version isn't written out here. Expected to go through, so tagged HEURISTIC. |

---

## Verdict and Audit 269 placement

| Finding | Status | Bucket | Closure axis |
|---|---|---|---|
| Cold-feed slice = T^t mod 2 on the box's integers; warm/ghost slices = T^t on negative integers / rationals | **PROVED** | D (by definition) | — |
| Slices agree for t ≤ L; at t = L+1 they differ by exactly the tail bit (complement or copy) | **PROVED** + asserted | A | — |
| Phase lock b̃ = 1 ⊕ χ ⊕ t from t*; brief's χ ⊕ t corrected; deg = L+1 ⇔ odd weight | **PROVED** | D | Closed (rides the {1,2} loop) |
| deg χ ∈ {L, L+1}, P(χ=1) → ½, L = 4…14 | COMPUTER-ASSISTED + MEASURED | D | — |
| Degree never collapses on any non-wire machine, t ≤ 25L | COMPUTER-ASSISTED (L = 8, 10, 12) | D (killed by B₃, halving) | — |
| B₃ has a second terminal loop (3, cooled) ↔ (5, hot), ~62% of seeds | **PROVED** (loop) + MEASURED (share) | — (correction) | Closed |
| Merge rule {x, 3x+1}; image 5/6, 3/4 (5x+1: 9/10, 17/20); brief's 1/12 → 1/6 | **PROVED** + asserted L ≤ 16 | A (holds on negatives, any odd multiplier) | — |
| No seam event in the image; the box-free ratio climbs smoothly 0.90 → 0.95 | MEASURED | C | — |
| Final images: 3 (3x+1), 4 (B₃), 15 (warm), ≈ 0.56N (5x+1) | COMPUTER-ASSISTED | D (fate census) | Closed vs open, as a census |
| Block-discrepancy identity (3^g ∣ h modes vanish identically) | **PROVED** + exact check | — (tool) | — |
| Kernel mass grows like log P_R, not g log 3 | **PROVED** bound + MEASURED | — (correction) | — |
| **Primitive character bound M_s ≤ √(2/3)(3/4)^(⌊s/2⌋/2)** | **PROVED** + asserted s ≤ 16 | **C** (energy + averaging) | Aperiodic side |
| **Block equidistribution: \|E_(r+g)∩[0,P_r)\|/\|E_r\| → (2/3)^g for every fixed g; uniform for g ≤ 0.065r** | **PROVED** | **C** | **Aperiodic side, distributional** |
| Measured decay M_s ≈ 0.793^s, against proved 0.931^s and random 0.707^s | MEASURED | C | — |
| Engine criterion \|D\|² > base; base 5 {0,1} fails; base 4 has no characters | **PROVED** (count) + MEASURED | — (control) | — |

**Is the cold-feed slice an Empty-Cell invariant?** No. It's a Bucket-D fate restatement. Its single-bit algebra is pinned at the random ceiling by the arrival-time parity, and its multi-letter image just counts loop phases at the end. Neither feature has a seam event, and B₃ copies both.

**What E3 establishes for Bench #2.** The even-spreading statement Volume 4 §7.6 asked for is now proved for every fixed g, with an explicit exponential rate. That makes the (2/3)^g law a theorem in the limit. It's an honest Bucket-C result. It reads magnitudes of character sums, beats the main term only from r ≈ 85, and reaches offsets g ≤ 0.065r, while a solution needs g ≈ 0.63n. The gap between "proportion of survivors" and "no survivor in a tiny window" is the same pointwise-versus-average wall as Builds 259–260.

## Standing wall

- Loop floor: **unchanged at 10,781,274 ups** (Build 118). Nothing here touches a loop census.
- #406: **unchanged at 2N^(log₃2)** (Build 268). E3 controls proportions, not the window.
- Wall break: **no.**

---

## On the bench

1. **Sharpen the primitive rate.** The proof splits once at the halfway trit. Splitting again inside the bottom half (where multiplication is only "almost" addition, with a quadratic correction 3^(2k+2)ww′) might push the rate from 0.931 toward the measured 0.793. A rate below (2/3)^(1/2) ≈ 0.816 would make the uniform range g ≤ c·r much wider. It still couldn't reach g ≈ 0.63n.
2. **Use cancellation across frequencies.** The real Δ is 10³ times smaller than max × kernel mass. Bounding Σ F_R(h) conj S(h) directly, for example by pairing h with −h or by the second-moment count over h, is where the constant is being lost.
3. **The two-coset version for base 5 {0, 1, 2}** to promote that control row from HEURISTIC.
4. **B₃'s second loop.** The {3, 5} basin holds a stable 62% share. Is that share an exact limit, given by a finite automaton on the low bits?
