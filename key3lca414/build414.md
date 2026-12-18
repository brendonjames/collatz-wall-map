# Build 414: Key 3.2 (Round 3). The split-age X-ray works, and it's exact: 84/84 decompositions close to the last bit. But the sibling formula only holds on one of the two branches, so sibling repulsion has a resonance that bites back every 8th level. The 0.74 doesn't come from siblings. It comes from ancient splits. And the ×1.515 ball growth looks like a finite-depth surge, not a new law

Folder: `key3lca414/` (`scripts/`, `raw/`, this file). Machines, coin rule, tilt and notation are exactly those of `key3wave413`: B₃,₂ (`B32`), B₅,₂ (`B52`) and the positive-ghost control B32P. A depth-m node has image z, phase h = Pᵐ, coin c = (3 − z) mod 4, children t = c and c + 4 with weight 2^−popcount(t), and next image step(z + t·h). C₅(π_m) = 32‖π_m mod 32‖² − 1 and N_eff(m) = Z_m(½)²/Z_m(¼).

**Read-only dependencies used:** `key3wave413/raw/E1.json` (the exact C₅ and N_eff that this build's engine must reproduce), `key3wave413/build413.md` (the reduction C₅ ≤ 9/1000 ⟹ Lock 5), `harness294/` (self-test), `reposync411/scripts/namescan411.py`. Nothing outside `key3lca414/` was written.

## Scripts

| Script | What it does |
|---|---|
| `lca414.c` | The split-age engine. A depth-first walk to target depth M returns each subtree's 32-bucket vector. At every internal node it adds (ΣL)(ΣR) to the pair mass and Σ_r L[r]·R[r] to the colliding mass at split age j = M − depth. Everything is in exact 256-bit integers (leaf weight 2^(3M−S), so all products are integers). With M = 28 it also dumps the ρ = ½ and ρ = ¼ residue laws mod 4096 at every depth. |
| `run_e1.sh` | Compiles and runs all M = 1..28 on the three machines: **35 seconds** total on 4 cores. |
| `brute414.py` | Independent check: enumerates every leaf pair to M ≤ 10, finds the last common ancestor explicitly, compares with the engine (exact). |
| `lib414.py` | Readers for the engine output, the exact split table, and the vectorized j-step sibling kernel. |
| `p0_sibling414.py` | P0: the sibling difference algebra, the kernel's bit dependence, the uniform-ancestor excess per phase, and the exact kernel-times-ancestor identity on the trees. |
| `e1_lca414.py` | E1: the identity checks, the split-age bands, the decay with age, and the full table (`raw/E1_table.txt`). |
| `e2_neff414.py` | E2: the ρ = ¼ step law, the 3-bit landing tables, the growth threshold, the tree measurements, the uniform fixed point, and the fair-coin cascade comparison. |
| `key3_round3.py --verify` | E3: **30/30** checks (29 math and data checks plus the name scan). |

**Raw:** `lca_<MACH>.txt` (every pair mass and colliding mass, exact hex), `P0.txt/.json`, `E1.txt/.json`, `E1_table.txt`, `E2.txt/.json`, `key3_verify.txt`, `harness.txt`, `namescan.txt`.

---

## The short version

Brendon, the X-ray machine you designed is exactly the right tool. It ran in 35 seconds, it reproduced Build 413's C₅ and N_eff to the last bit at all 84 tree depths, and it pins down where every unit of collision excess lives. But two things in the recap didn't survive the hammer, and the picture they leave behind is more interesting than the one we went in with.

1. **The sibling formula is right on one branch and wrong on the other (PROVED + checked on 65,536 cases per machine).**
   - When the t = c child lands on the 3-branch (y₀ ≡ 3 mod 8), you get exactly your formula: z′₁ − z′₀ = (9h + 1)/2 ≡ 1 mod 4. Odd, so no collision is possible.
   - When the t = c child lands on the 7-branch, the subtraction flips sign on the constant: z′₁ − z′₀ = (9h − 1)/2 ≡ **0 mod 4**. Even.
   - That even gap is ≡ 0 mod 32 exactly when 9^(d+1) ≡ 1 mod 64, which is d ≡ 7 mod 8. At those parent depths, every sibling pair on the 7-branch collides mod 32 with certainty.
   - So Δ₅(m, 1) = −1 at 7 depths out of 8, PROVED. At m = 8, 16, 24 it jumps to **+22.0, +12.8, +16.1** on B₃,₂ (the tree data shows it).
   - B₅,₂ is the mirror image: its odd branch is the 7-branch and its resonance is on the 3-branch, same depths. B32P siblings **never** collide at any depth. Its gaps are (9h − 3)/2 ≡ 3 and (9h + 3)/2 ≡ 2 mod 4.

2. **The 0.74 isn't sibling repulsion (MEASURED, exact).** Averaged over m = 16..28 on B₃,₂, the off-diagonal deficit is −7.98 ball units (C₅·N_eff = 31 − 7.98). Here's where it actually sits:
   - Split age j = 1: **+1.10**. It's net *attractive*, because the two resonance levels (+10.2 and +12.9) outweigh eleven levels of −0.8.
   - Ages 2–12 together: about −1.5.
   - **Ages 13–28 ("ancient splits"): −7.55.** That's almost the whole deficit. But this band swings from −22.2 to +8.5 from one level to the next.

   So the 0.74 is real arithmetic, but it reads like a long run of shot-noise luck in the oldest pairs, not a mechanism. On B₅,₂ the same band gives −2.7, and the mean ratio there is 0.90.

3. **Old pairs forget each other, but only at exactly the rate that new pairs pile up (MEASURED).**
   - |Δ₅(m, j)| decays at **×0.669 per age on B₃,₂ and ×0.670 on B₅,₂** (fit over j = 6..22). Your benchmark (1.515)⁻¹ = 0.660 is right on top of it.
   - The pair mass N_eff·Π_m(j) grows ×1.57 and ×1.54 per age. The product is ×1.05 and ×1.03.
   - So no, it isn't faster than 0.66^j. Every split age contributes about **one ball's worth (O(1) units) of noise**, of either sign.
   - The absolute sum N_eff·Σ_j Π|Δ₅| stays between 18 and 102 for m = 10..28, with no trend. That's O(m) at worst, not O(1). It's still nowhere near N_eff, which is in the hundreds of thousands.

4. **The ρ = ¼ step law: your constants are exactly right (PROVED; exact on 168/168 tree steps).** Z_(n+1)(¼)/Z_n(¼) = 5/16 + (15/64)(4p₀ − p₃). The one-step lookahead factors through a **phase-free 8-entry table**: on B₃,₂, y(b) = (−4/5, 0, 0, 0, 4/5, 4, 3, −1), with uniform mean exactly 3/4.

5. **But ×1.515 is almost certainly a surge, not a law (PROVED piece + HEURISTIC model).**
   - The uniform residue law is an exact fixed point of the tilted transfer. So any "infinitely many balls" model gives exactly 729/500.
   - The extra growth is a finite-ball effect. A fair-coin random cascade reproduces it: ×1.481 over levels 14–28, sliding to ×1.462 by levels 60–80.
   - B₅,₂ looks like a typical fair-coin cascade. B₃,₂ sits at the cascade's 95th percentile at m = 28 (328,586 against a 95% band edge of 326,846).

**Where Lock 5 stands.** C₅(π_m) = (31 + Ω(m))/N_eff(m), where Ω is the off-diagonal net in ball units. The data has |Ω| ≤ 102 everywhere, so on the data Lock 5 needs only N_eff ≥ about 14,800 (m ≥ 21 on B₃,₂). The proof still needs two things (OPEN): N_eff → ∞, and a per-age bound N_eff·Π_m(j)·|Δ₅(m, j)| ≤ B. The young end of the second is now exact and bounded. The ancient end is the wall. See the bottom.

---

## P0. Siblings and the finite-age kernels (`raw/P0.txt`, `raw/P0.json`)

### P0.1 Immediate siblings: the formula, both branches (PROVED + exhaustive check)

**Mechanics.** A parent at depth d has phase h = P^d ≡ 1 mod 8. Its children are y₀ = z + c·h and y₁ = y₀ + 4h. Since 4h ≡ 4 mod 8, they land on opposite branches (3 versus 7 mod 8). That part of the recap is exactly right. Now subtract.

**B₃,₂** (step = (9y + 5)/8 on the 3-branch, (9y + 9)/8 on the 7-branch):

| t = c child on | z′₁ − z′₀ | mod 4 | ≡ 0 mod 32 when |
|---|---|---|---|
| 3-branch | (9(y₀ + 4h) + 9 − 9y₀ − 5)/8 = **(9h + 1)/2** | 1 (odd) | never |
| 7-branch | (9(y₀ + 4h) + 5 − 9y₀ − 9)/8 = **(9h − 1)/2** | **0 (even)** | 9h ≡ 1 mod 64, i.e. **d ≡ 7 mod 8** |

The recap's subtraction is the first row. The ± in the brief doesn't rescue the second row, because the *constant* flips (+1 becomes −1), not the sign of the whole difference. Since 9h ≡ 1 mod 8, (9h − 1)/2 is always ≡ 0 mod 4. The order of 9 mod 64 is 8, so 9^(d+1) ≡ 1 mod 64 exactly when d ≡ 7 mod 8.

Gap mod 32 by d mod 8 (from `raw/P0.txt`):
- 3-branch: 5, 9, 13, 17, 21, 25, 29, 1.
- 7-branch: 4, 8, 12, 16, 20, 24, 28, **0**.

**B₅,₂:**
- 3-branch: (25h − 1)/2 ≡ 0 mod 4, which hits 0 mod 32 at d ≡ 7 mod 8.
- 7-branch: (25h + 1)/2 ≡ 1 mod 4.

This is the mirror image of B₃,₂.

**B32P:**
- 3-branch: (9h − 3)/2 ≡ 3 mod 4.
- 7-branch: (9h + 3)/2 ≡ 2 mod 4.

Neither can ever be 0 mod 32. **B32P siblings never collide** (PROVED).

**Checks:** 0 formula mismatches out of 65,536 (z < 1024, d < 64) on each machine, with exact integer h. On the trees, Δ₅(M, 1) = −1 exactly at every M with M − 1 ≢ 7 mod 8 (all M on B32P) (V05). At the resonance depths:

| M | B₃,₂ Δ₅(M, 1) | B₅,₂ Δ₅(M, 1) |
|---|---|---|
| 8 | +22.01 | +7.01 |
| 16 | +12.78 | +11.01 |
| 24 | +16.09 | +15.48 |

Under a uniform parent it would be 32·½ − 1 = +15. The tree's squared-tilt parent law decides how many parents sit on the colliding branch.

**A free exact fact (PROVED, 84/84).** **Π_m(1)·N_eff(m) = 4/5** at every depth on every machine. Each parent's two leaves carry w and w/2. The ordered sibling pair mass is 2·w·(w/2) = w², and their diagonal mass is w² + w²/4 = (5/4)w². So the j = 1 net is −4/5 on non-resonant levels and never more than (4/5)·31 = 124/5 anywhere (V08).

### P0.2 The j-step sibling kernel (PROVED + COMPUTER-ASSISTED)

For an ancestor with image u at depth d, push the two sibling subtrees (first move t = c versus c + 4) j − 1 more levels. Then weigh every cross pair by 2^−S₀·2^−S₁ and record whether they agree mod 32.

**It depends only on u mod 2^(3j), and that's sharp.** This is tighter than the brief's 2^(2+3j).
- *Proof.* Add s with 2^(3j) | s to the ancestor. At each of the j steps the offset stays ≡ 0 mod 8, so coins and branches don't move. On a fixed branch, step(y + s) = step(y) + P·s/8. After j steps both members of the pair are shifted by the same P^j·s/8^j, so their difference is untouched. ∎
- The phase enters only mod 2^(5+3j).
- **Checks:**
  - 0 violations out of 336,960 kernel entries per machine under random top-bit lifts of u and h (j = 1..4).
  - Flipping bit 3j − 1 changes 16 / 136 / 2,320 / 27,264 entries (B₃,₂, j = 1..4, over 14 phases), so 2^(3j) can't be shrunk.

**Uniform-ancestor collision excess Δ̄₅(j; d) (exact rationals).**

| j | phases checked | share of phases with Δ̄₅ = −1 (B₃,₂) | range | **average over a full phase period** |
|---|---|---|---|---|
| 1 | all 32 classes | 28/32 | −1 … +15 | **+1** (B₃,₂, B₅,₂), **−1** (B32P) |
| 2 | all 256 classes | 212/256 | −1 … +15.79 | **exactly 0** (all machines) |
| 3 | all 2,048 classes | 1,148/2,048 | −1 … +15.67 | **exactly 0** (all machines) |
| 4 | the 28 tree phases | 4/28 | −1 … +3.35 | +0.142 (tree phases only) |
| 5 | the 28 tree phases | 2/28 | −1 … +1.66 | −0.053 (tree phases only) |

**Your question: "is j = 2 or j = 3 also repulsive?"**
- **Phase by phase, mostly yes.** At j = 2, 83% of phase classes give perfect repulsion (−1). On the tree's own phases d = 0..27 that's 24 of 28, with spikes of +3.05, +2.23, +7.39 at d = 1, 23, 24. At j = 3 it's 56%.
- **But averaged over a full phase period, the repulsion is exactly paid back.** It's 0 at j = 2 and 3, and +1 at j = 1. The young ages don't push collisions down on average. They concentrate them onto a few resonant phases and empty the rest.
- By j = 4–5, perfect-repulsion phases are rare, and Δ̄₅ is an O(1) number of either sign.

### P0.3 The exact link to the tree: kernel × squared-tilt ancestor law (PROVED + 318/318 exact)

The pair mass at an ancestor of weight w is w² times the kernel's relative pair mass. So

> Δ₅(m, j) = 32·Σ_u π^(¼)_(m−j)(u mod 2^(3j))·Coll_j(u) / Σ_u π^(¼)_(m−j)(u)·Tot_j(u) − 1.

Pair mass and colliding mass both match the engine exactly at all 106 (j ≤ 4, M) points on each machine (318/318).

**This is the clean structural statement of the off-diagonal half.** The collision excess at split age j is the squared-tilt law of the ancestors, read through an explicit kernel on 2^(3j) residues. Its full-period average is 0 (for j = 2, 3).

---

## E1. The 2⁵⁶-pair split-age table (`raw/E1.txt`, `raw/E1.json`, full table `raw/E1_table.txt`)

### E1.1 The engine closes exactly (COMPUTER-ASSISTED, exact integers)

| check | result |
|---|---|
| 31/N_eff + Σ_j Π_M(j)Δ₅(M, j) = C₅(π_M), and 1/N_eff + Σ_j Π_M(j) = 1 | **84/84** exact rationals |
| C₅ and N_eff equal `key3wave413/raw/E1.json` | 84/84 each |
| brute-force pair enumeration (every leaf pair, explicit last common ancestor) equals the engine | M = 1..10, all machines (fresh in the verifier for M ≤ 8) |
| run time | 35 s for all 84 targets. RAM is a few KB of stack per thread plus the M = 28 residue dumps |

### E1.2 Where the −0.26 × 31 comes from (MEASURED, exact)

These are mean net contributions N_eff·Π_m(j)·Δ₅(m, j) over m = 16..28, in "ball units", where the diagonal is +31:

| split ages | B₃,₂ | B₅,₂ | B32P |
|---|---|---|---|
| 1 | **+1.10** | +0.95 | −0.80 |
| 2 | −0.02 | +0.22 | +0.05 |
| 3 | −0.54 | −0.18 | −0.03 |
| 4 | +0.66 | −0.01 | −0.32 |
| 5–8 | −0.26 | −0.22 | −0.34 |
| 9–12 | −1.37 | −1.22 | +0.03 |
| **13–28** | **−7.55** | −2.71 | +0.03 |
| **total** | **−7.98** (ratio 0.7425) | −3.17 (0.898) | −1.38 (0.955) |

- **Young splits are not where the repulsion lives.**
  - The j = 1 band is −0.8 on 11 levels and +10.2 and +12.9 on the two resonance levels.
  - j = 2 is −1.2 on most levels but +3.2 and +9.8 at m = 25, 26.
  - Every young band has this shape: steady small repulsion, punctured by resonance spikes.
- **The ancient band does the work, and it's noisy.** On B₃,₂ the per-level values for ages 13–28 at m = 16..28 are:

  −21.6, −6.5, −17.4, −22.2, +4.9, −1.5, −9.0, −5.2, −6.0, −12.8, −9.5, +8.5, +0.2

  Ten of 13 are negative. But neighbouring levels share most of their ancient pairs, so they aren't independent draws.
  - A naive independent-level estimate would call −7.98 about 3.6 standard errors (random-hash spread √62 ≈ 7.9 per level).
  - With the overlap, I wouldn't call it systematic (HEURISTIC).
  - B₅,₂, with the same mechanics, gives −2.7.
- **No clean zero crossing in j.** The sign of each age's contribution flips from level to level. There isn't a "repulsive young / neutral old" boundary.

### E1.3 How fast ancient splits decorrelate (MEASURED)

| | B₃,₂ | B₅,₂ | B32P |
|---|---|---|---|
| \|Δ₅(m, j)\| per extra age (fit j = 6..22, m = 20..28) | **×0.669** | **×0.670** | ×0.827 |
| N_eff·Π_m(j) per extra age | ×1.566 | ×1.542 | ×0.855 |
| product (net per age) | ×1.048 | ×1.033 | ×0.707 |
| rms net per age, j = 6..24 | 0.6–3.9 | 0.6–6.6 | < 0.31, falling |
| N_eff·Σ_j Π\|Δ₅\|, m = 10..28 | 19–62 | 18–102 | 2.7–14.8 |

- **Your target rate (1.515)⁻¹ ≈ 0.66 is the decay rate, not a bound it beats.** The ancient pairs decorrelate at almost exactly the rate the effective ball count grows. So each split age carries a roughly constant O(1) number of ball units, and none is negligible.
  - This is what pure shot noise looks like. The pairs that split j levels ago inherit the lumpiness of about N_eff(m − j) ancestor balls, spread over N_eff(m)/N_eff(m − j) times as many pairs.
  - That's my reading (HEURISTIC). The numbers above are MEASURED.
- **B32P is the opposite world.** N_eff·Π(j) *shrinks* with age (×0.855): almost all the mass is on the diagonal, which is the ghost path paired with itself. Its ancient |Δ₅| decays slowly (×0.83) but carries almost no mass. So its C₅ ≈ 31/9 is pure diagonal: a few balls, nothing to cancel.

---

## E2. The diagonal half: the ρ = ¼ step law and ball growth (`raw/E2.txt`, `raw/E2.json`)

### E2.1 The step law (PROVED, exact on 168/168 tree steps)

A node with coin c hands its children ρ^(S+pop c) and ρ^(S+pop c+1), so Z_(n+1)(ρ) = (1 + ρ)·Σ_nodes ρ^(S+pop c), with pop c = 0, 1, 1, 2. Use p₁ + p₂ = 1 − p₀ − p₃:

- **ρ = ¼:** (5/4)(p₀ + (p₁ + p₂)/4 + p₃/16) = **5/16 + (15/64)(4p₀ − p₃)**. These are the brief's constants, exactly.
- **ρ = ½:** **3/4 + (3/8)(2p₀ − p₃)**.
- **Uniform coins:** 27/32 and 125/256, so N_eff grows ×729/500.

Both laws hold exactly at every step n = 0..27 on all three trees.

### E2.2 The phase-free 3-bit landing table (PROVED, exact 168/168)

The c + 4 child lands in bucket b + h ≡ b + 1 (mod 8), because h ≡ 1 mod 8. A node's own landing bucket b fixes the next coin of *both* children, c′(b) and c′(b + 1). So

> Y_(n+1) = Σ_b ν_n^(¼)(b)·y(b),  y(b) = [f(c′(b)) + ¼·f(c′(b + 1))]/(5/4),  f(c) = 4·[c = 0] − [c = 3],

and the same holds at ρ = ½ with f = 2·[c = 0] − [c = 3].

| machine | c′(b), b = 0..7 | y(b) at ρ = ¼ | x(b) at ρ = ½ |
|---|---|---|---|
| B₃,₂ | 3 2 2 1 1 0 0 3 | −4/5, 0, 0, 0, 4/5, 4, 3, −1 | −2/3, 0, 0, 0, 2/3, 2, 1, −1 |
| B₅,₂ | 1 1 0 0 3 3 2 2 | 0, 4/5, 4, 3, −1, −4/5, 0, 0 | 0, 2/3, 2, 1, −1, −2/3, 0, 0 |
| B32P | 3 0 2 3 1 2 0 1 | 0, 16/5, −1/5, −4/5, 0, 4/5, 16/5, −1/5 | 0, 4/3, −1/3, −2/3, 0, 2/3, 4/3, −1/3 |

On every machine each child coin appears exactly twice, so the uniform means are **exactly 1/4 and 3/4**. The table is phase-free and the identity checks exactly.

### E2.3 The sharp TV₃ threshold for ball growth (PROVED)

If TV₃(ν^(½), U₈) ≤ δ and TV₃(ν^(¼), U₈) ≤ δ, then |Σ(ν − U)·table| ≤ δ·(max − min). So the worst per-step ratio is

> N_eff(n+1)/N_eff(n) ≥ (3/4 + (3/8)(1/4 − 3δ))² / (5/16 + (15/64)(3/4 + 5δ))   (B₃,₂, B₅,₂; ranges 3 and 5).

- **Strict growth iff δ < δ\*.** δ\* is the smaller root of (81/64)δ² − (393/128)δ + 229/1024 = 0, so **δ\* = 0.075166**.
  - Rationally bracketed in (0.07516, 0.07517) (V25).
  - It's sharp: shifting δ of mass from each table's argmin bucket to its argmax bucket attains it.
- Growth of at least ×1.25 needs δ < 0.0305.
- On B32P (ranges 2 and 4), δ\* = 0.1043.

### E2.4 What the tree does (MEASURED, exact per step)

| | B₃,₂ | B₅,₂ | B32P |
|---|---|---|---|
| TV₃(ν_n^(½)) at n = 20..27 | 0.002–0.013 | 0.002–0.010 | 0.33–0.45 |
| TV₃(ν_n^(¼)) at n = 20..27 | **0.049–0.144** | **0.025–0.111** | 0.75–0.85 |
| mean Y_n, n = 14..27 (uniform 3/4) | **0.657** | 0.725 | 2.92 |
| geometric-mean Z(¼) ratio, n = 14..27 | ×0.4659 | ×0.4803 | ×0.9970 |
| steps where growth is certified by δ\* | **4/27** | **5/27** | 0/27 |
| smallest actual N_eff step ratio, n ≥ 7 | ×1.19 | ×1.22 | ×0.94 |

**What this means.**
- **The step-by-step TV route can't carry the diagonal half.** The squared-tilt landing law is far lumpier than the ρ = ½ one. That makes sense: it's a law with far fewer effective balls. So it passes the 0.075 bar only 4–5 times in 27 steps.
- **N_eff grows anyway, at every single step (n ≥ 7, ×1.19 or more).** The worst case needs both landing laws to conspire in the worst direction at once, and they don't.
- **On B32P, Y hovers at 2.92.** The brief said 3; it's close but not exact. That pins the Z(¼) ratio at 5/16 + (15/64)(2.92) ≈ 0.997, so N_eff can't grow.
  - The pure ghost alone would give Y = y(1) = 16/5. Its weight-1 path lands in bucket 1 every step.
  - The ghost's side branches dilute that to 2.92.

### E2.5 Why B₃,₂ runs ahead of 729/500 (PROVED piece + HEURISTIC model)

**Your question was "why does Y sit below 3/4?" Here's the honest answer: not because of any deterministic bias in the machine.**

- **Mean-field gives exactly 729/500 (PROVED).** Spread a uniform law over z mod 2^(k+3). Fix the coin, which is fixed by z mod 4, and fix t. Then y = z + t·h runs once over every residue ≡ 3 mod 4. On each branch, y = 3 + 8s ↦ 4 + 9s (and its 7-branch cousin) is a bijection mod 2^k. So each (c, t) pushes uniform to uniform, and the uniform law is an exact fixed point of the tilted transfer at every phase.
  - Checked in exact rationals at 2, 5 and 8 bits, on all machines, at both tilts (V26).
  - So any model that sees only residue laws, with infinitely many balls, gives coins exactly uniform and exactly 27/32, 125/256, 729/500.
- **The surge is a finite-ball effect (HEURISTIC model, sampled numerically).** Replace the machine by a cascade with fresh fair coins at every node, and track the *typical* (log-average) growth. I used 2,000,000-sample population sampling, the same recursion for both tilts, and float arithmetic.

  | levels | typical Z(½) | typical Z(¼) | typical N_eff |
  |---|---|---|---|
  | 14–28 | ×0.8436 | **×0.4805** | **×1.481** |
  | 28–40 | ×0.8437 | ×0.4848 | ×1.468 |
  | 40–60 | ×0.8438 | ×0.4873 | ×1.461 |
  | 60–80 | ×0.8439 | ×0.4869 | ×1.462 |

  - Each step's *expected* ratio is exactly 125/256. But the typical log-growth of the squared sum falls short of the log of the expected growth, because Z(¼) is carried by few paths. The log of an average beats the average of logs.
  - The gap closes slowly. The cascade sits in the non-degenerate regime: f − β·f′ = 3 ln(5/4) − ln 4 + 6 ln 2·(1/5) = 0.115 > 0 at β = 2. So the normalized squared mass has a nonzero limit, and the long-run typical rate is the uniform one.
- **How the real trees compare:**

  | N_eff at | cascade 5% / 50% / 95% | B₃,₂ | B₅,₂ |
  |---|---|---|---|
  | 16 | 454 / 1,470 / 2,744 | 2,171 | 2,184 |
  | 20 | 2,045 / 7,211 / 13,896 | 13,285 | 10,163 |
  | 25 | 13,687 / 51,324 / 100,895 | 86,517 | 85,327 |
  | 28 | 43,084 / 164,697 / 326,846 | **328,586** | 266,832 |

  - **B₅,₂ is a textbook fair-coin cascade.** Its Z(¼) rate ×0.4803 matches the cascade's ×0.4805 to four digits.
  - **B₃,₂ is a lucky one.** Its mean Y is 0.657 and its Z(¼) rate ×0.466. That puts it at the cascade's 95% edge by m = 28.
- **Prediction (HEURISTIC):** the per-level N_eff growth will drift back toward ×1.46, but N_eff keeps the large constant head start it has built (about 8.5× the uniform-coin count at m = 28). For Lock 5 this doesn't matter. Any exponential growth wins.

---

## E3. Scoreboard (`raw/key3_verify.txt`: **30/30**)

| Lock | What a key must say | Key 3.2 (Round 3) | How |
|---|---|---|---|
| 1 (C1, 4/2) | bounded | ✅ | carried |
| 2 (C2, TWIN98, full 3/2) | bounded | ✅ | carried |
| 3 (C3, ghosts −5, −9) | unbounded | ✅ | carried |
| 4 (C4, B32P, B₅, 5x + 1) | bounded | ✅ | carried. New detectors: N_eff·Π(j) *shrinks* with age (×0.855); Y pinned at 2.92; 0/27 growth steps certifiable |
| 5 (B₃,₂: TV₃ < 1/18 for all n ≥ n₀) | prove it | ❌ **sharpened** | C₅ = (31 + Ω)/N_eff, exactly split by age. The young end of Ω is now exact and bounded; the ancient end and N_eff → ∞ remain OPEN |

## Controls

| control | result |
|---|---|
| Engine against brute-force pair enumeration | M ≤ 10, all machines, exact ✓ |
| Engine against Build 413's exact C₅ and N_eff | 84/84 each ✓ |
| Kernel × squared-tilt ancestor law against the engine | 318/318 exact ✓ |
| Negative control: kernel bit 3j − 1 | changes 16 to 27,264 entries, so the 2^(3j) modulus is sharp ✓ |
| Positive control B32P | no sibling collisions ever; diagonal-dominated; N_eff < 11; 0 growth steps certified ✓ |
| Mean-field closure | exactly 729/500 at every tested resolution ✓ |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** (`raw/harness.txt`) ✓ |
| `namescan411.py build414.md` | **NAME SCAN CLEAN**, 0 hits (`raw/namescan.txt`) ✓ |

## Status ledger

| Statement | Tag |
|---|---|
| Siblings land on opposite branches; z′₁ − z′₀ = (9h + 1)/2 (3-branch) or (9h − 1)/2 (7-branch) on B₃,₂ | PROVED + 65,536 checks per machine |
| The recap's "always odd" holds on the 3-branch only; on the 7-branch the gap is ≡ 0 mod 4 and ≡ 0 mod 32 iff d ≡ 7 mod 8 | PROVED |
| Δ₅(m, 1) = −1 for m − 1 ≢ 7 mod 8 (B₃,₂, B₅,₂) and for all m (B32P); resonance values +22.0, +12.8, +16.1 at m = 8, 16, 24 | PROVED / exact |
| Π_m(1)·N_eff(m) = 4/5; j = 1 net ∈ [−4/5, 124/5] | PROVED |
| j-step kernel depends exactly on u mod 2^(3j) (sharp) and h mod 2^(5+3j) | PROVED + exhaustive / COMPUTER-ASSISTED sharpness |
| Full-phase-period uniform-ancestor excess: +1 (j = 1), 0 (j = 2, 3) | COMPUTER-ASSISTED (exact) |
| Δ₅(m, j) = kernel × squared-tilt ancestor law mod 2^(3j) | PROVED + 318/318 exact |
| C₅ = 31/N_eff + Σ_j Π(j)Δ₅(j): 84/84 exact | PROVED + COMPUTER-ASSISTED |
| The 0.74 lives in ages ≥ 13 (−7.55 of −7.98); young ages net ≈ 0 or positive | MEASURED (exact) |
| Significance of the 0.74 as a systematic effect | HEURISTIC: not established |
| \|Δ₅\| decays ×0.67 per age; net per age stays O(1); N_eff·Σ Π\|Δ₅\| ≤ 102 for m ≤ 28 | MEASURED |
| ρ = ¼ step law 5/16 + (15/64)(4p₀ − p₃) and the phase-free landing tables | PROVED + 168/168 exact |
| Sharp growth threshold δ\* = 0.075166 (B₃,₂, B₅,₂), 0.1043 (B32P) | PROVED |
| Growth certified step by step on only 4/27 and 5/27 steps; actual growth at every step n ≥ 7 | MEASURED |
| Uniform residues are an exact fixed point of the tilted transfer (mean-field = 729/500) | PROVED |
| ×1.5 is a finite-ball surge; the long-run rate is 729/500 | HEURISTIC (fair-coin cascade model) |
| **N_eff(m) → ∞ on B₃,₂** | **OPEN** |
| **Per-age bound N_eff·Π_m(j)·\|Δ₅(m, j)\| ≤ B for ancient j** | **OPEN, and this is the wall** |

## The exact remaining Lock 5 target after Round 3

Write Ω(m) := N_eff(m)·Σ_j Π_m(j)Δ₅(m, j). Then exactly

> **C₅(π_m) = (31 + Ω(m))/N_eff(m),**

so Lock 5 follows from **31 + Ω(m) ≤ (9/1000)·N_eff(m) for all m ≥ m₀**.

Here's what's now nailed down and what isn't:

1. **Young ages (j ≤ 4) are exact and finite.** Each is the squared-tilt ancestor law mod 2^(3j), read through an explicit kernel (P0.3). The j = 1 term is boxed into [−4/5, 124/5] (PROVED). For each fixed j, the term is bounded by 32·N_eff·Π_m(j).
2. **Ancient ages are the wall.** The data says each age contributes O(1) ball units, because |Δ₅| decays at the same ×0.67 at which the pair mass grows. A sufficient, clean statement:

   > **(Age bound)** N_eff(m)·Π_m(j)·|Δ₅(m, j)| ≤ B for all m, j.

   That gives |Ω(m)| ≤ B·m. Then Lock 5 needs only N_eff(m) ≥ (1000/9)(31 + B·m). Any exponential growth of N_eff does that.
3. **The diagonal half needs N_eff → ∞ (or ≥ c·λ^m).** That can't be done step by step through TV₃ of the squared-tilt landing law. That law is too lumpy and passes δ\* only 4/27 times. It needs a multi-step or averaged argument. The fair-coin cascade says the target rate is 729/500, with B₃,₂ currently running well ahead.

**What I'd weld next.** The age bound is a statement about how well the squared-tilt ancestor law at depth m − j equidistributes against a kernel on 2^(3j) residues whose full-period average is 0. That's the same resolution-versus-balls race Build 413 hit with k, now pointing at the *ancestors*. So the natural Round 4 is to measure the age-j kernel's own spectrum, the way 413 did for A_k: how much of it the squared-tilt law can actually see. If the kernel's energy sits in a few residue directions that fade with j, the age bound becomes a C₅-type collision bound on the ancestors at the squared tilt.
