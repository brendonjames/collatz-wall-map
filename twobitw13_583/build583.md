# Build 583: two-bit weights 8, 10, 12 and 13, an exact census. Nothing up to 2³⁰⁰⁰⁰⁰ (and weight 13 is empty up to 2^(10⁸))

**Short version.** I didn't try to out-engine 389/424/454/455/526 on weights 8 and 10. Those builds have the deep lens machinery and the one-copy twin kills to 10¹⁰⁰⁰. Instead I built the bluntest exact tool there is and pushed it as far as the box allows: a **census with a provably safe filter**.

The question: for N = 2^i + 2^j (i < j), can N's ternary digits be only 0s and 1s, with exactly w ones? That's the #406 weight.

| weight w | solutions found | window, all exact |
|---|---|---|
| 1 | 2: (0, 1), (0, 3) | all i < j ≤ 300,000 |
| 2 | 3: (1, 3), (2, 3), (2, 5) | " |
| 4 | 4: (3, 5), (5, 10), (8, 9), (8, 11) | " |
| 3, 5, 6, 7, 9, 11 | 0 | " (consistent with the archive's closures) |
| **8, 10, 12** | **0** | **every i < j ≤ 300,000** |
| **13** | **0** | **every j ≤ 10⁸** (odd weight forces i = 0) |

In words (COMPUTER-ASSISTED): **no 2^i + 2^j with j ≤ 300,000 has #406 weight 8, 10 or 12, and no 1 + 2^j with j ≤ 10⁸ has weight 13.** Across all of ℕ, weights 8, 10, 12 and 13 stay OPEN. Every solution of any weight ≤ 13 in the window has j ≤ 11. The last *candidate* that needed a full look had j = 29.

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `twobitw13_583/`. Read-only deps: `twobit69_357/` (the weight definition and the odd-weight pin), `twobit8inhom_455/` (context), `reposync411/`, `harness294/`. C ran only in `/tmp/b583_w`. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/census583.c` | The filter: the low 40 ternary digits of every pair, in 64/128-bit arithmetic, 4 threads. |
| `scripts/exact583.py` | A second exact filter (the low 400 ternary digits), then full expansion of whatever is left. |
| `scripts/verify583.py` | Fresh-code verifier. |
| `raw/E1_cand_all_j300k.txt`, `raw/E1_cand_i0_j1e8.txt` | Every pair that passed the 40-digit filter. |
| `raw/E2_exact.txt` | The decision on each candidate. |
| `raw/E2_weights_w1_13.json` | The final lists. |

---

## Why the filter can't lose a solution (PROVED)

The low K ternary digits of N are exactly the digits of N mod 3^K. If N's digits are only 0s and 1s with w ones, then the digits of N mod 3^K are a subset of those, so **their sum is at most w**. That makes "low-K digit sum ≤ 13" a necessary condition for every weight ≤ 13 at once.

- **K = 40 in C.** 3⁴⁰ < 2⁶⁴, so the residues of 2^i fit in a word and a pair's sum fits in 128 bits. The loop stops reading digits as soon as the partial sum passes 13, which is why 4.5·10¹⁰ pairs take only 7 minutes.
- **K = 400 in Python on the 2,516 candidates.** Same argument, ten times longer window: 2,311 die.
- **Full expansion** of the 205 that are left. Every one has j ≤ 29.

**The odd-weight pin (PROVED).** N ≡ (its ternary digit sum) mod 2, because 3 ≡ 1 mod 2. So an odd weight forces N odd, which forces i = 0. That's why weight 13 only needs the single row i = 0, and that's cheap enough to run to j = 10⁸.

## E1. The runs (COMPUTER-ASSISTED)

| run | pairs | 40-digit candidates | survive 400 digits | solutions of weight ≤ 13 |
|---|---|---|---|---|
| all 0 ≤ i < j ≤ 300,000 | 4.5·10¹⁰ | 2,511 | 205 | 9 (weights 1, 2, 4) |
| i = 0, j ≤ 10⁸ | 10⁸ | 27 | 22 | 2 (weight 1) |

Wall time was 7 min 20 s and 4.9 s on 4 threads.

**Checks in the verifier:**
- live re-runs of both filters from a fresh compile (all pairs to 3,000; the i = 0 row to 2·10⁶);
- every DEAD verdict recomputed;
- an independent brute force with no filter at all (every pair to j = 160, full expansion) that reproduces the three lists exactly.

## What the picture says

**The filter is a size clash in miniature.** A two-bit number with j ≈ 300,000 has about 190,000 ternary digits. Asking for all of them to be 0 or 1 with only 13 ones means the low 40 digits alone must have digit sum ≤ 13. For digits that look random (mean 1, so a sum of about 40), that happens about once in 10⁶ pairs, and indeed 2,511 of 4.5·10¹⁰ pass. Then the 400-digit window asks the same thing ten times harder, and nothing with j > 29 gets through.

**Where the real difficulty lives.** It's not in this window. It's in the possibility of an astronomically large solution whose low digits happen to be sparse. Ruling that out needs the lens machinery of 357/455/526. HEURISTIC: the expected number of weight-w solutions with j > J is about Σ_{j > J} j·(digit-sum ≤ w probability for 0.63j digits), which is far below 10⁻¹⁰⁰ for J = 300,000. So the census window is not where a counterexample would hide; only the structure (twins, ghosts) can hide one.

## Honest tag table

| claim | status |
|---|---|
| low-K digit-sum filter is necessary for weight ≤ 13 | PROVED |
| odd weight ⇒ i = 0 | PROVED |
| weights 8, 10, 12: none with j ≤ 300,000 | COMPUTER-ASSISTED |
| weight 13: none with j ≤ 10⁸ | COMPUTER-ASSISTED |
| weights 1, 2, 4: exactly 2, 3, 4 solutions with j ≤ 300,000 | COMPUTER-ASSISTED |
| weights 8, 10, 12, 13 across ℕ | OPEN |
| expected count of large solutions is negligible | HEURISTIC |
| 6/7 | not claimed |
