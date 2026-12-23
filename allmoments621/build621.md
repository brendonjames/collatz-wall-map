# Build 621: one carry machine for every even moment of the rung-3a product

**Short version.** 530 did the 4th moment, 590 the 6th, 600 the 8th. Here's the machine for **all of them at once**, and the next three in closed form.

- **The universal machine (PROVED).** For every m ≥ 1, expand |1 + e(y)|^(2m) = Σ_(|ε| ≤ m) C(2m, m + ε)·e(εy). Summing over a residue class mod 3 keeps exactly the digit strings that resolve with carries, ε + c_in = 3·c_out. The carries stay in |c| ≤ ⌊m/2⌋ forever. **From carry 0, only |c| ≤ ⌊(m − 1)/2⌋ is ever reached.** That small refinement of the brief's ⌊m/2⌋ is why the 8th moment still fits on a 2 × 2 matrix. Folding +c with −c gives an explicit integer matrix M^(2m) of size ⌊(m − 1)/2⌋ + 1, and **every class sum, total sum and zero-class sum, for every k and every m, is a fixed linear read-out of e₀·M^(k−1).**
- **New closed forms (PROVED + COMPUTER-ASSISTED).** 2m = 10 is the first moment where carry ±2 switches on: a 3 × 3 matrix and an order-3 recurrence. 2m = 12 is also 3 × 3. 2m = 14 switches on carry ±3: 4 × 4, order 4. All three are cross-checked against the exact folded polynomial mod z^(3^k) − 1 for k ≤ 8 or 9, against brute force over every digit string, and against direct floating sums.
- **The limit (PROVED):** C(2m, m) ≤ ρ(M^(2m)) ≤ 4^m, so **ρ(M^(2m))^(1/(2m)) → 2.**
- **A bonus pattern (MEASURED):** ρ(M^(2m)) hugs 4^m/3 from above, with relative excess 0.125, 0.026, 0.0052, 0.0011, 0.00023, 0.000049 for 2m = 4..14. The excess drops by a factor of about 4.7 per step in m.

No 6/7 claim. These are exact laws about one fixed product, and they hold for any machine with this digit structure. Verifier: see `raw/verify.txt` (0 FAIL).

Folder: `allmoments621/`. Read-only deps: `eighthmoment530/` (the definition of G), `rung3amoment590/` (the 6th-moment machine), `milestone600/` (the 8th-moment matrix, `octic600.py`), `reposync411/`, `harness294/`. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`; no C was needed. Nothing was committed. (This build's analysis ran at low priority while Build 603's window search held the cores. Its gate ran after 620's, in order.)

| file | what it does |
|---|---|
| `scripts/p621.py` | The machine for every m, the folded matrices, characteristic polynomials (exact, by expansion), minimal recurrences (exact), the folded-polynomial cross-check, regressions and the limit. Writes `raw/A.txt`, `raw/A.json`. |
| `scripts/verify621.py` | Fresh-code verifier: brute force over digit strings, direct floating sums, determinants by elimination, planted faults. |

---

## A1. The machine (PROVED)

G(x) = Π_(s=2..k) (1 + e(x/3^s)), so |G(x)|^(2m) = Π_s |1 + e(x/3^s)|^(2m). Expand each factor as Σ_ε C(2m, m + ε)·e(εx/3^s). A digit string (ε₂, …, ε_k) contributes e(x·M/3^k), with M = Σ ε_s·3^(k−s). Summing over the class x = c + 3v (3^(k−1) values of v) kills every string unless 3^(k−1) divides M.

Read the digits from the bottom, with a carry. A place resolves to zero when ε + c_in = 3·c_out. Then M = c_final·3^(k−1), and the class picks up the phase e(c·c_final/3).

- **The carry bound.** |c_out| ≤ (m + |c_in|)/3, so |c| ≤ ⌊m/2⌋ is invariant.
- **The reachable carries.** To raise the carry to c you need ε = 3c − c_in ≥ 3c − (c − 1) = 2c + 1, and ε ≤ m. So from carry 0 nothing above **⌊(m − 1)/2⌋** is reached. For even m the invariant top carry m/2 is a dead state: it only loops on itself, with ε = m.
- **The read-out.** Let v_k = e₀·A^(k−1), with A the full carry matrix (A[c][c′] = C(2m, m + 3c′ − c)). Then:
  - class sum (x ≡ 1 or 2): 3^(k−1)·Σ_c v_k(c)·Re e(c/3), where Re e(c/3) is 1 if 3 | c and −1/2 otherwise;
  - total over all x: 3^k·Σ_(3|c) v_k(c);
  - zero class: 3^(k−1)·Σ_c v_k(c).
- **Folding.** The weights are symmetric, so v_k(c) = v_k(−c). Folding gives the matrix M^(2m) on |c| = 0..⌊(m − 1)/2⌋.

## A2. The table (exact)

| 2m | folded matrix | characteristic polynomial | ρ | ρ^(1/2m) |
|---|---|---|---|---|
| 4 | [[6]] | λ − 6 | 6 | 1.56508 |
| 6 | [[20, 2], [15, 6]] | λ² − 26λ + 90 | 13 + √79 = 21.8882 | 1.67251 |
| 8 | [[70, 16], [56, 29]] | λ² − 99λ + 1134 | (99 + 9√65)/2 = 85.7802 | 1.74451 |
| **10** | [[252, 90, 0], [210, 130, 1], [120, 211, 10]] | **λ³ − 392λ² + 17469λ − 96228** | 341.7004 | 1.79211 |
| **12** | [[924, 440, 2], [792, 561, 12], [495, 804, 66]] | **λ³ − 1551λ² + 257256λ − 5629338** | 1365.6410 | 1.82506 |
| **14** | [[3432, 2002, 28, 0], [3003, 2366, 92, 0], [2002, 3094, 364, 1], [1001, 3446, 1001, 14]] | **λ⁴ − 6176λ³ + 3963141λ² − 335533914λ + 2583866142** | 5461.5946 | 1.84906 |

(Rows are the carry you leave from, |c| = 0, 1, …; columns are the folded carry you arrive at.) The 2m = 8 matrix is the transpose of 600's [[70, 112], [8, 29]] up to where the factor 2 of the fold sits. The characteristic polynomial is the same.

**The class-sum recurrences.** Write u_k = (class sum)/3^(k−1). Then:
- 2m = 10: u_k = 392u_(k−1) − 17469u_(k−2) + 96228u_(k−3);
- 2m = 12: u_k = 1551u_(k−1) − 257256u_(k−2) + 5629338u_(k−3);
- 2m = 14: u_k = 6176u_(k−1) − 3963141u_(k−2) + 335533914u_(k−3) − 2583866142u_(k−4).

In each case the order equals the folded size. So the read-out doesn't kill any eigenvalue, and there's no shorter recurrence.

The class sums for x ≡ 1 at k = 2..6:
- 2m = 10: 621; 586,521; 594,712,611; 608,782,067,271; 623,950,272,751,941.
- 2m = 12: 2,109; 7,849,008; 31,790,450,214; 130,068,676,621,044; 532,797,983,188,353,684.
- 2m = 14: 7,251; 106,689,276; 1,726,935,012,648; 28,256,710,648,482,576; 462,908,577,233,421,723,942.

The full rows to k = 12 are in `raw/A.txt`.

**Cross-checks.** The exact folded polynomial Π_s (z^(−d) + 2 + z^d)^m mod z^(3^k) − 1 is an independent route. Its coefficients at multiples of 3^(k−1) give every class, total and zero-class sum, equal to the machine at every k ≤ 9 (2m ≤ 10) and k ≤ 8 (2m = 12, 14). The verifier adds brute force over all digit strings (k ≤ 4), direct floating sums (k ≤ 7) and exact determinants. The regressions hold exactly: 3^(k−1)·6^(k−1) at 2m = 4 (530), 590's 13 ± √79 at 2m = 6, and 600's λ² − 99λ + 1134 at 2m = 8.

## B. The limit (PROVED)

M^(2m) is nonnegative, and its (0, 0) entry is C(2m, m), the weight of staying at carry 0 with ε = 0. So ρ ≥ C(2m, m). Every row of the full machine sums to at most Σ_ε C(2m, m + ε) = 4^m, so ρ ≤ 4^m. Since C(2m, m) ≥ 4^m/(2√m), both bounds give

  **2·(2√m)^(−1/2m) ≤ ρ(M^(2m))^(1/(2m)) ≤ 2, so the limit is 2.**

The per-trit RMS of |G| measured at power 2m climbs 1.565, 1.673, 1.745, 1.792, 1.825, 1.849, …, toward 2. That's the sup of |1 + e(y)|. The higher the moment, the more it's run by the rare x where every factor is near its peak.

**The 4^m/3 pattern (MEASURED).** 3ρ/4^m is 1.125, 1.026, 1.00524, 1.00108, 1.000225, 1.0000485 for 2m = 4..14. Heuristically: a digit string of total weight 4^m per place resolves to 0 at each new place about one time in three. The excess over 1/3 shrinks by about 4.7 per step. I don't have a proof that ρ ≥ 4^m/3 for all m (OPEN), but nothing in the table violates it.

## Honest tag table

| claim | status |
|---|---|
| universal carry machine for every m; carry invariant ⌊m/2⌋; reachable range ⌊(m − 1)/2⌋ | PROVED |
| read-out of class, total and zero-class sums from e₀·M^(k−1) | PROVED |
| matrices, characteristic polynomials and minimal recurrences for 2m = 10, 12, 14 | PROVED construction + COMPUTER-ASSISTED (exact; folded-polynomial check to k = 8 or 9) |
| ρ(M^(2m))^(1/(2m)) → 2 | PROVED |
| ρ(M^(2m)) ≈ 4^m/3 with excess ratio shrinking ~4.7 per step | MEASURED (2m ≤ 14) |
| 6/7 | not claimed |
