# Build 553: the 5a ↔ 5b bridge. The height ceiling, the zero-injection wedge and the weak-5a truncation are all theorems, and the wedge is certified out to depth 46 on the 544 ladder. But the exact (e, R) matrices to depth 36 show positivity is three times too loose. The real support line is R_max(e) ≈ e/2 (a 2-bit-per-step node count), not the positivity wall at about 1.6e. B32P's ghost lives entirely in one cell, the depth-1 landing on 7, and with that cell removed B32P's matrix looks just like B₃,₂'s

Folder: `drainbridge553/` (`scripts/`, `raw/`, this file).

**Read-only deps used:** `occupancylock512/` (the tree and the drain recursion; its `tree512.c` was rebuilt into `/tmp` by the verifier and deleted), `multistepneff509/` (`common509.h`, the machine code), `injectionbound514/` (the slack-factor theorem and its archived peak 3.94), `cubemitm508/`, `hullseries511/` and `calendarzero544/` (the ladder m_R, R ≤ 72, and m₇₃ > 2^148), `reposync411/`, `harness294/`. Nothing outside `drainbridge553/` was written. C compiled and ran in `/tmp` only, Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, and nothing was committed or pushed.

| file | what it does |
|---|---|
| `scripts/tree553.c` | The exact engine: 512's tree, verbatim in its machine code, widened to depth 36 (RC = 64, popcount sums to 111), plus the TWIN98 control and an overflow flag. Exact u64 counts CNT[d][r][S] and INJ[d][r][S], min and max image per depth. 4 threads. |
| `scripts/ana553.py` | Every theorem check and table, as exact integer polynomials in x and exact Fractions at x = 1/4, 16/49 and 4/7. Writes `raw/ana.txt`, `raw/ana.json`, the per-depth checkpoints `raw/matrix/<machine>.jsonl` (one row per depth e, every c_e(R) as an exact fraction plus its float), and `raw/counts_<machine>.txt.gz` (every nonzero count, so anything here can be re-derived without rerunning C). |
| `raw/engine_<machine>.txt` | Engine logs: depth, timing, min/max images, overflow flag. |
| `scripts/verify553.py` | `raw/verify.txt`. |

**Runs.** B₃,₂ and B32P to depth 36 (2^36 = 68.7 billion leaves each, 584 s and 605 s), TWIN98 to depth 32 (21 s) and B₅,₂ to depth 21. B₅,₂'s images grow by 25 per level, and depth 21 keeps every image and every free-run step below 2^122. The engine's overflow flag is 0 on all four. The prompt asked for depth 26–28; the engine was fast enough to go to 36.

**Exactness.** The counts are integers. Every x-dependent quantity is an exact polynomial in x with integer coefficients, evaluated as a Fraction. No float enters a certificate; floats only appear next to their exact fractions for reading.

---

## 1. The height ceiling Y_max(e) (PROVED, and attained)

The tree: root image z = 0; at depth d a node z has coin c = (3 − z) mod 4, children t ∈ {c, c + 4}, child image step(z + t·9^d), weight x^popcount(t). A child is paid when t ≠ 0.

Every step on B₃,₂ satisfies step(y) ≤ (9y + 9)/8, and that bound is increasing in y. The largest digit is 7. So:

> **Y(0) = 0, Y(e) = ⌊(9(Y(e−1) + 7·9^(e−1)) + 9)/8⌋ bounds every image at depth e.** Solving the recurrence without the floor gives **Y(e) ≤ 9^e + 8(9/8)^e − 9 ≤ 2·9^e**, so C_tree = 2. (PROVED)

The other machines use the same argument with their own constants (B32P: +5; B₅,₂: 25 and +5; TWIN98: +4).

**Checked exhaustively to depth 36 on all four machines (COMPUTER-ASSISTED).** The largest image never exceeds the recurrence. And it's nearly attained: on B₃,₂ the largest image is within 10^(−4) of 9^e at every depth from 5 to 36 (it's 0.94·9^e at e = 2 and 0.993·9^e at e = 3). The extremal branch is essentially "always take the big digit".

## 2. The zero-injection wedge (PROVED + COMPUTER-ASSISTED)

**Indexing first.** 512/514's F_R is the set of images with free run ≥ R (consecutive y ≡ 3 mod 4 steps). 544's m_K is the least positive start that free-runs K steps. Those are the same index: idx(R) = R. So a positive image in F_R is ≥ m_R. I checked this against the tree directly: every depth-d node with free run exactly r has image ≥ m_r, for all d ≤ 36 and r ≤ 72.

Every tree image is a nonnegative integer, and the root's image 0 isn't free. So:

> **If m_R > Y(e), then I_e(x; F_R) = 0 for every x > 0.** (PROVED)

Let R_wall(e) be the least R with m_R > Y(e). Use the exact ladder for R ≤ 72 (R ≤ 19 recomputed here by exact class lifting, R = 20 cross-checked against 508) and 544's m₇₃ > 2^148 beyond that. That certifies the wedge **for every depth e ≤ 46**, because Y(46) = 2^145.8 < 2^148 and Y(47) = 2^149.0 is past what the ladder certifies. In particular, every depth e ≤ 46 has I_e ≡ 0 for all R ≥ 73.

| e | 1 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 | 44 | 46 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| log₂ Y(e) | 3.2 | 12.7 | 25.4 | 38.0 | 50.7 | 63.4 | 76.1 | 88.8 | 101.4 | 114.1 | 126.8 | 139.5 | 145.8 |
| R_wall(e) (certified) | 2 | 6 | 16 | 20 | 25 | 33 | 39 | 45 | 52 | 58 | 64 | 70 | 73 |
| **R_max(e) (exhaustive)** | 0 | 1 | 3 | 5 | 8 | 10 | 11 | 13 | 14 | **19** | | | |

There are 0 violations at any depth ≤ 36. The wall is real, but look at the gap: **the actual support stops at about e/2, while positivity only promises about 1.6e.** See section 5.

## 3. The drain identity on the exact matrices (PROVED + exact)

Z_(d+1)(x; F_r) = Z_d(x; F_(r+1)) + I_(d+1)(x; F_r), and its telescoped form Z_d(F_r) = Σ_(e=1..d) I_e(F_(r+d−e)). I checked both as **exact integer polynomial identities in x**, coefficient by coefficient, at every (d, r) on B₃,₂, B32P and B₅,₂: 5,952 pairs, 0 failures. The verifier repeats the check from the stored counts at x = 16/49.

**Two independent cross-checks of the engine.**
- The verifier rebuilds Build 512's own `tree512.c` into `/tmp` from its read-only source and runs it to depth 30. Every CNT and INJ count on B₃,₂ and B32P agrees, with 512's free-run cap at 40 folded.
- A pure-Python tree to depth 14 reproduces every count on all four machines.

**TWIN98 is the control the identity must fail on, and it does** (2,048 of 2,048 pairs). The identity works because "free run ≥ 1" is the same as "coin 0", so every node in F_(r+1) has exactly one unpaid child, and that child is in F_r. TWIN98 has no gate: every node is eternal, but only coin-0 nodes have an unpaid child.

## 4. B32P: the ghost lives in one cell (COMPUTER-ASSISTED, exact)

The prompt expected B32P's tree to land on 7 at many shallow depths. It lands there **exactly once**: at depth 1, the root's paid digit t = 7 gives step(0 + 7) = (63 − 7)/8 = 7. A deeper node would need z + t·9^d = 7 with t ≥ 1 and d ≥ 1, which is impossible because 9^d > 7. After that, 7 has coin 0, so it runs **unpaid** forever and sits in the ≥ 64 bucket at every depth 1..36.

What that one cell does:
- **c₁(R) = 4^R·x² exactly**, so ×4 per shell for every R = 1..64. That's 514's θ = 4, and now we know it comes from one node.
- **Every drain sum Z_d(F_r) on B32P carries the constant e = 1 term x³.** At x = 16/49 that term is 100% of Z_d(F_r) for every r ≥ 4 and d = 20, 28, 36 (`raw/ana.txt`, E2). On B₃,₂ the depth-1 paid image is 4, with free run 0, so the e = 1 term is identically 0.
- **Take that one cell away and B32P looks like B₃,₂.** Over e ≥ 2 at x = 16/49, sup_e c_e(R) on B32P is at most 5.2 and falls below 10^(−3) from R = 8 on. Its support line is R_max(e) ≤ e/2 + 2.5, the same as B₃,₂'s.

So the whole 5b separation between the honest relay and the ghost is carried by a single paid landing on an eternal cell, which is the archive's "infinite paid injection needs an eternal cell", made literal.

## 5. The (e, R) matrices, four machines (COMPUTER-ASSISTED, exact)

Every c_e(R) = I_e(x; F_R)/(x·Z_(e−1)(x)·4^(−R)) is in `raw/matrix/<machine>.jsonl` as an exact fraction.

**Support boundary R_max(e) = max{R : I_e(F_R) > 0}** (`raw/ana.txt`):

- B₃,₂, e = 1..36: 0, 1, 2, 1, 2, 3, 3, 3, 6, 4, 8, 5, 6, 7, 8, 8, 8, 8, 9, 10, 11, 11, 12, 11, 12, 13, 12, 13, 14, 14, 15, 14, 16, 17, 16, 19
- B32P: 64 at e = 1 (the ghost), then the same shape as B₃,₂ (17 at e = 36)
- B₅,₂, e = 1..21: tops out at 9
- TWIN98: 64 (the cap) at every depth, because every node is eternal

> **Measured support line: R_max(e) ≤ e/2 + 2.5 on B₃,₂ and on B32P for e ≥ 2, and ≤ e/2 + 1.5 on B₅,₂.** (COMPUTER-ASSISTED, e ≤ 36)

Why e/2? Depth e has 2^e nodes, and each extra free step is a 2-bit gate, so the deepest free run among 2^e nodes is about log₄(2^e) = e/2. It's the same 2-bits-per-step count as 515's pinned integers, now on the tree.

**Peak c_e(R) on B₃,₂:**

| x | peak | at (e, R) |
|---|---|---|
| 1/4 (ρ = ½) | **3.9379** | (27, 6). Matches 514's archived 3.94 at r = 6 |
| 16/49 (ρ = 4/7, x = ρ²) | 6.356 | (9, 6) |
| 4/7 (x = ρ) | 16.57 | (9, 6) |

The peak lives at R = 6 and moderate depth, and it doesn't drift deeper. At x = 16/49, sup over e of c_e(R) is 1.8, 2.0, 2.5, 4.2, 2.2 and 6.4 for R = 1..6, stays at 3 or below for R = 7..13, falls below 1 for every R ≥ 14, and below 2·10^(−4) from R = 16. On B32P the peak is c₁(64) = 3.6·10^37 at x = 16/49, which is the ghost cell and the cap. B₅,₂ peaks at 8.6 (x = 16/49) at (14, 5).

**Regime decomposition of Z_d(F_r)** (B₃,₂, x = 16/49): only the deepest few terms are ever nonzero. At d = 36, r = 1 just 12 of the 36 terms are nonzero, the shallowest at e = 25, and the e = d term alone is 58% of the total. The wedge certifies 13 of the 36 terms as zero. The measured support kills 24.

## 6. The weak-5a bridge (PROVED as a conditional reduction)

> **Theorem (PROVED).** Suppose log₂ m_R ≥ βR − C₀ for every R, for some β > 0. Since log₂ Y(e) < e·log₂9 + 1, the term I_e(F_(r+d−e)) vanishes whenever
>
> e < (β(r + d) − C₀ − 1)/(β + log₂9).
>
> So the drain sum truncates to the deep cells R = r + d − e ≤ (log₂9·e + C₀ + 1)/β.

**Checks (COMPUTER-ASSISTED).** For β = 0.5, 1.0, 1.5 and 1.9, I fitted C₀ so the actual ladder obeys the hypothesis for R ≤ 72. In every case the predicted zero zone at e ≤ 36 holds no nonzero injection: 308, 617, 921 and 1,093 cells, and 0 violations.

**The slack-factor inequality after truncation (PROVED).** Start from 514's drain form, π_d(F_r) = x·4^(−r)·Σ_j c_(d−j)(r + j)·4^(−j)·Z_(d−j−1)/Z_d. Only j ≤ J(r, d) = (log₂9·d − βr + C₀ + 1)/(β + log₂9) survive. Now assume c_e(R) ≤ Cθ^R on the surviving cells and Z_(e+1)/Z_e ≥ γ. Then:

> π_d(F_r) ≤ (Cx/γ)·(θ/4)^r·Σ_(j=0..J(r,d)) (θ/(4γ))^j.
>
> - **θ < 4γ:** ≤ Cx/(γ − θ/4)·(θ/4)^r. This is 514's bound exactly; the truncation buys nothing.
> - **θ ≥ 4γ:** ≤ (Cx/γ)(J + 1)·(θ/4)^r·(θ/(4γ))^J. That's a shell rate (θ/4)·(4γ/θ)^(β/(β+log₂9)) in r, times a factor growing like (θ/(4γ))^(d·log₂9/(β+log₂9)) in d.

So the truncation turns 514's infinite tail into a finite one of length about 0.61d (at β = 2), but **it doesn't make the shell law depth-uniform** unless θ < 4γ, which is 514's condition again.

**Three honest caveats** (each one is what keeps this a bridge, not a closure):

1. **"Weak" 5a isn't weak.** Any β > 0 for every R forces m_R → ∞, and that's equivalent to "no positive start free-runs forever", which is all of Lock 5a. The bridge is CONDITIONAL on 5a itself, in a quantitative form. On B32P the hypothesis is false (m_R = 7 for every R), and that's exactly why its ghost cell survives every truncation.
2. **Positivity alone can't put the deep cells inside the node's digits.** A surviving cell has 3R ≤ (3·log₂9/β)·e + O(1). The node only has log₂ Y(e) ≈ 3.17e bits, so staying inside needs β ≥ 3. The pinning count caps every slope at 3, and the ladder sits at 1.944 (min over R = 30..72). So the certified deep wedge always reaches past the top bit, into the zero tail, which is Lock 5a's gate regime.
3. **The measured support does sit inside the digits.** R_max(e) ≈ e/2 gives 3R ≈ 1.5e, well below 3.17e. In bridge language that's β_eff = log₂9/0.5 ≈ 6.3, more than three times stronger than positivity provides. **Proving R_max(e) ≤ e/2 + C for all e is the real target.** It's a statement about 2^e explicit tree nodes passing 2-bit gates, the same shape as 515's open sentence about 2^m pinned integers. That's where 5a and 5b actually meet.

---

## Status ledger

| claim | tag |
|---|---|
| Height ceiling Y(e) ≤ 9^e + 8(9/8)^e − 9 ≤ 2·9^e (and the other machines' versions); within 10^(−4) of 9^e on B₃,₂ from e = 5 | PROVED + exhaustive to e = 36 |
| idx(R) = R; tree images in F_r are ≥ m_r | PROVED + checked d ≤ 36, r ≤ 72 |
| m_R > Y(e) ⇒ I_e(x; F_R) ≡ 0; wedge certified for every e ≤ 46 (all R ≥ 73 dead there) | PROVED + COMPUTER-ASSISTED |
| Drain recursion and telescoped form as exact polynomial identities (5,952 pairs); engine agrees with 512's to depth 30 | PROVED + COMPUTER-ASSISTED |
| B32P: one paid landing on 7 (depth 1), c₁(R) = 4^R x² exactly, a constant x³ in every drain sum; without it, B32P matches B₃,₂ | PROVED (the landing) + COMPUTER-ASSISTED |
| Support line R_max(e) ≤ e/2 + 2.5 (B₃,₂, B32P e ≥ 2), e/2 + 1.5 (B₅,₂) | COMPUTER-ASSISTED, e ≤ 36 / 21 |
| Peak c on B₃,₂: 3.9379 (x = 1/4), 6.356 (16/49), 16.57 (4/7), all at R = 6; sup_e c_e(R) < 1 for R ≥ 14 | COMPUTER-ASSISTED, exact |
| Weak-5a ⇒ truncated drain sum; truncated slack-factor inequality | PROVED (CONDITIONAL on log₂ m_R ≥ βR − C₀, which implies Lock 5a) |
| R_max(e) ≤ e/2 + C for every e | OPEN (the 2-bit gate statement on the tree) |
| Lock 5b | OPEN |

**Score: strict 5/7, workshop 6/7, unchanged.**
