# Build 340: The cooling diagram of Z_m(ρ). The tree freezes onto its own frontier, ρ = ¼ is warm after all, and the "6% drift" was a young-tree transient

Folder: `gibbsfreeze340/`.
- `scripts/spec340.py` holds the spectrum builder and the loaders.
- `scripts/p0_340.py` rebuilds and cross-checks N_m(w).
- `scripts/e1_340.py` covers P0.2, E1 and E2.1.
- `scripts/ctrl340.py` runs the rays and the controls.
- `scripts/mkbrief340.py` patches the MASTER_BRIEF.
- `scripts/gibbs327_copy.c` is the 327 scanner, used unchanged for the fresh full histograms.

Raw output (`raw/`):
- the fresh full histograms `h_B32_m30.txt`, `h_B5_m32.txt`, `h_B32P_m28.txt`, `h_B52_m26.txt` and `h_B53_m20.txt`;
- the exact spectra `N_B32.json` and `N_B5.json`;
- `P0_1.txt`, `E1.txt`, `E1_drift_quarter.json`, `E1_frontier_fit.txt`, `CTRL.txt`, `E2_mkbrief.txt`, `E2_selftests.txt` and `BLINDSPOT_CHALLENGE_pre340.md`.

**Synced from disk:** `physpart327/` (build, scanner, histograms), `pingpongtree319/` (build and all 73 tree files), `cantor89_315/`, `walshcoin305/`, `harness294/MASTER_BRIEF_278_335.md` (the latest on disk; the brief named 278_327) and `xray322/`.

**Words.** Per the project rules, "the ρ-weighted measure" is what the brief called the Gibbs measure. "Freezing" is low-temperature weight-floor freezing. "The front" is the lightest word at each depth.

---

## The short version

1. **Your bridge is real, and it's free (PROVED + COMPUTER-ASSISTED).**
   - Differencing 319's tree files gives the exact weight-depth spectrum N_m(w) for every w ≤ 49 and every depth m ≤ 78 on B₃,₂. That's all 112,091,088,655 nodes with no new tree run. On B₅ it's w ≤ 26 and m ≤ 98, all 7,224,405,208 nodes.
   - Every cell matches a full 2^m histogram: 1550 of 1550 cells on B₃,₂ to m = 30, and 891 of 891 on B₅ to m = 32. Fresh scanner runs pushed the full histograms two levels past 327.
   - Σ_w N_m(w) = 2^m for every m ≤ 16 (B₃,₂) and m ≤ 13 (B₅). So `tree_K49` really does contain the complete partition function at m ≤ 16.

2. **Your freezing algebra is right, with two small number fixes (PROVED).**
   - On the coin model, the saddle is w*/m = 3ρ/(1+ρ). The zero-entropy floor is c_step = 3·H⁻¹(2/3) = **0.5218570** (not 0.52191). Freezing sets in at **ρ_f = 0.2105839** (not 0.21061).
   - The two branches meet exactly there: ln G(ρ_f) = c_step·ln ρ_f = −0.81298597.
   - For B₅: c_step = 0.2200557 and ρ_f = 0.1236307.
   - G = 1 at ρ_c = 2^(2/3) − 1 = 0.5874 (B₃,₂) and √2 − 1 (B₅), as you said.

3. **The twist: ρ = ¼ is on the warm side of the line, and its drift dies out (COMPUTER-ASSISTED).** 1/4 > 0.2106, so ρ = ¼ is asymptotically *unfrozen*. The interval data says the same thing.
   - Z_m(¼)/G^m was 2.51·10⁻³ at m = 26.
   - The rigorous lower bounds are **≥ 2.02·10⁻³ at m = 50 and ≥ 1.57·10⁻³ at m = 60**.
   - A persistent 6% per step drift would have put it at 5.7·10⁻⁴ by m = 50.
   - So the average drift from m = 26 to m = 60 is at most 1.4% per step. 327's "6% per step" belonged to the young tree (m ≤ 26).

4. **The drift was *not* the binomial cutoff. The cutoff pushes the other way (MEASURED).** I split Z_m/G^m exactly as [coin mass above the real front] × [carry factor].
   - The front factor *grows*, at 1.051 per step for m in (10, 26].
   - The carry factor shrinks, at 0.891 per step.
   - The whole 6% came from the carry factor, and it relaxes to 0.947 per step for m in (26, 39].
   - Your picture of an empty saddle at m = 26 is right in kind: 86% of the coin mass sits below s_min(26) = 20, not 99%. But the empty saddle is already *in* the ratio at every m; what moves it is how the tree thins near its front.

5. **What the carry correlations actually are (MEASURED).** R(m, w) = N_m(w)/[coin expectation] behaves like this:
   - **It stays flat or slowly rising along every ray w = x·m with x ≥ 0.7.** For example, R(m, m) ≈ 0.11–0.12 from m = 22 to 46, which is 327's 0.141 constant in disguise.
   - **It collapses only at the front.** There R ≈ 1/(coin count), from 0.07 at m = 10 to 0.0004 at m = 78.

   So the tree has the coin's *exponential* entropy everywhere we can see. What it lacks is a polynomial chunk of words near the front. That is exactly the behaviour of a front with a logarithmic lag.

6. **The front's lag (MEASURED).** On B₃,₂ for m = 10…78, s_min(m) − c_step·m fits 1.15·ln m + 2.75 (worst miss 1.3 bits). The no-coupling prediction is a slope of (3/2)/ln(1/ρ_f) = 0.963 bits per unit of ln m, which also fits (worst miss 1.4). A free straight line fits worse (sum of squares 23.2 vs 18.1). B₅ says the same: 15.5 vs 22.7.

   That's why s_min(78) = 48 sits 7.3 bits above 0.5219·78. A slow logarithmic lift is enough; the data never needs a faster front.

7. **Below ρ_f the tree is frozen onto its front, exactly (PROVED inequality + MEASURED).**
   - Deterministically, ρ^s_min(m) ≤ Z_m(ρ) ≤ (ρ/ρ′)^s_min(m)·Z_m(ρ′) for every ρ < ρ′.
   - At ρ = 0.02 and m = 57: f_m/ln ρ = 0.6485 against s_min/m = 0.6491. The single lightest word carries essentially everything.
   - The finite-m "frozen slope" is s_min(m)/m, about 0.62–0.65, which is still well above c_step because of the log lag.

8. **E2 is done.**
   - `harness294/MASTER_BRIEF_278_339.md` is written: 420 lines, Builds 336–339 added (Rung 3a 0.897791, wt₃ ≥ 20, co-weight ≤ D − 10, R ≥ 5), with zero person-named labels in the new text.
   - `BLINDSPOT_CHALLENGE.md` is resynced to Build 339 (old copy in `raw/`).
   - **SELFTEST PASSED (32 of 32)** and **VERIFY PASSED: 30 of 30**.

---

## P0. Premise checks

### P0.1 The 112-billion-node spectrum (`raw/P0_1.txt`)

**The bijection.** A depth-m node of 319's tree is the least residue r_W < 8^m of a relay word W ∈ {L, L′}^m, with weight S₂(r_W). Weight never drops along a branch, so T≤K contains exactly the words of weight ≤ K. Hence

  N_m(w) = count_w(m) − count_(w−1)(m),

read straight from the `count` lines of `tree_K2.txt` … `tree_K49.txt`. Weights 0 and 1 only live at depth 0 on B₃,₂ (s_min(1) = 2), and at depths 0–1 on B₅, so I read them from the full histogram.

| machine | spectrum | nodes | negative cells | Σ_w N = 2^m | vs full histograms |
|---|---|---|---|---|---|
| B₃,₂ | w ≤ 49, m ≤ 78 | 112,091,088,655 | 0 | every m ≤ 16 | 327's to m = 26: 1350/1350 cells; fresh to m = 30: **1550/1550** |
| B₅ | w ≤ 26, m ≤ 98 | 7,224,405,208 | 0 | every m ≤ 13 | 327's to m = 28: 783/783; fresh to m = 32: **891/891** |

0 mismatches. The fresh histograms took seconds, not the "15 s at m = 28" you budgeted: m = 30 on B₃,₂ is 1.07·10⁹ words in well under a minute single-threaded. So **m ≤ 30 (B₃,₂) and m ≤ 32 (B₅) are exact at every ρ** (COMPUTER-ASSISTED).

### P0.2 The coin model and the two regimes

**The model.** Every node has two children, with appended weights S₂(c) and S₂(c) + 1, and the coin c is uniform on {0, 1, 2, 3}. Per step, the child weights are a sum of three fair bits split over the two children. So

  E_coin N_m(w) = 2^m·C(3m, w)/8^m = C(3m, w)/4^m  and  E_coin Z_m(ρ) = [(1+ρ)³/4]^m = G(ρ)^m  (PROVED, a two-line binomial sum).

B₅ is the same with 2 bits: E N = C(2m, w)/2^m and G = (1+ρ)²/2.

**Constants, exact to 12 digits (`raw/E1.txt`):**

| | B₃,₂ (b = 3) | B₅ (b = 2) | brief |
|---|---|---|---|
| h = H⁻¹((b−1)/b) | 0.173952331409 | 0.110027864438 | 0.17397019 (B₃,₂) |
| c_step = b·h | **0.521856994228** | **0.220055728877** | 0.52191058, 0.22005572 |
| ρ_f = h/(1−h) | **0.210583890039** | **0.123630684649** | 0.21061006, 0.123634 |
| ρ_c (G = 1) | 2^(2/3) − 1 = 0.587401 | √2 − 1 = 0.414214 | same |
| ln G(ρ_f) = c_step·ln ρ_f | −0.812985970215 (both sides) | −0.460016930352 (both sides) | — |

The brief's h was a hair high: H(0.17397019) = 0.666712 > 2/3. Everything downstream shifts in the fourth digit. Nothing qualitative changes.

**The two regimes (PROVED for what's proved; the rest flagged):**
- *Warm side, ρ > ρ_f.* E Z = G^m exactly. So Z_m ≤ G^m·e^(εm) except on a set of coin-trees of probability ≤ e^(−εm), by the plain "a positive variable is rarely e^(εm) times its mean" count. That's the upper half of the warm law. The matching lower half, Z_m ≥ G^m·e^(−εm), needs a second-moment argument that I haven't written out: HEURISTIC.
- *Cold side, ρ < ρ_f.* Here is a **deterministic** inequality, true on the real tree as well as the coin tree: for ρ < ρ′,

  Z_m(ρ) = Σ_w N_m(w)·(ρ/ρ′)^w·ρ′^w ≤ (ρ/ρ′)^s_min(m) · Z_m(ρ′),  and  Z_m(ρ) ≥ ρ^s_min(m).  (PROVED)

  Put ρ′ = ρ_f and use the warm upper bound there, with s_min/m → c_step. The rate becomes c_step·ln ρ − c_step·ln ρ_f + ln G(ρ_f) = **c_step·ln ρ** exactly, because the two branches meet at ρ_f. So below ρ_f the free-energy rate is pinned to the front speed. **On the real tree this turns any statement about s_min(m)/m into a statement about Z_m(ρ) for every cold ρ, and vice versa.** That's the honest bridge between 319 and 327.

**The truncation bound (PROVED, and used in E1):**

  Z^(≤K)_m(ρ) ≤ Z_m(ρ) ≤ Z^(≤K)_m(ρ) + (2^m − Σ_(w≤K) N_m(w))·ρ^(K+1).

It's your bound with 2^m replaced by the exact number of missing words, which tightens it a little.

**How far that truncation reaches.** The interval is tight (relative width < 10⁻³) out to these depths:

| ρ | 1/16 | 1/8 | 0.18 | 0.21061 | 1/4 | 1/3 | 1/2 |
|---|---|---|---|---|---|---|---|
| B₃,₂: last tight m | 52 | 47 | 43 | 41 | 39 | 36 | 30 (exact histogram) |
| B₅: last tight m | 44 | 38 | 34 | 32 | 32 | 32 | 32 |

Your ρ = ⅛ estimate was too optimistic: 2^m·(1/8)^50 is small, but so is Z_m(⅛), about 10⁻⁴⁴ at m = 78. The ratio of the two goes like 2^m·8^(−50)/ρ^(0.6m) and crosses 1 near m = 50. **Beyond the tight range, Z^(≤49) is still a rigorous lower bound at every m ≤ 78**, and that's what E1.1 uses.

## E1. The free-energy curve and the ρ = ¼ mystery

### E1.1 Rigorous Z_m(ρ)/G^m, B₃,₂ (`raw/E1.txt`; lo = rigorous lower bound, "exact" = full histogram)

| m | ρ = 1/16 | 1/8 | 0.18 | 0.21061 | **1/4** | 1/3 | 1/2 |
|---|---|---|---|---|---|---|---|
| 10 | 3.88e−7 | 9.19e−5 | 1.07e−3 | 2.77e−3 | 7.18e−3 | 2.93e−2 | 0.1441 |
| 20 | 4.32e−10 | 3.17e−6 | 1.56e−4 | 6.72e−4 | 2.81e−3 | 2.04e−2 | 0.1408 |
| 26 | 6.10e−11 | 1.53e−6 | 1.13e−4 | 5.48e−4 | 2.51e−3 | 1.99e−2 | 0.1414 |
| 30 | 2.60e−11 | 1.21e−6 | 1.03e−4 | 5.18e−4 | 2.43e−3 | 1.97e−2 | 0.1412 |
| 40 | 2.93e−12 | 6.05e−7 | 7.49e−5 | 4.18e−4 | 2.15e−3 | ≥ 1.91e−2 | ≥ 0.125 |
| 50 | 4.18e−14 | ≥ 1.47e−7 | ≥ 4.82e−5 | ≥ 3.43e−4 | **≥ 2.02e−3** | ≥ 1.71e−2 | — |
| 60 | ≥ 7.6e−16 | ≥ 4.0e−8 | ≥ 3.1e−5 | ≥ 2.6e−4 | **≥ 1.57e−3** | — | — |

How to read it:
- **Cold columns (ρ < ρ_f):** exponential decay against G^m. At ρ = 1/16 it falls about 0.73 per step for m in 30…50, which is the frozen phase.
- **The critical column (ρ ≈ ρ_f):** slow, power-like decay, about m^(−0.7) over m = 20…40. That's neither flat nor exponential, which is what a two-phase boundary looks like.
- **Warm columns (ρ > ρ_f):** heading for a constant. At ρ = ½ it is 0.141 from m = 10 to 30 (327's constant), and at ρ = ⅓ it barely moves.
- **ρ = ¼ sits just inside the warm side**, so it settles slowly. The rigorous lower bounds at m = 50 and 60 are the proof that the 6% drift stopped:

  | | m = 26 → 50 | m = 26 → 60 |
  |---|---|---|
  | persistent 6%/step would give | 5.7·10⁻⁴ | 3.1·10⁻⁴ |
  | rigorous lower bound | ≥ 2.02·10⁻³ | ≥ 1.57·10⁻³ |
  | ⇒ average step at least | 0.9909 | 0.9863 |

  (COMPUTER-ASSISTED: exact integer spectrum, exact rational arithmetic.)

### E1.1 The drift split at ρ = ¼ (`raw/E1_drift_quarter.json`)

Z_m/G^m = F_m × X_m, where:
- **F_m** = Σ_(w ≥ s_min(m)) [C(3m, w)/4^m]·ρ^w / G^m is the coin mass that sits above the real front. This is your "binomial finite-size cutoff".
- **X_m** is everything else: the carry factor.

| m | Z/G^m | F_m (front) | X_m (carry) | step: total = front × carry |
|---|---|---|---|---|
| 12 | 5.74e−3 | 0.0889 | 0.0645 | 0.988 = 1.749 × 0.565 |
| 16 | 3.82e−3 | 0.0838 | 0.0456 | 0.941 = 1.609 × 0.585 |
| 20 | 2.81e−3 | 0.0772 | 0.0364 | 0.934 = 0.851 × 1.098 |
| 26 | 2.51e−3 | 0.1357 | 0.0185 | 0.872 = 1.361 × 0.641 |
| 30 | 2.43e−3 | 0.1770 | 0.0138 | 1.066 = 1.294 × 0.823 |
| 35 | 2.08e−3 | 0.1369 | 0.0152 | 1.009 = 0.883 × 1.142 |
| 39 | 2.13e−3 | 0.2334 | 0.0091 | 1.043 = 1.219 × 0.856 |

| geometric mean per step | total | front | carry |
|---|---|---|---|
| m in (10, 26] | **0.9365** | 1.0512 | **0.8909** |
| m in (26, 39] | **0.9874** | 1.0426 | **0.9471** |

**Verdict.** The finite-size cutoff is real but points the wrong way. As m grows, the saddle 0.6m pulls away from the front, so *more* coin mass sits above it: F_m rises 5% per step. The drift lives entirely in X_m, the carry factor, which is the tree thinning near its front relative to the coin. That thinning slows as the front's log-lag settles (next section). The step-to-step jitter of ±30% in both factors is the front jumping by whole bits; s_min is an integer staircase.

### E1.2 The carry multiplier R(m, w) (`raw/E1.txt`, `raw/CTRL.txt`)

R(m, w) := N_m(w)/[C(3m, w)/4^m] on B₃,₂, and N_m(w)/[C(2m, w)/2^m] on B₅.

**At the front (MEASURED):**

| m | s_min | coin count there | R at s_min, s_min+1, …, s_min+5 |
|---|---|---|---|
| 10 | 10 | 28.7 | 0.070 0.134 0.194 0.333 0.541 0.804 |
| 20 | 17 | 352 | 0.0085 0.0166 0.0565 0.113 0.153 0.185 |
| 30 | 22 | 462 | 0.0022 0.0051 0.0094 0.0176 0.0309 0.0467 |
| 50 | 33 | 1310 | 0.00077 0.0011 0.0034 0.0054 0.0072 0.0106 |
| 78 | 48 | 2610 | 0.00038 0.00081 |

The coin model expects hundreds to thousands of words at the real front; the tree has 1–30. And the coin's own front (where E N = 1) sits 7 bits lower.

**Along rays w = x·m (MEASURED; log-slope of R per step over the last two-thirds of the range):**

| x | R(m, xm) samples | trend |
|---|---|---|
| 0.7 | 0.0022 (m = 46) … 0.0050 (m = 70) | rising |
| 0.8 | 0.0077 (22) … 0.0197 (58) | +0.031/step |
| 0.9 | 0.032 (14) … 0.064 (54) | +0.024/step |
| 1.0 | 0.070 (10) … 0.123 (46) | +0.005/step |
| 1.2 | 0.19 (10) … 0.34 (38) | +0.004/step |
| 1.5 (full histograms) | 0.80 (12) … 0.885 (30) | → 1 |

**There's no exponential deficit on any ray we can see.** R is flat or slowly *rising* along every fixed slope, toward 1 at the mean weight 1.5m. So the tree's low-weight entropy function is the coin's, and the carries cost only a sub-exponential prefactor.

To answer your question directly: R does **not** sit near 0.14 across the bulk. At ρ = ½'s saddle (w ≈ m) it's about 0.11–0.12; at the mean it tends to 1; and near the front it vanishes like 1/(coin count). The 0.141 constant at ρ = ½ is the ρ-weighted average of that sloping profile.

### E1.2 The front's lag (`raw/E1.txt`, `raw/E1_frontier_fit.txt`)

| fit on B₃,₂, m = 10…78 | parameters | worst miss | sum of squares |
|---|---|---|---|
| c_step·m + a·ln m + b, free a | a = 1.151, b = 2.75 | 1.31 bits | 18.1 |
| c_step·m + 0.963·ln m + b (no-coupling slope) | b = 3.43 | 1.39 bits | — |
| a·m + b (free straight line) | a = 0.5505, b = … | — | 23.2 |
| straight line, m = 50…78 only | a = 0.5414 | 1.46 | — |

B₅ (m = 10…98): the log-lag fit has a = 1.153 and sum of squares 15.5; the straight line has slope 0.2443 and sum of squares 22.7.

**Reading.** Both machines prefer "coin speed + logarithmic lag" over "a faster straight front", and both lag slopes come out about 1.15. The no-coupling prediction for a two-child random walk is (3/2)/ln(1/ρ_f): 0.963 on B₃,₂ and 0.718 on B₅. The B₃,₂ value is close, and B₅'s is further off; both fits leave misses of about one bit, which is the staircase noise. So I'd call this **MEASURED: consistent with the coin front speed plus a log lag; a slightly faster linear front (about 0.54) is not excluded by 78 levels.**

It also explains your m = 26 numbers. Coin front 0.5219·26 = 13.6, plus a lag of 1.15·ln 26 + 2.75 = 6.5, gives 20.1 against the true 20. That gap made the saddle at 15.6 empty.

## E2.1 The phase diagram (`raw/E1.txt`, `raw/CTRL.txt`)

f_m(ρ) = (1/m)·ln Z_m(ρ) in nats per step, at the deepest m where the interval is tight. The coin limit is max(ln G(ρ), c_step·ln ρ) by phase.

**B₃,₂ (ρ_f = 0.2106):**

| ρ | m | f_m | coin limit | phase | gap |
|---|---|---|---|---|---|
| 0.02 | 57 | −2.537 | −2.042 (frozen) | cold | −0.495 |
| 0.05 | 54 | −1.935 | −1.563 | cold | −0.372 |
| 0.10 | 49 | −1.495 | −1.202 | cold | −0.293 |
| 0.15 | 45 | −1.250 | −0.990 | cold | −0.260 |
| 0.21 | 41 | −1.009 | −0.814 | critical | −0.195 |
| 0.25 | 39 | −0.875 | −0.717 (warm) | warm | −0.158 |
| 0.35 | 35 | −0.590 | −0.486 | warm | −0.104 |
| 0.50 | 30 | −0.235 | −0.170 | warm | −0.065 |
| 0.60 | 30 | −0.021 | +0.024 | warm (above ρ_c) | −0.045 |

**B₅ (ρ_f = 0.1236):** the same shape, with gaps of −0.286 at ρ = 0.02, −0.150 at ρ = 0.12, −0.072 at ρ = 0.25 and −0.031 at ρ = 0.5.

How to read the gaps:
- **Cold gaps are the front's lag.** f_m/ln ρ = 0.6485 against s_min(57)/57 = 0.6491 at ρ = 0.02: the lightest word *is* the partition function. The gap is (s_min/m − c_step)·ln ρ, which shrinks like (ln m)/m.
- **Warm gaps are the 1/m·ln of a constant** (0.141 at ρ = ½ gives −0.065 at m = 30). They also shrink like 1/m.

**Same curve on every two-child machine (MEASURED, full histograms):**

| machine | bits/step | c_step | ρ_f | Z_m(½)/G^m at the last four even m |
|---|---|---|---|---|
| B₃,₂ | 3 | 0.52186 | 0.2106 | 0.1408 … 0.1412 (m ≤ 30) |
| B₅,₂ | 3 | 0.52186 | 0.2106 | 0.1600, 0.1608, 0.1608, 0.1606 (m = 20…26) |
| B₅ | 2 | 0.22006 | 0.1236 | 0.3666, 0.3667, 0.3666, 0.3666 (m = 26…32) |
| B₅,₃ | 4 | 0.85801 | 0.2731 | 0.288, 0.294, 0.302, 0.297 (m = 14…20) |

Same law, scaled by b, and each machine has its own warm constant. That's again why single-relay statistics agree across B₃,₂ and B₅: the two-child rule and the fair coin set the curve, and the integer arithmetic only sets a constant.

**The planted positive ghost (`B32P`, exact to m = 28) freezes at rate 0 for every ρ (PROVED + MEASURED).**
- The word riding y = 7 keeps weight 3 forever, so Z_m ≥ ρ³ at every m, and f_m ≥ 3·ln ρ/m → 0.
- Measured, Z_m/ρ³ is pinned: 1.067 at ρ = 1/16 for m = 8…28, 1.146 at ρ = ⅛, and 1.37–1.39 at ρ = ¼. At ρ = ½ it wanders between 3.1 and 3.8.
- So below about ρ = ¼ the ghost *is* the partition function (93% at ρ = 1/16), total condensation. That's the exact opposite of the real tree, where the cold phase sits on a front that moves away at 0.52 bits per step.

## Lethal controls (`raw/CTRL.txt`)

| Control | What it must show | Result |
|---|---|---|
| Planted positive ghost (`B32P`) | rate 0 at every ρ | Z_m/ρ³ constant to 3 digits at ρ ≤ ⅛, m = 8…28. PASS |
| B₅ (the 2-of-4 machine) | same freezing law with b = 2 | ρ_f = 0.12363, warm constant 0.3666 flat to m = 32. PASS |
| B₅,₂ | same as B₃,₂ (b = 3) | 0.1606 flat. PASS |
| B₅,₃ | b = 4 law | c_step = 0.858; s_min(20) = 23 vs 17.2. PASS (short range) |
| Negative ghosts −5, −9 | must not freeze the cold side | the all-L and all-L′ words are r = 8^m − 5 and 8^m − 9, both of weight **3m − 1**. They are exactly the two heaviest words in the tree (count 2 at the top weight for m = 10, 20, 30) and carry 1.5·10⁻²³ of Z₃₀(½). They are the *coldest* words, not the warmest. PASS |
| 3x+1 single spine | frozen at every ρ, zero entropy | a run of ≥ m+1 odd (3x+1)/2 steps ⟺ x ≡ −1 mod 2^(m+1); brute-forced at m = 4, 8, 12, one residue each (31, 511, 8191). Z = ρ^(m+1) and f = ln ρ at every ρ: no warm phase at all. PASS |
| `blindspot_harness.py --selftest` | 32/32 | SELFTEST PASSED, 32 ok lines |
| `universal_seam.py --verify` | 30/30 | VERIFY PASSED: 30 of 30 checks |

## E2.2 The MASTER_BRIEF and the challenge file

- `harness294/MASTER_BRIEF_278_339.md` (420 lines) is generated by `scripts/mkbrief340.py` from 278_335 plus Builds 336–339 on disk:
  - title, intro bullets 336–339;
  - benchmark cells: weight ≥ 20, co-weight ≤ D − 10, R ≥ 5, Rung 3a 0.897791, slope 0.10882;
  - catalog entries 61–64, the Audit tally, the file map through 340, and a closing paragraph.
  - Every anchor was asserted unique before patching. A scan for person-named labels outside backticks found **none** in the new text and none in the inherited text.
- `BLINDSPOT_CHALLENGE.md` is resynced to Build 339:
  - Rung 3a target met at 0.897791; the new target is "below 0.89276, which needs the μ-coupling";
  - the next #406 rungs are now weight 20, co-weight 10 and R = 5.
  - The pre-340 copy is in `raw/`. The selftest re-run after the edit passed.

## Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| N_m(w) for w ≤ 49, m ≤ 78 (B₃,₂) and w ≤ 26, m ≤ 98 (B₅), from 319's trees | COMPUTER-ASSISTED (0 mismatches vs full histograms) | D | finite window | No |
| Coin-model constants c_step, ρ_f, ρ_c; branches meet at ρ_f | PROVED | C | — | No |
| Cold-side sandwich ρ^s_min ≤ Z_m(ρ) ≤ (ρ/ρ′)^s_min·Z_m(ρ′) | PROVED | A (exact, deterministic) | — | No |
| Truncation interval for Z_m | PROVED | A | — | No |
| ρ = ¼ drift ≤ 1.4%/step on average, m = 26 → 60 | COMPUTER-ASSISTED (rigorous lower bounds) | C | finite window | No |
| Drift lives in the carry factor, not the cutoff | MEASURED | C | — | No |
| R flat or rising on every ray x ≥ 0.7; collapse only at the front | MEASURED | C | — | No |
| Front lag ≈ 1.15·ln m + 2.75 (both machines) | MEASURED (HEURISTIC model) | C | — | No |
| Warm-phase lower half (Z ≥ G^m e^(−εm)) on the coin tree | HEURISTIC (not written out) | C | — | No |
| Positive ghost freezes at rate 0 | PROVED (Z ≥ ρ³) + MEASURED | control | — | No |
| s_min(m)/m → c_step on the real tree | OPEN (it's the empty cell's weight meter) | — | — | **Touches it** |

The last row is the honest summary. The cold half of the phase diagram is *equivalent* to the front speed by the sandwich inequality. The front speed is the s_min meter, and s_min → ∞ is 293's equivalent of "no infinite relay". Freezing is the empty cell seen at low temperature: it doesn't open it, but it says exactly which number to watch.

## Standing benchmarks after Build 340

- Rung 3a **0.897791** (339). #406: wt₃ ≥ **20**, co-weight ≤ **D − 10**, **R ≥ 5** (337–338).
- s_min exact to m = 78 (319). The full partition function on B₃,₂ is exact to **m = 30** (it was 26), and on B₅ to **m = 32** (it was 28).
- Freezing point ρ_f = **0.2105839** (B₃,₂) and **0.1236307** (B₅). ρ = ¼ is warm, with a rigorous drift bound.

## Where this points

1. **The cold side is the s_min meter, so push the front.** A tree run that only tracks the lightest few weights at each depth would go far past m = 78. The 1.15·ln m lag predicts s_min(100) ≈ 60 and s_min(150) ≈ 87. A measured slope settling at 0.5219 rather than 0.54 would decide the log-lag reading.
2. **The warm constant is a carry ledger.** At ρ = ½, 0.141 is the ρ-weighted average of R(m, w), and R → 1 at the mean. A model where the first few coins are deterministic (the root's coin is always 3) should predict 0.141, and B₅'s 0.3666 and B₅,₂'s 0.1606, from the first two or three levels alone. That's a cheap, sharp test.
3. **The critical column (ρ ≈ ρ_f) decays like m^(−0.7).** The no-coupling model says m^(−1/2). Pinning that exponent on the real tree is a clean, finite-window measurement of how much the carries steepen the front.
