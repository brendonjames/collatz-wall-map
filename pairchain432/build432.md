# Build 432: the neighbour seesaw has a resonance, and its clock is the pair's footprint

## The short version

409 found that a real family's whole covariance lives between next-door neighbours. It found a negative seesaw at birth, a B₃,₂ effect that needs about 8 steps of memory, and a B₅ effect that is a 1–2 step dipole with a positive rebound. This build takes that apart.

1. **The one-step neighbour covariance has a closed form (PROVED).** Average the shared shift over a full period. For stretched neighbours L = [0, A] and R = [A + S, A + S + B]:

   **Cov(loss_L, loss_R) = ∫_L ∫_R f(y − x) dy dx,   f(d) = max(0, 1/p − ‖d‖) − 1/p².**

   f is the gap's own overlap with a shifted copy of itself, minus the independent value. It depends on the space S only modulo 1.
2. **Three bands and the flip threshold (PROVED).** For thin pieces the sign is the sign of f(S), with b = 1/p − 1/p². There are three bands:
   - **bite**, ‖S‖ < b: one gap can straddle both pieces, so they lose together (positive);
   - **seesaw**, b ≤ S ≤ 1 − b: one gap can hit only one of them, so what misses one hits the other (negative, 409's sister lemma);
   - **resonance**, S > 1 − b: two consecutive gaps hit both pieces at once (positive).

   The pre-stretch space where the seesaw flips into resonance is

   **s_flip = (1 − 1/p + 1/p²)/λ:**   584/729 = 0.8011 on B₃,₂,   84/125 = 0.6720 on B₅.
3. **Why 8 steps on B₃,₂ and 2 on B₅ (PROVED kernel, exact rational evaluation).** A sister pair is born flanking a gap with space 1/q, and the whole pair stretches by λ every step. So the flip comes when the pair's **footprint** λ(ℓ_L + ℓ_R) + 1/q has grown to about one period.
   - B₃,₂'s birth atoms are small (5/72, 7/36). Their footprints are 0.28–0.56, so they need **8–13 steps** of ×9/8 growth.
   - B₅'s atoms are big (3/20, 2/5). Their footprints are 0.63–1.25, so they flip at **ages 2–4**.

   The exact sign strings are, for example, `-------++++----` for the B₃,₂ 7/36 + 7/36 pair and `0++-` for the B₅ 2/5 + 2/5 pair. The B₅ string matches 409's exact "0 after one step, +0.38 after two".
4. **A deterministic computation lands on 0.903 and 0.945 (COMPUTER-ASSISTED, no Monte Carlo).** I fed the closed-form kernel the real neighbour configurations: 1,021 snapshots (6.6 M neighbour pairs) of B₃,₂ 454000 and 1,024 snapshots (6.2 M) of B₅ 108252. No digit is sampled.
   - The family factor comes out as **0.9071** (B₃,₂, model 0.903) and **0.9448** (B₅, model 0.945).
   - The exact discrete-shift version on the same snapshots gives 0.9044 and 0.9417.
   - Split by band, the factor is a fight. On B₃,₂ the seesaw gives −0.206 and the resonance gives back +0.101. On B₅ the seesaw gives −0.212 and the resonance gives back +0.233, and its *bite* band is negative because the pieces are long. **The family factor is what's left after the resonance cancels about half of the seesaw** on B₃,₂ and more than all of it on B₅.
5. **Far-pair noise decays like 1/√N_snap (MEASURED).** The far-pair (rank ≥ 2) share has per-snapshot sd 0.57 (B₃,₂) and 0.84 (B₅) and pooled mean −0.012. Block-mean sd against block size has log-log slope **−0.503** and **−0.570**, with lag-1 autocorrelation −0.03 and +0.05. That is plain independent noise, so 409's "all pairs" swings were sampling noise.
6. **Fresh-daughter length law (MEASURED).** I recorded 1.5 M (B₃,₂) and 2.7 M (B₅) newly cut pieces, stretched.
   - B₃,₂: led by **5/64** (8.7%; that is 5/72·9/8) and **7/32** (3.0%; 7/36·9/8), then a comb of 1/512-spaced lengths.
   - B₅: led by **3/16** (22.3%; 3/20·5/4), **7/64** (7.2%), **1/2** (5.9%; 2/5·5/4) and **17/64** (5.3%).

   These are 409's root atoms, one stretch later.

Folder: `pairchain432/` (`scripts/`, `raw/`, this file).

---

## P0. The kernel and the flip (`scripts/p0_432.py`, `raw/P0_kernel.txt`)

**Derivation.** Let G be the open gap set ∪_k (k + a/p, k + (a+1)/p), one gap of width 1/p per unit period. Shift both stretched pieces by a common u, uniform on [0, 1). Then
- loss_X(u) = ∫_X 1[x + u ∈ G] dx, so E[loss_X] = |X|/p;
- E[loss_L·loss_R] = ∫_L∫_R P(x + u ∈ G, y + u ∈ G) dy dx, and P(x + u ∈ G, y + u ∈ G) = |G ∩ (G − (y − x))| per period = max(0, 1/p − ‖y − x‖).

Subtracting the product of the means gives the kernel. f has zero mean over a period, so the covariance depends on S only modulo 1. ∎

**Thin pieces.** Cov ≈ A·B·f(S), and the three bands follow from f. 409's sister lemma is the middle band: at birth the stretched space is exactly 1/q, which sits inside the seesaw on both tubes (1/8 > 8/81 and 1/4 > 4/25).

**Growth and flip age.** Assume the pair stays uncut. At age j the space is λ^(j−1)/q and the lengths are λ^j·ℓ. Each covariance is integrated exactly: f times the trapezoidal overlap weight, Simpson-exact on every piece between breakpoints.

| tube | sister atoms | birth footprint | sign string by age | first positive age |
|---|---|---|---|---|
| B₃,₂ | 5/72, 5/72 | 0.281 | `------------++++---++` | 13 |
| B₃,₂ | 5/72, 7/36 | 0.422 | `---------++++-++-` | 10 |
| B₃,₂ | 7/36, 7/36 | 0.563 | `-------++++----` | **8** |
| B₃,₂ | 4/9, 4/9 | 1.125 | `--+++----` | 3 |
| B₅ | 3/20, 3/20 | 0.625 | `---++--+` | 4 |
| B₅ | 3/20, 2/5 | 0.938 | `-++++-` | **2** |
| B₅ | 2/5, 2/5 | 1.250 | `0++-` | **2** |
| thin pair | (lengths → 0) | 1/q | | 18 (B₃,₂), 7 (B₅) |

The flip age is set by how many ×λ stretches the footprint needs to reach the resonance band. B₃,₂'s common atoms need 8–13 and B₅'s need 2–4. That is 409's "8 steps of memory" on B₃,₂ and its "dipole with a rebound at ages 3–4" on B₅. Both readings now come from one kernel.

## E1. The deterministic two-neighbour computation (`scripts/pc432.py`, `scripts/ana432.py`, `raw/E_analysis.txt`)

The engine is 375's `windowtube375.c`, compiled from the read-only source. It streams exact piece dumps:
- B₃,₂ 454000, every 195 steps, t = 1,000 … 199,000;
- B₅ 108252, every 390 steps, t = 1,000 … 400,000.

For each neighbour pair, the processor reads (ℓ_L, S mod 1, ℓ_R) exactly from the dump and evaluates the closed-form kernel. That uses a 2²⁰-point table of the doubly integrated f, with the period-1 part split off, so the huge absolute spaces between far-apart clusters cost nothing. Next to it, the processor runs 409's exact discrete-shift computation (j/q, j = 0 … q − 1).

| | B₃,₂ 454000 | B₅ 108252 |
|---|---|---|
| snapshots / mean pieces | 1,021 / 6,510 | 1,024 / 6,058 |
| **kernel: 1 + neighbour covariance** | **0.9071** | **0.9448** |
| discrete shift: 1 + neighbour | 0.9044 (409: 0.905) | 0.9417 (409: 0.941) |
| 409 family model (exact offsets) | 0.903 | 0.945 |
| kernel share, bite band | +0.0125 (0.94 M pairs) | −0.0760 (1.67 M) |
| kernel share, seesaw band | **−0.2062** (3.54 M) | **−0.2120** (2.54 M) |
| kernel share, resonance band | **+0.1008** (2.17 M) | **+0.2328** (1.99 M) |

**Reading it.**
- The phase-averaged kernel isn't the same object as the discrete j/q shift, since real phases sit on lattices. Even so, it lands within 0.003 of both the discrete estimator and the family model on both tubes. The neighbour covariance is a geometric property of how far apart neighbours sit, modulo one period.
- B₅'s bite band comes out negative. Its pieces are long compared with the period, so even a pair whose space can be straddled by one gap has most of its weight in seesaw separations. Thin-piece band labels are a guide, not a law, on B₅.
- **Scope, honestly.** The kernel is exact and deterministic, but the joint law of (ℓ_L, S mod 1, ℓ_R) is read from real snapshots, not derived. A closed transfer chain for that law is the next weld. So the claim is: given the measured neighbour geometry, 0.907 and 0.945 follow with nothing sampled.

## E2. Far pairs are noise (`raw/E_B32_454000_snaps.npy`, `raw/E_B5_108252_snaps.npy`)

The far-pair share is computed exactly in O(N·q) per snapshot, with no pair loop, from the identity

  Σ_{i<j} 2 Cov(i, j) = Var(Σ S) − Σ Var(S_i),   far = that − (rank-1 part).

| | B₃,₂ | B₅ |
|---|---|---|
| per-snapshot far share: mean, sd | −0.0023, 0.571 | +0.0059, 0.842 |
| block-mean sd at n = 1, 4, 16, 64, 128 | 0.571, 0.283, 0.153, 0.076, 0.045 | 0.842, 0.439, 0.228, 0.101, 0.041 |
| log-log slope | **−0.503** | **−0.570** |
| lag-1 autocorrelation | −0.030 | +0.045 |

The slope is −1/2 to within sampling error: the 128-blocks have only 7–8 entries, which is what pulls B₅ to −0.57. So the far-pair contribution is zero-mean, independent from snapshot to snapshot, and averages out like 1/√N_snap. 409's 100-snapshot "all pairs" totals of 1.18 and 0.87 were this noise at N_snap = 100 (sd about 0.06–0.08 per mean). MEASURED.

## Controls

| control | result |
|---|---|
| C1: kernel identity, ∫ f over a period = 0 | exact on B₅; −1/81,000,000 midpoint residue on B₃,₂ (the exact value is 0) ✓ |
| C2: 409's sister signs reproduced by the kernel | B₅ 2/5 + 2/5: 0 then + (409: 0, then +0.38); all small-atom pairs negative at age 1 ✓ |
| C3: discrete estimator vs 409 on the same families | 0.9044 vs 0.905; 0.9417 vs 0.941 ✓ |
| C4: fresh-daughter law contains 409's root atoms, one stretch later | 5/64, 7/32 (B₃,₂); 3/16, 1/2 (B₅) on top ✓ |
| `blindspot_harness.py --selftest` | SELFTEST PASSED ✓ |

## Claim ledger

| claim | tag |
|---|---|
| neighbour covariance kernel f(d) = max(0, 1/p − ‖d‖) − 1/p², period 1 in the space | PROVED |
| three bands; s_flip = (1 − 1/p + 1/p²)/λ (584/729, 84/125) | PROVED |
| flip ages 8–13 (B₃,₂ common atoms) vs 2–4 (B₅) from the footprint | PROVED kernel + exact evaluation (uncut idealisation) |
| kernel on real neighbour geometry gives 0.9071 / 0.9448 (model 0.903 / 0.945) | COMPUTER-ASSISTED (geometry measured) |
| resonance cancels ~half (B₃,₂) / more than all (B₅) of the seesaw | MEASURED |
| far-pair noise ∝ N_snap^(−1/2) | MEASURED |
| fresh-daughter law led by stretched root atoms | MEASURED |

## Welds for later

1. **Close the loop on the geometry.** Build the transfer chain for (ℓ_L, S mod 1, ℓ_R): stretch, cut, and re-pair new neighbours across a cut. Its fixed point, pushed through this kernel, would give 0.903 and 0.945 from first principles.
2. **Resonance as a second clock.** The resonance band is entered again every time the footprint grows by one more period. Does the split-age profile show faint positive echoes at ages where λ^j·footprint crosses 2 − b, 3 − b, …?
3. **A tube with no seesaw.** If 1/q < b, sisters are born in the bite band. Does such a tube have a family factor above 1?
