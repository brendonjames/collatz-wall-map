# Build 563: the bi-base carry (Lock 5b, all shells)

**Short version: the same-cube all-r shell formula is PROVED and matches drainbridge553's exact drain polynomials on all 312 (d, r) pairs (d ≤ 14, r ≤ 12, B₃,₂ and B32P) with 0 mismatches. Its uniform mean is exactly 4^(−r), for every x and every phase. The bi-base 9 ↔ 8 automaton is PROVED too: dividing the carry by 8 is a right-to-left borrow wave across base-9 columns. Then the honest part. The two-place state (real interval × 2-adic residue) does NOT starve Build 562's witnesses. All three are reachable by explicit corners, so the worst-case envelope is still exactly 1. The 4^(−r) mean can't tell B₃,₂ from B32P either. What separates them is where the survivors sit in weight, and the column audit shows that cleanly, but only as a measurement.**

No 6/7 claim. Lock 5b is still "the uniform shell law for all d", and nothing here proves it. The verifier gives **23 PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `bibase563/` (`scripts/`, `raw/`, this file).

**Read-only deps used:**
- `drainbridge553/` (exact counts CNT[d][r][S] for B₃,₂ and B32P, the source of Z_d(x; F_r))
- `carrytransducer562/` (the transducer, the envelope witnesses)
- `weightcone557/`, `octalwedge554/` (histograms, through 562)
- `reposync411/` (name scan), `harness294/` (selftest), `milestone551/` (arena)

Nothing outside `bibase563/` was written. C was compiled and run in `/tmp` only, Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, and nothing was committed or pushed.

| file | what it does |
|---|---|
| `scripts/p563a.py` | Stage A, all exact. The W-chart, the range lemma, the leaf image, the Z_d(x; F_r) formula against 553, the 4^(−r) mean, the B32P ghost, the bi-base automaton, the digit-sum identity, the low-column register. Writes `raw/A.txt`, `raw/A.json`. |
| `scripts/p563b.py` | Stage B. The real place as a shift register, two-place reachability, the 562 witnesses realised by explicit corners, weighted bad-state mass, B₃,₂ vs B32P shell ratios, and the column audit read from the C output. Writes `raw/B.txt`, `raw/B.json`. |
| `scripts/colmix563.c` | The column engine. It builds every corner to d = 28 (268,435,455 nodes) with the bi-base automaton itself, cross-checked against the u128 recursion at every node (0 mismatches). It accumulates borrow-wave histograms, the top-digit law and ψ_r shell sums at x = 16/49. Ran in 12.8 s on 2 threads. Output: `raw/colmix_D28.txt`. |
| `scripts/verify563.py` | Fresh-code verifier. Writes `raw/verify.txt` (23/23). |

---

## Stage A1: the same-cube all-r shell-carry theorem (PROVED, and checked against 553)

Here's the picture. A depth-d corner w_d carries a base-9 carry B_d. Extending it by r more switches appends r more octal digits Q_d, …, Q_(d+r−1). The drain sum Z_d(x; F_r) counts the extended corners that land in the small window [2, 2·8^(d−1) + 1].

**(1) The range lemma.**
- If w_d = 0, every earlier switch was 0 and the carry is 0. While the new switches stay 0, w' stays 0. The first new 1 writes a 7 (Q = (−0 − 1) mod 8), so w' ≥ 7·8^(d−1). Either way w' never lands in the window.
- If w_d ≠ 0, it is at least 7 (the least nonzero corner is 7; the prompt's "≥ 2" is true but loose) and below 8^(d−1). Landing in the window then forces Q_d ∈ {0, 1} and every later digit to be 0.

Checked exhaustively on every (mask, d, r) with d + r ≤ 15: 393,220 cases, 0 mismatches.

**(2) A zero digit is a free step.** Q_s = 0 means B_s + ε ≡ 0 mod 8, so B_s mod 8 ∈ {0, 7} and ε = B_s mod 2. The 9^s·Q term drops out, leaving B_(s+1) = (9B_s + ε)/8. That is exactly the W-chart step: at most one switch value survives each zero digit.

**(3) The leaf image z_d(T) = 4B_(d+1) − 5.** The proof is one line once you notice that Build 562's transducer invariant is an exact *rational* identity:

  Σ_(j≤d) Q_j 8^(j−1) + Σ_(t≤d−1) ε_t 8^t / 9^(t+1) = 8^d B_(d+1) / 9^d.

With the higher digits zero, W_0 = w' satisfies 9^d W_0 + Σ ε_t 8^t 9^(d−1−t) = 8^d B_(d+1). The left side divided by 8^d is exactly the W-chart orbit after d steps, so W_d = B_(d+1). I checked it by literally running the machine d steps from T = 4(w_d + Q_d 8^(d−1)) − 5: 16,383 leaves on B₃,₂ and B32P (each with its own transducer), d = 2..14, 0 mismatches. The bound 1 ≤ B_(d+1) < 9^d/4 also held everywhere.

**(4) The formula.** Put n0 or n1 = 1 when the switch giving Q_d = 0 (or 1) exists and its new carry B_(d+1) passes r − 1 W-tests, and set ψ_r = (n0 + x·n1)/(1 + x). Then, as an exact integer polynomial in x:

  **Z_d(x; F_r) = x²(1 + x) Σ_(w ≠ 0) ψ_r(B_d(w)) x^(S_2(w−2))**

The x² is the 3 = 0b11 at the bottom of T = 4w' − 5. Dividing by x²(1 + x)·Zc_d gives the prompt's π_d^(x)(F_r). Here Zc_d is the full corner sum, with the zero corner at weight x^(3d−4).

**Against drainbridge553: 156 + 156 = 312 (d, r) pairs, d = 2..14, r = 1..12, B₃,₂ and B32P, 0 mismatches, coefficient by coefficient.** An independent Python copy of 553's tree also agrees with its stored counts on every pair.

**(5) The exact uniform mean (PROVED).** Fix the phase P = 9^d mod 8^r and let b run over the residues mod 8^r.
- Q_d = 0 happens for b ≡ 0 (ε = 0) and b ≡ 7 (ε = 1). Q_d = 1 happens for b ≡ 7 (ε = 0) and b ≡ 6 (ε = 1).
- Inside one residue class b = b0 + 8k, the new carry is constant + 9k mod 8^(r−1). That is a bijection in k, so the new carry is uniform.
- Each W-test keeps exactly 2 of 8 residues and pushes them on uniformly, by the same bijection.
- So the Q = 0 survivors and the Q = 1 survivors each number exactly 2^r, and the mean of ψ_r is 2^r(1 + x)/((1 + x)·8^r) = **4^(−r), for every x, every phase (it doesn't even need P ≡ 1 mod 8) and every r.**

Checked exhaustively: every odd phase mod 8^r for r = 1..4, plus phases 9^d for r = 5, 6, on both machines. That's 4,700 cases, 0 failures. The reduction "ψ_r depends only on (B_d mod 8^r, 9^d mod 8^r)" was checked on real carries with 0 mismatches.

**(6) The B32P contrast (PROVED).** On B32P the all-ones word has w = 3 and B_d = 3 at every depth. Then Q_d = (3·1 − 3) mod 8 = 0 and B_(d+1) = (27 − 3)/8 = 3. B32P's W-test keeps residue 3, and (9·3 − 3)/8 = 3, so ψ_r(3) = 1/(1 + x) for every r (checked r = 1..64).

Feed that into the formula and the ghost contributes x²(1 + x)·x/(1 + x) = **x³ to every shell**. That's exactly drainbridge553's mysterious constant x³ term in every B32P drain sum, now seen as one frozen carry. On B₃,₂ the same carry 3 gives Q ∈ {5, 4}, so ψ_r(3) = 0.

**What this buys, and what it doesn't.** The shell law is now a statement about one function ψ_r of the carry, with an exactly known mean of 4^(−r). But the mean is identical on B32P, because its test also keeps 2 of 8. **The mean can't be the thing that proves 5b.** What has to be controlled is the *ρ²-weighted* distribution of B_d mod 8^r. B32P puts a fixed weight-x share on one residue for ever. Lock 5b on B₃,₂ needs a proof that no residue class keeps a fixed weighted share as d grows.

## Stage A2: the bi-base 9 ↔ 8 automaton (PROVED)

Write B_s in base 9 and set the input digits (d_(s−1), …, d_0) = (b_(s−2), …, b_0, ε). Then 9B_s + ε = Σ d_j 9^j and 8B_(s+1) = Q_s·9^s + Σ d_j 9^j.

Dividing by 8 = 9 − 1 is a borrow wave running from the low column to the high one:

  r_0 = 0,  r_(j+1) = (r_j − d_j) mod 8,  c_j = r_(j+1) + ⌊(r_(j+1) + d_j)/8⌋.

**Theorem: c_(s−1)…c_0 are the base-9 digits of B_(s+1), and r_s = Q_s.**
- Proof: write r_(j+1) = r_j − d_j + 8k_j with k_j ∈ {0, 1}. Then the floor equals k_j, and 8c_j = d_j − r_j + 9r_(j+1).
- Multiply by 9^j and sum. The r-terms telescope: 8·Σ c_j 9^j = Σ d_j 9^j + r_s 9^s.
- Mod 8 that forces r_s ≡ −Σ d_j, which is Q_s, because 9 ≡ 1. So the sums match: Σ c_j 9^j = B_(s+1).
- Each c_j is a legal digit: k_j = 1 only when d_j > r_j, and then c_j = r_j − d_j + 9 ≤ 8.

**Digit-sum identity (PROVED):** summing the same relation gives 8(S_9(B_(s+1)) − Σ_(j=1..s) r_j) = Q_s + S_9(B_s) + ε. Since B ≡ S_9(B) mod 8, the top digit q(w_d) = (−B_d) mod 8 is literally the negated base-9 digit sum of the carry, mod 8.

**First switch (PROVED):** B_(s0+1) = (7·9^(s0) + 1)/8 = (7, …, 7, 8)_9, a full register of s0 digits.

All of this was checked on every transducer step of every mask to d = 14: 196,610 steps, 0 failures.

**New, found while reading the column audit: the low columns are a switch register (PROVED).** For s − 1 ≥ k, the term 9^(s−1)·Q vanishes mod 9^k, so 8B_s ≡ 9B_(s−1) + ε_(s−2) mod 9^k. By induction, B_s mod 9^k is a fixed function of the last k switches.
- In particular b_0(B_s) = 8·ε_(s−2), because 8⁻¹ = 8 mod 9.
- So r_2 = −(ε_(s−1) + 8ε_(s−2)) ≡ −ε_(s−1) = r_1 mod 8. **The bottom two columns of the borrow wave always agree.**

Checked on 49,120 cases with 0 failures. So the bottom of the base-9 register is the *recent switch history*. That mirrors the real place below, which is the recent *digit* history.

**B32P's ghost (PROVED):** its carry is (0, …, 0, 3)_9 at every depth (checked s = 2..29). The register is one column wide, and the borrow wave dies at column 0. On B₃,₂ the first switch fills every column. That's the clearest structural picture of the difference I have: B₃,₂'s carry is a full-width register that the borrow wave has to cross, and the ghost's is not.

## Stage B: the two-place operator at x = 16/49

### B0. The real place is the past (PROVED)

u_s = B_s/9^(s−1) ∈ [0, 1) obeys u_(s+1) = (Q_s + u_s + ε·9^(−s))/8. So the level-j real interval a_s = ⌊8^j u_s⌋ satisfies a_(s+1) = Q_s·8^(j−1) + ⌊a_s/8⌋, unless the tiny ε·9^(−s) term tips 8^(j−1)u_s over an integer.

In plain words, **the real interval at level j is a shift register holding the last j output digits.** Checked on 78,666 steps. There are no exceptions at j = 1, 2. At j = 3 the exceptions (1,638 of them) all sit at the very first step, s = 2, where 64/81 is not small.

The 2-adic residue B_s mod 8^m is the *future*: with the phase, it fixes the next m digits.

### B1a. Reachability: the witnesses are not starved

The state at depth s is (a, b = B_s mod 8^m, phase). With every corner enumerated to d = 19:
- (j, m) = (1, 2) and (2, 2) reach all 512 and all 4,096 pairs.
- (2, 3) reaches 32,758 of 32,768, and (3, 2) reaches 32,754 of 32,768.
- Every residue b is reached at d = 19 in all four cases.

Build 562's three witnesses:
- k = 1: (phase 1, carry 6) mod 64. Phase 1 recurs every 8 depths. At d = 8 two corners carry 6 mod 64. At d = 16 there are 506, spread over all 8 level-1 real intervals, and every one sends its whole window to q = 1.
- k = 2: (1, 49) mod 512. The first depth with that phase is 64, beyond enumeration. A seeded random search found an explicit corner after 224 words. It carries 49 mod 512 there, and all 4 window leaves land on q = 1.
- k = 3: (2225, 10) mod 4096. The phase first appears at depth 510 (the order of 9 mod 4096 is 512). An explicit corner was found after 647 words, and all 8 window leaves land on q = 1.

**So all three witnesses are REACHABLE, by explicit corners that the verifier re-runs. The two-place worst case is still exactly 1.** This is forced by the structure. The forward window reads only (b, phase), and the real interval is the past register, which the window never reads. Pairing with a can reweight residues but can't delete one that some corner reaches.

What the real place *does* change is the weights:
- The ρ²-weighted share of corners sitting on an all-q = 1 residue is 0.2259 at s = 8, against a uniform 0.1094. At s = 16 it is 0.0893, against the same uniform 0.1094. Other depths have no bad residues at all.
- The weighted mutual information between a and b falls with depth. For (1, 2) it goes 1.130 → 0.641 → 0.196 bits at d = 12, 16, 19. For (2, 3) it goes 4.13 → 3.65 → 2.63.

The past and future registers decouple as d grows (MEASURED).

### B1b. The column audit to d = 28 (C, MEASURED)

Character energy E_j = 8·Σ_r P_j(r)² − 1 of the last step's borrow wave (0 = uniform, 7 = a point mass):

| d | j = 1 | j = 2 | j = 3 | middle | j = d−3 | j = d−2 | j = d−1 |
|---|---|---|---|---|---|---|---|
| 8 | 3.033 | 3.033 | 1.546 | 0.512 | 0.208 | 0.201 | 0.808 |
| 16 | 3.002 | 3.002 | 1.579 | 0.059 | 0.044 | 0.161 | 0.795 |
| 24 | 3.009 | 3.009 | 1.516 | 0.008 | 0.040 | 0.141 | 0.916 |
| 28 | 3.001 | 3.001 | 1.501 | **0.002** | 0.031 | 0.139 | 0.940 |

Reading it:
- **The bottom two columns** carry only the last switch bit. That is the low-column register theorem: two equal-weight values give E = 3.
- **The middle columns mix fast.** The middle energy drops from 0.51 at d = 8 to 0.002 at d = 28.
- **The top column** (r_(d−1) = Q_(d−1), the digit just written) re-concentrates to about 0.94. That's close to the 0.99 you would get from the ρ² popcount weighting of one octal digit alone. It's the weight bias, not a structural lock.

The top-digit law max_q |P_d(q) − 1/8|: 0.3155 (d = 4), 0.0883 (d = 10), 0.0580 (d = 14), 0.0190 (d = 20), 0.0276 (d = 24), **0.0108 (d = 28)**. It's decaying, not monotonically.

The shell ratio π_d(F_r)/4^(−r) for r = 1..8:

| d | r=1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| 20 | 1.000 | 0.887 | 0.903 | 0.651 | 0.514 | 0.984 | 0.027 | 0.007 |
| 24 | 0.969 | 0.919 | 0.950 | 0.724 | 1.097 | 0.679 | 0.489 | 0.224 |
| 28 | 0.984 | 1.076 | 0.965 | 0.976 | 1.379 | 1.504 | 0.484 | 0.273 |

Against B32P (exact Fractions, d = 16) the r = 1..8 ratios are 2.59, 9.91, 39.1, 156, 626, 2502, 10009, 40037. That's a clean ×4 per shell: the frozen ghost.

**What I tested, and where it broke.** The ask was whether column mixing gives a *proved* bound |P(q) − 1/8| ≤ … or π_d(F_r) ≤ C(θ/4)^r with θ < 4γ that rejects B32P. It doesn't, yet:

- B₃,₂'s measured ratio sits near 1 for small r (θ ≈ 1 against the threshold θ* = 4γ). Deep shells read low only because d = 28 is shallow.
- That is all MEASURED. Mixing of the middle columns isn't a bound, because the window engine (562) shows a single carry residue can still push a whole k-window to q = 1. Mixing only says such residues carry little *weight*.
- The proof would need a weighted equidistribution statement for B_d mod 8^r. The automaton hands us the right object for it: each step is the same borrow wave across a register that the first switch filled completely, and B32P's register is one column. I don't have the inequality.

## Honest tag table

| claim | status |
|---|---|
| range lemma, zero digit = W-chart step, z_d(T) = 4B_(d+1) − 5 | PROVED + checked |
| Z_d(x; F_r) = x²(1+x) Σ ψ_r x^S vs drainbridge553, 312 pairs | PROVED + COMPUTER-ASSISTED match, 0 mismatches |
| E[ψ_r] = 4^(−r) for every x, every phase, every r (and on B32P too) | PROVED |
| B32P ghost carry 3 frozen, ψ_r(3) = 1/(1+x), the constant x³ in every shell | PROVED |
| bi-base automaton, digit-sum identity, first-switch register, low-column register | PROVED |
| real place = shift register of the last j digits | PROVED (exceptions only at s = 2) |
| 562's witnesses reachable (two-place envelope still 1) | PROVED by explicit corners |
| column energy, top-digit decay, shell ratios near 1 to d = 28 | MEASURED |
| uniform shell law (Lock 5b) | OPEN |

## Next weld

The live target is now one sentence: **the ρ²-weighted law of B_d mod 8^r is close to uniform, uniformly in d.** Three handles came out of this build:

1. B₃,₂'s carry register is full-width after the first switch, while B32P's is one column.
2. The bottom columns are exactly the recent switch history, which has a known product law under the weights.
3. The middle columns measurably mix to 0.002.

A proof that a borrow wave crossing a full register forgets its input at a geometric rate, in the weighted sense, would be the 5b engine. A frozen one-column register can't satisfy that, which is exactly how it would reject B32P.
