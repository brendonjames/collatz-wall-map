# Build 529: the whole line, and how far Piece 2 gives

**Folder:** `wholeline529/` · **Read-only deps:** `alldoverlap488/`, `overlap458/`, `allones426/`, `fibercancel339/`, `reposync411/`, `harness294/` · **Verify:** `python3 -I -B wholeline529/scripts/verify529.py` → `raw/verify.txt` (14 checks)

## Where we were

488 left the ridge in this state:

- The ridge is R_0 = 1, R_d(y) = a(y)·R_{d−1}(y/3) + b(y)·R_{d−1}((y−2)/3), with weights a = |2cos(πy/3)| and b = |2cos(π(y−2)/3)|.
- On the window [−1, 0], one positive test function g with Lg ≤ λ₊g (λ₊ = 3.188113720) caps everything. That was Piece 1, PROVED.
- Off the window, 488 proved the twin and the third-period translates. The "generic part of the period" was left OPEN, behind what 488 called the one-trit wall. A test function that only remembers the position mod 3 can't work, because a + b peaks at 2√3 = 3.464, which is above λ₊.

The queue pitched two things. The first was the domain I_d = [−3^d − 1, 0], which covers a whole period and maps into itself without wrapping. The second was a k-trit envelope G_k, to see whether induction gets past the wall.

## The short version

- **The no-wrap lemma is PROVED, and it's one line.** Both branches send I_d into I_{d−1}: (−3^d − 1)/3 ≥ −3^{d−1} − 1, and (−3^d − 1 − 2)/3 = −3^{d−1} − 1 exactly. The right end goes 0 → 0 and 0 → −⅔. verify checks this as exact fractions for d ≤ 199.
- **The wall falls once the envelope remembers k trits.** I built a whole-line envelope G on the circle y mod 3^k. It equals 488's g on the window and is piecewise constant off it. With it:

  **R_d(y) ≤ β·λ₊^(d−d₁)·G(y mod 3^k) for every real y and every d ≥ d₁.** CERTIFIED for (k, d₁) = (3, 7), (4, 7), (5, 7), (7, 7), (8, 8), (9, 9). (COMPUTER-ASSISTED, rigorous cells)

  So **sup over the whole line of R_d ≤ 1.116950·λ₊^d** for every d ≥ 9. The measured window max is 1.1168·λ₊^d. The whole-line bound is within 0.02% of what the window actually reaches.
- **Piece 2 gets a cap on almost the whole period.** For every d ≥ 9, both defect slides u = 1, 2, and every θ whose residue mod 3^9 is off the window:

  **F_{d+1}(θ; u) ≤ 0.922337·λ₊^(d+1).** (COMPUTER-ASSISTED)

  At distance ≥ ¼ from the window lattice the cap drops to 0.791. The measured value there is about 0.73. This is a uniform, all-d version of the 16% margin 488 could only measure.
- **What's still OPEN:** the thin lattice θ ∈ [−1, 0] + 3^9·ℤ, minus the copies 488 already handled (window + 3^d ℤ and the twins). That's a set of density 3^−9 ≈ 5·10⁻⁵ of the period. On it the envelope only says "≤ the window value", and that isn't enough.
- **So E2 does not fire.** Piece 2 isn't fully unconditional, so the chain to 0.8927645 for 100% of primitive h stays CONDITIONAL. It now rests on a much smaller hypothesis than before: those lattice copies, instead of the whole generic part. `chain458.py` was not rerun, because nothing in its input changed.

## How the envelope beats the one-trit wall

### The trick: remember k trits, and max over the one you forget

Take G on the circle of length P = 3^k. When you go one level down, y ↦ y/3, you know y mod P, so you know y/3 mod P/3. The **top trit is lost**. The honest thing is to take the max over the three ways the lost trit could be filled in:

$$(UG)(y) = a(y)\max_{t=0,1,2} G\!\left(\tfrac{y}{3} + t\,3^{k-1}\right) + b(y)\max_{t=0,1,2} G\!\left(\tfrac{y-2}{3} + t\,3^{k-1}\right).$$

If UG ≤ λ₊G everywhere and the seed R_{d₁} ≤ βG holds everywhere, induction gives R_d ≤ βλ₊^(d−d₁)G for all d ≥ d₁. At each step the real point y/3 lands on one of the three translates, so the max covers it.

With k = 1, the max over the lost trit is the whole circle, and you hit 488's wall: the worst phase costs a + b = 3.464. With k ≥ 3, the lost trit is the *top* one, a coarse position far from where the weights live. The two weights then only see the fine trits, which G remembers exactly. That's the "correlation between consecutive trits" 488 said a proof would need: the envelope stores it in its k-trit memory.

### Building G

`scripts/env529.py k NOFF d1`:

1. **Window:** G = g, 488's K = 128,000 piecewise-linear eigenvector, recomputed with the same recipe. Its certificate Lg ≤ λ₊g is re-proved here, with exact range-max over knots (a sparse table, so any interval width is handled).
2. **Seed:** R_{d₁} is bounded on cells by interval path products with outward-rounded cosines. Its period 3^{d₁} can be longer than P, so every lift y + mP is folded onto the same residue cell and the max is taken. β is the worst ratio R_{d₁}/g on the window.
3. **Off-window G:** piecewise constant with NOFF = 64 cells per unit. It's built by value iteration, G ← max(seed, UG/λ'), where λ' = λ₊(1 − 10⁻⁷) leaves strict slack.
4. **Three checks, all on cells with rigorous bounds:**
   - (W) Lg/g ≤ λ₊ on the window.
   - (A) On the window's own images, the translates t = 1, 2 never beat g, so UG = Lg there.
   - (B) UG/G ≤ λ₊ on every off-window cell.

### What it looks like inside

- **G_off peaks at 0.8258, right at the window edge** (y = 0⁺). That's just continuity: R is continuous across the edge. Everywhere else off the window, G sits lower.
- **The off-window self-rate is about 2.955.** I re-ran the iteration with rates below λ₊. At 3.15 and 3.0 the off-window part still converges. Only the window test refuses. At 2.8 it blows up, and the scan puts the blow-up between 2.8 and 3.0, with UG/G stuck at 2.955. **Off the window, the ridge on its own would grow at about 2.955 per level, well below 3.188.** The only thing that drives it up to λ₊ is mass leaking in from the window. That's your "energy leak" picture in hard numbers: the window is the furnace, and the rest of the line is radiators fed by it. (MEASURED)
- **The certificate is tight.** The certified constant is 1.116950 at k = 9, and the measured window max ratio is 1.1168 at every d = 7..13. A pointwise test at 110,000 random points for d = 7..11 gets as close as 0.99989 of the bound without crossing it.

## Piece 2: from envelope to defect cap

The defect at level d + 1 is F_{d+1}(θ; u) = a(θ)R_d(θ/3) + b(θ)R_d((θ−2)/3 − u·3^{d−1}). The slid copy is the whole difficulty. But once d ≥ k, the slide u·3^{d−1} is a multiple of 3^{k−1}. So mod P, the slid point is just one of the three top-trit translates that UG already maxes over. That gives:

$$F_{d+1}(\theta;u) \le \beta\,\lambda_+^{d-d_1}\,(UG)(\theta \bmod 3^k) \quad\text{for every } d \ge \max(d_1, k),\ u = 1, 2.$$

Divide by λ₊^(d+1) and read off the cap cell by cell:

| k | d₁ | cap, all off-window θ mod 3^k | cap at distance ≥ ¼ from the lattice | open density |
|---|---|---|---|---|
| 3 | 7 | 0.922351 | 0.760839 | 3.7·10⁻² |
| 4 | 7 | 0.922351 | 0.766598 | 1.2·10⁻² |
| 5 | 7 | 0.922351 | 0.771068 | 4.1·10⁻³ |
| 7 | 7 | 0.922351 | 0.780858 | 4.6·10⁻⁴ |
| 8 | 8 | 0.922343 | 0.785786 | 1.5·10⁻⁴ |
| 9 | 9 | 0.922337 | 0.791033 | 5.1·10⁻⁵ |

(COMPUTER-ASSISTED.) The 0.922 is 1.1169 × 0.8258: the edge cell's G times the window constant. The "far" cap rises slowly with k because a bigger circle has more mid-scale structure in its off-window part. It's still well under 1, and it's sitting near the measured 0.73–0.84 from 488.

### The gap, and why it is stubborn

Points θ ≡ window (mod 3^k) that aren't in window + 3^d ℤ are windows sitting at intermediate scales. Here's what the envelope sees at such a point:

- The k-trit memory says "this looks exactly like the window", so G hands back g ≤ 1.
- The window constant 1.117 then multiplies that, giving a bound of about 1.117 > 1.

Raising k makes the set thinner, but it never empties it for all d at once.

I tried the obvious fix on paper: unroll J levels until the coarse shift becomes an integer m ≢ 0 mod 3. Then compare G(z + m) with g(z) and use Lg ≤ λ₊g on the path sum. It fails by a hair. Near the window edge, G(z + 1) ≈ g(z) (the edge cell again), so the ratio c is about 1 and the product c × 1.117 > 1. **The edges are the whole problem.** They're also exactly the "margins" 488 set aside. A build that closes Piece 2 needs one of two things:

- a sharper constant at the edge, a window g that knows about its neighbour, or
- a second test function for the margin zone that tracks how the edge value decays as you walk away from the window. (HEURISTIC plan)

## Lethal controls

| control | result |
|---|---|
| rate 3.15 < λ₊ | refused by (W): Lg/g = 3.188 > 3.15 |
| rate 2.80 | off-window iteration blows up (G_off reaches 10⁶) |
| seed depth d₁ = 7 with k = 8 | refused by (A), translate ratio 1.014. A period copy of the window (R_7 has period 3^7 < 3^8) lands off-window at y = 2186.5 and outranks g. The fold catches it. |
| pointwise inequality at 110,000 random points, d = 7..11 | max ratio 0.99989 ≤ 1 |

Two rigour fixes went in while building this. Both are now in the script, and both are covered by verify:

- The window range max first looked at only four knots, so it could miss interior knots on wide intervals. It now uses a sparse table, which is exact.
- The seed first only checked one copy of the circle. It now folds all 3^{d₁−k} lifts.

## Measured ridge (E2_measure_d13)

`scripts/measure529.py`: exact recursion with 2^d paths, a 20,000-point grid over the whole period, and golden refinement around the best 20 points.

| d | window max / λ₊^d | whole-period max / window max |
|---|---|---|
| 1 | 1.086568 | 1.000000 |
| 4 | 1.116420 | 1.000000 |
| 7 | 1.116834 | 1.000000 |
| 10 | 1.116819 | 1.000000 |
| 13 | 1.116797 | 0.999759 (grid resolution) |

At every d the whole-period max sits at y = −½, the window's own peak. This is MEASURED evidence for max_{I_d} R_d = max_{[−1,0]} R_d. The certificate proves the weaker but uniform statement sup_line R_d ≤ 1.11695·λ₊^d.

## Claims

| Claim | Tag |
|---|---|
| No-wrap: both branches send I_d into I_{d−1} | PROVED |
| Whole-line envelope R_d ≤ βλ₊^(d−d₁)G(y mod 3^k), k = 3..9 | COMPUTER-ASSISTED |
| sup_line R_d ≤ 1.116950·λ₊^d for every d ≥ 9 | COMPUTER-ASSISTED |
| max over I_d of R_d equals the window max | MEASURED d ≤ 13; OPEN in general |
| F_{d+1}(θ; u) ≤ 0.922337·λ₊^(d+1) for θ mod 3^9 off the window, d ≥ 9 | COMPUTER-ASSISTED |
| The same at distance ≥ ¼ from the lattice: ≤ 0.791 | COMPUTER-ASSISTED |
| Piece 2 on the lattice [−1, 0] + 3^9ℤ, outside 488's translates and twins | OPEN |
| Global rate √(λ₊/4) = 0.8927645 for 100% of primitive h | CONDITIONAL (only on the lattice copies now) |
| Off-window self-rate ≈ 2.955 (the window feeds the rest) | MEASURED |
| Closing the edges needs a margin-aware second test function | HEURISTIC |

## Files

- `scripts/env529.py`: envelope builder and certificate. Usage `env529.py k NOFF d1 OUT.txt OUT.json`; the env var `CTRL_LAMP` overrides the rate for controls.
- `scripts/measure529.py`: measured whole-period vs window maxima, plus the exact no-wrap check.
- `scripts/verify529.py`
- `raw/E1_env_k{3,4,5,7}_d7.{txt,json}`, `raw/E1_env_k8_d8.*`, `raw/E1_env_k9_d9.*`, `raw/CTRL_lam315.*`, `raw/CTRL_lam280.*`, `raw/CTRL_k8_d7_periodtwin.*`, `raw/E2_measure_d13.{txt,json}`
