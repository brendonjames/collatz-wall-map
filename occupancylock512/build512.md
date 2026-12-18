# Build 512: Lock 5b. Your drain recursion is exact. As integer polynomials, Z_(d+1)(F_r) = Z_d(F_(r+1)) + I_(d+1)(F_r) holds on every (d, r) of the depth-30 tree, and it telescopes into "every bit of F_r mass is a paid injection, drained down the ladder at weight 1". On B₃,₂ the injection constant stays below 4 across the whole triangle. On B32P it's 10²², from one shallow landing on the eternal cell 7. The bridge to Lock 5a is a theorem but a weak one. A profile-indexed partition closes the k = 2, 3, 4 certificates (26/26, 25/25, 24/24) and certifies no deep transition of the ghost at k = 4

Folder: `occupancylock512/` (`scripts/`, `raw/`, this file). The machines, coin rule and tilt are exactly as in 445/476/509:

- B₃,₂ = `B32`, B₅,₂ = `B52`, and the ghost control `B32P`;
- node image z, coin c = (3 − z) mod 4;
- children t = c and c + 4, child image step(z + t·P^d);
- weight x^(popcount t).

F_r is the set of images whose free run is at least r. Z_d(x; F_r) is the x-weighted count of depth-d nodes in F_r, and π_d^(x)(F_r) = Z_d(x; F_r)/Z_d(x). The squared tilt is x = ρ², with ρ = ½ or 4/7.

**Read-only deps used:** `multistepneff509/` (machine code `common509.h`, the identity, the shell certificate to reproduce), `cubemitm508/` and `hypercarry510/` (the exact ladder m_r, r ≤ 60), `horizonfree476/` and `freecarry447/` (context only), `reposync411/` (name scan), `harness294/` (selftest). Nothing outside `occupancylock512/` was written. C went into `/tmp`, and Python ran as `python3 -I -B`.

| file | what it does |
|---|---|
| `scripts/tree512.c` | Depth-30 tree, 2³¹ nodes per machine, about 25 s each. Exact integer counts, all indexed by depth d, free-run shell r (cap 40) and popcount sum S: every node, the paid-digit (t ≠ 0) nodes only, and the landing counts by z mod 2^11. Also records the least image in each shell and the largest image per depth. The 150 MB count dumps stay in `/tmp`; `/tmp/tree512 B32 /tmp/tree_B32.bin /tmp/tree_B32.txt` rebuilds one in 25 s. The min/max files are kept in `raw/tree_*_minmax.txt`. |
| `scripts/ana512.py` | P0 bridge and occupancy tables, and the E2 recursion, telescoping and injection constants, all in exact Fractions (`raw/P0.txt`, `raw/E2.txt`, `raw/ana.json`). |
| `scripts/e1_512.py` | E1 certificates for k = 1..4 with four partitions (`raw/E1.txt`, `raw/E1.json`). |
| `scripts/verify512.py` | `raw/verify.txt`. It includes a fresh pure-Python depth-14 tree. |

---

## The short version

### 1. P0: the Lock 5a → Lock 5b bridge (PROVED; checked on every node)

Here's your sandwich, made exact. A depth-d node is the d-step image z of an input Y = Σ t_j·8^j < 8^d with zero tail. That's why the phase is 9^d: step(Y) = step(t_0) + 9·(t_1 + 8t_2 + …). So:

- **Upper size.** z + 9 ≤ (9/8)^d·(Y + 9), which gives **z ≤ 9^d + 8·(9/8)^d − 9.**
- **Lower size.** If z is in F_r with r ≥ 1, then z ≡ 3 mod 4, so z ≥ 3 > 0, so **z ≥ m_r**. That's Lock 5a's least positive start with r free steps.

> **So F_r is empty at depth d, and π_d^(x)(F_r) = 0 identically for every tilt, as soon as m_r > 9^d + 8(9/8)^d − 9.** (PROVED)

The exact ladder to r = 60 gives the cutoff r_max(d) for every d ≤ 37. Checked on the tree, with 0 exceptions: every F_r image is ≥ m_r (d = 1..30, r = 1..40), every image is under the bound, and the deepest occupied shell sits under r_max(d).

| d | 3 | 9 | 15 | 21 | 27 | 30 |
|---|---|---|---|---|---|---|
| Lock 5a cutoff r_max(d) | 5 | 15 | 24 | 33 | 42 | **46** |
| deepest shell actually occupied | 2 | 6 | 8 | 11 | 12 | **14** |

**Honest reading: the bridge is right and loose by about 3×.** r_max(d) ≈ 1.58·d, because m_r ≈ 4^r runs up against a range of 9^d. The tree only places 2^d nodes in that range, though, and each lands in F_r at about 4^(−r), so the deepest shell sits near d/2. The bridge uses the *size* of the range. It doesn't use how *few* nodes there are. On B32P, m_r = 7 for every r, so the bridge gives nothing, which is exactly what should happen.

**The occupancy tables (exact rationals, d = 1..30, r = 1..12, three machines, two tilts; `raw/P0.txt`):**

| d = 30, ρ = ½ | r = 1 | 2 | 3 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|---|
| B₃,₂ | 0.233 | 0.051 | 0.015 | **0.0029** | 1.2·10⁻⁴ | 4.1·10⁻⁶ | 1.2·10⁻⁸ | 2·10⁻¹⁰ |
| B₅,₂ | 0.234 | 0.062 | 0.018 | 0.0049 | 2.0·10⁻³ | 6.2·10⁻⁷ | 2.9·10⁻⁸ | 7·10⁻¹¹ |
| **B32P** | **0.693** | **0.687** | **0.687** | **0.687** | **0.687** | **0.687** | **0.687** | **0.687** |

At ρ = 4/7, B32P sits at 0.571 flat, and B₃,₂ at 0.0034 for r = 4. **The 180×+ separator holds at d = 30 too:** 0.0029 against 0.687 is 237×.

**On B₃,₂ the squared tilt doesn't favour the deep shells at d = 30.** Divide π^(¼)(F_r) by the plain node fraction (which is 4^(−r) to within 2%) and you get 0.93, 0.82, 0.97, 0.74, 0.49, 0.27, 0.01 for r = 1, 2, 3, 4, 6, 8, 10. Deep cells are reached through paid digits more often than average, not less. So "π_d^(ρ²)(F_r) ≤ 4·4^(−r)" holds at every d ≤ 30 and r ≤ 12, on both tilts (verifier).

### 2. E2: the one-step drain recursion (PROVED; exact on 1,200/1,200 (d, r) pairs per machine)

**WRITTEN DOWN, and it's an equality, not just an inequality:**

> **Z_(d+1)(x; F_r) = 1·Z_d(x; F_(r+1)) + I_(d+1)(x; F_r),**

where I_(d+1)(x; F_r) is the x-weight of the *paid* children (t ≠ 0, so popcount ≥ 1) that land in F_r. Here's why it's exact. A node with free run ≥ r + 1 has coin c = 0, so its t = 0 child is the plain relay step, carries weight x⁰ = 1, and has free run exactly one less. A node with free run 0 has c ≠ 0, so both of its children are paid. Every child is one or the other.

- **Checked as integer polynomials in x, coefficient by coefficient:** 1,200/1,200 (d, r) pairs on B₃,₂ and on B32P (d = 0..29, r = 0..39), and 390/390 on B₅,₂ (r ≤ 12, where its 128-bit images are still exact in the low bits). A fresh pure-Python depth-14 tree agrees too.
- **Telescoped:** since the root has free run 0, unrolling the drain gives

  > **Z_d(x; F_r) = Σ_(j=0)^(d−1) I_(d−j)(x; F_(r+j)),**

  exact on 357/357 pairs (B₃,₂, B32P) and 78/78 (B₅,₂). **Every bit of F_r mass at depth d is a paid landing into F_(r+j), made j steps earlier, then slid down the ladder at weight 1.** On B₃,₂ the ladder has a top rung: I_(d−j)(F_(r+j)) = 0 once r + j > r_max(d − j), by P0.

**The injection constant (COMPUTER-ASSISTED, exact rationals).** Put c_(d+1)(r) = I_(d+1)(x; F_r) / (x·Z_d(x)·4^(−r)). That's the injection measured against "pay at least x, then hit density 4^(−r)".

| | bulk max (d = 5..29, r ≤ 10) | **max over the whole triangle (d ≤ 30, r ≤ 39)** |
|---|---|---|
| B₃,₂, ρ = ½ | 3.94 | **3.94** (at d = 27, r = 6) |
| B₃,₂, ρ = 4/7 | 6.36 | **6.36** |
| B₅,₂, ρ = ½ / 4/7 (r ≤ 12) | 16.4 / 10.2 | 16.4 / 10.2 |
| **B32P, ρ = ½** | 2.90 | **1.9·10²²** (at d = 1, r = 39) |

**That's the separator in its cleanest form.** In the bulk, B32P injects *less* than B₃,₂ does (c ≈ 0 for r ≥ 2). The ghost mass isn't injected in the bulk at all. It's injected **once**, at depth ≤ 2, onto z = 7, whose free run is infinite, so that single paid landing counts in every F_r at once. After that the weight-1 drain 7 ↦ 7 carries it forever. **The drain never empties because the ghost's top rung is infinite.** On B₃,₂, Lock 5a cuts every rung off at r_max(d), and the injection constant stays O(1) across the entire triangle.

**The telescoping bound with that constant.** Take C = 3.94 (B₃,₂, ρ = ½) and the true Z ratios, truncated at r_max:

> π_d(F_r) ≤ C·x·4^(−r)·Σ_j 4^(−j)·Z_(d−j−1)/Z_d.

At d = 30 this gives 1.01, 0.25, 0.016, 9.9·10⁻⁴, 6.2·10⁻⁵, 3.9·10⁻⁶ against the true 0.23, 0.051, 0.0029, 1.2·10⁻⁴, 4.1·10⁻⁶, 1.2·10⁻⁸ (r = 1, 2, 4, 6, 8, 10). That's valid, and within 4–15× for r ≤ 8 (it loosens to 325× at r = 10). **On B32P the same formula with the bulk constant 2.90 is violated by about 10⁶ at r = 10.** You can't use a bulk constant there, because the triangle's constant is 10²².

### 3. E1: two-level and profile-indexed certificates for N_eff(d+k)/N_eff(d) > 1 (COMPUTER-ASSISTED)

The identity from 509 is N_eff(d+k)/N_eff(d) = (E_(ν^ρ)[M_k(ρ)])² / E_(ν^(ρ²))[M_k(ρ²)], where ν is the tilted landing law on Z/2^(3k−1). A certificate is only allowed to see the occupancy of each cell of a partition:

> num ≥ max(Σ_B ν^ρ(B)·min_B M_k(ρ),  μ_k − TV(ν^ρ, uniform)·(max − min)),  den ≤ Σ_B ν^(ρ²)(B)·max_B M_k(ρ²).

Landing counts are exact integers. The weighted sums are doubles, and a certificate has to clear a 10⁻⁹ margin. Transitions use d ≥ 1 and d + k ≤ 28, as in 509. The identity matched the true N_eff ratio on every transition, with 0 mismatches. There were **0 false certifications** anywhere.

| B₃,₂ certified / transitions | k = 1 | k = 2 | k = 3 | k = 4 |
|---|---|---|---|---|
| shell (509's free-run shells), ρ = ½ | 21/27 | 1/26 | 0/25 | 0/24 |
| **two-level shell tuple** (r₀, r_L, r_R), ρ = ½ | 21/27 | **13/26** | **5/25** | 0/24 |
| **8-cell profile** (equal-count buckets of M_k(u; ρ²)), ρ = ½ | 27/27 | **25/26** | **17/25** | 5/24 |
| **32-cell profile**, ρ = ½ | 27/27 | **26/26** | **25/25** | **24/24** |
| shell, ρ = 4/7 | 25/27 | 13/26 | 2/25 | 0/24 |
| two-level, ρ = 4/7 | 25/27 | 19/26 | 9/25 | 1/24 |
| **8-cell profile, ρ = 4/7** | 27/27 | **26/26** | **25/25** | **21/24** |
| 32-cell profile, ρ = 4/7 | 27/27 | 26/26 | 25/25 | 24/24 |

B₅,₂ follows the same pattern: the 8-cell profile at ρ = 4/7 gets 26/26, 24/25, 19/24, and the 32-cell gets everything.

- **The regression holds:** the shell row reproduces 509 exactly (21/27, 25/27, 13/26).
- **Your two-level weld does what you said.** Splitting the coarse shell S₀ by the children's shells pulls the 1-step-delayed F jumpers out of the instant payers. That takes k = 2 from 1 → 13 (½) and 13 → 19 (4/7), and k = 3 from 0 → 5 and 2 → 9. It doesn't close, though. With 8 to 32 cells it still mixes too much at k = 4.
- **The profile partition closes.** With 32 equal-count cells of the exact k-step coin-cost profile, every transition at every k ≤ 4 and both tilts is certified. Even 8 cells close k = 2, 3 at ρ = 4/7.

**The lethal control (B32P) is where the partitions separate:**

| B32P deep (d ≥ 6) certifications | k = 1 | k = 2 | k = 3 | k = 4 |
|---|---|---|---|---|
| shell / two-level (both tilts) | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| 8-cell profile, ½ / 4/7 | 14 / 22 | **0 / 0** | **0 / 0** | **0 / 0** |
| 32-cell profile, ½ / 4/7 | 14 / 22 | 15 / 21 | 0 / 10 | **0 / 0** |

These aren't *false* certifications. B32P's N_eff really does creep up deep in the tree (19 of its 27 k = 1 transitions grow at ½, and all 27 at 4/7). It's just that a fine enough partition can see that genuine creep. So here's the honest scoreboard against your target ("close 26/26 or 25/25 while certifying nothing deep on the ghost"):

> **8-cell profile, ρ = 4/7, k = 2 and k = 3: B₃,₂ 26/26 and 25/25, B32P 0 deep. 32-cell profile, k = 4, both tilts: B₃,₂ 24/24, B32P 0 deep.** HIT.

The price is plain: the profile partition is a residue-level object. Per 509, M_k doesn't know which machine it's on. So the certificate's inputs are the 8 or 32 profile-cell occupancies at each depth, and that's what a proof would have to bound. That's the same kind of quantity as π(F_r), only finer.

---

## Status ledger

| claim | tag |
|---|---|
| z_v ≤ 9^d + 8(9/8)^d − 9; z_v ∈ F_r ⇒ z_v ≥ m_r; π_d(F_r) = 0 for r > r_max(d) | PROVED; checked d ≤ 30, r ≤ 40 |
| r_max(30) = 46 from the exact ladder; deepest occupied shell at d = 30 is 14 | COMPUTER-ASSISTED |
| π_30^(¼)(F₄): 0.0029 (B₃,₂) vs 0.687 (B32P); B32P flat in r = 4..12 to 0.1% (r = 2, 3 within 11%) for d = 10..30 | COMPUTER-ASSISTED, exact rationals |
| B₃,₂: π_d^(ρ²)(F_r) ≤ 4·4^(−r) for d ≤ 30, r ≤ 12; premium over node fraction ≤ 1 at d = 30 | COMPUTER-ASSISTED |
| Drain recursion Z_(d+1)(F_r) = Z_d(F_(r+1)) + I_(d+1)(F_r) | PROVED; exact as polynomials on 1,200/1,200 × 2 + 390/390 |
| Telescoped ladder Z_d(F_r) = Σ_j I_(d−j)(F_(r+j)) | PROVED; exact on 357/357 × 2 + 78/78 |
| B₃,₂ injection constant ≤ 3.94 (½), ≤ 6.36 (4/7) over the whole triangle d ≤ 30, r ≤ 39 | COMPUTER-ASSISTED |
| B32P injection constant 1.9·10²² (one landing on 7 at d = 1) | COMPUTER-ASSISTED + PROVED mechanism |
| Shell certificate reproduces 509; two-level lifts k = 2, 3; profile (8/32 cells) closes k = 2, 3, 4 | COMPUTER-ASSISTED (doubles, 10⁻⁹ margin) |
| 0 false certifications; 0 deep B32P certs for shell / two-level (all k), 8-cell (k ≥ 2), 32-cell (k = 4) | COMPUTER-ASSISTED |
| A depth-uniform bound on the injection constant (B₃,₂) | OPEN |
| A depth-uniform bound on the profile-cell occupancies | OPEN |

---

## Where it breaks, and the next welds

- **The recursion moves the whole of Lock 5b's occupancy question onto one number: the injection constant.** If c_d(r) ≤ C uniformly in d and r, then the telescoping gives π_d(F_r) ≤ C′·4^(−r) at every depth, and 509's k = 1 certificate denominator is controlled for good. On B₃,₂, C = 3.94 across the whole d ≤ 30, r ≤ 39 triangle. On the ghost, the triangle's max sits at its corner (d = 1, r = 39), and it's astronomically large.
- **What c(r) is, mechanically:** a paid child is step(z + t·9^d) with t ∈ {c, c + 4}, and it lands in F_r when its image falls in Lock 5a's cube F_r mod 2^(3r−1). So c ≤ C says that paid landings hit the cube at most C times its density. That's a *2-adic equidistribution of the paid children against F_r*. The only way to blow it up is to land on a cell whose free run is infinite, and a positive cell with infinite free run is exactly the open Lock 5a sentence. **So the two locks really are one statement here: bounded injection on B₃,₂ ⇔ no positive eternal cell, up to the uniformity in d.**
- **The bridge would tighten if it counted nodes instead of range.** There are 2^d nodes, so the deepest shell should be near d/2, not 1.58·d. That's a second-moment question about how the 2^d images spread mod 2^(3r−1).
- **Profile partitions:** k = 4 with 32 cells is the first setting where B₃,₂ closes completely and B32P stays dark deep in the tree. A proof route would need those 32 occupancies bounded from Lock 5a data, maybe through the drain recursion applied cell by cell.
