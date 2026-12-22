# Build 557: weight cone (attacking H1)

Here's the bottom line before the details. **H1 is not closed unconditionally.** What this build did instead:

- **Proved** an exact formula for the F_1 mass in terms of the top octal digit of each lifted corner.
- **Killed** both closure routes the prompt proposed, with exact witnesses.
- **Reduced** H1 to a statement of the same kind as H2: a character-energy ceiling, just one tilt down (at ρ² instead of ρ).

So both remaining scalars now have the same flavour: "this tilted law is spread out mod 4."

All numbers come from `weightcone557/raw/`. The verifier result is 20 PASS, 0 FAIL (`raw/verify.txt`). Tags used throughout:

- **PROVED**: a proof, checked exactly.
- **COMPUTER-ASSISTED**: a finite exact enumeration.
- **MEASURED**: exact values for d ≤ 36, with no promise beyond that.
- **CONDITIONAL**, **OPEN**: as usual.

---

## Stage A: the carry digit

### A1. Two children, one digit (PROVED)

Lift a depth-d corner w to the depth-(d+1) sum mod 8^d. The result is ŵ = w + q·8^(d−1), and the new piece is the top digit **q**.

The new switch at depth d+1 is g_(d−1) = −8^(d−1)·9^(−d). Since 9^d ≡ 1 mod 8, this equals 7·8^(d−1) mod 8^d, identically. So the two children of w are:

- w + q·8^(d−1), and
- w + (q−1 mod 8)·8^(d−1).

On B32P the cube is dilated by −3, so the second child is q+3 instead. I checked the switch identity for d = 1..60, and the children law on every mask for d = 2..13 on both machines.

### The F_1 law (PROVED, given the cube theorem from 555)

The proof is short:

1. A depth-d leaf T is in F_1 exactly when T survives one more step with the letter 0.
2. That happens exactly when w' = (T+5)/4 sits in the depth-(d+1) cube.
3. Because 3 ≤ T < 8^d, w' lies in [2, 2·8^(d−1)+1]. Also S2(T) = 2 + S2(w'−2).
4. Write w' = w + Q·8^(d−1). The low lift has Q = 0 and the high lift has Q = 1. The corner w = 0 is the edge case: its lifts are Q = 1 and Q = 2, and its children are {0, 7}, so neither lift is ever in F_1.

This gives the following table for which leaves land in F_1:

| top digit q | B32 | B32P |
|---|---|---|
| low leaf in F_1 | q ∈ {0, 1} | q ∈ {0, 5} |
| high leaf in F_1 | q ∈ {1, 2} | q ∈ {1, 6} |

And the mass formula:

  π_d^(x)(F_1) = Σ_(w≠0) ψ(q(w); x)·x^(S2(w−2)) / ( x^(3d−4) + Σ_(w≠0) x^(S2(w−2)) ),

  where ψ = [low]/(1+x) + [high]·x/(1+x).

This matches the prompt's ψ on B32 (1 at q = 1, 1/(1+x) at q = 0, x/(1+x) at q = 2, and 0 otherwise).

Checks:

- Leaf by leaf against a big-integer walked tree, d = 2..10, both machines.
- Against the stored exact F_1 masses for d = 2..28, all four tilts, both machines. That is 216 exact Fraction equalities. The cube enumeration (`qhist557.c`, 2^27 corners at d = 28) runs in a few seconds.

**The 1/4 is structural.** The average of ψ over the eight digits is exactly 1/4, for every x, on both machines. So π(F_1) − 1/4 is purely a bias in the weighted top-digit law.

At ρ = 4/7 on B32, that law flattens as d grows. Its mod-8 character energy is 0.25 at d = 12, 0.013 at d = 20 and 0.003 at d = 28. On B32P it is frozen at about 5.5–5.8, with about 0.9 of the weight sitting on q = 5.

### A3. Complement and flips (PROVED)

- **Complement.** w(ε) + w(ε̄) = 8^(d−1) − 1 with no carry, so q(ε) + q(ε̄) ≡ Q_sum. The data says **Q_sum = 0 at every d = 2..40**, and I checked it on every mask for d ≤ 13. So complement pairs q with −q. But it pairs a light corner with a heavy one (the weights add to 3d−3), so it is a symmetry of the digit, not of the measure. It can't do weight bookkeeping for us.
- **Top-switch flip.** Flipping ε_(d−2) moves the top two digits (p, q) to (p−1, q + a(d) + [p ≥ 1]), with **a(d) = (d−2) mod 8**. Whenever a = 7, a flip with p ≥ 1 leaves q fixed. That is how a q = 1 corner can pair with another q = 1 corner.

### A4. B32P: the prompt put the ghost in the wrong corner

The prompt has the B32P ghost at w = 0. **It isn't there.** T = 7 is the low lift of the corner **w = 3** (because T = 4w − 5). The top rider 7 + 4·8^(d−1) is the high lift of that same corner. And q(3) = 5 at every depth checked, so the ghost leaf is always in F_1.

That one corner carries **about 0.81–0.83 of the entire ρ²-weighted bracket mass** at d = 8, 16, 24, 28. Meanwhile B32's lightest bracket weight climbs: 7, 12, 17, 20 at those depths. That's the whole B32P story in a single corner: a corner of fixed weight, with ψ = 1/(1+x), sitting in the numerator forever.

---

## Stage B: two routes, both blocked

### B1. Coset averaging. Fails pointwise (COMPUTER-ASSISTED witness).

Fix the low switches and let the top r switches run free. Every point in that coset has the form b + 8^s·Y, with Y = H + P·Y0(ε) mod 8^(r+1). When b ≥ 2 the weight x^(S2(b−2)) cancels out, so the coset ratio depends only on (P, H).

The adversary sets H = 8^r. That parks the all-zero top mask at q = 1 with an empty low part, i.e. weight 1. Everything else in the coset is a heavier cube point.

Exact lower bounds on the formal maximum, as the minimum over phases: r = 1..6 give 0.966, 0.925, 0.894, 0.875, 0.906 and 0.902. (For r = 5 and 6, phases were sampled every 64th.) It's not just theoretical either. Cosets that really occur in the cube hit **0.86–1.00 at d = 18 and 24 for every r ≤ 6**. The exact witness is B32, d = 24, r = 6, low mask 128816, with ratio 0.934711, far above 0.5686.

The global average still lands at 0.23–0.26, because those bad cosets are rare *by weight*. So what B1 really needs is the distribution of H over cosets, weighted at tilt x. That is equidistribution of the ancestor law mod 8^(r+1), which is character energy again.

### B2. The weight-charged ghost-tax cone. Stalls, and here's why.

Charging popcount doesn't help, because the charge is already in the transfer (each child carries weight x^pop(t)). The real problem is that **the ghost drains for free**:

- At −9 the letter is c = 0.
- The t = 0 child is −9 again, with weight x^0.
- The roughly 3 bits per octal digit of tax are paid on the way **into** a ghost neighbourhood, never while you sit in it.

The stall sets are exact and include −9:

- 14 bits, cap 4: 8 of the 64 residues in F_4.
- 17 bits, cap 5: 16 of the 128 residues in F_5.

On those sets, U/L = (1+x)/(1+x) = 1. The ray "all mass on the ghost cell" is the dual witness. No finite-resolution cone over shells and weights can contract. What *would* contract is a bound on **how much** mass sits on the ghost cell, and that is an equidistribution statement.

### The reduction that does work (PROVED)

F_1 is a single residue class mod 4. So by the pairing inequality,

  |π(F_1) − 1/4| ≤ sqrt( (3/16)·C_2(π) ).

Therefore:

  **(H1') C_2(π_d^(ρ²)) ≤ (16/3)(τ − 1/4)²  ⟹  (H1) π_d^(ρ²)(F_1) ≤ τ.**

For τ = 3/10 that needs C_2 ≤ 1/75. Taking τ right up to τ_1*(0) = 0.5686 needs C_2 ≤ 0.541.

On the data (MEASURED, exact):

- **B32:** C_2 of the ρ²-law is ≤ 1/75 at every d = 16..36. It is 0.00013 at d = 36, where the effective size of the ρ²-law is 16,583.
- **B32P:** C_2 is 1.0–1.3 with effective size frozen near 2.3. It fails even the 0.541 ceiling. **Rejected**, as it should be.
- **TWIN98:** C_2 is 1.17–1.45. **Rejected.**
- **B52:** passes by d = 12.
- **Halo-stripped B32P:** heading down (0.056 at d = 12).

So H1 is "H2, one tilt down." That's the weld.

### The tilt ladder breaks at rung 2 (PROVED obstruction)

Could we prove the ρ²-law keeps spreading by running the same k = 1 shell cap at tilt y = ρ²? No. Here ā(y) = 274625/470596 = 0.5836, so ā² = 0.3406, which sits below the per-step load. Even with C = 0, the rung needs π^(ρ⁴)(F_1) < 0.2251, and that is less than 1/4. The measured values at d = 12, 20, 28 and 36 are 0.10, 0.30, 0.24 and 0.43. The ladder has to switch to k ≥ 2 or to a different mechanism at the second rung.

---

## Controls

- **C1 (4/2) and 5x+1:** via `harness294 --selftest`, which passed.
- **C2 (TWIN98):** rejected by (H1').
- **C3 (−5, −9, and 7 on B32P):** free-drain fixed points through the letter 0. −9 is in every stall set.
- **C4, B32P full:** rejected.
- **C4, B32P halo-stripped:** the walked tree reproduces the stored masses.
- **C4, ghost-stripped trap:** it has 2^d − 1 leaves, which can't be a union of corner pairs, so the carry-digit law correctly refuses to apply.
- **C4, B52:** shown above.

## Prompt claims found false

- **"B32P w = 0 ↔ T = 7."** In fact T = 7 is the low lift of w = 3.

(The prompt also asked for Q_sum. That is a value, not a claim: it is the constant 0.)

## Files

- `scripts/qhist557.c`: the cube enumeration, q-by-weight histograms and coset maxima. Compiled in /tmp.
- `scripts/p557.py`: Stages A and B.
- `scripts/verify557.py`.
- `raw/`: A and B (`.txt` / `.json`), `B32_q.txt` / `B32P_q.txt` (exact counts of q by weight, d = 2..28), `*_coset.txt`, and `verify.txt`.
