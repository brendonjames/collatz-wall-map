# Build 556: bootstrap strike

Short version first, because you'll want it. **Arrow 3 did not close unconditionally, so there is no 6/7 strict claim.** What we have instead is solid:

- An exact **PROVED conditional theorem** on B32 at rho = 4/7. Two scalar hypotheses (a ceiling on the mod-4 shell mass, and a ceiling on the mod-4 collision term) plus a base case give N_eff(d+1) >= (6/5) N_eff(d) for every depth from 13 on. Every constant in it is an exact rational, and both hypotheses hold on the data with room to spare.
- The obstruction pinned down exactly. On B32 it is a cluster of 8 residues hugging the ghost -9 that a weight-blind cone cannot tell apart from the ghost. On B32P it is the 7-halo, and stripping the halo turns B32P into a B32 look-alike on every gauge we have.

Every number below comes from `bootstrap556/raw/`. Tags: **PROVED** (a proof, checked exactly), **COMPUTER-ASSISTED** (a finite exact enumeration), **MEASURED** (exact values on d <= 36, nothing promised past that), **CONDITIONAL**, **OPEN**.

The verifier gives 30 PASS, 0 FAIL (`raw/verify.txt`).

---

## Stage P0: the cube really is the tree

### P0.1 Factorization (PROVED, checked three ways)

Take the W-cube F̃_d (2^(d-1) corners mod 8^(d-1)). Lift each corner back to input octal. The corner w = 0 gives the two all-ones tails, of weight 3d-2 and 3d-1. Every other corner w >= 2 gives exactly two lifts, T1 = 4(w-2)+3 and T1 + 2^(3d-1), of weights 2 + S2(w-2) and one more. So

  Z_d(x) = x^2 (1+x) ( x^(3d-4) + Σ_{w in cube, w != 0} x^(S2(w-2)) ).

We checked this three ways:

- from the cube alone against 553's counts, d = 2..14;
- against a tree walked letter by letter with big integers, d = 2..12 (this is the verifier, and it uses no stored data);
- the (1+x) factor against 553's counts all the way to d = 36 (Z_d(-1) = 0 every time).

Side laws that fell out, all PROVED and checked:

- **1 is never a corner.** W = 1 means y = -1, which steps to 0, which is not 3 mod 4.
- **Complement law.** Flipping every coin sends w to 8^(d-1) - 1 - w, so S2(w) + S2(w̄) = 3d - 3, and the cube is closed under it. The polynomial is palindromic up to the two lift shifts.
- **Borrow law.** S2(w-2) = S2(w) + v2(w - (w mod 2)) - 2, which is >= S2(w) - 1. Subtracting the 2 can only cost one bit and can pay back a whole run of trailing zeros.
- **Shell slice (COMPUTER-ASSISTED).** Z_d(x; F_r) is the sum of x^(2 + S2(w-2)) over corners of the (d+r)-cube with 2 <= w <= 2·8^(d-1) + 1. This matched 553 on all 50 (d, r) pairs with d + r <= 15. So the free-run shell is literally an interval cut of a bigger cube.

### P0.2 B32P is the B32 cube, dilated by -3 (PROVED)

B32P's W-chart is 8W' = 9W - 3ε, surviving iff W mod 8 is in {0, 3}. That makes its cube the B32 cube multiplied by -3 mod 8^(d-1). We checked this:

- d = 2..11 from the cubes;
- d <= 7 against a direct W-scan;
- d <= 10 against the walked B32P tree (the verifier).

Strict climb: at every surviving step with W >= 4, 8(W' - W) = W - 3ε >= 1. So nothing that starts above the ghost can ever come back down to 7.

### P0.3 The 7-halo, with the prompt's version corrected

The prompt claimed the family 7 + 4·8^m (and r-fold sums of those) all live in the depth-d tree. **They don't.** T = 7 + 4·8^m free-runs exactly m+1 steps. Here is why. While the 8-adic gap is at least 1, y = 7 + 4·9^s·8^(d-1-s) is 7 mod 8, and the 7-branch just pushes the 4 one octal place down. When the gap hits zero the value is 3 mod 8, which gives one more step and then it falls off. So only m = d-1 survives. The r-fold family at d = 12: r = 1 gives 1 survivor out of 11, and r = 2, 3 give 0.

What is true (PROVED for the rider, COMPUTER-ASSISTED for the counts):

- At **every** depth d = 3..36, B32P has exactly one leaf of weight 3 (the ghost T = 7) and exactly one of weight 4. That second one is the top-injected rider 7 + 4·8^(d-1). The verifier re-walked the tree for d = 3..13 and found these two and nothing else at weight <= 4.
- Over d = 8..36 the light-leaf counts stay bounded and show no growth with d (MEASURED): weight 5 has 1–2 leaves, weight 6 has 2–5, weight 7 has 2–7, weight 8 has 3–12, weight 9 has 8–18. That is the halo: a cloud of bounded size, injected at the top of the octal window, and it keeps Z_d(rho^2) >= rho^6 + rho^8 forever.
- B32 has no halo. Its lightest leaf climbs: weight 4 at d = 2, 14 at d = 16, 26 at d = 36. Its ghosts -5 and -9 have all-7 octal tails, so getting close to them costs about 3 bits per digit.

---

## Stage P1: shell caps

### The shell-cap theorem (PROVED, no spreading assumption)

E_π[M_k(x)] <= Σ_r π(shell r) · M^max_{k,r}(x), where the max is over every residue in the shell **and every phase 9^d**, so it holds at every depth. The numerator side comes from the pairing inequality on residue characters: E_π M_k(rho) >= ā - sqrt(C·V), with ā = ((1+rho)^3/4)^k at every phase. That ā claim was checked exactly for both machines, k = 1..4, and all four tilts.

Exact shell maxima at rho = 4/7 (evaluated at rho^2; shells r = 0..k):

| k | B32 | B32P |
|---|---|---|
| 1 | 0.43315, 1.32653 (= 1040/2401, 65/49) | same |
| 2 | 0.57459, 0.86631, 1.75968 | 0.47934, 0.86631, 1.46797 |
| 3 | 0.76221, 1.14918, 1.44090, 2.33427 | 0.53044, 0.95867, 1.02282, 1.62449 |
| 4 | 0.95637, 1.44190, 1.39807, 2.16185, 2.92887 | 0.58700, 1.06089, 1.13188, 1.19603, 1.79769 |

Note the dip at k = 4 on B32 (shell 2 is below shell 1). The shells are not monotone, so the feasible region is a genuine polytope, not a staircase.

The verifier re-derived these maxima from scratch for k = 1, 2 and checked the cap inequality exactly on walked trees, d <= 10, for B32, B32 root 3, B32P, B32P halo-stripped, and the controls B52 and TWIN98. It held everywhere. The tightest case is B52 at k = 1, where the slack is about 0: there every shell-0 node sits at its max.

### The k = 2 single scalar: τ_2* against the measured π(F_2)

This is the comparison the prompt asked for, and it does not go our way.

| tilt | τ_2*(C=0) on B32 | B32 measured π²(F_2), d = 16..36 | B32 depths certified | halo-stripped B32P certified |
|---|---|---|---|---|
| 4/7 | 0.0217 | 0.0488 – 0.0672 | 0/21 | 0/21 |
| 23/40 | 0.0340 | 0.0492 – 0.0671 | 0/21 | 0/21 |
| 11/19 | 0.0483 | 0.0496 – 0.0669 | 0/21 | 12/21 |
| 29/50 | 0.0522 | 0.0497 – 0.0668 | 0/21 | 13/21 |

So the single-scalar k = 2 cap is too blunt. It lumps shells 0 and 1 together at their max, and that throws away the +0.29 gap between them. Even at C = 0 the threshold sits below where B32 really lives (about 6%).

The prompt's pointwise claim is TRUE: at every phase, all 30 residues mod 32 outside F_2 have M_2 < ā_1^4. It just doesn't make the scalar bound tight enough.

### k = 1 rescues it (PROVED bound, MEASURED inputs)

For k = 1 the cap is exact per letter. Growth holds whenever π²(F_1) < τ_1*(C_2). τ_1*(0) = 0.5686 at 4/7 and 0.5869 at 11/19. C_2 can be as large as 0.176 when π²(F_1) = 1/4, or 0.121 when it is 3/10. Measured on B32: π²(F_1) is 0.226–0.262 and C_2 <= 3.5e-4. Huge margin. B32P has π²(F_1) = 0.59–0.71, past the threshold. That is the halo again: the ghost cell sits in F_∞.

Using every shell mass instead of one scalar, here is what is certified across d = 16..36 (all 21 depths):

- **B32:** k = 1 and k = 2 at 21/21 for all four tilts; the worst ratio bounds at 4/7 are 1.409 and 1.190. k = 3 and k = 4 certify 0.
- **B32 root 3:** the same 21/21 at k = 1, 2.
- **B32P full:** 0/21 at every k and tilt.
- **B32P halo-stripped:** 21/21 at k = 1, 2; 18–20/21 at k = 3; 11–13/21 at k = 4.

The verifier checked that each all-depth bound sits below the true smallest ratio of its variant.

---

## Stage P2: character energy and the age split

### Trajectories (MEASURED, exact Fractions, d = 1..36)

| variant | N_eff(36) at 4/7 | step ratio d = 16..36 | C_5(36) | C_14(36) |
|---|---|---|---|---|
| B32 | 9.03e7 | 1.574 – 1.703 | ≈ 0 | 1.79e-4 |
| B32 root 3 | 4.04e7 | 1.491 – 1.749 | ≈ 0 | 4.1e-4 |
| B32P | 98.1 | 1.012 – 1.088 | 0.258 | 166.7 |
| B32P halo-stripped | 4.01e7 | 1.522 – 1.724 | ≈ 0 | 4.0e-4 |
| B32P ghost-stripped (not closed) | 218 | 0.936 – 1.202 | 0.119 | 75.0 |

**The 7-halo is the B32P obstruction.** Remove the T ≡ 7 mod 8 branch and B32P grows exactly like B32 (4.01e7 vs 4.04e7 for B32's own root-3 half). Remove only the single ghost T = 7 and it stays stuck: N_eff = 218, and the ratio even dips below 1. The ghost-stripped tree is not closed under the step, so the growth identity doesn't apply to it. The verifier uses it as a trap: the certificate machinery "certifies" it at k = 1 while its true ratio hits 0.936. So certificates are only accepted on closed trees.

The verifier rebuilt 80 trajectory rows (4 closed variants, 2 tilts, d = 1..10) from walked trees and matched every stored Z, N_eff, C_m, Ω_m and shell mass exactly.

### Ω_2 and Ω_5 (MEASURED; bound OPEN)

C_m · N_eff = (2^m - 1) + Ω_m. This identity was checked exactly in every stored row.

- Ω_2 over d = 1..36: B32 -2.86..7.55; B32P -2.64..3.23; halo-stripped -2.78..2.75.
- Ω_5: B32 -16.3..15.2; B32P -6.5..19.8. It stays O(10) and never trends.

So C_m falls like 1/N_eff on B32. On B32P it can't, because N_eff is stuck near 100.

### The age split, with the calendar welded in

Ω_m(d) = (2/Z_d(rho^2)) Σ_j Σ_{a at depth d-j} rho^(2 S_a) D_j(a), where j is the age of the last common ancestor of a pair. This closes exactly at d <= 4 for all six (variant, tilt) cases. For B32P ghost-stripped we needed a root correction: the root's own ghost child carries weight x^3.

The calendar (COMPUTER-ASSISTED, exact polynomials): summed over a full phase period with uniform cells, ages j = 2 and 3 give **identically zero** polynomials on both machines. Age 1 gives +4096·x(1+x)^2 on B32 and exactly its negative on B32P. So the only drift in the collision term is age 1. Every older age averages to zero over the calendar.

At d = 36 on B32 the ages 1..4 contribute -0.862, -1.450, +0.548, -0.204, and ages >= 5 contribute -8.439. The uniform-ancestor approximations track each age term to within a few hundredths.

On B32P the age-1 term sits at -0.862 at every sampled depth. On B32 it alternates: -0.862 at d = 12, 20, 28, 36, but a spike of about +12 to +18 at d = 8, 16, 24, 32. That spike is the age-1 calendar drift showing through, with the opposite sign to B32P's.

**A bound on Ω_5 for all d is OPEN.** We have the zero calendar for j = 2, 3 and the measured envelope. What is missing is control of how far the real phase distribution sits from the uniform calendar at ages >= 5.

---

## Stage P3: closing Arrow 3

### Route 3: the coupled invariant shell cone. Fails, with an exact witness.

The state is the rho^2 mass in each shell. A k-step block moves shell s into F_r with at most U[s][r] and keeps at least L[s]. These were taken over every residue and every phase, so they hold at every depth. We iterate the smallest invariant box from τ = 1, using an exact linear-fractional max over the box's vertices.

For every (k, R) we tried, on both machines, the box stays at **τ = 1**. No contraction at all.

Why (COMPUTER-ASSISTED, re-derived by the verifier): at 14 bits there are exactly **8 residues in F_4 whose two children both stay in F_4**, at 108 of the 2048 phases. One of them is 16375 = **-9 mod 2^14**, the ghost itself. The other seven match its next steps at this resolution. A node hugging the ghost looks identical to the ghost, and the ghost never leaves the deep shell. So **any finite-resolution cone that ignores weight is stuck at τ = 1 on B32.**

On B32P no residue keeps both children in F_4, but the cone still stalls through the lower shells: the worst vertex is everything in shell 0.

### Route 1: change of tilt. Sound but too weak.

Z_d(rho^2; F_2) <= (rho^2/y)^Smin · Z_d(y; F_2) holds term by term (PROVED). At y = 47/100 the bound sits above the truth everywhere (verified), but the transfer factor grows: 2.25, 6.34 and 16.5 at d = 16, 26, 36. The bound passes 1 at d = 35. On B32P it stays flat (factor about 1.8) because Smin = 3 forever. That is the halo again.

### Route 2: drain plus cube slice plus R_max. Works as a description, not a proof.

The drain identity holds on both machines. On B32 the wedge kills every gap past R_max (exact to e = 51). The share of F_2 mass by gap j at d = 36 is 0.593, 0.237, 0.088, 0.052, … for j = 0, 1, 2, 3, so F_2 is fed only by the last handful of depths. B32P has a gap-35 term: that is the ghost, feeding F_2 from the bottom of the tree. The fresh-injection rate is measured, not bounded.

### Route 4: the dual obstruction

The exact obstruction ray is the shell vector supported on the ghost-hugging residues. For B32 that is the 8-residue witness set; for B32P it is the 7-halo cell, the T ≡ 7 mod 8 branch. On that ray, U-mass over L-mass equals 1, so linear-programming duality gives no multiplier below 1.

Is the 7-halo the obstruction? **Yes, for B32P.** It is the only difference between B32P and its halo-stripped version, and that one change moves N_eff(36) from 98 to 4.0e7 and π²(F_1) from 0.59–0.71 down to 0.21–0.30.

For B32 the obstruction is subtler. The same ghost-hugging geometry exists, but it costs about 3 bits of weight per octal digit. That is why the measured masses are small, and also why a weight-blind cone can't see that they are small. **The fix is a cone that charges popcount for hugging a ghost.** That charge is real on B32 and zero on B32P.

### THE CONDITIONAL THEOREM (PROVED; B32, rho = 4/7)

Suppose that for every d >= d0:

- **(H1)** π_d^(rho^2)(F_1) <= 3/10, and
- **(H2)** Ω_2(d) <= 10.

Suppose also that N_eff(d0) >= 13/C*, where C* = 12016698667/625000000000 ≈ 0.019227, so 13/C* ≈ 676.1.

**Then N_eff(d+1) >= (6/5)·N_eff(d) for every d >= d0.**

Proof by induction:

1. C_2 = (3 + Ω_2)/N_eff <= 13/N_eff(d0) <= C*.
2. The k = 1 shell-cap ratio bound (ā - sqrt(C·V))^2 / (M0 + (M1 - M0)·π) decreases in both C and π. At the corner (C*, 3/10) it is >= 6/5. This was checked exactly in squared form, with M0 = x(1+x), M1 = 1+x, x = rho^2, ā = 1331/1372 and V = 273339/1882384, all recomputed exactly.
3. So N_eff grows by at least 6/5. N_eff never falls, so C_2 stays below C*.

On the data (MEASURED, exact rationals):

- The base case first holds at **d0 = 13** (N_eff = 1039.6).
- Over d = 13..36: max π²(F_1) = 0.2623, a margin of +0.038 on H1. Max Ω_2 = 7.55, a margin of +2.45 on H2.
- C_2 <= C* at every one of those depths.
- The conclusion holds at every step there; the actual ratio is 1.57–1.70.

What remains OPEN is exactly the two scalars:

- **(H1) is Arrow 3.** It is blocked by the ghost witness above, and needs the weight-aware cone.
- **(H2) is the age bound on Ω_2.** The calendar zeros for j >= 2 are PROVED. Age 1 is the only drift, and the gap is the distance of the real phase distribution from the calendar.

---

## Controls

- **C1 (4/2) and 5x+1:** both are covered by `harness294 --selftest`, which passed.
- **C2 (TWIN98), walked tree:** N_eff grows only linearly (6.3, 9.6 and 13.0 at d = 6, 9, 12), with π²(F_1) about 0.70. It violates H1 and does not grow geometrically, so the theorem is not fooled. Shell caps hold.
- **C3 (ghosts -5, -9):** both are exact fixed points of B32; 7 is the fixed point of B32P. -9 is the residue at the heart of the Route 3 witness.
- **C4, B32P full:** violates H1, and its growth falls below 6/5. Consistent.
- **C4, B32P ghost-stripped (T ≠ 7):** not a closed tree. The certificate "passes" while the true ratio dips to 0.936. This is the trap that shows certificates must be restricted to closed trees.
- **C4, B32P halo-stripped (T ≢ 7 mod 8):** meets H1, H2 and the base case, and grows like B32.
- **C4, B52 (walked tree):** N_eff 30, 186 and 898 at d = 6, 9, 12, with π²(F_1) 0.16–0.26. **But Ω_2 = 31.9 at d = 6**, which breaks H2's ceiling of 10 early, before it settles (-1.3 at d = 12). So H2 is not automatic: it is a genuine hypothesis that a nearby machine violates.

---

## Prompt claims found false this round

- The C(d-1, r) halo count, and the claim that 7 + 4·8^m lies in the tree for m < d-1. Only the top rider survives.
- "Exactly one leaf at weights 3, 4, 5" holds at 3 and 4, but weight 5 has 1–2 leaves.

---

## Files

- `scripts/`:
  - `p0_556.py`: factorization, dilate law, halo.
  - `shells556.c`: the d-uniform k-step shell profiles.
  - `tree556.c`: the root-digit-filtered depth-36 tree.
  - `p12_556.py`: P1 and the trajectories.
  - `lca556.c` and `p2lca_556.py`: age split and calendar.
  - `p3_556.py`: cone, witness, routes, theorem.
  - `verify556.py`.
- `raw/`:
  - P0–P3 `.txt` and `.json`, and `traj.json` (exact rationals, 5 variants, 4 tilts, d = 1..36).
  - `profiles/*.gz`: shell profiles for k = 1..3 (every R run).
  - `lca_*.txt.gz`.
  - `scratch_sha256.txt`: hashes of the deleted k = 4 profiles and root-3 histograms.
  - `verify.txt`, `exitgate.txt`.

## Next weld

Build the weight-aware cone. Give each shell state a popcount debt, so that sitting in F_4 next to -9 is charged the ~3 bits per digit it really costs. If that cone contracts on B32 and still stalls on B32P (where the halo hugs for free), it proves H1 and leaves H2 as the last scalar.
