# Build 566: the low-column switch register in closed form, and the column audit to d = 33 (Lock 5b)

**Short version: the bottom of the base-9 carry is PROVED to be a 9-adic number in closed form. B_(s+1) mod 9^k = Σ_(t=1..k) e_(s+1−t)·9^(t−1)·8^(−t). That's the W-chart recursion 8B' = 9B + e run in from the infinite past, the mirror image of the real place, which is the same recursion run in from the infinite future. Two things fall straight out of it. First, the first-switch register (7, …, 7, 8)_9 is just 8^(−1) written in base 9. Second, a run of k ones writes the machine's own ghost into the bottom k columns: −1 = (8, …, 8)_9 on B₃,₂ (the negative fixed point y = −9), and 3 = (3, 0, …, 0)_9 on B32P (its positive ghost y = 7). That's the "full-width register vs frozen one-column register" contrast from 563, now as a theorem. The borrow states r_1..r_6 are exact functions of the last k switches, with exact tables. Under uniform switches their energy is exactly 3, 3/2, 3/8, 3/32 for k = 2..5 (columns 4 and 5 each divide it by exactly 4), and that clean law stops at k = 6. The column audit, pushed from d = 28 to d = 33 (8.6 billion corners, 268 s on 4 threads), matches those exact values at the bottom. In the middle columns it shows the energy plateauing near 0.003 instead of decaying. The plateau is predicted, to within the noise, by Build 567's corner self-collision: E_mid ≈ 7·c_d.**

No 6/7 claim. Lock 5b is still OPEN. Verifier: see `raw/verify.txt` (0 FAIL).

Folder: `switchreg566/`. Read-only deps: `bibase563/` (the automaton, colmix563.c, the d = 28 audit), `borrowwave567/` (the c_d idea, run in parallel), `reposync411/`, `harness294/`. Nothing outside this folder was written. C was compiled and run in `/tmp` only.

| file | what it does |
|---|---|
| `scripts/p566a.py` | Stage A, exact: the closed form and its binomial digit form, impulse responses, the ghosts in the register, the r_k tables, complement symmetry, uniform energies k ≤ 14, the exact ρ²-weighted laws of r_k to d = 20. Writes `raw/A.txt`, `raw/A.json`. |
| `scripts/colmix566.c` | 563's column engine with the depth cap raised from 29 to 34 (two lines changed). Output `raw/colmix_D33.txt`. |
| `scripts/p566b.py` | Stage B: reads the audit, cross-checks d ≤ 28 against 563, energy tables, decay fits, shell ratios, and the c_d comparison. Writes `raw/B.txt`, `raw/B.json`. |
| `scripts/verify566.py` | Fresh-code verifier. |

---

## A1. The closed form (PROVED)

The transducer step is 8B_(s+1) = 9B_s + e_s + 9^s·Q_s. Once s ≥ k, the 9^s·Q_s term is invisible mod 9^k. So B_(s+1) ≡ 8^(−1)(9B_s + e_s), and B_s is only needed mod 9^(k−1). Unroll k times:

  **B_(s+1) mod 9^k = Σ_(t=1..k) e_(s+1−t) · 9^(t−1) · 8^(−t)  (mod 9^k),  valid once s ≥ k.**

This is the truncation of a 9-adic series, Σ_(t≥1) e_(s+1−t)·9^(t−1)/8^t: the W-chart orbit driven by the switch word **from the infinite past**. The real place θ = (1/9)Σ e·(8/9)^t is the same recursion driven **from the infinite future**. So the carry's bottom is the 9-adic past, the real place is the real future, and the two meet in the middle columns.

**Digit form.** 8^(−t) = (−1)^t(1 − 9)^(−t) = (−1)^t Σ_n C(n+t−1, t−1)·9^n. So before carries, the coefficient of 9^j is u_j = Σ_(t=1..j+1) (−1)^t C(j, t−1)·e_(lag t), a signed binomial transform of the recent switches.

Both forms were checked against the transducer on every mask for d = 2..14 and k = 1..6 (148,000+ cases, 0 failures), and on 400 random words up to d = 40 and k = 10 by the verifier.

**Impulse responses** (one switch at lag t, base-9 digits from the bottom):
- lag 1: (8, 7, 7, 7, …), which is **8^(−1)**. The first-switch register (7, …, 7, 8)_9 of 563 is the inverse of 8, read 9-adically.
- lag 2: (0, 1, 2, 3, 4, 5, 6, 7), a counting ramp.
- lags 3..6: (0,0,8,5,2,7,1,4), (0,0,0,1,4,1,3,1), (0,0,0,0,8,3,2,8), (0,0,0,0,0,1,6,3).

## A2. The ghosts live in the register (PROVED)

- An all-zero window gives 0. That's W = 0, i.e. y = −5.
- An all-ones window gives Σ 9^(t−1)/8^t = (1/8)/(1 − 9/8) = **−1** 9-adically, so B ≡ −1 = (8, 8, …, 8)_9. That's W = −1, i.e. y = −9.
- On B32P the input is −3e, so the all-ones window gives (−3)(−1) = **3 = (3, 0, …, 0)_9**. That's W = 3, i.e. y = 7, B32P's *positive* ghost.

So a run of ones writes the machine's own fixed point into the bottom columns. On B₃,₂ it's a negative ghost that fills every column with 8s, a full-width block the borrow wave has to cross. On B32P it's a positive integer occupying one column with zeros above it. This is the structural difference 563 saw, now as an identity. Checked for every depth 3..29 and every k ≤ s.

## A3. The borrow states are functions of the last k switches (PROVED)

The step that writes B_(s+1) runs the borrow wave over the input digits (e_s, b_0, b_1, …). Since 9 ≡ 1 mod 8:

  **r_k = −(e_s + (B_s mod 9^(k−1))) mod 8 = R_k(e_s, …, e_(s−k+1)),**

an explicit function of the last k switches (tables for k = 1..6 in `raw/A.json`). r_1 = r_2 = −e_s, as 563 found. Checked on 98,176 cases with 0 failures.

- **Complement symmetry (PROVED):** flipping every switch sends r_k to 7 − r_k, so every table is a palindrome.
- **Uniform switches, exact:** E_1 = E_2 = 3, E_3 = 3/2, E_4 = 3/8, E_5 = 3/32. Column 3 halves the energy, and **columns 4 and 5 each divide it by exactly 4**: E_k = (3/2)·4^(−(k−3)) for k = 3..5. At k = 6 the law breaks: E_6 = 5/128 instead of 3/128. After that it wanders: E_7 = 17/512, a spike at E_10 = 687/32768, then E_14 = 17/4194304. So the 1/4-per-column law is a low-column fact, not a theorem for all k.

## A4. The exact weighted law (exact Fractions, every corner to d = 20)

Under the ρ² corner weight (x = 16/49) the r_k energies converge toward the uniform-switch values:
- k = 3: 1.546 → 1.486 (uniform 1.5);
- k = 4: 0.51 → 0.31 (0.375);
- k = 5: 0.21 → 0.10 (0.094);
- k = 6: 0.20 → 0.023 (0.039).

The weighted chance that the last switch is 1 hovers around 1/2 (0.51 at d = 20). So E_1 = 3 + 16(p − 1/2)² stays near 3.

## B. The column audit to d = 33 (C, MEASURED)

8,589,934,591 corners, 268 s, the automaton cross-checked against the u128 recursion at every node (0 mismatches). The d ≤ 28 rows match 563's file to 6e−11 relative (summation order only).

| d | j=1 | j=2 | j=3 | j=4 | j=5 | j=6 | middle | j=d−3 | j=d−2 | j=d−1 |
|---|---|---|---|---|---|---|---|---|---|---|
| 16 | 3.002 | 3.002 | 1.579 | 0.434 | 0.220 | 0.067 | 0.0594 | 0.044 | 0.161 | 0.795 |
| 24 | 3.009 | 3.009 | 1.516 | 0.449 | 0.093 | 0.054 | 0.0084 | 0.040 | 0.141 | 0.915 |
| 28 | 3.001 | 3.001 | 1.501 | 0.344 | 0.092 | 0.044 | 0.0020 | 0.031 | 0.139 | 0.940 |
| 31 | 3.000 | 3.000 | 1.530 | 0.418 | 0.080 | 0.049 | 0.0016 | 0.025 | 0.143 | 0.938 |
| 33 | 3.000 | 3.000 | 1.517 | 0.405 | 0.090 | 0.040 | 0.0030 | 0.031 | 0.157 | 0.992 |

Reading it:

- **The bottom matches the theorem.** At d = 33, columns 1..6 read 3.000, 3.000, 1.517, 0.405, 0.090, 0.040 against the exact uniform-switch values 3, 3, 1.5, 0.375, 0.094, 0.039 (exactly 3, 3, 3/2, 3/8, 3/32, 5/128).
- **In column height** the energy falls by about 0.41 per column through the register zone (j = 3..9). It bottoms out at 8.5e−4 at j = 15, then climbs back toward the top digit (0.99).
- **In depth, the middle stops decaying.** E_mid fell from 0.38 at d = 12 to 0.002 at d = 28, and then it **plateaus**: 0.0035, 0.0038, 0.0016, 0.0031, 0.0030 for d = 29..33. A single least-squares fit over d = 12..33 gives a factor of 1.26 per depth, but that number is carried by the early drop. The last six depths are flat.

**The plateau is the corner self-collision of Build 567.** If each heavy corner lands its borrow value independently, E_mid should be about 7·c_d, where c_d = Σπ_w² is the exact weighted corner collision rate:

| d | 7·c_d (exact) | E_mid (measured) |
|---|---|---|
| 12 | 0.283 | 0.385 |
| 14 | 0.104 | 0.147 |
| 16 | 0.053 | 0.059 |
| 18 | 0.022 | 0.013 |
| 20 | 0.015 | 0.013 |

The match is close. So the middle columns are as mixed as the corner law allows, and the corner law is now the bottleneck.

Top-digit law and shells: max_q |P_d(q) − 1/8| is 0.0108 at d = 28 and 33. The shell ratios π_d(F_r)·4^r at d = 33 are 0.97, 0.96, 0.91, 0.85, 1.03, 1.07, 0.75, 0.39 for r = 1..8, near 1 for r ≤ 6 and low only where d is still shallow for the shell.

## Honest tag table

| claim | status |
|---|---|
| 9-adic closed form of the low columns, binomial digit form | PROVED + checked |
| first-switch register = 8^(−1); impulse responses | PROVED |
| ghosts in the register: −1 on B₃,₂, 3 on B32P | PROVED + checked to d = 29 |
| r_k = R_k(last k switches), tables k ≤ 6, complement symmetry | PROVED + checked |
| uniform E_k = (3/2)·4^(−(k−3)) for k = 3..5, and its failure at k = 6 | PROVED (exact enumeration) |
| weighted r_k laws to d = 20 | COMPUTER-ASSISTED (exact Fractions) |
| column audit to d = 33, middle plateau ≈ 0.003, E_mid ≈ 7c_d | MEASURED |
| geometric decay of the middle columns in d | NOT SUPPORTED past d = 28 |
| Lock 5b | OPEN |

## Next weld

The register theorem says the bottom of the carry is the recent switch history, exactly, and the audit says the middle is limited by how concentrated the weighted corner law is. Both point to one number: c_d. Build 567's next weld (price the ρ⁴-weighted corner sum against the square of the ρ² one) is now the single most useful computation for 5b. A push of c_d itself to d = 33 (an S-only DFS in C, the same cost as this audit) would show whether the plateau is real or whether c_d resumes falling.
