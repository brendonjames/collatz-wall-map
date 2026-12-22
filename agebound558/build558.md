# Build 558: age bound (attacking H2)

**Short version: H2 is not closed unconditionally.**

What did land:

- The weak form of H2 really is weak. The allowance grows exponentially (PROVED).
- The mod-4 sibling law and the age-1 term are now in closed form (PROVED).
- The calendar zero now runs through age 4 (COMPUTER-ASSISTED).
- The divided age split is exact (PROVED).

Both closure mechanisms are blocked, and each has an exact witness.

**Cross-build result.** There is a **PROVED** two-scalar theorem in which both scalars are character-energy ceilings. It holds on all the data from d = 16 to 36, and it rejects every lethal control.

Every number comes from `agebound558/raw/`. The verifier gives 21 PASS, 0 FAIL (`raw/verify.txt`).

---

## Stage A

### A1. The curve C*(τ, κ) (PROVED; exact rationals, rounded in the safe direction)

The setup:

- ā = (1+ρ)³/4.
- V is the uniform variance of M_1(ρ) over the four letters.
- M0 = x(1+x) and M1 = 1+x, with x = ρ².

The claim: if π(F_1) ≤ τ and C_2 ≤ C*(τ, κ) = (ā − sqrt(κ(M0 + (M1−M0)τ)))²/V, then N_eff grows by a factor of at least κ, and Z grows by at least γ = sqrt(κ(M0 + …)).

At ρ = 4/7:

| τ | c1(τ) = (16/3)(τ−1/4)² | C* at κ = 21/20 | C* at κ = 11/10 | C* at κ = 6/5 |
|---|---|---|---|---|
| 1/4 | 0 | 0.1347 | 0.0997 | 0.0469 |
| 3/10 | 0.0133 | 0.0865 | 0.0582 | 0.01923 (γ ≥ 0.917) |
| 7/20 | 0.0533 | 0.0500 | 0.0285 | 0.0040 |
| 2/5 | 0.1200 | 0.0240 | 0.0098 | infeasible |
| 1/2 | 0.3333 | 0.00055 | infeasible | infeasible |

The values at ρ = 11/19 are in `raw/A.txt`. The (3/10, 6/5) entry equals Build 556's C* exactly.

Read the table as a seesaw. Loosening H1 (larger τ, larger c1) tightens H2 (smaller C*). Somewhere around τ = 0.35, κ = 1.1, the two ceilings are the same size.

**Per-step floor (PROVED).** The smallest one-step factor is min M_1 = ρ²(1+ρ) = 176/343 = 0.5131. So Z never drops by more than that in a single step.

**The weak form of H2 (PROVED: this is all the induction uses).** C_2 ≤ C* is the same statement as Ω_2(d) ≤ C*·N_eff(d) − 3. Under the induction, N_eff(d) ≥ N_eff(d0)·κ^(d−d0). So it is enough to have

  **(H2') Ω_2(d) ≤ C*·N_eff(d0)·κ^(d−d0) − 3.**

Taking d0 = 13 on B32, the allowance and the measured Ω_2 at a few depths are:

| d | allowance | measured Ω_2 |
|---|---|---|
| 13 | 17 | 1.99 |
| 20 | 69 | −1.42 |
| 36 | 1321 | −2.81 |

So "Ω_2 = O(1)" was never the right target. It only has to lose the race against an exponential.

### A2. The mod-4 sibling law (PROVED)

The two children inputs differ by 4·9^e ≡ 4 mod 8, so one of them is 3 mod 8 and the other is 7 mod 8. On B32 the two images differ by:

- (9^(e+1)+1)/2 ≡ **1 mod 4** when the letter-c child is 3 mod 8;
- (9^(e+1)−1)/2 ≡ **0 mod 4** when it is 7 mod 8.

On B32P the differences are **3** and **2** respectively. Which case applies is fixed by z mod 8. I checked this with big integers for every z < 4096 with e ≤ 40, and again in the verifier for every z in [−1024, 1024) with e ≤ 30.

This matches the prompt's B32P set {3, 2}; the case split above is the checked one.

**Age-1 collision term in closed form (PROVED).** With c = (3−z) mod 4:

- **B32:** D_1^(2)(z) = ρ^(2pop(c)+1)·(4·[z+c ≡ 7 mod 8] − 1). That is 3 when the siblings collide and −1 when they don't.
- **B32P:** D_1^(2)(z) = −ρ^(2pop(c)+1) always, because B32P siblings never collide mod 4.

The uniform averages are ±ρ(1+ρ²)²/4. That is exactly the sign flip in Build 556's age-1 calendar, now explained.

**Two-component split (PROVED).** C_2 = (E(−1)^z)² + 2(E cos(πz/2))² + 2(E sin(πz/2))². I checked this exactly at every d = 1..36 on both machines.

**One-step kernel.** A node sends K_h = ρ^pop(c)·i^(h z0)·(1 + ρ·i^(hδ)) into character h. Here |K_h| depends only on z mod 8, and |K_h|/M_1 = 1 whenever δ = 0. So a single step gives no contraction at all.

---

## Stage B

### B1. The divided age split (PROVED identity)

  C_2(π_d) = 3/N_eff(d) + 2·Σ_j (1/N_eff(d−j))·(Z_(d−j)(ρ)/Z_d(ρ))²·E_(π^(ρ²)_(d−j))[D_j].

I checked this exactly on walked trees for d = 1..9 on both machines. I also checked the equivalent pair form, C_2 = 3/N_eff + (2/Z²)·Σ_pairs ρ^(S+S')·(4·[same class] − 1), for d = 1..8.

Measured on B32 at ρ = 4/7, here is N_eff × each piece. The first column (3) is the diagonal; it is 3 by definition.

| d | diagonal | age 1 | ages ≥ 2 |
|---|---|---|---|
| 8 | 3 | +1.44 | −4.19 |
| 16 | 3 | +0.76 | −3.15 |
| 24 | 3 | +0.92 | −1.11 |
| 36 | 3 | +0.85 | −3.66 |

The older ages *pull C_2 down*. On B32P the age-1 piece is pinned at −0.86 at every depth.

### B2. The calendar through age 4 (COMPUTER-ASSISTED; exact integer polynomials)

Sum over a full period: every residue mod 2^(3j+2) and every phase.

- Ages **j = 2, 3, 4** give the **identically zero** polynomial on both machines. Age 4 at m = 2 is new in this build; the verifier recomputes ages 1–3 independently in Python.
- Age 1 gives +32ρ(1+ρ²)² on B32 and the negative of that on B32P. This agrees with the closed form above.

### B3. Both closure mechanisms are blocked

**Mechanism 1 (k-step transfer, uniform over the start).** We have |π̂_(d+k)(h)| ≤ η_k(h), where η_k(h) is the largest |Σ_leaves ρ^S·i^(hz)| / Σ_leaves ρ^S over every start residue and phase. So C_2 ≤ η_k(2)² + 2·η_k(1)² (PROVED).

The trouble is that **η_k = 1 on B32 for every k ≤ 4**. Some starts send their whole subtree into one class. The exact witness is u = 138 mod 2^14 at phase 9^41: all 16 leaves of its 4-step subtree land in {0, 2} mod 4.

Going deeper with exact integers doesn't rescue it. The subtree hanging off the ghost −9 still has C_2 = 0.11 at 18 levels (phase 9^0). It is 0.19 at phase 9^7, and 0.014 at phase 9^36. Off −5 it sits at 0.09–0.17. Most of these are above C* = 0.019. **So no start-uniform version of H2 holds.** The real tree passes only because its root is not a ghost. Any proof has to weight starts by their ρ²-mass, which means it needs the ancestor law to spread out. That is H1'-type information.

**Mechanism 2 (divided split from d0 = 36).**

- *Regime 1, ancestors at depth ≥ d0.* Each term carries a factor 1/N_eff ≤ 1.1e−8. But the crude cap brings back (M_j/γ^j)², and along a ghost path M_j can be as large as (1+ρ)^j. That gives growth of 2.94^j, which eats the whole 9e7 within 17 levels.
- *Regime 2, ancestors at depth < d0.* This includes the **root**. Its term is capped only at 3/2, which is far above C*. The calendar zero sum averages over every residue and every phase, but the root is one cell at one phase, so **the calendar gives nothing exactly where cancellation is needed**.

---

## Cross-build check: the sharpest PROVED theorem

**THEOREM 557/558 (PROVED; B32, ρ = 4/7, τ = 3/10, κ = 6/5).** Suppose that for every d ≥ d0:

- **(H1')** C_2(π_d^(ρ²)) ≤ 1/75, and
- **(H2')** Ω_2(d) ≤ C*·N_eff(d0)·(6/5)^(d−d0) − 3, with C* = 12016698667/625000000000.

Then N_eff(d+1) ≥ (6/5)·N_eff(d) for every d ≥ d0.

**Proof.**

1. (H1') with the pairing inequality gives π^(ρ²)(F_1) ≤ 1/4 + sqrt(3/16 · 1/75) = 3/10.
2. Inductively, (H2') gives C_2 ≤ C*.
3. The k = 1 shell cap from Build 556 then gives the factor 6/5.

**On the data (MEASURED, exact), with d0 = 16:** both hypotheses hold at every d = 16..36. They imply π(F_1) ≤ 3/10 and C_2 ≤ C*, and N_eff grows by at least 6/5 at every one of those steps.

**Rejected controls:**

- **B32P full:** (H1') fails at every depth, and its growth falls below 6/5.
- **TWIN98:** C_2 of its ρ²-law is 1.45 at d = 10.
- **Ghost-stripped trap:** it is not a closed binary tree, so neither the age expansion nor the cube applies.

**What is still OPEN** is exactly these two energy ceilings, for all d:

- (H1') at tilt ρ². Its dual witness is the free-drain ghost cell (Build 557).
- (H2') at tilt ρ. Its dual witnesses are the start-uniform failures (η_k = 1, and the ghost subtree), plus the root cell that the calendar can't reach.

**No Lock 5b closure is claimed.**

## Controls

- **C1 (4/2) and 5x+1:** covered by the harness selftest, which passed.
- **C2 (TWIN98):** rejected.
- **C3:** the ghosts −5, −9 (and 7 on B32P) are free-drain fixed points.
- **C4:** B32P full rejected; ghost-stripped trap refused; halo-stripped B32P and B52 are handled in Build 557's checks.

## Next weld

Both scalars now say the same thing at two tilts: the ρ²-law and the ρ-law are spread out mod 4. The natural next build is a **joint induction on the pair of tilts (ρ, ρ²) with k ≥ 2**, where each tilt's growth feeds the other's energy bound. I'd start by measuring whether a k = 2 or k = 3 shell cap carries tilt ρ² (the k = 1 rung provably doesn't).

## Files

- `scripts/cal558.c`: calendar polynomials through age 4, and the η table. Compiled in /tmp.
- `scripts/p558.py`: Stages A and B.
- `scripts/verify558.py`.
- `raw/`: A and B (`.txt` / `.json`), `cal_B32.txt`, `cal_B32P.txt`, `verify.txt`.
