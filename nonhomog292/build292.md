# Build 292: The arbitrary-F no-go on B₃,₂, and the map of the log-length windows

**Bottom line.**

1. **Your state-collision cycle closes, and it kills every F whatsoever (E1, PROVED; walked exactly at N = 300, 600, 1200, 3000).** Take Φ(y) = log₂y + F(S₂(y), v₂(y+5), v₂(y+9)) with F an *arbitrary* table on ℕ³: no continuity, no homogeneity, no monotonicity. No such Φ can drop over every window when the windows are shorter than c₀·log₂y, with an explicit c₀ = 1/160. That covers every o(log y) window.
   - **Why it works.** The cycle has two links whose endpoints carry **identical triples**, so F cancels to the last digit no matter what it is. The leftover log₂ change is +0.0566·N minus two halving-run lengths, and that's positive.
   - **What I had to change on the way.** The brief's endpoints don't line up on their own.
     - **The landing problem.** A chain of windows can't be made to land on a chosen integer, so I make every link end inside a long *halving run*. There every point is even, so the triple is (s, 0, 0) with s fixed.
     - **The weight gap.** I force the drain's exit weight up with free high bits of the seed. Doubling needs the exit weight to be at least half the entry weight, and the exit weight is just a weight of 9^M·u, which I can't control otherwise.
     - **The parity.** The 115 block can't fix it. With inert, doubling and 115 blocks, every after-weight is even. You need a block whose ×9 has odd weight, and 31 = 11111₂ → 279 = 100010111₂, which is (5 → 5), does it. 8,128 such odd inert blocks sit below 2¹⁷.
     - **A collapse block.** (2^(6j+3) + 1)/9 is (3j+1 → 2), for when the exit is heavier than the entry.

2. **Sublinear and superlinear F die even faster, as you guessed (P0.2, PROVED).** If |F(x)| = o(|x|), the drain alone does it. Log₂ climbs 0.05664·N across chained windows while F can only move o(N). Nothing else is needed.

3. **The log-length windows W = ⌈c·log₂y⌉ (E2, COMPUTER-ASSISTED on [2¹⁰, 2²²), exhaustive, 4,193,280 seeds).**
   - **Pure log₂ y** fails on 12,384 seeds at c = 0.25, 518 at c = 0.5, 18 at c = 0.75, 3 at c = 0.85 and 1 at c = 1.0. The last survivor is 16151. It has **zero failures** at c = 1.25 and 1.5.
   - **log₂y + ψ(y mod 8)**, the shape of Build 270's delayed potential, has LP margin ε* < 0 up to c = 0.85 and turns positive at **c = 1.0 (ε* = +0.570)**. So Build 270's one-step-per-bit survivor is exactly at the threshold, and I reproduce it.
   - **Adversarial families** (the −5 and −9 drains, the halving-run-landing drain, 2ᴺ − 1, doubling gadgets) at N up to 999 all still **rise at c = 0.34** and all drop by c = 0.5.

4. **The equivalence you asked for (E2.2, PROVED as a reformulation; its content is the empty cell).** Pure log₂ certifies at W = ⌈c·log₂y⌉ exactly when every integer's forced continuation, after it spends its free low bits, contracts by more than the free prefix can gain.
   - The free prefix can be any word whose bit cost is at most log₂y. The worst one is the L-drain, worth +0.0566·log₂y.
   - So the regime c ≥ 1/3 is **equivalent** to a uniform post-seam drift bound. That's a pointwise statement about the forced, aperiodic part of every orbit, which is Audit 269's empty cell with a ruler on it. Nothing in this build proves it.

**Status of the potential program.** The sublinear side is **closed completely**: no function of (S₂, v₂(y+5), v₂(y+9)) at any window below c₀·log₂y. The only door left is a potential that reads **size** itself (bitlength, or y mod 2ʲ for growing j), at windows of order log y. That's where Build 270's survivor lives, and E2 puts its threshold at c ≈ 1.

**Standing wall: unchanged. No wall break.**

---

Folder: `nonhomog292/`.
- **Script:** `scripts/nonhomog292.py`, run as `python3 -I …/nonhomog292.py <P0|E1|E2|E2fam|CTRL>`. E2 needs numpy and scipy and takes about 2 minutes.
- **Raw outputs:**
  - `raw/P0.txt`
  - `raw/E1_cycle.txt` (every cycle, every triple, every log change)
  - `raw/E2_linear.txt`
  - `raw/E2_families.txt`
  - `raw/CTRL.txt`

---

## P0. Premise checks

| # | Claim | Verdict |
|---|---|---|
| P0.0 | Return map R: y/2; (3y+1)/4 on 1, 5 mod 8; (9y+5)/8 on 3; (9y+9)/8 on 7 | Matches the micro-step machine on y < 2·10⁵. |
| P0.1a | triple(2ᴺ − 5) = (N − 1, N, 2) | **Correct** for N = 4…3000. |
| P0.1b | triple(2ʷ(2ᴺ − 5)) = (N − 1, 0, 0) | **Correct** (w ≥ 1). |
| P0.1c | The drain y_t = 9ᵗ·2^(N−3t) − 5 runs on L, and at N = 3M it exits at 9^M − 5 ≡ 4 (mod 8), which is even | **Correct** (asserted M < 400). The gain is M·log₂(9/8) = **0.05664·N**. |
| P0.2 | Sublinear F dies on the drain alone, without doubling, collapse or recharge | **PROVED.** The chained windows from 2y₀ through the drain sum to Δlog₂ ≥ 0.0566N − O(W), and F moves by o(N). |
| P0.2' | Superlinear F dies to a single doubling jump | **Correct** for any F that is eventually increasing in S₂ at rate ≫ N. It doesn't matter anyway, because E1 covers every F. |
| P0.3a | Inert block 3(4ʳ − 1): S₂ = 2r and S₂(9B) = 2r | **Correct exactly when r ≥ 3.** At r = 1, 2 the ×9 weights are 3 and 5, not 2 and 4. |
| P0.3b | Doubling block (4ᵏ − 1)/3: (k → 2k); brief's 64(4ᵏ−1)/3 + 3 →L→ 24(4ᵏ − 1) + 4 ≡ 4 (mod 8), weights k + 2 → 2k + 1 | **Correct** (k < 300). |
| P0.3c | 115 → 1035 is 5 → 4 | **Correct**, and every pair in your hand list checks (15: 4→4, 43: 4→4, 75: 4→5, 19: 3→5, 13: 3→5, …). |
| P0.3d | "115 + (4^(k+1)−1)/3 hits both parities" | **Wrong.** With blocks of types (2r, 2r), (k, 2k) and (5, 4), every after-weight is even. What fixes parity is a block whose ×9 has odd weight. The smallest odd-weight ×9-inert one is **31 → 279, (5, 5)**. Correction recorded. |
| P0.3e | Collapse block | New: (2^(6j+3) + 1)/9 has weight exactly 3j + 1, and 9× it is 2^(6j+3) + 1, weight 2 (j < 300). |
| P0.3f | Weight-shifter | For 30 ≤ a < 400 and a/2 ≤ b ≤ 2a − 13, the solver finds blocks with S₂(H) = a and S₂(9H) = b, checked exactly. The one gap is (30, 15), a small-a corner the cycle never uses. |

---

## E1. The arbitrary-F cycle

### The construction (N = 3M; K ≥ the largest window in play)

**Link A: recharge plus drain, landing in a halving run.**
- Pick u odd with u ≡ 5·9^(−M) (mod 2ᴷ), adjusted so that v₂(9^M·u − 5) = K exactly.
- Then fix the next Lb bits of u so the odd part A = (9^M·u − 5)/2ᴷ ends in Lb ones. This works because adding 2^(K+1)·v to u adds 2·9^M·v to A, and that hits any even residue.
- Seed y₀ = 2ᴺ·u − 5. Start the chain at **z₀ = 2y₀**, whose triple is (S₂(y₀), 0, 0).
- Returns: one halving, then M L-steps to y_M = 9^M·u − 5 = 2ᴷ·A, then K halvings.
- Every point in that last run except its end is even, so its triple is **(S₂(A), 0, 0)**.
- The windows have length ≤ K, so some chain point lands in the run.
- Δlog₂ ≥ M·log₂(9/8) − K − 1.

**Link B: one L-step weight shift, landing in a halving run.**
- Low part ℓ ≡ −5·9⁻¹ (mod 2^(K″+3)). Then ℓ ≡ 3 (mod 8), so its next step is an L, and v₂(9ℓ + 5) = K″ + 3 exactly, with an odd cofactor c < 64.
- X = ℓ + 2^(K″+9)·H′, where H′ is a non-overlapping stack of blocks:
  - inert 3(4ʳ − 1), (2r → 2r);
  - doubling (4ᵏ − 1)/3, (k → 2k);
  - parity 31, (5 → 5);
  - collapse (2^(6j+3) + 1)/9, (3j+1 → 2).
- The stack is chosen so that S₂(X) = S₂(A) and S₂(c) + S₂(9H′) = S₂(y₀).
- Start the chain at **G = 2X**, with triple (S₂(A), 0, 0). Returns: one halving to X, one L to 2^(K″)·X″, then K″ halvings. X″ has weight S₂(y₀), so the landing triple is **(S₂(y₀), 0, 0)**.
- Δlog₂ ≥ log₂(9/8) − K″ − 1.

**The cycle.** z₀ → [A] → triple (S₂(A), 0, 0) = triple(G) → [B] → triple (S₂(y₀), 0, 0) = triple(z₀).

Every window strictly drops Φ, so the sum over all windows is < 0. The F-terms telescope to exactly 0 for **any** F, because the endpoints carry equal triples. So the sum is just Σ Δlog₂ ≥ (log₂(9/8)/3)·N − K − K″ − 2, which is **positive** once K + K″ < 0.0566·N − 2. That's a contradiction.

**Why the forced-weight trick is needed.** Doubling can at most double the weight, so link B needs S₂(A) ≳ S₂(y₀)/2. The exit weight S₂(9^M·u − 5) is a digit statistic of a power of 9 and can't be bounded by hand. Here it never needs to be: making A end in Lb = N + K + 2K″ + 40 ones gives 2a − b ≥ 20 deterministically. The collapse block handles the other side, when the exit is heavier than the entry.

**Size bookkeeping.** Every chain point has at most about 4.2N bits, since the gadget's bit length is at most twice its weight. So any W(y) ≤ c₀·log₂y with c₀ = 0.0566/(2·4.2) − slack, call it **1/160**, keeps K, K″ < 0.0283N. The theorem covers all of these windows, and therefore every W = o(log y). No monotonicity of W is needed: only the sup of W over the range.

### Walked exactly (raw/E1_cycle.txt)

Every vertex triple below was computed from the integers, not from formulas.

| Window W(y) | N = 300 | N = 600 | N = 1200 | N = 3000 |
|---|---|---|---|---|
| 1 | **+15.16** | **+32.16** | **+66.14** | **+168.10** |
| 2 + (bitlen mod 7) (adversarial, non-monotone) | **+14.16** | **+25.16** | **+57.14** | **+168.10** |
| ⌈log₂log₂y⌉ | −1.84 (window too long for N) | **+15.16** | **+50.14** | **+157.10** |
| 1 + ⌊0.004·log₂y⌋ (linear, below c₀) | **+13.16** | **+26.16** | **+53.14** | **+140.10** |
| ⌈√log₂y⌉ | −29.8 | −41.8 | −11.9 | **+24.10** |

**Bold** is total Δlog₂ around the cycle with F cancelled: a contradiction. For example, at N = 1200 with W = 1 + ⌊0.004·log₂y⌋:
- **Link A:** triple (1926, 0, 0) → 37 windows, 407 returns → (2017, 0, 0), Δ = +60.97.
- **Link B:** (2017, 0, 0) → 1 window, 9 returns → (1926, 0, 0), Δ = −7.83.
- **Blocks:** inert (1912 → 1912), doubling (2 → 4), parity (5 → 5), collapse (76 → 2).

The negative entries are honest. At those N the window is still too long relative to 0.0566·N, and the theorem only bites for N past (K + K″)/0.0566. For √log₂y that's at N ≈ 3000.

### Theorem (PROVED)

> **Arbitrary-F Sublinear-Window No-Go.** Let F : ℕ³ → ℝ be any function and W : ℕ → ℕ any window with W(y) ≤ log₂y/160 for all large y (in particular any W = o(log y)). Then Φ(y) = log₂y + F(S₂(y), v₂(y+5), v₂(y+9)) does **not** satisfy Φ(R^(W(y))y) < Φ(y) for all large y on B₃,₂.

**Yes-and: it's even wider than the triple.** The proof only ever evaluates F at **even** integers, where both tanks read 0. So the same cycle kills F(S₂(y), v₂(y + c₁), …, v₂(y + c_r)) for any odd constants c_i, any number of tanks, any ghost set. Build 281's ghost no-go and Builds 285 and 288's tank no-gos are all special cases.

What survives has to read something that differs between the two landing points other than S₂ and odd tanks: the bitlength, the depth in the halving run, or y mod 2ʲ for growing j. That's size, which is the Θ(log y) door.

---

## E2. The log-length window regime

### E2.1 Phase diagram (COMPUTER-ASSISTED, exhaustive on [2¹⁰, 2²²))

The vectorised map was checked exactly against integers on 2,000 seeds × 34 returns. The "fails" column is an exact integer comparison z ≥ y.

| c | pure log₂: seeds that fail | worst rise (seed) | log₂ + ψ(y mod 8): LP margin ε* |
|---|---|---|---|
| 0.25 | 12,384 | +1.020 (1,064,951) | −1.020 |
| 0.33 | 7,717 | +1.359 | −1.359 |
| 0.40 | 1,936 | +1.529 | −1.529 |
| 0.50 | 518 | +1.699 (794,135) | −1.284 |
| 0.60 | 113 | +1.454 | −0.784 |
| 0.75 | 18 | +0.700 (16,151) | −0.700 |
| 0.85 | 3 | +0.870 (16,151) | −0.162 |
| **1.00** | **1** (16,151) | +0.625 | **+0.570** |
| 1.25 | **0** | −0.619 | +1.611 |
| 1.50 | 0 | −2.525 | +3.356 |

- **First-passage version.** The first return below itself, divided by log₂y, peaks at 1.0006 (y = 2039) with mean 0.066. Every seed drops within 34 returns.
- **Reading.** A fixed ψ on 8 residues rescues pure log₂ from c = 1.0 on this range, which is Build 270's survivor reproduced. Below that, the last bad seeds are the slow ones like 16151.
- **The asymptotic question is OPEN.** Does the threshold stay near 1 or drift? A finite range can't say.

### E2.2 Adversarial families (exact integers, raw/E2_families.txt)

Here is the Δlog₂ over W = ⌈c·log₂y⌉.

| Family | c = 0.34 | c = 0.5 | c = 1.0 |
|---|---|---|---|
| 2ᴺ − 5 (−5 drain) | +4.6, +15.2, +30.7, +54.3 | −6.1, −9.0, −22.1, −46.1 | ≤ −30 |
| 2ᴺ − 9 (−9 drain) | +4.6, +14.0, +30.7, +50.8 | −7.9 … −46.1 | ≤ −37 |
| drain landing on 2²⁰ \| y_M | −0.4, +7.0, +23.0, +42.6 | −16.6 … −59.6 | ≤ −49 |
| 2ᴺ − 1 | −33 … −339 | — | — |
| doubling gadget, k = N/2 | +2.6, +14.2, +30.3, +52.3 | −4.6 … −48.7 | ≤ −34 |

The four numbers in each cell are N = 99, 300, 600 and 999.

My first guess that the families "rise exactly for c < 1/3" is too sharp. At c = 0.34 the drains still rise, because the few returns after the drain's exit can't pay back 0.0566·N. By c = 0.5 every listed family drops, with a margin growing linearly in N. The only finite-range failures past c = 0.5 are sporadic slow seeds, not families.

### E2.3 The equivalence (PROVED as a reformulation; content OPEN)

Write y's first W returns as a word w. Each return spends bits of y: H spends 1, S spends 2, L and L′ spend 3. R^W(y) = (product of slopes)·y + bounded correction.

- **Free prefix.** Any word whose bit cost is at most log₂y is realised by some y of that size (the low bits are free, the light-cone fact). The largest prefix gain is the pure L-run, (9/8)^(log₂y/3) = 2^(0.0566·log₂y). So **for c < 1/3 pure log₂ fails (PROVED, witness 2ᴺ − 5)**.
- **Forced suffix.** After the prefix spends log₂y bits, the remaining W − (prefix length) returns are determined by y itself. Nobody gets to choose them. They are the orbit.
- **Equivalence.** Pure log₂ certifies at ⌈c·log₂y⌉ for all large y **if and only if**, for every y, (prefix gain) + (log₂ change along y's forced suffix) < 0. That's a uniform post-seam contraction: the forced, aperiodic continuation of every integer has to beat whatever its free prefix gained.
- Adding ψ(y mod 8) or any bounded F changes the right-hand side by O(1) and doesn't change the shape.

So the last regime standing is the empty cell with a ruler on it. Proving the post-seam bound is a pointwise forward statement about aperiodic orbits.

---

## Lethal-control gauntlet

| Control | Result |
|---|---|
| **B₃** | Every 4 ≤ y < 10⁶ drops on its first return, so log₂y with W = 1 certifies. The no-go is **silent**: B₃'s branches have slopes ¾ and ½, so link A has no drain to gain from. Passes. |
| **Halving wire** | No expanding branch, so silent. Passes. |
| **3x+1, ghosts −1, −5, −17** | The ghosts *are* the drains. 2ᴺ − 1 → 3ᴺ − 1 in N odd steps, gain 0.585·N (asserted N = 30, 300). The same cycle (an odd-tank landing in a halving run, plus a ×3 weight shifter) carries over, so no F(S₂, v₂(y+1), v₂(y+5), v₂(y+17)) works at o(log y). This is consistent with Builds 281–288. I didn't walk the ×3 cycle explicitly: CONDITIONAL on writing the ×3 gadget set, which is the same lemma family. |
| **5x+1** | Orbits diverge (measured), so no potential is expected. The drain on its −1 ghost gains log₂(5/2) per step, and the theorem says no, correctly. |
| **−5, −9 (B₃,₂ ghosts)** | They are the fixed points of L and L′. The cycle's drain is exactly a visit to −5's 2-adic neighbourhood. |
| **76/5, 251/13** | Rational ghosts of 3x+1, not drains of B₃,₂. n/a. |
| **Base 4 / base 5** | No #406 content. n/a. |

---

## Verdict and Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Sublinear F dies on the drain alone | PROVED | A (meta no-go) | — | No |
| **Arbitrary-F no-go at W ≤ log₂y/160 (all o(log y))**, including any number of odd tanks | **PROVED** (+ walked exactly at N ≤ 3000) | A (meta no-go on a whole potential class) | — | No: it closes the sublinear door completely |
| 115 can't fix parity; 31 (5→5) can; 8,128 odd inert blocks < 2¹⁷ | PROVED / COMPUTER-ASSISTED | tooling | — | No |
| Collapse block (3j+1 → 2) | PROVED | tooling | — | No |
| Linear-window phase diagram on [2¹⁰, 2²²); ψ survives from c = 1.0 | COMPUTER-ASSISTED | D | — | No |
| Families rise at c = 0.34 and drop by c = 0.5 (N ≤ 999) | COMPUTER-ASSISTED | D | — | No |
| Pure log₂ fails for c < 1/3 | PROVED | A | — | No |
| Linear-window certification ⟺ uniform post-seam contraction | PROVED (reformulation) | — | aperiodic | **It is the empty cell** |
| ×3 version for 3x+1 | CONDITIONAL (gadget set not walked) | A | — | No |

### Standing benchmarks

| Benchmark | After Build 291 | After Build 292 |
|---|---|---|
| Collatz loop floor | 10,781,274 ups | unchanged |
| #406 weight floor / co-weight / A_Q | ≥ 12 / ≤ D − 5 / A_Q ≥ 13 | unchanged |
| Real relay tube | empty on [6, 4096] | unchanged |
| **B₃,₂ potentials below log y** | dead for linear, homogeneous, cross-base, cell-block | **dead for every F of (S₂, any odd tanks), at every window ≤ log₂y/160** |
| **Log-length window threshold** | Build 270: survives at about one step per bit | **pure log₂ needs c ∈ (1.0, 1.25]; log₂ + ψ(mod 8) needs c ∈ (0.85, 1.0] on [2¹⁰, 2²²)** |
| Wall break | No | **No** |

## Corrections recorded

- **The 115 parity fix doesn't work.** The fixer is any block with odd S₂(9B), for example 31.
- **Inert 3(4ʳ − 1) needs r ≥ 3**, as the brief's own condition 27 < 4ʳ says. At r = 1 and 2 it isn't inert.
- **The brief's cycle needs two repairs to close.**
  - The landing problem: chain windows can't hit a chosen integer, so land in halving runs.
  - The weight gap: doubling needs an exit weight of at least half the entry, so force it with Lb free bits.
- **"Rises exactly below c = 1/3" is too sharp.** The drain families still rise at c = 0.34.
