# Build 488: the window half of the all-d overlap lemma is now a theorem, the period has a twin, and one piece of open ground is left

**Folder:** `alldoverlap488/`. **Read-only deps:** `overlap458/` (the slide lemma, its bases, the eigenvalue bracket, the chain), `allones426/`, `thetaridge403/`, `fibercancel339/`, `reposync411/`, `harness294/`.

**Scripts:**
- `scripts/window488.py`: Piece 1, the uniform window cap for all d.
- `scripts/translate488.py`: the third-period translates of the window.
- `scripts/period488.py`: the landscape of the whole period, for d = 2…8.
- `scripts/verify488.py`

**Raw:**
- `E1_window.txt` and `.json`
- `E2_translates.txt` and `.json`
- `E2_period.txt` and `.json`
- `verify.txt` (10/10), `harness.txt`, `namescan.txt`

## Short version

The target was T_{d+1}[exact d] ≤ λ₊^(d+1) for **every** d. That would drop the global rung-3a rate from 0.897791 to √(λ/4) ≈ 0.89276 for 100% of units. 458 said two pieces were missing. Here is where each one stands now.

- **Piece 1, the window: PROVED for every d ≥ 3 (computer-assisted, rigorous cells).** On θ ∈ [−1, 0]:

  F_{d+1}(θ; defect) ≤ **0.970415 · λ₊^(d+1)** for every d ≥ 7.

  For d = 3…6 there are individual constants, all < 1 (worst: 0.99716 at d = 3).

  The tool turned out to be simpler than projective contraction. One positive test function g with Lg ≤ λ₊g is enough. **Pushing an upper bound through a positive operator can only grow it by λ₊ per level.** So one finite check at d₁ = 7 bounds every deeper level at once.
- **Piece 2, the rest of the period: PARTLY PROVED, the rest OPEN.**
  - **The twin (PROVED):** F_{d+1}(−1 − θ + u·3^d) = F_{d+1}(θ). Every window value shows up again a third of the period away, in exactly the same shape. The sampled "outside" maximum ties the window maximum for that reason alone.
  - **The third-period translates of the window (PROVED, all d ≥ 7):** the cap is ≤ 0.970415 where one copy is unslid (that is the twin's neighbourhood) and ≤ **0.820941** where both copies slide.
  - **Everything else (MEASURED d = 2…8):** the fiber stays ≤ 0.868 of the window sup for d ≥ 4, and ≤ 0.934 at d = 2, 3.
  - **I don't have an all-d proof for the generic part of the period.** I can also show why the obvious tool can't give one: any test function that only remembers one trit of position fails, because the two weights can add up to 2√3 = 3.464 > λ.
- **The chain:**
  - **CONDITIONAL** on the generic part, the global rate drops to √(λ₊/4) = **0.8927645**.
  - Unconditionally nothing moves past 458's line: ℓ(β) ≤ 18 gives 0.892206 on 99.93% of units, and the deep tail still runs at 0.897791.
- **The honest target number.** The provable rate is √(λ₊/4) with λ₊ = 3.18811372, which is **0.89276449**, not 0.892762. The last digits belong to the true eigenvalue, which we can bracket but not equal. 458 flagged this too.

## Piece 1: the window cap

### The setting, rebuilt

- R_d = L^d 1, where L h(x) = a(x)h(x/3) + b(x)h((x − 2)/3), with a = |2cos(πx/3)| and b = |2cos(π(x − 2)/3)|.
- The one-trit defect fiber is F_{d+1}(θ; u) = a R_d(θ/3) + b R_d((θ − 2)/3 − u·3^(d−1)), with u ∈ {1, 2}.
- [−1, 0] maps into itself under both branches.

### The argument (each step PROVED)

1. **Test function.** g is the K = 128,000 piecewise-linear top eigenvector. Bounding Lg/g on every cell gives **Lg ≤ λ₊g with λ₊ = 3.188113720** (and Lg ≥ λ₋g with λ₋ = 3.188071549), matching 458's bracket.
2. **The push.** Put β_d = max over [−1, 0] of R_d/g. L has non-negative weights and keeps the window, so R_{d+1} = L R_d ≤ β_d·Lg ≤ λ₊β_d·g. Hence **β_{d+1} ≤ λ₊·β_d**. An upper bound shaped like g stays shaped like g, and its height grows by at most λ₊ per level.
3. **The slide (458).** For d ≥ d₀ and θ′ ∈ [−1, 0]: R_d(θ′ ± 3^(d−1)) ≤ c_{d₀}·R_d(θ′), with c₇ = 0.734974. The second copy's argument (θ − 2)/3 lies in [−1, −⅔], inside the window. A u-shift of −2·3^(d−1) is a +3^(d−1) shift mod 3^d.
4. **Assemble.** On the window, F_{d+1} ≤ a R_d(θ/3) + c·b R_d((θ − 2)/3) ≤ β_d·[a g(θ/3) + c b g((θ − 2)/3)] ≤ β_d·K_c, where K_c is the rigorous cell max.
5. **All d at once.** For d ≥ d₁ ≥ 7, sup over the window of F_{d+1} ≤ λ₊^(d+1)·κ*, where **κ* = β_{d₁}·K_c / λ₊^(d₁+1)**.

### The numbers (`raw/E1_window.txt`; β_d from 8,192 window cells with interval path products)

| d | β_d / λ₊^d | slide c | K_c / (λ₊ max g) | **κ*** |
|---|---|---|---|---|
| 2 | 1.122899 | 0.837212 | 0.919069 | 1.032 (no cap) |
| 3 | 1.118431 | 0.781408 | 0.891568 | **0.99716** |
| 4 | 1.117337 | 0.756016 | 0.879101 | 0.98225 |
| 5 | 1.117065 | 0.743916 | 0.873170 | 0.97539 |
| 6 | 1.116993 | 0.737960 | 0.870254 | 0.97207 |
| **7** | 1.116970 | 0.734974 | 0.868793 | **0.970415, valid for every d ≥ 7** |
| 13 | 1.116920 | 0.734974 | 0.868793 | 0.970372, valid for every d ≥ 13 |

> **Window theorem (computer-assisted, rigorous).** For every d ≥ 7 and θ ∈ [−1, 0], both defect classes satisfy F_{d+1}(θ) ≤ 0.970415·λ₊^(d+1). For d = 3…6 the same holds with the constants in the table.

It lines up with everything we've seen:
- The constant 0.9704 is 1.1170 × 0.8688: the ridge's overshoot over the eigenvalue, times the slid-eigenfunction ratio κ(c₇).
- 458's certified global caps at d = 16…18 sit at 0.9761–0.9766, measured against the rounded 3.18809. Against λ₊ that is about 0.9704. **The window theorem reproduces the caps to the third digit, for all d.**

**Lethal control:** set c = 1, which is the ridge itself, unslid. The same machine returns 1.117 > 1. It does not cap what it shouldn't.

**Why the oscillation-contraction idea wasn't needed.** I expected to need the log-ratio band of R_d/h to shrink. It does: β_d/λ₊^d creeps down 1.1229 → 1.1169. But the push in step 2 only needs the *upper* side, and any single finite d₁ seeds it. The contraction would only buy the fourth decimal.

## Piece 2: the whole period

### The twin (PROVED)

Two symmetries of the ridge, each checked by induction on the two-branch identity:
- reflection: R_d(−1 − y) = R_d(y), because a and b swap and the branches swap;
- period: R_d(y + 3^d) = R_d(y).

Together they give **F_{d+1}(−1 − θ + u·3^d; u) = F_{d+1}(θ; u)**:
- the a-copy becomes the b-copy, and vice versa;
- the slide −u·3^(d−1) gets absorbed by the +u·3^d.

The verifier checks this to 4·10⁻¹² on 3,000 random points.

This explains the sampled "outside" maximum, for example at θ = −81.535 for d = 4, u = 2. It is the window's twin and ties it exactly. It is not a new peak.

### The third-period translates (PROVED for all d ≥ 7, `raw/E2_translates.txt`)

For w ∈ [−1, 0] and k = ±1: F_{d+1}(w + k·3^d) = a(w)R_d(w/3 + k·3^(d−1)) + b(w)R_d((w − 2)/3 + (k − u)·3^(d−1)).
- The a-copy is always slid.
- The b-copy is slid unless k ≡ u mod 3.

| translate | copies slid | cap / λ₊^(d+1), all d ≥ 7 |
|---|---|---|
| u = 1, k = −1 and u = 2, k = +1 | both | **0.820941** |
| u = 1, k = +1 and u = 2, k = −1 (the twin's third) | one | 0.970415 |

So the whole set "window + 3^d ℤ" and its mirror are capped for every d.

### What's left: the generic part of the period (MEASURED, OPEN)

Here "off" means off the window, the twin, and margins of ¼ around the window and ¾ around the twin's peak.

| d | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| sup off / window, u = 1 | 0.934 | 0.890 | 0.868 | 0.856 | 0.850 | 0.847 | 0.846 |
| at θ | −9.5 | −27.5 | −81.5 | −243.5 | −729.5 | −2187.5 | −6561.5 |
| sup off / window, u = 2 | 0.780 | 0.797 | 0.820 | 0.832 | 0.838 | 0.841 | 0.842 |

For R_d itself, the off-window sup is 0.7319 of the window sup at every d ≥ 5. That is the third-period echo c₃ from 458. The defect's off-window peaks are at −3^d − ½ (u = 1) and +3^d − ½ (u = 2). Those are the *ridge's* third-period echoes. Both families converge toward about 0.844 and leave a margin of about 16%.

**Why I can't close it yet: the one-trit wall.** The natural attack is a test function G on the whole line with LG ≤ λ₊G. Suppose G only remembers x mod 3 (or any fixed window of trits) and treats the next trit as unknown. The condition then needs (a + b)·G_max ≤ λ₊·G at the worst phase. But a + b peaks at **2√3 = 3.464 > λ = 3.188**, at θ ≡ −½ mod 3, so no such G exists. The ridge only grows at λ, and not at 3.464, because a path cannot sit at the peak phase trit after trit: the children of −½ land on −⅙ and −⅚, where a + b is smaller. A proof has to track that correlation between consecutive trits. Concretely, it needs a test function on cells of x mod 3^k, for some k, whose transfer inequality closes below λ₊ for the far-from-window cells. Building it is the next step. Nothing measured suggests it fails: the margin is 16% at every d we have.

**Reformulation, for the next build.** Piece 2 is equivalent to the whole-line eigenfunction P of L (the extension of h off the window) being bounded by its window maximum, away from the window's lattice of translates and twins.

## The chain (CONDITIONAL)

- 458's caps already certify the global sup for d ≤ 18. The window theorem plus the translates cover every d ≥ 19 **on the window lattice**.
- **If** the generic part holds (T_{d+1}[exact d] ≤ λ₊^(d+1) for every d), then each depth group chains at λ₊. The cohort weights fall like (2/λ₊)^d, a convergent geometric sum. So the global rate is √(λ₊/4) = **0.8927645 per trit for 100% of primitive h**, down from 0.897791.
- **Unconditionally:** nothing changes past 458. That is 0.892206 for ℓ(β) ≤ 18 (99.93% of units), with the deep tail at 0.897791.

## Claim ledger

| claim | tag |
|---|---|
| Lg ≤ λ₊g, λ₊ = 3.188113720 (test function, cell-rigorous) | COMPUTER-ASSISTED |
| Push lemma β_{d+1} ≤ λ₊β_d | PROVED |
| **Window cap F_{d+1} ≤ 0.970415·λ₊^(d+1) on [−1, 0] for all d ≥ 7; d = 3…6 individually < 1** | **PROVED (computer-assisted, rigorous cells)** |
| d = 2 not covered by the window argument (κ* = 1.032; covered by 426's direct caps) | COMPUTER-ASSISTED |
| Twin symmetry F(−1 − θ + u3^d) = F(θ); R_d reflection and period | PROVED |
| Third-period translates capped (0.8209 both slid, 0.9704 one) for all d ≥ 7 | PROVED (computer-assisted) |
| Generic part of the period ≤ 0.868 of window sup (d = 4…8) | MEASURED |
| One-trit test functions cannot close piece 2 (2√3 > λ) | PROVED |
| Generic part for all d; global rate 0.8927645 for 100% of units | OPEN / CONDITIONAL |
| Provable target is √(λ₊/4) = 0.89276449, not the 0.892762 of the true λ | PROVED (arithmetic) |

## Gates

| gate | result |
|---|---|
| `verify488.py` | 10/10 PASS (`raw/verify.txt`) |
| `harness294` selftest | see `raw/harness.txt` |
| namescan | see `raw/namescan.txt` |
| writes outside `alldoverlap488/` | none (scratch in `/tmp/v488`) |
