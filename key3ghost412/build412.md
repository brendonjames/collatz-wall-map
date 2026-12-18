# Build 412: Key 3.0 (Round 1). We cut the free-desert cone out cleanly, and the bulk still doesn't contract. The cone was never B₃,₂'s problem: it sits at its uniform share 4⁻ᵏ to three digits. It's B32P's entire disease, though. The cone inequality B₃,₂ needs, π(F₄) < 3.3 × 4⁻⁴, already holds with about 3x room. Lock 5 now hangs on the bulk alone

Folder: `key3ghost412/` (`scripts/`, `raw/`, this file). Machines, coin rule, tilt (ρ = ½) and notation are exactly those of `walshfive407` and `mirrorodd373`: B₃,₂ (`B32`), B32P, B₅,₂ (`B52`). A depth-n node with image z has coin c = (3 − z) mod 4. Its children are t = c and c + 4, with weight ρ^S₂(t), and the next image is step(z + tPⁿ). The landing point is y = z + cPⁿ, and b = bits 2–4 of y. ν_n is the M-weighted law of b. The sharp bar is TV₃(ν_n, U₈) < 1/18 (1/12 on B32P), from Build 407.

**Read-only dependencies used:** `walshfive407/` (`tree407.c` compiled into scratch, `treeio407.py` imported), `harness294/` (self-test), `reposync411/scripts/namescan411.py`, and the Key 2.0 verdicts from `key2audit400/`. Nothing outside `key3ghost412/` was modified.

## Scripts

| Script | What it does |
|---|---|
| `lib412.py` | Machines and the exact k-step landing operator N_k(h): an 8 × 2^(2+3k) integer matrix with scale 2^(3k−1). Also the free set F_k, the ghost cylinders G_k, and a reader for the engine's accumulators. |
| `e2_desertmass412.c` | Full tree to depth 28 (2²⁹ − 1 nodes, about 12 s per machine on 4 cores). At every node it records, as exact integers bucketed by tilt exponent: the residue mass mod 2¹⁴, F_k and G_k membership for k ≤ 8, and the node's own k-step landing vector, built bottom-up. From those it accumulates the cone/bulk split, the pointwise TV, and the free-child identity. |
| `p0_landing412.py` | P0.1: exact transfer identities against `tree407.c` and against this build's engine. P0.1b: uniform in gives uniform out. P0.2: the free set against the ghost balls. |
| `e1_point412.c` + `run_e1_point412.sh` | E1: exhaustive scan of every residue mod 2^(2+3k), k = 1..8 (2²⁶ residues at k = 8). Computes pointwise landing TV, column masses, and the deviation constant Λ_k(B) over 254 bucket sets. Integers only. |
| `e1_pointtab412.py` | Tabulates that scan as exact fractions. |
| `e1_twonorm412.py` | E1.1: the exact sharp two-number frontier δ*(ε) for k = 1..4 at every depth phase, with the tree's actual (ε_n, δ_n) placed against it. |
| `e2_desert412.py` | E2 + E1.2: free-desert share, the identities, and the bulk/cone split of the real landing law. |
| `key3_round1.py --verify` | E3: 27 exact checks, including the 5-lock scoreboard. |

**Raw:** `P0.txt/.json`, `E1_point_raw.txt`, `E1_point.txt/.json`, `E1_twonorm.txt/.json`, `E2.txt/.json`, `key3_verify.txt` (**27/27**), `harness.txt` (**SELFTEST PASSED**).

**Regenerating the scratch data:**
- `gcc -O3 -fopenmp e2_desertmass412.c -o /tmp/k412/e2`, then `/tmp/k412/e2 B32 /tmp/k412/A_B32.bin` (likewise for B32P and B52).
- `tree407.c` from `walshfive407` builds the same way into `/tmp/w407/C_<mach>.bin`.

---

## The short version

Brendon, here's how the round went.

1. **The landing operator is exact (P0.1, PROVED + 1,029 exact identities, 0 mismatches).**
   - N_k(h) maps π_(n−k+1) mod 2^(2+3k) straight onto the unnormalized 8-bucket vector ν̃_n.
   - It reproduces `tree407.c`'s counts exactly (k = 1..3, 243 vector identities), this build's own engine (k = 1..4, 660 identities), and an independent pure-Python tree (126 identities).
   - Uniform in gives exactly uniform out. The mean column mass is m(U) = (27/32)^(k−1) · 9/16 exactly, at every phase.

2. **Your free-desert set is real, phase-free, and bigger than the ghosts (P0.2, PROVED).**
   - The zero-coin path never touches Pⁿ, so F_k doesn't depend on the phase at all.
   - |F_k mod 2^(2+3k)| = 2^(2+k), which is density exactly 4⁻ᵏ, as you said.
   - It splits into **2^(k−1)** cylinders mod 2^(3k−1). That's one fewer factor of 2 than "2^k branches", because the last step's L/l letter isn't chosen yet.
   - The two ghosts own 2 of those cylinders. The other 2^(k−1) − 2 "switched words" (LlLl…) each carry a full-weight free path, exactly like the ghosts. So excising the ghost balls alone leaves Λ almost untouched: at k = 6, Λ = 11.61 with them and 11.61 without.

3. **Excising F_k does *not* make the bulk contract (E1, COMPUTER-ASSISTED, exhaustive to k = 8).** It fails in three independent ways:
   - **Pointwise.** At least 99.57% of all residues, bulk included, have their own k-step landing law at TV ≥ 1/18, for every k ≤ 8. For k ≤ 3 this is PROVED by counting: one residue fans out to at most 2^(k−1) ≤ 4 of the 8 buckets.
   - **Linearly.** The deviation constant Λ_k(not F_k) runs 0.89, 2.11, 4.37, 6.84, 7.06, 10.85, 10.98, 9.71 on B₃,₂ (k = 1..8). It is above 1 for every k ≥ 2.
   - **The mass hogs aren't just F_k.** The heavy columns (M_u ≥ 2·m(U)) fill **about 9–11% of residues at every k ≥ 2**, not 4⁻ᵏ. They're near-free shells: one or two cheap coins, then free. Excise that whole 10% and Λ still sits at 1.6–2.0.

4. **The exact two-number certificate never closes on the tree (E1.1, exact LP).**
   - At k = 4 the cone side is fine: the sharp frontier allows π(F₄) up to **ε\*₄ = 2888/223463 ≈ 0.0129 = 3.31 × 4⁻⁴**, and the tree carries π(F₄) ≈ 1.0 × 4⁻⁴.
   - The bulk side is what fails. The sharp frontier needs a 14-bit bulk deviation δ ≤ 0.021, but the tree has δ = 0.26 at n = 28.
   - That gives 0 certified tree points out of 330 (k = 1..4, three machines).
   - δ shrinks about ×0.85 per level, so at that rate it would cross around n ≈ 43 (HEURISTIC).

5. **On the real tree the cone is invisible on B₃,₂ and is everything on B32P (E2 + E1.2, MEASURED, exact rationals).**
   - B₃,₂: π₂₈(F_k)/4⁻ᵏ = 0.999, 1.006, 0.998, 1.002, 1.050 (k = 1..5). The cone **starves to exactly uniform**, and B₅,₂ does the same.
   - Removing the cone changes TV₃ by at most 0.0018 (k ≥ 5, n ≥ 20). B₃,₂'s deviation lives in the bulk.
   - B32P: the 7-cylinder freezes at 0.284 of the tree for every k, so π(F₈)/4⁻⁸ ≈ 18,600. Its M-weighted cone mass is 0.82–0.85.
   - Excise that cone and B32P's bulk landing law drops to TV₃ = 0.082, 0.060, 0.035, 0.022 (n = 25..28, k = 8), **under its 1/12 bar**, while the full law sits at 0.35–0.40.

6. **The exact survivor identity (E2, PROVED + 3 × 17,640 integer checks).**
   - Every node in F_k has exactly one all-zero-coin descendant at depth n + k, with the *same* tilt.
   - So π_(n+k)(survivors) = π_n(F_k) · Z_n/Z_(n+k), where Z is the total tilted mass.
   - On B₃,₂, Z_n/Z_(n+k) tracks (32/27)ᵏ to within 1%. So the survivors carry about (8/27)ᵏ of the mass at uniform cone share.
   - There is no extra 2ᵏ in this, because each node has only one free path.

**The verdict.** Excising the free-desert set did not make the bulk contract. The single cone inequality Key 3.0 needs is

> **W_(n−k+1)(F_k) < (1/18 − β_n) / (7/8 − β_n),  where β_n = TV₃(bulk part of ν_n)**  (PROVED sufficient).

In operator form at k = 4, it reads **π_(n−3)(F₄) < ε\*₄ ≈ 0.0129** (exact sharp, at zero bulk deviation).

- B₃,₂ satisfies it with room: W/ε\* ≤ 0.40 at k = 4 and ≤ 0.15 at k = 5, for every n ≥ 20.
- B32P breaks it by 9–800×. **That's exactly where Lock 4 lives.**
- It isn't the last gate, though. No inequality on cone mass alone can force TV₃ < 1/18, because a point mass on almost any bulk residue already breaks the bar (PROVED at k ≤ 4 by exhaustion, ≥ 99.57% of residues to k = 8).

What actually stands between Key 3.0 and Lock 5 is the **bulk inequality β_n = TV₃(ν_n^bulk) < 1/18 for all n ≥ n₀**. On the data it holds from n = 13. It is still OPEN.

---

## P0.1 The exact k-step landing operator (`raw/P0.txt`)

**Definition.** Fix k and a depth m = n − k + 1, with phase h = P^m mod 2^(2+3k). For a residue u, follow the 2^(k−1) paths of k − 1 steps (children t = c, c + 4, tilt 2^−S₂(t)). At depth n, land at y = z + c·P^n with weight 2^−S₂(c), and drop the weight into bucket b = (y >> 2) & 7. Then N_k(h)[b][u] is the total weight, scaled by 2^(3k−1) so that it's an integer.

The modulus is exactly right: each step eats 3 bits, and the landing reads 5. So 5 + 3(k − 1) = 2 + 3k input bits determine everything.

| check | count | mismatches |
|---|---|---|
| N_k · π_(n−k+1) = ν̃_n against `walshfive407/tree407.c` counts (k = 1..3, n ≤ 27, mod 2¹¹) | 3 × 81 | **0** |
| same, against this build's engine (k = 1..4, n ≤ 28, mod 2¹⁴) | 3 × 110 | **0** |
| node-level bottom-up landing vectors, aggregated, against the operator | 3 × 110 | **0** |
| independent pure-Python tree to depth 14 (`key3_round1.py` V02) | 126 | **0** |

**P0.1b (PROVED per phase, exhaustive).** Every column-sum vector Σ_u N_k(h)[b][u] is constant in b, for k = 1..5 and all 29 depth phases on all three machines. So uniform in gives uniform out, and m(U) = 9/16, 243/512, 6561/16384, … = (27/32)^(k−1)·9/16 exactly. Writing a_u = N[:, u] − (M_u/8)·𝟙 for the zero-sum part of column u, this means **TV₃(ν) = ½|Σ_u π(u) a_u|₁ / Σ_u π(u) M_u**, with Σ_u a_u = 0. That's the whole game in one line.

## P0.2 Ghost balls against the free-desert set (`raw/P0.txt`, `raw/E1_point.txt`)

**The set (PROVED).**
- F_k = {u : u, step(u), …, step^(k−1)(u) are all ≡ 3 mod 4}.
- The t = 0 path never adds h, so **F_k is phase-free**.
- Mod 2^(3k−1) it is exactly 2^(k−1) single residues (cylinders); mod 2^(2+3k) it is 2^(2+k) residues. Both are checked for k ≤ 6 on all three machines.
- Each step has two free letters (L on y ≡ 3 mod 8, l on y ≡ 7 mod 8). The k-th step's letter isn't read until step k + 1, which is why the count is 2^(k−1) and not 2ᵏ.
- The ghost cylinders G_k (−5, −9 on B₃,₂; 7, −5 on B32P; −5/17, −1/17 on B₅,₂) are 2 of these cylinders for k ≥ 2.

**(a) Ghost-ball excision alone (PROVED + measured).**
- Every u ∈ F_k, ghost or switched word, carries a single path of tilt exactly 1 (check V04: L_u[b] ≥ 2^(3k−1) in one bucket).
- The switched words are just as free as the ghosts, and at k ≥ 3 there are 2^(k−1) − 2 of them.
- Measured: cutting out the ghost balls lowers Λ_k by about 1 at k ≤ 3 (all of F_k is ghost there), and from k = 4 on it barely moves it (B₃,₂, worst over phases).

| k | Λ all | Λ not-ghost | Λ not-F_k | Λ not-heavy (M ≥ 2m(U)) | max M/m(U) all | max M/m(U) off F_k | heavy density |
|---|---|---|---|---|---|---|---|
| 1 | 1.778 | 0.889 | 0.889 | 1.778 | 1.778 | 0.889 | 0 |
| 2 | 3.160 | 2.107 | 2.107 | 1.580 | 3.160 | 2.107 | 0.094 |
| 3 | 5.150 | 4.370 | 4.370 | 1.990 | 5.150 | 4.370 | 0.109 |
| 4 | 7.122 | 6.844 | 6.844 | 1.991 | 7.307 | 7.029 | 0.100 |
| 5 | 8.550 | 8.468 | 7.057 | 1.997 | 9.811 | 8.810 | 0.105 |
| 6 | 11.606 | 11.606 | 10.848 | 1.957 | 13.747 | 11.960 | 0.106 |
| 7 | 11.730 | 11.730 | 10.981 | 1.797 | 18.970 | 16.737 | 0.108 |
| 8 | 11.695 | 11.642 | 9.707 | 1.574 | 20.663 | 18.825 | 0.106 |

Here Λ_k(B) := max over u, v ∉ B of ½|a_u − a_v|₁ / m(U). It is the exact worst-case TV₃ output per unit of input deviation, computed over the 254 bucket sets. The scan covers k ≤ 7 at depth phases 0, 5, 13, 20, 28, and k = 8 at phase 0. B32P and B₅,₂ look the same (`raw/E1_point.txt`).

**(b) Full cone excision (MEASURED).** Cutting all of F_k barely helps either.
- The heaviest columns *outside* F_k are almost as heavy as the ones inside: 18.8 against 20.7 at k = 8.
- The hogs are the low-coin shells: residues whose cheapest path pays one or two small coins and then goes free.
- Thresholding by mass (cut every u with M_u ≥ 2·m(U)) does tame Λ to about 2. But that "cone" is about **10% of all residues at every k**, not 4⁻ᵏ. You can't excise it for free.

## E1. The two-norm contraction test

### E1.0 Pointwise: no bulk residue scrambles (COMPUTER-ASSISTED, exhaustive to 2²⁶ residues)

The supremum of TV₃(ν) over laws supported on a set is the worst *point mass* in that set. TV₃ = ½|Aπ|₁/(Mπ) is a ratio of a convex function to a linear one, so the supremum sits on a vertex. So "the bulk contracts in sup-norm" means exactly "every bulk residue's own landing law is within 1/18 of U₈".

| k | share of residues with pointwise TV ≥ 1/18 (B₃,₂ / B32P / B₅,₂) | M-weighted mean pointwise TV (B₃,₂) | worst bulk pointwise TV |
|---|---|---|---|
| 1–3 | 1 / 1 / 1 (PROVED: ≤ 2^(k−1) atoms in 8 buckets) | 0.875 → 0.66 | 0.75–0.875 |
| 4 | 1 / 1 / 1 | 0.45–0.60 | 0.80 |
| 6 | 1 / 1 / 1 | 0.26–0.41 | 0.76 |
| 8 | 0.9957 / 0.9987 / 0.9997 | 0.17 | 0.57 |

The effective number of paths from one residue grows only like about (9/5)^(k−1). The two children carry weights 1 : ½, so the light branch is a mild echo, not an equal partner. The mean pointwise TV falls about ×0.85 per step, so the *average* column wouldn't reach 1/18 before k ≈ 13–14 (HEURISTIC). On the tree, the 8-bucket law goes flat because of **cancellation across residues**, not because any residue scrambles on its own. That is the measure doing the work, as 407 suspected, now with a number on it.

### E1.1 The sharp two-number frontier (exact LP, `raw/E1_twonorm.txt`)

**Setup.** Take a law π on ℤ/2^(2+3k). Its cone mass is ε = π(F_k), and its bulk deviation is δ = ‖π|bulk/π(bulk) − U_bulk‖₁.

**Method.** TV₃ ≥ bar is achievable if and only if some bucket set S has max_π Σ π_u c_u ≥ 0, where c_u = 8q·L_S(u) − (q|S| + 8p)·M_u and bar = p/q. The optimal π puts the cone mass on the best cone residue and builds the bulk part greedily: it moves δ/2 of bulk mass from the lowest c to the highest. Everything is integer except one exact rational root per S. This gives the **exact** frontier δ\*(ε).

| B₃,₂, bar 1/18 | k = 1 | k = 2 | k = 3 | k = 4 |
|---|---|---|---|---|
| δ\*(0), the largest bulk deviation that is safe with an empty cone | 0.0926 | 0.0465–0.0469 | 0.0275–0.0386 | 0.0214–0.0351 |
| ε\*(δ = 0), the largest cone mass that is safe with a perfectly uniform bulk | 0.0275 | 0.0186–0.0219 | 0.0150–0.0206 | **0.0129**–0.0180 |
| ε\*(0) / 4⁻ᵏ | 0.11 | 0.30–0.35 | 0.96–1.32 | **3.31**–4.60 |
| tree ε_n / 4⁻ᵏ (n ≥ 20) | 0.99–1.01 | 0.98–1.03 | 0.94–1.04 | 0.88–1.14 |
| tree δ_n at n = 28 | 0.0072 | 0.028 | 0.087 | 0.265 |
| certified tree points | 0/29 | 0/28 | 0/27 | 0/26 |

Ranges run over the 29 − k + 1 depth phases. B₅,₂ is the same to two digits, with ε\*₄ ≥ 0.0127. On B32P (bar 1/12) the cone mass is 0.26–0.45, against ε\* ≤ 0.042: 0/110 certified.

**Two things to read off this table:**
1. **k = 3 is where the frontier first reaches the uniform cone share (0.96–1.32 × 4⁻³), and at k = 4 a uniform-share cone fits with about 3.3x room.** The worst phase gives ε\*₄ = **2888/223463** (exact). The cone half of the certificate is already won.
2. **The bulk half is not.** At k = 4 the frontier wants the 14-bit bulk deviation under about 0.021, and the tree has 0.265 at n = 28. That falls about ×0.85 per level over n = 18..28 (fit, MEASURED), so it would cross after roughly 15 more levels (n ≈ 43, HEURISTIC). And the frontier is a worst-case statement over all 14-bit laws, which is exactly the "three bits up per level" climb 407 hit. Excising the cone doesn't buy those bits back.

### E1.2 Bulk/cone split of the real landing law (`raw/E2.txt`, exact rationals)

**The split.** Split the depth-(n − k + 1) nodes into the cone (in F_k) and the bulk, and push each part forward k − 1 steps. Then ν_n = (1 − W)·ν^bulk + W·ν^cone, where W is the M-weighted cone mass.

**Sharp cone bar given the bulk (PROVED).** Let ε\*(ν^bulk) be the largest W for which *every* cone law keeps TV₃ < bar:

  ε\* = min over S of (bar − d_S)/(1 − |S|/8 − d_S),  with d_S = ν^bulk(S) − |S|/8.

Each term decreases in d_S, so ε\* ≥ (bar − β)/(7/8 − β), where β = TV₃(ν^bulk). This was checked on all 318 levels where β < bar (V21).

| machine, k | W at n = 28 (× 4⁻ᵏ) | max W/ε\* over n ≥ 20 | cone inequality holds from | \|TV₃(bulk) − TV₃(all)\|, n ≥ 20 |
|---|---|---|---|---|
| B₃,₂, k = 4 | 0.0199 (5.1×) | **0.40** | n = 14 | ≤ 0.0017 |
| B₃,₂, k = 5 | 0.0067 (6.9×) | 0.15 | n = 14 | ≤ 0.0018 |
| B₃,₂, k = 8 | 0.00007 | 0.0017 | n = 13 | ≤ 0.00002 |
| B₅,₂, k = 4 | 0.0215 (5.5×) | 0.37 | n = 14 | ≤ 0.0026 |
| B32P, k = 4 | 0.703 | 20 to ∞ | never | bulk 0.06–0.22, all 0.33–0.45 |
| B32P, k = 8 | 0.836 | 9.4 to ∞ | never | **bulk 0.022 at n = 28, under 1/12** |

The M-weighted W is about 5 times the plain π(F_k), because free columns are heavy: a free residue pays nothing on its first child. Even so, B₃,₂'s cone is a rounding error.

So on B₃,₂ and B₅,₂, the ghost-excised bulk *is* the whole landing law, and whether it contracts is exactly Lock 5's original question. On B32P the cone *is* the disease, and cutting it out cures the bulk.

## E2. Why π_n(F_k) starves on B₃,₂ and hoards on B32P (`raw/E2.txt`)

**The free-desert share, π_n(F_k)/4⁻ᵏ (MEASURED, exact rationals; 1 = uniform):**

| n | B₃,₂ k = 1..5 | B₅,₂ k = 1..5 | B32P k = 1..8 |
|---|---|---|---|
| 20 | 0.990, 0.977, 0.974, 0.914, 0.837 | 1.001, 1.016, 0.991, 1.047, 1.130 | 1.78, 4.58, 17.5, 69.4, 277, 1108, 4432, 17726 |
| 24 | 1.008, 1.004, 1.035, 0.953, 1.064 | 0.999, 0.986, 0.995, 0.922, 0.990 | 1.65, 4.59, 17.3, 68.3, 273, 1091, 4365, 17459 |
| 28 | **0.999, 1.006, 0.998, 1.002, 1.050** | 0.998, 1.001, 1.014, 1.032, 1.016 | 1.79, 4.85, 18.4, 72.8, 291, 1164, 4655, 18619 |

For k = 6..8 on B₃,₂ the ratio is noisy (0.5–1.2), because 2²⁸ leaves can't resolve a 4⁻⁸ cylinder well. The 7-cylinder holds 0.2841 of B32P's tree at every k ≥ 4 (n = 28). The negative ghosts' cylinders on B₃,₂ hold 0.2497, 0.0629, 0.0078, 0.0009, 0.0001, which is their uniform 2-cylinder share.

**Your "watch carefully" question, answered exactly.**
- **One-step free-child identity (PROVED by construction; 3 × 17,640 integer identities checked, 0 failures).** For every n, k ≥ 2 and every tilt exponent w: #{depth-n nodes in F_k with tilt w} = #{depth-(n + 1) nodes reached by a t = 0 edge, lying in F_(k−1), with tilt w}. A t = 0 step costs 0 bits, so the tilt is carried over exactly.
- **Iterated k times.** The unnormalized free survivors at depth n + k weigh exactly π̃_n(F_k). Normalized:

  **π_(n+k)(free survivors of F_k) = π_n(F_k) · Z_n / Z_(n+k),**  with Z_(n+1)/Z_n = ⟨π_n, M₁⟩.

- On B₃,₂, Z₂₀/Z₂₀₊ₖ = 1.1874, 1.4010, 1.6581, …, 3.8810 against (32/27)ᵏ = 1.1852, 1.4047, 1.6648, …, 3.8930: within 1%. So the survivors carry about **(8/27)ᵏ × (π_n(F_k)/4⁻ᵏ)**.
- There is no extra 2ᵏ: each node has exactly one free path, not 2ᵏ.
- On B32P the boost is 0.95–1.05. The normalizer stops shrinking because most of the mass already sits on weight-1 free paths.

**Why B₃,₂ starves to uniform (HEURISTIC, consistent with all of the above).** On the positive tree, landing in F_k means that the actual integer z_n relays k more steps without adding a higher digit. The only places that can do that forever are the 2-adic points of F_∞, and on B₃,₂ those are negative or non-integer (Key 2.0's C3: the ghosts cost 3n − 1 bits). So F_k is visited only at the rate the low bits of z_n allow, and that rate is 4⁻ᵏ, measured to within 0.6% at n = 28 for k ≤ 4. On B32P, the integer 7 itself sits in F_∞, so its cylinder keeps 28% of the tree forever.

---

## E3. The 5-lock scoreboard (`raw/key3_verify.txt`: **27/27**)

| Lock | What a key must say | Key 3.0 (Round 1) | How |
|---|---|---|---|
| 1 (C1, 4/2) | bounded | ✅ | Key 2.0 carry tax τ\* = 1 forever, re-checked (4ᵏ digits in {0,1}, k ≤ 300) |
| 2 (C2, TWIN98, full 3/2) | bounded | ✅ | Every z ≥ 4 strictly increases (z₀ ≤ 3000, 100 steps), so tax bounded; kept from Key 2.0 |
| 3 (C3, ghosts −5, −9) | unbounded | ✅ | Tax 3m − 1 (Key 2.0). The cone detector agrees: the ghost cylinders hold only the uniform share on the positive tree |
| 4 (C4, B32P, B₅, 5x+1) | bounded | ✅ | Tax 2 (Key 2.0). New: the cone detector independently flags B32P, with a frozen 0.284 hoard and W/ε\* ≥ 9 |
| 5 (B₃,₂: TV₃ < 1/18 for all n ≥ n₀) | prove it | ❌ reduced, not cleared | Cone inequality holds with 3x room; the bulk inequality is OPEN |

The verifier recomputes the operator facts from scratch (V01–V07, V13, V23–V26) and reads this build's exact JSON for the rest. It needs about 1.3 s once `raw/` is present.

## Controls (`raw/key3_verify.txt`, `raw/harness.txt`)

| control | result |
|---|---|
| Independent engines | `tree407.c`, `e2_desertmass412.c` and a pure-Python tree all agree: 1,029 vector identities, 0 mismatches ✓ |
| Positive control B32P | The cone split catches it: W ≈ 0.84 against ε\* ≤ 0.09, and the excised bulk drops below 1/12 ✓ |
| Negative control (ghost-only excision) | Changes Λ by about 1 at most (0 at k = 6–7) and leaves the switched free words alive, as predicted ✓ |
| Counting floor | k ≤ 3 columns have ≤ 2^(k−1) atoms, so pointwise TV ≥ ½ (exact) ✓ |
| Closed-form cone bar | ε\* ≥ (bar − β)/(7/8 − β) on 318 of 318 eligible levels ✓ |
| Data floor | TV₃(ν_n) < 1/18 for n = 13..28 on B₃,₂ (407 had up to 27; n = 28 gives 0.0013) ✓ |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** ✓ |
| `namescan411.py build412.md` | **NAME SCAN CLEAN** (0 hits) ✓ |

---

## Status ledger

| Statement | Tag |
|---|---|
| N_k(h) is the exact k-step landing pushforward; uniform → uniform; m(U) = (27/32)^(k−1)·9/16 | PROVED + 1,029 exact identities |
| F_k is phase-free, has density 4⁻ᵏ, has 2^(k−1) cylinders mod 2^(3k−1), and every member has a tilt-1 path | PROVED |
| Ghost-ball excision leaves 2^(k−1) − 2 equally free switched cylinders | PROVED |
| Pointwise landing TV ≥ 1/18 on every residue for k ≤ 4 (≥ 99.57% to k = 8) | PROVED (k ≤ 3, counting) / COMPUTER-ASSISTED (exhaustive) |
| No cone-mass bound alone implies TV₃ < 1/18 | PROVED (bulk point masses) |
| Λ_k(not F_k) > 1 for k = 2..8, reaching about 10 | COMPUTER-ASSISTED (exact integers) |
| Heavy columns fill about 10% of residues at every k; they are near-free shells, not just F_k | COMPUTER-ASSISTED |
| Exact two-number frontier; ε\*₄ = 2888/223463 ≈ 3.31 × 4⁻⁴ | PROVED (exact LP per phase) |
| 0 of 330 tree points certified at k ≤ 4; 14-bit bulk deviation 0.265 at n = 28 | MEASURED (exact) |
| The bulk deviation would cross δ\* near n ≈ 43 | HEURISTIC (fitted ×0.85/level) |
| ν_n = (1 − W)ν^bulk + W ν^cone; ε\* ≥ (bar − β)/(7/8 − β) | PROVED |
| B₃,₂, B₅,₂: π_n(F_k) ≈ 4⁻ᵏ; cone inequality holds from n = 14 (k ≥ 4) with W/ε\* ≤ 0.40 | MEASURED (exact, n ≤ 28) |
| B32P: 7-cylinder frozen at 0.284; excised bulk TV₃ < 1/12 at k = 8, n ≥ 25 | MEASURED |
| Free-child identity; π_(n+k)(survivors) = π_n(F_k)·Z_n/Z_(n+k) | PROVED + 52,920 integer checks |
| B₃,₂ survivors carry about (8/27)ᵏ | MEASURED (Z ratio within 1% of (27/32)ᵏ) |
| **TV₃(ν_n^bulk) < 1/18 for all n ≥ n₀ plus the cone inequality ⟹ TV₃ < 1/18 ⟹ Lock 5** | **PROVED implication; bulk hypothesis OPEN** |

## Audit 269 placement

| Result | Tag | Bucket | Breaks the wall? |
|---|---|---|---|
| Exact k-step landing operator; free set anatomy; survivor identity | PROVED | A | No: it sharpens the tools |
| Excising the cone does not make the bulk contract (pointwise, Λ, heavy shells) | COMPUTER-ASSISTED / PROVED | D (a no-go for "cut the cone, iterate the operator") | No |
| Sharp two-number frontier; cone half met at k = 4 | PROVED + MEASURED | A / C | No: the bulk half is the wall |
| Cone split explains B32P completely | MEASURED | C | No, but it's a clean Lock 4 detector |
| B₃,₂ cone sits at uniform share to 3 digits | MEASURED | C | No |

## What I'd weld next

1. **Stop asking the operator to contract; make the measure do it.** Every residue is bad on its own, and the 8-point law goes flat only by cancellation across residues. So the right object is a *second-moment* quantity: the pair correlation of π_n at 14 bits, seen through Σ_u Σ_v π(u)π(v)⟨a_u, a_v⟩. ⟨a_u, a_v⟩ is a fixed 2¹⁴ × 2¹⁴ kernel, and the question becomes whether π_n's 14-bit pair statistics decay. That's a quadratic form you can diagonalize once.
2. **Make the bulk bits pay for themselves.** The two-number frontier fails only because the 14-bit bulk deviation is 0.26. But the landing law only needs the bits that A actually reads. The next cut is the coarsest r < 14 such that a_u depends on u mod 2^r up to a small error. If most of the bulk's deviation lives in bits A barely sees, δ drops by an order of magnitude and k = 4 might close on the data.
3. **Use the near-free shells as the cone, not F_k.** The 10% heavy set is what actually blows up Λ. With it excised, Λ ≈ 1.6–2.0. Pair that with item 2's coarser bulk norm and see whether Λ·δ < 1/18 becomes reachable at moderate depth.
