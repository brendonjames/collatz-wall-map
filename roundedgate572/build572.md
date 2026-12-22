# Build 572: the rounded-real gate chain as an exponential-phase sum (Lock 5a)

**Short version: the discrepancy identity is PROVED. The number of word-specific survivors in any window, in W or in the real β through Build 564's pinning, is exactly the main term N·4^(−t) plus one explicit finite exponential-phase sum. In that sum the survivor set enters only through its transform, and the transform factors as a product over switches, Π_j (1 + e(−h·g_j/8^t)), because the survivors form a projected cube with one corner per word. The variance over windows gets an exact identity too, in two forms (a pair sum and a frequency sum), and I computed it exactly for t ≤ 12. Then the honest part. Build 564's "variance below random" is NOT a theorem for every window. It holds for most (t, N), but B₃,₂ at t = 10 has variance 4.4 times the mean at N = q/4, and B52 reaches 13×. What decides it is lattice structure: every corner is 0 or 7 mod 8, so the transform has a fixed peak of exactly (2 + √2)/4 · 4^t at h = q/8, at every t. The record ladder is the same sum read at the ghost W = 0: on [1, m_K) the phase sum has to cancel a main term worth up to 2^2.83 ≈ 7 corners.**

No 6/7 claim. Lock 5a is still OPEN. Verifier: **16 PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `roundedgate572/`. Read-only deps: `realblock564/` (the pinning), `diffautomaton560/` and `blockjump561/` (the records), `reposync411/`, `harness294/`. Nothing outside this folder was written.

| file | what it does |
|---|---|
| `scripts/p572.py` | Everything: the cube check, the identity (and a numerical check of both sides), exact variances for t ≤ 12 on B₃,₂ and t ≤ 9 on B52, the transform peak, the record audit, the controls. Writes `raw/A.txt`, `raw/A.json`. |
| `scripts/verify572.py` | Fresh-code verifier. |

---

## A1. The survivors are a cube (recalled, re-checked)

In the W chart a start passes t tests iff W_0 mod 8^t lies in C_t = {Σ ε_j·g_j mod 8^t}, with g_j = −8^j·9^(−(j+1)). The 2^t corners are distinct, so the density is 4^(−t). Brute force over every W < 8^t agrees for t ≤ 5. B52's survivors are also exactly 2^t residues of 8^t.

## A2. The identity (PROVED)

Write e(u) = exp(2πiu) and q = 8^t. For any window [X, X + N) with N ≤ q:

  **#{W ∈ [X, X+N): W mod q ∈ C_t} = N·4^(−t) + (1/q)·Σ_(h=1..q−1) Ĉ_t(h)·e(hX/q)·S_N(h)**

- Ĉ_t(h) = Σ_(a ∈ C_t) e(−ha/q) = **Π_(j<t) (1 + e(−h·g_j/q))**. It factors because there is exactly one corner per switch word.
- S_N(h) = (1 − e(hN/q))/(1 − e(h/q)) is the window's own kernel.

The proof is two lines: expand the indicator of each residue class by finite orthogonality, then sum the geometric series in W.

**Through the real place.** β = (W_0 + θ)/8 with θ ∈ [0, 1) (Build 564), so a β-window of length Δ is a W-window of length 8Δ, up to one boundary integer at each end. That's exactly the "count of survivors in any real interval = main term + explicit finite phase sum" the brief asked for.

Both sides were evaluated on 40 random windows for each t ≤ 5. The worst difference was 2.7e−12 (floating point only, on a proved identity).

## A3. The variance identity, and what it actually says

Over a uniformly random start X, with N ≤ q/2:

  **Var = (1/q)·Σ_(a,b ∈ C_t) max(0, N − |a − b|_q) − (N·4^(−t))² = (1/q²)·Σ_(h≠0) |Ĉ_t(h)|²·|S_N(h)|²,**

with |Ĉ_t(h)|² = Π_j 4cos²(πh·g_j/q). The left side is an exact pair sum, so I computed Var/mean as an exact Fraction:

| t | N = 2^(3t−9) | N = 2^(3t−6) | N = q/8 | worst ratio seen |
|---|---|---|---|---|
| 8 | 0.973 | 0.820 | 0.117 | 1.03 |
| 10 | 0.825 | 2.66 | 2.87 | **4.45** (N = 2^28) |
| 11 | 1.043 | 1.54 | 0.094 | 2.34 |
| 12 | 1.000 | 1.014 | 0.061 | 1.22 |

(The full rows for t = 4..12, and B52 for t = 4..9, are in `raw/A.txt`.)

- Short windows look random: the ratio is 1.000 to three decimals.
- Middle windows usually dip below 1, which is what 564 saw.
- Windows within a few octaves of the period can go **either way**. B₃,₂ at t = 10 reaches 4.4. B52 reaches 13.1 at t = 6.

So "sub-random variance" is a property of particular (t, N), not a theorem.

## A4. Why: the transform has a fixed lattice peak (PROVED)

At h = q/8, every g_j with j ≥ 1 is divisible by 8 and contributes |1 + 1|² = 4. g_0 = −9^(−1) ≡ 7 mod 8. So

  **|Ĉ_t(q/8)|² = 4^(t−1)·|1 + e(−7/8)|² = 4^t·(2 + √2)/4 ≈ 0.854·4^t, at every t.**

More generally, a frequency h = c·q/8^j only reads the corners mod 8^j, and |Ĉ_t(c·q/8^j)|² = 4^(t−j)·|Ĉ_j(c)|². All the big frequency mass sits on these coarse classes (two of eight residues per octal digit). Windows near q/8^j in length are over- or under-dispersed because of them. That's lattice structure, not randomness, in both directions.

## A5. The record ladder is the sum read at the ghost

m_K is the first nonzero corner of C_(K−1), so on [1, m_K) the count is 0 while the main term is (m_K − 1)/4^K. Over K = 2..80, log2 m_K − 2K ranges over [−6.27, +2.83]. **So at the ghost the phase sum cancels a main term worth up to about 7 corners.** For independent random points that would be a gap of probability around e^(−7).

The structural reason is the ghost itself. W = 0 is the all-zero corner, and its neighbours are corners with few switches, which the real growth (9/8)^t pushes away from 0. Lock 5a, in this language, says the phase sum can never cancel more than O(1) main-term corners at the ghost.

## A6. Controls

- **TWIN98-type relay:** every residue survives, Ĉ(h) = 0 for h ≠ 0, and the count is exactly N. There's no thinning to explain, and any thinning claim is rejected.
- **B52:** its survivors are also 2^t residues of 8^t, and the same identity holds word for word. Its variance ratios are of the same mixed type.
- So the identity is machine-blind, as an identity must be. It separates nothing by itself.
- **C1–C4 (harness, 5x+1, ghosts, B32P):** pass, in the verifier.

## Honest tag table

| claim | status |
|---|---|
| survivors = projected cube, 2^t distinct corners | PROVED + brute force t ≤ 5 |
| discrepancy identity, factorized transform | PROVED (+ numerical check of both sides) |
| variance identity (pair sum = frequency sum), N ≤ q/2 | PROVED (+ numerical check) |
| exact Var/mean tables, B₃,₂ t ≤ 12, B52 t ≤ 9 | COMPUTER-ASSISTED (exact Fractions) |
| variance below random for all (t, N) | FALSE (t = 10, N = 2^28: 4.45) |
| transform peak (2 + √2)/4·4^t at q/8 | PROVED |
| record gap at the ghost = phase sum cancelling ≤ 7 main-term corners | MEASURED (K ≤ 80) |
| Lock 5a | OPEN |

## Next weld

The identity makes Lock 5a a statement about one exponential sum at one point: the window [1, N) next to the ghost. The coarse lattice frequencies h = c·q/8^j are fully explicit (they reduce to smaller t). So split the phase sum into "lattice" frequencies, which can be summed exactly, and the rest. Then measure how much of the cancellation at the ghost the lattice part already explains. If the lattice part alone accounts for the empty window [1, 4^K/C), the remaining sum only has to be small, and that is a cleaner target than the whole ladder.
