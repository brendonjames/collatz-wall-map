# Build 373: the finite kernel is exact, mirror-symmetric, and blind. Every machine has local ghosts, so no pointwise bound can work, but a 5-bit balance condition with an exact constant does

Folder: `mirrorodd373/`. Synced from `coinmix343/` (scanner, the 5-bit law, the mirror split), `physpart327/` (the free-desert lemma), `walshcoin305/` (the mirror). "The tilted measure" means each depth-n node carries weight ρ^S₂ with ρ = ½, exactly as in 343.

Engines:
- `scripts/kernel373.c`: the k-step finite kernel. For every residue u mod 2^K and every phase h, it enumerates all 2^k child paths with exact integer weights. It runs on B₃,₂, B32P, B₅,₂, B₅, B₅,₃ and the halving wire.
- `scripts/tree373.c`: the real tree to depth 28 on B₃,₂, B32P and B₅,₂. It records the tilted law of z mod 2^17 per depth and exact counts mod 2^11 to depth 22, and it checks the kernel's coin against the true coin at every node.
- `scripts/ana373.py`, `scripts/ghostmass373.py`: analysis.

## The short version

1. **The k-step law is exact (PROVED, plus 0 mismatches on 5.4·10⁸ nodes × 4 horizons × 3 machines).** From u = z_(m−k) mod 2^(2+3k), the k child choices and the phase h = 9^(m−k) mod 2^(2+3k), every coin c_(m−k), …, c_m is fixed. M_k reads only u mod 2^(3k−1), as the brief said. The brief's ratio formula d_m = Σπ·D_k / Σπ·M_k holds exactly: **63 of 63 exact rational equalities** (k = 1, 2, 3; m ≤ 22; all three machines).
2. **Under the uniform law on u, everything is perfectly balanced (PROVED).** The k+1 coins along any fixed path are independent and uniform. That gives three exact sums: Σ_u D_k = 0, Σ_u X_k = ¼·Σ_u M_k, and Σ_u M_k = 2^K·(27/32)^k. All three hold in every phase checked (k ≤ 4 all phases, k = 5 sampled), with 0 failures. So a balanced input gives d = 0 and X = ¼ exactly, and the whole 1/9 question is about how far the tilted law of z sits from uniform.
3. **Pointwise bounds are dead at every k, and the reason is 2-adic (PROVED).** The free branch has a 2-adic fixed point with coin 0 on every machine of this shape:
   - −5 and −9 on B₃,₂;
   - 7 and −5 on B32P;
   - −5/17 and −1/17 on B₅,₂.

   Those residues coast for free inside the finite table forever, so M_k ≥ 1 at them for every k. The subtree identity M_(k+1) = ¾M_k + (3/8)X_k then forces the running average of X_j/M_j at a ghost to be **≥ 2/3**. The worst-case D/M over residues is **1** at every k ≤ 5 (all 2^k paths landing on coin 0). At the ghost −5 the phase-averaged D/M falls from 0.33 to 0.20 over k = 1..12, and it stays above 1/9 in 93% or more of phases.
4. **Your local ghost equivalence is real, and it's bigger than you guessed (MEASURED).** The kernel can't tell an integer ghost from a 2-adic one:
   - B₃,₂'s −5 and B₅,₂'s −1/17 have the same phase-averaged M (2.186843 at k = 6);
   - B₃,₂'s −9 and B₅,₂'s −5/17 match the same way (4.247372).

   B₅,₂ has no integer ghost at all, and locally it looks identical. It isn't literally the same as B32P's ghost 7, because the side branches differ (D/M is 1/3 vs 2/3 at k = 1), but the 2/3 running-average floor is identical.
5. **The difference is entirely in the mass (MEASURED).** On B₃,₂ the ghost residues carry about their uniform share at every resolution: π(−5 mod 2^17) = 6.1·10⁻⁶ against 7.6·10⁻⁶ uniform at n = 28. On B32P the residue 7 carries **0.28 at every resolution** from 2⁵ to 2¹⁷.
6. **The brief's bad-ball reduction is true but useless; a total-variation reduction works (PROVED implication, MEASURED hypothesis).**
   - **Bad-ball.** The bad set is not a small ball around the ghosts. It's 12–41% of all residues at every k ≤ 5, because D/M concentrates only slowly. The bad-ball threshold θ′ is 3·10⁻⁴ to 1.4·10⁻², and the measured bad mass is 0.14–0.40.
   - **Total-variation.** Since the uniform law gives d = 0 exactly: **if TV(z_(m−1) mod 32, uniform) < 0.0300 under the tilt, then d_m < 1/9.** For X < 2/3 directly, the bar is 0.0708.
   - **Measured.** On B₃,₂ that TV drops below 0.0300 at n = 17 and stays below through n = 28 (0.0032 at n = 28), decaying about ×0.82 per level. B₅,₂ does the same from n = 18. On B32P it is stuck at 0.45–0.53.
7. **Going deeper in k makes it worse, not better (MEASURED).** The thresholds shrink (0.030, 0.017, 0.011, 0.007 for k = 1..4), while the TV at the finer resolution 2^(2+3k) is far larger (for m = 28: 0.0049, 0.016, 0.054, 0.16). The best horizon is k = 1. The 1/9 target is therefore a statement about **five bits of z**, not about a deep finite matrix.

The empty cell is still empty. What changed is the shape of the open problem: it is now "the tilted law of z mod 32 is within 0.03 of uniform from some depth on", with an exact constant and a proved implication.

---

## P0. Premises

### P0.1 The k-step finite law (PROVED, exhaustively checked)

For B₃,₂, B32P and B₅,₂, P ∈ {9, 25} is ≡ 1 mod 4, so the coin of a node with image z at depth n is c = (3 − z) mod 4. It reads z mod 4. The child with t = c + 4s has image z′ = (P(z + tP^n) + e)/8, where e depends on the class of z + tP^n mod 8.

So z′ mod 2^a is fixed by the numerator mod 2^(a+3), which is fixed by z mod 2^(a+3), t, and P^n mod 2^(a+3). Induction on j: **z_(n+j) mod 2^(2+3(k−j)) is a function of (u, s₀, …, s_(j−1), h)**. At j = k that is z_(m) mod 4, i.e. the coin c_m. The weight coins c_n, …, c_(m−1) need only z_(m−1) mod 4, so **M_k reads u mod 2^(3k−1)**. Both statements are checked:
- the dumps satisfy M[u] = M[u mod 2^(3k−1)] in every phase;
- the tree scanner recomputed every coin from its k-th ancestor's residue at every node of depth ≤ 28: **536,870,896+ nodes per horizon, k = 1, 2, 3, 4, on all three machines, 0 mismatches** (`raw/P0_determinism.txt`).

**The phase matters.** h = 9^(m−k) mod 2^K runs through all 2^(K−3) units ≡ 1 mod 8 as m varies (9 generates that group). So "for all m" means "for all phases": 4, 32, 256, 2048, 16384 phases at k = 1..5.

### P0.2 The exact ratio (PROVED, exact rational check)

Split every depth-m node by its depth-(m−k) ancestor. The tilted weight factors as (ancestor weight) × (path increment), and the coin at the end is the kernel's coin. Grouping ancestors by residue gives

**Z_m·p_c(m) = Σ_u π̃_(m−k)(u)·Σ_s ρ^ΔS(s)·𝟙[c_m(u, s) = c]**, so **d_m = Σ_u π(u)D_k(u) / Σ_u π(u)M_k(u)**.

Here π̃ is the unnormalised tilted mass of the residue class. Checked as an exact rational equality from the integer tree counts (`raw/ANA373.txt` section B): **B₃,₂ 21/21, B32P 21/21, B₅,₂ 21/21**.

### P0.3 The uniform input is perfectly balanced (PROVED)

Fix the path s. For fixed u mod 8, the map u ↦ (P(u + th) + e)/8 mod 2^(K−3) is an affine bijection from the 2^(K−3) residues ≡ u (mod 8) onto ℤ/2^(K−3). It's affine with odd slope, and t and e are fixed by u mod 8. So under the uniform law on u:
- the low 3 bits of u are uniform;
- z_(n+1) mod 2^(K−3) is uniform **and independent of them**.

c_n reads only the low 2 bits, so c_n is independent of everything downstream. Inducting, **the coins c_n, …, c_m along any fixed path are independent and uniform on {0, 1, 2, 3}**. Three exact consequences follow.
- **Σ_u M_k = 2^K·(27/32)^k** in ρ = ½ units. Each level contributes E_c[ρ^S₂(c)]·(1 + ρ) = (9/16)(3/2) = 27/32.
- **Σ_u D_k = 0.** The last coin is independent of the weights, and P(0) = P(3).
- **Σ_u X_k = ¼Σ_u M_k**, since 2·¼ − ¼ = ¼.

All three hold in every phase: k = 1..4 all phases and k = 5 in 64 phases, on all three machines, **0 failures**. For B₅ the analogue Σ P₀ = ½Σ M holds in every phase (`raw/CTRL_B5.txt`).

So the tilted measure gives d = 0 and X = ¼ exactly whenever it is uniform on z mod 2^K. That is 343's "balanced bits give a uniform coin", now with exact sums attached.

### P0.4 The subtree step identity (PROVED)

(1 + ρ)ρ^S₂(c) at ρ = ½ is 3/2, 3/4, 3/4, 3/8 for c = 0..3. That is ¾ + (3/8)(2·𝟙[c=0] − 𝟙[c=3]). Applying it at the last level of a k-step subtree:

**M_(k+1)(u) = ¾·M_k(u) + (3/8)·X_k(u)**, the same residue u, the same phase.

So X_k/M_k = (8/3)(M_(k+1)/M_k − ¾), exactly 343's ratio law, but now local to one residue.

---

## E1. The pointwise picture

### E1.1 The worst residues (`raw/SCAN_k1_4.txt`, `raw/SCAN_B32_k5_all.txt`)

| k (B₃,₂) | residues × phases | max D/M | max X/M | residues with D/M ≥ 1/9 | with X/M ≥ 2/3 | M range |
|---|---|---|---|---|---|---|
| 1 | 32 × 4 | 1 | 2 | 37.5% | 37.5% | 0.375 – 1.5 |
| 2 | 256 × 32 | 1 | 2 | 37.5 – 57.8% | 26.6 – 37.5% | 0.141 – 2.25 |
| 3 | 2048 × 256 | 1 | 2 | 27.5 – 51.2% | 8.4 – 36.1% | 0.053 – 3.38 |
| 4 | 16384 × 2048 | 1 | 2 | 19.4 – 47.7% | 3.4 – 35.1% | 0.022 – 4.64 |
| 5 | 131072 × 16384 | 1 | 2 | 14.5 – 45.9% | 1.8 – 33.8% | 0.010 – 6.19 |
| 6 (sampled) | 1048576 × 128 of 131072 | 0.94 | 1.90 | 9.7 – 40.3% | 0.8 – 22.2% | 0.0081 – 5.75 |

D/M = 1 means every one of the 2^k paths lands on coin 0. Such residues exist at every k ≤ 5 (at k = 5: u = 2652 in phase n = 4092, all 32 paths). So the brief's one-shot finite check, "max_u [D_k − (1/9 − ε)M_k] ≤ 0 for some k", **fails at every k ≤ 5** (COMPUTER-ASSISTED, exact integer comparisons). B32P and B₅,₂ look the same: maxima 2/3 and 1 at k = 1, and 1 / 1 at k = 2..4; at k = 5 (512 phases) 2/3 and 0.998, with 41% and 47% of residues at D/M ≥ 1/9 (`raw/SCAN_k5_ctrl.txt`).

### E1.2 The local ghosts (PROVED existence, MEASURED profile)

**Lemma.** Take a free branch y ↦ (Py + e)/8 (t = 0, so the coin must be 0, i.e. y ≡ 3 mod 4). It has the fixed point g = −e/(P − 8). P − 8 is odd, so g is a 2-adic integer. If g sits in the right class mod 8 with coin 0, then for every K and every phase, the residue g mod 2^K has the free path s = 0^k with all k+1 coins 0 and weight 1. So **M_k(g) ≥ 1 for every k**.

| machine | ghost residues (2-adic) | integer? |
|---|---|---|
| B₃,₂ | −5 ((9g+5)/8 = g), −9 ((9g+9)/8 = g) | yes |
| B32P | −5, 7 ((9g−7)/8 = g) | yes |
| B₅,₂ | −5/17, −1/17 | **no** |

**The running-average floor (PROVED).** From P0.4 and ln x ≤ x − 1:

ln M_k(g) ≤ Σ_(j<k) (3/8)(X_j(g)/M_j(g) − 2/3),

so the **average of X_j(g)/M_j(g) over j < k is ≥ 2/3 + (8/3)·ln M_k(g)/k ≥ 2/3**. Consequently no bound X_k ≤ (2/3 − δ)M_k at all residues can hold for all k ≥ k₀. Since X ≤ ½M + (3/2)D pointwise, no bound D_k ≤ (1/9 − ε)M_k can either. This is 327's free-desert lemma in kernel form, and it holds on **every** machine, including B₅,₂, which has no integer ghost.

**The ghost profile, k = 1..12** (`raw/GHOST_B32.txt`, `raw/GHOST_ctrl.txt`, `raw/GHOST_B52_2adic.txt`; 4096 phases per k):

| k | B₃,₂ −5: mean M | mean D/M | D/M ≥ 1/9 | B₃,₂ −9: mean M | B₅,₂ −1/17: mean M | B₅,₂ −5/17: mean M | B32P 7: mean M | mean D/M |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.5000 | 0.333 | 100% | 1.5000 | 1.5000 | 1.5000 | 1.5000 | 0.667 |
| 2 | 1.6875 | 0.296 | 100% | 2.2500 | 1.6875 | 2.2500 | 1.8750 | 0.531 |
| 4 | 1.9791 | 0.252 | 98.5% | 3.4243 | 1.9797 | 3.4161 | 2.4555 | 0.411 |
| 6 | 2.1868 | 0.229 | 96.3% | 4.2474 | 2.1868 | 4.2474 | 2.8737 | 0.350 |
| 8 | 2.3347 | 0.216 | 94.4% | 4.8382 | 2.3347 | 4.8359 | 3.1691 | 0.318 |
| 10 | 2.4406 | 0.206 | 93.9% | 5.2580 | 2.4400 | 5.2540 | 3.3794 | 0.297 |
| 12 | 2.5161 | 0.200 | 93.2% | 5.5565 | 2.5150 | 5.5518 | 3.5292 | 0.285 |

**Where the −5 profile goes (HEURISTIC, with an exact skeleton).**
- The free path contributes 1 to M and +1 to D.
- The last-step sibling (t = 4) always lands on coin 3 on B₃,₂. Its image is 9(h − 1)/2 ≡ 0 mod 4, because h ≡ 1 mod 8. It contributes ½ to M and −½ to D. So mean D = ½ exactly, as measured (0.4990–0.5010).
- Every earlier sibling also lands on coin 3, so its two children cost (½)(3/8) = 3/16. Below that the coins are generic, worth 27/32 per level.
- So M_∞(−5) = 1 + ½ + (3/16)·Σ(27/32)^i = 1.5 + 1.2 = **2.7**. The measured increments shrink by 0.84 per level, heading to 2.70.
- In that limit X/M → (2 − ½ + 0.3)/2.7 = **2/3 exactly**, and D/M → 0.5/2.7 = **0.185 > 1/9**.

The ghost sits **on** the boundary, which is the subtree version of B32P's running average → 2/3.

**The equivalence.** B₃,₂'s −5 and B₅,₂'s −1/17 agree within 0.05% at every k (exactly to six digits at k = 6), and −9 and −5/17 within 0.3%. The kernel is blind to whether a ghost is an integer. B32P's ghost 7 is heavier (its last-step sibling lands on a middle coin, so D = 1 exactly at k = 1, not ½), so it isn't literally B₃,₂'s −5. The brief's identification holds for the floor, not for the numbers.

### E1.3 The mirror on the kernel (PROVED, checked)

The mirror of 305/343 on images at depth n is **z ↦ h − 14 − z** on B₃,₂ (h = 9^n), with t ↦ 7 − t, s ↦ 1 − s and c ↦ 3 − c. Proof in two lines: 8h + (−14) − y has the same class mod 8 as −14 − y, and the step commutes with y ↦ −14 − y and with adding 8·9^n.

The same derivation gives the mirror for the other two machines:
- **B32P: z ↦ h + 2 − z**, from (9(c − y) − 7)/8 = c − (9y + 5)/8 ⟺ c = 2;
- **B₅,₂: z ↦ h − 6/17 − z**, from 17c = −6. This one is 2-adic only.

Full-path checks (`raw/ANA373.txt` D, `raw/GHOSTMASS373.txt`): **0 violations** of c ↦ 3 − c over all paths, k = 1..4, on all three. Since S₂(7 − t) = 3 − S₂(t), the mirror sends the weight ρ^S to ρ^(3k−S). In ρ = ½ units that is **M_k(u′; ρ) = ρ^(3k)·M_k(u; 1/ρ)** and **D_k(u′; ρ) = −ρ^(3k)·D_k(u; 1/ρ)**. The mirror reflects the tilt, as 343 found on whole words.

**On the tree.**
- At ρ = 1 the residue counts are mirror-symmetric:
  - B₃,₂: 4 mismatched counts at every depth (the two ghost words and their images);
  - B32P: 0;
  - B₅,₂: its 2-adic mirror fails on integers at the boundary, 63% of counts at n = 8 falling to 0.085% at n = 28.
- At ρ = ½ the tilted law is not mirror-symmetric. That's expected: the mirror swaps light and heavy. Its L1 asymmetry on B₃,₂ shrinks (1.48, 1.84, 0.91, 0.48 at n = 8, 16, 24, 28) as the law flattens. On B32P it stays at 1.95.

---

## E2. Two reduction theorems

### E2.1 The bad-ball form (PROVED implication, hypothesis FALSE on B₃,₂)

Let B_k = {u : X_k(u) ≥ ½M_k(u)} (that is, 2/3 − δ with δ = 1/6), and a = max X/M on B_k. Then

X_m ≤ ½ + (a − ½)·μ(B_k), with μ(B_k) = Σ_B πM / Σ πM ≤ π(B_k)·max_B M / min_u M.

So π(B_k) < θ′_k := (1/12)·min M / ((a − ½)·max_B M) gives X_m < 2/3 − 1/24.

| k | θ′_k (B₃,₂) | residues in B_k | measured π_(m−k)(B_k), m = 12..28 |
|---|---|---|---|
| 1 | 1.4·10⁻² | 37.5% | 0.37 – 0.39 |
| 2 | 3.5·10⁻³ | 27 – 41% | 0.27 – 0.39 |
| 3 | 8.7·10⁻⁴ | 16 – 40% | 0.22 – 0.40 |
| 4 | 3.0·10⁻⁴ | 12 – 39% | 0.23 – 0.30 |
| 5 | 6.1·10⁻⁴ (64 phases) | 13 – 20% | 0.14 – 0.27 |

The hypothesis fails by 2–3 orders of magnitude. The brief's picture, a bad set shrinking like 4^−k around {−5, −9}, is not what happens. Bad residues are everywhere, and the ghosts are a tiny part of the set.

The reason is concentration. D_k/M_k is a weighted average of 2^k leaf signs, and its effective number of independent leaves grows only like (27/32)²/(125/256) = **729/500 = 1.458 per level** (PROVED arithmetic, from the first and second moments of the uniform-coin weights). The spread of D/M is still about 0.2 at k = 6, larger than 1/9. A "radius around the ghosts" never forms: at k ≥ 4 even the ghost residue drops below 1/9 in a few percent of phases.

### E2.2 The total-variation form (PROVED implication)

Write e = π − U with T = TV(π, U) = ½Σ|e|. Since Σ_u U·D = 0 and Σ_u U·M = 2^K·(27/32)^k (P0.3):

**|d_m| ≤ T·(D_max − D_min) / ((27/32)^k − T·(M_max − M_min))**, all at the phase of depth m − k.

So **T < θ_k := (27/32)^k / (9(D_max − D_min) + (M_max − M_min)) ⟹ d_m < 1/9**. The X-form is the same with 5/12 in place of 1/9 and X − M/4 in place of D. Both are exact rationals per phase; the table takes the worst phase.

| k | θ_k for d < 1/9, B₃,₂ | θ_k for X < 2/3 | B32P (d) | B₅,₂ (d) |
|---|---|---|---|---|
| 1 | **0.0300** | **0.0708** | 0.0441 | 0.0300 |
| 2 | 0.0167 | 0.0389 | 0.0294 | 0.0167 |
| 3 | 0.0106 | 0.0245 | 0.0207 | 0.0113 |
| 4 | 0.0070 | 0.0158 | 0.0155 | 0.0087 |
| 5 (64 phases) | 0.0103 | 0.0224 | 0.0150 | 0.0105 |

**The measured TV of the tilted law of z_n mod 32** (`raw/GHOSTMASS373.txt`):

| n | 8 | 12 | 16 | 17 | 18 | 20 | 22 | 24 | 26 | 28 |
|---|---|---|---|---|---|---|---|---|---|---|
| B₃,₂ | 0.310 | 0.142 | 0.042 | **0.025** | 0.023 | 0.020 | 0.012 | 0.0095 | 0.0055 | **0.0032** |
| B₅,₂ | 0.339 | 0.076 | 0.040 | 0.039 | **0.026** | 0.020 | 0.012 | 0.0099 | 0.0081 | 0.0052 |
| B32P | 0.560 | 0.501 | 0.509 | 0.497 | 0.517 | 0.476 | 0.477 | 0.453 | 0.461 | 0.476 |

On B₃,₂ the condition T < 0.0300 holds at every n from 17 to 28, with ninefold room at the end. The fitted decay over n = 14..28 is **×0.817 per level** (×0.820 on B₅,₂), close to the 27/32 = 0.844 that a uniform-coin cloud would give. The X-form condition (0.0708) holds from n = 15. B32P sits at 0.45–0.53 forever, ten times over its threshold.

**Deeper k is worse (MEASURED).** At m = 28 on B₃,₂, the TV at resolution 2^(2+3k) of π_(28−k) is 0.0049, 0.0155, 0.054, 0.157, 0.377 for k = 1..5, against thresholds 0.030, 0.017, 0.011, 0.007, 0.010. Only k = 1 and k = 2 pass, and k = 1 passes with the most room. The finite kernel gets "cleaner" as k grows, but the equidistribution it needs is finer, and the second effect wins by a mile.

**So the sharpest form of the target is:**

> **(TV₅)** Under the tilted measure at ρ = ½ on B₃,₂, the law of z_n mod 32 is within total variation 0.0300 of uniform for every n ≥ n₀.
>
> **(TV₅) ⟹ d_m < 1/9 for m > n₀ ⟹ X_m < 2/3 − δ ⟹ s_min(m) ≥ αm − C.** (PROVED chain: E2.2 here, then 343's threshold lemma.)

**Why (TV₅) does not close itself (PROVED structure).** The tilted law of z_(n+1) mod 32 is a fixed function of the law of z_n mod 256 (P0.1 with k = 1), not of z_n mod 32. Every level, the equidistribution question moves three bits up. A closed contraction on a fixed finite ring isn't available. The input to the 5-bit law is always the next three bits, which is where the carry-scrambling lives. The kernel's exact balance (P0.3) says what to aim at; it can't supply the mixing.

---

## Controls (`raw/ANA373.txt`, `raw/SCAN_*`, `raw/GHOST*`, `raw/CTRL_B5.txt`, `raw/harness.txt`)

| control | what happens | verdict |
|---|---|---|
| **Positive ghost B32P** (d ≈ 0.25–0.34) | Kernel identical in kind (ghosts 7, −5; D/M = 1 residues). TV of z mod 32 stuck at 0.45–0.53 against θ = 0.044. Ghost 7 holds 0.28 of the mass at every resolution 2⁵…2¹⁷. Mirror exact on counts, maximally broken by the tilt (L1 1.95). | **caught**, and caught by the mass, not the kernel |
| **B₅** (b = 2) | Σ_u P₀ = ½Σ_u M in every phase (k ≤ 4), so even a perfectly uniform law gives the step ratio (3/2)(½ + ¼) = **9/8 > 1**. No equidistribution statement can rescue it. | correctly **supercritical** |
| **B₅,₂** (no integer mirror) | Has 2-adic ghosts −5/17, −1/17 and an exact 2-adic mirror −6/17 on the kernel (0 violations). TV < 0.03 from n = 18; d ≤ 0.02 from m = 12. | same physics as B₃,₂ |
| **B₅,₃** (b = 4) | Kernel deterministic; max P₀/M = 1 at k = 1, 2, 3; 22–39% bad residues. k = 4 (2^19 residues × 2^17 phases) not run. | consistent |
| **Negative ghosts −5, −9** | The integer nodes 9^n − 5, 9^n − 9 sit at residue h − 5, h − 9 with coin 3 (343). The *local* residues −5, −9 are populated at about their uniform share (n = 28, mod 2^17: 6.1·10⁻⁶ and 5.8·10⁻⁶ against 7.6·10⁻⁶). | the ghost residues are not where the tilt sits |
| **Halving wire** | No residue has an admissible path: empty kernel, M ≡ 0. | silent |
| **Exactness** | d_m identity 63/63 exact; uniform sums 0 failures; determinism 0 / 6.4·10⁹ checks | pass |
| `blindspot_harness.py --selftest` | SELFTEST PASSED | pass |

---

## Audit 269 placement and status ledger

| finding | status | bucket | breaks the wall? |
|---|---|---|---|
| k-step determinism from (z mod 2^(2+3k), s, 9^n mod 2^(2+3k)); M_k reads mod 2^(3k−1) | PROVED + 6.4·10⁹ node checks | A | No |
| d_m = ΣπD_k / ΣπM_k | PROVED + 63/63 exact | A | No |
| Uniform input: coins i.i.d. uniform; ΣD = 0, ΣX = ¼ΣM, ΣM = 2^K(27/32)^k | PROVED + all-phase checks | A | No |
| Subtree step identity M_(k+1) = ¾M_k + (3/8)X_k | PROVED | A | No |
| Local 2-adic ghosts on every machine; running average of X/M ≥ 2/3 at them | PROVED | A (meta no-go: pointwise finite-memory bounds) | No |
| max D/M = 1 at every k ≤ 5 (all phases); one-shot finite check fails at k ≤ 5 | COMPUTER-ASSISTED | D | No |
| Ghost D/M ≥ 1/9 in ≥ 93% of phases to k = 12; limit M(−5) → 2.7, X/M → 2/3, D/M → 0.185 | MEASURED / HEURISTIC | C | No |
| Integer and 2-adic ghosts are locally indistinguishable (B₃,₂ vs B₅,₂) | MEASURED (4+ digits, k ≤ 12) | C | No |
| Kernel mirror on all three machines (B₅,₂: 2-adic, −6/17) | PROVED + 0 violations | A | No |
| Bad-ball reduction | PROVED implication; hypothesis false by 2–3 orders | A / C | No |
| **TV₅ < 0.0300 ⟹ d < 1/9 ⟹ s_min → ∞** | **PROVED implication; hypothesis OPEN** | A / CONDITIONAL | would clear Rung 4 |
| TV₅ < 0.0300 for 17 ≤ n ≤ 28 on B₃,₂, decaying ×0.82 per level | MEASURED (exact tree, 2^28 nodes) | C / D | No |
| Deeper horizons need finer equidistribution than they save | MEASURED | C | No |

### Standing benchmarks

| benchmark | standing |
|---|---|
| Rung 3a character-sum rate | 0.897791 per trit PROVED (339); pairing route ceiling 0.89969 (372) |
| Relay partition function | ratio = ¾ + (3/8)X, threshold 2/3 (343); **open target sharpened to TV₅ < 0.0300 on z mod 32 (373)** |
| B₃,₂ relay weight floor | s_min → ∞ ⟺ no infinite positive relay (293) |
| #406 floors | weight ≥ 46 (371), co-weight ≤ D − 34 off the 2⁸ shadow ray (371) |
| **Wall break** | **No.** The empty cell is still empty. |

## Where this points

1. **Attack TV₅ as a carry statement, not a kernel statement.** The tilted law of z_n mod 32 is a pushforward of the tilted law of the residue r_W mod 2^(3n+…) through the carry-scrambled map of 305. The kernel says the coin is perfect once five bits are balanced; the open question is why five bits of a carry-scrambled image balance under a weight that only sees S₂. The measured ×0.82 per level is close to the uniform-cloud 27/32. A proof that the deviation from uniform at depth n+1 is at most (27/32 + ε) times the deviation at depth n, **measured in a norm that sees eight bits at n and five at n+1**, would do it. The kernel's exact balance supplies the "times" part; the "eight versus five bits" is the whole difficulty.
2. **Use the mirror on TV₅, not on d.** On B₃,₂ the residue law at ρ = 1 is exactly mirror-symmetric up to 4 counts. The tilt breaks that by reweighting S₂ ↦ 3n − 3 − S₂ + κ. If the tilted law of z mod 32 can be written as the mirror-even part plus a mirror-odd part controlled by the carry count κ, then TV₅ splits into a part that is symmetric for free and a part that only sees κ.
3. **Stop going deeper in k.** Every extra level makes the needed equidistribution 8× finer for a smaller payoff in the threshold. The 2-adic ghosts guarantee that a pointwise finite check never closes, on any machine of this shape.
