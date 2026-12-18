# Build 415: Key 3.3. The golden window is real and its edges are exactly where the queue put them. Turning the tilt up into it more than triples the certified ball-growth steps (4/27 → 14/27, unbroken from n = 14). But the "freezing" story behind it doesn't hold: the squared-tilt ball count at ρ = ½ was never frozen on the tree. And the price is paid on the other lock: the contraction margin shrinks, so ρ = ½ still certifies more contraction levels (21/27) than any golden tilt (15/27 at best)

Folder: `key3golden415/` (`scripts/`, `raw/`, this file). Machines, coin rule and notation are exactly those of `key3lca414` and `key3wave413`: B₃,₂ (`B32`), B₅,₂ (`B52`), and the positive-ghost control B32P. A depth-n node with image z has phase h = Pⁿ, coin c = (3 − z) mod 4, children t = c and c + 4 with tilt ρ^popcount(t), and next image step(z + t·h). Z_n(ρ) = Σ over depth-n nodes of ρ^S. N_eff^(ρ)(n) = Z_n(ρ)²/Z_n(ρ²). ν_n^(ρ) is the M-weighted law of the landing bucket b = bits 2–4 of z + c·h, with M = ρ^popcount(c).

**Read-only dependencies used:** `key3lca414/` (Build 414 numbers to reproduce: N_eff, the 4/27 count, δ\* = 0.075166), `key3wave413/` (the k = 1 rank-7 bound), `walshfive407/build407.md` (the 5/36 contraction bar at ρ = ½), `reposync411/scripts/namescan411.py`, `harness294/` (self-test). Nothing outside `key3golden415/` was written.

## Scripts

| Script | What it does |
|---|---|
| `tree415.c` + `run_tree415.sh` | Full tree to depth 28 on each machine (2²⁹ nodes, **9.5 s for all three** on 4 cores). It records exact joint counts CNT[d][S][z mod 4096], so every residue law at every rational tilt is an exact integer combination. It also records the subtree-split statistics for E2 at ρ ∈ {½, 4/7, 9/16, 11/19}. |
| `lib415.py` | Exact tilted laws for any rational ρ, the general landing tables, θ₃(ρ), and the k = 1 constants. |
| `p0e1_415.py` | P0 (symbolic algebra, thresholds, window edges) and E1 (the 12 machine × tilt runs, n = 1..28, all exact rationals). |
| `e2_split415.py` | E2: the collision recursion (exact identity check), the split statistics, and the node-uniform certificate. |
| `key3_round4.py --verify` | E3: **29/29** checks, including fresh recomputation from the count dump and the name scan. |

**Raw:** `P0.txt`, `E1.txt/.json` (full per-level tables), `E2.txt/.json`, `alpha_<MACH>.txt`, `verify.txt`, `harness.txt`, `namescan.txt`.

---

## The short version

Brendon, the golden window hunch is half right in a really useful way, and half wrong in a way that tells us something about the tree.

1. **The general step law and the window are exactly right (PROVED).**
   - For every ρ, Z_(n+1)/Z_n = ρ(1+ρ) + (1−ρ²)(p₀ − ρp₃), with the coins weighted by the tilt. That's checked symbolically and holds exactly at all 56 steps of all 12 tree runs.
   - The window is (0.569787, 0.587401). The bottom edge is where the squared tilt s = ρ² crosses (1+s)² = 2^(2/3)(1+s²). The top is where uniform coins stop contracting, at 2^(2/3) − 1.
   - **One of your four test tilts is outside it.** 9/16 = 0.5625 sits below 0.5698, so its squared tilt has mean-field growth 0.977, which is below 1. That turned out to be a great accidental control (point 3).

2. **The contraction bar shrinks to zero across the window (PROVED).** The sharp TV₃ bar for "Z goes down next step" is
   θ₃(ρ) = (X\* − (1−ρ)/4)/(1+ρ),  X\* = (1−ρ−ρ²)/(1−ρ²),
   on B₃,₂ and B₅,₂. It's **5/36 = 0.139 at ρ = ½**, 0.0434 at 9/16, **41/1452 = 0.0282 at 4/7**, and 109/7200 = 0.0151 at 11/19. It hits zero exactly at the top edge of the window. That's the trade: you're borrowing headroom from the lock you're trying to prove.

3. **Ball-growth certification triples (COMPUTER-ASSISTED, exact rationals).**
   - Step-by-step certified N_eff growth on B₃,₂ goes **4/27 (ρ = ½) → 13/27 (9/16) → 14/27 (4/7) → 14/27 (11/19)**.
   - At 4/7 and 11/19 it's **unbroken for every step n = 14..27**.
   - B₅,₂ goes 5 → 11 → 13 → 16. B32P is **0/27 at every tilt**.
   - **But 9/16, outside the window, gets 13/27 already.** So the window edge isn't what's doing it. The gain comes from two smooth effects that just keep improving as ρ goes up:
     - the growth bar δ\*(ρ) rises (0.0752 → 0.1095 → 0.1150 → 0.1197);
     - the squared-tilt landing law gets flatter (TV₃ at n = 28: 0.056 → 0.022 → 0.019 → 0.017).

4. **The "freezing transition" at ρ = ½ isn't happening on the tree (MEASURED, exact).**
   - Mean field says the squared-tilt ball count N_eff^(¼) should *shrink* ×0.795 per level.
   - On B₃,₂ it **grows ×1.197 per level** (n = 14..28), reaching 534 at n = 28. On B₅,₂ it grows ×1.135.
   - At the golden tilts it grows ×1.28–1.29, against a mean field of about 1.00–1.03.
   - Only B32P is genuinely frozen: N_eff^(ρ²) stays around 2 at every tilt, at ×0.99 per level.
   - So the real reason ν^(¼) was lumpy in Build 414 is that it has *few* balls (534 against 328,586), not *shrinking* ones. The tree beats mean field on squared tilts by a mile (my reading: the uniform-coin calculation is dominated by rare cheap paths that the real coins don't feed; HEURISTIC).

5. **Contraction certification goes the other way (COMPUTER-ASSISTED).** TV₃(ν^(ρ)) < θ₃(ρ) certifies on B₃,₂:
   - **21/27 at ρ = ½** (every n ≥ 7);
   - 15/27 at 9/16 and at 4/7 (every n ≥ 13);
   - 12/27 at 11/19.

   TV₃ does decay faster at the golden tilts (×0.739 against ×0.78 per level), but not fast enough to beat the shrinking bar at depth ≤ 28. The rank-7 C₅ route follows the same order (14 → 12 → 11 → 9).

6. **Subtree-split induction: the identity is exact, but a node-uniform bound is weak (PROVED identity, MEASURED weakness).**
   - P(v) = α²P(L) + (1−α)²P(R) holds exactly (3,816 nodes, 0 failures).
   - But the most lopsided split at a given depth reaches **α = 0.995** on B₃,₂. So the worst-node product certifies only **N_eff ≥ 24.9** (against the true 328,586) at ρ = ½, and **≤ 118** at any tilt or machine.
   - The *typical* split is healthy: the Z-weighted mean of α² + (1−α)² is 0.61–0.66 per depth on B₃,₂ and B₅,₂, against 0.88–0.997 on B32P. It's the separator again, but it lives in the average, not the worst case.

**Where Key 3.3 lands.** At ρ = 4/7 there is, for the first time, **one tilt at which both certificate chains (Z contracts, N_eff grows) hold at every single step n = 14..27 on B₃,₂**, and both are dead on B32P. That's a genuine upgrade over ρ = ½, where only the first chain holds. It's still a finite-depth certificate. Proving that the chain never breaks for all n is OPEN, and the window doesn't make it easier in principle. It moves the difficulty from "few squared-tilt balls" to "thin contraction margin".

---

## P0. The general-ρ algebra (`raw/P0.txt`)

### P0.1 Step law (PROVED, symbolic + exact on the tree)

A node with coin c hands its children ρ^(S + pop c) and ρ^(S + pop c + 1). Summing:

> Z_(n+1)/Z_n = (1+ρ)(p₀ + ρ(p₁+p₂) + ρ²p₃) = **ρ(1+ρ) + (1−ρ²)(p₀ − ρ p₃)**,

with p_c the ρ-weighted coin law at depth n, after substituting p₁ + p₂ = 1 − p₀ − p₃. The symbolic difference simplifies to 0.
- Uniform coins (p₀ = p₃ = ¼) give μ(ρ) = (1+ρ)³/4.
- At ρ = ½ and ¼ it reduces to Builds 407 and 414's laws (V03, V04).
- On the trees, the exact rational ratio equals the formula at **56/56 steps** (both ρ and ρ², n = 0..27) for each of the 12 machine × tilt runs.

### P0.2 The phase-free landing table at general ρ (PROVED)

The c + 4 child lands one bucket over, because h ≡ 1 mod 8. Bucket b fixes both children's coins c′(b), c′(b+1), so the next level's X = p₀ − ρp₃ is Σ_b ν_n(b)·x^(ρ)(b), with

> x^(ρ)(b) = [g(c′(b)) + ρ g(c′(b+1))]/(1+ρ),  g(c) = [c = 0] − ρ[c = 3].

| machine | c′(b) | x^(ρ)(b), b = 0..7 |
|---|---|---|
| B₃,₂ | 3 2 2 1 1 0 0 3 | −ρ/(1+ρ), 0, 0, 0, ρ/(1+ρ), **1**, 1−ρ, **−ρ** |
| B₅,₂ | 1 1 0 0 3 3 2 2 | 0, ρ/(1+ρ), **1**, 1−ρ, **−ρ**, −ρ/(1+ρ), 0, 0 |
| B32P | 3 0 2 3 1 2 0 1 | 0, 1/(1+ρ), −ρ²/(1+ρ), −ρ/(1+ρ), 0, ρ/(1+ρ), 1/(1+ρ), −ρ²/(1+ρ) |

- Every child coin appears exactly twice, so the uniform mean is **(1−ρ)/4** on every machine (V05, V06).
- The landing identity holds at **56/56** steps per run.

### P0.3 The sharp contraction bar θ₃(ρ) (PROVED)

Z_(n+2)/Z_(n+1) < 1 iff Σ ν_n x < X\*(ρ) = (1−ρ−ρ²)/(1−ρ²). Moving δ of mass from the min bucket to the max bucket costs exactly δ·(max − min), so the bar is sharp:

| ρ | X\* | θ₃ on B₃,₂ / B₅,₂ | θ₃ on B32P | C₅ bar C\* (rank-7, k = 1) | N_eff-growth bar δ\* |
|---|---|---|---|---|---|
| 1/2 | 1/3 | **5/36 = 0.1389** | 5/24 | 0.0497 | **0.07517** (414 ✓) |
| 9/16 | | 759/17500 = 0.0434 | 0.0678 | 0.00607 | 0.1095 |
| 4/7 | | **41/1452 = 0.0282** | 0.0444 | 0.00265 | **0.1150** |
| 11/19 | | 109/7200 = 0.0151 | 0.0239 | 0.00078 | 0.1197 |

- θ₃ falls monotonically and crosses 0 at ρ_c = 2^(2/3) − 1 (V09).
- The rank-7 bound at general ρ, re-derived from scratch: M₁ takes the values 1, ρ, ρ, ρ² on u mod 4. The pairing inequality plus the circulant spectrum give
  > **TV₃(ν_n) ≤ κ√C₅/(1 − CV·√C₅),  κ = (1+ρ²)/(1+ρ)²,  CV² = 4(1+ρ²)²/(1+ρ)⁴ − 1.**
  - At ρ = ½ that's 5/9 and 19/81, which is Build 413's constant (V10).
  - The C₅ bar is C\* = (θ₃/(κ + CV·θ₃))², with CV bracketed rationally.
- Note: the older Lock 5 bar 1/18 (Build 407's "d < 1/9" form) is stricter than the direct contraction bar 5/36. Both imply Z → 0. I use the direct one, because it's the sharp statement of what Lock 5 actually needs (Z_m(ρ) → 0 forces the cheapest depth-m path's cost to infinity, since Z_m(ρ) ≥ ρ^(min cost)).

### P0.4 The golden window (PROVED)

- μ(ρ) < 1 iff ρ < 2^(2/3) − 1 = 0.5874011.
- g_eff(s) = (1+s)⁶/(4(1+s²)³) = 1 has exactly one root in (0, 1), at s₀ = 0.3246572. So g_eff(ρ²) > 1 iff ρ > √s₀ = **0.5697870**.
- Queue numbers (0.56970, 0.58740) confirmed. g_eff(1/4) = 15625/19652 exactly (V13).

| ρ | μ(ρ) | g_eff(ρ) | g_eff(ρ²) | in window? |
|---|---|---|---|---|
| 1/2 | 0.8438 | 1.458 | 0.795 | no |
| 9/16 | 0.9537 | 1.595 | **0.977** | **no (just below)** |
| 4/7 | 0.9701 | 1.613 | 1.005 | yes |
| 11/19 | 0.9841 | 1.628 | 1.029 | yes |

Inside the window the squared tilt is "warm" in mean field by only 0.5–3% per level. That's a hair, not a furnace. On the real tree this turns out not to matter (E1.3).

---

## E1. The tree at four tilts (`raw/E1.txt`, `raw/E1.json`)

All numbers are exact rationals from the count dump. The ρ = ½ rows reproduce Builds 413/414: N_eff(28) = 328,586 (B₃,₂) and 266,832 (B₅,₂), and 4/27 and 5/27 certified growth steps (V16, V17).

### E1.1 Certification counts (n = 1..27; the landing law at n certifies the step n+1 → n+2)

| machine | ρ | Z contraction certified (TV₃ < θ₃) | via C₅ < C\* | actual Z decrease | **N_eff growth certified** | actual growth |
|---|---|---|---|---|---|---|
| B₃,₂ | 1/2 | **21** (all n ≥ 7) | 14 | 27 | 4 | 27 |
| B₃,₂ | 9/16 | 15 (all n ≥ 13) | 12 | 27 | 13 (misses n = 16) | 27 |
| B₃,₂ | 4/7 | 15 (all n ≥ 13) | 11 | 25 | **14 (all n ≥ 14)** | 27 |
| B₃,₂ | 11/19 | 12 (n = 15, all n ≥ 17) | 9 | 25 | **14 (all n ≥ 14)** | 27 |
| B₅,₂ | 1/2 | 18 (all n ≥ 11) | 16 | 26 | 5 | 27 |
| B₅,₂ | 9/16 | 17 (all n ≥ 11) | 12 | 26 | 11 | 27 |
| B₅,₂ | 4/7 | 14 (all n ≥ 15) | 10 | 25 | 13 | 27 |
| B₅,₂ | 11/19 | 13 (all n ≥ 16) | 8 | 25 | **16 (all n ≥ 14)** | 27 |
| B32P | all four | **0** | 0 | 1–10 | **0** | 19–27 |

**Reading it.**
- **Your hunch about ball growth is right in effect.** Golden tilts make the N_eff growth certificate work at every step from n = 14, where ρ = ½ manages only scattered steps.
- **Wrong in cause.** 9/16 (outside) and 4/7 (inside) behave almost the same (13 against 14). Nothing switches on at the window edge.
- **And it costs the other lock.** The contraction bar shrinks faster than TV₃ does, so ρ = ½ is still the best contraction tilt at depth ≤ 28.
- At the golden tilts the real Z even ticks *up* twice on B₃,₂ (at n = 7 and n = 10, by ×1.006–1.025), before the coins settle.
- B32P's Z *grows* at every golden tilt (×1.02–1.03 per level). The ghost path has weight 1 forever, so Z_n(ρ) ≥ 1 can't go to 0. Correct control behavior: its contraction lock must fail, and it does.

### E1.2 Rates, n = 14..28 (geometric, MEASURED)

| machine | ρ | Z | N_eff^(ρ) (mean field) | **N_eff^(ρ²) (mean field)** | TV₃(ρ) | TV₃(ρ²) |
|---|---|---|---|---|---|---|
| B₃,₂ | 1/2 | ×0.8444 | ×1.531 (1.458) | **×1.197 (0.795)** | ×0.782 | ×0.937 |
| B₃,₂ | 9/16 | ×0.9547 | ×1.628 (1.595) | ×1.270 (0.977) | ×0.745 | ×0.892 |
| B₃,₂ | 4/7 | ×0.9712 | ×1.642 (1.613) | ×1.283 (1.005) | ×0.739 | ×0.885 |
| B₃,₂ | 11/19 | ×0.9852 | ×1.654 (1.628) | ×1.293 (1.029) | ×0.735 | ×0.879 |
| B₅,₂ | 1/2 | ×0.8458 | ×1.490 | ×1.135 | ×0.835 | ×0.996 |
| B₅,₂ | 4/7 | ×0.9713 | ×1.616 | ×1.222 | ×0.774 | ×0.961 |
| B32P | 1/2 | ×0.9996 | ×1.002 | ×0.994 | ×0.993 | ×0.997 |
| B32P | 4/7 | ×1.028 | ×1.062 | ×0.992 | ×0.972 | ×0.996 |

### E1.3 The squared-tilt balls beat mean field by about 0.3 per level

N_eff^(ρ²) at n = 28 on B₃,₂ is **534 (ρ = ½), 2,700 (9/16), 3,495 (4/7) and 4,364 (11/19)**. On B32P it's about 2 at every tilt.

The tree's squared-tilt growth runs about **0.26–0.40 above mean field** at every tilt. That's why the window edge doesn't matter: the tree isn't sitting near the mean-field freezing point at all.

What I think is going on (HEURISTIC): mean field at the squared tilt is dominated by rare cheap runs (coin 0 streaks), which uniform coins hand out freely. The real B₃,₂ coin law doesn't feed those streaks. It's the same "cheap runs get followed by bills" survivor effect Build 413 saw, showing up here as extra squared-tilt balls.

---

## E2. Subtree-split induction (`raw/E2.txt`, `raw/E2.json`, `raw/alpha_<MACH>.txt`)

### E2.1 The recursion (PROVED + exact check)

For an internal node v with children L, R, write Z_L and Z_R for their tilted subtree masses at horizon 28 (edge tilt included), α = Z_L/(Z_L + Z_R), and P(·) = Σw²/(Σw)² over the subtree's leaves (so P(root) = 1/N_eff). Then

> **P(v) = α²P(L) + (1−α)²P(R).**

*Proof.* Σw² over v's leaves is the L part plus the R part. Each part is Z_side²·P(side). Divide by (Z_L + Z_R)². ∎

It was checked as an exact Fraction identity at all **3,816 internal nodes** (horizons 6 and 8, four tilts, three machines). There's no moment-squaring regress: the recursion only ever sees one tilt pair (ρ, ρ²).

### E2.2 The node-uniform certificate (MEASURED; float sums with the argmax re-derived exactly)

Since P(v) ≤ q(α)·max(P(L), P(R)) with q(α) = α² + (1−α)², we get 1/N_eff ≤ Π_d max over depth-d nodes of q(α_v). That's a clean bound, and it's weak:

| machine | ρ | true N_eff(28) | node-uniform certificate | share of log N_eff |
|---|---|---|---|---|
| B₃,₂ | 1/2 | 328,586 | **24.9** | 25% |
| B₃,₂ | 4/7 | 1,897,621 | 91.2 | 31% |
| B₅,₂ | 1/2 | 266,832 | 28.4 | 27% |
| B₅,₂ | 11/19 | 2,211,229 | 118.2 | 33% |
| B32P | 1/2 | 9.1 | 6.0 | 81% |
| B32P | 4/7 | 65.6 | 27.6 | 79% |

Max over nodes of max(α, 1−α) at ρ = ½ (B₃,₂):
- d = 0: 0.561
- d = 1: 0.915
- d = 6: 0.987
- d = 10: **0.995**
- d = 14–22: stays at 0.98–0.996
- d = 26: 0.889
- d = 27: exactly 2/3, the last split, which is always 1 : ρ

The 14 deepest argmax splits were re-derived as exact Fractions from the node's image: 14/14 agree to 10⁻⁹ on every machine (V26).

**What breaks it.** At every depth, some node has one child sitting on a cheap run and the other on an expensive one, so one side carries 99%+ of the subtree mass.
- These nodes exist on B₃,₂ just as on B32P. The node-uniform max can't tell the machines apart. In fact it captures a *larger* share of log N_eff on B32P (81%) than on B₃,₂ (25%).
- On B32P the culprit is literally the ghost: the argmax node is z = 7 at depths 1–15, with α ≥ 0.986 at every depth through 21.

**Where the separator lives.** The Z-weighted mean of q(α) per depth is 0.61–0.66 on B₃,₂ and B₅,₂, against 0.78–0.997 on B32P. Multiplied up, those means give 420k / 434k / 19 balls: the right order of magnitude on all three. So subtree-split induction works **on average** and fails **node-uniformly**. A usable version would have to weight nodes by their mass. That's exactly the same "measure, not operator" lesson as Builds 407 and 413.

---

## E3. Verifier and controls (`raw/verify.txt`: **29/29**)

| control | result |
|---|---|
| Build 413/414 numbers at ρ = ½ (N_eff, 4/27, 5/27, δ\* = 0.075166, κ = 5/9, CV² = 19/81, θ₃ = 5/36) | reproduced exactly ✓ |
| Step law and landing identity, 12 runs | 56/56 and 56/56 each ✓ |
| B32P (positive ghost) | 0 certified levels of either kind at every tilt; N_eff^(ρ²) ≈ 2 frozen; Z ≥ ghost weight grows ✓ |
| Collision recursion | 3,816/3,816 exact ✓ |
| Argmax splits re-derived exactly | 14/14 per machine ✓ |
| Fresh recomputation from the count dump | TV₃(ν₂₈^(½)) and Z₂₈(4/7) match ✓ |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** (`raw/harness.txt`) ✓ |
| `namescan411.py build415.md` | **NAME SCAN CLEAN**, 0 hits ✓ |

## Status ledger

| Statement | Tag |
|---|---|
| General step law ρ(1+ρ) + (1−ρ²)(p₀ − ρp₃); μ(ρ) = (1+ρ)³/4 | PROVED + 672/672 exact tree steps |
| Phase-free landing table x^(ρ)(b), uniform mean (1−ρ)/4 | PROVED + 672/672 exact |
| Sharp contraction bar θ₃(ρ); 5/36 at ½, 41/1452 at 4/7, → 0 at 2^(2/3) − 1 | PROVED |
| General-ρ rank-7 bound TV₃ ≤ κ√C₅/(1 − CV√C₅), κ = (1+ρ²)/(1+ρ)² | PROVED |
| Golden window (0.569787, 0.587401); 9/16 lies outside it | PROVED |
| Certified N_eff growth: 4 → 13 → 14 → 14 of 27 (B₃,₂); unbroken n = 14..27 at 4/7 and 11/19 | COMPUTER-ASSISTED (exact) |
| Certified contraction: 21 (ρ = ½) → 15 → 15 → 12 of 27 (B₃,₂) | COMPUTER-ASSISTED (exact) |
| At ρ = 4/7, both chains hold at every n = 14..27 on B₃,₂, and neither ever holds on B32P | COMPUTER-ASSISTED (exact) |
| The window edge causes the certification gain | **REFUTED** (9/16, outside, gets 13/27) |
| The squared-tilt ball count freezes at ρ = ½ on the tree | **REFUTED** (×1.197 per level on B₃,₂; frozen only on B32P) |
| Collision recursion P(v) = α²P(L) + (1−α)²P(R) | PROVED + 3,816 exact |
| Node-uniform split certificate is useful | **REFUTED** (≤ 118 balls vs 10⁵–10⁶; max α ≈ 0.995) |
| Typical split balance separates B₃,₂ from B32P | MEASURED |
| Either certificate chain holds for all n | **OPEN** |

## What I'd weld next

1. **Mass-weighted split induction.** Replace the max over nodes with a bound that only charges the lopsided nodes their actual mass share. If the α > 0.95 nodes carry a fraction of Z that decays with depth (it looks like it does: the Z-weighted mean q stays at 0.62–0.66), then a two-class version (typical nodes at q ≈ 0.65, lopsided nodes at q ≤ 1, light) gives an honest exponential N_eff floor. That would be the first all-n handle on the diagonal half.
2. **Run both chains at one tilt.** For Lock 5 you only need *some* ρ < ρ_c. 4/7 gives both chains unbroken from n = 14. The cleanest Key 4.0 Lock 5b statement is the pair (Z-chain, N-chain) at ρ = 4/7, with the young-age collision kernel from Build 414 bounding C₅^(4/7).
3. **Explain the +0.3 per level that the squared-tilt balls gain over mean field.** That's the hidden engine behind everything above. It's measurable from the coin-pair statistics along cheap runs.
