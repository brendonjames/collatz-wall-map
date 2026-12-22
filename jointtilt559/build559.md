# Build 559: joint tilt (Lock 5b, the rung-2 attack)

**Short version: the rung-2 tilt y = ρ² does not certify by any shell cap, at any k from 1 to 6, and the reason is now nailed down exactly.** Even the smallest shell maximum sits above the best possible numerator once k ≥ 2, so no shell vector can rescue the cap. That part is PROVED.

The twist is that the growth itself is real. On B32, N2 = Z(ρ²)²/Z(ρ⁴) grows over every 4-, 5- and 6-step window from d = 16 to 36 (MEASURED, exact Fractions). So the machine does the thing; the shell cap is just too blunt a tool to see it at rung 2.

Stage B found something sharper. The cross-sibling pairing at the root drops the root term from the old 3/2-type cap (about 1.48) to 10⁻³ at d = 13 and to 10⁻⁷..10⁻⁸ by d = 26..32 on B32. It is an exact identity plus an exact bound (PROVED), checked at every d = 2..32 on both machines. The catch is that it moves the problem into the two half-trees. Their own character energies are again (H2')-type quantities, and the arbitrary-root audit says the entry depth of those subtrees is not yet under control (OPEN).

No 6/7 strict claim. Every link that would need one is either OPEN or MEASURED.

All numbers come from `jointtilt559/raw/`. The verifier gives **23 PASS, 0 FAIL** (`raw/verify.txt`).

---

## The setup in one paragraph

Weight every leaf of the depth-d relay tree by ρ^S, where S is its total popcount. At tilt y the tree has a partition sum Z_d(y). The "effective number of leaves" at rung 2 is N2(d) = Z_d(ρ²)²/Z_d(ρ⁴): the square of the ρ²-mass over the ρ⁴-mass. If N2 keeps growing, the tilted mass is spread out, and that is what Lock 5b needs at the rung above Build 557/558. The shell cap is the tool from 557: split the k-step future of a node by how long its residue free-runs (its "shell" r = 0..k), bound each shell by its worst-case k-step mass M^max_(k,r), and average with the true shell weights.

## Stage A

### A1. Rung-2 trajectories (MEASURED, exact Fractions)

Built from the Build 554 histograms (B32 and B32P full, d = 1..36) and from the new walker `walk559` (root-filtered trees to d = 32). The walker matches a from-scratch Python walker at every depth 1..11. Its root-3 and root-7 halves add up to the 554 full tree at every depth 1..32 on both machines.

| variant | ρ | N2 at d = 16 / 24 / top | k-step ratio range over d ≥ 16, k = 1 | k = 4 | k = 6 |
|---|---|---|---|---|---|
| B32 | 4/7 | 208 / 838 / 16,583 | 0.744..2.300 (16 of 20 > 1) | 1.054..4.500 (17/17) | 1.646..6.223 (15/15) |
| B32 | 29/50 | 240 / 1,063 / 23,250 | 0.774..2.212 (16/20) | 1.171..4.407 (17/17) | 1.825..6.316 (15/15) |
| B32 root 3 | 4/7 | 148 / 268 / 927 | 0.578..1.608 (10/16) | 0.859..4.024 (12/13) | 1.519..5.714 (11/11) |
| B32P full | 4/7 | 2.4 / 2.4 / 2.3 | 0.873..1.104 (10/20) | 0.866..1.170 (10/17) | 0.850..1.187 (9/15) |
| B32P halo-stripped | 4/7 | 67 / 179 / 1,467 | 0.598..2.541 (11/16) | 1.178..6.965 (13/13) | 0.943..6.924 (10/11) |

Ω2 = N2·C_2 − 3 stays in [−2.8, 6.5] on B32 for d ≥ 13.

Read it like this:

- One step at a time, rung 2 wobbles. Four or more steps at a time, B32 climbs at every depth we have.
- B32P full is flat at about 2.4. The ghost at 7 soaks up the tilted mass and never lets go. That is the lethal control doing its job.
- B32P with the ghost's branch cut off (halo-stripped, the root-3 tree) grows. That is exactly why a certificate has to be closed under the whole tree and not under convenient pieces of it.

### A2. Exact k-step profiles (COMPUTER-ASSISTED, exact integer polynomials)

`shellk559` walks every residue mod 2^(3k−1) at every phase for k = 1..5 (k = 6 on 16 sampled phases, so those maxima are only lower bounds). It writes the distinct shell profiles plus the uniform first and second moments as integer polynomials.

The uniform mean of M_k(u; y) is exactly ((1+y)³/4)^k at every phase, on both machines and at both tilts. The verifier re-derives that from scratch for k = 1, 2.

### Test A1. The shell cap at tilt ρ² (PROVED failure)

The cap certifies growth of N2 over k steps only if

  ā(y)^(2k) > Σ_r π^(x)(shell r) · M^max_(k,r)(x),  y = ρ², x = ρ⁴,

and that is the best case, with the character-energy term set to zero.

At ρ = 4/7 on B32:

| k | best numerator ā(y)^(2k) | smallest shell max | cap / ratio at d = 24 | cap / ratio at d = 36 |
|---|---|---|---|---|
| 1 | 0.3406 | 0.1180 | 0.222 / **1.533** | 0.542 / 0.628 |
| 2 | 0.1160 | **0.1306** | 0.166 / 0.698 | 0.217 / 0.535 |
| 3 | 0.0395 | **0.1445** | 0.162 / 0.244 | 0.210 / 0.188 |
| 4 | 0.0135 | **0.1584** | 0.173 / 0.078 | 0.216 / 0.062 |
| 5 | 0.0046 | **0.1617** | 0.177 / 0.026 | 0.223 / 0.021 |

ρ = 11/19 and 29/50 look the same.

- **k = 1** has a ratio above 1 at d = 24 but falls to 0.63 at d = 36. It does not hold uniformly.
- **k ≥ 2:** the smallest shell maximum already beats the numerator. The cap is a convex combination of shell maxima, so it is at least the smallest one, and that is above ā(y)^(2k). No shell vector at all can make it work (PROVED).
- The verifier proves this independently with explicit witnesses. For k = 2, 3, 4 and ρ ∈ {4/7, 29/50}, every shell r = 0..k contains a residue u with M_k(u; ρ⁴) > ā(ρ²)^(2k).
- **k = 6** (16 phases) only makes the gap worse.

The mechanism is simple once you see it. The numerator shrinks like (0.34)^k. But each shell's worst case is held up by a few residues that keep almost all their mass in the cheap letter, and those stay near 0.12 to 0.16 no matter how big k gets. Longer windows make it worse, not better.

### Test A2. The two-sided pairing cell (PROVED radius, MEASURED distance)

Bound both sides with the pairing inequality at resolution 2^(3k−1):

- E_(π^y) M_k(y) ≥ ā_k(y) − sqrt(C·V_k(y))
- E_(π^x) M_k(x) ≤ ā_k(x) + sqrt(C·V_k(x))

Growth is certified when (ā_k(y) − sqrt(C V_y))² > ā_k(x) + sqrt(C V_x). δ* is the largest common C that works. It is computed in exact rationals with outer square-root bounds and checked in squared form.

| | k = 1 | k = 2 | k = 3 | k = 4 | k = 5 |
|---|---|---|---|---|---|
| B32, ρ = 4/7 | 3.3e−6 | 4.9e−6 | 4.9e−6 | 4.3e−6 | 3.3e−6 |
| B32, ρ = 29/50 | 1.3e−4 | 2.0e−4 | 2.1e−4 | 1.9e−4 | 1.5e−4 |

The measured character energies at those resolutions are inside the cell at **0 of 21** depths (k = 1, 2, d = 16..36) and **0 of 2** depths (k = 3..5, d = 24 and 36).

The reason is the annealed rung-2 gain ā(y)^(2k)/ā(y²)^k. It is real, but tiny: 1.0052^k at 4/7 and 1.0325^k at 29/50. A 0.5% to 3% margin per step only buys a cell of radius 10⁻⁶ to 10⁻⁴. The verifier recomputes the k = 1 radius from scratch and matches.

### Test A3. Fractional tilts y = ρ^s (exact thresholds, MEASURED masses)

This is the k = 1 test at intermediate tilts: is the F_1 mass at tilt y² under the C = 0 threshold τ1*(y)?

At ρ = 4/7:

| s | y | τ1*(y) | B32 π^(y²)(F_1) over d = 16..36 | under τ1* | measured 1-step N^(y) ratio |
|---|---|---|---|---|---|
| 1 | 4/7 | 0.569 | 0.226..0.262 | 21/21 | 1.574..1.703 |
| 5/4 | 391/787 | 0.421 | 0.200..0.286 | 21/21 | 1.350..1.662 |
| 4/3 | 248/523 | 0.386 | 0.191..0.296 | 21/21 | 1.273..1.652 |
| 3/2 | 419/970 | 0.329 | 0.175..0.321 | 21/21 | 1.119..1.688 |
| 2 | 16/49 | 0.225 | 0.091..0.429 | 15/21 | 0.744..2.300 |

11/19 and 29/50 follow the same pattern.

So the k = 1 cap still has room at s = 5/4, 4/3 and 3/2, and it breaks between s = 3/2 and s = 2. Passing the C = 0 condition is necessary, not sufficient: a real certificate still has to pay the character-energy term.

The intermediate rung does not close the chain either. From ρ^(4/3), one more squaring lands at ρ^(8/3), which is past ρ² in the wrong direction. Fractional tilts show where the cap dies. They do not route around it.

## Stage B

### B1. Cross-sibling pairing at the root (PROVED identity and bound)

Take a node with two child subtrees. Give each a mod-4 mass vector s0, s1 (totals Z0, Z1) and the transform ŝ_i(h) = Σ_r s_i(r)·i^(hr). Then:

- 4 Σ_r s0(r)s1(r) = Σ_(h=0..3) ŝ0(h)·conj(ŝ1(h)).
- So the cross term D = 4Σ s0 s1 − Z0Z1 = Σ_(h=1..3) ŝ0(h)·conj(ŝ1(h)).
- The pairing inequality gives |D| ≤ Z0·Z1·sqrt(C_2(sub 0)·C_2(sub 1)).

At the root this gives an exact split:

  Z² C_2(π_d) = Z3² C_2(root 3) + Z7² C_2(root 7) + 2D.

The verifier checks the identity and D² ≤ (Z3² C_2(root 3))(Z7² C_2(root 7)) in exact integers at every d = 2..32 on both machines.

| | d = 13 | d = 20 | d = 26 | d = 32 |
|---|---|---|---|---|
| B32 root term 2D/Z² | +1.4e−3 | +1.2e−5 | +7.2e−7 | −2.9e−8 |
| B32 pairing bound | 3.3e−3 | 2.6e−5 | 1.1e−6 | 6.8e−8 |
| old cap 3·2·p3·p7 | 1.485 | 1.484 | 1.484 | 1.484 |
| B32P C_2(root 7), the ghost half | 0.066 | 0.037 | 0.013 | 0.080 |

On B32 that is six to eight orders of magnitude off the old cap. On B32P the ghost half stays concentrated (0.08 > C* = 0.0192 at d = 32), so the same move cannot close the control.

The catch is that the bound is only as small as the two halves are spread out. It doesn't remove the (H2')-type problem; it pushes it one level down into the half-trees.

### B1'. Convex multi-root bound (PROVED inequality, MEASURED slack)

Cut the tree after e0 levels: π_d = Σ_a w(a)·π(a) over the 2^e0 cut nodes. sqrt(C_2) is a norm of the non-constant transform coefficients, so the triangle inequality gives sqrt(C_2(π_d)) ≤ Σ_a w(a) sqrt(C_2(π(a))).

On B32 at d = 28, ρ = 4/7, sqrt(C_2(π_28)) = 1.464e−3:

| e0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| bound | 1.525e−3 | 1.575e−3 | 1.998e−3 | 2.848e−3 |
| slack | 1.0x | 1.1x | 1.4x | 1.9x |

It is true but loose, and it gets looser the deeper you cut. The subtrees cancel each other (their transforms point different ways), and the triangle inequality throws that cancellation away. e0 = 1 is the exact pairing bound above.

### B2. Arbitrary-root subtrees (MEASURED, OPEN)

`walk559` from roots z0 near the ghosts −9 and −5 (free run r(z0) = 2..12) and from random roots, at phases 9⁰ and 9¹², to depth 18. For each root I recorded the entry depth m*: the first m after which C_2(π^ρ) ≤ C* and C_2(π^(ρ²)) ≤ 1/75 both hold at every later depth up to 18.

- Most roots never meet both ceilings within 18 levels. The ρ²-ceiling 1/75 is the one that bites: values of 0.02 to 0.46 at depth 18 are common.
- Roots that hug a ghost spend roughly their first r levels draining for free, and their subtree law stays concentrated until well after that.
- There is no clean "entry at r + d0 with a fixed d0" law at this depth. Some r = 7 roots enter at 14, some r = 3 roots never do.

A closed multi-root induction needs the family {subtrees of roots with r(z0) ≤ R}, with an entry delay that grows with R in a controlled way. The depth-18 data does not show that yet (OPEN).

## Controls

- **C1 (4/2) and 5x+1:** the harness selftest passes.
- **C2 (TWIN98):** C_2 of its ρ²-law is 1.17 at d = 12 (B32: 0.076). Its rung-2 energy never comes down, so it is rejected.
- **C3 (ghosts −5, −9, and 7 on B32P):** all are fixed points.
- **C4, B32P full:** its ρ²-energy is 1.22 at d = 12, N2 is flat at 2.4, and the root-7 half stays above C*. Rejected.
- **C4, B32P ghost-stripped / halo-stripped:**
  - The stripped tree is not closed at the root: one child, so no pairing term.
  - Stage A shows it growing, which is exactly why no certificate built from pieces is accepted.
  - Nothing in this build certifies it.
- **C4, B52:** the same witness argument kills its tilted shell cap. No certificate is issued.

The identities (root split, pairing bound, uniform mean) hold on every machine, as identities must. Nothing in this build issues a growth certificate, so nothing can certify a control falsely.

## What this buys toward 6/7

Nothing is closed. The 557/558 theorem still needs (H1') at tilt ρ², and this build shows that the k-step shell-cap route to (H1') is dead at every k. The pairing reduction moves the root problem into subtrees whose entry depth is OPEN.

**The honest status of Lock 5b: CONDITIONAL on (H1') and (H2'), both MEASURED on d = 16..36 and neither PROVED.**

## Next weld

The growth is there over 4+ steps and the cap can't see it, because the cap prices every shell at its worst residue. The tool that might see it keeps the joint law of (shell, residue mod 2^(3k−1)) instead of collapsing each shell to its maximum. That is a finite transfer matrix on k-step profiles, weighted at x = ρ⁴.

Its top eigenvalue against ā(y)^2 is the real rung-2 question. With the exact profiles from `shellk559` already on disk, it is a direct computation.

## Files

- `scripts/walk559.c`: 128-bit root-filtered tree walker with an arbitrary root and phase.
- `scripts/shellk559.c`: exact k-step shell profiles and uniform moment polynomials.
- `scripts/p559a.py`: Stage A. Output: `raw/A.txt`, `raw/A.json`.
- `scripts/p559b.py`: Stage B. Output: `raw/B.txt`, `raw/B.json`.
- `scripts/verify559.py`: verifier. Output: `raw/verify.txt`.
- `raw/walk/`: walker outputs (root-3 and root-7 trees for both machines to d = 32, plus the cut tree), gzipped.
- `raw/prof/`: shell profiles, gzipped.
- `raw/sub/`: arbitrary-root subtrees and their root list.
- `raw/exitgate.txt`: exit gate.

All C binaries were compiled and run in /tmp and deleted afterwards.
