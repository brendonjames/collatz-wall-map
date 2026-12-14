#!/usr/bin/env python3
"""Build 388: write harness294/MASTER_BRIEF_278_388.md from MASTER_BRIEF_278_376.md plus Builds 377-388 (376 left untouched)."""
import sys
SRC = "/mnt/project-files/harness294/MASTER_BRIEF_278_376.md"
DST = "/mnt/project-files/harness294/MASTER_BRIEF_278_388.md"
s = open(SRC).read()
assert DST != SRC
s = s.replace("# Campaign document: Builds 278–376, the 99-build campaign", "# Campaign document: Builds 278–388, the 111-build campaign", 1)
s = s.replace("367, 370 and 376.)", "367, 370, 376 and 388.)", 1)

BUL = """- Build 377 built the +1 skew odometer. Adding 1 is a carry machine whose state is a single integer, and its reachable states are an interval whose right end is the ⌈3x/2⌉ orbit of 1 (PROVED). **The boundary of the half-tube set is one string g\\* and its prefixes, so whether any integer touches the boundary is the question "is m\\* an integer?" for one explicit 2-adic number m\\*; it is not an integer below 2⁴⁰⁹⁶ (PROVED + COMPUTER-ASSISTED).** The 334/347 paradox goes away: the closed half tube is the open one plus m\\*.
- Build 378 closed 348's degree puzzle: **deg ε_t = t for every t ≥ 2 and every odd m** (PROVED). Degree cannot tell 3 from 5, but absorption can: 3x+1 swallows 42% of all 2-adic +1 perturbations within 26 steps, identically in n, against 0.53% for 5x+1 (COMPUTER-ASSISTED), and real integers agree (MEASURED).
- Build 379 computed exact reduced denominators on every necklace to L = 34 (1.04·10⁹ necklaces per ring, a rotation multiplies N by a unit mod D, PROVED). No new integer cycles. On 3x+1 the smallest reduced denominator above 1 is 5 and it is tied again at L = 27 (PROVED, then MEASURED); the distance-to-integer meter has a zero-ghost trapdoor at exactly 1/(2^L − m) (PROVED).
- Build 380 proved **T\\*(k₀) ≤ T_cell(k₀) − 2 for every k₀ ≥ 1** and ran the exact T\\* ladder over [1, 10¹⁶): 8.000 steps per decade against log 10/log(4/3) = 8.004, and P(T\\* > t) = 0.4208·(3/4)ᵗ against 1.5510·(3/4)ᵗ for cells (MEASURED). Champions are ordinary deep admissible words, not ghost surfers.
- Build 381 gave the 3x+1 cone ringdown a closed form: the per-step survival loss is exactly 1 − H(log₃2) = 0.0500444728 bits, so κ_cone = 18.982227 ringdown steps per input bit, and the optimum banks zero height (PROVED on the coin walk). The zero-parameter record curve sits on the data (−12.0 ± 35.3 steps over B = 16..38), and champions are lucky ringdowns, not height bankers (MEASURED).
- Build 382 wrote the skew character matrix as M = H·P·H: every block's trace is Fix(π_{t+1}) − Fix(π_t) and its determinant is sgn(π_{t+1})·sgn(π_t) (PROVED, 0 mismatches on 8 machines). **The determinant is +1 on every block from t = 3 for every mx+1 (PROVED), so it is dead as an invariant.**
- Build 383 showed the three half-tube counts are one count and certified c_open to 80 digits (PROVED + COMPUTER-ASSISTED). The post-tape sign runs in long streaks and flips (to X = 2⁴⁸); survivors come in chains, so counts are over-dispersed, but less than independent chains would give (MEASURED); the ghost limit is exactly uniform on [0, 1/2) for tape survivors (PROVED).
- Build 384 found base-3/2 length is monotone and the level count is C(L) = k_L(1) − k_{L−1}(1) (PROVED). The {0, 1}-digit values are 1, 2 and 8 only, to t = 30,000 (COMPUTER-ASSISTED). **K(1) = 1.6222705028847673… is certified to 122 digits, k_t(1) = ⌊K(1)(3/2)ᵗ⌋ for every t, and k_t(1) mod M is never eventually periodic for any M ≥ 2 (PROVED).**
- Build 385 closed the past mirror at {−5, −9} and {−1, −3}, proved c_k = (−1)ᵏ over the field of three elements through w_k ≡ 7 mod 9 (PROVED), and found the record law: the decade-17 champion is ⌈3/2 × the decade-16 champion⌉ (MEASURED).
- Build 386 showed Ξ is mirror-odd and vanishes on every periodic point (PROVED), carried the upper ladder to d = 17 (137 at m = 79,699,774,322,057,803, COMPUTER-ASSISTED), and found the weight identity S₂(My, m) = 3m − S₂(y + 13, m); the negative twin X − 8^(L+1) shares the residue class.
- Build 387 exhausted the odd weight-capped half-tube tree to K = 22 (9.29·10¹⁰ nodes): **H_max(K) = 4, 10, 22, 36, 47, 66, 74, 86, 96, 114, 117, 127, 134, 150, 165, 172, 187, 203, 218, 222, 233, 253 (COMPUTER-ASSISTED)**, nodes(K) ≈ 1.97·3ᴷ, and **[H_max(K) < ∞ for every K] ⟺ [no eternal integer cell] (PROVED)**. Slope 11.73 steps per bit against the coin edge 11.949; closed tube K ≤ 20 tops at 226.
- Build 388 settled 355's low-weight survival bias. The one-step law Z_{m+1}/Z_m = α(1 + ρ) + (1 − α)[ρ + (1 − ρ)q] is PROVED (polynomial identity to m = 59, 0 failures), and exact class counts to m = 60 (5.7·10¹⁰ nodes) show **(α, q) → (1/2, 1/2): the bias is an O(1) prefactor carried by weights ≤ 5, not a rate (MEASURED)**; Σ_m Z_m(ρ) = Σ_K ρᴷ nodes(K) exactly (PROVED), so ρ_c = 1/3, the same as independent bits (CONDITIONAL on 387's nodes growth). The far-bit beam hits 387's exact H_max at all 22 weights from W = 1024 and certifies **H_max(K) ≥ L_half(K) for K ≤ 150, with H_max(150) ≥ 1724 (COMPUTER-ASSISTED, 1,200 witnesses re-run by 334's engine)**; beam slope 11.61 steps per bit at W = 65,536, climbing with W toward the coin edge 11.949.
"""
anchor = "- Build 376 resumed 346's checkpoint exactly"
i = s.index(anchor); j = s.index("\n", i) + 1
s = s[:j] + BUL + s[j:]

ROWS = """| **Half-tube boundary** (377) | — | — | **boundary = one string g\\* and its prefixes; integer contact ⟺ m\\* ∈ ℤ; m\\* not an integer below 2⁴⁰⁹⁶** | PROVED + COMPUTER-ASSISTED |
| **Carry-wave absorption** (378) | — | — | **deg ε_t = t (t ≥ 2, every odd m); universal +1 merges 42% (3x+1) vs 0.53% (5x+1) by r = 26** | PROVED + COMPUTER-ASSISTED |
| **Necklace denominators** (379) | — | — | **every necklace to L = 34: no new cycles; D_red ≥ 5 on 3x+1, tied at L = 27** | COMPUTER-ASSISTED + PROVED |
| **T\\* ladder** (380) | — | — | **T\\* ≤ T_cell − 2 (PROVED); 8.000 steps per decade over [1, 10¹⁶); P(T\\* > t) = 0.4208·(3/4)ᵗ** | PROVED + MEASURED |
| **3x+1 cone ringdown** (381) | — | — | **loss 1 − H(log₃2) = 0.0500444728 bits per step; κ_cone = 18.982227 (PROVED on the coin walk)** | PROVED + MEASURED |
| **Skew character blocks** (382) | — | — | **Tr M⁽ᵗ⁾ = Fix(π_{t+1}) − Fix(π_t); det M⁽ᵗ⁾ = +1 for t ≥ 3, every mx+1** | PROVED |
| **Half-tube counts** (383) | — | — | **three counts are one; c_open to 80 digits; ghost limit uniform on [0, 1/2)** | PROVED + COMPUTER-ASSISTED |
| **Base-3/2 spine** (384) | — | — | **K(1) to 122 digits; k_t(1) = ⌊K(1)(3/2)ᵗ⌋; k_t(1) mod M never eventually periodic** | PROVED |
| **Past mirror and Ξ** (385–386) | — | — | **mirror closure {−5, −9}, {−1, −3}; Ξ mirror-odd, 0 on periodic points; upper ladder 137 at d = 17** | PROVED + COMPUTER-ASSISTED |
| **Half-tube sparse ladder** (387) | — | — | **H_max(K) exact to K = 22 (253); nodes(K) ≈ 1.97·3ᴷ; finite ladder ⟺ no eternal integer cell** | COMPUTER-ASSISTED + PROVED |
| **Half-tube weight law and steering** (388) | — | — | **one-step law PROVED; (α, q) → (1/2, 1/2) to m = 60; ρ_c = 1/3 (CONDITIONAL); H_max(K) ≥ L_half(K) to K = 150, H_max(150) ≥ 1724** | PROVED + COMPUTER-ASSISTED |
"""
wb = "| **Wall break** | No | No | **No** (still no, after 376) | — |"
assert wb in s
s = s.replace(wb, ROWS + "| **Wall break** | No | No | **No** (still no, after 388) | — |", 1)

TAIL = """

Builds 371–376 fixed a reading, moved floors and ran a phantom to the memory ceiling. A zero residue read as an empty tail had touched exactly one #406 cell; with it fixed, wt₃(2ⁿ) ≥ 46 for n > 8, and ≤ D − 34 off one ray (371). Block pairing on Rung 3a has a proved ceiling of 0.89969 (372). The B₃,₂ coin cannot be bounded pointwise, but mixing mod 32 would do it (373). The 3x+1 cone engine got a jump tier and certified floors to K = 151 (374). The tube window engine was made exact at every block size (375), and the 454000 cell was run to 1.74 million steps, still alive and still a phantom (376). The empty cell is still empty.

Builds 377–388 turned the half tube into a ladder of finite certificates. Its boundary is one 2-adic number (377), its counts are one count (383), its spine constant K(1) is pinned to 122 digits (384), and its sparse integers are exhausted by weight to K = 22 (387) with "every rung finite" equivalent to "no eternal integer cell". Build 388 showed that the low-weight survival bias 355 saw is a bounded prefactor from weights ≤ 5, not a change of rate, and steered certified sparse witnesses out to weight 150. Around it, 378 and 381 put exact numbers on how 3x+1 absorbs carry waves and rings down, 379 and 382 closed two invariant routes, and 380, 385 and 386 sharpened the ladders. The empty cell is still empty.

## 7. Addendum: Builds 377–388, Audit 269 placement and where they live

| Build | Folder | Audit 269 bucket |
|---|---|---|
| 377 | `skewodom377/` | A (boundary = one string; m\\* criterion), D (m\\* to 4,096 bits) |
| 378 | `waveabsorb378/` | A (full degree), C (absorption census) |
| 379 | `divgap379/` | A (shift lemma, D_red ≥ 5), D (necklaces to L = 34) |
| 380 | `etastar380/` | A (T\\* ≤ T_cell − 2), C (ladder and survival laws) |
| 381 | `barrierbank381/` | A (ringdown constant on the coin walk), C (record curve) |
| 382 | `blocksieve382/` | Closure axis (determinant dead), A (block lifting rule) |
| 383 | `discrepancy383/` | A (one count, uniform ghost limit), D (c_open to 80 digits) |
| 384 | `ratbase384/` | A (spine law, non-periodicity), D (K(1) to 122 digits) |
| 385 | `pastfuture385/` | A (mirror closure, c_k law), C (record law) |
| 386 | `mirrorbreak386/` | A (Ξ symmetry), D (upper ladder to d = 17) |
| 387 | `sparsehalf387/` | B (finite ladder ⟺ no eternal cell), D (H_max exact to K = 22) |
| 388 | `halfsteer388/` | A (one-step law, summed identity), C ((α, q) → 1/2, beam slopes), D (witnesses to K = 150) |
"""
s = s.rstrip("\n") + TAIL
open(DST, "w").write(s)
print("wrote", DST, len(s))
