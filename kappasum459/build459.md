# Build 459: κ_k dies under a low-only expansion, z-summation is a dead end, and the off-diagonal grows at about 1.86 per bundled trit

**Folder:** `kappasum459/`. **Read-only deps:** `growbundle427/` (exact κ_k, the α family, Λ fits), `groupgram406/` (engine definitions, `lib406.Dset`, k ≤ 7 full sweeps), `nestedblock372/`, `harness294/`, `reposync411/`.

**Scripts:**
- `scripts/p0_459.py`: P0. The low-weight expansion identity and the rigorous κ_k bounds; one difference step in z; the difference step of length 3^m.
- `scripts/gram459.c`: the k = 8 sweep engine. j = 2, 3, low and top, float SoA, OpenMP, orbit folding, plus a list mode.
- `scripts/e2_459.py`: the off-diagonal Tr/D and the diagonal FL for every j ≤ 6, at k = 6…11. This is 427's chunked Gram with a general j list.
- `scripts/e2fit459.py`: the growth bases and the conditional exponent.
- `scripts/verify459.py`

**Raw:**
- P0: `P0.txt/json`, `P0_c.json`
- E1: `E1_lifts_k8_alphas.txt`, `E1_k8_lifts.txt`, `E1_k8_range_1_68000.txt`
- E2: `E2_offdiag.jsonl` (170 records), `E2_fit.txt/json`
- `verify.txt` (11/11), `harness.txt`, `namescan.txt`

## Short version

1. **Expanding only the low weight works (PROVED + COMPUTER-ASSISTED).**
   - The low weight W depends only on v = αw⁻¹ mod 3^h, so its frequencies live on multiples of α·3^(k+1−h). Each frequency just *shifts the unit δ* of the plain, unweighted inverse sum.
   - Result: **I^W_α(δ) = Σ_c ω_c · I(δ + cα·3^(k+1−h))**, exact (40 checks, error 1.6·10⁻¹⁴). The z-sum is never touched.
   - So **κ_k ≤ 2^(h−1)·U_k**, where U_k is the unweighted max that 406 proved decays like 3^(−k/2). That gives **κ_k → 0 at about 0.816^k**, the same rate as the exact κ_k (×0.81 per k).
   - A sharper triangle version that keeps |I| per shift lands within **1.12–1.79×** of the exact κ_k at every k = 3…11.
2. **But the high factors still cost 2^(k−h)** (no-go, COMPUTER-ASSISTED).
   - Summation by parts in z, with one step or with a step of 3^m (rough factors frozen, smooth ones summed), never beats the trivial bound 1 at the worst α, for any k = 3…9.
   - The reason is structural. The z-range is only 3^(k−h) ≈ √(3^k), and the phase β_w has denominator 3^(k+1−h). For the worst α, some w always sit at |sin πβ_w| ~ 1/Z, which kills the gain.
   - **ρ_k → 0 stays OPEN.** The obstacle has moved, though. It is no longer κ_k, it's the high half alone.
3. **k = 8 worst case (MEASURED, partial; the full sweep is priced at about 21 h).** I covered 46,197 units (about 1%) chosen where the worst cases live.
   - The worst values found are **1.27241 (low j = 2), 0.89592 (low j = 3), 1.27346 (top j = 2) and 0.90766 (top j = 3)**. All of them sit above the α = 90760 family, by 3–6%.
   - Normalized against 406's true k = 7 maxima, the local Λ is ≥ 16.80 / 16.72 / 16.39 / 16.57. **The "step down at k = 8" in 406/427 is mostly the sampling artifact 427 suspected.** The true worst case sits only 1–3% under flat.
   - Side finding: the cube-root-of-unity symmetry α → α(1 + 3^(2k−2)) holds for low groupings but **breaks for top j = 3**, as checked against 406's k = 7 sweep.
4. **The off-diagonal grows at β ≈ 1.86 (low) and 1.89 (top) per bundled trit, strictly below 2** (MEASURED, k = 6…11, j ≤ 6). The diagonal side shrinks at φ ≈ 0.62 / 0.60.
   - **Conditional (exact form):** if max FL/√2^(k−1) ≤ C₁φ^j and max Tr/D ≤ C₂β^j with **φ²β < 1**, then Λ(ε) = √288·(φ√β)^ε < √288 for every ε > 0.
   - Measured, φ√β = **0.849 (low) / 0.823 (top)**. The off-diagonal exponent that suffices is β < 1/φ² ≈ 2.6–2.8, and the data sits at 1.86–1.89.

---

## P0: bounding κ_k without paying for the high half

### The identity (PROVED)

Recall the setting. a_t = (A0 + 3t)⁻¹ mod M = 3^(k+1), h = ⌈(k+1)/2⌉, and

> W(t) = ∏_(s=2..h) |1 + e(αa_t/3^s)|².

W reads only v = αa_t mod 3^h. Expand each factor as 2 + e(x) + e(−x):

> W = Σ_c ω_c e(cv/3^h), with c = Σ_s ε_s 3^(h−s), ε_s ∈ {−1, 0, 1}, ω_c = 2^(#zeros), ℓ¹(ω) = 4^(h−1).

Now the welding trick. e(cαa/3^h) = e(cα·3^(k+1−h)·a/M), so the weight's frequency **adds to δ**:

> **I^W_α(δ) = Σ_c ω_c · I(δ + cα·3^(k+1−h))**, where I(δ) = Σ_t e(δa_t/M) is the plain inverse sum.

δ + cα3^(k+1−h) is still a unit (k+1−h ≥ 1). Each term is therefore one of 406's unweighted sums, which are already known to cancel like 3^(−k/2). Dividing by ΣW = 3^(k−h)6^(h−1):

> **κ_k ≤ (4/6)^(h−1)·3^(h−1)·U_k = 2^(h−1)·U_k**, where U_k = max_unit |I|/3^(k−1).

### The numbers (COMPUTER-ASSISTED: exact FFTs; "conv" keeps |I| per shift, maximized over α and δ by FFT along the cosets of 3^(k+1−h))

| k | h | exact κ_k (427) | conv bound | 2^(h−1)·U_k | U_k | conv / exact | 2^(k−h)·conv | 406 ρ_k |
|---|---|---|---|---|---|---|---|---|
| 3 | 2 | 0.6144 | 0.6892 | 1.0180 | 0.5090 | 1.12 | 1.38 | 0.606 |
| 5 | 3 | 0.4192 | 0.4759 | 0.7546 | 0.1886 | 1.14 | 1.90 | 0.409 |
| 7 | 4 | 0.2622 | 0.3109 | 0.6078 | 0.0760 | 1.19 | 2.49 | 0.293 |
| 9 | 5 | 0.1713 | 0.2050 | 0.4078 | 0.0255 | 1.20 | 3.28 | 0.205 |
| 11 | 6 | 0.1137 | **0.1351** | 0.2922 | 0.0091 | 1.19 | 4.32 | 0.158 |

Even k (h jumps) are in `raw/P0.txt`. They run about 1.6–1.8× and zig-zag with h.

**What closed.** κ_k → 0 is now **PROVED**: 2^(h−1)U_k combines 406's U_k ≲ 3^(−k/2) with a √2^k price, so it falls like (2/3)^(k/2) ≈ 0.816^k. The odd rows fall 1.018 → 0.755 → 0.608 → 0.408 → 0.292. In 427's words, "the right target is κ_k itself", and it's now hit with no high-factor expansion at all. The low half's cancellation is now a rigorous rate.

**What didn't close.** ρ_k ≤ 2^(k−h)κ_k still grows (1.38 → 4.32), because the 2^(k−h) is the *high* half's ℓ¹ price, and that hasn't changed.

### Summing the high half by parts in z (`raw/P0.txt` (b), (c)): an honest no-go

Write A = w + 3^h z and a ≡ w⁻¹ − 3^h w⁻² z. Then J = Σ_w W(w) e(αw⁻¹/M) S_w, with

> S_w = Σ_z H_w(z)·e(β_w z), β_w = −αw⁻²/3^(k+1−h).

- **One difference step:** |S_w| ≤ (H_w(Z−1) + Σ_z|ΔH_w|)/|sin πβ_w|.
- **Step of length 3^m:** with z = z₀ + 3^m z₁, the factors s ≤ h+m see only z₀ ("rough", frozen), and the factors s > h+m vary slowly in z₁ ("smooth", summed by parts). Take the best m for each w.

| k | α checked | (b) bound on ρ_k | (c) bound on ρ_k | share of w helped by (c) at the worst α |
|---|---|---|---|---|
| 3–7 | all units | 1.0000 | 1.0000 | 0 |
| 8 | all 13,122 | 1.0000 | 0.99999 | 3.7% |
| 9 | 3,000 sampled | 1.0000 | 1.00000 | 1.2% |

**Why it fails.** The high factors aren't smooth in z where it matters. Factor s = h+1 has period 3 in z, so its total variation is about the size of the sum itself. Freezing the rough ones leaves only Z/3^m terms in z₁, against a phase whose denominator 3^(k+1−h−m) is about 3Z/3^m. That's a *complete* sum, so there's nothing to gain. For the worst α, some w always has |sin πβ| ≈ π/(3Z). (PROVED in the sense of the computed bounds; the mechanism is HEURISTIC.)

**The yes-and.** The low half worked because its frequencies *are* unit shifts of δ. The high half's frequencies are e(c·αa/3^k) with c at scale 3^(k−s). Those are again unit shifts δ → δ + c'α·3^(s')... but with weight ℓ¹ = 4^(k−h) against a mass of 6^(k−h). Any rescue has to make the high shifts **cancel against each other**, for example by grouping the 3^(k−h) shifts δ + c'α3 into cosets and using the |I| profile along a coset (the conv bound already does this for the low half). That's the next weld.

---

## E1: the k = 8 worst case at j = 2, 3

### The engine (`gram459.c`)

This is 406's `gram406.c` restricted to j = 2, 3. It uses float structure-of-arrays V and W, one α per OpenMP iteration, and **orbit folding**. α ↔ N − α is a conjugation (406). The cube roots of unity α → α(1 + c·3^(2k−2)) also leave the low groupings invariant: against the k = 7 sweep, the 6-orbit run reproduces 406 exactly for low j = 2, 3 and top j = 2.

But **top j = 3 breaks it**: 406's max of 0.6575149 sits at α = 789872, while the 6-orbit sweep only reaches 0.6559843. So top rows must use the 2-orbit. A list-mode re-run at 406's argmaxes reproduces all four k = 7 maxima to 10⁻⁷.

**Cost.** About 63 α/s on 4 threads at k = 8. The 4.78M units below N/2 would take **about 21 h** (7 h for the low rows on 6-orbits). That's well past the cap, so I ran:

| slice | units | low j=2 | low j=3 | top j=2 | top j=3 |
|---|---|---|---|---|---|
| lifts of every k = 7 top-8 α (9 lifts each, plus conjugates) and 90760 | 864 | **1.2724126** (13553203) | **0.8959215** | 1.2553322 (90760) | 0.8554243 (90760) |
| contiguous α ∈ [1, 68000), 2-orbit | 45,333 | 1.2719258 | 0.8902811 | **1.2734624** (5467) | **0.9076590** (1093) |
| 427's α = 90760 (for reference) | 1 | 1.230569 | 0.884237 | 1.255332 | 0.855424 |

**Local Λ from k = 7 (true max) to k = 8 (lower bound on the true max)**, as √288 × (normalized k=8 / normalized k=7):

| row | k = 7 sweep max | k = 8 best found | normalized ratio | local Λ ≥ |
|---|---|---|---|---|
| low j = 2 | 0.9087731 | 1.2724126 | 0.990 | **16.80** |
| low j = 3 | 0.6430363 | 0.8959215 | 0.985 | **16.72** |
| top j = 2 | 0.9322915 | 1.2734624 | 0.966 | **16.39** |
| top j = 3 | 0.6575149 | 0.9076590 | 0.976 | **16.57** |

**Reading (MEASURED, lower bounds).** With only 1% of the units, the worst case at k = 8 already sits within 1–3.4% of flat. 406/427's sampled k = 8 rows were 3–6% lower. So the 427 suspicion holds: most of the "step down" was sampling. At fixed j the local Λ hugs √288 = 16.97, which is exactly 406's fixed-j no-go. **The 100% certificate at k = 8 is OPEN (≈ 21 h).**

---

## E2: off-diagonal growth in j, and the exact conditional exponent

Here max Tr K_g²/D is taken per A0 over an α sample: the lifted k = 7 champions, 90760, and random units (35 / 20 / 55 / 29 / 18 / 13 α at k = 6…11). The k = 7 sample never exceeds 406's full-sweep maxima (checked).

| k | low: Tr/D for j = 1…6 | top: Tr/D for j = 1…6 |
|---|---|---|
| 8 | 3.51, 6.28, 10.50, 23.18, 38.01, 69.52 | 3.65, 6.73, 12.74, 27.07, 47.58, 80.20 |
| 9 | 3.35, 5.84, 10.47, 19.19, 40.15, 75.56 | 3.29, 5.72, 10.93, 22.57, 40.69, 71.16 |
| 10 | 3.21, 5.31, 9.62, 17.91, 36.40, 70.46 | 3.20, 5.66, 10.03, 20.47, 44.22, 72.57 |
| 11 | 3.20, 5.62, 9.71, 18.13, 37.42, 65.53 | 3.14, 5.47, 10.30, 19.95, 41.27, 71.62 |

Fitting log(max) = const + j·log β, with j ≤ k−3 so at least 4 group-trits remain:

| | β per k = 7, 8, 9, 10, 11 | pooled β (k = 8–11) | pooled φ (FL side) | φ√β | condition β < 1/φ² |
|---|---|---|---|---|---|
| low | 1.84, 1.84, 1.87, 1.87, 1.84 | **1.857** | 0.623 | **0.849** | 2.58 |
| top | 1.89, 1.92, 1.87, 1.90, 1.89 | **1.894** | 0.598 | **0.823** | 2.80 |

So **the growth base sits strictly below 2.000, at about 1.86–1.89, and it's flat in k**. That's MEASURED on samples, which can only underestimate maxima. Note also that Tr/D at fixed j *falls* slightly with k (3.51 → 3.20 for low j = 1), so no worst-α resonance builds up.

**The exact conditional (PROVED as an implication).** Per A0 and α, CS_r/√2^(k−1) = (FL/√2^(k−1))·√(Tr/D). If, for all k and j ≤ εk,

> max_α FL/√2^(k−1) ≤ C₁φ^j and max_α Tr/D ≤ C₂β^j, with **φ²·β < 1**,

then CS_r/√2^(k−1) ≤ C₁√C₂·(φ√β)^(εk), so **Λ(ε) = √288·(φ√β)^ε < √288 for every ε > 0**.

- With the measured φ (0.60–0.62), the off-diagonal exponent that suffices is **β < 1/φ² ≈ 2.6–2.8**. So even "Tr/D ≤ C·2^j" would be enough, with room.
- Using 427's *proved* floor φ ≥ 0.2553 gives nothing, because the condition needs an **upper** bound on the diagonal. That diagonal upper bound (FL shrinking like 0.6^j) is the second missing lemma, next to the off-diagonal one.

At ε = ½ the measured numbers give Λ ≈ 16.97·0.849^0.5 ≈ 15.6 (low) and 15.4 (top), consistent with 427's path fits (14.1–15.5, which include finite-k drift).

---

## Claim ledger

| claim | tag |
|---|---|
| I^W_α(δ) = Σ_c ω_c I(δ + cα3^(k+1−h)) | PROVED (40 checks, 1.6·10⁻¹⁴) |
| κ_k ≤ 2^(h−1)U_k, so κ_k → 0 at ≈ 0.816^k (given 406's U_k bound) | PROVED |
| conv bound within 1.12–1.79× of the exact κ_k, k ≤ 11 | COMPUTER-ASSISTED |
| summation by parts in z (step 1 or 3^m) never beats 1 at the worst α, k ≤ 9 | COMPUTER-ASSISTED (no-go) |
| ρ_k → 0 | OPEN (the high half's 2^(k−h)) |
| k = 8 worst case ≥ 1.27241 / 0.89592 / 1.27346 / 0.90766, so local Λ ≥ 16.4–16.8 | MEASURED (1% of units, lower bounds) |
| cube-root symmetry folds low groupings and top j = 2, not top j = 3 | COMPUTER-ASSISTED (k = 7) |
| full k = 8 certificate | OPEN (≈ 21 h) |
| Tr/D growth base β ≈ 1.86 (low) / 1.89 (top) < 2, flat in k | MEASURED (samples) |
| φ²β < 1 ⟹ Λ(ε) < √288 for all ε > 0 | PROVED (implication) |
| upper bounds FL ≲ φ^j and Tr/D ≲ β^j | OPEN (both needed) |

## Gates

| gate | result |
|---|---|
| `verify459.py` | 11/11 PASS (`raw/verify.txt`) |
| `harness294 --selftest` | SELFTEST PASSED |
| namescan | `raw/namescan.txt` |
| writes outside `kappasum459/` | none (scratch in `/tmp/v459`) |
