# Build 595: welding the 1/9 borrow wave to uniform subtree entry (Lock 5b)

**Short version.** Both halves of the weld were run hard, and both came back with the same lesson: the thing that's uniform is the *mass-weighted mixture*, not every piece of it.

- **The corner side.** I split every nonzero corner by its first-switch step s0 and read the top state q = (−B_d) mod 8, exactly, over every corner to **d = 37** on both machines (2^36 − 1 nonzero corners at the deepest level, 2^37 nodes in all, 281 s and 274 s on 4 threads). The deep-first-switch tail is **PROVED** to be exponentially negligible at every depth, with an explicit bound that the exact tables respect at every d = 10..37. But the bulk strata are *not* uniformly mixed: deep bulk strata carry top-state energy near 1 at d = 37. What saves B₃,₂ is where the mass sits. Strata s0 = 1 and 2 carry **98.6%** of it at d = 37, and their energies are 3.2·10⁻⁴ and 4.3·10⁻³. On B32P the stratum s0 = 1 carries the whole mass (share 1 − 3.4·10⁻¹⁰), and its energy sits between 3.8 and 5.8 at every depth. That's the ghost w = 3, living inside s0 = 1.
- **The subtree side.** I walked every depth-e0 node of the real root-0 tree, for e0 = 4, 5 and 6, to subtree depth 30, 31 and 30 (absolute depths 34, 36 and 36). All the subtrees stitch **exactly** back onto the deepdrain568 tables, at every depth. The literal hope, that every single depth-e0 root enters both ceilings by depth 27–30, is **false**: 1 of 16 roots (e0 = 4), 6 of 32 (e0 = 5) and 8 of 64 (e0 = 6) never enter. But the **convex cut** is PROVED: the full tree's C_2 is at most the mass-weighted mean of the subtree C_2s. That mean sits under both ceilings from absolute depth 26 (e0 = 4), 27 (e0 = 5) and 28 (e0 = 6) all the way down. On B32P the ghost root z = 7 holds essentially all the ρ²-mass, and the cut fails at every depth.

No 6/7 claim. Lock 5b is still OPEN. What's left is one clean, smaller statement: **the mass-weighted mean of the shallow pieces stays under the ceiling at every depth.** Verifier: see `raw/verify.txt` (0 FAIL).

Folder: `borrowweld595/`. Read-only deps: `borrowwave567/` (the carry recursion, the energy identity and the 1/9 law), `switchreg566/` (the register formula), `carrytransducer562/` (c(1) = 2), `bibase563/` (the bi-base automaton), `deepdrain568/` (the mod-32 tables used for the stitch), `subtreedelay569/` (the walker this one is widened from, and the entry definition), `jointtilt559/`, `agebound558/`, `bootstrap556/raw/P3.json` (C*), `reposync411/`, `harness294/`. Nothing outside this folder was written. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, C was compiled and run only in `/tmp/b595_w` (deleted at the gate), and nothing was committed.

| file | what it does |
|---|---|
| `scripts/corner595.c` | The s0-stratified corner engine. Walks every switch word with the exact bi-base carry recursion in u128 and counts every (d, s0, q, S). One OpenMP task per 10-switch prefix. |
| `scripts/subtree595.c` | The cut-depth subtree walker: `subtreedelay569/scripts/entry569.c` widened to depth 34 and cost 128, with the roots' prefix costs read in. |
| `scripts/roots595.py` | Lists the 2^e0 depth-e0 nodes of the real root-0 tree, with prefix costs. |
| `scripts/p595.py` | All exact analysis. Writes `raw/A.txt`/`A.json` (corners) and `raw/B.txt`/`B.json` (subtrees). |
| `scripts/verify595.py` | Fresh-code verifier, writes `raw/verify.txt`. |
| `raw/corner_*_D37.txt.gz` | The full (d, s0, q, S) count tables, d = 2..37. |
| `raw/sub_*.txt.gz`, `raw/roots_*.txt` | Subtree walker outputs and root lists. |

---

## A1. The corner law, split by first switch (setup, PROVED pieces)

A corner of depth d is a switch word e_1 … e_(d−1). The carry runs the borrow wave B' = (9B + e + 9^s·Q)/8 with Q = (−B − e) mod 8 on B₃,₂, and B' = (9B − 3e + 9^s·Q)/8 with Q = (3e − B) mod 8 on B32P. The corner is w = Σ Q_s 8^(s−1). Its weight is x^pop(w−2) with x = ρ² = 16/49. The top state is q = (−B_d) mod 8. The first switch s0 is the first s with e_s = 1. The zero corner is left out.

Three small facts carry the whole tail argument:

1. **Before the first switch nothing happens.** B stays 0 and every Q is 0.
2. **The first switch writes a fixed digit.** On B₃,₂ it writes Q = 7, so w = 7·8^(s0−1), and pop(w − 2) = **c(s0) = 2 for s0 = 1, 3s0 − 2 after** (that's 562's c(1) = 2 correction). On B32P it writes Q = 3, which gives c(1) = 1 and c(s0) = 3s0 − 3. Checked with big integers for s0 = 1..60.
3. **After the first switch the weight is additive.** The low part of w is already ≥ 2, so subtracting 2 never borrows into the new digits: pop(w − 2) = c(s0) + Σ_(s > s0) pop(Q_s). Checked on 3,000 random digit strings per machine.

Each later step offers two children, and their digits are q and q − 1 on B₃,₂ (q and q + 3 on B32P). So the step factor x^pop + x^pop over the two children lies between fixed bounds. On B₃,₂ these are **x²(1 + x) = 0.1414 and 1 + x = 1.3265**. On B32P they are 512/2401 and 1 + x² = 1.1066.

The engine was checked against a plain Python walk at every (d, s0, q, S) for d ≤ 13, on both machines. Every depth holds exactly 2^(d−1) − 1 nonzero corners.

## A2. The deep tail is negligible at every depth (PROVED)

Put L0 for the tail width. Every corner with s0 > d − L0 weighs at most x^c(s0) times the largest step factor to the power d − 1 − s0. The whole tree weighs at least x^c(1) times the smallest step factor to the power d − 2 (follow the s0 = 1 corners). So

  **share(s0 > d − L0) ≤ Σ_(s0 > d−L0) x^c(s0) · (1 + x)^(d−1−s0) / (x² · (x²(1 + x))^(d−2)).**

The top term behaves like (x³ / (x²(1 + x)))^d = (x/(1 + x))^d = 0.246^d. That's geometric decay at every d, with an explicit constant for each L0. On B32P the same argument gives 0.0348/0.213 per step.

Against the exact tables (B₃,₂, d = 37), the bound is far from tight but always valid:

| L0 | exact tail share | bound with the exact Z_37 | all-d bound |
|---|---|---|---|
| 4 | 8.5·10⁻⁴⁰ | 1.7·10⁻³⁹ | 2.2·10⁻¹⁸ |
| 6 | 3.0·10⁻³⁸ | 2.5·10⁻³⁶ | 3.3·10⁻¹⁵ |
| 8 | 2.1·10⁻³⁵ | 3.6·10⁻³³ | 4.7·10⁻¹² |

share ≤ bound with exact Z ≤ all-d bound held at every d = 10..37, for L0 = 4, 6, 8, on both machines.

So the prompt's tail picture is right, and it's now a theorem. The x³ per step is the price of the run of 7s that the first switch writes.

## A3. The bulk is *not* uniformly mixed (COMPUTER-ASSISTED, exact)

Write E(s0 | d) = 8·Σ_q P(q | s0)² − 1. That's the two-copy excess collision of the top state inside one stratum, which by 567's identity is its character energy. Here are the depth profiles on B₃,₂:

| d | full E_d | convex bound Σ share·E(s0) | corner self-collision c_d | worst bulk stratum, s0 ≤ d − 8 |
|---|---|---|---|---|
| 16 | 6.3·10⁻² | 9.8·10⁻² | 7.6·10⁻³ | 2.87 (s0 = 8) |
| 24 | 1.3·10⁻² | 2.4·10⁻² | 1.9·10⁻³ | 0.80 (s0 = 13) |
| 32 | 3.5·10⁻³ | 7.8·10⁻³ | 4.3·10⁻⁴ | 0.49 (s0 = 23) |
| 36 | 2.7·10⁻⁴ | 8.8·10⁻⁴ | 9.6·10⁻⁵ | 1.81 (s0 = 26) |
| 37 | 6.8·10⁻⁴ | 2.4·10⁻³ | 1.5·10⁻⁴ | 0.65 (s0 = 29) |

Two things stand out:

- **The full energy E_d keeps falling**: 0.25 at d = 12, 7·10⁻⁴ at d = 37. The corner self-collision c_d keeps falling too. That's 567's reduced target, now measured to d = 37 instead of 16.
- **Individual bulk strata don't fall.** The worst stratum sits around 0.5–2.9 at every depth. A stratum s0 is a borrow wave started from one exact register, (7, …, 7, 8)_9 with s0 columns, and run d − 1 − s0 steps. Some of those single-start waves are lopsided, and depth doesn't fix that. The energy isn't even a function of the wave length alone: at wave length 4 it is 1.26 at d = 37 and 6.51 at d = 33.

So "every bulk corner mixes" is false. A weld built on a per-stratum 1/9 contraction can't work. The 1/9 law needs uniform digits, and a single-start wave doesn't have them.

## A4. Where the mass actually sits (COMPUTER-ASSISTED, exact)

The share of the stratum falls fast with s0. At d = 37 on B₃,₂:

| s0 | share | E(s0) |
|---|---|---|
| 1 | 0.5486 | 3.2·10⁻⁴ |
| 2 | 0.4372 | 4.3·10⁻³ |
| 3 | 0.0131 | 2.3·10⁻² |
| 4 | 8.8·10⁻⁴ | 3.1·10⁻³ |
| 5 | 2.1·10⁻⁴ | 5.9·10⁻² |
| 6 | 3.5·10⁻⁶ | 2.0·10⁻³ |

Strata s0 ≤ 3 carry 0.99890 of the mass at every d from 28 to 37 (0.99926 at d = 12). The stratum s0 = 1 alone carries 53–62% at every depth, and its energy tracks E_d: 0.24, 0.11, 0.015, 0.0045, 0.0018 and 3.2·10⁻⁴ at d = 12, 16, 20, 28, 32 and 37.

**The B32P contrast is total.** There s0 = 1 holds the whole mass, with share 1 − 3.4·10⁻¹⁰ at d = 37, and its energy is 5.75, 4.51, 5.53, 4.32, 5.84, 5.00 and 3.99 at d = 12, 16, …, 37. The top-digit bias of that stratum at d = 37 is 0.646 (a uniform law would be 0). The ghost corner w = 3 starts in s0 = 1 and keeps register width 1 forever, so it never feeds the wave anything to mix. Every B32P depth has E_d > 1.

## A5. The welded statement for the corner side

Put together:

  **E_d ≤ Σ_(s0 ≤ d − L0) share(s0)·E(s0 | d) + 7·share(s0 > d − L0)** (PROVED: convexity of Σ P², and 7 is the largest energy on Z/8).

The second term is PROVED to be at most 7·K(L0)·0.246^d. So **the top-state law is uniform at every depth if and only if the mass-weighted bulk energy is**, and on the data that weighted energy is carried by the two shallowest strata. The convex bound held exactly at every d = 2..37 on both machines.

The honest gap is the first term. It needs a bound on single-start borrow waves of strata 1 and 2, weighted by their exact share, at every depth. That's a two-start question, which is much smaller than "the columns mix", but it's still OPEN.

## B1. The cut-depth subtree check (setup, PROVED cut)

The relay tree is the one from 568 and 569. A node z has letter c = (3 − z) mod 4. Its two children take digit t = c or c + 4, pay popcount(t), and move to step(z + t·9^s). Cut the real root-0 tree at depth e0. Each of its 2^e0 nodes is the root of a subtree whose digit clock starts at e0. Then:

- **The pieces are literally the tree.** The depth-(e0 + m) law of the full tree is the sum of the subtree laws at depth m, with the prefix cost S0 added. I checked that exactly against deepdrain568's mod-32 tables (reduced mod 4), at every depth of every run, on both machines. Every count matched.
- **The convex cut (PROVED).** C_2 = 4·Σ P² − 1 is convex in P. So at each tilt, C_2(full) ≤ Σ_i μ_i·C_2(subtree i), where μ_i is subtree i's share of the tilted mass (ρ^S0 times its own partition sum). Checked exactly at every depth of every run.

The ceilings are 569's: C_2 at tilt ρ = 4/7 at most C* = 12016698667/625000000000 ≈ 0.01923, and C_2 at tilt ρ² at most 1/75. A root has *entered* at m* if both hold at every depth from m* to the bottom.

## B2. Does every depth-e0 root enter by 27–30? No (COMPUTER-ASSISTED)

| run | roots | walked to (relative / absolute) | entered | never | worst root (z, C_2 at tilt ρ² at the bottom) |
|---|---|---|---|---|---|
| B₃,₂, e0 = 4 | 16 | 30 / 34 | 15 | 1 | z = 6,556, 0.0442 |
| B₃,₂, e0 = 5 | 32 | 31 / 36 | 26 | 6 | z = 22,594, 0.0387 |
| B₃,₂, e0 = 6 | 64 | 30 / 36 | 56 | 8 | z = 91,849, 0.0668 |
| B32P, e0 = 4 | 16 | 30 / 34 | 14 | 2 | z = 7 (the fixed point), 0.649 |
| B32P, e0 = 5 | 32 | 30 / 35 | 29 | 3 | z = 7, 0.908 |

The roots that never enter aren't exotic. They have free run 0, and their ρ² tilted law just keeps a few heavy paths with a lopsided mod-4 split. C_2 at tilt ρ² for single roots isn't monotone in depth either: The e0 = 4 root n0111 (z = 6,556) sits at 0.032–0.034 at relative depths 26–28, dips to 0.0104 at 29 (under the ceiling) and comes back to 0.044 at 30. So **"every root by depth 27" was a property of 569's sample, not of the tree.**

## B3. The sharpest reduction: the weighted cut (COMPUTER-ASSISTED, PROVED reduction)

The cut doesn't need every root. It needs the weighted mean. On B₃,₂:

| run | mean under both ceilings at every depth from | ρ²-mass share of the failing roots, last five depths |
|---|---|---|
| e0 = 4 | absolute 26 (to 34) | 0.0002, 0.0002, 0.40, 0.08, 0.0002 |
| e0 = 5 | absolute 27 (to 36) | 0.38, 0.10, 0.03, 0.009, 0.027 |
| e0 = 6 | absolute 28 (to 36) | 0.28, 0.13, 0.03, 0.04, 0.06 |

At e0 = 5, absolute 36, the weighted mean of C_2 at tilt ρ² is 0.0019 and the full tree's C_2 is 0.00013. That's against a ceiling of 0.0133. The failing roots sometimes carry a large share of the mass (38% at one depth), and the mean still clears, because the failing roots only fail by a little.

On B32P the weighted mean of C_2 at tilt ρ² sits at 0.65–1.22 at every depth from 22 to 34. The ghost root z = 7 holds a share of the ρ²-mass that prints as 1.0000, so the cut rejects the trap outright, as it must.

**So the reduction that survives is: (H1′) at depth e0 + m follows from the μ-weighted mean of the 2^e0 subtree C_2 values being ≤ 1/75.** That is PROVED by convexity, and it's checked to hold from absolute depth 26–28 down to the bottom of every B₃,₂ run. An all-depth version needs the mean, not the worst root, to stay down. That's the same shape as the corner side.

## Where it broke

The prompt asked for a per-stratum operator bound propagated from the full register, and a "every descendant root enters by 27–30" statement. Both are false as stated, and the data shows exactly why. Single starts don't mix uniformly, on either side of the weld. Some strata, and some roots, stay lopsided at every depth we can reach. What does hold, on both sides, is a **weighted** statement: the mass sits in pieces that do mix, and the PROVED convexity cut turns that into the full-tree bound. The open piece is to bound that weighted mean at every depth, by an argument rather than a table.

## Honest tag table

| claim | status |
|---|---|
| corner tables d = 2..37, both machines, exact counts | COMPUTER-ASSISTED (Python re-walk d ≤ 13, 2^(d−1) − 1 count at every d) |
| c(s0) and additivity of the weight after the first switch | PROVED (+ big-integer check) |
| step-factor bounds x²(1 + x), 1 + x (B₃,₂); 512/2401, 1 + x² (B32P) | PROVED (enumeration of 8 residues) |
| deep-tail share ≤ K(L0)·0.246^d at every d | PROVED (+ checked against exact tables d = 10..37) |
| E_d ≤ Σ share·E(s0) (convex bound) | PROVED (+ exact check at every d) |
| bulk strata energies up to about 2.9 at d ≤ 37 (no uniform bulk mixing) | COMPUTER-ASSISTED (exact) |
| s0 ≤ 3 carries ≥ 0.9989 of the mass on B₃,₂; s0 = 1 carries all of it on B32P | COMPUTER-ASSISTED (exact) |
| E_d falls to 6.8·10⁻⁴ at d = 37 on B₃,₂; B32P E_d > 1 at every d ≥ 16 | COMPUTER-ASSISTED (exact) |
| subtrees stitch exactly onto the 568 tables | COMPUTER-ASSISTED |
| convex cut C_2(full) ≤ Σ μ_i C_2(sub_i) | PROVED (+ exact check at every depth) |
| every depth-e0 root enters by 27–30 | FALSE on the data (1/16, 6/32, 8/64 never enter) |
| weighted mean under both ceilings from absolute 26–28 to the bottom of every run | COMPUTER-ASSISTED |
| weighted mean bounded at every depth (corner side or subtree side) | OPEN |
| 6/7 | not claimed |

## Next weld

Both sides now point at the same object: a mass-weighted mean over a few shallow pieces (strata s0 = 1, 2, or the depth-e0 subtrees). The cheapest attack is to treat it as a two-copy question. Two independent weighted copies pick their pieces first, then run. The excess collision splits into a same-piece part, which is the self-collision floor and is falling, and a cross-piece part. If the cross-piece part can be priced by the 1/9 law (different pieces disagree in early columns, so they feed the wave genuinely different digits), the weighted mean would follow.
