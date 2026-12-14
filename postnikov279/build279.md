# Build 279: Higher-moment Cantor energy, split geometry, the crossover ladder, and every odd prime base

**Bottom line.**

1. **The base-3 rate does not move. 0.9306 per trit is the floor of the whole half-way power-averaging family (E1, PROVED).** The fourth-power count ties the square count exactly (18/32 = (6/8)²). Every higher power loses, because carries in base 3 push the collision count up to at least 4^q/3 per digit, which pins the rate at or above 2^(−1/2q) per m. **The constant does move.** The fourth-power step is better than Build 278 by exactly 2^(−1/4). Using the fact that every A⁻¹ is ≡ 1 mod 3 gains a factor 1/√2, PROVED by hand. An exact local energy table up to j = 16 gains a factor 0.121 (COMPUTER-ASSISTED).
2. **The brief's operator-norm prize fails as stated (E1, MEASURED + PROVED).** Tr((MM*)²) is **not** ≲ 8^m. It grows like roughly (½ + 0.13(m−1))·8^m, because every 3-adic shell contributes about 8^m/8. The only unconditional bound is 12^m/2, which is worse than the 9^m Build 278 already beats. N_m(u) is **identically zero on units**, so the (4/3)^m multiplicity picture never applies. On top of that, the operator norm can never do better than 0.8409 per trit (PROVED). The real object is ‖Mv‖ with v the all-ones vector, and that is exactly the sum Build 278 bounded.
3. **Moving the split past halfway makes every energy bound worse (E1, PROVED).** Each trit moved from A to B multiplies the bound by at least 2^(1/2q), even if the square-term phase cost nothing. The square-term phase itself is exactly right, and I checked it down to the brief's edge 3(k+1) = s. The cancellation is really there (E1.3), but no energy count can reach it.
4. **The crossover falls a long way (E2).** r₀(g = 1…5) goes from Build 278's **85, 103, 121, 139, 155** to **51, 71, 89, 105, 121** fully PROVED by hand, and to **25, 42, 60, 78, 94** COMPUTER-ASSISTED. The uniform range widens from g ≤ 0.0655 r to **g ≤ 0.0700 r** (PROVED). The brief's "folding halves the kernel" is wrong: folding saves ln 2, a constant. The real gains come from the sine weights, the 2/π constant, the level tower, the energy tail, and above all the local-energy constant.
5. **Base 11 is not a ceiling. Every odd prime base works (E3, PROVED).** Your zero-carry thresholds for b = 3, 5, 7, 11, 13 are all exactly right. But carries don't kill the method: they cap the per-digit collision count at R_q ≤ (4^q/p)(1 + (p−1)cos^(2q)(π/p)). That drives p·R_q/2^(2q+1) down to ½, below 1, in **every** odd prime base where 2 generates 1 + pℤ. Base 13 is proved at 0.99666 per trit (q = 33), and the table runs to p = 31. **Base 5 {0,1,2} is promoted to PROVED** at 0.8633 per trit by the two-coset split.

**Standing wall:** loop floor **10,781,274 ups**, #406 bound **2N^(log₃2)**. Both unchanged. **Not a wall break.** Every result here is Bucket C.

Folder: `postnikov279/`. Script: `scripts/postnikov279.py`, run as `python3 -I scripts/postnikov279.py <P0|E1|E2|E3|CTRL|ALL>` (needs numpy, about 2 minutes for ALL, mostly E1.5's j = 16 tables). Output: `raw/P0.txt`, `raw/E1.txt`, `raw/E2.txt`, `raw/E3.txt`, `raw/CTRL.txt`, `raw/all279.txt`, plus `raw/local_energy.txt` (the W*_j, V*_j table E2 reads) and `raw/E2_r0.txt`. Every `assert` is a checked claim.

Status tags as in Volume 4: **PROVED** (argument written here), **COMPUTER-ASSISTED** (argument + exhaustive computation; here float-verified with a safety factor 1 + 10⁻⁶), **MEASURED**, **CONDITIONAL**, **HEURISTIC**.

Arithmetic: all energy counts, carry-automaton counts and thresholds are exact integers or Fractions. Character sums are complex128 FFTs, checked against direct compensated sums (agreement < 10⁻⁸ relative) and against exact count identities (< 10⁻⁹).

Vocabulary, mapped once to the brief's words, with no names attached:
- **Power averaging at exponent 2q** = the brief's Hölder L^(4q/(4q−1))–L^(2q) step: Σ|a_i| ≤ (count)^(1−1/2q)·(Σ|a_i|^(2q))^(1/2q).
- **Square-root averaging** = q = 1 of the same (the brief's Cauchy–Schwarz).
- **Energy count / 2q-energy** = Σ_u |G(u)|^(2q) = modulus × (number of 2q-tuples with equal sums). This is the brief's Parseval and additive energy E_(2q).
- **Carry automaton growth rate λ_q** = the brief's Perron–Frobenius eigenvalue.
- **Additive digit product G_m** = the brief's Riesz product.
- **Square-term split** = the brief's Postnikov 1/3 + 2/3 quadratic split.
- **Residue-class filter** = averaging over the p-th roots of unity to pick out one residue class.

Conventions follow Build 278: C_s = {1 + Σ_(i=1)^(s−1) ε_i 3^i}, D_m = {Σ_(i<m) ε_i 3^i}, ε_i ∈ {0,1}, G_m(u) = Σ_(B∈D_m) e(uB/3^m) = Π_(i<m)(1 + e(u3^i/3^m)), and M_s = max_(3∤h) |F_s(h)|/|E_s|. On s = 2m, F_s(h) = Σ_(A∈C_m) χ(A)·G_m(βA⁻¹) with β a unit (Build 278 §E3.3).

---

## P0. Premise checks

| # | Brief's claim | Verdict |
|---|---|---|
| 1 | For D = {0,1} and q ≤ b − 1 there are no carries, so E_(2q)(D_m) = C(2q,q)^m, and the count mod b^m equals the count in ℤ | **Confirmed** (brute force: b = 3, q ≤ 2, m ≤ 7; b = 5, q ≤ 4, m ≤ 5; b = 7, q ≤ 3, m ≤ 4). The per-digit counts 6, 20, 70 are right. |
| 2 | Unit energy Σ_(b∤u)\|G_m\|^(2q) = (bC − 4^q)(bC)^(m−1) | **Confirmed exactly** (FFT, b = 3: m ≤ 8; b = 5: q ≤ 4, m ≤ 6; error < 10⁻¹⁵). In base 3: 2·6^(m−1) (q = 1) and 2·18^(m−1) (q = 2). |
| 3 | Base 3 with carries (q ≥ 3): is E_6 > 20^m, and what is λ_q? | **E_6 > 20^m. Carries add collisions.** λ₃ = **13 + √79 = 21.8882** exactly (the symmetric 3-state automaton reduces to λ² − 26λ + 90 = 0). λ₄ = 85.780, λ₅ = 341.700, λ₆ = 1365.641, each just above 4^q/3. The DP matches brute force for every (q ≤ 6, m ≤ 6), in ℤ and mod 3^m. |
| 4 | Does any q ≥ 3 beat √3/2 per m on the half-way split, or is √3/2 the floor? | **√3/2 is the floor of this family (PROVED, E1.1).** q = 1 and 2 tie. q = 3, 4, 5, 6 give 0.8947, 0.9176, 0.9331, 0.9439 per m. Calling it the "L^∞-extremal floor" is the wrong picture: as q → ∞ the rate tends to **1**, because G_m(1) ≈ c·2^m is a unit, not 0. |
| 5 | Mod-3^m count ≤ q × ℤ-count | **True.** The measured wrap factor is 1.126, 1.282, 1.428, 1.560 for q = 3…6. |
| 6 | Hölder arithmetic, base 3, L⁴: (8·18)^(1/4)/4 = √3/2 | **Right.** |
| 7 | First criterion: "L^(2q) requires C(2q,q)·b < \|D\|^(2q)" | **Wrong by a factor \|D\|.** The per-m rate is (b·E/\|D\|^(2q+1))^(1/2q), so the test is **b·C(2q,q) < 2^(2q+1)**. The brief's form "fails" base 3 at q = 1 and 2, where the rate is 0.866. The brief fixes this itself midway ("(3b/16)^(1/4)", then the general (bC/2^(2q+1))^(1/2q)), and the fixed formula is right. |
| 8 | "q > b²/π" | **Wrong constant**: b/(2√(πq)) < 1 means q > b²/(4π). It also misses the bigger point that q is not capped at b − 1 (row 12). |
| 9 | Base 5 at L², L⁴, L⁶, L⁸: 1.118, 0.9840, 0.9598, 0.953 | **Right, with two roundings.** Exact values: 1.118034, 0.983995, **0.959692** ((25/32)^(1/6); 3.839/4 rounds up), 0.953564. Per trit at L⁸: **(175/256)^(1/16) = 0.976506**. The "0.9763" in P0.2 is off in the 4th digit, and the "0.9765" later is right. |
| 10 | Thresholds b·C(2b−2, b−1)/(2·4^(b−1)) for b = 3, 5, 7, 11, 13 | **Every one exact**: 9/16, 175/256 = 0.68359, 6468/8192 = 0.78955, 2032316/2097152 = 0.96908, 35154028/33554432 = 1.04767. Also b = 17: 1.1896, b = 19: 1.2546. The first test, "b·C(…) < 4^(b−1)" without the factor 2, is wrong (b = 3: 18 > 16). |
| 11 | "Refutes Build 278: the half-way split needs \|D\|² > b" | **Confirmed.** Only square-root averaging needs \|D\|² > b. The fourth power already gives base 5 {0,1} 0.9920 per trit. |
| 12 | "First zero-carry failure at 13 ⇒ maybe an absolute ceiling at b = 11" | **No ceiling (PROVED, E3.1).** The carry-automaton row bound R_q handles q ≥ b. Best q: base 5 → q = 5 (0.976391 per trit, better than q = 4), base 7 → q = 9, base 11 → q = 23, base 13 → q = 33 (0.996662), and every odd prime after that. |
| 13 | E1: "Build 278 implicitly used the trivial operator norm 3^(m/2)" | **Right on the rate, off on the constant.** The operator route gives √2·(3/4)^(m/2), and Build 278 has √(2/3)·(3/4)^(m/2). 278 never bounded an operator norm. It bounded ‖Mv‖ for the fixed all-ones v (E1.2). |
| 14 | Tr((MM*)²) ≲ 8^m, via "N_m(u) = O((4/3)^m) on units" | **Fails.** N_m(u) = 0 on every unit, because A ≡ A′ ≡ 1 mod 3 makes A⁻¹ − A′⁻¹ ≡ 0 mod 3. All of Tr lives on non-units. It grows faster than 8^m: Tr/8^m = 0.50, 0.63, 0.77, 0.90, 1.03, 1.18, 1.33, 1.47 for m = 1…8. **Unproved** even at the measured size (E1.2). |
| 15 | Square-term phase χ(1 + 3^(k+1)w) = e((αw + γ3^(k+1)w²)/3^m) once 3(k+1) ≥ s | **Confirmed**, with γ = −α/2. Asserted for every w at s = 9, 12, 15, **including the edge 3(k+1) = s**. There the cubic term 3^(3k+2)w³ ≡ 3^(3k+2)w mod 3^s folds into the linear term. |
| 16 | E2: folding mod P_R/2 "cuts the frequency range in half … factor of 2" | **Wrong. It saves ln 2, a constant.** The kernel mass is a logarithm, so halving the range subtracts ln 2 from ~R ln 3. The worthwhile gains are elsewhere (E2.2). |
| 17 | E2: pairing h with −h | **No gain** for any absolute-value bound: the two terms are complex conjugates and the triangle inequality already counts both. |
| 18 | E2: Parseval tail with H ≈ (3/2)^R shrinks the log factor by ln(3/2)/ln 3 ≈ 0.369 | **Right** (the ratio is 0.36907). It's worth one step of the ladder (V2 → V3). |
| 19 | E3: two cosets for base 5 {0,1,2} "for even n = 2j and n = 2j+1 (mod 4)" | **Garbled.** 2^n ≡ 1 mod 5 iff n ≡ 0 mod 4, and 2^n ≡ 2 mod 5 iff n ≡ 1 mod 4. The cosets are x ≡ 1 and x ≡ 2 (mod 5). The proof doesn't need the n-side description at all (E3.3). |
| 20 | Standing benchmarks | 10,781,274 ups; 2N^(log₃2). Unchanged. |

---

## E1. Can the base-3 rate get below 0.9306?

### E1.1 Route 1A: higher powers on the half-way split (PROVED)

**Lemma 1.1 (2q-energy of the Cantor digits).** For any odd b and q ≥ 1, with Ẽ_(2q)(D_m) the number of 2q-tuples (x₁…x_q, y₁…y_q) ∈ D_m^(2q) with Σx ≡ Σy (mod b^m):

- (a) Σ_(u mod b^m) |G_m(u)|^(2q) = b^m·Ẽ_(2q)(D_m).
- (b) Ẽ_(2q)(D_m) ≤ R_q^m, where R_q = max over residues a mod b of Σ_(j≡a) C(2q, j).
- (c) If q ≤ b − 1, then Ẽ_(2q) = C(2q,q)^m exactly.
- (d) For prime b, Σ over units of |G_m|^(2q) = b^m Ẽ_m − 4^q b^(m−1) Ẽ_(m−1).

*Proof.* (a) Expand the 2q-th power and sum the frequency first. A complete sum of e(ut/b^m) is b^m when b^m | t and 0 otherwise. (b) Read the digits from the bottom. Before digit i, the partial difference Σx − Σy restricted to digits < i equals c_i·b^i for an integer carry c_i, fixed by the lower digits. Digit i must satisfy (Σ_j x_j^(i) − Σ_j y_j^(i)) ≡ −c_i (mod b). Write d = (number of x-ones) − (number of y-ones). Then d + q is the weight of the 2q-bit word (x, 1 − y). So the number of admissible digit columns is Σ_(j ≡ q − c_i) C(2q, j) ≤ R_q. Multiply over the m digits. (c) If q ≤ b − 1, each column sum is ≤ q < b, so nothing ever carries. The total stays below b^m, so congruence is equality, and the digits must match column by column: Σ_t C(q,t)² = C(2q,q) per column. (d) G_m(bu′) = 2·G_(m−1)(u′), since the top digit drops out. Subtract (a) at level m − 1. ∎

**Proposition 1.2 (the half-way family's rate).** On s = 2m, power averaging at exponent 2q over the 2^(m−1) distinct units βA⁻¹ gives

  M_s ≤ 2^(1/2q)·θ_q^m, θ_q = (3·Ẽ-rate/2^(2q+1))^(1/2q),

and for base 3, **min over q of θ_q is √3/2**, attained only at q = 1 and q = 2.

*Proof.* The bound is Σ_A|G_m(βA⁻¹)| ≤ (2^(m−1))^(1−1/2q)·(unit 2q-energy)^(1/2q), divided by |E_(2m)| = 2^(2m−1). Then put in Lemma 1.1. In base 3, q = 1 gives (6/8)^(1/2), and q = 2 gives (18/32)^(1/4), which is the same number. For q ≥ 3, square-root averaging on the 2^(qm) values of Σx mod 3^m forces Ẽ ≥ 4^(qm)/3^m. So the growth rate satisfies λ_q ≥ 4^q/3, and θ_q ≥ (1/2)^(1/2q) ≥ 2^(−1/6) = 0.8909 > 0.8660. ∎

Exact rates per trit (`raw/P0.txt`): 0.930605 (q = 1, 2), 0.945896, 0.957916, 0.965988, 0.971541, 0.975550, 0.978572 (q = 3…8).

**Why the tie, mechanically.** Raising the exponent trades fewer A-terms against a denser energy. In base 3 those two pressures balance exactly between q = 1 and q = 2 and then tip against you. Carries make it worse: a column of three 1s rolls over, so the q = 3 count is 21.89 per digit, not 20.

**Constant gains (PROVED).**
- The fourth-power bound is the square bound × **2^(−1/4)** exactly, because the unit energies are 2·18^(m−1) and 2·6^(m−1) (asserted m ≤ 8).
- Every A ∈ C_m is ≡ 1 mod 3, so every βA⁻¹ lies in **one** class mod 3. Since |G_m(−u)| = |G_m(u)| and −1 swaps the two classes, that class holds exactly half the unit energy. That gives M_s ≤ √(1/3)·(3/4)^(⌊s/2⌋/2) = Build 278 / √2. (It is also the j = 1 case of Lemma 1.4.)

### E1.2 Route 1B: the bilinear matrix (MEASURED + PROVED)

M[A, B] = e(βA⁻¹B/3^m), A ∈ C_m (2^(m−1) rows), B ∈ D_m (2^m columns), and F_(2m) = uᵀMv with u_A = χ(A), **v = all-ones**. Max over all units β (`raw/E1.txt`):

| m | σ_max/3^(m/2) | σ_max/2^(m/2) | Tr((MM*)²)/8^m | Tr/9^m | ‖Mv‖²/unit energy | ‖Mv‖²/(4^m/2) | max N_m(u), u unit | max N_m(u), all u ≠ 0 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.8165 | 1.2247 | 0.625 | 0.494 | 0.490 | 0.735 | 0 | 1 |
| 4 | 0.7579 | 1.7054 | 0.895 | 0.559 | 0.342 | 1.153 | 0 | 4 |
| 6 | 0.6560 | 2.2141 | 1.177 | 0.581 | 0.209 | 1.589 | 0 | 16 |
| 8 | 0.5424 | 2.7458 | 1.472 | 0.574 | 0.123 | 2.107 | 0 | 64 |

The shell profile of Tr/8^m by j = v₃(A − A′), at β = 1 and m = 8, is j = 1…7: 0.114, 0.138, 0.119, 0.125, 0.121, 0.122, 0.125, and the diagonal j = 8 is exactly 0.5. **Each shell carries about 8^m/8**, which is what a random-unit model predicts (2^(2m−j−2) pairs × 4^j × average 2^(m−j)). So Tr ≈ (½ + (m−1)/8)·8^m. That's the brief's 8^m times a factor growing like m: not bounded, but only a factor m^(1/4) on σ.

**Proved facts:**
- (a) **σ_max ≥ ‖M‖_F/√rank ≥ 2^(m/2)**, so the operator route can never beat √2·2^(−m/2), which is **2^(−1/4) = 0.8409 per trit**. It can't reach the measured 0.793.
- (b) Tr ≥ the diagonal = 2^(m−1)·4^m = 8^m/2.
- (c) The only unconditional upper bound: for fixed A, the map A′ ↦ u is injective, so Tr ≤ 2^(m−1)·Σ_u|G_m(u)|² = 12^m/2. Bounding Tr below 9^m would need to show that the inverses of Cantor elements don't line up with the Cantor set's own additive structure. That's the original problem in different clothes.
- (d) **v is a fixed vector**, so ‖Mv‖ ≤ σ‖v‖ only throws information away. ‖Mv‖² = Σ_A|G_m(βA⁻¹)|² = W_m(β) is exactly the sum Build 278 bounded, by extending A to all units.

**CONDITIONAL:** if Tr ≤ K·m·8^m were proved, σ ≤ (Km)^(1/4)·2^(3m/4), and M_s ≤ √2·(Km)^(1/4)·2^(−m/2)·2^(m/4). That's **2^(−1/8) = 0.9170 per trit**, up to the m^(1/4) factor. That is the brief's number, and it's the best this route can promise. Measured σ grows about 1.57 per m, which would be 0.886 per trit (MEASURED).

### E1.3 Where the cancellation actually is (MEASURED)

Define T(split) = max_h Σ_(A∈C_(k+1)) |Σ_(B∈D_(s−k−1)) χ(A + 3^(k+1)B)| / |E_s|. That's the triangle inequality applied at the split, before any bounding.

| s | k+1 = 1 (= M_s) | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| 10 (all h) | 0.133 | 0.140 | 0.146 | 0.157 | **0.178** (half-way) | 0.246 | 0.346 | 0.426 | 0.500 |
| 12 (1030 h) | 0.076 | 0.076 | 0.079 | 0.093 | 0.109 | **0.123** (half-way) | 0.178 | 0.246 | 0.346 |

The half-way triangle value (0.123 at s = 12) is already 1.6× the truth, and Build 278's proved bound there is 0.258. **Almost all the remaining cancellation lives in splits with B longer than A**, where multiplying is no longer adding. That's exactly where the next result says energy counts can't follow.

### E1.4 Route 1B(i): unbalanced square-term split (PROVED in the energy framework)

**Proposition 1.3.** In the power-averaging framework (sum over A, extend the inner sums to all units mod 3^m, count energy), move one trit from A to B: k + 1 → k, m → m + 1. That multiplies the bound by (6λ_q/4^q)^(1/2q) ≥ 2^(1/2q) > 1. This holds **even if the square term is ignored**, i.e. even granting the inner sum the linear-phase energy.

*Proof.* The A-count factor loses 2^(1−1/2q) and the energy factor gains (3λ_q)^(1/2q), while |E_s| is unchanged. The ratio is (6λ_q/4^q)^(1/2q), and λ_q ≥ 4^q/3 (Proposition 1.2). ∎

The factors are 1.732, 1.225, 1.127, 1.091 for q = 1…4. **Mechanically:** A shrinks by 2 per trit, but the unit group it has to be extended to grows by 3 per trit, and no higher power closes that gap. The square-term phase is real (P0 #15), and E1.3 shows the cancellation is real. But reaching it needs a statement about the specific set {A⁻¹ : A ∈ C_(k+1)} that isn't an energy count. *(HEURISTIC: differencing over B turns the square term into a bilinear phase in (B − B′)(B + B′) over the Cantor set. I didn't find a closed count for it.)*

### E1.5 Local energy: where Build 278 really lost (COMPUTER-ASSISTED)

**Lemma 1.4 (class energy; PROVED).** For a unit c and j ≤ m:

  Σ_(u ≡ c mod 3^j) |G_m(u)|² = 6^(m−j)·|G_j(c)|².

Hence W_m(β) := Σ_(A∈C_m)|G_m(βA⁻¹)|² ≤ 6^(m−j)·W_j(β mod 3^j).

*Proof.* Expand, and sum u = c + 3^j t over t first. That forces B ≡ B′ mod 3^(m−j), so the bottom m − j digits agree (2^(m−j) ways). The top j digits give |G_j(c)|². Every A ∈ C_m reduces mod 3^j into C_j, and distinct A give distinct βA⁻¹ mod 3^m. ∎

The same argument at the fourth power (no carries, q = 2 ≤ 2) gives V_m ≤ 18^(m−j)·V_j. I computed W*_j = max_β W_j(β) exactly in floats, over all units β, by a correlation in discrete-log coordinates, for j ≤ 16:

| j | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 |
|---|---|---|---|---|---|---|---|---|
| W*_j / unit energy 2·6^(j−1) | 0.490 | 0.342 | 0.209 | 0.123 | 0.0717 | 0.0414 | 0.0235 | **0.01464** |
| W*_j / (4^j/2) | 0.73 | 1.15 | 1.59 | 2.11 | 2.75 | 3.58 | 4.57 | 6.41 |
| proved M_(2j) from W*_j | 0.429 | 0.268 | 0.158 | 0.091 | 0.052 | 0.030 | 0.017 | 0.0099 |
| exact M_(2j) | 0.409 | 0.213 | 0.076 | 0.032 | — | — | — | — |

So for every s ≥ 32, **M_s ≤ 0.0988·(√3/2)^(⌊s/2⌋)**, against Build 278's 0.8165. Same rate, 8.3× smaller constant. Build 278 paid a factor (3/2)^j by extending 2^(j−1) Cantor inverses to all 2·3^(j−1) units, and the table shows that loss was real.

**MEASURED, not proved:** W*_j grows by 4.6 to 4.8 per level (4.76 at j = 16, creeping up), against 6 for the unit energy and 4 for a random set. If W*_m ≤ K·4.8^m held for all m, the square-root step alone would give about **0.878 per trit** (CONDITIONAL on that growth, which isn't proved).

**Verdict E1:** the base-3 *rate* 0.9306 is the proved floor of every half-way energy method in this build, and also of the brief's two proposed escapes (higher powers and unbalanced splits). What moves is the **constant**, and that pays off in E2.

---

## E2. The crossover ladder

### E2.1 Folded identity (PROVED; asserted)

Every n ∈ E_R is even. Put n = 2j, j ∈ ℤ/Q with Q = 3^(R−1). The block [0, P_r) becomes j < 3^(r−1). Then

  Δ(r, g) = (1/Q) Σ_(h mod Q, 3^g∤h) F(h)·conj(S̃(h)), S̃(h) = Σ_(j<3^(r−1)) e(hj/Q),

with |S̃(h)| = |sin(πh/3^g)| / |sin(πh/Q)|. Checked against the direct count for seven (r, g) cases with r + g ≤ 12.

### E2.2 The kernel, sharpened (PROVED)

- **1/sin(πx) ≤ 1/(πx) + (1 − 2/π) on (0, ½].** *Proof:* f(x) = 1/sin(πx) − 1/(πx) is increasing. With y = πx, f′ ≥ 0 iff sin y·tan y ≥ y². The product of the bounds sin y ≥ y − y³/6 and tan y ≥ y + y³/3 is y² + y⁴/6 − y⁶/18 ≥ y² for y² ≤ 3. Then f(½) = 1 − 2/π. ∎ This is the 2/π constant the brief guessed.
- **Sine weights.** On frequencies 3^g ∤ h the numerator |sin(πh/3^g)| is periodic, with mean c_g = 0.5774, 0.4377, 0.4259, 0.4246, 0.4244 for g = 1…5, where Build 278 used 1. Partial sums of (weight − mean) are periodic and bounded. Summing by parts turns Σ weight/h into c_g·ln X + (exact head up to 2·10⁶) + (2 × max swing)/X₀.
- **Level tower per shell.** Shell v = v₃(h) gets B(R − v), not the worst level B(r + 1). Since B(R − v)·3^(−v) falls with v, the v = 0 shell dominates.
- **Energy tail.** For |h| > H, square-root averaging against the exact energy Σ|F|² = Q·2^(R−1) gives tail ≤ 3^g·√((3/2)^(R−1)·(1/(4H) + P₂/H²)) relative to the main term, using the mean ½ of sin².

### E2.3 Theorem (PROVED; V4 COMPUTER-ASSISTED)

For all r, g ≥ 1 and every H ≥ 1, with Q = 3^(r+g−1):

  |Δ(r,g)| / (2^(r−1)(2/3)^g) ≤ 3^g Σ_(v<g) B*(r+g−v)·[ (2/(π3^v)) Σ_(h′≤H/3^v, 3∤h′) |sin(πh′/3^(g−v))|/h′ + 2(1−2/π)H/(3^v Q) ] + 3^g √((3/2)^(r+g−1)(1/(4H) + P₂/H²)),

where B* is any proved bound on M_s. The first r from which this is ≤ ½ (checked through r = 260, and decreasing beyond that because B* decays exponentially while the bracket grows only linearly in r):

| variant | what it adds | r₀(g = 1, 2, 3, 4, 5) | status |
|---|---|---|---|
| V0 | Build 278 exactly | **85, 103, 121, 139, 155** (reproduced) | PROVED |
| V1 | fold + 2/π constant + sine weights | 69, 89, 107, 123, 141 | PROVED |
| V2 | + level tower per shell | 69, 88, 105, 121, 137 | PROVED |
| V3 | + energy tail, optimised H | 57, 77, 94, 110, 127 | PROVED |
| **V3P** | + one-class energy (B278/√2) | **51, 71, 89, 105, 121** | **PROVED by hand** |
| **V4** | + exact M_s (s ≤ 16), local energy W*_j (j ≤ 16), fourth-power constant | **25, 42, 60, 78, 94** | **COMPUTER-ASSISTED** |

At the rows with exact data (g = 1), relative to the main term:

| r | V0 | V3P | V4 | measured \|Δ\|/main |
|---|---|---|---|---|
| 9 | 12.99 | 2.66 | 1.49 | 0.0097 |
| 13 | 13.68 | 2.50 | 0.74 | 0.0006 |
| 15 | 13.55 | 2.39 | 0.53 | 0.0015 |
| 30 | 9.62 | 1.47 | 0.33 | — |
| 40 | 6.20 | 0.91 | 0.18 | — |

**Honest size:** the computer-assisted bound comes within 7% of certifying at r = 15. The truth is still about 300× smaller. The surviving loss is max × kernel: every frequency is charged the worst-case character sum.

### E2.4 Uniform range (PROVED)

With the tower, the error is 3^g·B(r+g)·O(r+g), and B(R) ~ (3/4)^(R/4). That is o(main term) iff g·ln 3 < ((r+g)/4)·ln(4/3), i.e.

  **g ≤ c·r for any c < ln(4/3)/(4 ln 3 − ln(4/3)) = 0.07005** (Build 278: 0.06546).

The reason is that the deepest shell now uses level R = r + g, not r + 1. It's a small improvement. A solution still needs g ≈ 0.63n − r.

---

## E3. Every odd prime base, and base 5 {0,1,2}

### E3.1 Theorem (PROVED): {0,1} digits in any odd prime base

Let p be an odd prime with 2^o ≢ 1 (mod p²), where o = ord_p(2). Every p ≤ 31 qualifies (asserted). Set P_s = o·p^(s−1), let E_s = {n mod P_s : the bottom s base-p digits of 2^n are in {0,1}}, and let M_s^(p) = max_(p∤h) |F_s(h)|/|E_s|, where F_s is taken over ℤ/p^(s−1) after writing n = oj.

**(i)** For every q ≥ 1, M_s^(p) ≤ 2^(1/2q)·θ_q^(⌊s/2⌋) with θ_q = (p·R_q/2^(2q+1))^(1/2q).
**(ii)** R_q ≤ (4^q/p)(1 + (p−1)cos^(2q)(π/p)). So θ_q < 1 as soon as (p−1)cos^(2q)(π/p) < 1, and that happens for some q in **every** such base.
**(iii)** Hence |E_(r+g) ∩ [0,P_r)| / |E_r| → (2/p)^g for every fixed g, uniformly for g ≤ c_p·r.

*Proof.* (i) Every unit with {0,1} digits has bottom digit 1, so C_s ⊂ 1 + pℤ. That subgroup is cyclic of order p^(s−1) and generated by 2^o: if 2^o = 1 + pt with p ∤ t, then raising to the p^j-th power gives 1 + p^(j+1)t mod p^(j+2) (binomial expansion, p odd). So n = oj ↦ 2^n maps E_s onto C_s, and |E_s| = 2^(s−1). This holds even when 2 is not a primitive root: in base 7 the group ⟨2⟩ has index 2, but it contains 1 + 7ℤ. The character χ(x) = e(h·log_(2^o)x/p^(s−1)) is faithful on 1 + pℤ iff p ∤ h. Build 278's split goes through verbatim: x = A(1 + p^(k+1)BA⁻¹), and multiplying is adding above the half-way digit. That gives F = Σ_A χ(A)·G_m(βA⁻¹) with distinct units βA⁻¹. Then use power averaging and Lemma 1.1(a, b). (ii) Pick out the residue class with the roots of unity: Σ_(j≡a) C(2q,j) = (1/p)Σ_t e(−ta/p)(1 + e(t/p))^(2q), and |1 + e(t/p)| = 2|cos(πt/p)| ≤ 2cos(π/p) for t ≢ 0. (iii) Build 278's block identity, the level tower (each survivor has exactly 2 lifts per level), and the kernel bound all carry over with 3 → p. ∎

| p | ord_p(2) | best q | per-m θ | **per trit** | q from (ii) | slope c_p | zero-carry ratio at q = p − 1 |
|---|---|---|---|---|---|---|---|
| 3 | 2 | 1 (= 2) | 0.866025 | **0.930605** | 1 | 0.07005 | 0.5625 |
| 5 | 4 | 5 | 0.953339 | **0.976391** | 4 | 0.01507 | 0.6836 |
| 7 | 3 | 9 | 0.976621 | **0.988241** | 9 | 0.00612 | 0.7896 |
| 11 | 10 | 23 | 0.990666 | **0.995322** | 28 | 0.00196 | 0.9691 |
| 13 | 12 | 33 | 0.993334 | **0.996662** | 43 | 0.00131 | 1.0477 |
| 17 | 8 | 56 | 0.996113 | 0.998055 | 81 | 0.00069 | 1.1896 |
| 31 | 5 | 188 | 0.998834 | 0.999417 | 331 | 0.00017 | 1.5900 |

(Full list to p = 31 in `raw/E3.txt`. With the exact growth rate λ_q in place of R_q, the rates improve only in the 5th digit, e.g. base 5: 0.976338.)

**Measured vs proved (all asserted proved ≥ measured):** base 5: s = 10, 0.418 / 0.843. Base 7: s = 8, 0.732 / 0.940. Base 11: s = 7, 0.897 / 0.985. **Base 13: s = 2…7: 0.971, 0.971, 0.959, 0.951, 0.946, 0.923** against proved 0.989 at s = 7. Base 13 really does decay, and now it's proved.

**Mechanically, why carries help instead of hurting:** carries scramble the column sums, so the 2q-tuples spread over residues mod p^m. The collision count can't fall below 4^(qm)/p^m (square-root averaging), and the residue-class filter shows it gets within a factor 1 + (p−1)cos^(2q)(π/p) of that floor. At the floor, the ratio is exactly ½. The zero-carry window was just the region where the count is easy to write down.

### E3.2 Base 5, digits {0,1,2}: the two-coset proof (PROVED)

Here 2 is a primitive root mod 5^s, P_s = 4·5^(s−1), and C_s = {x : digits in {0,1,2}, bottom digit 1 or 2}, with |C_s| = |E_s| = 2·3^(s−1). The bottom digit picks the coset of U₁ = 1 + 5ℤ: x ≡ 1 means x ∈ U₁, and x ≡ 2 means x ∈ 2U₁. For 5 ∤ h, χ is faithful on U₁ (χ(16) = e(h/5^(s−1))), so ψ(w) = χ(1 + 5^(k+1)w) is a faithful additive character. Both cosets factor the same way, x = A(1 + 5^(k+1)BA⁻¹), so

  F_s(h) = Σ_(A∈C_(k+1)) χ(A)·G_m(βA⁻¹), G_m(u) = Π_(i<m)(1 + e(u5^i/5^m) + e(2u5^i/5^m)),

with the A from **both** cosets giving distinct units βA⁻¹ mod 5^m. The unit energy is 15^m − 9·15^(m−1) = 6·15^(m−1) (exact, asserted m ≤ 6). Square-root averaging gives

  **M_s ≤ (3√12/(2√45))·(√45/9)^(⌊s/2⌋) = 0.7746·0.74536^(⌊s/2⌋), i.e. 0.86334 per trit,**

for odd and even s alike (odd s: each residue gets 3 lifts, and |E_s| grows by 3). Measured / proved: s = 2: 0.369 / 0.577 … s = 9: 0.0328 / 0.2391 (asserted). The fourth power is worse here: (5·19/3⁵)^(1/4) = 0.7907 per m. With the tower (3 lifts per level), **|E_(r+g) ∩ [0,P_r)| / |E_r| → (3/5)^g for every fixed g. PROVED**, and Build 278's HEURISTIC control row is closed. Small cases: count/main = 1.019, 0.988, 1.060, 1.080, 1.097, 1.019 for (r, g) = (3,1), (4,1), (5,1), (4,2), (5,2), (6,1).

---

## Lethal-control gauntlet

| Control | What happened | Verdict |
|---|---|---|
| **Base 4** | 2 isn't a unit, so there's no cyclic group for n ↦ 2^n to walk around and no characters. Every n ≥ 2s survives s digits (asserted s ≤ 5). | **Passed:** the engine is silent where #406's analogue has infinitely many solutions. |
| **Base 5 {0,1}**, \|D\|² = 4 < 5 | Build 278's square engine fails (1.118 per m). The fourth power gives 0.9920 per trit, the eighth 0.97651, and q = 5 (with carries) **0.97639**. | **Now PROVED** to decay. The block law (2/5)^g holds for every fixed g. |
| **Base 5 {0,1,2}** | Two-coset proof, 0.86334 per trit. | **PROVED** (was HEURISTIC). |
| **Base 7 {0,1}**, 4 < 7, ⟨2⟩ of index 2 | C_s ⊂ 1 + 7ℤ ⊂ ⟨2³⟩. **0.98824 per trit** (q = 9). | **PROVED.** |
| **Every odd prime base** | E3.1: proved decay for all p with 2^(ord) ≢ 1 mod p². | **Lethal in the useful sense: the method uses nothing special to 3.** Base 5, where only n = 0 is known, gets the same kind of theorem. So it can only ever say "in proportion", never "finitely many". Bucket C. |
| **Collatz multiplicative-character twin** | Not applicable. In base 2 the only proper digit sets are {0} and {1}, which leave one residue per level, so there is no Cantor set to act on. | n/a |
| 5x+1, negative cycles, B₃, halving, rational ghosts | Not run: none of E1–E3 touches the Collatz map. | — |

---

## Verdict and Audit 269 placement

### Before / after

| Quantity | Build 278 | Build 279 |
|---|---|---|
| Proved base-3 rate ρ₃ | (3/4)^(1/4) = 0.930605 per trit | **0.930605, now proved to be the floor of every half-way power-averaging bound** (any q) and of unbalanced energy splits |
| Constant in M_s ≤ K(√3/2)^(⌊s/2⌋) | √(2/3) = 0.8165 | **0.5774 PROVED**; **0.0988 COMPUTER-ASSISTED** (s ≥ 32; exact table below) |
| Best rate the brief's operator route could ever give | — | 0.8409 (PROVED floor); 0.9170 CONDITIONAL on an unproved trace bound |
| Uniform range g ≤ c r | c < 0.0655 | **c < 0.0700** |
| Crossover r₀(g = 1…5) | 85, 103, 121, 139, 155 | **51, 71, 89, 105, 121** (PROVED); **25, 42, 60, 78, 94** (COMPUTER-ASSISTED) |
| Bases proved for {0,1} block equidistribution | 3 | **every odd prime p with 2^(ord_p 2) ≢ 1 mod p²** (table to p = 31) |
| Base 5 {0,1,2} | HEURISTIC | **PROVED** (0.86334 per trit) |

### Status / bucket / closure axis

| Finding | Status | Bucket | Closure axis |
|---|---|---|---|
| Zero-carry 2q-energy C(2q,q)^m, unit energy formula | **PROVED** + asserted | C (tool) | — |
| Carry-automaton bound Ẽ ≤ R_q^m; λ₃ = 13 + √79 | **PROVED**; DP = brute COMPUTER-ASSISTED | C (tool) | — |
| Base-3 half-way floor √3/2 per m for all q | **PROVED** | C | Aperiodic side |
| Fourth-power constant 2^(−1/4); one-class factor 1/√2 | **PROVED** | C | — |
| Tr((MM*)²) ≲ 8^m | **Fails** (MEASURED ≈ (½ + (m−1)/8)·8^m; unproved) | C | — |
| Operator-norm floor 0.8409 per trit | **PROVED** | C | — |
| Rate 0.917 via trace | **CONDITIONAL** (trace ≤ K·m·8^m) | C | — |
| Unbalanced split worsens every energy bound | **PROVED** (linear-phase model); square-term version HEURISTIC | C | — |
| Square-term phase law at 3(k+1) ≥ s | **PROVED** + asserted s = 9, 12, 15 | A (3-adic digits) | — |
| Where the cancellation lives (E1.3 table) | MEASURED | C | — |
| Local energy W*_j, j ≤ 16; M_s ≤ 0.0988(√3/2)^m | **COMPUTER-ASSISTED** | C | — |
| W*_j growth ~4.6–4.8 per level, giving ~0.878 per trit | MEASURED → CONDITIONAL | C | — |
| Crossover ladder V0–V3P | **PROVED** | C | Aperiodic, distributional |
| Crossover V4 | **COMPUTER-ASSISTED** | C | Aperiodic, distributional |
| Uniform slope 0.0700 | **PROVED** | C | — |
| Every odd prime base, {0,1} digits: decay + (2/p)^g block law | **PROVED** | C | **Aperiodic side, distributional** |
| Base 5 {0,1,2}: decay + (3/5)^g block law | **PROVED** | C | Aperiodic, distributional |
| Base 13 real decay s ≤ 7 | MEASURED | C | — |

**What it means.** The aperiodic-side theorem Build 278 opened now holds in every odd prime base, with a far better constant and a 3–4× smaller crossover. That's real progress on Bench #2's "even spreading" question. But it confirms what Bucket C predicts. The method works the same in base 5, where nothing special is known, and in base 13. It reads proportions, and its reach in offset (g ≤ 0.07r) is nowhere near the g ≈ 0.63n − r that an actual solution needs. The rate is stuck at 0.9306 for any energy method, because the 2^(m−1) Cantor inverses are a sparse subset of the units, and every energy count pays to extend them to the full group. E1.5 measures that price directly: it's the (3/2)^j column.

## Standing wall

- Loop floor: **unchanged at 10,781,274 ups** (Build 118).
- #406: **unchanged at 2N^(log₃2)** (Build 268).
- Wall break: **no.**

---

## On the bench

1. **Prove W*_m ≤ K·5^m (or anything below 6^m) for all m.** Any growth rate w < 6 gives the rate (2w)^(1/4)/2 per trit. It's a statement about inverses of Cantor elements and the digit product, and it's the one quantity E1 isolates as *the* loss. A self-similar recursion in m (Lemma 1.4 already relates level m to level j) might close it.
2. **Prove the trace shell law** (each valuation shell ≈ 8^m/8). That gives 0.917 per trit. It's weaker than item 1, but it's a cleaner counting statement.
3. **Use the cancellation across frequencies, not the max.** E2's V4 is 300× above the truth at r = 15. A second-moment bound over h *inside* each level, rather than max × kernel, is where the remaining constant is.
4. **Base-p crossovers.** E3.1 gives a theorem in every base, but the constants (rates 0.976 to 0.9994) make crossovers astronomically large past base 5. A local-energy table per base would sharpen them the same way E1.5 did for base 3.
