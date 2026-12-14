# Build 315: The relay partition function Z_m(ρ). The Fourier form is exact, the triangle bound is provably dead, and Z_m really does decay like a constant times the DC term

Folder: `cantor89_315/`. Script `scripts/cantor89_315.py` (modes P0, ZM, SHELL, CTRL); outputs in `raw/`.

Synced from disk before starting:
- `walshcoin305/build305.md`: the subset-sum formula and the base-(8/9) Cantor form;
- `tubeweld293/build293.md`: s_min and the (1+x)³/4 tree model, plus the B₅ relay definition from its script;
- `supermart295/` for B₅,₂, and `seamslice314/`.

## The short version

1. **The double-product Fourier identity is exact (PROVED, checked at m ≤ 6).** Z_m(ρ) = Σ_(r ∈ R_m) ρ^(S₂(r)) equals (1/8ᵐ)·Σ_h 1̂_R(h)·conj(Ŵ_ρ(h)). Both factors are the products you wrote:
   - |1̂_R(h)| = 2ᵐ·Π_j |cos(π·h·A_(m,j)/8ᵐ)|;
   - Ŵ_ρ(h) = Π_b (1 + ρ·e(−h·2^b/8ᵐ)).

   The direct sum and the Fourier sum agree to 10⁻¹⁶ at ρ = ½ and ⅓. The relay sets built by direct simulation equal Build 305's subset-sum sets for m ≤ 12, with exactly 2ᵐ distinct residues.
2. **Your lethal P0 catch is right, and it's a theorem (PROVED).** Taking |1̂_R(h)| throws away the shift 8ᵐ − 5. Shift by +5 instead, so the ghost word σ = 0ᵐ lands on 0, and the triangle sum satisfies T_m(ρ) ≥ Z_m^(0)(ρ) ≥ ρ⁰ = 1, for every ρ and every m. Measured at ρ = ½: T_m = 1.54, 2.52, 3.99, …, 17.7 for m = 1…7, growing about 1.45× per step. **Any phase-blind bound is dead on arrival.** The whole decay of Z_m lives in the phase e(−5h/8ᵐ), the one thing that tells a positive start apart from the ghost.
3. **Z_m(ρ) really does go to 0, and it tracks the DC term with a constant factor (MEASURED, m ≤ 20).** At ρ = ½ the ratio Z_m/(27/32)ᵐ settles at **0.141** (0.1382, 0.1352, 0.1440, 0.1394, 0.1403, 0.1416, 0.1409, 0.1408 for m = 8, 9, 10, 12, 15, 17, 19, 20). At the critical ρ* = 4^(1/3) − 1 it settles at **0.244**. So Z_20(½) = 4.7·10⁻³, and the nonzero frequencies cancel a steady **86% of the DC term**.
4. **What a proof would need, said plainly (CONDITIONAL).** If Z_m(ρ)/DC_m(ρ) ≤ C for all m at one ρ < ρ*, then Z_m → 0, so s_min(m) ≥ m·log(4/(1+ρ)³)/log(1/ρ) − O(1). At ρ = ½ that is s_min(m) ≥ 0.245m − O(1): **linear growth**, which is stronger than the empty cell needs. The measured s_min(m) is m − 1 to m − 3 for m ≤ 20 (s_min(20) = 17). So "bounded ratio" is a clean, true-looking target. But it is a statement about every frequency at once, and nothing here proves it.
5. **The lethal control shows the meter is faithful.** Give B₃,₂ a positive ghost by replacing (9y + 9)/8 with (9y − 7)/8, which fixes y = 7. Then s_min(m) = 3 for every m, Z_m(½) stalls at 0.44, and **the ratio blows up** (2.65, 3.22, 3.96, 4.77, 5.51, 6.73 for m = 11…16), the (32/27)ᵐ growth you'd expect. So "constant ratio" is not automatic. It is exactly the signature of *no* bounded-weight relays.
6. **The controls B₅ and B₅,₂ behave the same way as B₃,₂.** Each has its own constant ratio:
   - B₅,₂: 0.160 at ρ = ½;
   - B₅: 0.37 at ρ = ½, where Z grows because ρ = ½ is above B₅'s critical point √2 − 1. At ρ = 0.40 its ratio is 0.27 and Z decays.

   So the Fourier picture doesn't separate 3x+1-type relays from 5x+1-type relays. It separates "has a positive ghost" from "doesn't".

---

## P0 (`raw/P0.txt`)

**P0.1, the relay sets.** For each machine I built R_m (m-step relay residues mod 2^(bm)) by lifting b bits per level, tracking the exact image y_m(r). This uses y_k(r + t·2^(bk)) = y_k(r) + t·p^k.
- For B₃,₂, R_m equals {(8ᵐ − 5 + Σσ_j·A_(m,j)) mod 8ᵐ} for every m ≤ 12, with A_(m,j) = −4·8^j·9^(−(j+1)) mod 8ᵐ.
- |R_m| = 2ᵐ, so the map σ ↦ r_W(σ) is injective. That follows from the strictly increasing valuations 2 + 3j.

**P0.1, the Fourier identity.**
- Z_m by direct sum and by the FFT Plancherel sum agree to ≤ 2·10⁻¹⁶ at m = 1…6, for ρ = ½ and ⅓.
- The two product formulas match the FFT values to ≤ 2·10⁻⁸ at m = 6. The error is floating-point accumulation over 262,144 frequencies; the identities themselves are algebraic.

**P0.2, the ghost-phase obstruction lemma (PROVED).** |1̂_(c+R)(h)| doesn't depend on the shift c. So the triangle sum T_m(ρ) = (1/8ᵐ)Σ_h |1̂_R(h)||Ŵ_ρ(h)| is the same for every translate of R, and T_m ≥ max over c of Σ_(r ∈ c+R) ρ^(S₂(r)). Take c = +5: then σ = 0ᵐ sits at 0, which has weight 0, so T_m ≥ 1. ∎

| m | Z_m(½) | DC = (27/32)ᵐ | Z_m^(0)(½), ghost moved to 0 | T_m(½) |
|---|---|---|---|---|
| 1 | 0.3750 | 0.8438 | 1.500 | 1.544 |
| 3 | 0.1406 | 0.6007 | 1.898 | 3.994 |
| 5 | 0.0769 | 0.4276 | 2.233 | 8.506 |
| 7 | 0.0467 | 0.3044 | 2.261 | 17.73 |

## E1. Shells and L² (`raw/E1_SHELL.txt`)

Split the Fourier sum by v = v₂(h), with h = 2^v·u and u odd. Two exact facts drop out.

- **Silent shells (PROVED).** Every shell with v ≡ 0 (mod 3) and v ≤ 3m − 3 contributes **exactly 0**. Here's why. For j = m − 1 − v/3, the term h·A_(m,j)/8ᵐ = u·(odd)/2, because v₂(A_(m,j)) = 2 + 3j. That cosine is cos(π·odd/2) = 0, so 1̂_R(h) = 0. The data agree: shells 0, 3, 6, … are 0.0000 at every m.
- **The top shells encode the pinned bits (PROVED).** The shells v ≥ 3m − 2 only see r mod 4, and every relay residue is 3 mod 4. So their total is DC·4ρ²/(1+ρ)², which is (4/9)·DC at ρ = ½. At m = 7: 0.3044 − 0.1015 − 0.0677 = 0.1352 = (4/9)·0.3044.
- **The other shells.** With the −5 phase, every lower shell is tiny (|S_v| ≤ 0.02 at m = 7). With the ghost moved to 0, the same shells are each 0.04–0.26 and positive. That is the obstruction lemma, shell by shell: **the phase cancels every lower shell almost completely.**

**Cauchy–Schwarz (PROVED, useless).** Plancherel gives Σ_h |1̂_R|² = 8ᵐ·2ᵐ and Σ_h |Ŵ_ρ|² = 8ᵐ·(1+ρ²)^(3m). So

|Z_m − DC_m| ≤ √((2ᵐ − 4ᵐ/8ᵐ)·((1+ρ²)^(3m) − (1+ρ)^(6m)/8ᵐ)).

At ρ = ½ that bound is 0.89, 2.6, 27, 890, 2.7·10⁴, 8.3·10⁵ for m = 1, 2, 5, 10, 15, 20, which grows like (√2·1.25^(3/2))ᵐ. The same arithmetic applies to the sharp ball count N_m(K) = #(R_m ∩ B(K)): its L² error is about √(2ᵐ·|B(K)|), which always exceeds 2ᵐ·|B(K)|/8ᵐ. **So L² can never certify an empty intersection, at any K/m.**

## E1/E2. The ratio Z_m/DC_m (`raw/P0_2_ZM.txt`, `raw/E2_ZM_*.txt`)

| m | s_min | Z_m(½), B₃,₂ | ratio at ρ = ¼ | ratio at 0.40 | ratio at ½ | ratio at 0.55 | ratio at ρ* = 0.5874 |
|---|---|---|---|---|---|---|---|
| 5 | 6 | 7.69e−2 | 0.0187 | 0.0938 | 0.1798 | 0.2328 | 0.2766 |
| 10 | 10 | 2.63e−2 | 0.0072 | 0.0632 | 0.1440 | 0.1976 | 0.2430 |
| 15 | 14 | 1.10e−2 | 0.0041 | 0.0567 | 0.1403 | 0.1956 | 0.2420 |
| 20 | 17 | 4.71e−3 | 0.0028 | 0.0546 | 0.1408 | 0.1971 | 0.2439 |

At ρ = ¼ the ratio keeps falling, so Z decays even faster than DC there.

**Controls, ratio at ρ = ½:**

| machine | m = 10 | m = 14 | m = 16 / 18 | reading |
|---|---|---|---|---|
| B₅,₂ ((25y + 5)/8, (25y + 1)/8) | — | 0.155 | 0.158 / 0.161 | constant, like B₃,₂ |
| B₅ ((5y + 1)/4, (5y + 3)/4; 2 bits per step) | — | 0.381 | 0.376 / 0.368 | constant; Z itself grows because ρ = ½ > √2 − 1 |
| **B₃,₂ with a positive ghost 7** ((9y − 7)/8 on 7 mod 8) | 2.65 (m = 11) | 4.77 | 6.73 (m = 16) | **blows up**; s_min ≡ 3 |
| 3x+1, 5x+1, halving wire | no {0,1} relay Cantor set with a constant weight meter | — | — | silent, as they should be |
| negative ghosts −5, −9 | σ = 0ᵐ, 1ᵐ: weight 3m − 1, so they contribute 2ρ^(3m−1) → 0 | — | — | invisible to Z, visible to the triangle bound (the lemma) |

## Audit 269 placement

| Finding | Tag | Bucket |
|---|---|---|
| Double-product Fourier identity for Z_m(ρ) | PROVED | A |
| Ghost-phase obstruction lemma: T_m(ρ) ≥ 1 for every phase-blind bound | PROVED | A (meta no-go) |
| Silent shells v ≡ 0 mod 3; top shells = DC·4ρ²/(1+ρ)² | PROVED | A |
| Cauchy–Schwarz / L² can't certify emptiness of R_m ∩ B(K) | PROVED | A (meta no-go) |
| Z_m(½)/(27/32)ᵐ → 0.141 for m ≤ 20; ρ* ratio 0.244 | MEASURED | C |
| Bounded ratio ⇒ s_min(m) ≥ 0.245m − O(1) | CONDITIONAL (PROVED implication) | B |
| Positive-ghost control: ratio grows like (32/27)ᵐ | COMPUTER-ASSISTED | C (control) |
| Empty cell | still empty: "Z_m(ρ) → 0" is equivalent to s_min → ∞, the same wall in a new meter | — |

**Standing benchmarks:** unchanged. The empty cell now has one more exact restatement: Z_m(ρ) → 0 for some ρ ∈ (0, 1). It also has a sharper failure mode: every phase-blind Fourier bound is ≥ 1.
