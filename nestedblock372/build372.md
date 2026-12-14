# Build 372: the dual t-Gram has a floor you can write down exactly, and it sits at 0.8997 per trit. Nested coherent bundling is real, but only measured

Folder: `nestedblock372/` (`scripts/`, `raw/`). Engine: `scripts/lib342.py` (copied from 342), `scripts/nest372.py`, `scripts/table372.py`, `scripts/csgroup372.py`, `scripts/ctrl372.py`.

## The short version

1. **P0.1 is PROVED.** In a fiber A = A₀ + 3^m·t, the trit at position i of B feeds a phase whose t-period is exactly 3^(2k−1−m−i). That fits inside the window T = 3^(k−m) iff i ≥ k−1. So the B₁-low trits see whole periods (and cancel to exact zero against a same-B₀ partner), while every B₀ trit sees only a fraction 3^−(k−1−i) of its period. That is the sharp threshold, and it is why 342's lemma stops exactly at the B₀/B₁ border.
2. **The m = 1 gift is real (PROVED).** |F(A₀)|² = |1 + e(±1/3)|² = 1 for both fibers and every unit α. Both fibers carry weight one.
3. **The brief's B₀-free diagonal is real, and it closes in one line (PROVED).** Σ_t |G′_t|⁴ = 18^(k−1) per fiber, so the t-diagonal of Tr K² is exactly 2·72^(k−1) over both fibers, checked to ratio 1.0 at every k = 2..10.
4. **And that kills the pairing route (PROVED).** Tr K² ≥ its diagonal, so CS_BLK ≥ 2·√288^(k−1). The route can never do better than Λ = √288 = 16.97, which is **0.89969 per trit**. That is below 0.9253, but above the standing **0.897791**. The off-diagonal of Tr K² is not small either: it runs at about 1.07× the diagonal, flat in k (MEASURED), so the real CS_BLK grows at Λ ≈ 17.0.
5. **Nested coherent bundling works as a measured ladder (MEASURED, interval-checked at k = 4).** Bundling j = 1, 2, 3 trits of B₀ coherently (grouping by the low trits) gives Λ ≈ 16.1, 15.0, 14.1, i.e. 0.892, 0.882, 0.872 per trit, across k = 4..10. The low grouping beats the top grouping at fixed group count for most k, though the top grouping catches up at k = 9..10. None of that is proved for all k.
6. **A grouped pairing bound dips just under 0.8978 when 2 or 3 trits are bundled (MEASURED, k ≤ 10).** Λ ≈ 16.7 (0.8972) at j = 2 and 16.1 (0.8916) at j = 3. That is the only crack in the ceiling, and it is a window measurement with a noisy tail, so it is a lead, not a theorem.

The empty cell is untouched: everything here is magnitudes of exponential sums.

---

## P0. The premises

### P0.0 The two fibers at m = 1 (PROVED)

At m = 1 the frozen factor is F(A₀) = 1 + e(u₀/3) with u₀ = α·A₀⁻¹ mod 3. For a unit α, u₀ ∈ {1, 2}. And |1 + e(1/3)|² = (1 − ½)² + (√3/2)² = 1, the same for e(2/3) by conjugation. So both fibers carry |F|² = 1 exactly. The brief was right to stare at this: every m = 1 bound is a plain sum over two equal-weight fibers. Control C0 prints the floats 0.9999999999999991 and 1.0000000000000004, and C2 shows the identity is unit-specific: at 3 | α, both factors jump to |1 + 1|² = 4.

### P0.1 Why r = k−1 is the sharp threshold (PROVED)

Take the trit of B at position i. Its phase is α·A⁻¹·3^i / 3^(2k−1) = α·A⁻¹ / 3^e, with e = 2k−1−i. That reads A⁻¹ mod 3^e, and nothing finer.

- **The period in t.** A = A₀ + 3^m t mod 3^e depends on t mod 3^(e−m), so A⁻¹ mod 3^e does too. The period is not shorter: shifting t by 3^(e−m−1) moves A by 3^(e−1). Since (A + 3^(e−1)x)⁻¹ ≡ A⁻¹ − A⁻²·3^(e−1)x (mod 3^e), A⁻¹ moves by a nonzero multiple of 3^(e−1). So the exact t-period is **3^(e−m) = 3^(2k−1−m−i)**.
- **Fitting the window.** The window is T = 3^(k−m), so the period is ≤ T iff 2k−1−m−i ≤ k−m, i.e. **i ≥ k−1**. When it fits, T is an exact multiple of the period (the ratio is 3^(i−k+1)).
- **Why full periods give exact zero.** Over one full period, A⁻¹ mod 3^e runs once through the coset A₀⁻¹ + 3^m·ℤ. So for a unit multiplier δ, the sum Σ_t e(δA⁻¹/3^e) = e(c/3^e)·Σ_{s<3^(e−m)} e(s/3^(e−m)). That is zero as long as e > m. For B₁-low, i ≤ 2k−2−m, so e ≥ m+1. ✓
- **Same B₀, different B₁-low.** Take a pair (b, b′) with b − b′ = 3^i·δ, where i ≥ k−1 is the lowest differing trit and δ ≢ 0 mod 3. The quadratic term only reads B₀, so it cancels identically, and the cross-sum is a full-period sum. That is exactly zero, which is 342's lemma, now with the reason for the border spelled out.
- **Any pair that differs in B₀.** Some trit at i ≤ k−2 differs, so the phase difference has period ≥ 3^(k+1−m) > T. The window sees a fraction 3^−(k−1−i) of a period. The sum is incomplete, so no exact cancellation is forced. The lower the differing trit, the smaller the fraction.

**The brief's quadratic observation, YES-AND.** If B₀ ≡ B₀′ mod 3^r, then 3^k·A⁻²·(B₀² − B₀′²) carries 3^(k+r), and its t-dependence dies mod 3^(2k−1) once r + m ≥ k−1. At m = 1 and r = k−2, the cross-sum for a same-low-(k−2) pair becomes purely linear in A⁻¹: Σ_t e(δA⁻¹/3^(k+1)) over **one third** of its period. That is a cleanly incomplete sum of a single inverse, and it is the one place in the B₀ ladder where the quadratic term is fully gone. It doesn't vanish, but it's the simplest object in sight to bound by hand (see "Where this points").

### P0.2 The ladder: B2 → BLK → BLK_r → E (exact sweep)

Definitions (in `nest372.py`):
- V_t(B₀) = Σ over B₁-low of e(α·φ_A(b)/N), the coherent B₁-low bundle.
- S = V^H·V is the B₀ × B₀ Gram; K = V·V^H is the t × t Gram.
- BLK_r^low groups B₀ by its bottom r trits (2^r groups), BLK_r^top by its top r trits. Inside a group everything is summed coherently, and absolute values are paid only between groups.
- The triangle inequality gives E = BLK_0 ≤ BLK_r ≤ BLK_(k−1) = 342's BLK, with each grouping monotone in r (PROVED).

Worst α per k (the 339 argmax for k ≤ 8, lifts of 90760 for k = 9, 10, plus random α), divided by 12^k (`raw/TABLE372.txt`):

| k | E | BLK | CS_BLK | low, j = 1, 2, 3 | top, j = 1, 2, 3 |
|---|---|---|---|---|---|
| 2 | 0.2292 | 0.2969 | 0.2991 | 0.2292 | 0.2292 |
| 3 | 0.2767 | 0.4301 | 0.4583 | 0.2813, 0.2767 | 0.2961, 0.2767 |
| 4 | 0.2777 | 0.5738 | 0.6638 | 0.3621, 0.3044, 0.2777 | 0.3853, 0.3294, 0.2777 |
| 5 | 0.3187 | 0.7600 | 0.9450 | 0.4612, 0.3305, 0.3188 | 0.5200, 0.3938, 0.3755 |
| 6 | 0.3179 | 1.0507 | 1.3611 | 0.6455, 0.4267, 0.3360 | 0.6913, 0.4832, 0.4119 |
| 7 | 0.3854 | 1.4734 | 1.9803 | 0.8748, 0.5702, 0.4169 | 0.9592, 0.6439, 0.4836 |
| 8 | 0.3557 | 1.9661 | 2.7592 | 1.1850, 0.7456, 0.5239 | 1.2355, 0.8097, 0.5369 |
| 9 | 0.2114 | 2.6262 | 3.8463 | 1.5671, 0.9637, 0.5092 | 1.4958, 0.8223, 0.5334 |
| 10 | 0.1720 | 3.6123 | 5.4211 | 2.0948, 1.0547, 0.6548 | 1.9368, 1.0914, 0.7115 |

Here j = k−1−r is the number of B₀ trits bundled coherently into each group. BLK reproduces 342's column (0.297, 0.430, 0.574, 0.760, 1.051, 1.473, 1.966, 2.626) at every k.

Growth Λ = 12 × (value_k / value_(k−1)), averaged, with per-trit rate (Λ/32)^(1/6):

| quantity | Λ, k = 4..8 | per trit | Λ, k = 6..10 | per trit |
|---|---|---|---|---|
| E | 12.77 | 0.8580 | 10.29 | 0.8277 |
| BLK | 16.33 | 0.8939 | 16.34 | 0.8940 |
| CS_BLK | 17.13 | 0.9011 | 16.95 | 0.8995 |
| low, j = 1 | 16.14 | 0.8922 | 16.11 | 0.8919 |
| low, j = 2 | 15.01 | 0.8815 | 15.05 | 0.8818 |
| low, j = 3 | 14.06 | 0.8720 | 14.18 | 0.8731 |
| top, j = 1 | 16.06 | 0.8914 | 15.53 | 0.8864 |
| top, j = 2 | 15.03 | 0.8816 | 14.71 | 0.8785 |
| top, j = 3 | 14.15 | 0.8728 | 13.76 | 0.8688 |

(E at k = 9, 10 uses lifted and random α, not the true worst, so its k = 6..10 rate reads low. Treat it as a floor, not a rate.)

**Reading it.** Each coherently bundled B₀ trit knocks Λ down by roughly 1.0 to 1.1, so the ladder from 342's 16.3 down toward 12.9 is close to evenly spaced: 16.3 → 16.1 → 15.0 → 14.1 → … → E. The low grouping holds a steady rate on both windows. The top grouping looks slightly better on k = 6..10, but its k = 9, 10 rows come from lifted α, which favour it. At the honest worst-α window (k = 4..8) the two are tied to within 0.1 in Λ. So the answer to "which drops faster" is **neither, measurably**. The low grouping is the one whose structure P0.1 explains: sharing the low trits is what makes the quadratic t-dependence die.

---

## E1. The dual t-Gram

### E1.1 The identity (PROVED, and checked exactly)

Σ_{B₀,B₀′} |S|² = Tr S² = Tr (V^H V V^H V) = Tr (V V^H V V^H) = Tr K² = Σ_{t,t′} |K|². That is cyclicity of trace and nothing else. Control C6 checks it twice:
- as floats, with relative error ≤ 3.9e−16 over every run with k ≤ 7;
- **exactly**, at k = 3, α = 31, both fibers, by expanding both sides as formal integer combinations of the N-th roots of unity: the difference has 0 nonzero coefficients.

The pairing inequality over the 4^(k−1) pairs then gives the brief's bound:

BLK ≤ CS_BLK := Σ_{A₀} |F|²·2^(k−1)·√(Tr K²).

### E1.2 The t-diagonal is B₀-free (PROVED)

At m = 1, the B₁-low bundle factors as V_t(B₀) = e(α(A⁻¹B₀ − c·A⁻²B₀²)/N)·G′_t, where G′_t = Σ_{B₁-low} e(α·A⁻¹·3^(k−1)·B₁/N) does not see B₀ at all. So |V_t(B₀)| = |G′_t| for every B₀. The quadratic phase has fallen out of the diagonal completely, exactly as the brief shouted. The script checks this to 8e−13, and the factored form agrees with the direct phase sum to 3e−14.

So K(t, t) = 2^(k−1)·|G′_t|², and the t-diagonal of Tr K² is 4^(k−1)·Σ_t |G′_t|⁴.

### E1.3 The fourth moment closes exactly (PROVED)

Write u_t = α·A_t⁻¹ mod 3^k. As t runs over [0, 3^(k−1)), A_t runs once over the residues ≡ A₀ mod 3 modulo 3^k. Inverting and multiplying by the unit α are bijections, so u_t runs once over a full class u ≡ c (mod 3), with c ≠ 0.

The B₁-low trits sit at positions k−1, …, 2k−3, so |G′|² = ∏_{j=2..k} |1 + e(u/3^j)|². Call the per-fiber fourth moment M_k = Σ_{u ≡ c mod 3, u < 3^k} ∏_{j=2..k} |1 + e(u/3^j)|⁴.

**One-step recurrence.** Split u = u′ + 3^(k−1)·v, with v ∈ {0, 1, 2}. The factors j < k only read u′. The top factor is |1 + e(θ + v/3)|⁴ with θ = u′/3^k. Expand:

|1 + e(x)|⁴ = 4(1 + cos 2πx)² = 6 + 8 cos 2πx + 2 cos 4πx.

Summing over the three values of v kills both cosines, because three equally spaced points cancel any first or second harmonic. So the v-sum is exactly 18, and M_k = 18·M_(k−1). With M_1 = 1 (one residue, empty product):

**Σ_t |G′_t|⁴ = 18^(k−1) per fiber, and the t-diagonal of Tr K² is exactly 2·72^(k−1) over both fibers.**

The same three-point argument on |1 + e(x)|² = 2 + 2 cos 2πx gives Σ_t |G′_t|² = 6^(k−1). That confirms the brief's diagonal count for S: Σ_{A₀} Σ_{B₀} S(B₀, B₀) = 2·12^(k−1). Both are checked numerically at ratio 1.0 for k = 2..10 (`raw/NEST_k2_10.jsonl`, fields `G4` and `diagK2`).

---

## E2. What the pairing route can and cannot do

### E2.1 The route ceiling (PROVED)

Every off-diagonal term |K(t, t′)|² is nonnegative, so Tr K² ≥ 72^(k−1) per fiber, and

**CS_BLK ≥ 2·2^(k−1)·√(72^(k−1)) = 2·√288^(k−1).**

So whatever the off-diagonal does, this route grows at least like Λ = √288 = 16.9706, which is **0.89969 per trit**. It is a genuine sub-0.9253 tool, but it **cannot** beat the standing 0.897791. The diagonal alone already costs 0.0019 per trit too much.

The mechanism is easy to see now. The pairing inequality charges 2^(k−1) for the pair count, and the B₀-free diagonal contributes √72 per level, so √(4·72) = √288. The diagonal is "free of the quadratic", but that is exactly why it carries no cancellation: it is the coherent mass of the B₁ bundle, and it grows at the full fourth-moment rate 18.

### E2.2 The off-diagonal (MEASURED)

| k | CS_BLK / (2·√288^(k−1)) |
|---|---|
| 4 | 1.408 |
| 5 | 1.418 |
| 6 | 1.444 |
| 7 | 1.485 |
| 8 | 1.463 |
| 9 | 1.442 |
| 10 | 1.438 |

The ratio squared is Tr K² / diagonal ≈ 2.07. So the off-diagonal t ≠ t′ mass is about 1.07× the diagonal, and flat for k = 6..10. The real CS_BLK therefore grows at the ceiling rate √288 with a constant ≈ 1.44 in front. There is no hidden sub-√288 behaviour to dig out of the off-diagonal: it is the same order as the diagonal, not smaller and not growing.

### E2.3 Pairing after bundling (MEASURED, `raw/E2b_csgroup.txt`)

YES-AND: apply the same pairing inequality to the grouped Gram M (2^r groups), CS_r = Σ_{A₀} 2^r·√(Σ_{g,g′}|M|²). Bundling trades a factor 2 in the pair count for losing the clean B₀-free diagonal, since |W_t(g)|² now carries the quadratic phase.

| bundled trits j | low: Λ (k ≥ 6) | per trit | top: Λ | per trit |
|---|---|---|---|---|
| 0 (CS_BLK) | 17.02 | 0.9001 | 17.02 | 0.9001 |
| 1 | 17.05 | 0.9004 | 16.60 | 0.8963 |
| 2 | 16.69 | 0.8972 | 16.27 | 0.8934 |
| 3 | 16.07 | 0.8916 | 15.65 | 0.8876 |

Bundling 2 or 3 trits pushes the grouped pairing bound just under 0.8978 on this window. It is a thin margin with a noisy tail (the j = 3 column jumps between k = 8, 9, 10), so this is MEASURED only. To turn it into a theorem, the grouped diagonal Σ_t (Σ_g |W_t(g)|²)² needs an exact recurrence like E1.3, and it no longer has one for free, because the quadratic phase sits inside each group sum.

---

## Controls (`raw/CTRL372.txt`, `raw/harness.txt`)

| Control | Result |
|---|---|
| C0, \|·\| → Re | Σ Re S over pairs equals E_k to 0.0 at k = 2..5. Fibered E matches the whole-pool direct sum (`lib342.E_direct`) to ≤ 4.3e−16 relative. PASS |
| C1, full digits {0, 1, 2} | E, BLK and CS all ≤ 4e−25 (zero to roundoff) at k = 2, 3, 4. The frozen factor 1 + ω + ω² = 0 and the B₁-low sum is complete. PASS |
| C2, 3 \| α | \|F\|² = 4 for both fibers (the m = 1 identity is unit-only). The BLK/E gap widens (k = 5: 1.18 vs 0.32). PASS |
| C3, base 5, digits {0, 1} | On the 20^k scale: E/20^k ≈ 0.20–0.38, BLK/20^k ≈ 0.42–0.67, CS/20^k ≈ 0.46–1.27, with E ≤ BLK ≤ CS at every k. The ordering holds and the scale is right. PASS |
| C4, base 4 | pow(2, −1, 4⁵) raises ValueError. PASS |
| C5, interval enclosure | `mpmath.iv` at 80 bits, k = 4, α = 959: CS_BLK and all 8 BLK_r values (low and top, r = 0..3) enclosed. Width below 1e−15 of the value, and every float lies inside. PASS |
| C6, Tr S² = Tr K² | float ≤ 3.9e−16; exact formal identity in the N-th roots of unity at k = 3. PASS |
| `blindspot_harness.py --selftest` | SELFTEST PASSED |

---

## Audit 269 placement

| Result | Tag | Bucket | Window | Moves the empty cell? |
|---|---|---|---|---|
| \|F(A₀)\|² = 1 for both m = 1 fibers, every unit α | PROVED | A | all k | No |
| P0.1: t-period of trit i is 3^(2k−1−m−i); full periods iff i ≥ k−1 | PROVED | A | all k, m | No |
| Same-B₀ zero lemma, with the reason for its border | PROVED | A | all k, m | No |
| Same-low-(k−2) pairs lose all quadratic t-dependence at m = 1 | PROVED | A | all k | No |
| Monotone nested ladder E = BLK_0 ≤ BLK_r ≤ BLK | PROVED | C | all k | No |
| BLK_r table, both groupings | COMPUTER-ASSISTED (interval-checked at k = 4) | C | k ≤ 10 | No |
| Nested ladder rates 0.892 / 0.882 / 0.872 per trit (j = 1, 2, 3) | MEASURED | C | k ≤ 10 | No |
| Tr S² = Tr K² | PROVED (and exact at k = 3) | A | — | No |
| B₀-free t-diagonal, Σ_t\|G′\|⁴ = 18^(k−1), diagonal = 2·72^(k−1) | PROVED | A | all k | No |
| CS_BLK ≥ 2·√288^(k−1): pairing-route ceiling 0.89969 per trit | PROVED (route no-go) | C (meta) | all k | No |
| Off-diagonal ≈ 1.07× diagonal, flat | MEASURED | C | k ≤ 10 | No |
| Grouped pairing bound 0.8972 / 0.8916 (j = 2, 3) | MEASURED | C | k ≤ 10 | No |
| Standing proved rate | unchanged at 0.897791 | C | — | No |

## Status ledger

- **Proved primitive rate:** 0.897791 per trit (339), unchanged.
- **New PROVED facts:** the P0.1 threshold, the m = 1 unit-weight identity, the exact fourth moment 18^(k−1), and the pairing-route floor √288 (0.89969).
- **New route closed:** "BLK via pairing over B₀ pairs" cannot reach 0.8978, at any k.
- **Open leads:** the nested ladder (measured 0.872 at three bundled trits) and the grouped pairing bound (measured 0.8972 / 0.8916). Both need a proved handle on a sum that still carries the quadratic phase.
- **12^k hypothesis ⇒ 0.8491:** CONDITIONAL, unchanged.

## Where this points

1. **The one-third-period sum is the cleanest next object.** At m = 1, a pair sharing its low k−2 trits has cross-sum Σ_{t<3^(k−1)} e(δ·A_t⁻¹/3^(k+1)) times a t-free phase. That is a single inverse over one third of its period: no quadratic, no B₀. If its size can be pinned exactly (it is a three-way split of a complete zero sum, so the three thirds sum to zero), it hands the r = k−2 rung of the ladder a proved bound. That is the first rung below BLK.
2. **Build the grouped fourth moment.** The E1.3 recurrence worked because the diagonal forgot B₀. With j bundled low trits, the diagonal Σ_g |W_t(g)|² remembers only j trits of B₀ plus the quadratic in them. For fixed j that is a finite-state object, so a 3^j-state transfer recurrence should give its exact growth. If that growth times 2^(k−1−j) comes in under 16.757, the grouped pairing route (measured 0.8972 at j = 2) becomes a theorem.
3. **Don't spend more on the plain pairing route.** E2.1 is a hard floor: √288 is the cost of counting pairs, against a diagonal that has no cancellation in it by construction.
