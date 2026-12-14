# Build 316: Raising the cone floor from 64 to 2³². The tree shrinks, the cone turns pure, and every y₀ ≥ 10 of weight ≤ 25 drops within 95 returns

Folder: `tightcone316/`.
- `scripts/exctree316.c`: Build 303's engine plus a floor parameter, a pure-cone mode (`logY < 0`) and OpenMP sharding of a depth-D₀ frontier with per-thread counters.
- `scripts/tightcone316.py`: modes P0, SADDLE, GROWTH. `scripts/gapext.py` extends the one-sided gap scan.
- `scripts/ctrl316.py`: a generic weight-capped cone tree in exact rationals for any machine. `scripts/sad_ctrl.py` solves the saddle for the control machines, and `scripts/ctrlfacts.py` holds the cycle and ghost facts.
- `scripts/mkbrief316.py` patches the master brief.
- All output is in `raw/`.

Loaded from disk before starting: `excursion303/build303.md` with its engine `exctree303.c` and the `tree_K23.txt` and `CTRL.txt` outputs, `emptycell281/build281.md` (the 2³² scan), `postseam299/build299.md`, `cantor89_315/build315.md`, `lockstep307/` for the B₅,₃ definition, and `harness294/MASTER_BRIEF_278_314.md`.

## The short version

1. **Your free upgrade is real (PROVED, given Build 281's scan).**
   - A minimal counterexample must start at y₀ ≥ 2³², and it never dips below y₀. So every value along its orbit is ≥ 2³², and the worst-case slopes may be taken there: **−1, −0.4150374992, +0.1699250016, +0.1699250018**.
   - The rest of Build 303's equivalence carries over unchanged. Read with the 2³² cone, e_min(m) → ∞ holds exactly when every B₃,₂ orbit in ℕ ends at {1} or {7, 9}.
2. **At the 2³² floor the cone becomes the pure cone 3^U ≥ 2^K, node for node (PROVED for every node with ≤ 75,234 consumed bits).**
   - The perturbed slopes sit at most 3.36·10⁻¹⁰ bits above the pure ones.
   - 3^U can approach 2^K from below only as closely as the one-sided gap of log₂3 allows, and that gap beats the accumulated perturbation all the way to K = 75,234.
   - Checked directly: the pure-cone engine and the 2³² engine give identical node counts at every weight and every depth up to weight 20, with zero rounding ambiguity.
   - **One correction to the brief:** the coincidence does *not* reach 17 million bits. At K = 75,235 the gap (1.58·10⁻⁵) first falls below the perturbation budget (2.53·10⁻⁵). That doesn't matter here, because the deepest node in this build eats under 300 bits.
3. **The tree shrank, as you predicted (COMPUTER-ASSISTED).**
   - At weight 23 it has **2,430,753,120 nodes**, against Build 303's 6,357,110,558, a factor of 2.615 smaller. Emax(23) = **79**, against 84.
   - On 4 cores the K = 23 run took 62 s, against 303's 661 s single-threaded.
   - I then pushed to **K = 25: 26,746,599,660 nodes, Emax(25) = 94**, in about 12 minutes. Every run had zero ambiguous nodes and no node hit the depth cap.
4. **New all-ℕ benchmark (COMPUTER-ASSISTED): every y₀ ≥ 10 in ℕ with S₂(y₀) ≤ 25, of any bit length, drops strictly below itself within 95 returns.** Build 303's y₀ ≥ 64 caveat is gone.
5. **The saddle law, solved to 15 digits (HEURISTIC model, exact numbers).**
   - min_θ Ψ(x*, θ) = 1 at **x\* = 0.281498276134876** and **θ\* = 3.28904770271098**. That gives a tree growth of **1/x\* = 3.55241962306321 per weight level**.
   - The measured ratio is 3.305 at K = 23 and 3.320 at K = 25, and it is still climbing: 3.17, 3.20, 3.22, 3.25, 3.27, 3.29, 3.305, 3.314, 3.320. It approaches the saddle from below, the way a count with a polynomial correction should.
   - The same saddle at 303's floor of 64 gives 3.756. The gap between the two trees should therefore widen by 3.756/3.552 = **1.0573 per level**. Measured: 2.480 → 2.615, which is ×1.054. The saddle gets the *difference* between the two floors almost exactly.
6. **c_e\* needs a second step, and then it comes out at 0.1838 (HEURISTIC).**
   - The point x* counts every node, and those nodes live at about 1.68 levels per bit. The *cheapest* deep nodes sit at a different saddle point.
   - Counting nodes at depth m whose weight is ≤ c·m and setting that count to 1 gives **c_e\* = 0.183828 bits/return**, at x = 0.0728 and θ = 3.727. So Emax(K) ≈ 5.44·K in the long run.
   - Measured, K/Emax is 0.291 at K = 23 and 0.266 at K = 25, still sliding down. At the 64 floor the same calculation gives 0.1700, below 303's 0.27.
7. **The controls behave.**
   - B₅,₂'s 134-cycle, which peaks at 1,072,610, now leaks **−0.485 bits per lap** in the cone, against −0.039 at the 64 floor. So weight 2 closes at depth 133: one lap and out.
   - But B₅,₂'s saddle growth is **57,753 per weight**, because its drift of −0.0086 is nearly critical. Weight 4 already blows past 3 million nodes to the depth cap.
   - B₅,₃ has positive drift, and its saddle is x* = 0: there is **no weight price at all**. Its tree hits the depth cap at weight 2.
   - The ghosts −5 and −9 have infinite weight, so they never enter the tree.

---

## P0. Premise checks (`raw/P0.txt`)

### P0.1 The exact slopes at y ≥ 2³²

Each return ratio has the form (p·y + c)/(2ᵏ·y) with c ≥ 0, so it decreases in y. Its worst case over y ≥ Y₀ is at y = Y₀.

| letter | exact worst ratio | slope (bits) | excess over pure | floor at 2⁴⁴ | floor at 2⁴⁸ |
|---|---|---|---|---|---|
| H | 1/2 | −1 | 0 | exact | exact |
| S | 12884901889 / 17179869184 = (3·2³² + 1)/2³⁴ | −0.4150374991668759 | 1.12·10⁻¹⁰ | −7301416900753 (frac .168) | −116822670412046 (frac .684) |
| L | 38654705669 / 34359738368 = (9·2³² + 5)/2³⁵ | +0.1699250016289255 | 1.87·10⁻¹⁰ | 2989352242253 (frac .749) | 47829635876059 (frac .983) |
| L′ | 38654705673 / 34359738368 = (9·2³² + 9)/2³⁵ | +0.1699250017782160 | 3.36·10⁻¹⁰ | 2989352244880 (frac .095) | 47829635918081 (frac .522) |

None of the fractional parts sits near 0 or 1, so no slope lands on a rounding tie at either scale. The engine stores each slope as [floor − 1, floor + 2] at scale 2⁴⁴ and prunes a node only when even the upper sum is negative. That makes the kept set a superset of the true cone. **Ambiguous nodes (lower sum < 0 ≤ upper sum): 0** in every run.

### P0.1 The equivalence, re-derived at the 2³² floor (PROVED, given 281)

- **(⇐) A bounded-weight infinite cone path means some orbit fails to converge.** Bounded weight freezes the residues r_W on a single nonnegative integer r, and the infinite word is r's own orbit word. If r converged it would end in S^∞ (the fixed point 1) or (L′S)^∞ (the cycle 7 → 9 → 7). Their per-lap cone sums at the 2³² floor are −0.415 and −0.245. Both drift to −∞ and leave the cone. So r does not converge.
- **(⇒) A failing orbit gives a bounded-weight infinite cone path.** Take the least y₀ whose orbit fails to converge.
  - By Build 281, y₀ ≥ 2³².
  - The orbit never drops below y₀: if it reached some y′ < y₀, then y′ would converge by minimality, and so would y₀.
  - So every yₜ ≥ y₀ ≥ 2³². There each true ratio is ≤ the perturbed one, and the product of the true ratios is yₜ/y₀ ≥ 1. So every prefix lies in the cone, with weight S₂(y₀ mod 2^(Kₜ)) ≤ S₂(y₀), which is finite.
- **The drop bound.** Take y₀ ≥ 2³² with S₂(y₀) ≤ K. If it has not dropped within m returns, then y₀,…,y_m ≥ y₀ ≥ 2³², and its word prefix of length m is a node of weight ≤ K. So m ≤ Emax(K), and the drop comes within Emax(K) + 1 returns. A tie yₜ = y₀ counts as "not dropped", and the engine keeps sum = 0, so ties are handled.
- **Below 2³²**, Build 281 shows (`emptycell281/raw/SCAN_b32_2p32.txt`) that every start drops below itself within 27 returns, apart from the cycle points {1} and {7, 9}. So **y₀ ≥ 10 drops within max(27, Emax(K) + 1)**, everywhere in ℕ.

### P0.2 The 2³² cone equals the pure cone (PROVED up to 75,234 bits; MEASURED node-for-node to weight 20)

A node with U threes and K consumed bits has pure sum U·log₂3 − K. The perturbed sum exceeds it by at most m·δ ≤ K·δ, where δ = 3.36·10⁻¹⁰, because every letter eats at least one bit. So the two cones can only disagree at a prefix whose pure sum lies in [−K·δ, 0). That needs the one-sided gap g(K) = K − ⌊K/log₂3⌋·log₂3, which measures how close 3^U gets to 2^K from below, to be ≤ K·δ. The record gaps:

| K | U | g(K) | 1 − 3^U/2^K | K·δ | margin |
|---|---|---|---|---|---|
| 8 | 5 | 0.0752 | 0.0508 | 2.7·10⁻⁹ | ×2.8·10⁷ |
| 65 | 41 | 0.01654 | 0.0114 | 2.2·10⁻⁸ | ×7.6·10⁵ |
| 485 | 306 | 0.0014748 | 0.00102 | 1.6·10⁻⁷ | ×9053 |
| 1539 | 971 | 0.0014118 | 0.00098 | 5.2·10⁻⁷ | ×2731 |
| 24727 | 15601 | 2.62·10⁻⁵ | 1.8·10⁻⁵ | 8.3·10⁻⁶ | ×3.16 |
| **75235** | 47468 | 1.58·10⁻⁵ | — | 2.53·10⁻⁵ | **×0.62: first possible disagreement** |

So your "up to m ≤ 1000" claim is right, with room to spare: up to 1000 steps means at most 3000 bits, where the margin is still about ×1500. The "17 million bits" claim breaks at K = 75,235, because the gaps shrink while the perturbation budget grows linearly with K. In this build the deepest node eats under 300 bits.

Direct check (`raw/P0_pure_K20.txt` against `raw/P0_Y32_K20.txt`): the pure cone (`exctree316 3 20 300 -1 10`, ratios exactly 3/4 and 9/8, zero ambiguity) and the 2³² cone give **identical** per-weight and per-depth counts and the same deepest word, up to weight 20. Because E_∞ ⊆ E_(2³²), equal counts mean equal sets.

---

## E1. Exhausting E_(2³²) (`raw/E1_p3_Y32_K23.txt`, `raw/E1_p3_Y32_K25.txt`, `raw/E1_compare303.txt`)

**Engine validation.** At floor 64, `exctree316 3 14 300 6 4` reproduces `exctree303 3 14 300` exactly at every weight level, up to Emax(14) = 45. The exact-rational Python tree (`ctrl316.py B32`) reproduces the C counts at the 2³² floor up to weight 10.

| K | 303: \|E₆₄,≤K\| | 303: Emax | **316: \|E_(2³²),≤K\|** | **316: Emax** | shrink factor | 316 growth ratio |
|---|---|---|---|---|---|---|
| 14 | 107,137 | 45 | 65,851 | 40 | 1.627 | 3.028 |
| 16 | 1,164,082 | 52 | 643,072 | 49 | 1.810 | 3.143 |
| 18 | 13,070,092 | 59 | 6,523,200 | 58 | 2.004 | 3.200 |
| 20 | 152,149,685 | 73 | 68,299,026 | 69 | 2.228 | 3.248 |
| 22 | 1,823,848,730 | 80 | 735,426,489 | 73 | 2.480 | 3.291 |
| 23 | 6,357,110,558 | 84 | **2,430,753,120** | **79** | 2.615 | 3.305 |
| 24 | — | — | **8,056,319,743** | **87** | — | 3.314 |
| 25 | — | — | **26,746,599,660** | **94** | — | 3.320 |

Run details: 4 OpenMP threads; the depth-12 frontier has 112,133 shards. K = 23 took 62 s and K = 25 took about 12 minutes, roughly 37 million nodes per second. Ambiguous nodes: 0. Depth-capped nodes: 0. The deepest weight-25 node sits at depth 94:
`LllLlLllSLSlLllLSllLlSLllLHlSlSlllSLlSLLlHLLLlllSLLSLLllLLlLlLlSHLlLLlHLSllSSlLLlLllLlSlHLlSSl`
Here l stands for L′. The word is almost all long steps, with a few S steps and only 4 halvings.

**The new all-ℕ sparse-seed benchmark (COMPUTER-ASSISTED):** *every positive integer y₀ ≥ 10 with S₂(y₀) ≤ 25, of any bit length whatsoever, drops strictly below y₀ within 95 returns.*

The shrink factor is not a constant. It grows by about 1.054 per level, and §E1.2 explains why.

---

## E1.2 The saddle law (`raw/E1_2_saddle.txt`)

Here is the model, built from scratch. At a node whose state looks random mod 8, each child reads a fresh block of bits: H reads 1, S reads 2, and L and L′ read 3 each, as the paired blocks b and b ⊕ 4. Weight each node by x^(weight). The expected weight factor of a child is then (1+x)/2 for H, (1+x)²/4 for S, and (1+x)³/8 each for L and L′.

Staying in the cone is the rare event "the running slope sum never goes negative". To price it, tilt every step by 2^(θ·slope) and minimise over θ > 0. The tilt pushes weight onto the paths that climb, and the minimum is the exponential survival rate. That gives your Ψ:

Ψ(x, θ) = (1+x)/2 · 2^(−θ) + (1+x)²/4 · (3/4)^θ + (1+x)³/4 · (9/8)^θ.

Since the cone is now pure, these are exactly the right slopes. The weight-x generating function of all cone nodes converges exactly when min_θ Ψ(x, θ) < 1.

| quantity | value |
|---|---|
| x* (radius) | **0.281498276134876** |
| θ* | **3.28904770271098** |
| **1/x\* (growth per weight level)** | **3.55241962306321** |
| typical weight per return of the counted nodes, x*·G′/G | 0.59518 (≈ 1.68 returns per bit) |
| same saddle at 303's floor of 64 | x* = 0.26624533, **1/x\* = 3.75593440**, θ* = 3.0958 |
| sanity check at x = 1: min Ψ = 4·φ | 3.34027 at θ = 2.1913 |

**Your quick check, "yes, and".** Your x = 0.29 at θ = 3.5 gave Ψ ≈ 1.02. That is the right neighbourhood. The exact point is a little lower in x and a little lower in θ, and it gives 3.552 rather than 3.45.

The thing to compare it with is not 303's 3.49. That was measured on the floor-64 tree, whose own saddle is 3.756. Both measured ratios sit *below* their saddles and climb toward them. The 2³² tree goes 3.17 → 3.320 over K = 17…25, still rising by about 0.006 per level.

**The sharpest test is the difference between the floors.** The saddle predicts that the floor-64 tree outgrows the 2³² tree by 3.7559/3.5524 = **1.0573 per level**. Measured, the shrink factor climbs from 2.480 to 2.615 between K = 22 and 23 (×1.054), and from 2.228 to 2.351 between K = 20 and 21 (×1.055). The saddle captures how much the floor matters, almost to the third digit.

**Why x\* doesn't give c_e\* on its own.** The nodes counted by x* are the typical ones, at about 0.6 bits per return. e_min(m)/m asks for the *cheapest* depth-m node, which lives in a different tilt. Count the depth-m nodes of weight ≤ c·m:

#(m, ≤ cm) ≈ min over x ≤ 1 of [ G(x) · x^(−c) ]^m,  where G(x) = min_θ Ψ(x, θ).

The cheapest depth reachable at bit price c is where this count drops to 1, i.e. log G(x) = c·log x with c = x·G′(x)/G(x).

| | x_e | θ_e | **c_e\*** | Emax(K) ≈ K/c_e* |
|---|---|---|---|---|
| floor 2³² (pure cone) | 0.07278353 | 3.72749 | **0.183828140** | 5.44·K |
| floor 64 | — | — | 0.170045 | 5.88·K |

Measured on the 2³² tree, K/Emax(K) = 0.333 (K = 15), 0.310 (18), 0.290 (20), 0.291 (23), 0.276 (24), 0.266 (25). It is still sliding toward 0.184. Build 303's 0.27 was a finite-K reading on the floor-64 tree, whose own limit is 0.170.

Status: the formulas and digits are exact for the model (COMPUTER-ASSISTED numerics). That the real tree follows the model, with random-looking low bits at every node, is HEURISTIC. The measured ratios and slopes move toward the predictions and haven't arrived.

---

## Controls (`raw/CTRL.txt`)

| control | what happens at the 2³² floor | verdict |
|---|---|---|
| **B₅,₂** (H; (5y+3)/4; (25y+5)/8; (25y+1)/8), 303's convention | The 134-cycle through 5 (max 1,072,610, U = 101, K = 235) has true lap sum 0. Its cone lap sum is **−0.4853 at 2³²**, against −0.0389 at 64: with the cycle wholly below the floor, the slopes no longer prop it up. Weight 2 closes after 264 nodes at depth 133, exactly one lap. But the saddle for B₅,₂ gives **1/x\* = 57,753 per weight** (min_θ Ψ(0, θ) = 0.99997, drift −0.0086), and weight 4 runs past 3 million nodes, reaching depth 300. | MEASURED. The meter is honest: a near-critical map gets a near-infinite weight price. |
| **B₅,₃** (H; (5y+1)/4 on 3 mod 4; (25y+7)/8 on 1 mod 8; (125y+39)/16 on 13 mod 16; (125y+47)/16 on 5 mod 16), from Build 307 | Drift is +0.1567. min_θ Ψ(0, θ) = 1 at θ = 0, so **x\* = 0: no exponential weight price**. The weight-2 tree already hits the depth cap of 300, and weight 4 runs past 3 million nodes. | MEASURED. This is the runaway control: the meter refuses to certify. |
| **Ghosts −5, −9** | 63 one-bits in the low 64 bits; infinite 2-adic weight; never in a weight-capped tree. | PROVED (as 303) |
| **Rational ghosts 76/5, 251/13** | Periodic 2-adic expansions with infinite weight (33 one-bits in 64). | PROVED |
| **Any positive cycle at or above the floor** | Its true ratios multiply to 1 and the perturbed ratios dominate them, so it gives an infinite cone path of bounded weight. Raising the floor to 2³² only *excludes* cycles from this lemma. It can never manufacture one. | PROVED |
| **5x+1, halving wire, B₃** | Unchanged from 303: 5x+1 has positive cycles, the wire's tree is the root, and B₃ is Build 293's single path. | — |

---

## E2. Master brief (`harness294/MASTER_BRIEF_278_316.md`)

- Patched from `MASTER_BRIEF_278_314.md` by `scripts/mkbrief316.py`. Build 315 had not been folded in yet, so the new brief adds both 315 and 316:
  - header bullets;
  - the §1 excursion row and §0(C) slice;
  - new barrier items **41** (phase-blind bounds on Z_m are dead, from 315) and **42** (the floor-raising lemma and the pure cone, from 316);
  - the §4 Audit 269 tally;
  - the §5 file rows;
  - the §6 status and closing paragraph.
- `BLINDSPOT_CHALLENGE.md` is resynced. Its Rung 4 "finite levels are not enough" line now reads: weight ≤ 25 ⇒ drop within 95 returns for every y₀ ≥ 10, with the 3.552 growth law. The pre-316 copy is in `harness294/raw/BLINDSPOT_CHALLENGE_pre316.md`.
- `blindspot_harness.py --selftest` → **SELFTEST PASSED, 32/32 [ok], 0 FAIL** (`raw/selftest316.txt`).

---

## Verdict

1. **Sharpened all-ℕ sparse-seed drop theorem (COMPUTER-ASSISTED).** Every y₀ ≥ 10 in ℕ with S₂(y₀) ≤ 25 drops strictly below y₀ within max(27, Emax(25) + 1) = **95** returns. It rests on Build 281's 2³² scan and this build's exhaustion of E_(2³²) to weight 25.
2. **The saddle law (HEURISTIC model, exact numerics).** min_θ Ψ(x*, θ) = 1 gives tree growth **1/x\* = 3.5524196231**, and the second saddle gives **c_e\* = 0.1838281404**.
   - The measured growth (3.320 at K = 25) and the bit price (0.266) both still move toward these values.
   - The floor-to-floor growth difference (1.0573 predicted, 1.054 measured) is the cleanest confirmation.
3. **What this means for the wall.** Raising the floor made the tree 2.6× smaller at weight 23 and turned the cone pure. It did not change the kind of object.
   - The growth rate is fixed by the pure cone, so the cost per weight level is a constant factor ×3.55, forever.
   - Each level closes, so nothing here leads to all of ℕ.
   - The empty cell is still empty: e_min → ∞ is still exactly the full-convergence statement.

### Audit 269 placement

| Finding | Tag | Bucket |
|---|---|---|
| Exact 2³² slopes at scales 2⁴⁴ and 2⁴⁸, no rounding ties | PROVED | A |
| e_min^(2³²) → ∞ ⟺ full B₃,₂ convergence (given 281) | PROVED | equivalence (B-list) |
| E_(2³²) = pure cone 3^U ≥ 2^K for nodes with ≤ 75,234 consumed bits | PROVED | A |
| First possible disagreement at K = 75,235 (the brief's 17 M claim corrected) | PROVED | A |
| Node-for-node pure vs 2³² equality to weight 20 | COMPUTER-ASSISTED | D |
| \|E_(2³²),≤23\| = 2,430,753,120; Emax(23) = 79 | COMPUTER-ASSISTED | D |
| \|E_(2³²),≤25\| = 26,746,599,660; Emax(25) = 94 | COMPUTER-ASSISTED | D |
| Every y₀ ≥ 10 in ℕ, S₂ ≤ 25, drops within 95 returns | COMPUTER-ASSISTED | D |
| Saddle 1/x* = 3.5524196231, θ* = 3.2890477 | HEURISTIC (exact numerics) | C |
| c_e* = 0.1838281404 (and 0.170045 at floor 64) | HEURISTIC | C |
| Floor-difference law 1.0573 vs measured 1.054 | MEASURED | C |
| B₅,₂ lap leak −0.485 at 2³²; saddle 57,753; weight 4 runs away | MEASURED | C (control) |
| B₅,₃: x* = 0, no weight price; depth cap at weight 2 | MEASURED | C (control) |
| Ghosts and rational ghosts excluded by weight | PROVED | closure axis |
| Infinite relay / aperiodic orbit | OPEN | empty cell |

### Standing benchmarks after Build 316

- B₃,₂ full excursion: weight ≤ 25 ⇒ drop within 95 returns, for every y₀ ≥ 10 (was weight ≤ 23, 85 returns, y₀ ≥ 64).
- Tree growth at the 2³² floor: 3.320 measured at K = 25; saddle 3.5524.
- c_e*: 0.1838 (heuristic); measured K/Emax = 0.266 at K = 25.
- The cone at 2³² is pure up to 75,234 bits.
