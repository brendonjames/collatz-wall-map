# Build 287: The superlinear {2,3} height theorem, the Pierpont lens ladder, and #406 weight 12

**Bottom line.**

1. **Φ(w)/w → ∞ is now PROVED for every w, from the irrationality of log₂3 alone.** This is your one-page greedy proof, checked step by step and run exactly. Build 283's oracle no-go ("no general {2,3} oracle with linear Φ can close #406") moves from HEURISTIC in the limit to **PROVED**.
   - Two small repairs to the brief's version:
     - The size threshold is ⌈V_K·log₂3⌉ + K + 4 bits, not 2V_K + K + 4. The brief's version is right but loose.
     - Φ should be defined as a max over equations with *at most* w + 1 terms, so that it is monotone without a padding argument.
   - Both "miracle properties" hold exactly on every instance: each greedy step shaves K + 2 bits, and every term exceeds the sum of all later ones, including the binary tail. Checked for K = 4, 6, 8 and N = 300, 600, 1200.

2. **An explicit rate, read off the exact continued fraction of log₂3 (COMPUTER-ASSISTED).** V_K is the number of powers of 3 needed so that every point of the circle is within 2^−(K+2) of some {v·log₂3}. Computed exactly (three-gap structure, cross-checked by brute force), V_K/2^K stays near 3 *except* where log₂3 has a big partial quotient:
   - the 23 makes V₉ jump to 6290 (12 × 2⁹);
   - the 55 makes V₁₇ jump to 3,159,793 (24 × 2¹⁷).

   That is exactly the brief's "giant partial quotient" worry made concrete. It gives explicit bounds such as Φ(w) ≥ 3.79(w − 93) − 1 (K = 4) and Φ(w) ≥ 12.6(w − 11,350,052) − 1 (K = 18), so Φ(w) ≳ w·log₂w/log₂3 in the computed range. Past it the rate is HEURISTIC, because it needs average control of the partial quotients, which nobody has.

3. **#406 weight 12 did not close in the 45-minute budget (COMPUTER-ASSISTED partial).** The weight floor stays at **≥ 12**.
   - The run produced 115 dead rows and **33 open leaves**, saved as a partial certificate in `raw/w12_cert287.json`.
   - **The lens primes weren't what failed.** The shallow nodes were. The empty pattern () has 11 free exponents. I decoded its survivors (L = 54, six primes, about 2³⁵), and every class overflowed with *random* relaxed multisets, not shadows of a real identity.
   - With 11 free terms, a node needs about log₂C(L+10, 11) bits of modulus: 2⁶³ at L = 162. The half-sums of the meet-in-the-middle (C(L+5, 6) ≈ 3·10¹⁰ at L = 162) don't fit in memory.
   - **So w = 12 needs the 3-stage fiber the brief sketched (L = 54 → 162 → lens), before lenses even matter.** I'm handing that to Build 290, which the queue already points at this.

4. **The shadow census is complete, and it's small (COMPUTER-ASSISTED).** Up to n = 300, the only 2ⁿ with base-3 digit sum ≤ 14 are n ≤ 14, 16, 17, 18, 20, 23, 24, 25 and 26. **Nothing above n = 26.** The weight-12 relaxed anchors are n = 16, 18, 23, 25 (digit sum exactly 12), plus the sum-10 and sum-8 ones split up (n = 24, 13, …). The deepest 2 sits at trit 15 (n = 25), so the anchors need lenses reading up to about **16 trits**.

5. **Pierpont lens table (COMPUTER-ASSISTED, 94 primes 2^a·3^b + 1, a ≤ 32, b ≤ 18).** The cheapest lens for each depth (depth = v₃(ord_ℓ 2), cost = ord_ℓ 3):

   | depth (trits) | lens ℓ | ord₃ |
   |---|---|---|
   | 8 | 52489 | 2187 |
   | 10 | 472393 | 78732 |
   | 11 | 8503057 | 1,062,882 |
   | 12 | 19131877 | 1,062,882 |
   | 13 | 57395629 | 4,782,969 |
   | 15 | 258280327 | 28,697,814 |
   | 16 | 86093443 | 86,093,442 |

   The cost of a lens grows like 3^depth, so the lift factor f = ord₃/162 hits 10⁴–10⁵ at depth 11–13. **That is the real wall for w = 12.** A deep lens is only usable at nodes with ≤ 2–3 free exponents.

6. **Base-5 weight 8 also stays partly open (COMPUTER-ASSISTED partial).** 17 dead rows close every branch except (1,) and (1, 3) at level 10.
   - Brute force finds only n = 0 up to 3000.
   - 20 planted solutions survive their rows.
   - The base-5 harvest is thin (47 primes ≤ 4·10⁶ with ord₂ = 2^a·5^b), so this is a lens shortage, not a sign of a solution.

**Standing wall:** unchanged.
- #406 weight floor **≥ 12**;
- loop floor 10,781,274 ups;
- #406 count ≤ 2N^(log₃2);
- A_Q floors (≥ 11 on counterexamples; A_Q(W₃(2ⁿ)) ≥ 8 for n ≥ 23);
- μ*_m exact; real tube empty on ξ ∈ [6, 512].

**New PROVED benchmark:** Φ(w)/w → ∞ for non-degenerate {2,3} equations. **No wall break.**

Folder: `lens287/`.
- Scripts in `scripts/`:
  - `lens287.py` with modes `P0`, `E1` and `E3`;
  - `wdriver287.py W KMAX TL`, the Build 285 driver plus the lens ladder and incremental saves.
- Output in `raw/`:
  - `P0.txt`, `E1.txt`, `E3.txt`, `E3_run.txt`, `E3_base5_w8_cert.json`;
  - `w12_cert287*.json`, `w12_run287*.txt`.
- All arithmetic is exact: big integers, Fractions, and a 640-bit fixed-point log₂3 with a proved one-sided error (< 2^−600 over all v ≤ 2²³).

---

## P0. Premise checks (`raw/P0.txt`)

### P0.1 The greedy step (exact, all pass)

| K | V_K | N | terms | each step shaves ≥ K+2 bits | \|T_(j+1)\| < 2^−K\|T_j\| | super-increasing incl. tail |
|---|---|---|---|---|---|---|
| 4 | 52 | 300 / 600 / 1200 | 84 / 142 / 254 | ✓ | ✓ | ✓ |
| 6 | 252 | 300 / 600 / 1200 | 205 / 247 / 353 | ✓ | ✓ | ✓ |
| 8 | 664 | 300 / 600 / 1200 | 244 / 492 / 614 | ✓ | ✓ | ✓ |

The term counts at small N are dominated by the binary tail (about 1.585·V_K bits). That is why bigger K only pays off at bigger N.

### P0.2 Shadow census, n ≤ 300 with S₃(2ⁿ) ≤ 14

| n | S₃ | trits | positions of the 2s |
|---|---|---|---|
| 16 | 12 | 11 | 1, 4, 5, 6, 7 |
| 17 | 14 | 11 | 0, 5, 6, 7, 10 |
| 18 | 12 | 12 | 4, 6, 7 |
| 20 | 14 | 13 | 7, 9, 10, 11 |
| 23 | 12 | 15 | 0, 6, 11, 13 |
| 24 | 10 | 16 | 10 |
| 25 | 12 | 16 | 0, 2, 6, 8, 15 |
| 26 | 14 | 17 | 10, 14 |

(n ≤ 14 all have S₃ ≤ 10.) **Nothing at all from n = 27 to 300.** As in Build 285, every 2 has to be split by the pattern tree, and a shadow anchored at the top 2 (trit 15 for n = 25) needs a lens that reads n to about 16 trits.

### P0.3 The Pierpont ladder

94 primes in the box. The full table is in `raw/P0.txt`. The key fact is that **ord_ℓ(3) ≥ 3^(depth−1) for every one of the 94 lens primes** (MEASURED on the table): you can't buy deep reading of n cheaply. Each extra trit of depth costs a factor of about 3 in the lift period.

---

## E1. The superlinear height theorem (`raw/E1.txt`)

**Theorem E1 (PROVED).** Let Φ(w) be the largest height (max exponent) of a non-degenerate equation Σ_(i=0..w′) ±2^(u_i)·3^(v_i) = 0 with w′ ≤ w, where non-degenerate means no vanishing proper subsum. Then **Φ(w)/w → ∞**.

*Proof.*
1. **Density.** log₂3 is irrational, because 2^a = 3^b forces a = b = 0. Among 0, θ, 2θ, …, Mθ mod 1, two are within 1/M. Their difference is a nonzero multiple of θ within 1/M of an integer, and its multiples step around the circle in steps below 1/M. So {vθ} is dense. Fix K ≥ 2, put d = 2^−(K+2), and let V_K be finite with every α within d of some {vθ}, v ≤ V_K.
2. **One greedy step.** For R > 2^(⌈V_K log₂3⌉+K+4), pick v ≤ V_K with {vθ} within d of {log₂R}, and let u be the nearest integer to log₂R − v·θ (u ≥ 0 by the size of R). Then |log₂R − log₂(2^u·3^v)| < d, so |R − 2^u·3^v| < (2^d − 1)·R ≤ d·R.
3. **The cascade.** Start at R₀ = 3^N. Set T_j = sign(R_(j−1))·(nearest 2^u·3^v) and R_j = R_(j−1) − T_j. Stop when |R_m| < 2^(⌈V_K log₂3⌉+K+4), and write R_m in binary, all with one sign.
4. **Super-increasing.** We have |T_j| ≥ (1−d)|R_(j−1)|, |T_i| ≤ (1+d)|R_(i−1)| and |R_i| < d·|R_(i−1)|. So Σ_(i>j)|T_i| + |R_m| ≤ |R_j|·(1+d)/(1−d) + |R_j| < 3|R_j| < 3d/(1−d)·|T_j| < |T_j|. Inside the binary tail, each power exceeds all smaller ones.
5. **Non-degeneracy.** A super-increasing signed sum has no vanishing nonempty subsum, because its largest term dominates. A proper subset containing 3^N sums to the complementary T's, which are nonzero by the same argument.
6. **Counting.** m ≤ N·log₂3/(K+2) + 1 and the tail has ≤ ⌈V_K log₂3⌉ + K + 4 terms. So w ≤ N·log₂3/(K+2) + C_K, which gives **Φ(w) ≥ (K+2)(w − C_K)/log₂3 − 1**. Since K is arbitrary, liminf Φ(w)/w = ∞. ∎

**Explicit V_K (COMPUTER-ASSISTED; exact).** V_K comes from the three-gap structure of {vθ}: with r·q_k + q_(k−1) points the largest gap is δ_(k−1) − (r−1)·δ_k. The formula was checked against a brute-force sorted gap computation for every N ≤ 3000.

| K | 2 | 4 | 6 | 8 | **9** | 10 | 12 | 14 | 16 | **17** | 18 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| V_K | 11 | 52 | 252 | 664 | **6290** | 11610 | 15600 | 47467 | 190536 | **3159793** | 7161070 |
| V_K/2^K | 2.8 | 3.3 | 3.9 | 2.6 | **12.3** | 11.3 | 3.8 | 2.9 | 2.9 | **24.1** | 27.3 |

The partial quotients of log₂3 begin 1; 1, 1, 2, 2, 3, 1, 5, 2, **23**, 2, 2, 1, 1, **55**, 1, 4, 3, … Each big one leaves a stubborn gap that takes a whole convergent denominator to fill.

**Rate (COMPUTER-ASSISTED in range).** Φ(w) ≥ 3.79(w − 93) − 1 (K = 4) already beats the #406-relevant line 1.585w for w > 161. For K = 18: Φ(w) ≥ 12.6(w − 11,350,052) − 1. Choosing K ≈ log₂w − log₂log₂w where V_K ≈ 3·2^K gives **Φ(w) ≳ w·log₂w/log₂3 across the computed range**. HEURISTIC beyond it.

**Cascade instances (exact).** For N = 100 to 6400, the greedy cascade at the best K gives N/w = 3.0 → 5.9 and N/(w·log₂w) ≈ 0.57–0.64. These are worse than Build 283's tuned cascades (0.9–1.1), which is expected: the greedy proof spends a fixed binary tail of about 1.6·V_K bits. The proof needs only the order of growth.

**What it means for #406.** #406 needs Φ < 1.585w at the relevant weights (Build 283). Every general {2,3} oracle is now *proved* to be superlinear, so no oracle covering general mixed {2,3} equations can close #406. An oracle would have to exploit the pure-power-of-3 structure, and that is #406 itself.

---

## E2. #406 weight 12 (`raw/w12_*`)

**Setup.** `wdriver287.py` is Build 285's driver with three changes:
- the lens ladder is added to the extras: [8503057, 39367, 52489], [19131877, …], [57395629, 19131877, 487], [258280327, …], [86093443, …];
- the cap on deep lifts is raised to f^h ≤ 2·10⁸;
- the certificate is saved after every row.

I ran it with KMAX = 18 and a time limit of 2700 s.

**Result (COMPUTER-ASSISTED partial): 115 dead rows and 33 open leaves. The certificate is not closed.**
- **The empty-pattern family.** () and its children (9,), (10,), (11,), (6,), (7,), … with 9–11 free exponents survive every plain menu all the way to level 18. Their many sub-branches with one more fixed small exponent die easily: L = 12 or 48, 4–9 primes.
- **The (6, 7) branch.** It is open at every level from 8 to 18. That is the depth-first tail that hit the clock.
- **Untouched.** (1,), (2,) and (1, 2) were reached only after the time limit (open at level 2). (3,), (4,) and (5,) were cut by the clock too.

**Why () survives (MEASURED by decoding).** At L = 54, J = 3 with primes 7, 13, 19, 37, 109 and 433 (about 2³⁵), the classes n ≡ 0 and n ≡ 2 mod 4 *each* overflow a cap of 20 survivors. The survivors look generic: (7, 8, 21, 22, 22, 24, 24, 26, 28, 28, 34), (0, 1, 11, 17, 18, 26, …). They come in translated families (the first two differ by +4 in every slot), which is the n-class rotation and not a hidden identity.
- The count matches chance: about C(64, 11)/2³⁵ ≈ 20 per class.
- **This is a modulus-size problem, not a shadow problem.** The shadow census says the real anchors (n = 16, 18, 23, 24, 25) all use small exponents, so they live under (1,), (2,) and similar patterns, which the run never reached.

**What closing w = 12 takes** (handed to Build 290):
1. A three-stage fiber for 10–11 free terms. Base L₀ = 54, about 2³⁵, with half-sums C(59, 6) = 4.5·10⁷, then a lift to 162, then a lift to the lens primes.
2. Lenses for the five anchors. The deepest 2 is at trit 15 (n = 25), so the lens must read about 16 trits. The cheapest options are 86093443 (ord₃ = 2·3¹⁶) or 258280327, usable only once ≤ 2 free terms remain.
3. A wall-clock budget of hours, not 45 minutes. The w = 10 tree had 19 rows; w = 12 already has 115 with most of it unexplored.

---

## E3. Base-5 {0,1} weight 8 (`raw/E3.txt`, `raw/E3_run.txt`)

- **Rows.** 17 dead rows, all with the light engine (L = 25, four primes, about 2²⁷).
- **Open leaves.**
  - **(1,) at level 10, 6 free:** 2ⁿ = 1 + 5 + six powers of 5 above 5¹⁰.
  - **(1, 3) at level 10, 5 free.**
- **Checks.** Every row re-runs to 0 from a cold cache. All 792 seven-subsets of {1..12} land on a row (vacuous for the open leaves, which need exponents above 10). 20 planted solutions of c·2ⁿ = 1 + 7 powers of 5 survive. Brute force up to n = 3000 finds only n = 0.
- **Diagnosis (HEURISTIC).** These are the base-5 cousins of the 2²⁴ shadow. The 5-adic pin fixes n mod 4·5¹⁰, but the 47 pool primes read n to at most a few 5-adic digits. So they can't tell the pinned class from a nearby small n. A 5-adic lens ladder (primes 2^a·5^b + 1 with high 5-power in ord₂ and small ord₅) is the fix, exactly as on the 3-adic side.

---

## Lethal-control gauntlet

| Control | E1 (height theorem) | E2 (#406 w = 12) | E3 (base 5) |
|---|---|---|---|
| **Planted solutions** | n/a | Not run: the certificate is not closed | 20/20 survive |
| **Base 4** | {2,4}: log₂4 = 2 is rational, so the density step fails and the theorem is FALSE there. Correctly, nothing is claimed | 2ⁿ is always {0,1} in base 4. Build 282's control stands | n/a |
| **Base 5** | log₂5 is irrational, so the same theorem holds for {2,5} | n/a | Partial (above) |
| **5x+1, −1/−5/−17, B₃, B₃,₂, halving, 76/5, 251/13** | n/a: E1 is about {2,3} equations, not dynamics. The negative 3x+1 cycles *are* {2,3} identities (e.g. 3·(−1)+1 = −2), all of bounded height, consistent with Φ finite | n/a | n/a |

## Verdict and Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Greedy super-increasing step; Φ(w)/w → ∞ | PROVED | A (meta no-go on the oracle class) | — | No: it shuts the general-oracle door for good |
| V_K table, explicit Φ lower bounds | COMPUTER-ASSISTED | A | — | No |
| Φ(w) ≍ w log w for all w | HEURISTIC (needs partial-quotient control) | — | — | No |
| Shadow census n ≤ 300 | COMPUTER-ASSISTED | D | finite | No |
| Pierpont lens table | COMPUTER-ASSISTED | D (tooling) | — | No |
| #406 weight 12 | COMPUTER-ASSISTED partial: 115 rows, 33 open leaves | D | — | No |
| Base-5 w = 8 | COMPUTER-ASSISTED partial, 2 open leaves | D | — | No |
| Unbounded-weight 2ⁿ ∈ 𝒞₃ | OPEN | — | aperiodic | **Still the empty cell** |

### Standing benchmarks

| Benchmark | After Build 286 | After Build 287 |
|---|---|---|
| Collatz loop floor | 10,781,274 ups | unchanged |
| #406 count / weight floor | ≤ 2N^(log₃2) / ≥ 12 | unchanged (w = 12 partial) |
| #406 annihilator floors | A_Q ≥ 11, A_Q(W₃(2ⁿ)) ≥ 8 | unchanged |
| General {2,3} oracle | linear Φ refuted at tested w | **Φ(w)/w → ∞ PROVED** |
| μ*_m, real tube | exact / empty on [6, 512] | unchanged |
| Wall break | No | **No** |

## Corrections recorded

1. The greedy threshold is ⌈V_K·log₂3⌉ + K + 4 bits, not 2V_K + K + 4. The brief's version is valid but loose.
2. Φ should be the max over at most w + 1 terms, so that it is monotone.
3. The brief's "Kronecker gives V_K" is right but says nothing about size. The exact table shows V_K/2^K jumping to 12 and 24 at the partial quotients 23 and 55.
4. Shadow census: there is nothing with S₃ ≤ 14 between 27 and 300. The anchor list is final for this weight range.

5. The brief's "lens primes are the bottleneck for w = 12" is true only for the deep anchor branches. The first wall is the shallow 11-free-exponent nodes, which need a bigger engine.

## On the bench

1. **The 3-stage fiber for w = 12** (Build 290 E2). This is the concrete design above, with `raw/w12_cert287.json` as the starting tree.
2. **A 5-adic lens ladder** for base-5 w = 8: primes 2^a·5^b + 1 with large v₅(ord₂).
3. **A sharper Φ rate.** The greedy proof pays a fixed binary tail of about 1.6·V_K bits. Replacing the tail with a second greedy level (approximating with V_(K/2)) should recover Build 283's N/(w log w) ≈ 1.
