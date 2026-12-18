# Build 437 — birthsieve437: the freeze for every good prime, the legal-birth sieve, and the glue law

Harvests Build 385. Read-only deps: `pastfuture385/`, `halftube334/`, `etastar380/`, `mirrorbreak386/`, `reposync411/`, `harness294/`.

## What came out of the shop

1. **The top-coefficient freeze is now a theorem for every odd prime where 2 generates the units mod p² (PROVED).** The whole thing runs on one integer per prime. Write 2^((p−1)p^(k−1)) = 1 + p^k·w_k. Then w_k stops moving mod p² from k = 2 on. The top coefficient of digit k of 2ⁿ is (−1)^k·S_p, with S_p one fixed nonzero number per prime. For the ten primes below 62 it is 1, 3, 1, 9, 10, 14, 17, 27, 33, 9. Direct sums and full polynomial interpolation agree everywhere we could reach.
2. **The legal-birth sieve works and is exact. It is NOT the 2× speedup 385 hoped for (MEASURED).** The record identity holds on every decade from 1 to 16: same T_max, same least champion, and the same list of all 30 global records. But the wall-clock gain is only 1.08–1.22×. The prune can only bite once a residue class is down to one integer, and by then most of the tree's work is already done. On a decade-17 slice the fair speedup is about 1.0×. A side discovery is worth more: skipping empty residue classes speeds up thin slices 1.8× on its own.
3. **The j-step glue law has an exact engine, and it lands on 385's census to 5 digits.** The past and future of a head split into two independent numbers. One is a **headroom** H that the past letters build. The other is the downstream word's **final tail sum** R. The whole past glues iff R < H. That gives G_j ≈ 0.8982·(3/4)^j. The conditional glue rate converges to **g∞ = 0.579083**, so G_j/S_j → g∞ and G_j·(4/3)^j → c_open·g∞ = 0.89818. The same machine predicts 385's "whole past glues" fraction as 0.46478. The census measured 0.46473.

---

## P0. The freeze theorem (`scripts/p0_437.py`, `raw/P0_freeze.txt`) — PROVED, plus COMPUTER-ASSISTED checks

### Setup (same as 385)

Write n = r₀ + (p−1)·Σ_{j<k−1} a_j p^j, with r₀ ∈ {0..p−2} and a_j ∈ 𝔽_p. Let d_k(2ⁿ) be base-p digit k of 2ⁿ. As a function on that box it is one polynomial of degree ≤ p−2 in r₀ and ≤ p−1 in each a_j. Two finite-difference facts pick off the top corner:

- **Leading coefficient on p−1 points {0..p−2}.** The interpolating polynomial's top coefficient is Σ_c f(c)/Π_{c'≠c}(c − c'). Over 𝔽_p the product of (c − c') over *all* c' ≠ c is −1. The box is missing exactly one point, c' = −1, so the product over the box is −1/(c+1). The top coefficient is therefore **−Σ (c+1) f(c)**.
- **The a^(p−1) coefficient on all of 𝔽_p** is −Σ_a f(a). Each point's indicator 1 − (x − a)^(p−1) contributes −1 to it.

Stack k of them (one r₀ and k−1 a's). The coefficient of r₀^(p−2)·Πa_j^(p−1) is

  c_k = (−1)^k · S_k,  S_k = Σ_{n < (p−1)p^(k−1)} ψ(n) d_k(2ⁿ) mod p,  ψ(n) = (n mod (p−1)) + 1.

### The closed form (PROVED for every k ≥ 1)

Let L = (p−1)p^(k−1) and g = 2^(p−1). Write n = r + (p−1)m with m < N = p^(k−1). Let U_n = 2ⁿ mod p^k and V_n = 2ⁿ mod p^(k+1). Digit k is exactly (V_n − U_n)/p^k, so

  p^k Σ ψ d = Σ ψ V − Σ ψ U  (an exact integer identity).

- **The U side.** Because 2 generates the units mod p², the powers g^m for m < N hit every residue ≡ 1 mod p in [0, p^k) exactly once. So for fixed r, the U_n are all the residues ≡ c_r = 2^r mod p, and they sum to N·c_r + pN(N−1)/2.
- **The V side.** Modulo p^(k+1), Σ_m V_n ≡ 2^r·Σ_{m<N} g^m. The integer X = Σ g^m satisfies X·(g − 1) = g^N − 1, that is X·p·w₁ = p^k·w_k. So X ≡ p^(k−1)·w_k·w₁⁻¹ mod p^(k+1). This needs w₁ to be a unit mod p, which is exactly "2 generates mod p²".
- **Sum over r with weight r+1.** Σ_{r<p−1} (r+1)2^r = (p−2)2^(p−1) + 1 =: A. The leftover p(N−1)/2·Σ(r+1) term is p²·(integer), because N is odd and p−1 is even. Divide by p^(k−1):

  **p·S_k ≡ A·w_k·w₁⁻¹ − B (mod p²),  B = Σ_{r=0}^{p−2} (r+1)(2^r mod p).**

### The freeze (PROVED for every k ≥ 2)

Start from (1 + p^k w)^p = 1 + p^(k+1)w + C(p,2)p^(2k)w² + C(p,3)p^(3k)w³ + … and divide by p^(k+1):

- The second term leaves (p−1)/2 · p^k · w², which is divisible by p² once k ≥ 2.
- The third term leaves C(p,3)·p^(2k−1). For p > 3, C(p,3) carries its own factor of p. For p = 3, 3^(2k−1) ≥ 3³. Either way it is 0 mod p².
- Every later term is smaller still.

So **w_{k+1} ≡ w_k (mod p²) for all k ≥ 2.** At k = 1 the second term is only divisible by p, so the freeze starts at k = 2, not 1. With the closed form, S_k is the same nonzero number for all k ≥ 2. The top degree is always the maximum possible, (p−2) + (k−1)(p−1).

**Even slice (r₀ = 0).** The same computation with only r = 0 gives pE_k ≡ w_k/w₁ − 1 + p/2 (mod p²). The coefficient is (−1)^(k−1)·E_k.

### Numbers (`raw/P0_freeze.txt`)

| p | w₁ mod p | w_p = w₂ mod p² | frozen k = 2..200 | S_p (k ≥ 2) | E_p | direct sums |
|---|---|---|---|---|---|---|
| 3 | 1 | 7 | ✓ | 1 | 1 | k = 2..9 ✓ |
| 5 | 3 | 18 | ✓ | 3 | 4 | k = 2..6 ✓ |
| 11 | 5 | 16 | ✓ | 1 | 9 | k = 2..4 ✓ |
| 13 | 3 | 3 | ✓ | 9 | 12 | k = 2..4 ✓ |
| 19 | 3 | 174 | ✓ | 10 | 18 | k = 2, 3 ✓ |
| 29 | 1 | 755 | ✓ | 14 | **0** | k = 2, 3 ✓ |
| 37 | 1 | 1222 | ✓ | 17 | **0** | k = 2, 3 ✓ |
| 53 | 36 | 990 | ✓ | 27 | 9 | k = 2 ✓ |
| 59 | 8 | 2191 | ✓ | 33 | 26 | k = 2 ✓ |
| 61 | 36 | 2293 | ✓ | 9 | 13 | k = 2 ✓ |

- **Full tensor interpolation** solves for every coefficient of the box polynomial, with no shortcuts. It ran on (p, k) = (3,4), (5,3), (11,2), (11,3), (13,2), (13,3), (19,2), (29,2). Every one has exactly one top monomial, r₀^(p−2)Πa^(p−1), with exactly the predicted coefficient.
- p = 3 and p = 5 reproduce 385: c = (−1)^k, and S = 3 ↔ 2·(−1)^(k−1).
- **Funny corner.** For p = 29 and p = 37 the *even slice* vanishes (E = 0), while the full top coefficient is still nonzero. Those two primes have w₁ ≡ 1, and w_p lands exactly where w_p/w₁ ≡ 1 − p/2 mod p². The even slice is not a safe probe in general. The full weighted sum is.
- At k = 1 there is no freeze, and the direct values differ from S_p. For example (S₁, E₁) = (4, 0) at p = 5. That matches the proof: the freeze starts at 2.

---

## E1. The legal-birth sieve (`scripts/birthsieve437.c`, `scripts/run437.py`)

### What is pruned (rules PROVED in 385)

Take an integer x with an integer parent (x ≢ 1 mod 3). The parent is x₋₁ = (2x − τ₀)/3, with τ₀ = 2x mod 3.

- **τ₀ = 0** (x ≡ 0 mod 3): T(x₋₁) = T(x) + 1, exactly. x is never a record, and never the least champion of a range that contains its parent.
- **τ₀ = 1** (x ≡ 2 mod 3): T(x₋₁) = T(x) + 1 iff Φ₀(T−1) < 3/4, where Φ₀(m) = Σ_{s<m} ε_s(2/3)^s. Call these x **glued**. They are shadows of their parent.

The engine is the 380 residue tree with its stepping untouched. There are three modes:

- **MODE 0** is the plain engine.
- **MODE 1 (range-legal)** prunes τ₀ = 0 when the parent is in range, and drops glued x when the parent is in range. Range T_max and the least champion must come out identical.
- **MODE 2 (record-legal)** prunes and drops unconditionally. The global record list must come out identical.

The prune fires on any class that has exactly one integer left in [K₀, K₁], *before* that integer is stepped. The Φ test runs in long double on the first 100 letters. It carries an explicit tail bound of 3·(2/3)^100 and a 10⁻¹² guard band, and anything inside the band is flagged (`PHITIE`). There were **0 PHITIE flags in the whole campaign**. That is no accident: Φ = 3/4 exactly is impossible, because 4·Σε_s 2^s 3^(m−1−s) is even and 3^m is odd.

**LAZY mode** runs the Φ test only when the death step could matter (T ≥ THR, or T ≥ the thread's running max). It gives identical outputs at a fraction of the cost. The full-accounting run (`raw/E1_decades_full.txt`, non-lazy) checks conservation: histogram + pruned + glued = range size, exactly, on every decade.

### Record identity, decades 1–16 (COMPUTER-ASSISTED; `raw/E1_decades_full.txt` d1–15, `raw/E1_bench_lazy.txt` d13–16)

| decade | T_max | least champion | MODE 1 identical | global records in the decade (MODE 0 = MODE 2) |
|---|---|---|---|---|
| 1 | 12 | 4 | ✓ | 1, 4 |
| 2 | 25 | 53 | ✓ | 53 |
| 3 | 29 | 149 | ✓ | 149 |
| 4 | 39 | 8101 | ✓ | 8101 |
| 5 | 38 | 12152 | ✓ | — |
| 6 | 47 | 690773 | ✓ | 314633, 640973, 690773 |
| 7 | 58 | 9547742 | ✓ | 1227412, 4607950, 9547742 |
| 8 | 60 | 60983717 | ✓ | 13272845, 60983717 |
| 9 | 75 | 396683704 | ✓ | 119104516, 283098377, 396683704 |
| 10 | 77 | 5328275054 | ✓ | 3097089134, 5328275054 |
| 11 | 93 | 27255143437 | ✓ | 14007075598, 27255143437 |
| 12 | 99 | 704731028141 | ✓ | 704731028141 |
| 13 | 106 | 8255931584461 | ✓ | 4 records, ending 8255931584461 |
| 14 | 109 | 62715017180782 | ✓ | 62715017180782 |
| 15 | 120 | 119619616250377 | ✓ | 119619616250377 |
| 16 | 137 | 9850069454682037 | ✓ | 2779969811218384 (121), 4473844327117093 (130), 9850069454682037 (137) |

All 30 global records below 10^16 come through the record-legal sieve. Decade 5's champion 12152 (T = 38) is not a global record, because decade 4 already holds 39. MODE 2 correctly drops it and reports 35320 (T = 36) as the best *legal* birth there. In decade 16 the 5 overflow cells go to the exact big-integer fallback, with the same legal filter applied in exact fractions.

### Speed: the honest benchmark (MEASURED, 4 cores)

| range | MODE 0 wall | MODE 1/2 wall | speedup | nodes saved | integers pruned (τ₀ = 0) |
|---|---|---|---|---|---|
| decade 13 | 4.09 s | 3.67 s | 1.12× | 16.6 % | 24.7 M |
| decade 14 | 17.6 s | 14.5 s | 1.21× | 16.0 % | 94.3 M |
| decade 15 | 70.6 s | 57.8 s | 1.22× | 14.9 % | 361 M |
| decade 16 | 217.6 s | 201.0 s | 1.08× | 16.6 % | 1.40 G |
| decade-17 slice [1.4, 1.5)·10^16, fair baseline | 52.0 s | 56.6 s (MODE 2) | 0.92× | 20.2 % | 407 M |

**Why it isn't 2×.** A residue class mod 2^t holds integers of all three classes mod 3 until it is down to one member. The tree's shared upper levels serve all three at once, and there is nothing to prune until the very bottom. The prune only saves the stepping of lone integers. That is ~30 % of the "singles" and ~16 % of the nodes, which after bookkeeping overhead is a 1.1–1.2× wall gain. In "yes, and" terms: the law is right, and it does cut a third of the *integers*. But the work in this engine lives in *classes*, and the mod-3 cut runs across the grain of the mod-2^t tree.

**Side discovery: the empty-class cut (MEASURED).** The 380 engine skips a class only when its residue is ≥ K₁. In a thin slice it walks many classes with **zero** members inside [K₀, K₁]. Skipping those (`EMPTYCUT=1`, pure bookkeeping, every count unchanged) takes the decade-17 slice from 94.3 s to 52.0 s (1.81×), and its node count from 14.2 G to 4.66 G. The first slice run without it is kept in `raw/E1_d17_slice_rawbaseline.txt`. That's the speedup to keep for any future sliced decade-17/18 sweep.

**The decade-17 slice itself.** The plain engine finds exactly one cell with T ≥ 134 in [1.4, 1.5)·10^16, the straggler 14,775,104,182,023,056 (T = 136). The record-legal sieve throws it out, as it should: it is glued, and its parent is the 137. The best legal birth in the slice is 14,759,684,991,325,453 at T = 126. So **this slice holds no hidden sibling of the 137**: no second cell at T ≥ 134, legal or not.

---

## E2. Iterating the glue (`scripts/e2_437.py`, `scripts/glue437.c`, `raw/E2_glue.txt`)

### The mechanism (PROVED, checked per integer in C2)

T depends only on the parity word ε₀ε₁…, and the prefix rule is: the cell dies at the first length T at which some tail Σ_{s=t}^{T−1} ε_s(2/3)^(s−t) reaches 3/2. Pull the starting points apart at j:

- the starts t ≥ j are the downstream integer F^j(h)'s own business. They give its death time and, at its last live step, its tail sum **R = Φ(T−1)**;
- each start t < j adds a fixed past amount, plus (2/3)^(j−t)·(the downstream tail).

So the past survives exactly as long as the downstream does iff

  **R < H_j,  H_j = min_{t<j} (3/2 − r_t(j))·(3/2)^(j−t),**

and the past headroom runs as a one-line machine:

  **H₁ = (3/2)(3/2 − ε₀),  H_{j+1} = (3/2)(min(H_j, 3/2) − ε_j),  head alive iff H > 0.**

For j = 1 with ε₀ = 1 (an odd head), H = 3/4. That is 385's Φ < 3/4 law exactly. For ε₀ = 0, H = 9/4 > every R, and the step always glues. That is the τ₀ = 0 law. The past letters and the downstream word use disjoint letters, so under uniform letters **H and R are independent**:

  G_j = P(T(h) = T(F^j h) + j) = Σ_states P(H_j = H)·P(R < H).

The headroom chain is tiny: only j + 6 distinct states at step j. The same chain on its own gives the survival S_j = P(H_j > 0). Run to j = 120, it reproduces **c_open = 1.5510451884** to 5·10⁻¹¹ (C4c). The R law is enumerated exactly to depth 46 in C, with integer comparisons only. The unresolved mass is 2.8·10⁻⁶, and it is carried as an error bar.

### Numbers (COMPUTER-ASSISTED for each j; the limit's convergence is MEASURED)

| j | S_j | G_j | G_j·(4/3)^j | g_j = G_j/S_j |
|---|---|---|---|---|
| 1 | 1 | 0.690856 | 0.92114 | 0.69086 |
| 2 | 0.75 | 0.536284 | 0.95339 | 0.71505 |
| 4 | 0.5 | 0.287963 | 0.91011 | 0.57593 |
| 8 | 0.15625 | 0.0898559 | 0.89755 | 0.57508 |
| 12 | 0.0490723 | 0.0284384 | 0.89778 | 0.57952 |
| 16 | 0.0155334 | 0.00900241 | 0.89821 | 0.57955 |
| 20 | 0.00491810 | 0.00284880 | 0.89833 | 0.57925 |
| 25 | 0.00116730 | 0.000675961 | 0.89824 | **0.579082–0.579084** |

- **P(R < 3/4) = 0.381712**, which is the one-step glue rate of an odd head. G₁ = 1/2 + P(R < 3/4)/2 = 0.690856 ✓.
- **The limit.** g_j settles at **g∞ ≈ 0.57908**, wobbling by ±2·10⁻⁴ through j = 16–25. It wobbles in step with S_j·(4/3)^j, which still swings around c_open in the same way. So G_j ≈ **c_glue·(3/4)^j with c_glue = c_open·g∞ = 0.89818**. Read as a renewal number: once a head has survived j steps, the chance that its whole past glues onto the downstream cell is a fixed 57.9 %, whatever j is. That is the "two-humped spike" of 385, turned into a constant.
- **385's census, predicted.** Weight the past length geometrically, P = p with probability (1/3)(2/3)^(p−1). The machine predicts that the whole stitched word lives with probability **0.464782**. 385 counted 309,820 of 666,666 = **0.464730** on x₀ ≤ 10⁶, within 0.1 standard error.
- **Brute force.** 200,000 random 80-bit heads, exact cell walks for j = 1..15, sit inside sampling noise of the exact G_j and S_j. The integer-level law (C2) and the exact residue-system S_j count (C1) carry the real weight.

How c_glue relates to c_open: it is c_open times a quasi-stationary average of P(R < H) over the surviving headroom states. This build has no closed form for g∞. What it does have is a clean split: c_open is the headroom chain's survival constant, and g∞ is the overlap between the chain's surviving headroom law and the R law.

---

## Controls (`scripts/ctrl437.py` → `raw/CTRL.txt`; harness selftest → `raw/CTRL_harness_selftest.txt`)

| control | result |
|---|---|
| C1 headroom chain = cell walk | T agrees on 65,535 of 65,535 h < 2^16; exact S_j over a full residue system mod 2^20 agrees for 19 of 19 j |
| C2 j-step glue law per integer | R < H_j ⇔ T(h) = T(F^j h) + j: 240,000 of 240,000 (h ≤ 30,000, j ≤ 8) |
| C3 sieve vs brute force | MODE 0 histogram on [1000, 99999] identical; MODE 1 T_max/champion (39, 8101) and conservation ✓; MODE 2 record list = brute record list on [1, 99999] |
| C4a lethal: illegal prune | pruning x ≡ 1 mod 3 (no parent) changes the champion in 2 of 7 decades ✓ |
| C4b lethal: wrong threshold | 2/3 in place of 3/4 disagrees with the parent law on 881 integers. 3/4 agrees on all of them ✓ |
| C4c lethal: c_open reappears | S₁₂₀·(4/3)^120 from the headroom chain = 1.5510451884 (diff 4.8·10⁻¹¹) ✓ |
| harness294 selftest | SELFTEST PASSED |

`scripts/verify437.py` re-runs P0 live, the E2 engine, and the controls, and checks the stored raw files.

## Claim ledger

| claim | tag |
|---|---|
| Top coefficient (−1)^k S_k with pS_k ≡ A w_k/w₁ − B mod p², every k ≥ 1, for p with 2 generating mod p² | PROVED |
| w_{k+1} ≡ w_k mod p² for all k ≥ 2, so S_k is frozen | PROVED |
| S_p values and nonvanishing for the ten primes < 62; tensor interpolation on 8 boxes | COMPUTER-ASSISTED |
| Even slice vanishes at p = 29, 37 | COMPUTER-ASSISTED |
| Legal-birth sieve: identical T_max and champion, decades 1–16; all 30 global records < 10^16 survive MODE 2 | COMPUTER-ASSISTED |
| Sieve speedup 1.08–1.22× on full decades, ~1.0× fair on a decade-17 slice | MEASURED |
| Empty-class cut: 1.81× on the decade-17 slice | MEASURED |
| No cell other than the 136 straggler has T ≥ 134 in [1.4, 1.5)·10^16 | COMPUTER-ASSISTED |
| Glue ⇔ R < H_j, with H on the one-line headroom chain, H and R independent | PROVED (+ C2 per integer) |
| G_j, S_j, g_j for j ≤ 25 with error bars ≤ 3·10⁻⁶ | COMPUTER-ASSISTED |
| g∞ = 0.57908, c_glue = c_open·g∞ = 0.89818 | MEASURED (convergence) |
| 385 census fraction predicted 0.464782 vs measured 0.464730 | COMPUTER-ASSISTED + MEASURED |
| a closed form for g∞ | OPEN |

## Files

| file | what |
|---|---|
| `scripts/p0_437.py` | freeze table, direct sums, tensor interpolation → `raw/P0_freeze.txt` |
| `scripts/birthsieve437.c` | the 380 engine plus the legal-birth prune (MODE 0/1/2, LAZY, EMPTYCUT) |
| `scripts/run437.py` | decade and range driver with exact overflow fallback → `raw/E1_decades_full.txt`, `raw/E1_bench_lazy.txt`, `raw/E1_d17_slice*.txt` |
| `scripts/glue437.c` | exact R law at the headroom query points |
| `scripts/e2_437.py` | headroom chain, G_j, the 385 prediction, brute check → `raw/E2_glue.txt` |
| `scripts/ctrl437.py` | C1–C4 → `raw/CTRL.txt` |
| `scripts/verify437.py` | build gate → `raw/verify.txt` |
