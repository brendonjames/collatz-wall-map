# Build 545: Rung 3a, Piece 2 is closed on the whole line. The last lattice sliver caps at 0.9097, and the global rate drops to 0.8927645 for every primitive h

**Folder:** `rung3aclose545/` · **Read-only deps:** `wholeline529/` (its envelope script, rerun into this folder's `raw/`), `alldoverlap488/`, `overlap458/` (the chain and its caps), `fibercancel339/` (chain inputs), `thetaridge403/` (lib403, imported by the chain), `allones426/` (context), `reposync411/`, `harness294/` · **Verify:** `python3 -I -B rung3aclose545/scripts/verify545.py` → `raw/verify.txt`

## The short version

- **The unrolling identity is PROVED, and it's one induction.** If y is in the window [−1, 0] and you add s·3^r to it, the first r steps of the ridge recursion can't tell the difference. The weights only read the position mod 3, and s·3^(r−t) is a multiple of 3 at every step t < r. So
  > R_d(y + s·3^r) = Σ over the 2^r window paths σ of W_σ(y) · R_(d−r)(y_σ + s),

  with the **same** path weights W_σ(y) as the window itself, and every endpoint y_σ back in the window. The shift just rides down the tree untouched until it surfaces as a plain integer s at the bottom. Checked on 5,000 random (d, r, s, w) tuples with exact rational arguments: worst relative error 3.5·10⁻¹⁶.
- **The lattice sliver is closed for every d ≥ 10 (COMPUTER-ASSISTED, rigorous cells):**
  > **F_(d+1)(θ; u) ≤ 0.909686·λ₊^(d+1)** for every θ ∈ [−1, 0] + 3⁹ℤ outside window + 3^dℤ, both slides u = 1, 2.
- **Put the four pieces together and Piece 2 is done.** For every d ≥ 10 and every θ in the period, T_(d+1)[exact d] ≤ 0.970415·λ₊^(d+1). The window (488) is still the worst piece, and every other piece now sits under it.
- **The chain fires.** With every depth group capped below λ₊, the deep tail stops running at 339's rate:
  > **V_m ≤ 1.2852·λ₊^m for every m, so M_s(h) ≤ 2.5705·(λ₊/4)^⌊s/2⌋: 0.8927645 per trit, for 100% of primitive h.** No ℓ(β) cutoff anywhere. (PROVED, computer-assisted rigorous cells; same chain inputs as 458.)

That replaces 339's 0.897791 as the global Rung 3a rate.

## Why 529's "obvious fix" failed, and what changes here

529 already tried to unroll and stopped. Its plan was to compare the surfaced copy with the window one point at a time: find a c with G(z + s) ≤ c·g(z) for every z in the window, then use L g ≤ λ₊g on the path sum. It needs c × 1.117 < 1, so c < 0.895. But the edge kills that. At z = −1 and s = 1 the surfaced point is 0, which is the window's own edge, so G(z + s) = g(0) and c is about 1. That's an honest wall for a **pointwise** comparison.

Here's the move. Don't compare pointwise. Push the comparison through the operator first.

Write Ĝ(z) for the worst surfaced value: the max over every s ≢ 0 mod 3 of G((z + s) mod 3⁹). It's a function on the window. The identity says the lattice copy is bounded by L^r Ĝ, and L is a positive operator. So the question is how fast L^r Ĝ falls under λ₊^r·g, and that's a question about the **whole** function, not its worst point.

- At r = 0 the ratio Ĝ/g is 1.0013 at the edges, so the naive comparison fails, exactly as 529 found.
- **One step later it's 0.8466.** The edge point z = 0 has children 0 (weight 2) and −⅔ (weight 1). The surfaced copy at −⅔ is far off-window, where Ĝ is around 0.5, while g(−⅔) is near the top of the window. So one step dilutes the edge with a much smaller neighbour. That's the "after one window step the other branch drops deep off-window" picture, and it's right.
- After that it keeps sliding down to a limit near 0.8142, which is basically the ν-weighted average of Ĝ/g, not its worst point.

| r | 0 | 1 | 2 | 3 | 5 | 9 | 12 |
|---|---|---|---|---|---|---|---|
| c_r = max L^rĜ / (λ₊^r g) | 1.00133 | 0.84662 | 0.82247 | 0.81582 | 0.81483 | **0.81423** | 0.81422 |

The sequence can only go down. If L^(r₀)Ĝ ≤ c·λ₊^(r₀)·g, then one more application of L keeps the shape and adds one factor of λ₊. That's the same push lemma 488 used, run on a different function.

So a lattice point needs at least r ≥ 9 unrolled steps (its residue mod 3⁹ is in the window), and c_9 = 0.814230. Times the envelope's window constant 1.116950 gives **0.909455**.

## The bookkeeping that makes it all-d

Take θ = w + s·3^r with w in the window, 3 ∤ s and 9 ≤ r ≤ d − 1. Here's how each case falls out.

1. **Both copies of the defect unroll the same way.** The a-copy is R_d(w/3 + s·3^(r−1)). The b-copy is R_d((w − 2)/3 + (s − u·3^(d−r))·3^(r−1)), and since d − r ≥ 1 the new multiplier is still ≡ s mod 3, so it's not divisible by 3. That covers the queue's worry about r = d − 1, where the slide is at the same scale as the lattice shift. The slide just changes s by a multiple of 3, and it never makes s divisible by 3. **No special case is needed.**
2. **So F_(d+1)(θ; u) ≤ (L^r H_m)(w), with m = d + 1 − r ≥ 2,** where H_m(z) is the sup of R_m(z + s) over every s ≢ 0 mod 3.
3. **m ≥ 9:** 529's envelope gives H_m ≤ β·λ₊^(m−9)·Ĝ. Cap: 1.116950 × c_9 = **0.909455**.
4. **m = 2..8:** the envelope doesn't apply below its seed depth, so H_m is computed straight from interval path products over every s mod 3^m. Then it's pushed 9 steps the same way. The caps are 0.909686 (m = 2), 0.900864, 0.898732, 0.898210, 0.898078, 0.898042, and 0.898028 (m = 8).
5. **κ_lat = max = 0.909686,** set by m = 2. That's the case where the lattice shift is two trits below the period: r = d − 1.

r = d is 488's translates, and r ≥ d + 1 is the window itself. Residues off the window mod 3⁹ are 529's cap. So every θ is in exactly one of the four pieces.

## The chain (`raw/E2_chain.txt`, `scripts/chain545.py`)

`chain545.py` is 458's chain, copied unchanged with its output paths redirected here. It reproduces 458's ℓ(β) ≤ 18 theorem line for line (0.892206) and its old global section. One block is added at the end:

- **Every depth group d ≥ 19 now has a cap** κ·λ₊^(d+1) with κ = 0.970415. So it chains at τ_d = κ^(1/(d+1))·λ₊ < λ₊, using its fiber length d + 1.
- **Its constant C_d** is computed exactly the way 458's `gconst` does it, for d = 19..400. Past 400 it's bounded analytically: C_d ≤ 4A/(κ²λ₊)·q^d, with q = 2·3.2241/λ₊² = 0.6344. The geometric cohort sum converges. The verifier checks that the analytic bound sits above every computed C_d.
- **The not-yet-split ridge base** at level m has mass ≤ 2^m, which is 458's own tail input.
- **Total:** V_m ≤ (Σ_(d≤18) C_d + Σ_(d≥19) C_d + 1)·λ₊^m = **1.2852·λ₊^m**.

The 458 groups contribute 0.2845, and all the deep groups together only 7·10⁻⁴. Asymptotically the bound is just λ₊^m times a constant. The 339 bound B_m is tighter for m < 296, and the new one wins from there on.

## Lethal controls

| control | result |
|---|---|
| Let s ≡ 0 mod 3 back in. That includes s = 0, the window itself, which is the ridge with no defect. | cap **1.117188**, NOT closed. The machinery refuses to cap the ridge, as it must. (`raw/CTRL_all_s.txt`) |
| Naive unrolling with a shift that isn't a multiple of 3 at step 1 | identity fails on 500/500 tuples |
| Pointwise truth at 600 random lattice points, d = 10..12 (exact recursion) | max F/λ₊^(d+1) = 0.736, under the 0.9097 cap |
| Envelope rebuilt from 529's script | β, λ₊ and the 0.922337 cap reproduce 529's archived certificate exactly |

The measured truth (0.736) sits well under the certificate (0.910). The slack is the envelope's ~12% overshoot on the off-window part, which 529 already noted. It doesn't matter here: anything under 1 closes the chain.

## Claims

| claim | tag |
|---|---|
| Unrolling identity R_d(w + s·3^r) = Σ_σ W_σ(w)·R_(d−r)(w_σ + s) | PROVED; 5,000 exact-argument checks |
| c_r(Ĝ) is non-increasing in r (push lemma) | PROVED; the computed sequence agrees |
| Lattice sliver: F_(d+1) ≤ 0.909686·λ₊^(d+1) for all d ≥ 10, u = 1, 2 | COMPUTER-ASSISTED (rigorous cells, outward rounding) |
| T_(d+1)[exact d] ≤ 0.970415·λ₊^(d+1) for every d ≥ 10 (with 488, 529) | PROVED (computer-assisted) |
| Global: V_m ≤ 1.2852·λ₊^m, M_s(h) ≤ 2.5705·(λ₊/4)^⌊s/2⌋, rate 0.8927645 per trit for 100% of primitive h | PROVED (computer-assisted; chain inputs from 339/458) |
| The edge failure of the pointwise comparison (Ĝ/g = 1.0013 at r = 0) | COMPUTER-ASSISTED; it's why 529 stopped |
| Measured lattice truth ≈ 0.74 of λ₊^(d+1) | MEASURED (d = 10..12) |

**What this does not touch.** The rate is still λ₊, the ridge's own eigenvalue, so this is the ceiling, not a step below it. It's a uniform bound on how unit sums decay. It says nothing about any single orbit. The wall stays where it was.

## Files

- `scripts/lattice545.py`: E1, the lattice certificate (and the `all_s` control).
- `scripts/p0_545.py`: P0, the identity checks, the control, and the pointwise lattice values.
- `scripts/chain545.py`: E2, 458's chain plus the all-d block.
- `scripts/verify545.py`
- `raw/env_k9_d9.{txt,json}` and `_Goff.npy`: 529's envelope, rebuilt by its own script.
- `raw/E1_lattice_k9.{txt,json}`, `raw/CTRL_all_s.{txt,json}`, `raw/P0_unroll.txt`, `raw/E2_chain.{txt,json}`, `raw/E2_chain_458part.json`, `raw/verify.txt`, `raw/harness.txt`, `raw/namescan.txt`.
