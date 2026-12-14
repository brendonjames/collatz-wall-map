# Build 289: The critical tube past ξ = 512: exact extinction, the 9/8 cascade, and why the real tube dies faster than chance

**Bottom line.**

1. **[512, 1024] dies, at t = 11,876 (COMPUTER-ASSISTED, exact big integers).** So do [1024, 2048] (t = 11,872) and [2048, 4096] (t = 11,866). Together with Build 286 (re-verified here) this proves: **no real ξ in [6, 4096] satisfies the (4/9, 5/9) tube for all t.** Peak piece counts were 906, 1,477 and 2,439. The next three blocks, [4096, 32768], were still alive at the 15-minute cap (t = 38,000, 26,000 and 14,000). [4096, 8192] has already lived more than 3× longer than the 512 record.

2. **All three blocks were killed by the same point. That's a theorem, and it's the cleanest new structure in the build (PROVED).** Call G(ξ) the first step at which ξ falls into a cut. Because a_t(9ξ/8) = a_(t+1)(ξ), **G(9ξ/8) = G(ξ) − 1** whenever ξ survives step 0. Here is the run's single deepest survivor:
   - ξ* = 670.82303062097138201952…, in [512, 1024], which lives 11,876 steps;
   - (9/8)⁴·ξ* = 1074.528785132859677106959…, the last survivor of [1024, 2048], dead at 11,872 = 11,876 − 4;
   - (9/8)¹⁰·ξ* = 2178.377731703918760915373…, the last survivor of [2048, 4096], dead at 11,866 = 11,876 − 10.
   
   Those agree to all 25 printed digits. The same thing explains Build 286's odd near-ties: 370, 369, 367, 363 and 134/132, 219/218 are each one deep point echoing up the scale. **Corollary (PROVED): T_ext([2A, 4A]) ≥ T_ext([A, 2A]) − 11.** Extinction times can never drop by more than 11 per doubling, so a deep survivor casts a shadow over every block above it.

3. **The engine (P0.1, the brief's idea, then one more step).** Your common-denominator integer engine reproduces all 12 of Build 286's extinction steps, all peak counts, and the 680 pieces at t = 4000 endpoint for endpoint. It runs 12× faster than Build 286's engine A. I then added a second exact engine that stores each endpoint by its **age** rather than in units of 9^−(t+1). Edges get re-cut about once every 9 steps (mean age 7–9, measured), so the numbers carry 0.17t + 3·age bits instead of 3.17t. It is **158×** faster than engine A and 43× faster than engine B, and agrees with the first engine piece for piece.

4. **Your width martingale is exactly right in the random-phase model, and your 8/9 cap and 2-child law are PROVED.** Every piece sits inside one allowed component after each cut, so w ≤ 8/9. A stretched piece (s ≤ 1) can touch at most 2 allowed components, so it has at most 2 children. One correction: the cap holds from t = 0, not t = 1. A nice extra came out of the algebra: **E[#children] = 8/9 + s in every regime**, and E[child width] = (8/9)s = w exactly.

5. **But the real tube is not a random-phase process. It dies 3–20× faster (MEASURED).** Starting the random-phase model from the real t = 20 configuration, the real extinction times sit at the model's **0–1% quantile** on every block tested. I found two separate reasons:
   - **It leaks.** The exact removed fraction over the whole [512, 1024] run is **0.111253, against 1/9 = 0.111111**. That makes W_t a slight *super*martingale, with drift −1.6·10⁻⁴ per step. The source is arithmetic. A freshly cut edge sits on the 1/8-lattice, and the lattice point 4/8 falls inside the gap (4/9, 5/9). So 1-step-old edges get clipped at rate **1/8, not 1/9** (measured 0.1264 / 0.1258, lattice prediction 0.125).
   - **It swings together.** All pieces share one deterministic cut lattice, so the whole population rises and falls as a unit. The normalized fluctuation of W over 50 steps is **1.08** in the real run and 0.60 in the model. That's about 3× the variance, and a critical process's lifetime scales like W₀/variance.

6. **"One word per component" is false as stated, and it's easy to fix (PROVED + COMPUTER-ASSISTED).** The letter flips at the cut (4/9 | 5/9) and *also* at the integer points of the cell coordinate, and every allowed component [k + 5/9, k + 1 + 4/9] contains one integer. So a component carries at most 2 words per step. The measured words-per-component ratio is about 1.7. The Archimedean word collapse you predicted is real: at t = 40 there are 961 words against 2⁴⁰ ≈ 10¹². But integers in [512, 1024] are all gone by **t = 3** from the 2-adic side alone (128 → 32 → 8 → 0). On any bounded window the 2-adic pin is overwhelmingly stronger, and the real tube only matters for unbounded runaways.

7. **Controls.** Supercritical tubes (λρ = 7/6 and 17/16) explode (2.8 million and 79,000 pieces by t = 60 and 120). Subcritical ones (λρ = 7/8, 3/4) die by t = 53 and 24. **Your B₅ claim needs one fix: B₅ does have a gap.** Every odd y does expand by 5/4, as you said. But a *relay* needs the next value odd as well, and its tail sum lands in d ∈ [−3, −1]. That forbids {a/4} ∈ (2/5, 3/5), a gap of width 1/5, with λρ = (5/4)(4/5) = 1. So **B₅ is critical too**: 0 violations in 9,000 exact checks, and still alive at t = 3000 on [64, 128]. Criticality isn't special to 9/8. It looks like a general law for single-branch relays.

**Standing wall:** loop floor 10,781,274 ups; #406 count ≤ 2N^(log₃2), weight floor ≥ 12; A_Q floors unchanged; μ*_m exact; Φ(w)/w → ∞; the 4-ray no-go. **Real tube empty on ξ ∈ [6, 4096]** (was [6, 512]). **No wall break.** Every bounded block is a finite window (Bucket D). An infinite positive relay is still exactly the empty cell.

Folder: `criticaltube289/`.
- `scripts/tube289.py`: the two exact engines. `run_U` is the brief's engine, generalized to any tube frac(λ^t ξ/M) ∉ (a/D, b/D). `run_X` is the age engine for B₃,₂.
- `scripts/criticaltube289.py`, modes `P0`, `block A B TMAX`, `E2`, `E2b`, `E3`, `CTRL`. Run as `python3 -I scripts/criticaltube289.py <mode>`.
- `raw/`: `P0.txt`, `E1_block_*.txt` (full W_t, N_t trajectories every 50 steps, plus the last survivors), `E2.txt`, `E2b.txt`, `E3.txt`, `CTRL.txt`, `E1_big_blocks_progress.txt`.
- Arithmetic: interval endpoints are exact Python integers throughout (no Fraction, no float) inside every extinction certificate. Fractions appear only in the E2b removal ledger and the B₅ checks. Floats appear only in the random-phase model and in the printed W_t, both tagged MEASURED or HEURISTIC.

Conventions as Build 286. In u = y + 7 a long step needs u ≡ 2 mod 4, and u′ = round(9u/8). ξ = lim (8/9)^t u_t, a_t = (9/8)^t ξ, and the step-t cell coordinate is x = a_t/8. The cut at step t is the open set {frac(x) ∈ (4/9, 5/9)}. "Extinct at t" means no piece is left after the step-t cut.

---

## P0. Premise checks (`raw/P0.txt`, `raw/CTRL.txt`)

| # | Brief's claim | Verdict |
|---|---|---|
| P0.1 | Every endpoint at step t is an integer multiple of 9^−(t+1) | **PROVED**: cut endpoints at step t′ are (9n + 4 or 5)·8^(t′+1)/9^(t′+1), and the block ends are integers. |
| P0.1 | u = 9^(t+1)ξ is forbidden iff u mod 9·8^(t+1) ∈ (4·8^(t+1), 5·8^(t+1)), and scaling is u → 9u | **Confirmed.** Implemented as `run_U`. |
| P0.1 | Reproduces 286's extinction steps on all 12 blocks and 680 pieces at t = 4000 | **Confirmed exactly**, peaks included (3, 4, 8, 12, 14, 19, 52, 84, 74, 117, 86, 286; 906). The t = 4000 piece sets are identical endpoint by endpoint across both new engines. |
| P0.1 | 10×–50× faster | **12× (engine U) and 158× (engine X)** over Build 286's engine A on [512, 1024] to t = 4000 (541 s → 45 s → 3.4 s). The brief's engine still carries 3.17t-bit numbers; the age engine removes that. |
| P0.1 | "99% of the time q_L = q_R" | True after the first few steps (w ≤ 8/9 < 1 cell). |
| P0.2 | λρ > 1 explodes, λρ < 1 dies in O(log A) | **Confirmed** (CTRL.2): 7/6 → 2.79·10⁶ pieces by t = 60; 17/16 → 79,051 by t = 120; 7/8 dead at 53; 3/4 dead at 24. |
| P0.2 | The (7/15, 8/15) tube has dimension 1 + ln(14/15)/ln(5/4) ≈ 0.69 | **Right** (0.6908). |
| P0.2 | B₅: every odd y expands by 5/4 | **Right** (checked y < 200: (5y+1)/4 on 3 mod 4, (5y+3)/4 on 1 mod 4). |
| P0.2 | "so B₅'s midpoint tube has no forbidden gap at all" | **Wrong.** A relay also needs the image odd (a 2-adic condition). The tail sum d = −Σ(4/5)^r c/5 with c ∈ {1, 3} lies in [−3, −1], which gives a mod 4 ∈ [12/5, 4] on 1 mod 4 and [0, 8/5] on 3 mod 4. The forbidden set is {a/4} ∈ (2/5, 3/5). Exact check: 0 violations in 9,000 pairs, closest 0.107 vs half-width 0.100. **λρ = 1: critical.** |
| E2 | w ≤ 8/9 "after t ≥ 1" | **True from t = 0**: the step-0 cut already puts every piece inside one allowed component. 0 violations on three exact runs. |
| E2 | E[Σ child width | w] = w | **PROVED** in the uniform-phase model; checked by phase integration at 7 values of s. |
| E2 | Measure split 8/9 − s, s − 1/9, 2/9 for s ∈ (1/9, 8/9] and 1/9 − s, 8/9 − s, 2s for s ≤ 1/9 | **All correct.** Also **E[#children] = 8/9 + s** in both regimes, and in the third regime s ∈ (8/9, 1]. |
| E2 | Optional-stopping argument ⇒ extinction a.s. in the model | **HEURISTIC** (the model is a critical branching process; see E2.4). It is not a statement about the deterministic tube. |
| E3.1 | Each surviving component carries one word in {L, L′}^t | **False** as stated: the letter flips at integers of x too. Corrected in E3. |
| E3 | Integer u₀ realizing W must satisfy u₀ ≡ r_W mod 8^t | True (Build 285's s_min argument). |

---

## E1. The exact extinction frontier

### E1.1 Extinction table (COMPUTER-ASSISTED)

| ξ block | extinct at t | peak pieces | engine, time | last survivor |
|---|---|---|---|---|
| [6, 8] … [192, 256] | 31, 29, 134, 132, 219, 218, 281, 370, 369, 367, 363 | ≤ 117 | both, < 0.05 s | — |
| [256, 512] | 1773 | 286 | both, 0.19 s (X) | — |
| **[512, 1024]** | **11,876** | 906 | X, 11 s | ξ* = 670.8230306209713820195… |
| **[1024, 2048]** | **11,872** | 1,477 | X, 16 s | (9/8)⁴ ξ* |
| **[2048, 4096]** | **11,866** | 2,439 | X, 28 s | (9/8)¹⁰ ξ* |
| [4096, 8192] | **alive at t = 38,000** (5,591 pieces) | 11,638 | X, stopped at cap (944 s) | — |
| [8192, 16384] | **alive at t = 26,000** (5,087 pieces) | 17,569 | X, stopped at cap (940 s) | — |
| [16384, 32768] | **alive at t = 14,000** (19,794 pieces) | 26,457 | X, stopped at cap (953 s) | — |

The three big blocks ran in parallel and were stopped at the ~15-minute cap (progress in `raw/E1_big_blocks_progress.txt`). By the cascade corollary, each of them must outlive 11,876 − 11·(doublings above 512), so ≥ 11,843, ≥ 11,832 and ≥ 11,821 respectively. [4096, 8192] already beats the 512 record by a factor of 3 or more.

Each last survivor is a single piece with normalized width 0.0066 at its last step. In all three runs the final three steps have identical widths (0.017669, 0.012458, 0.006595), which is the cascade showing through.

### E1.2 The 9/8 cascade (PROVED)

**Lemma.** Let G(ξ) be the first t with frac(a_t(ξ)/8) ∈ (4/9, 5/9). If G(ξ) ≥ 1, then G(9ξ/8) = G(ξ) − 1.

*Proof.* a_t(9ξ/8) = (9/8)^t·(9/8)ξ = a_(t+1)(ξ). So 9ξ/8 fails at step t exactly when ξ fails at step t + 1. ∎

**Corollary.** For A > 0, T_ext([2A, 4A]) ≥ T_ext([A, 2A]) − 11.

*Proof.* Take the deepest ξ in [A, 2A]. The multiplicative window [2A/ξ, 4A/ξ] has ratio 2 > 9/8, so it contains some (9/8)^j with j ≤ ⌈ln 4/ln(9/8)⌉ = 12, and in fact j ≤ 11 because 2A/ξ ≤ 2. If G(ξ) > j, then (9/8)^j ξ ∈ [2A, 4A] has lifetime G(ξ) − j. ∎

**What it means.** The extinction times aren't independent block by block. There is a running record of deep survivors, and each record propagates up the whole positive axis, losing one step per factor of 9/8. That's exactly why Build 286 saw 370/369/367/363 and why 512–4096 all died at ≈ 11,870. It also kills the hope of a clean "T_ext(A) formula": T_ext is governed by the record-holders, which arrive like rare heavy-tail events.

### E1.3 Scaling of T_ext with A (MEASURED; HEURISTIC model)

Record extinction times, block start A → T: 6 → 31, 12 → 134, 24 → 219, 48 → 281, 64 → 370, 256 → 1773, 512 → 11,876, and 4096 → > 38,000 (alive). T/A runs 5.2, 11.2, 9.1, 5.9, 5.8, 6.9, 23.2, and > 9.3. The overall log-log slope from 6 to 512 is 1.34.

The natural reading is **linear in A, with heavy-tailed jumps**. A critical branching process started from n individuals has lifetime tail P(T > t) ≈ c·n/t. So the maximum over a block of initial mass W₀ ≈ A/9 has median ~ A and no finite mean: occasional giant records like 11,876 are expected, not anomalous (HEURISTIC). The data can't distinguish O(A) from O(A log A), and neither fits a quadratic.

---

## E2. The width martingale, and where reality departs from it

### E2.1 Cap and 2-child law (PROVED; `raw/E2.txt`)

- After the step-t cut, every closed piece lies inside a single allowed component [k + 5/9, k + 1 + 4/9], because a piece can't contain a gap and survive whole. So **w ≤ 8/9 for all t ≥ 0**.
- Stretching by 9/8 gives s ≤ 1. Hitting 3 allowed components needs length ≥ 8/9 + 2/9 = 10/9, so **at most 2 children**. 2 children need the piece to contain a whole gap, so s ≥ 1/9, i.e. **w ≥ 8/81**.
- 0 violations in the exact runs on [64, 96], [256, 512] and [512, 1024].

### E2.2 The uniform-phase algebra (PROVED in the model)

For a piece of stretched length s and uniform phase:

| regime | 0 children | 1 child | 2 children | E[#children] |
|---|---|---|---|---|
| s ≤ 1/9 | 1/9 − s (swallowed) | (8/9 − s) + 2s = 8/9 + s | 0 | 8/9 + s |
| 1/9 < s ≤ 8/9 | 0 | (8/9 − s) + 2/9 = 10/9 − s | s − 1/9 | 8/9 + s |
| 8/9 < s ≤ 1 | 0 | (2 − 2s) one edge clipped + (s − 8/9) both edges clipped = 10/9 − s | s − 1/9 | 8/9 + s |

E[child width] = s − s/9 = (8/9)s = w. The removed overlap of a length-s window with a density-1/9 periodic set averages s/9. **So W_t is a martingale in the model.** Narrow pieces (w < 1/8) are subcritical in *number*, and wide ones are supercritical in number. Width is the conserved currency.

### E2.3 The real trajectory

- [512, 1024]: W₀ = 56.9 after the step-0 cut. It wanders between 6 and 87 for 11,000 steps, then collapses (full table in `raw/E1_block_512_1024.txt`).
- [256, 512]: 28.4 → 2.5 by t = 500, then up to 14.8 at t = 1000, then dead at 1773.

### E2.4 The model is too kind (MEASURED; `raw/E2.txt`)

The random-phase model was started from the exact t = 20 configuration, 100 runs each.

| block | real T_ext − 20 | model 10% / 50% / 90% | real's model quantile |
|---|---|---|---|
| [64, 96] | 350 | 480 / 1,653 / 10,146 | 0.01 |
| [128, 192] | 347 | 924 / 3,590 / 18,635 | 0.00 |
| [256, 512] | 1,753 | 3,309 / 9,446 / 55,727 | 0.01 |

### E2.5 Why: leakage and lockstep (`raw/E2b.txt`, MEASURED + PROVED lattice count)

**Leakage.** The exact removal ledger over the whole [512, 1024] run gives removed/stretched = **0.111253 vs 1/9 = 0.111111**. So W_t is a supermartingale with factor (9/8)(1 − 0.111253) = 0.99984 per step. The source is the age of the edge at the moment of cutting:

| edge age | measured rate in gap (L / R) | lattice prediction (k uniform mod 8^d) |
|---|---|---|
| 1 | 0.1264 / 0.1258 | **1/8 = 0.125** |
| 2 | 0.1242 / 0.1256 | 7/64 = 0.1094 |
| 3 | 0.1103 / 0.1102 | 57/512 = 0.1113 |
| 4 | 0.1119 / 0.1126 | 0.1111 |
| 6+ | 0.1109 / 0.1111 | → 1/9 |

A cut edge born at x = k + 4/9 or k + 5/9 moves to (9k + 4 or 5)/8 after one step. That lands on the 1/8-lattice, and **4/8 lies inside (4/9, 5/9)**. So 1-step-old edges are clipped at rate 1/8 (PROVED, given k equidistributed mod 8). Age 2 is even higher than its lattice prediction, which means the birth cells k aren't equidistributed mod 64: the cut pattern is correlated with itself. From age 3 on the rate relaxes to 1/9.

**Lockstep.** The std of (W_(t+50) − W_t)/√W_t is **1.08** in the real run and 0.60–0.65 in three model runs. Every piece sees the same cut lattice, so the swings are collective. A critical process's lifetime scales like W₀/σ², so roughly 3× the variance gives roughly 3× shorter lives. The small leak then adds to that.

**Reading.** Your martingale is the right *model* and the right *shape* (critical, width-conserving). But the deterministic tube is a little leakier and much more synchronized than independent random phases. Both push toward extinction. Both are arithmetic facts about 9/8 and the 1/8 lattice, not randomness.

---

## E3. Words, integers, and the joint pruning (`raw/E3.txt`)

### E3.1 Words per component (PROVED correction + COMPUTER-ASSISTED counts)

The letter at step j is L when frac(x_j) ∈ [0, 4/9] and L′ when frac(x_j) ∈ [5/9, 1). The cut separates 4/9 from 5/9. **The letter also changes at frac = 0, an integer of x**, and every allowed component contains one integer in its interior. So the true statement is: *refine the survivors by the integer points as well as the cuts, and each refined piece carries exactly one word* (boundary points carry two). Counts:

| block | t = 5 | 10 | 20 | 40 | 80 | 160 | 320 | 400 |
|---|---|---|---|---|---|---|---|---|
| [64, 128] comps / words | 37 / 64 | 39 / 84 | 63 / 139 | 68 / 102 | 104 / 198 | 102 / 173 | 3 / 5 | — |
| [256, 512] | 146 / 242 | 201 / 337 | 259 / 393 | 229 / 415 | 286 / 470 | 161 / 314 | 56 / 93 | 25 / 41 |
| [512, 1024] | 284 / 506 | 432 / 712 | 484 / 835 | 558 / 961 | 587 / 990 | 521 / 881 | 542 / 995 | 738 / 1273 |

Words ≈ 1.7 × components, and far below 2^t. At t = 40 there are 961 words against 2⁴⁰ = 1.1·10¹². **Your Archimedean word collapse is real.** A bounded ξ-window carries O(A) words at every depth.

### E3.2 The joint pruning is lopsided

Integers u₀ ∈ [512, 1024], u₀ ≡ 2 mod 4, still relaying: **128, 32, 8, 0** at t = 0, 1, 2, 3. The 2-adic condition keeps exactly ¼ per step, so it empties any bounded integer window in about log₄A steps. The real tube takes ~10⁴ steps on the same window. **On bounded windows the joint condition is just the 2-adic one.** The real tube carries weight only for unbounded runaways, where there's no fixed window to empty. That is exactly why the extinction results are Bucket D and don't touch the empty cell.

---

## Gauntlet

| Control | Reading |
|---|---|
| **5x+1 / supercritical (5/4, cut 1/15)** | λρ = 7/6: 65 → 2.79·10⁶ pieces by t = 60, never dies. The engine sees growth when it's there. |
| **Supercritical (9/8, cut 1/18)** | λρ = 17/16: 79,051 pieces at t = 120. |
| **Subcritical (9/8, cut 2/9); (5/4, cut 2/5)** | λρ = 7/8, 3/4: dead at t = 53 and 24. |
| **B₅** | Critical (λρ = 1), not gap-free. Alive at t = 3000 on [64, 128] with 386 pieces. Same class as B₃,₂. |
| **B₃ / 3x+1** | The analogue u = x + 1 → 3u/2 has d ≡ 0, so ρ = 0 and the tube is the integer condition itself (286). |
| **−5, −9** | u = ±2, the fixed points of round(9u/8), ξ = 0: outside every block. |
| **−1, −17** | Leave the relay (−1 → 0 by L′, −17 → −18). |
| **Halving** | No long steps, no tube. |
| **Base 4 / base 5** | n/a (no relay). |
| **76/5, 251/13** | Closed rational cycles, no expanding relay, ξ undefined. The tube correctly says nothing. |

---

## Verdict and Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Exact integer engines U and X (12× / 158×) | COMPUTER-ASSISTED (cross-checked) | tooling | — | No |
| Real tube empty on [6, 4096] | COMPUTER-ASSISTED | D (bounded window) | — | No |
| 9/8 cascade G(9ξ/8) = G(ξ) − 1; T_ext drops ≤ 11 per doubling | PROVED | D (structure of the window family) | — | No |
| Last survivors of [512, 4096] = ξ*·(9/8)^{0, 4, 10} | COMPUTER-ASSISTED (25 digits) | D | — | No |
| Width cap 8/9, ≤ 2 children, w ≥ 8/81 to split | PROVED | — | — | No |
| Width martingale, E[#children] = 8/9 + s | PROVED (random-phase model) | C (a statistic of the tube) | — | No |
| Model extinction a.s. | HEURISTIC | — | — | No |
| Real tube leaks (0.111253 vs 1/9) and swings in lockstep (σ ratio 1.8) | MEASURED | C | — | No |
| Age-1 edges on the 1/8 lattice, clip rate 1/8 | PROVED (given k equidistributed mod 8) + MEASURED | — | — | No |
| One word per component | **False**; corrected to refined pieces (≈ 1.7×) | — | — | No |
| B₅ critical, with gap (2/5, 3/5) | PROVED + COMPUTER-ASSISTED | — | — | No |
| Every bounded block dies | OPEN (HEURISTIC yes) | — | aperiodic | If proved for *all* blocks: still only the real relaxation. Integer runaways need the 2-adic half too. |
| Infinite positive B₃,₂ relay | OPEN | — | aperiodic | **The empty cell** |

### Standing benchmarks

| Benchmark | After Build 288 | After Build 289 |
|---|---|---|
| Collatz loop floor | 10,781,274 ups | unchanged |
| #406 count / weight floor | ≤ 2N^(log₃2) / ≥ 12 | unchanged |
| #406 annihilator floors | A_Q ≥ 11, A_Q(W₃(2ⁿ)) ≥ 8 | unchanged |
| Potential no-go on B₃,₂ | every continuous 1-homogeneous F, o(log y) | unchanged |
| General {2,3} oracle | Φ(w)/w → ∞ | unchanged |
| **Real relay tube** | empty on [6, 512] | **empty on [6, 4096]**; [4096, 32768] alive at the cap |
| Tube extinction structure | — | **9/8 cascade (PROVED)** |
| Wall break | No | **No** |

## Corrections recorded

1. B₅ *does* have a forbidden gap, (2/5, 3/5) in a/4, so it's critical, not gap-free. Every odd y expanding is right, but a relay also needs odd images.
2. The width cap 8/9 holds from t = 0.
3. "One word per component" is false. The letter also flips at integers of x. Refined pieces carry one word each, about 1.7 per component.
4. The martingale is exact in the random-phase model only. The real tube is a slight supermartingale (0.111253 removed vs 1/9) with about 3× the variance.
5. The brief's engine is exact but still carries 3.17t-bit numbers. The age engine is 13× faster again.
