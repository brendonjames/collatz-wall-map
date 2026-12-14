# Build 314: The seam slice 4·9ᵐ − 9 under every other filter, and the quadratic split's anti-correlation

Folder: `seamslice314/`. Scripts in `scripts/`, outputs in `raw/`. Campaign document: `harness294/MASTER_BRIEF_278_314.md`.

Synced from disk before starting:
- `milestone300/build300.md`: the slice, the overrun law and the record table;
- `postnikov301/build301.md`: the 0.925936 rate, the 0.9253 ceiling and Route B;
- `criticaltube289/build289.md`: the tube conventions;
- `tubeweld293/`, `lockstep307/`, and `runthree313/build313.md`.

## The short version

1. **Your width observation is exactly right, and it makes the slice cheap to run in the real tube (PROVED).**
   - Write ξ = 4·9ᵐ − 4δ, with δ ∈ [0, 1]. In cell coordinates, x_t = (9/8)^t·(9ᵐ − δ)/2.
   - At t = 0 the window is [k, k + ½] with k = (9ᵐ − 1)/2. The cut removes exactly δ ∈ [0, 1/9), which leaves **one piece of width 4/9 for every m**.
   - Even better, the cut at step t is a pure integer test: V = 9^(t+1)·(9ᵐ − δ) mod 9·2^(3t+1) has to avoid (4·2^(3t+1), 5·2^(3t+1)). At scale 9^(t+1) the δ-endpoints are integers. So the whole interval runs **exactly, in integer arithmetic, for any m**.
2. **But extinction is not O(1). It's a critical heavy tail, with no trend in m (COMPUTER-ASSISTED + MEASURED).** I ran every m = 1…2000 exactly, with a cap of 4000 steps:
   - median 181 steps;
   - 90% die by 932 steps;
   - **58 of 2000 (2.9%) are still alive at t = 4000**;
   - **P(T > t) ≈ 115/t** from t = 300 to t = 4000. That is the signature of a critical branching process started from a fixed small mass;
   - the median sits around 175–205 in every block of 500 m's.

   So your instinct about the *mass* was right: it is m-independent, and the slice has nothing special at the real place. The hoped-for "max ≈ 500" is not: no uniform bound comes out of this, only a distribution.
3. **The binary-weight filter can't reach the slice (COMPUTER-ASSISTED).**
   - S₂(4·9ᵐ − 9) ≤ 44 holds only for m ≤ 29.
   - The worst-case S₂/m climbs steadily: 1.38 (m ≈ 100), 1.49 (m ≈ 700), 1.53 (m ≈ 2000), 1.564 (m ≈ 35,000). It is heading for log₂9/2 = 1.585, which is half the bit length per m.
   - So 9ᵐ never stays binary-sparse along this range, and Build 293's weight cap reaches only m ≤ 29. Build 300's scan already covers far beyond that.
4. **Full convergence (COMPUTER-ASSISTED):**
   - every x_m with m ≤ 20,000 runs all the way down to {1} or {7, 9};
   - so do Build 300's overrun records m = 295, 4391, 9752, 157,503 and **1,384,767**. That last one is 4.39 million bits and takes 7,818,712 returns, and it drops below its start after 15 returns;
   - the first drop below the start never takes more than 12 returns for m ≤ 20,000.
5. **Rung 3a quadratic split (E2): the anti-correlation is real but partial, and it doesn't beat 0.925936 asymptotically (MEASURED).**
   - The worst unit is always v ≡ 1 (mod 3^k), where G_k sits at its ceiling (|G|/2^k → 0.4663), with a run of 2s above it: k = 4 gives 2200001₃ and k = 5 gives 222200001₃.
   - At those units Q does cancel, as you predicted: |Q|/2^(k−1) = 0.99, 0.76, 0.67, 0.58, 0.48 for k = 2…6. But that is only about 0.95 per trit.
   - The fixed-k Hölder bounds look good, 0.910 per trit at k = 6 with r ≈ 10. The marginal rates from k to k + 1, which are what an all-s bound would inherit, sit at 0.93–0.96.
6. **Master brief 278–314 is written, and the harness self-test passed.**

---

## P0. Premise checks (`raw/P0.txt`)

**P0.1, width invariance.** I checked it for m = 1…200 with exact fractions:
- x₀(I_m) = [k, k + ½];
- δ ∈ [0, 1/9) is cut, and δ = 1/9, ½, 1 survive;
- the survivor is δ ∈ [1/9, 1], which is x-width 4/9.

The brief's step-0 picture is right. The survivor side is the one that agrees with Build 300's "first post-seam step is L".

**The engine's cut test against exact fractions.** On 3600 random (m, δ) pairs with t < 8, the integer V criterion and the exact Fraction test of frac(x_t) ∈ (4/9, 5/9) give **0 disagreements**.

**One correction to the brief's two-term formula.** It has the right shape, but the clean form is x_t = (9/8)^t·(9ᵐ − δ)/2 with Δ = 4δ. The anchor's fractional part, frac(9^(m+t)/(2·8^t)), is (9^(m+t) mod 2^(3t+1))/2^(3t+1). It is computed exactly at every step, and it is what makes each m different.

**P0.2.** See E2.

## E1. The slice

### E1.1 The real tube on I_m (`raw/E1_tube_all.lines`, `raw/E1_tube_summary.txt`)

**The engine.** Each piece is an integer interval [P_lo, P_hi] at scale 9^(t+1). At step t:
- N_t = 9^(m+t+1) mod M_t, with M_t = 9·2^(3t+1);
- the forbidden P are the open intervals (N_t − 5w − jM_t, N_t − 4w − jM_t), with w = 2^(3t+1);
- the survivors are rescaled by 9.

| statistic over m = 1…2000 | value |
|---|---|
| extinct by t = 4000 | 1942 (97.1%) |
| alive at t = 4000 | 58 (m = 8, 39, 54, 62, 76, 183, …) |
| T_ext min / median / 75% / 90% / max (extinct ones) | 14 / 181 / 442 / 932 / 3964 |
| P(T > t)·t at t = 300, 1000, 2000, 4000 | 110, 118, 110, 116 |
| median by m-block (1–500, …, 1501–2000) | 176, 207, 175, 203 |

**Reading.**
- The slice's real relaxation behaves like a fresh critical branching process from mass 4/9, with the same tail law as any other small window. That's a statement that the slice is *generic* at the real place.
- What kills x_m itself is the 2-adic side: its integer relay ends after about 2–18 steps (Build 300).
- The tube can't give a uniform bound in m, because a c/t tail across infinitely many m guarantees arbitrarily long survivors.
- Compare Build 307's fresh-birth record cell [122224, 122225], alive past 300,000. The tail here is the same phenomenon at a smaller mass.

### E1.2 Binary weight (`raw/E1_S2.txt`)

| m-window | min S₂/m (at m) | mean S₂/m |
|---|---|---|
| [16, 32) | 1.517 (29) | 1.767 |
| [64, 128) | 1.381 (113) | 1.635 |
| [1024, 2048) | 1.512 (1736) | 1.587 |
| [8192, 16384) | 1.553 (8455) | 1.585 |
| [32768, 50000] | 1.564 (35494) | 1.585 |

S₂ ≤ 44 only for m ∈ {1–22, 25, 27, 28, 29}. The minimum ratio is still rising at 50,000.

### E1.3 Convergence (`raw/E1_CONV.txt`, `raw/E1_CONVREC.txt`)

- **All m ≤ 20,000 converge.** The most returns per m is 7.5, at m = 2.
- The first drop below the start takes at most 12 returns (first at m = 871).
- The records:

| m | bits | returns to {1} or {7, 9} | first drop below start |
|---|---|---|---|
| 295 | 938 | 1,655 | 8 |
| 4,391 | 13,922 | 24,796 | 9 |
| 9,752 | 30,916 | 55,161 | 12 |
| 157,503 | 499,275 | 889,700 | 12 |
| 1,384,767 | 4,389,610 | 7,818,712 | 15 |

## E2. The quadratic split (`scripts/qg314.py`, `raw/E2_QG.txt`)

**The reparametrization.** Use v = αA⁻¹ mod N = 3^(2k−1) and a = α⁻¹ mod 3^(k−1). Then

- H_a(v) = Q_a(v)·G_k(v);
- Q_a(v) = Σ_(B₀ ∈ D_(k−1)) e((vB₀ − 2⁻¹·3^k·a·v²·B₀²)/N).

That's exactly the brief's observation: only α⁻¹ mod 3^(k−1) enters the quadratic term.

**Formula check.** The triangle bound over A reproduces Build 301's column exactly at k = 2, 3, 4 (0.3648, 0.2264, 0.1206). At k = 5 I get 0.0607 against 301's 0.0461. I take the max over all units α, and 301 only uses the α that a character can produce.

| k (s) | μ_∞ = max \|QG\|/2^(2k−1) | worst unit v (base 3) | \|Q\|/2^(k−1) there | \|G\|/2^k there | best Hölder ρ(k, r), per trit |
|---|---|---|---|---|---|
| 2 (5) | 0.4667 | 201 | 0.993 | 0.470 | 0.8586 (r → ∞) |
| 3 (8) | 0.3533 | 20001 | 0.757 | 0.467 | 0.8762 (r = 16) |
| 4 (11) | 0.3131 | 2200001 | 0.672 | 0.466 | 0.8975 (r = 12) |
| 5 (14) | 0.2724 | 222200001 | 0.584 | 0.466 | 0.9024 (r = 8) |
| 6 (17) | 0.2236 | 21022000001 | 0.480 | 0.466 | 0.9103 (r = 10) |

**Marginal per-trit rates.** This is ρ(k)/ρ(k−1) to the power ⅓:

| step | r = 4 | r = 6 | r = 8 | r = 12 | r = 32 | μ_∞ |
|---|---|---|---|---|---|---|
| k 2→3 | 0.931 | 0.913 | 0.908 | 0.906 | 0.907 | 0.911 |
| k 3→4 | 0.954 | 0.948 | 0.951 | 0.956 | 0.958 | 0.961 |
| k 4→5 | 0.931 | 0.917 | 0.918 | 0.928 | 0.947 | 0.955 |
| k 5→6 | 0.950 | 0.950 | 0.950 | 0.942 | 0.931 | 0.936 |

**Diagnosis of the dark unit.**
- G_k is largest at v ≡ 1 (mod 3^k). There every factor 1 + e(v/3^t) with t ≥ 2 is near 2, and the t = 1 factor always has modulus 1, which is why |G|/2^k caps at 0.4663, not at 1.
- The quadratic phase at such v is a non-trivial Gauss-type sum over D_(k−1), exactly as you said. But choosing the top digits of v (the runs of 2s) lets the linear term v·B₀ partly undo the quadratic term on the {0,1}-digit B₀. So Q only decays at about 0.82–0.88 per k, roughly 0.95 per trit.
- The anti-correlation exists. It just isn't strong enough.

**Status.**
- The fixed-k numbers are valid bounds on M_(3k−1) at those s. They're floating-point, and well clear of every threshold, but not interval-certified.
- Turning them into an all-s rate needs a multiplicative structure in k, which I don't have. The marginal rates say that even with one, Hölder completed over all units would land around 0.93–0.95. That is no better than 0.925936.
- **Verdict: OPEN. No improvement on Rung 3a.** The completion to all units mod 3^(2k−1) is the leak: it re-admits exactly the resonant units that the Cantor inverses may never hit.

## Lethal-control gauntlet

| Control | Role | Result |
|---|---|---|
| −5, −9 | ghosts: u = ±2 is ξ = 0, outside every I_m | n/a, as in Build 289 |
| B₃ / 3x+1 | no real tube (d ≡ 0) | the tube statement is empty there, which is correct |
| halving wire | no long steps | no tube |
| 5x+1, B₅, B₅,₃ | B₅ is critical too (289) | the constant-mass window argument ports in shape: any single-piece window gives a c/t tail. Not re-run |
| 76/5, 251/13 | rational cycles, ξ undefined | silent |
| base 4/5 | Rung 3a analogues | not re-run here (301 did the controls) |
| engine vs Fraction | soundness | 0 disagreements in 3600 tests |

## Audit 269 placement

| Finding | Tag | Bucket |
|---|---|---|
| I_m is one 4/9 piece for every m; the cut is an exact integer test | PROVED | A |
| I_m extinction for m ≤ 2000: 1942 die (≤ 3964 steps), 58 alive at 4000 | COMPUTER-ASSISTED | D |
| P(T > t) ≈ 115/t, no trend in m | MEASURED | C |
| S₂(x_m) ≤ 44 only for m ≤ 29; S₂/m → 1.585 | COMPUTER-ASSISTED + MEASURED | D / C |
| x_m converges for m ≤ 20,000 and for the records to m = 1,384,767 | COMPUTER-ASSISTED | D |
| Q·G anti-correlation table, k ≤ 6; dark units v ≡ 1 mod 3^k with 2-runs above | MEASURED | C |
| Rung 3a improvement via the quadratic split | OPEN | — |
| Empty cell | still empty: the slice question "is 4·9ᵐ − 9 ever an infinite relay?" stands | — |

**Standing benchmarks:** unchanged from 313. The one exception is the slice row in the master brief, which now carries these filters.

## Files

- `scripts/seamslice314.py`: modes P0, TUBE, S2, CONV, CONVREC
- `scripts/qg314.py`: E2
- `raw/`: P0.txt, E1_tube_s*.txt/.lines, E1_tube_all.lines, E1_tube_summary.txt, E1_S2.txt, E1_CONV.txt, E1_CONVREC.txt, E2_QG.txt
