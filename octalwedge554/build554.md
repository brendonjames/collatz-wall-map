# Build 554: the input-octal bijection, the exact support of the paid shells, and the depth-36 multi-step residue histogram

Folder: `octalwedge554/`.

Scripts:
- `scripts/bijection554.py` (Part A)
- `scripts/brute554.c` (brute force over [1, 8^11))
- `scripts/tree554.c` (depth-36 histogram engine)
- `scripts/ana554.py` (Part B)
- `scripts/verify554.py`

Raw:
- `raw/A.txt`, `raw/A.json`, `raw/B.txt`, `raw/B.json`
- `raw/brute_<machine>.txt`
- `raw/shell37.jsonl` (the e = 37 window listing from the Build 555 engine)
- the histograms: `raw/hist_mod32_<machine>.txt.gz`, `raw/hist_k5_<machine>_d{24,36}.txt.gz`, `raw/hist_sha256.txt`
- `raw/verify.txt`

## The short version

- **The digit tree is literally the list of small starts (PROVED, checked).**
  - A depth-e path (t_0, ..., t_(e−1)) read as the base-8 number `T_e = Σ t_s 8^s` is a start below 8^e. That start runs through exactly the same letters as the tree node, and lands on the node's image after e steps.
  - The 2^e leaves are exactly the starts in [0, 8^e) that survive e free steps.
  - So every tree polynomial is a weighted count of starts in an octal window. A node is paid exactly when its start sits in the top shell [8^(e−1), 8^e).
- **Exact support of the paid shells for every e = 1..51 (COMPUTER-ASSISTED, exact).**
  - The bound from the record ladder is `R_max(e) ≤ R_oct(e) = max{K − e : m_K < 8^e}`. It is an equality at every e except three: **e = 10 (slack 1), e = 12 (slack 2), e = 37 (slack 1)**.
  - The three slacks happen exactly where the record start sits below the top shell, so the shell itself has to be searched.
  - e = 50 and 51 come from Build 555's new records.
- **Depth-36 residue histogram `HIST[d][u mod 2^14][S]` (COMPUTER-ASSISTED, exact).** Built on B32 and B32P, 2^37 nodes each.
  - It matches Build 553's Z_d coefficient by coefficient at every depth.
  - The multi-step identity `Z_(d+k) = Σ_u L_d(u) M_k(u)` holds exactly in 340 of 340 cases (k = 1..5).
- **Exact N_eff growth to depth 36 (MEASURED in exact Fractions).**
  - On B32 every k-step ratio exceeds 1 at every depth, for every tilt. At ρ = 4/7, N_eff(36) is about 9.0·10^7.
  - Full B32P crawls: N_eff(36) is about 98.
  - Ghost-stripped B32P has k-step ratios that dip **below 1** for k = 1, 2, 3 around d = 27..28.
- **Cell certificate (exact δ*, MEASURED margins).**
  - At k = 2, all four tilts: B32 sits inside the certified radius at **all 21 depths d = 16..36**. The worst margin is +0.029 at ρ = 4/7, where δ* ≥ 0.0754, which reproduces the archive's radius exactly.
  - For k = 3, 4, 5 the radius shrinks, and B32 sits inside it at only 12 to 17 of the 21 depths.
  - Full B32P is never inside (TV around 0.5 to 0.7), as it should be.
- **Two corrections to the prompt.**
  - `33/57 = 11/19` exactly, so those two "different" tilts give identical rows.
  - A depth-by-residue-by-popcount histogram is 37 · 16384 · 112 · 8 bytes, which is 543 MB per thread, not 15 MB. The 15 MB figure is one depth.

## A. The input-octal bijection

### The induction (PROVED)

The tree works like this:
- The root image is z_0 = 0.
- At depth s the coin is c_s = (3 − z_s) mod 4, and the digit is t_s ∈ {c_s, c_s + 4}.
- The child image is `z_(s+1) = step(z_s + t_s P^s)`, with P = 9 on B32 and B32P and P = 25 on B52.

Claim: running the relay from the start T_e gives

`y^(s)(T_e) = z_s + P^s Σ_(j≥s) t_j 8^(j−s)`, for s = 0..e.

- **Base case.** At s = 0 this is the definition of T_e.
- **Step.** P^s ≡ 1 mod 8 (since 9 ≡ 25 ≡ 1 mod 8), so `y^(s) ≡ z_s + t_s (mod 8)`. The start therefore reads the same letter as the tree node at step s. Each step is an affine map `(P y + a)/8` whose letter-constant a depends only on that residue, so:
  - `y^(s+1) = (P (z_s + t_s P^s) + a)/8 + P^(s+1) Σ_(j≥s+1) t_j 8^(j−s−1)`
  - `= z_(s+1) + P^(s+1) Σ_(j≥s+1) t_j 8^(j−(s+1))`.

What follows:
- At s = e the sum is empty, so `y^(e)(T_e) = z_e`.
- Popcounts add digit by digit, so `S_2(T_e) = Σ pop(t_s)`.
- T_e ≡ t_0 ≡ 3 mod 4.
- The path is paid exactly when t_(e−1) ≠ 0, which is when T_e ≥ 8^(e−1).
- Every node is the image of a start that survived its first e steps, and different paths give different octal numbers. Since there are 2^e paths and 2^e survivors of e steps in [0, 8^e), the map is a **bijection**. Survival of e steps is a condition mod 2^(3e−1) that keeps 2^(e−1) classes: one class mod 4 to begin with, and each new step keeps 2 of the 8 lifts. [0, 8^e) holds two copies of each class, so there are 2^e survivors, the same as the number of leaves.
- Consequences:
  - `z_e ∈ F_R ⇔ T_e free-runs at least e + R`.
  - `I_e(x; F_R) = Σ_(T ∈ S_(e+R) ∩ [8^(e−1), 8^e)) x^(S_2(T))`.
  - `Z_d(x; F_r) = Σ_(T ∈ S_(d+r) ∩ [1, 8^d)) x^(S_2(T))`.

The same induction runs verbatim on TWIN98, whose letter is also read mod 8. The difference is that TWIN98 never stops, so every F_R is the whole tree and I_e(F_R) is the whole paid weight for every R. Its support is unbounded, as Build 553 found.

### Checks (COMPUTER-ASSISTED, `raw/A.txt`)

- **P0.1.** 1200 random paths on B32, B32P, B52 and TWIN98, at depths 1..60 in big integers. The identity, letter agreement, image, popcount and top-digit rule hold every time: 0 failures.
- **P0.2.** For e = 1..14 on three machines (42 cases), the tree leaves are exactly the survivors below 8^e found by plain residue lifting, with no tree involved.
- **P0.3.** I_e (e = 1..13, every R) and Z_d(F_r) (d = 1..13, r = 0..5) recounted from the octal side equal Build 553's counts coefficient by coefficient. That is 39 depth tables and 234 polynomials.
- **P0.4.** A C brute force over every T in [1, 8^11), with no tree and no lifting, reproduces Build 553's shell counts on B32, B32P and B52 exactly.
- **Verifier.** It redoes e ≤ 6 from scratch with its own step functions.

### The support law and the exact R_max table

Because the paid shell is [8^(e−1), 8^e), the shell is empty for e + R exactly when no start in that window free-runs e + R steps. That gives:

- `R_max(e) ≤ R_oct(e) := max{K − e : m_K < 8^e}` (PROVED).
- Equality when the record m_(e+R_oct) itself sits in the shell, at or above 8^(e−1) (PROVED).
- Otherwise the shell has to be checked: by the second start r_2 on the ladder, by Build 553's exhaustive tree for e ≤ 36, or by a window listing from the W-chart engine.

| e | R_oct / R_max |  | e | R_oct / R_max |  | e | R_oct / R_max |
|---|---|---|---|---|---|---|---|
| 1–9 | 0,1,2,1,2,3,3,3,6 (all equal) | | 19–27 | 9,10,11,11,12,11,12,13,12 (equal) | | 38–45 | 19,19,20,21,21,21,22,21 (equal) |
| **10** | **5 / 4** | | 28–35 | 13,14,14,15,14,16,17,16 (equal) | | 46–49 | 23,23,24,23 (equal) |
| 11 | 8 / 8 | | 36 | 19 / 19 | | 50 | 24 / 24 (Build 555) |
| **12** | **7 / 5** | | **37** | **18 / 17** | | 51 | 24 / 24 (Build 555) |
| 13–18 | 6,7,8,8,8,8 (equal) | | | | | | |

- **e ≤ 36.** Every value equals Build 553's exhaustive count. 32 of the 36 are also read independently from the ladder side.
- **e = 37.**
  - m_55 ≈ 2^106.93 < 8^36, so R_oct is 18.
  - The engine listed every start below 2^111 with free run at least 55: there is exactly one, m_55 itself, below the shell [2^108, 2^111).
  - The K = 54 listing has five starts inside the shell.
  - So **R_max(37) = 17**.
- **e = 36.** m_55 < 2^108 < m_56 ≈ 2^113.56, so R_oct(36) = 19 = R_max(36). This is zero slack, down from Build 553's height-based wall of 58.
- **(d, r) = (36, 1).** m_37 ≈ 2^73.55 ≥ 8^24, so I_e(F_(37−e)) ≡ 0 for **all e = 1..24**: 24 of 24 zero terms certified, up from 13. Build 553's exhaustive tree agrees: the shallowest nonzero term is e = 25.
- **Slope-to-support (PROVED).**
  - Start from `log2 m_K ≥ β K − C_0` and `m_(e+R) < 8^e`. Together they give `β(e + R) − C_0 < 3e`, so `R < (3/β − 1) e + C_0/β`.
  - With β = 2, the ladder through K = 72 needs C_0 = 6.268, so R_max(e) < e/2 + 3.134 wherever that ladder fit holds. The measured excess max(R_max − e/2) over e ≤ 49 is 2.5.
  - Any β > 3/2 gives a coefficient below 1.
  - The fit is MEASURED on K ≤ 75, not PROVED beyond it.
- **B32P.** Its ghost y = 7 lies in the e = 1 shell [1, 8). Every deeper shell starts at 8 or above, and above 7 the B32P orbit strictly climbs. So the ghost is one cell at depth 1 and never re-enters a paid shell, matching Build 553's single-cell ghost.
- **B52.** The octal bound uses 8^e, not 25^e: the start is still a base-8 number, because 25^s ≡ 1 mod 8. With one-in-four survival per step, starts below 8^e = 2^(3e) reach about 3e/2 free steps, so R is about e/2. That gives about 10 at e = 21, against Build 553's measured R_max(21) = 9 (HEURISTIC; I did not compute the B52 record ladder this round).

## B. Depth-36 multi-step residue histogram

### Engine (`scripts/tree554.c`, compiled to /tmp)

This is the bare digit tree of Build 553, without the free-run test, which is not needed here. Each node adds one count to `HIST[d][z mod 2^14][S]`. Four threads, each with its own 543 MB histogram, merged at the end.

- B32: 888 s. B32P: 706 s.
- The full binaries were kept in /tmp for Build 556. Their sha256 sums are in `raw/hist_sha256.txt`.
- **Stored in raw.** Storing all 2 · 543 MB is too much for the archive, so raw keeps:
  - every depth reduced mod 2^5 (`hist_mod32_*`);
  - the full mod 2^14 table at d = 24 and d = 36 (`hist_k5_*`, nonzero entries only).

### Exact checks

- **P0.** Summing over u reproduces Build 553's Z_d coefficients exactly at every d = 0..36, S = 0..111, on both machines. Depth totals are 2^d.
- **P0, the ghost.** B32P's start T = 7 sits in the cell (u = 7, S = 3) at every depth 1..36, because its coin is 0 forever and its image is 7. Stripping it removes x^3 from Z_d and one count from that cell.
- **P1, multi-step identity.**
  - `Z_(d+k)(x) = Σ_u L_d(u; x) M_k(u mod 2^(3k−1); x)`. Here L_d is the depth-d landing polynomial at residue u, and M_k is the k-step subtree polynomial at phase 9^d.
  - Checked coefficient by coefficient in exact integers for k = 1..5 and d + k ≤ 36 on both machines: **340 of 340**.

### Exact N_eff and k-step ratios (exact Fractions, `raw/B.txt`)

`N_eff(d) = Z_d(ρ)^2 / Z_d(ρ^2)`. The table gives the minimum of N_eff(d+k)/N_eff(d) over d = 1..36−k, with the depth where the minimum sits.

| ρ = 4/7 | N_eff(36) | k = 1 | k = 2 | k = 3 | k = 4 | k = 5 |
|---|---|---|---|---|---|---|
| B32 | 9.03·10^7 | 1.228 (d 2) | 2.340 (d 8) | 3.982 (d 2) | 6.539 (d 20) | 10.71 (d 20) |
| B32P full | 98.1 | 1.012 (d 28) | 1.039 (d 25) | 1.062 (d 26) | 1.089 (d 25) | 1.145 (d 25) |
| B32P stripped | 218 | **0.936** (d 28) | **0.940** (d 28) | **0.971** (d 27) | 1.006 (d 26) | 1.060 (d 25) |

- The other tilts (23/40, 11/19 = 33/57) give the same picture, with slightly larger numbers.
- On B32 the 2-step ratio stays between 2.53 and 2.79 across d = 15..34. That is steady, strong growth.
- On stripped B32P it wanders between 0.94 and 1.26. So stripping the ghost does **not** turn B32P into a grower like B32. The 6/7 machinery has to see more than the ghost to separate the two.

### Cell / filtration certificate

**The cells.** For each k = 2..5, tilt ρ and depth d:
- Sort the residues u mod 2^(3k−1) by the exact value M_k(u; ρ^2), and cut them into n_c equal-count cells, n_c ∈ {8, 16, 32, 64}.
- On each cell, take `a_B = min M_k(ρ)` and `b_B = max M_k(ρ^2)`.

**The certificate.** If the depth-d cell laws ν (tilted by ρ) and ν_2 (tilted by ρ^2) satisfy `(Σ ν_B a_B)^2 > Σ ν_2,B b_B`, then N_eff(d+k) > N_eff(d). This is the identity above, bounded cell by cell.

**The radius δ*.** δ* is the largest rational, to a resolution of 2^−24, such that every pair of cell laws within TV distance δ of uniform still certifies.
- **The linear program.** The worst case over the TV ball is a linear program. Its optimum moves δ of mass off the highest-a cells onto the lowest-a cell, and the same on the b side.
- **The dual certificate.** Take multipliers μ = −min a on the simplex constraint and λ = max a − min a on the TV constraint. These give `Σ ν a ≥ ā − δ (max a − min a)` for every ν in the ball, and the same on the b side.
- **Checks.** Both bounds are checked in exact Fractions at δ* whenever δ* ≤ 1/n_c. The verifier rebuilds the k = 2 tables from scratch and re-certifies δ* at d = 16, 26 and 36.

Measured margin `δ* − max(TV, TV_2)` over d = 16..36 (floats, MEASURED), best n_c per row:

| k | ρ | B32: δ* ≥, margin range, inside | B32P full | B32P stripped |
|---|---|---|---|---|
| 2 | 4/7 | 0.0754, [+0.029, +0.068], **21/21** | margin ≤ −0.44, 0/21 | ≤ −0.36, 0/21 |
| 2 | 23/40 | 0.0788, [+0.035, +0.072], **21/21** | 0/21 | 0/21 |
| 2 | 11/19 | 0.0825, [+0.041, +0.076], **21/21** | 0/21 | 0/21 |
| 3 | 4/7 | 0.0096 (n_c 8), [−0.028, +0.043], 13/21 | 0/21 | 0/21 |
| 4 | 4/7 | 0.0258 (n_c 16), [−0.027, +0.056], 14/21 | 0/21 | 0/21 |
| 5 | 4/7 | 0.0365 (n_c 32), [−0.052, +0.050], 12/21 | 0/21 | 0/21 |
| 5 | 11/19 | 0.0436 (n_c 32), [−0.027, +0.062], 13/21 | 0/21 | 0/21 |

**The direct cell test.** Plugging the actual measured cell laws into the certificate inequality passes on B32 at every depth for every k and tilt (21/21). It fails on full B32P at every depth: B32P's tiny growth is invisible at cell resolution, because the ghost's weight swamps the landing law. On stripped B32P it passes at 16 to 21 of 21 depths, which shows the cell bound itself is not what separates the two machines.

**What this says.**
- At k = 2 the robust picture from the archive extends ten depths deeper. B32's landing law stays inside the certified ball at every depth to 36, with the margin never below +0.029. That is the depth-36 extension of the 8-cell certificate (COMPUTER-ASSISTED per depth; the all-d version is still OPEN).
- Going to k = 3..5 does not help the robust version, because longer subtrees spread M_k(ρ) further across the cells and the radius drops. The extra steps pay off in the size of the ratio (10.7 at k = 5), not in robustness.
- Adding the ghost-shell caps and calendar structure (listed as optional in the prompt) was not tried this round.

## Exit gate

- `scripts/verify554.py`: all PASS (`raw/verify.txt`).
- Name scan: 0 hits on this file.
- Harness selftest: PASSED.
- Archive check for builds 1..553: 10,044 files, 0 changes (`raw/exitgate.txt`). Key 7.1 arena 222/222.
