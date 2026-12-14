# Build 406: bundling buys a constant, never a base. For every fixed bundle depth j, in both groupings, the grouped t-diagonal grows at exactly √288 (PROVED), so grouped pairing can't beat 0.89969 per trit, and 372's 16.69 / 16.07 / 15.65 are finite-k transients. The one-third-period inverse sum does have square-root cancellation (PROVED), but the pair entry is a weighted sum of 4^(k−1) of them, not one

Folder: `groupgram406/` (`scripts/`, `raw/`, this file). Setting as in 372, m = 1 fibers: A_t = A0 + 3t (0 ≤ t < T = 3^(k−1)), N = 3^(2k−1), a = A_t⁻¹ mod N, h = 2⁻¹,

  V_t(B0) = e(α a B0 / N − α h a² B0² / 3^(k−1)) · G′_t,  G′_t = Π_{i<k−1} (1 + e(3^i u/3^k)),  u = α a mod 3^k,

B0 ∈ D_(k−1) (the {0,1}-digit set with k − 1 trits). A grouping with r = k − 1 − j group-trits has 2^r groups of 2^j members, W_t(g) = Σ_{B0∈g} V_t(B0), K_g = W W^H (t × t), D = Σ_t K_g(t,t)² (the grouped t-diagonal), CS_r = Σ_A0 2^r √Tr(K_g²), and the diagonal floor FL = Σ_A0 2^r √D ≤ CS_r. Everything is divided by 12^k as in 372; since √288 / 12 = √2, a quantity growing at √288 has value/√2^(k−1) flat. Per trit = (Λ/32)^(1/6), so √288 ↔ 0.89969 and 16.757 ↔ 0.897791.

**Scripts:**

| Script | What it does |
|---|---|
| `lib406.py` | Factored engine (exact integer phases, float exponentials), groupings, D and Tr. Matches 372's direct phase sum to 5·10⁻¹⁴. |
| `p0inv406.py` | P0.1: exact max of the one-third-period inverse sum over every unit δ (one FFT), k = 2..12, and the proved bound. |
| `p0pair406.py` | P0.2: the j = 1 pair entry, its reduction, and its exact max over every unit α (FFT on the cyclic unit group), k = 3..12. |
| `qmin406.py` | E1 low: certified min of the bundle factor Q_j (branch-and-bound with a rigorous interval cos², plus an `mpmath.iv` spot check). |
| `lam406.py` | E1 top: eigenvalue floor of the top-grouping Gram matrix over every unit μ′ mod 3^r, r ≤ 13 − j. |
| `gram406.c` | E2: full unit sweep (every α < N/2; α and N − α give conjugate V), D, Tr, CS, FL for low/top, j = 1..4. |
| `merge406.py` | Merges sweep ranges. |
| `e2fixed406.py` | E2 at fixed α, k = 3..11, j = 0..4 (j = 0 is 372's CS_BLK). |
| `table406.py` | The E2 table plus the floor and CS_r ≤ CS_BLK checks. |
| `ctrl406.py` | Controls C0–C7. |

**Raw:** `P0_inverse_sum.txt/.json`, `P0_pair.txt/.json`, `E1_Qmin.txt/.json`, `E1_top_lambda.txt/.json`, `E2_sweep_k3..7.txt`, `E2_fixed.jsonl`, `E2_table.txt`, `CTRL.txt`, `harness.txt`.

**Read-only:** `nestedblock372/` (`nest372.py`, `csgroup372.py`, `raw/E2b_csgroup.txt`, `raw/TABLE372.txt`, `raw/NEST_k2_10.jsonl`), `harness294/`, `partypooper367/`.

---

## The short version

1. **The one-third-period inverse sum: square-root cancellation, PROVED.** |I_k(δ, A0)| ≤ (√3/2)·3^h·(1 + ln(P/2)) with h = ⌈(k+1)/2⌉, P = 3^(k+1−h), for every unit δ. That's O(k·3^(k/2)). The exact worst case over all δ is 0.84–1.28 × 3^(k/2) for k = 2..12. Your linearization A⁻¹ ≡ w⁻¹ − 3^h w⁻² z is exactly the right knife.

2. **But the pair entry is not one inverse sum (P0.2, PROVED + correction).** For the j = 1 low pair (B0, B0 + 3^(k−2)),
   S = e(−αB0/3) · J(α),  J(α) = Σ_t |G′_t|² e(α a_t / 3^(k+1)) = Σ_d n(d) · I_k(α(3d + 1), A0),
   with n(d) = #{(y, y′) ∈ D_(k−1)² : y − y′ = d} and Σ n(d) = 4^(k−1). The B1low bundle |G′_t|² rides along as a weight, so the entry is a weighted sum of 4^(k−1) inverse sums, and the I_k bound only gives |S| ≤ 4^(k−1)·O(k 3^(k/2)), which is worse than the trivial 6^(k−1).
   - What is true (MEASURED, exact over all units α for each k ≤ 12): ρ_k = max_α |J| / 6^(k−1) runs 0.606, 0.504, 0.409, 0.347, 0.293, 0.227, 0.205, 0.164, 0.158, 0.119 for k = 3..12, about ×0.84 per step. So every j = 1 group energy is 2·6^(k−1)(1 ± ρ_k), and "cut in half" is right in the limit. But the error is about 5^k, not k·3^(k/2).

3. **Low vs top audit (P0.3).** Low grouping (bottom r trits fixed, top j trits y vary): for k ≥ 2j + 1 the y² term is an integer and drops out, and the cross term reads μ = α a² mod 3^j, not 3^(j+1). The bundle factor is a clean product, |Σ_y e(yθ)|² = Π_{i<j} 4cos²(π 3^i θ), at θ = φ_t − μ_t b/3^j with φ_t = (α a mod 3^(k+j))/3^(k+j). Top grouping (bottom j trits vary) is genuinely quadratic in y, and the cross term reads α a² mod 3^r. That makes it a Gram-matrix problem, not a product.

4. **The diagonal floor grows at exactly √288 for every fixed j, in both groupings (E1, PROVED; the j ≥ 2 constants are COMPUTER-ASSISTED).**
   - Low: Σ_g |W_t(g)|² = |G′_t|²·2^(r−j)·Q_j(φ_t, μ_t), and Q_j > 0 for all φ and all unit μ, for every j. Certified minima: Q₁ ≥ 2 (closed form), Q₂ ≥ 4.911, Q₃ ≥ 11.009, Q₄ ≥ 25.705.
   - Top: Σ_g |H_t(g)|² ≥ 2^(r+j)·λ_j, with λ₁ ≥ 1/2 (closed form) and λ₂ ≥ 0.2538, λ₃ ≥ 0.1294, λ₄ ≥ 0.0660 uniformly in r. These rise to 0.5337, 0.2799, 0.1450, 0.0746 as r grows.
   - With 372's Σ_t |G′_t|⁴ = 18^(k−1), D is sandwiched between two constants times 4^(r−j)·18^(k−1). So Λ_diag^(j) = √288 exactly, for j = 0 (372) and for every j ≥ 1.

5. **So no fixed-j grouped pairing can beat 0.89969 per trit (PROVED).** CS_r ≥ FL ≥ c_j·√288^(k−1) for explicit c_j > 0, and also CS_r ≤ CS_BLK, since bundling never raises the pairing bound (‖P‖² = 2^j). The measured Λ = 16.69 / 16.07 / 15.65 in 372 are finite-k transients. On the true worst cases (full sweeps, k ≤ 7) the normalized CS_r/√2^(k−1) is already flat or *rising* for j = 1 (low: 0.155 → 0.171) and falls only slowly for j ≥ 2. Even where it falls, it can never go below the proved floor (0.0417 for j = 1). Bundling buys a constant factor, and the base stays √288.

6. **Off-diagonal (E2, MEASURED).** For each fixed j, Tr K_g² / D stays flat in k (low j = 1: [1.68, 4.50] over everything seen, k = 3..11; j = 2: [1.70, 7.19]; j = 3: [1.93, 14.37]; j = 4: [2.27, 27.37]). It grows roughly like 2^j in j, not in k. So the off-diagonal is O(1) × the diagonal, and that is why the measured Λ hugs √288. A proof of an upper bound on the off-diagonal is OPEN, but the no-go doesn't need one.

---

## P0.1 The one-third-period inverse sum (`raw/P0_inverse_sum.txt`)

I_k(δ, A0) = Σ_{t<3^(k−1)} e(δ A_t⁻¹ / 3^(k+1)), A_t = A0 + 3t. The exact maximum over **every** unit δ mod 3^(k+1) comes from one FFT of the indicator of {A_t⁻¹} (length 3^(k+1)).

| k | max_δ \|I_k\| | 3^(k/2) | ratio | proved bound | 6^(k−1) |
|---|---|---|---|---|---|
| 2 | 2.532 | 3.000 | 0.844 | 10.96 | 6 |
| 4 | 8.542 | 9.000 | 0.949 | 58.55 | 216 |
| 6 | 28.52 | 27.00 | 1.056 | 252.7 | 7,776 |
| 8 | 95.25 | 81.00 | 1.176 | 989.4 | 279,936 |
| 10 | 301.5 | 243.0 | 1.241 | 3,662 | 10,077,696 |
| 11 | 539.1 | 420.9 | 1.281 | 4,355 | 60,466,176 |
| 12 | 915.5 | 729.0 | 1.256 | 13,066 | 362,797,056 |

A0 = 1 and A0 = 2 give identical maxima: A0 = 2 is A0 = −1, so a ↦ −a and δ ↦ −δ. The sum over the full period is 0 to machine precision at every k.

**Proof (PROVED).**
- A_t runs once over the A ≡ A0 (mod 3) in [0, 3^k). Write A = w + 3^h z with w < 3^h and z < 3^(k−h). Since 2h ≥ k + 1, A⁻¹ ≡ w⁻¹ − 3^h w⁻² z (mod 3^(k+1)) exactly.
- The z-sum is geometric: |Σ_{z<P/3} e(−a z/P)| = |sin(πa/3)| / |sin(πa/P)| ≤ (√3/2)/|sin(πa/P)|, with a = δ w⁻² mod P a unit.
- As w runs over its 3^(h−1) values, w mod P covers the class A0 (mod 3) evenly, 3^(2h−k−1) times each. Also, x ↦ x⁻² maps that class one-to-one onto the units ≡ 1 (mod 3), because the subgroup ≡ 1 has odd order 3^(e−1). So a runs over one coset of size P/3, each value 3^(2h−k−1) times.
- With sin(πx) ≥ 2x on [0, 1/2], Σ_{a=1}^{P−1} 1/|sin(πa/P)| ≤ P(1 + ln(P/2)).
- Hence |I_k| ≤ 3^(2h−k−1)·(√3/2)·P·(1 + ln(P/2)) = (√3/2)·3^h·(1 + ln(P/2)). ∎

## P0.2 What the j = 1 pair entry really is (`raw/P0_pair.txt`)

**Reduction (PROVED).** For k ≥ 3 and B0′ = B0 + 3^(k−2) (the low j = 1 partner):
- V_t(B0′)/V_t(B0) = e(α a 3^(k−2)/N − α h a² (2·3^(k−2) B0 + 3^(2k−4))/3^(k−1)) = e(α a/3^(k+1)) · e(−α a² B0/3) · e(integer).
- a² ≡ 1 (mod 3), so the middle factor is the constant e(−αB0/3).
- Hence S(B0, B0′) = Σ_t |V_t(B0)|²·(ratio) = e(−αB0/3)·J(α), J(α) = Σ_t |G′_t|² e(α a_t/3^(k+1)). **|S| is the same for all 2^(k−2) low pairs.**
- Expanding |G′_t|² = Σ_{y,y′} e(α a (y − y′)/3^k) gives J = Σ_d n(d) I_k(α(3d+1), A0): 4^(k−1) weighted inverse sums. Every 3d + 1 is a unit, so each I_k obeys P0.1, but the ℓ¹ mass of n is 4^(k−1).
- Also PROVED: Σ_t |V_t(B0)|² = Σ_t |G′_t|² = 6^(k−1). The a_t mod 3^k run once over the class, so only y = y′ survives. So the group energy is exactly 2·6^(k−1) + 2 Re S.

Numerical check (k = 3..6, random α, every pair): |S − e(−αB0/3) J| ≤ 2.3·10⁻¹², |J − Σ_d n(d) I| ≤ 1.1·10⁻¹¹.

**The worst case over every unit α (COMPUTER-ASSISTED per k, float FFT).** J depends on α mod 3^(k+1) only, and the units there form a cyclic group (generator 2), so J for all α at once is one correlation of length 2·3^k.

| k | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|
| ρ_k = max_α \|J\|/6^(k−1) | 0.606 | 0.504 | 0.409 | 0.347 | 0.293 | 0.227 | 0.205 | 0.164 | 0.158 | 0.119 |
| median \|J\|/6^(k−1) | 0.441 | 0.302 | 0.190 | 0.129 | 0.089 | 0.064 | 0.045 | 0.031 | 0.021 | 0.015 |
| brief's k·3^(k/2)/6^(k−1) | 0.433 | 0.167 | 0.060 | 0.021 | 0.007 | 0.002 | 0.0008 | 0.0002 | 0.0001 | 0.00003 |

So the energy of every j = 1 low group lies in [1 − ρ_k, 1 + ρ_k]·2·6^(k−1). ρ_k falls about ×0.84 per k (MEASURED), so |J| ≈ 5^k at worst. The median falls about ×0.70 per k. "Half of 4·6^(k−1)" is right asymptotically, with a 5^k error instead of k·3^(k/2). A proof of ρ_k → 0 is OPEN; the plain I_k bound doesn't give it.

## P0.3 Low vs top: where the trits sit

**Low** (group = bottom r trits of B0; the TOP j trits y vary): B0 = b + 3^r y, r = k − 1 − j.
- Linear: α a 3^r y / N = (α a mod 3^(k+j)) y / 3^(k+j).
- Quadratic: −α h a² (b² + 2·3^r b y + 3^(2r) y²)/3^(k−1). The y² term is 3^(2r−k+1) × integer, an integer once k ≥ 2j + 1, so it **drops**. This settles the brief's worry: 372's coefficient carries the 3^k, so the quadratic lives at 3^(k−1), and the y² term is dead for every j with k ≥ 2j + 1. The cross term 2·3^r b y/3^(k−1) = 2by/3^j reads b mod 3^j and a² mod 3^j, not mod 3^(j+1).
- So H_t(g) = phase(b)·Σ_{y∈D_j} e(yθ), θ = φ_t − μ_t b/3^j, with φ_t = (α a mod 3^(k+j))/3^(k+j) and μ_t = α a² mod 3^j. Then |Σ_y e(yθ)|² = P_j(θ) = Π_{i<j} 4cos²(π3^i θ).
- Summing over groups: b mod 3^j runs over D_j, each 2^(r−j) times (r ≥ j). So Σ_g |H_t(g)|² = 2^(r−j)·Q_j(φ_t, μ_t), Q_j(φ, μ) = Σ_{b′∈D_j} P_j(φ − μ b′/3^j).

**Top** (group = top r trits; the BOTTOM j trits vary): B0 = y + 3^j b.
- The b² term is a per-group phase. The cross term is −α a² y b / 3^r. The linear and y² pieces stay inside ψ(y), a unimodular vector on D_j.
- So Σ_g |H_t(g)|² = ψ^H 𝒢 ψ with 𝒢(y, y′) = Σ_{b∈D_r} e(μ′(y − y′)b/3^r) = Π_{i<r} (1 + e(x_i)), x_i = μ′(y−y′)3^i/3^r, μ′ = α a² mod 3^r. This is quadratic in y and depends on μ′ mod 3^r, a Gram-matrix problem.

**Is D independent of α?** No, in either grouping: φ_t reads the top j lifting trits of A_t⁻¹ mod 3^(k+j), and A_t only runs over [0, 3^k), so those lifts are α-dependent. In the k = 8..11 records √(D/(4^(r−j) G4)) wanders across [Qmin, Qmax]. You don't need a finite-state transfer operator to get the growth base, though: the sandwich in E1 pins it exactly.

## E1. The diagonal floor, both groupings (`raw/E1_Qmin.txt`, `raw/E1_top_lambda.txt`)

**Low: Q_j > 0 for every j (PROVED).**
- The zeros of P_j are x ≡ odd/(2·3^i), i < j. The difference of two such zeros has 3-part of its denominator at most 3^(j−1).
- Two of Q's sample points, b′ = 0 and b′ = 1, differ by μ/3^j with μ a unit, whose 3-part is exactly 3^j. So they can't both be zeros, and Q_j(φ, μ) ≥ P_j(φ) + P_j(φ − μ/3^j) > 0.
- Q_j is continuous and 1-periodic in φ, and there are finitely many μ, so its minimum is positive.
- j = 1 in closed form: Q₁ = 4 + 4cos(πμ/3)cos(2πφ − πμ/3) ≥ 2, attained.

| j | units μ | certified min Q_j | float min | float max Q_j | min / mean (= Qmin/4^j) |
|---|---|---|---|---|---|
| 1 | 2 | 2 (closed form; B&B gives 1.99) | 2.00000 | 6.000 | 0.500 |
| 2 | 6 | **4.9111** | 4.93582 | 33.19 | 0.307 |
| 3 | 18 | **11.009** | 11.0647 | 178.3 | 0.172 |
| 4 | 54 | **25.705** | 25.8344 | 948.0 | 0.100 |

"Certified" means branch-and-bound over φ for every unit μ, with a rigorous interval bound for cos² on each cell (endpoint values, forced to 0 or 1 if the cell holds a half-integer or integer, slack 10⁻¹²), refined until every cell clears 0.995 × the float minimum. The `mpmath.iv` enclosure at each minimizer agrees to 10 digits.

**Top: Σ_g |H|² ≥ 2^(r+j) λ_j (PROVED; λ_j for j ≥ 2 COMPUTER-ASSISTED).**
- (1 + e(x))/2 = e(x/2) cos(πx), and the phases e(Σ_i x_i/2) are linear in y − y′, i.e. a diagonal unitary conjugation. So 𝒢 = 2^r U C U^H with C(y, y′) = Π_{i<r} cos(π μ′(y − y′) 3^i/3^r) real symmetric, and Σ_g |H|² ≥ 2^r λ_min(C) |ψ|² = 2^(r+j) λ_min(C).
- Each factor F_i(y, y′) = cos(θ_y − θ_y′) is positive semidefinite (it's cc^T + ss^T) with unit diagonal. For positive semidefinite A, B with unit-diagonal B, λ_min(A ∘ B) ≥ λ_min(A). So λ_min(C_r) ≥ λ_min of the product of its **top s factors**, for any s ≤ r.
- Those top s factors are exactly C_s at μ′ mod 2·3^s, and adding 3^s to μ′ flips signs by (−1)^(y−y′), another diagonal conjugation. So λ(j, s) := min over units μ′ mod 3^s of λ_min(C_s) is a lower bound for **every** r ≥ s.
- j = 1: C = [[1, c], [c, 1]] with |c| ≤ |cos(πμ′/3)| = 1/2 (the top factor), so λ ≥ 1/2. PROVED.

| j | λ(j, s = j) (uniform in r ≥ j) | λ(j, s) at the largest s computed | low comparison Qmin/4^j |
|---|---|---|---|
| 1 | 0.5000 | 0.533725 (s = 12) | 0.500 |
| 2 | 0.2538 | 0.279856 (s = 11) | 0.307 |
| 3 | 0.1294 | 0.145007 (s = 10) | 0.172 |
| 4 | 0.0660 | 0.074627 (s = 9) | 0.100 |

λ(j, s) rises monotonically in s and has converged to 8 digits by s ≈ 9 (`raw/E1_top_lambda.txt`). The minimizer is μ′ = 1 or one of its lifts every time.

**The floor theorem (PROVED).**
- Low, k ≥ 2j + 1: K_g(t,t) = |G′_t|²·2^(r−j)·Q_j. With Σ_t |G′_t|⁴ = 18^(k−1) (372), this gives 4^(r−j) Qmin_j² 18^(k−1) ≤ D ≤ 4^(r−j) Qmax_j² 18^(k−1).
- Top, r ≥ s: 4^(k−1) λ(j,s)² 18^(k−1) ≤ D ≤ 4^(k−1)·4^j·18^(k−1), using ‖C‖ ≤ 2^j.
- Either way FL = Σ_A0 2^r √D ≥ 2·2^r·2^(k−1)·ℓ_j·18^((k−1)/2) / 12^k, with ℓ_j = Qmin_j/4^j (low) or λ(j, s) (top). Normalized, FL/√2^(k−1) ≥ ℓ_j/(6·2^j): a positive constant. And FL ≤ (constant)·√2^(k−1).
- **Λ_diag^(j) = √288 exactly, for every fixed j, in both groupings.**

**The pairing-bound sandwich (PROVED).**
- W = V P with P the 0/1 grouping matrix, so the B0-side Gram is P^T S P and Tr K_g² = ‖P^T S P‖_F² ≤ ‖P‖₂⁴ ‖S‖_F² = 4^j Tr K².
- So CS_r = Σ_A0 2^r √Tr K_g² ≤ Σ_A0 2^(k−1) √Tr K² = CS_BLK.
- Combined with CS_r ≥ FL: c_j √2^(k−1) ≤ CS_r ≤ CS_BLK.
- The lower side alone means **lim inf of the growth base of CS_r is ≥ √288 for every fixed j.** A measured Λ below √288 can only be a transient.

## E2. The grouped Gram, measured (`raw/E2_table.txt`, `raw/E2_sweep_k*.txt`, `raw/E2_fixed.jsonl`)

k ≤ 7: full sweep over every unit α (α < N/2; α ↔ N − α is conjugation), so these are the **true** worst cases. k = 8..11: max over fixed α (372's worst-E α and its lifts, plus 200 / 100 / 30 random at k = 8 / 9 / 10; at k = 11 only the three lifts of 372's α). The k ≥ 8 rows are therefore lower bounds on the true worst case, and the local Λ at k = 8 compares a sampled maximum with a true one, so read it with that in mind.

**Worst CS_r / √2^(k−1)** (flat ⇔ growth √288; k ≤ 7 true worst over all units, k ≥ 8 sampled), with the proved floor ℓ_j/(6·2^j) in the same units and the full Tr/D range seen:

| grouping | k=3 | k=4 | k=5 | k=6 | k=7 | k=8 | k=9 | k=10 | k=11 | proved floor | Tr K_g²/D range |
|---|---|---|---|---|---|---|---|---|---|---|---|
| low j=1 | 0.1547 | 0.1616 | 0.1674 | 0.1699 | 0.1713 | 0.1601 | 0.1567 | 0.1552 | 0.1451 | 0.0417 | [1.68, 4.50] |
| low j=2 | 0.1384 | 0.1269 | 0.1117 | 0.1135 | 0.1136 | 0.1088 | 0.1076 | 0.1013 | 0.0983 | 0.0128 | [1.70, 7.19] |
| low j=3 | – | 0.0982 | 0.0923 | 0.0880 | 0.0804 | 0.0782 | 0.0676 | 0.0664 | 0.0692 | 0.0036 | [1.93, 14.37] |
| low j=4 | – | – | 0.0797 | 0.0656 | 0.0624 | 0.0569 | 0.0469 | 0.0476 | 0.0490 | 0.0010 | [2.27, 27.37] |
| top j=1 | 0.1670 | 0.1764 | 0.1694 | 0.1725 | 0.1681 | 0.1610 | 0.1518 | 0.1482 | 0.1464 | 0.0417 | [1.63, 4.09] |
| top j=2 | 0.1384 | 0.1373 | 0.1198 | 0.1258 | 0.1165 | 0.1110 | 0.0969 | 0.0958 | 0.0945 | 0.0106 | [1.61, 8.02] |
| top j=3 | – | 0.0982 | 0.1005 | 0.0898 | 0.0822 | 0.0756 | 0.0670 | 0.0662 | 0.0626 | 0.0027 | [1.93, 14.78] |
| top j=4 | – | – | 0.0797 | 0.0771 | 0.0697 | 0.0574 | 0.0473 | 0.0469 | 0.0437 | 0.0007 | [2.27, 29.52] |

**Local Λ = 12·CS_k/CS_(k−1)** for low j = 1..3 and top j = 1..3, k = 4..11:

| grouping | k=4 | k=5 | k=6 | k=7 | k=8 | k=9 | k=10 | k=11 |
|---|---|---|---|---|---|---|---|---|
| low j=1 | 17.722 | 17.580 | 17.221 | 17.116 | 15.857 | 16.609 | 16.816 | 15.862 |
| low j=2 | 15.569 | 14.930 | 17.244 | 16.991 | 16.249 | 16.782 | 15.979 | 16.468 |
| low j=3 | – | 15.951 | 16.178 | 15.507 | 16.501 | 14.673 | 16.683 | 17.684 |
| top j=1 | 17.926 | 16.298 | 17.275 | 16.535 | 16.260 | 15.999 | 16.569 | 16.761 |
| top j=2 | 16.847 | 14.798 | 17.823 | 15.724 | 16.158 | 14.819 | 16.786 | 16.740 |
| top j=3 | – | 17.368 | 15.172 | 15.528 | 15.612 | 15.034 | 16.763 | 16.058 |

**What the table says.**
- **The true worst α beats 372's choice at small k.** For example, low j = 1 at k = 5 is 0.6696 against 372's 0.6070. 372 used worst-E α, which aren't the worst-CS α.
- **Tr/D is flat in k for every j.** It grows with j (roughly ×1.9 per bundled trit), not with k. That's the off-diagonal verdict: O(1) × the diagonal, MEASURED through k = 11. No worst-α resonance makes it climb; the sweep maxima at k = 5, 6, 7 sit in the same band as the samples at k = 8..11.
- **Where the sub-√288 Λ came from.** On the full sweeps (k ≤ 7, true worst α) low j = 1 rises 0.155 → 0.171 in normalized units, i.e. local Λ of 17.1–17.7, *above* √288. For j ≥ 2 it falls slowly (low j = 3: 0.098 → 0.080 over k = 4..7). The step down at k = 8 in every row is partly an artifact: k ≥ 8 is a sample of α, so those entries are lower bounds on the true worst case. 372's 16.07 / 15.65 averaged exactly that kind of sampled tail. Either way the normalized value has a hard bottom at the proved floor ℓ_j/(6·2^j), and the local Λ's scatter between 14.7 and 17.9 around √288 = 16.97.
- **Every check is clean:** FL ≥ proved floor and CS_r ≤ CS_BLK on all 347 fixed-α records. The sweep minimum of FL is above the proved floor at every k ≤ 7.

---

## Controls (`raw/CTRL.txt`, `raw/harness.txt`)

| control | result |
|---|---|
| C0 engine vs 372's direct phase sum, k = 3..6, 32 cases | max diff 5·10⁻¹⁴ ✓ |
| C1 full digits {0,1,2}: Q_full ≡ 9^j (orthogonality of the complete digit sum) for every φ, unit μ, j ≤ 3; full-period inverse sum = 0 | ✓ ✓ |
| C2 3 \| α (μ = 0): min Q = 0 and λ_min(C) = 0, so both floors die without the unit hypothesis | ✓ |
| C3 base 5, j = 1: min Q₅ = 4 − 4cos(π/5) = 0.763932 (grid = closed form) | ✓ |
| C4 base 4: 2⁻¹ mod 4⁵ refused | ✓ |
| C5 `mpmath.iv` (80 bits) enclosures of D and Tr, low/top j = 1, 2, k = 4, α = 959, vs float | float within 10⁻¹² relative ✓ |
| C6 4^j Tr K² / Tr K_g² ≥ 1 on 72 cases (min 2.24); top-s floor on 600 random (j, r, s, μ′) | ✓ ✓ |
| C7 2,368 low records: √(D/(4^(r−j) G4)) inside [Qmin_j, Qmax_j]; G4 = 18^(k−1) to 10⁻¹⁵ | ✓ |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** ✓ |

---

## Status ledger

| Statement | Tag |
|---|---|
| \|I_k(δ, A0)\| ≤ (√3/2) 3^h (1 + ln(P/2)) for every unit δ | PROVED |
| Exact max_δ \|I_k\| for k = 2..12 (0.84–1.28 × 3^(k/2)) | COMPUTER-ASSISTED |
| S(B0, B0 + 3^(k−2)) = e(−αB0/3) J(α), J = Σ_d n(d) I_k(α(3d+1)); Σ_t \|V_t(B0)\|² = 6^(k−1) | PROVED |
| "S is a single inverse sum, O(k 3^(k/2))" | FALSE as stated (weighted sum of 4^(k−1)) |
| ρ_k = max_α \|J\|/6^(k−1), k ≤ 12, all units | COMPUTER-ASSISTED (per k) |
| ρ_k → 0 (≈ 0.84^k) | MEASURED; proof OPEN |
| Q_j > 0 for every j; Qmin₁ = 2 | PROVED |
| Qmin₂, Qmin₃, Qmin₄ ≥ 4.911, 11.009, 25.705 | COMPUTER-ASSISTED (rigorous B&B) |
| Top floor λ₁ ≥ 1/2; entrywise-product top-s reduction | PROVED |
| λ₂, λ₃, λ₄ ≥ 0.2538, 0.1294, 0.0660 uniformly in r | COMPUTER-ASSISTED (float eigvalsh) |
| **Λ_diag^(j) = √288 for every fixed j, low and top** | **PROVED** (given the certified constants) |
| **CS_r ≤ CS_BLK; lim inf growth base of CS_r ≥ √288: no fixed-j grouping beats 0.89969** | **PROVED** |
| Tr K_g²/D flat in k (O(1), ~2^j) | MEASURED (sweeps k ≤ 7, samples k ≤ 11) |
| Upper bound on the off-diagonal | OPEN |

## Audit 269 placement

| Result | Tag | Bucket | Window | Moves the empty cell? |
|---|---|---|---|---|
| One-third-period inverse sum bound | PROVED | A | all k | No |
| Pair entry = weighted 4^(k−1)-fold sum (premise correction) | PROVED | A | all k | No |
| Fixed-j grouping can't beat √288 (both groupings) | PROVED | A (a no-go) | all k, fixed j | No: it closes a door |
| Off-diagonal flat in k | MEASURED | D | k ≤ 11 | No |

## What I'd weld next

1. **Let the bundle grow with k.** The no-go only bites at fixed j. At k = 10, each extra bundled trit multiplies CS_r by about 0.65–0.72 (5.42 → 3.51 → 2.29 → 1.50 → 1.08 for j = 0..4), and at j = k − 1 you are back at E itself (Λ_E ≈ 10–13). So there's a whole family j = ⌊εk⌋ between √288 and E. The diagonal analysis above extends as long as k ≥ 2j + 1 (ε ≤ 1/2). The floor constant there is ℓ_j/2^j with ℓ_j ≈ 0.57^j, and Tr/D ≈ 2^j. The honest question is whether the pairing loss (2^j × Tr/D) or the bundle gain wins along j = εk. That's a one-parameter experiment: run `e2fixed406.py` with j up to (k−1)/2 for k ≤ 13 and fit Λ(ε).
2. **Prove ρ_k → 0.** J is a {0,1}-digit-weighted inverse sum. Split |G′|² into its top h factors (fixed by w after the linearization) and its bottom factors (smooth in z), and run the P0.1 geometric-sum trick on each frequency piece. The measured rate, about 5^k, says there's room.
3. **The top floor is the better grouping for proofs.** Its eigenvalue floor λ_j converges in r, and the entrywise-product trick makes it uniform, so it is cleaner than the low Q_j. For the growing-j family it's the one to push.
