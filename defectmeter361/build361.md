# Build 361: the integrality defect D as a meter. What happens to D when an integer relay stops, and its soft twin on B₅

Folder: `defectmeter361/` (`scripts/`, `raw/`, this file).

Synced from disk:
- `threeswitch335/` (build, `bridge335.py`, `holdout335.py`, `joint335.py`, `verify_threeswitch.py`);
- `pingpongtree319/` (the record words, `verifydeep319.py`);
- `windowtube330/` (ξ\*\*\* to 130,000 characters, the B₅ holdouts with 60 digits);
- `supermart295/scripts/agetube295.c` (the exact tube engine, rebuilt in /tmp/b361);
- `harness294/MASTER_BRIEF_278_360.md`.

**Scripts:**
- `lib361.py`: the shared engine. It has both centred relays, the defect coordinates, and an exact real-tube engine that keeps pieces as integers over p·q^(t+1) and carries each piece's itinerary.
- `p0_361.py`, `p0hist_361.py`: P0, the algebra at the stop, the envelopes and the census.
- `e1_361.py`: E1, the defect profiles.
- `e12_361.py`: E1.2, the B₅ census.
- `e2_361.py`, `e2b_361.py`, `e2c_361.py`: E2, the stationary density.
- `ctrl361.py`: the controls.

The machines, as in 335:
- **B₃,₂ centred:** z = y + 7, z ↦ (9z + 2σ)/8 on z ≡ 2 (σ = −1, letter L) or 6 (σ = +1, letter l) mod 8. Tube x = Ξ/8 with gap (4/9, 5/9).
- **B₅ centred:** z = y + 2, z ↦ (5z + σ)/4 on z ≡ 1 (σ = −1) or 3 (σ = +1) mod 4. Tube x = Ξ/4 with gap (2/5, 3/5).
- **Shadow identity:** (p/q)ᵗ Ξ = z_t + τ_t, where τ_t = Σ_k r^(k+1) σ_(t+k) h, with r = q/p and h = kick/q. Then |τ| ≤ 2 (B₃,₂) and |τ| ≤ 1 (B₅).
- **The defect of any real tube point:** Z_t = q·x_t − τ_t, using its own sides, and D_t = Z_t − (q·n_t + c(σ_t)), where c is the letter residue. It satisfies |D_t| < 32/9 (B₃,₂) and |D_t| < 8/5 (B₅).

---

## The headline, in plain words

1. **Before the stop, D is exactly the integer's shadow error blown up by 9/8 per step (PROVED).** Take a real point ξ in the depth-m shadow of an integer y₀ that relays m steps and then stops. Write Δ = Z_m(ξ) − z_m for how far its step-m coordinate sits from the stopped integer. Then:
   - **D_t(ξ) = (8/9)^(m−t)·Δ for every t < m**, and **D_m(ξ) = Δ − (z′ − z_m)**, where z′ is the legal integer (≡ 2 or 6 mod 8) in ξ's window at step m;
   - |Δ| ≤ 4 always, so **|D₀(ξ)| ≤ 4·(8/9)^m** (B₅: |D₀| ≤ 2·(4/5)^m).

   This is a *ceiling*, not a floor. A long relay makes every phantom in its shadow look almost integral at t = 0.
2. **The hoped-for floor |D₀| ≥ c₀·(8/9)^m does not exist (PROVED possible, MEASURED typical).** Δ = 0 sits inside the allowed range for all six stopping residues. Over 1,024 stopped B₃,₂ integers and 2,048 B₅ ones, the surviving phantoms spread Δ over a density that is about **0.24 right at Δ = 0** (B₃,₂), essentially flat across the middle. The number of surviving pieces whose Δ-interval contains 0 shrinks exactly in proportion to the interval width as the horizon grows: 1,397 → 254 → 7 at H = 15, 30, 60, matching 0.24 × width × pieces each time. A gap would make that count drop to zero all at once, and it doesn't.
3. **The handoff is real, and it hands off to a rational, never an integer (PROVED).** At step m the half-unit shadow always holds one legal integer z′ at distance 1, 2 or 3 from z_m. Points with D_m = 0 are exactly the shadows of z′ at depth m, and they exist inside the survivors. Pulled back to t = 0, that ancestor is **z₀ + (8/9)^m·(z′ − z_m) ∈ 9^(−m)ℤ \ ℤ**. More generally, **D_t = 0 at any step t forces D₀ ∈ 9^(−t)ℤ**: a zero of the defect anywhere along an orbit is a rational ancestor with a power of 9 in its denominator, and integrality means that denominator is 1.
4. **The integer itself jumps off zero in one step (PROVED).** For the exact shadow (Δ = 0) of a stopped integer, D_t = 0 for every t < m, and then **D_m = −(z′ − z_m) ∈ {±1, ±2, ±3}**. There is no gradual departure: the defect stays at exactly 0 for as long as the relay lasts, and the step the relay stops it lands on a nonzero integer. That makes "how fast D leaves 0" the same question as "how long the relay lasts", which is the empty cell again.
5. **Deep phantoms (COMPUTER-ASSISTED).** Build 319's K = 48 record relays 78 steps. Its shadow's real afterlife is **alive at +5,000 steps with 620 pieces**, and all 620 have already pinned **D₀ = −0.490396·(8/9)⁷⁸ = −5.0194·10⁻⁵**. The record's eternal-candidate point is a phantom whose defect at t = 0 is half an integer-shadow width. ξ\*\*\* is certified for **23,169 steps** from 1,193 decimals. Its D₀ = −0.668699 matches 335, and min |D_t| = 1.3·10⁻⁵ over those steps, so no handoff.
6. **The stationary density of D (MEASURED, with a derived model).**
   - On **B₃,₂** a one-line model fits everything: uniform position on the side, plus a fair-coin future, gives **D = V − (8/9)τ**, with V uniform on [−16/9, 16/9] and τ the fair-sign series Σ(8/9)ᵏσ/4. That predicts standard deviation 1.1133. ξ\*\*\* measures **1.1137** over 23,169 steps, with total-variation distance **0.011** from the model. ξ\*\* and pooled fresh phantoms fit as well.
   - **The density is at its peak at D = 0. There is no repulsion on B₃,₂.**
   - On **B₅** the same model fails (distance 0.15). The real density is **bimodal, with a dip at D = 0** to about half its peak. Adding K exact look-ahead steps fixes it: the distance falls 0.15 → 0.116 → 0.082 → 0.065 → 0.056 for K = 0..5. With K = 6 it matches 11,900 pooled B₅ phantom steps to **0.016**. **B₅ has a soft repulsion from integrality, B₃,₂ has none**, and neither has a gap.
7. **B₅ twin census (COMPUTER-ASSISTED).** The integer share of the real tube is **exactly 2^(1−m)**, measured 0.998·2^(1−m) out to m = 12, against the exact count 2^(20−m) of relaying integers. In all **1,997 cells with c ≤ 2000, the real tube outlives every anchor**: anchors relay at most 12 steps, while real lifetimes reach 5,476. ξ_B5\* is a phantom, D₀ = −0.0916, and its only anchor in reach, 108251, relays 1 step. 31, 37 and 61 each relay 3 steps and stop on z ≡ 0 mod 4.

---

## P0. Exact defect algebra at the stop

### P0.1 The jump (PROVED; `raw/P0_1_*.txt`, `scripts/p0_361.py`)

**Setup.** y₀ relays σ₀ … σ_(m−1) and stops: z_m ≢ 2, 6 mod 8. Take any real point ξ of its depth-m shadow. By 335's shadow theorem ξ has the same sides for t < m, and it picks its own sides σ_m, σ_(m+1), … from then on.

**Step 1: Z obeys the integer recursion.** Z_(t+1) = (9Z_t + 2σ_t)/8 for every real point (335, (i)). The integer obeys z_(t+1) = (9z_t + 2σ_t)/8 with the same σ_t for t < m. Subtract: Z_t − z_t = (9/8)ᵗ(Z₀ − z₀) for t ≤ m. Put Δ = Z_m − z_m.

**Step 2: same cell, same residue before the stop.** For t < m, ξ's x_t lies in the same cell n_t and on the same side as z_t's shadow (335's finite-depth lemma), and z_t = 8n_t + 4 + 2σ_t. So D_t = Z_t − z_t = (8/9)^(m−t)·Δ.

**Step 3: the stop.** At t = m the legal integer of ξ's window is z′ = 8n_m + 4 + 2σ_m, so D_m = Z_m − z′ = Δ − (z′ − z_m).

**Step 4: the size of Δ.** On the shadow, 8x_m = z_m + u with u ∈ [−2, 2], and τ_m ∈ [−2, 2], so Δ = u − τ_m ∈ [−4, 4]. ∎

**The brief's arithmetic, checked.** z_(m−1) = 8k + 2 with an L step gives z_m = (9z_(m−1) − 2)/8 = 9k + 2. That is even for even k and odd for odd k, so z_m mod 8 runs through every residue as k varies mod 8, as the brief guessed. All six stopping residues {0, 1, 3, 4, 5, 7} occur. Among the 1,024 relaying integers below 4,096 they come out 170, 169, 173, 170, 170, 172.

**Envelopes (exact interval algebra, all six residues and both sides).** "Legal z′" is the integer in ξ's window with the right residue. The D_m range is the exact range allowed by the window and the shadow width.

| z_m mod 8 | ξ's side at m | legal z′ − z_m | D_m range | 0 inside? |
|---|---|---|---|---|
| 0 | L / l | +2 / −2 | [−32/9, 2] / [−2, 32/9] | yes / yes |
| 1 | L / l | +1 / −3 | [−32/9, 3] / [−1, 32/9] | yes / yes |
| 3 | L / l | −1 / +3 | [−23/9, 32/9] / [−32/9, 5/9] | yes / yes |
| 4 | L / l | −2 / +2 | [−14/9, 32/9] / [−32/9, 14/9] | yes / yes |
| 5 | L / l | −3 / +1 | [−5/9, 32/9] / [−32/9, 23/9] | yes / yes |
| 7 | L / l | +3 / −1 | [−32/9, 1] / [−3, 32/9] | yes / yes |

B₅ stops only on z_m ≡ 0 or 2 mod 4: for 0 the offsets are +1 / −1 with D_m ∈ [−8/5, 1] / [−1, 8/5], and for 2 they are −1 / +1 with D_m ∈ [−3/5, 8/5] / [−8/5, 3/5].

**So the brief's question "is D_m = 0 impossible?" has the answer no, in every case.** The width check in the brief is exactly what makes it possible. The step-m shadow is 4 units wide in 8x, and every residue class sits within distance 3 of a legal one. The census found exactly the offsets the table allows: {−2, 2} for residues 0 and 4, {−3, 1} for 1 and 5, {−1, 3} for 3 and 7.

**Direct check.** I took 200 survivors per system, each the midpoint of a surviving piece, rebuilt their sides and τ from scratch from the exact orbit, and checked D_t = (8/9)^(m−t)Δ for t < m and D_m = Δ − (z′ − z_m). The identity failed **0 of 200 (B₃,₂)** and **0 of 200 (B₅)** times.

### P0.2 Handoffs and rational ancestors (PROVED)

- **D_t = 0 ⟹ Z₀ ∈ 9^(−t)ℤ.** Run the recursion backwards: Z_(s−1) = (8Z_s − 2σ_(s−1))/9. Each step divides by 9 once and multiplies by integers, so an integer Z_t pulls back to Z₀ ∈ 9^(−t)ℤ. D₀ = Z₀ − (integer) is then in 9^(−t)ℤ as well.
- **D₀ = 0 ⟺ Z₀ is a legal integer.** That is 335's criterion. "The ancestor is an integer" is exactly "no 9 survives in the denominator".
- **The step-m handoff.** D_m = 0 means Z_m = z′, so Z₀ = z₀ + (8/9)^m (z′ − z_m). Because 1 ≤ |z′ − z_m| ≤ 3 is never divisible by 9, that is a **rational with denominator exactly 9^m**, never an integer. That is the brief's discovery, and it holds in every case.
- **They really occur in the survivor set.** At H = 15 cuts past the stop, 1,610 surviving B₃,₂ pieces (out of 7,665) have 0 inside their D_m interval. At H = 60, 7 of 9,172 do. The count tracks the shrinking interval width, the same way as Δ below.

### P0.3 No floor on D₀, but a ceiling (PROVED + MEASURED; `raw/P0_1b_hist_*.txt`)

Δ = 0, which is D₀ = 0, lies inside every envelope above. So nothing algebraic keeps a phantom away from exact integrality at t = 0. It is a question about density:

| | pieces after H | pieces with 0 in Δ-interval | expected if Δ has density ρ₀ at 0 |
|---|---|---|---|
| B₃,₂, H = 15 | 7,665 | 1,397 | intervals still wide (τ alone ≈ 0.68), most of the middle |
| B₃,₂, H = 30 | 8,482 | 254 | 8,482 × 0.116 × 0.24 ≈ 236 |
| B₃,₂, H = 60 | 9,172 | 7 | 9,172 × 0.0034 × 0.24 ≈ 7.5 |
| B₅, H = 15 / 30 / 60 | 9,090 / 9,249 / 9,907 | 171 / 2 / 0 | 0.22 × width × pieces ≈ 140 / 5 / 0.005 |

The length-weighted density of Δ over all survivors (4,096 B₃,₂ integers, H = 30):

```
Δ ∈ [−4, 4], 16 bins: 0.000 0.001 0.022 0.081 0.182 0.230 0.247 0.238 0.237 0.241 0.235 0.182 0.084 0.019 0.001 0.000
```

It is flat at about 0.24 across [−2, 2], with no notch at 0. On B₅ (8,192 integers) the Δ density is bimodal, with peaks near ±0.75 and density 0.22 at 0: lower, but not zero.

**What this means for the meter.** The scaled defect D₀/(8/9)^m = Δ is spread over [−4, 4] with positive density at 0. **The real structure is a ceiling: |D₀| ≤ 4·(8/9)^m (B₅: 2·(4/5)^m).** Read it the other way and you get something usable. If you see a real survivor with |D₀| = δ, every integer whose shadow contains it relays at most log(4/δ)/log(9/8) steps. A small defect *allows* a long relay but never forces one.

---

## E1. Defect profiles of the deep records (`raw/E1_profiles.txt`)

### E1.1 Build 319's records (COMPUTER-ASSISTED)

The 319 words were rebuilt from their `deep w` lines. For each, I ran the exact real tube from the depth-m shadow at step m for up to 5,000 more steps, then took survivors (first, middle and last piece) and computed D_t from their exact orbits. The tail error on D_t is at most 8.5·10⁻⁸ for the long runs.

| record | bits | m | z_m mod q | real afterlife from step m | D₀ / (8/9)^m | D_(m−1) → D_m | min \|D_t\| after the stop |
|---|---|---|---|---|---|---|---|
| B₃,₂ K = 44 | 208 | 70 | 5 | extinct at +128 | +0.1762 | +0.157 → −0.824 | 3.5·10⁻² (64 steps) |
| B₃,₂ K = 45 | 207 | 72 | 4 | extinct at **+1,203** | +0.4286 | +0.381 → −1.571 | 1.1·10⁻³ (1,052 steps) |
| B₃,₂ K = 46, 47 (same word) | 207 | 75 | 3 | extinct at +261 | +1.6249 | +1.444 → −1.375 | 2.2·10⁻² |
| **B₃,₂ K = 48, 49 (same word)** | 227 | **78** | 7 | **alive at +5,000, 620 pieces** | **−0.4904** (all 620 pieces agree) | −0.436 → +0.510 | 2.9·10⁻⁴ to 1.7·10⁻³ (4,849 steps) |
| B₅ K = 26 | 185 | **98** | 2 | extinct at +63 | −1.1380 | −0.910 → −0.138 | 0.22 (22 steps) |

**Reading it.**
- **The ratio D_t/((9/8)ᵗD₀) is 1.000000 at t = 0, m/2 and m − 1 in every row.** Before the stop the defect is pure exponential growth from a tiny seed: K = 48 starts at 5·10⁻⁵ and reaches 0.44 by step 77. That is P0.1 seen on 200-bit numbers.
- **At the stop D jumps by the integer offset.** K = 48: D₇₇ = −0.436, then D₇₈ = −0.436·9/8 + 1 = +0.510, where the +1 is z′ − z_m for z_m ≡ 7. K = 45: +0.381·9/8 − 2 = −1.571, where −2 is the offset for z_m ≡ 4.
- **After the stop D is just another bounded expanding orbit.** Over 4,849 steps the K = 48 phantoms come within 3·10⁻⁴ of 0 and never closer. That is the expected nearest approach for about 5,000 draws from a density near 0.28, so there is no handoff and no sign of attraction.
- **The K = 48 afterlife has already chosen its point.** At +300 steps the 63 pieces still spread D₀/(8/9)⁷⁸ over [−0.54, −0.49]. At +5,000 all 620 pieces agree on −0.490396. This is the record's real-tube eternal candidate, and it's a phantom with |D₀| ≈ 5·10⁻⁵.

### E1.2 The record points (COMPUTER-ASSISTED; sides certified against the digit error)

| point | digits used | certified steps | D₀ | min \|D_t\| | D histogram (8 bins of (−W, W)) |
|---|---|---|---|---|---|
| ξ\*\*\* [122224, 122225] | 1,193 | **23,169** | **−0.668699** (335: −0.668699) | 1.27·10⁻⁵ | 24, 995, 4726, 5747, 5664, 4877, 1118, 18 |
| ξ\*\* [4171, 4172] | 36 | 517 | +1.672447 | 8.1·10⁻⁴ | 1, 27, 104, 130, 131, 104, 20, 0 |
| ξ_B5\* [108252, 108253] | 60 | 465 | **−0.091603** | 9.5·10⁻³ | 0, 20, 85, 138, 106, 98, 18, 0 |

All three are phantoms (D₀ ≠ 0, far outside the error bars). ξ\*\*\* reproduces 335's D₀ to six digits and now has a certified profile 48 times longer than 335's 482 steps.

### E1.3 The B₅ twin census (COMPUTER-ASSISTED; `raw/E1_2_B5_census.txt`)

**The defect criterion on B₅ (PROVED, same algebra).**
- |D| < 8/5, and D_(t+1) = (5/4)D_t + k_t with k_t ∈ ℤ.
- The window holds 1 or 2 integers per side, and the legal one is 1 of them.
- An integer keeps 2 of 4 residues per step while the real tube keeps 4/5, so per step the integer-shadow density shrinks by (2/4)·(4/5) = 2/5 while the real density shrinks by 4/5: the ratio falls by **exactly 2 per step**.

**Multiscale (m = 1..12; real density on ξ ∈ [6, 518] from exact pieces; integers y₀ < 2²⁰).**

| m | real density | integers relaying ≥ m (exact 2^(20−m)) | integer / real | 2^(1−m) |
|---|---|---|---|---|
| 1 | 0.800000 | 524,288 | 1.000 | 1 |
| 4 | 0.409600 | 65,536 | 0.1250 | 0.1250 |
| 8 | 0.171245 | 4,096 | 7.654·10⁻³ | 7.812·10⁻³ |
| 12 | 0.068333 | 254 (256) | 4.872·10⁻⁴ | 4.883·10⁻⁴ |

The ratio is 2^(1−m) to within 2% at every m. The real density is exactly (4/5)^m for m ≤ 4 and drifts up a little after that (cells near the left end are long-lived). **So B₅'s phantom excess grows by exactly 2 per step, against B₃,₂'s 4.** The rate is PROVED and the constant is MEASURED at about 1.

**Cells c = 4..2000.**
- **Anchors per cell:** 0 in 32 cells, 1 in 1,298, 2 in 667.
- **Longest anchor relay:** 12 steps.
- **Real lifetime:** median 26, max **5,476 at c = 77**.
- **Real tube outlives every anchor:** in **1,997 of 1,997** cells.

The deepest cells are 77, 96, 121, 151, 189, 236, 295, 369 with lifetimes 5476, 5475, 5474, … Each is 5/4 times the last and loses one step, which is B₅'s own version of the 9/8 cascade, G(5ξ/4) = G(ξ) − 1. Their anchors relay 1 to 4 steps.

**The record cell [108252, 108253].** Two anchors are in reach:
- **108249**, 1 step, shadow [108250.4, 108252.0], which does not contain ξ_B5\*;
- **108251**, 1 step, shadow [108252.0, 108253.6], which contains ξ_B5\*.

ξ_B5\* is a **phantom**: D₀ = −0.0916, and its envelope's only integer agrees with it for one step.

**31, 37, 61.** Their relays are LLl, lLL and lll, 3 steps each, and all three stop on z ≡ 0 mod 4 (y = 62, 74, 122). So their exact shadows have D_t = 0 for t < 3 and then D₃ = ∓1, as P0.1 says for the residue-0 stop.

---

## E2. The stationary density of D (`raw/E2_density.txt`, `raw/E2b_lookahead.txt`, `raw/E2c_pooled_vs_lookahead.txt`)

**The model, derived (HEURISTIC model, exact algebra).**
- On side σ, D = q·frac − c(σ) − τ_t, and τ_t = r(σh + τ_(t+1)).
- For B₃,₂ on L: D = 8·frac − 2 + 2/9 − (8/9)τ_(t+1). With 8·frac uniform on [0, 32/9], that is V − (8/9)τ_(t+1), V uniform on [−16/9, 16/9]. Side l gives the same law.
- If the future after this step is a fair coin, τ_(t+1) has the fair-sign series law Σ_(k≥1) (8/9)ᵏσ_k/4.
- So **D = V − (8/9)τ**, supported on exactly (−32/9, 32/9), vanishing at the edges, with variance W²/12 + r⁴h²/(1 − r²). For B₃,₂ that gives sd = 1.1133.
- B₅: D = V − (4/5)τ, with V uniform on [−4/5, 4/5] and sd = 0.5333.

**B₃,₂: the model is right.**

| data | steps | sd | TV distance to model (16 bins) |
|---|---|---|---|
| model | — | 1.1133 | — |
| ξ\*\*\* | 23,169 | **1.1137** | **0.0116** |
| ξ\*\* | 517 | 1.1054 | 0.0282 |
| pooled fresh-cell phantoms (152 cells, 15,130 steps) | 15,130 | 1.1072 | 0.0194 |

Adding exact look-ahead steps changes nothing: the distance stays 0.009–0.011 for K = 0..8. The B₃,₂ defect behaves as if its position on the side and its future were independent. **Its density peaks at D = 0** (0.125 of the mass per bin in the middle eight bins), so a deep B₃,₂ phantom is not pushed away from integrality at all. It just never lands exactly on it.

**B₅: the independent model fails, and the fix is look-ahead.**

| K exact look-ahead steps | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| TV to ξ_B5\* (465 steps) | 0.151 | 0.116 | 0.082 | 0.065 | 0.060 | 0.056 | 0.057 |

At K = 6, the distance to **11,900 pooled steps of 200 fresh B₅ cells is 0.016**. The converged shape is bimodal, with peaks at D ≈ ±0.3 holding density 0.82 and a **dip at D = 0 to 0.42**. That is a soft repulsion from integrality by a factor of about 2. It is a phase effect: with expansion 5/4 and a 1/5 gap, the next side depends strongly on where the point sits on its side, and the points with D near 0 are the ones most likely to fall into the gap next. On B₃,₂ the step is 9/8 against a 1/9 gap, and that dependence cancels.

**Do all deep phantoms share one density?** Yes, within each system. TV(ξ\*\*\*, pooled) = 0.025 and TV(ξ\*\*, pooled) = 0.032 on B₃,₂. TV(ξ_B5\*, pooled) = 0.068 on B₅, which is about the noise level for 465 samples. The record points are typical draws from the stationary law, which is the same conclusion 335 reached about their anatomy.

---

## Controls (`raw/CTRL.txt`, `raw/CTRL_verify35.txt`, `raw/CTRL_selftest.txt`)

| control | result |
|---|---|
| **C1, base 4** | 4^m is a {0,1}-digit word for every m ≤ 400. 2 is not a unit mod 4, so the lottery never starts and there is no defect to measure |
| **C2, critical 3/2 lockstep** | Every odd z in [1, 2000] relays 80 of 80 steps. The window has half-width 4/3 and holds exactly one odd integer, the legal one, so **D ≡ 0 locks on forever**. That is the opposite of P0.1: there is no stop, so there is no jump |
| **C3, ghosts** | −5, −9 (B₃,₂) and −1, −3 (B₅) relay 200 of 200 steps and their shadow intervals close on ξ = 0 (width 2.4·10⁻¹⁰ and 8.3·10⁻²⁰) |
| **C3, polynomials −5 + 8ᴷt** (K, t ≤ 12) | Each relays at least K steps, with 0 failures. The stopping residues and their legal offsets are exactly the P0.1 table ({±2} for 0 and 4, {−3, 1} for 1 and 5, {−1, 3} for 3 and 7). The exact shadow's D_m is a nonzero integer of size 1–3 every time |
| **B₅ {31, 37, 61}** | Finite relays of depth 3, stopping on z ≡ 0 mod 4, so D₃ = ∓1 on their exact shadows |
| **Regression** | ξ\*\*\* D₀ = −0.668699 matches 335. The B₅ deepest cell 77 at 5,476 matches 289's [64, 128] record |
| `verify_threeswitch.py --verify` | **VERIFY PASSED: 50 of 50 checks**. It is 35 in 335; it imports `universal_seam.py`, which has grown to 45 since then |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** |

---

## Audit 269

| Result | Tag | Bucket | Moves the wall? |
|---|---|---|---|
| D_t = (8/9)^(m−t)Δ before the stop, D_m = Δ − (z′ − z_m), \|D₀\| ≤ 4(8/9)^m (B₅: 2(4/5)^m) | PROVED | A | No |
| Envelopes for all stopping residues; D_m = 0 allowed in every case | PROVED | A | No |
| D_t = 0 ⟹ D₀ ∈ 9^(−t)ℤ; step-m handoff to a rational ancestor with denominator exactly 9^m | PROVED | A | No |
| The exact shadow of a stopped integer jumps from 0 to a nonzero integer of size 1–3 | PROVED | A | No: it restates the stop |
| No floor on \|D₀\|/(8/9)^m: Δ density ≈ 0.24 at 0 (B₃,₂), 0.22 (B₅) | MEASURED | C | No |
| 319 record profiles; K = 48's afterlife alive at +5,000 with D₀ = −0.4904·(8/9)⁷⁸ | COMPUTER-ASSISTED | D | No |
| ξ\*\*\* certified 23,169 steps, D₀ = −0.668699; ξ_B5\* phantom, D₀ = −0.0916 | COMPUTER-ASSISTED | D | No |
| B₅ integer share exactly 2^(1−m); all 1,997 cells c ≤ 2000 outlive their anchors | PROVED rate + COMPUTER-ASSISTED | C / D | No |
| B₃,₂ stationary density D = V − (8/9)τ (TV 0.011 on ξ\*\*\*); B₅ needs look-ahead and shows a 2× dip at 0 | HEURISTIC model + MEASURED fit | C | No |
| A positive integer with D ≡ 0 forever | OPEN | — | — |
| **Empty cell** | — | — | **Still empty** |

## Standing benchmarks after 361

| statement | status |
|---|---|
| defect before the stop | D_t = (8/9)^(m−t)Δ, \|D₀\| ≤ 4(8/9)^m (PROVED) |
| defect floor at t = 0 | does not exist (Δ density positive at 0, MEASURED) |
| zeros of D | rational ancestors in 9^(−t)ℤ (PROVED) |
| ξ\*\*\* defect profile | 23,169 certified steps, min \|D\| 1.27·10⁻⁵ |
| 319 K = 48 afterlife | alive at +5,000 (620 pieces), D₀ = −5.0194·10⁻⁵ |
| B₅ phantom excess | exactly 2 per step; all cells c ≤ 2000 outlive anchors |
| stationary D density | B₃,₂: independent model (TV 0.011); B₅: bimodal, look-ahead model (TV 0.016) |
| verifier / harness | 50/50 / SELFTEST PASSED |
| infinite positive relay | OPEN |

---

## Where this leaves the meter

The brief hoped the stop would leave a scar on D₀, a floor that remembers the integer that died. It doesn't, and the reason is clean. Everything before the stop is linear, so the phantoms in a stopped integer's shadow carry D₀ = (8/9)^m·Δ, with Δ spread smoothly over [−4, 4] and right through 0. The stop is felt only at step m itself, where the integer's own shadow is thrown to a nonzero integer.

What the build *does* hand you is a two-sided reading of D:
- **Ceiling:** |D₀| small is necessary for a long relay nearby. It is how long-relay integers show up in the real tube.
- **Zeros:** any zero of D along an orbit is a rational ancestor with a 9-power denominator. Integrality is "no 9 left". The empty cell becomes: is there a real tube point whose ancestor chain never picks up a 9?

On B₅ the defect is softly repelled from 0, about 2× below its peak. On B₃,₂ it isn't repelled at all. So if a repulsion argument is ever going to bite, B₅ is where it would start, and even there it is a dip, not a gap.

**Next rung, if you want it:** the 9-power denominator. Track, along a deep phantom, the 9-adic size of its handoff ancestors, meaning the smallest t at which D_t is within (8/9)^T of 0. That is a 3-adic clock running beside the 2-adic one, and it is the one coordinate this build found where integers and phantoms differ by a hard arithmetic fact rather than a density.
