# Build 416: The sibling collision kernel isn't sparse, and the top-bit fiber trick doesn't carry over to it. Pairing against the ancestors' residue law works for split ages 1–2 and is worse than useless from age 4 on. But the anatomy is now clear: young spikes are phase resonances of the kernel's mean, and the "ancient" O(1) noise is plain shot noise, a few hundred squared-tilt ancestor balls read through a kernel whose relative spread stays around 1–2

Folder: `ancientspec416/` (`scripts/`, `raw/`, this file). Machines, coin rule and notation as in `key3lca414` and `key3golden415`: B₃,₂ (`B32`), B₅,₂ (`B52`), B32P.
- The **age-j sibling kernel** at an ancestor with image u and phase h = P^d: take its two children (t = c, c + 4), push each j − 1 more levels, and weigh every cross pair by ρ^S₀ρ^S₁.
- Tot_j(u) is the total cross mass and Coll_j(u) is the part that agrees mod 32. **D_j := 32·Coll_j − Tot_j**, a function on ℤ/2^(3j) (Build 414 proved that's its exact period).
- The net off-diagonal contribution of age j to C₅·N_eff, in ball units, is
  > **N_eff(m)·Π_m(j)·Δ₅(m, j) = 2·Z_(m−j)(ρ²)·⟨π_(m−j)^(ρ²), D_j⟩ / Z_m(ρ²)**,
  
  with π^(ρ²) the squared-tilt ancestor law mod 2^(3j).

**Read-only dependencies:** `key3lca414/` (its exact split table, which this build reproduces), `key3golden415/` (exact count dump and N_eff^(ρ²) tables), `key3wave413/` (fiber law), `reposync411/scripts/namescan411.py`, `harness294/`.

## Scripts

| Script | What it does |
|---|---|
| `lib416.py` | The kernel at any tilt (exact int64 at ρ = ½, float64 at 4/7), the ancestor-law reader, the ±1 character transform. |
| `anc416.c` | Squared-tilt ancestor laws mod 2²¹ at every depth ≤ 23 (ρ² = ¼ and 16/49), 1.7 s per machine. |
| `spec416.py` | For each machine, tilt, age j ≤ 7 and every tree phase: kernel anatomy, then pairing against the real ancestors for every m ≤ 28. j = 7 on 2²¹ residues takes 7 min per machine. |
| `ana416.py` | P0/E1/E2 tables, the exact cross-check against Build 414, resonances, the shot-noise test. |
| `verify416.py --verify` | **24/24** checks. |

**Raw:** `spec_<MACH>_<rho>_j<j>.json` (every phase and every (m, j) point), `P0.txt`, `E1.txt`, `E2.txt`, `ana.json`, `verify.txt`, `harness.txt`, `namescan.txt`.

---

## The short version

1. **The engine is exact.** Kernel × ancestor law reproduces Build 414's split table at **153 of 153 (m, j) points on every machine**, to 10⁻¹⁵ relative.

2. **Top-bit fiber cancellation does not restrict D_j (COMPUTER-ASSISTED, exact integers; your hunch breaks here).**
   - The top-3-bit fiber sums of D_j are **nonzero at every phase, for every j = 1..7, on all three machines**.
   - Worse, the lane the fiber trick would kill (cyclic q ≡ 0 mod 8, i.e. functions of the bottom 3j − 3 bits) is where **43–63% of D_j's non-mean energy lives**.
   - There *is* a weaker symmetry: D_j(u + 2^(3j−1)) = D_j(u) exactly (all odd cyclic lanes vanish) at most phases for j ≤ 3 (25/28, 23/27, 17/26 on B₃,₂). It dies out by j = 6.
   - So no sparse lane, no low rank.
   - Why the 413 trick doesn't transfer (mechanics): a top-bit shift slides *one* landing point by a bijection. Here it shifts *both* siblings, and it flips the branch of the last step for both. Whether they agree mod 32 isn't preserved by that.

3. **What the kernel looks like as j grows (MEASURED, B₃,₂ medians over phases).**

   | j | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
   |---|---|---|---|---|---|---|---|
   | \|uniform-ancestor excess\| D̄/T̄ | 1 | 1 | 1 | 0.77 | 0.51 | 0.20 | 0.14 |
   | relative spread std(D)/mean(Tot) | 0.92 | 1.45 | 1.87 | 1.98 | 1.50 | 1.27 | 0.87 |
   | ancestor collision C_3j(π^(¼)) at that resolution | 0.17 | 2.3 | 20 | 163 | 1.5·10³ | 1.4·10⁴ | 1.3·10⁵ |

   The kernel's mean fades by about ×0.65 per age from j = 4. Its spread fades much more slowly, only about ×0.8 per age.

4. **The pairing bound works young and dies old (PROVED inequality, COMPUTER-ASSISTED evaluation).**
   - The bound is |⟨π, D⟩| ≤ |D̄| + ‖π − U‖₂‖D − D̄‖₂, plus a class-by-class version over 2-adic frequency classes ("character energy").
   - In units of the pair mass, it's 1.3 and 2.9 at j = 1, 2. Then **27, 73, 113 and 240 at j = 4..7**, where the trivial bound |Δ₅| ≤ 31 is better.
   - Character energy trims 20–40% but can't change the scaling.
   - The reason is the bottom row of the table: the squared-tilt ancestors are a few hundred balls, and they're being compared against 2^(3j) cells.
   - At B = 4 ball units, the character-energy bound certifies **37/175** (m, j) points on B₃,₂ (all at ages 1–3), against **156/175** that truly are ≤ 4. The golden tilt 4/7 certifies 45/153 (Build 415's tilt helps a little here, not much).

5. **Young spikes are resonances of the kernel's mean (COMPUTER-ASSISTED).**
   - Every positive spike above 4 ball units sits on a phase where the uniform-ancestor excess D̄_j(d)/T̄_j(d) > ½: **18/18 on B₅,₂, 10/12 on B₃,₂**.
   - At j = 1 that's exactly Build 414's d ≡ 7 mod 8 (D̄/T̄ = 15 exactly, the 7-branch resonance). At j = 2 it's d ∈ {1, 23, 24} on B₃,₂.
   - So the "resonant frequency mode" is the zero mode of D_j at resonant phases. They're isolated, they're predictable from the kernel alone, and they thin out with age: no phase exceeds ½ at j = 6 on B₃,₂.

6. **Ancient O(1) noise is shot noise (MEASURED).**
   - The model: |net| ≈ (pair mass)·std(D_j)/mean(Tot_j)/√N_eff^(¼)(m − j).
   - It matches the data at j = 4..7 with median ratio **0.82 (B₃,₂), 0.90 (B₅,₂), 0.67 (B32P)** over 94 points each. The tail runs to about 3.5×, which is where resonances poke through.
   - Behind the scenes, the uniform-reference split is a terrible decomposition. "Uniform part" and "fluctuation part" are each **10–25× the actual net**, and they cancel. The ancestors aren't anywhere near uniform at resolution 2^(3j).

**Where the Ω wall stands.** The per-age bound (N_eff·Π·|Δ₅| ≤ B) can't come from any inequality that compares the ancestors with the uniform law at the kernel's own resolution. That's PROVED-in-practice by the scaling above: C_3j grows ×8 per age while the ball count barely moves. What the data supports instead is a shot-noise statement, std(D_j)·N_effΠ(j)/√N2(m − j) = O(1), plus resonance bookkeeping. Turning that into a proof needs a decorrelation statement between *where the squared-tilt ancestors sit* and *what the kernel does there*. That's OPEN, and it's the real shape of the wall.

---

## P0. Anatomy of D_j (`raw/P0.txt`)

All three machines, every tree phase d (h = P^d mod 2^(5+3j)), j = 1..7, exact int64 kernels at ρ = ½ (float at 4/7).

| machine, j | fiber sums all 0 | odd lanes all 0 | non-mean energy in q ≡ 0 mod 8 | mean D̄/T̄ over phases | phases with D̄/T̄ > ½ |
|---|---|---|---|---|---|
| B₃,₂ 1 | 0/28 | 25/28 | 0.00 | +0.714 | 7, 15, 23 |
| B₃,₂ 2 | 0/27 | 23/27 | 0.43 | −0.407 | 1, 23, 24 |
| B₃,₂ 3 | 0/26 | 17/26 | 0.60 | −0.475 | 4, 15, 19, 22 |
| B₃,₂ 4 | 0/25 | 6/25 | 0.55 | +0.141 | 8 phases |
| B₃,₂ 5 | 0/24 | 2/24 | 0.63 | −0.115 | 13, 14, 15 |
| B₃,₂ 6 | 0/23 | 0/23 | 0.52 | −0.085 | none |
| B₃,₂ 7 | 0/22 | 0/22 | 0.58 | −0.043 | none |
| B₅,₂ 7 | 0/22 | 0/22 | 0.58 | +0.059 | 1, 19 |
| B32P 7 | 0/22 | 0/22 | 0.61 | −0.068 | none |

- **B32P at j = 1 has D̄/T̄ = −1 at every phase.** Its siblings never collide (Build 414's (9h ∓ 3)/2 gaps), so no resonance ever appears (verified fresh).
- The binary-character (±1) spectrum tells the same story. Energy sits on characters involving the high bits: 69–98% of it on characters that read some bit above bit 2, at j = 5 (three phases checked).
- The kernel has **no sparse lane and no low-rank structure** to exploit.

## E1. Norms and pairing bounds (`raw/E1.txt`)

**Exact cross-check.** The kernel × ancestor nets match `key3lca414` at **153/153** points per machine (j ≤ 7, m ≤ 28), max relative error 5·10⁻¹⁶ (B₃,₂).

**Bound / pair mass (median over m), ρ = ½.** b_pair is the plain pairing inequality; b_lane is the class-by-class version. Trivial = 31.

| j | B₃,₂ b_pair | B₃,₂ b_lane | B₅,₂ b_lane | B32P b_lane | median C_3j(π^(¼)) on B₃,₂ | rms true net (B₃,₂) | rms "uniform part" |
|---|---|---|---|---|---|---|---|
| 1 | 1.50 | **1.31** | 1.31 | 1.01 | 0.17 | 4.61 | 4.97 |
| 2 | 3.90 | **2.91** | 3.71 | 1.45 | 2.3 | 2.31 | 6.92 |
| 3 | 12.1 | 7.71 | 8.08 | 4.00 | 20 | 1.97 | 9.13 |
| 4 | 39.0 | 26.9 | 17.3 | 9.10 | 163 | 3.21 | 39.6 |
| 5 | 84.0 | 73.1 | 41.3 | 16.5 | 1,500 | 3.57 | 39.2 |
| 6 | 145 | 113 | 103 | 32.4 | 13,600 | 2.30 | 26.9 |
| 7 | 339 | 240 | 284 | 48.0 | 125,000 | 2.19 | 49.8 |

At the golden tilt 4/7 the bounds are about 10–30% lower for j ≤ 6. Same shape.

## E2. Certification and resonances (`raw/E2.txt`)

**Points with N_eff·Π·|Δ₅| certified ≤ B (best of character-energy and trivial), against the truth:**

| | B = 1 | B = 2 | B = 4 | B = 8 |
|---|---|---|---|---|
| B₃,₂ ρ = ½ (175 points, j ≤ 7) | 12 (true 65) | 25 (123) | **37 (156)** | 49 (…) |
| B₅,₂ ρ = ½ | 12 (64) | 22 (120) | 38 (154) | 50 |
| B₃,₂ ρ = 4/7 (153 points, j ≤ 6) | 15 (48) | 29 (82) | 45 (127) | 59 |

By age on B₃,₂ at B = 4: j = 1: 22/28, j = 2: 14/27, j = 3: 1/26, **j ≥ 4: 0**.

**Resonances.** Every (m, j) point with |net| > 4 is listed in `raw/E2.txt` with its phase's D̄/T̄. Positive spikes on resonant phases: B₅,₂ 18/18, B₃,₂ 10/12, B32P 3/4. Negative excursions below −4 are all at small m (≤ 10) or j ≥ 5, where shot noise is large. The only big negative contribution at large m is B₃,₂ (25, 6): −5.3.

**The shot-noise law.** |net| ≈ (pair mass)·(std D_j/mean Tot_j)/√N_eff^(¼)(m − j), checked at j = 4..7:

| | points | median ratio | rms ratio | 90th percentile |
|---|---|---|---|---|
| B₃,₂ | 94 | 0.82 | 2.17 | 3.67 |
| B₅,₂ | 94 | 0.90 | 2.24 | 3.14 |
| B32P | 94 | 0.67 | 0.89 | 1.11 |

The squared-tilt ball counts N_eff^(¼) come from Build 415 (534 at depth 28 on B₃,₂).

## Controls

| control | result |
|---|---|
| Build 414 split table reproduced | 153/153 per machine ✓ |
| j = 1 resonance at d ≡ 7 mod 8: D̄/T̄ = 15 exactly; off resonance −1 | fresh exact ✓ |
| B32P siblings never collide at j = 1 | D̄/T̄ = −1 at every phase ✓ |
| B32P: tiny nets (rms 0.2–0.6 at j ≥ 5) because its pair mass is tiny | ✓ |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** ✓ |
| `namescan411.py build416.md` | **NAME SCAN CLEAN** ✓ |
| `verify416.py --verify` | **24/24** ✓ |

## Status ledger

| Statement | Tag |
|---|---|
| Net age-j contribution = 2 Z_(m−j)(ρ²)⟨π, D_j⟩/Z_m(ρ²) | PROVED + 459/459 exact matches |
| Top-3-bit fiber sums of D_j vanish | **REFUTED** (0 phases out of 175 per machine) |
| D_j lives in a sparse character lane | **REFUTED** (43–63% of energy in the very lane the fiber trick would kill) |
| Top-bit flip invariance D_j(u + 2^(3j−1)) = D_j(u) | COMPUTER-ASSISTED at most phases for j ≤ 3; fails at all phases for j ≥ 6 |
| Pairing / character-energy bound useful for j ≤ 2, worse than trivial for j ≥ 4 | COMPUTER-ASSISTED |
| Young positive spikes = phases with large uniform-ancestor excess | COMPUTER-ASSISTED (28/30 across B₃,₂ and B₅,₂) |
| Ancient fluctuations follow the shot-noise law | MEASURED (median ratio 0.82–0.90) |
| Age bound N_eff·Π·\|Δ₅\| ≤ B for all (m, j) | **OPEN**. A resolution-2^(3j) pairing route is ruled out |

## What I'd weld next

1. **Bound against balls, not cells.** Replace the pairing inequality with a second-moment bound over the actual ancestors: Var⟨π, D⟩ = Σ_v Σ_v′ w_v²w_v′²·Cov(D(u_v), D(u_v′)). That only needs the kernel's *autocorrelation between ancestor pairs*, and those are themselves split-age pairs one level up. It's a recursion in j, and it might close.
2. **Resonance calendar.** The young resonant phases are a finite, computable list per j: the phases where the j-step sibling gap is ≡ 0 mod 32 on some branch word. Tabulate them for j ≤ 7 exactly and subtract them, leaving only the shot-noise part to bound.
