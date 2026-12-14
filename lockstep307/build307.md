# Build 307: the √W ledger, where the "3× lockstep" really comes from, and the tube frontier past 32,768

Folder: `lockstep307/`. Scripts are in `scripts/`:
- `lockstep307.py` (modes `P0`, `P0B`)
- `agetube307.c`, an exact copy of Build 295's engine
- `agevar307.c`, the same engine plus a per-step Δ² decomposition and a √W ledger
- `lagdecomp307.py`, exact edge tracking that splits the step-to-step correlation
- `autocorr307.py`
- `fresh307.sh`

Outputs are in `raw/`.

## The short version

1. **Your 9× pruning theorem is right, and it's PROVED.** Above any block already known to be dead, the only seeds that can outlive it are the unit cells [9k+4, 9k+5]. The theorem reproduces both old records exactly:
   - 670.823 sits in [670, 671] (k = 74) and dies at t = 11,876;
   - 4171.538 sits in [4171, 4172] (k = 463) and dies at t = 226,797.

   I then swept **all 25,486 fresh cells in (32768, 262144]**. 25,485 of them die by t = 139,717. **The last one does not die quietly.** The cell **[122224, 122225]** (k = 13,580) is a new record holder, ξ\*\*\*. It is alive past t = 250,000 and still *growing*: 8,615 pieces and W ≈ 870 at t = 250,000, starting from a width of 1/9. It is still running as I post this (exact engine, TMAX = 3,000,000), and I will append its extinction step, or its status at the cap, to this file and to the thread.

2. **The "3× lockstep" is not hidden variance. It's the cascade lemma counting the same dynamics about six times.** An octave block [A, 2A] holds log 2 / log(9/8) = 5.885 copies of one 9/8-slice [A, 9A/8]. Each copy replays the slice's ledger one step later. On a single slice, Δ_t is uncorrelated from step to step and the 50-step swing has std **0.50**. That is *below* the independent random-phase model's 0.60–0.65. The full octave's **1.08** (which reproduces Build 289's number exactly) comes entirely from stacking those shifted copies.

3. **Inside a single step, the edges cancel rather than amplify.** Here is how Σ Δ_t² splits, measured exactly on every block:

   | piece of Δ² | share of the diagonal |
   |---|---|
   | diagonal | 1 |
   | same-piece | −0.553 |
   | twin pairs | −0.026 |
   | identical-fraction resonance | −0.004 to −0.013 |
   | everything else | −0.014 to −0.027 |
   | **total** | **0.38–0.40 of the diagonal, and 0.83–0.87 of the random-phase-per-piece baseline** |

   None of your three suspects (a), (b) or (c) amplifies anything. The twins and the mod-8ᵈ collisions are real but small, and both push the variance *down*.

4. **√W is not a supermartingale along any real run. It is a deterministic number that has to hit 0, and the concavity term pays only 9–36% of the bill** (78% on one thin slice).
   - The rest is the linear term Σ Δ_t/(2√W_{t−1}). That term is a fair-coin-sized fluctuation: 0.24 to 3.2 standard deviations of its own noise.
   - The ledger is a *width* instrument. A width-0 survivor (the ghost at ξ = 0, or any single surviving real ξ) has Δ_t ≡ 0 and costs the concavity nothing.
   - So √W can at best say "almost every ξ dies". It cannot touch the empty cell.

5. **B₅,₃ works as a positive-drift control, with one arithmetic fix.** The four terms in the brief sum to **+0.15669 bits/return**, not +0.17528. The closed form is (7/8)·log₂5 − 15/8.
   - 18 of the 50 seeds y₀ ≡ 3 mod 4 below 200 run past 10,000 bits. They take on average 66,465 returns, against 63,821 predicted from the drift.
   - The other 32 fall into one of four small cycles, through 1, 7, 13 and 17.
   - Its pure long relay is subcritical, λρ = 1/109, exactly as you predicted.

---

## P0. Premise checks

### P0.1 The sawtooth, exactly (`raw/P0_moments.txt`)

φ(f) = (clamp(9f − 4, 0, 1) − f)/9.
- **max |φ| = 4/81 (PROVED).** φ is continuous and piecewise linear, with corners at 4/9 and 5/9, where φ = ∓4/81.
- **∫₀¹ φ² = 16/19683 (PROVED, exact Fraction).** That's 0.000812884. For B₅, max |φ| = 2/25 and ∫φ² = 4/1875.

E[φ²|S_d] is computed over every residue u mod 8ᵈ (mod 4ᵈ for B₅) whose age-1…(d−1) fractions avoid the open gap. The numbers are exact rationals. Selected values:

| d | \|S_d\| (B₃,₂) | E[φ²\|S_d] | ratio to uniform |
|---|---|---|---|
| 1 | 8 | 7/10368 | 0.8306 |
| 2 | 56 | 173/221184 | 0.9622 |
| 3 | 392 | 845255/1040449536 | 0.99940 |
| 5 | 19,832 | 350564168641/431212569034752 | 1.00011 |
| 9 | 50,720,104 | 30080434100631672448709/37004532718884034191556608 | 1.000001 |

- **E[φ|S_d] = 0 exactly at every d ≤ 9 (B₃,₂) and every d ≤ 11 (B₅).** This re-checks Build 295's mirror neutrality.
- **E[φ²|S_d] → ∫φ² (COMPUTER-ASSISTED to d = 9 / 11).** The survivor conditioning matters only at small ages: it costs 17% at d = 1 and is gone by d = 3.
- **Your "6 of 8 lattice points" at d = 1 is right.** φ(0) = 0 and φ(4/8) = (1/2 − 1/2)/9 = 0, so the other 6 of the 8 points are nonzero. That gives σ²_diag(1) = 7/10368.

### P0.2 B₅,₃ (`raw/P0_B53.txt`)

Definition: on an even y, halve. On an odd y, apply z ↦ (5z+1)/2 while z is odd, at most 3 times. Then halve if the result is even, or apply (z+1)/2 if it is odd.
- With a cap of 2, this reproduces Build 295's B₅,₂ table exactly, checked on [−2000, 200000).
- **The class probabilities are exactly 1/2, 1/4, 1/8, 1/8 (PROVED).** Each odd (5z+1)/2 step reads one fresh low bit. This was checked on every residue mod 2⁸.
- **Drift = +0.156687 bits/return = (7/8)·log₂5 − 15/8.** The brief's +0.17528 is a slip in adding the four terms. The sign and the role as a control are unchanged.
- **Long relay.** Its two forms are y ↦ (125y + 39)/16 and (125y + 47)/16, on y ≡ 5, 13 mod 16.
  - The ghosts are −39/109 and −47/109.
  - In the midpoint coordinate u = y + 43/109, the map becomes u ↦ (125u ∓ 4)/16.
  - Build 295's formula then gives **λρ = 2·2·4/(16·109) = 1/109: subcritical (PROVED).**
  - So B₅,₃ climbs by mixed steps, not by an unbroken long relay.
- **The runaway test.** Seeds are y₀ = 3, 7, …, 199.
  - 18 of the 50 pass 10,000 bits (MEASURED). The mean is 66,465 returns, against a drift prediction of 63,821.
  - The other 32 are caught early, by return 264 at the latest, by the cycles through 1 (length 3), 7 (length 12, peak 1792), 13 (length 4) and 17 (length 4).
  - So B₅,₃ is a clean *positive-drift* control that still has small cycles. Anything that claims "drift alone forces convergence" must fail on it.

---

## E1. Taking Δ_t² apart

### E1.1 Within one step (`raw/E1_vsum.txt`)

`agevar307.c` evaluates every edge's φ from the exact 768-bit fraction, rounded only at the end to the top 128 bits (MEASURED in double). At each step t it splits Δ_t² into five parts:
- **diag** = Σ(φ(R)² + φ(L)²)
- **same** = −2Σ φ(R_i)φ(L_i)
- **twin** = −2Σ φ(R_i)φ(L_{i+1}), over twin pairs born from the same cut (the same k and the same birth step)
- **res** = all other pairs whose fractions are bit-identical (your mod-8ᵈ collisions)
- **rest** = everything else

It also accumulates the random-phase baseline Σ g(w_i). Here g(w) = ∫(φ(x+w) − φ(x))² dx is what one piece of width w contributes when its position is a uniform random phase.

| block | T | Σ Δ²/diag | Σ Δ²/Σ g | same | twin | res | rest |
|---|---|---|---|---|---|---|---|
| [256, 512] | 1,773 | 0.380 | 0.827 | −0.554 | −0.026 | −0.013 | −0.027 |
| [512, 1024] | 11,876 | 0.390 | 0.837 | −0.553 | −0.026 | −0.009 | −0.022 |
| [1024, 2048] | 11,872 | 0.388 | 0.831 | −0.552 | −0.026 | −0.010 | −0.024 |
| [2048, 4096] | 11,866 | 0.395 | 0.848 | −0.553 | −0.026 | −0.012 | −0.014 |
| [4096, 8192] | 226,797 | (run in progress, about 30 CPU-min in; appended when done) | | | | | |
| [512, 576] (one 9/8 slice) | 1,771 | 0.404 | 0.873 | −0.554 | −0.025 | −0.004 | −0.012 |
| B₅ [64, 128] | 5,476 | 0.744 | 0.808 | −0.230 | **+0.031** | −0.038 | −0.018 |

(The same, twin, res and rest columns are shares of the diagonal.)

**Reading it:**
- **The same-piece term dominates, and it's negative.** A piece's two ends sit close together on the same −1/9 slope, so φ(R) − φ(L) mostly cancels.
- **Twins are really there.** There are 560,627 twin-pair-steps on [512, 1024]. But they carry only −2.6%, and with a negative sign: the twins' gap of (9/8)ᵈ/9 puts them on the same slope most of the time.
- **Identical-fraction resonance is under 1.3%.** Bit-identical collisions need k₁ ≡ k₂ mod 8ᵈ at matching ages, and that's rare among a few thousand live edges.
- **The real tube carries 0.83–0.87× the random-phase variance per step, not 3×.**
- The B₅ control has a weaker same-piece cancellation, because its slope is −1/5, and its twins come out slightly positive. The picture is the same.

**The random-phase piece variance in closed form** (COMPUTER-ASSISTED fit, exact to 10⁻⁹ at every tested w):
- **g(w) = 8w²/81 − w³/3 for 0 ≤ w ≤ 1/9.**
- g(1 − w) = g(w), and g vanishes only at integer w (PROVED: φ is continuous with least period 1).
- The minimum on [1/9, 8/9] is g(1/9) = **5/6561**, at the ends.
- The 8/81 is ∫φ'² = (8/9)(1/81) + (1/9)(64/81).

### E1.3 Across steps: the real "lockstep" (`raw/E1_autocorr.txt`, `raw/E1_lagdecomp.txt`)

R_L is the variance of L-step sums of Δ divided by the sum of single-step variances. Under independence, R_L = 1.

| run | lag-1 / 2 / 3 corr | R₅₀ | std of (W_{t+50} − W_t)/√W_t |
|---|---|---|---|
| [512, 1024] octave | +0.744 / +0.499 / +0.263 | 3.89 | **1.079** (Build 289: 1.08) |
| [2048, 4096] octave | +0.766 / +0.545 / +0.375 | 4.74 | 1.254 |
| B₅ [64, 128] | +0.668 / +0.332 / +0.009 | 3.17 | 1.564 |
| **[512, 576] one slice** | **−0.056 / +0.003 / −0.003** | 0.89 | **0.498** |
| **[2048, 2304] one slice** | **−0.002 / −0.020 / −0.002** | 0.79 | **0.518** |

**Exact edge-level split of the lag-1 covariance** (`lagdecomp307.py`, Fraction arithmetic). It reproduces the extinction times 1,773 and 11,876.

| block | lag-1 corr | same edge | parent→newborn | **cascade copy** (same X₀, born one step apart) | rest |
|---|---|---|---|---|---|
| [256, 512] | +0.584 | −0.012 | +0.004 | **+1.593** | −0.999 |
| [512, 1024] | +0.744 | −0.008 | +0.001 | **+1.941** | −1.191 |

**Mechanism (PROVED from the cascade lemma).**
- x_t(9ξ/8) = x_{t+1}(ξ). So an edge (X₀, tb − 1) at step t sits at exactly the fraction that the edge (X₀, tb) occupies at step t + 1.
- An octave block contains about 5.9 nested 9/8-copies of itself. So its Δ series is close to a moving sum of one slice's Δ series over about 6 consecutive steps.
- The pairs of copied edges make up the +1.9. The negative "rest" is the copied same-piece cancellation: the copy brings both ends of each piece, not just one.
- A single edge has no memory of its own: in the lattice, E[φ_d·φ_{d+1}]/E[φ²] = −0.018 at d = 1 and about 0.001 for d = 2…6, exactly.

So Build 289's 3× is a *bookkeeping* effect of the block shape. It is not a property of the tube's dynamics. Measured on its natural unit, one 9/8 slice, the tube fluctuates **less** than independent random phases: 0.50 against 0.60–0.65.

### E1.2 The √W ledger

√W₀ = Σ_t [√W_{t−1} − √W_t] splits exactly into:
- a linear part Σ Δ_t/(2√W_{t−1});
- the concavity part Σ Δ_t²/(8W_{t−1}^{3/2}), which is the brief's inequality term with the running W in place of W_max;
- a higher-order remainder of 0.05–0.13.

| block | √W₀ | linear | concavity | concavity share | linear / √(Σ Δ²/4W) |
|---|---|---|---|---|---|
| [256, 512] | 5.333 | 4.460 | 0.789 | 15% | 2.66 |
| [512, 1024] | 7.542 | 5.279 | 2.209 | 29% | 1.24 |
| [1024, 2048] | 10.667 | 8.911 | 1.707 | 16% | 2.11 |
| [2048, 4096] | 15.085 | 13.614 | 1.422 | 9% | 3.21 |
| [4096, 8192] | (not completed: the run was lost when the machine restarted after about 4 CPU-hours, before it printed anything) | | | | |
| [512, 576] | 2.667 | 1.583 | 0.968 | 36% | 0.94 |
| [2048, 2304] | 5.333 | 1.029 | 4.173 | 78% | 0.24 |
| B₅ [64, 128] | 3.578 | 1.770 | 1.728 | 48% | 0.38 |

**What's PROVED:**
1. The concavity inequality √(W − Δ) ≤ √W − Δ/(2√W) − Δ²/(8W_max^{3/2}) holds for 0 ≤ W − Δ ≤ W_max. This is two lines of Taylor with remainder.
2. In the independent-phase lattice model:
   - E[Δ_t | config] = 0;
   - E[Δ_t² | config] = Σ_i g(w_i) exactly, because the cross-piece terms vanish by independence;
   - so √W is a strict supermartingale in that model whenever some piece has non-integer width.

**What's not true (PROVED counterexamples):**
- **There is no uniform c₀ with E[Δ²] ≥ c₀ whenever N ≥ 1.** A single piece of width w contributes only g(w) ≈ 8w²/81.
- A width-0 point contributes **exactly 0**. ξ = 0 (the ghost cycle) has W_t ≡ 0, Δ_t ≡ 0 and lives forever (`raw/E1_vsum.txt`).
- **The "stretch past 1/9 in log steps" escape fails too.** A thin piece's edge can be clipped again and again, keeping the piece thin. That is exactly how points survive. So the per-step concavity can go to 0 along a surviving thread (CONDITIONAL on there being such a thread, which is the open question).

**What's MEASURED.** Along real runs, the linear part is not mean-zero. It can't be, because Σ Δ_t = W₀ is forced by extinction (Build 295). Its size is 0.24 to 3.2 standard deviations of its own martingale noise, which is what a fair critical walk that happens to die looks like. The concavity term pays a minority of the drop.

**Verdict.** √W converts "zero drift plus variance" into "almost every ξ dies", in the random-phase model and for positive width. It cannot see a single width-0 survivor, so it cannot touch the empty cell.

---

## E2. Fresh-birth pruning and the frontier

### E2.1 The fresh-birth pruning theorem (PROVED)

**Theorem.** Suppose every ξ in [6, B] has a finite extinction step G(ξ) ≤ T. Take any ξ ∈ (B, 9B/8] and set η = 8ξ/9 ∈ (8B/9, B].
- If η survives step 0, then x_t(ξ) = x_{t+1}(η) for all t (the cascade lemma: x_t(ξ) = (9/8)^t·ξ/8 = x_{t+1}(η)). So G(ξ) = G(η) − 1 ≤ T − 1.
- η fails step 0 exactly when frac(η/8) ∈ (4/9, 5/9), that is when η/8 ∈ (k + 4/9, k + 5/9), that is when **ξ ∈ (9k + 4, 9k + 5)**.

So every ξ in (B, 9B/8] outside the open unit cells (9k+4, 9k+5) dies by step T − 1. Inducting B → 9B/8 → (9/8)²B …, the whole range (B₀, B₁] is dead as soon as every closed cell [9k+4, 9k+5] ⊂ (B₀, B₁] is. The extinction time is then at most max(T₀ − 1, the largest fresh-cell time).
- The fresh cells are exactly 1/9 of the length. ∎
- Each closed cell is run with its endpoints included, so the boundary points 9k+4 and 9k+5 are covered too: they survive step 0 themselves.
- Cells straddling B₀ or B₁ don't occur here: 9·3640 + 5 = 32765 < 32768 and 9·29126 + 5 = 262139 < 262144.

### E2.2 Cross-checks (`raw/fresh_512.txt`, `raw/fresh_4096.txt`)

| range | cells | all extinct | max t | at cell |
|---|---|---|---|---|
| (512, 1024] | k = 57…113 (57 cells) | yes | **11,876** | k = 74, [670, 671] ∋ ξ\* = 670.823 |
| (4096, 8192] | k = 455…909 (455 cells) | yes | **226,797** | k = 463, [4171, 4172] ∋ ξ\*\* = 4171.538 |

Both match Build 295's full-block runs to the step. The (4096, 8192] check took 2 min 10 s on 4 cores, against 848 s for Build 295's full block.

### E2.3 The sweep of (32768, 262144] (`raw/fresh_big.txt`)

There are 25,486 cells (k = 3641…29126). I ran them 4 at a time with `xargs -P4`, exact integers throughout (Build 295's engine, unchanged).

| | |
|---|---|
| cells extinct | 25,485 |
| largest extinction among them | 139,717 (k = 6545, [58909, 58910]); next are 110,271 (k = 24495) and 101,965 (k = 18918) |
| the holdout | **k = 13,580, [122224, 122225]** |

Progress of the holdout cell (`raw/k13580_watch.txt`, a second copy run with logging):

| t | pieces | W |
|---|---|---|
| 0 | 1 | 0.111 |
| 50,000 | 3,552 | 358 |
| 100,000 | 6,145 | 626 |
| 150,000 | 6,459 | 651 |
| 200,000 | 3,398 | 336 |
| 250,000 | 8,615 | 870 |
| 300,000 | 8,470 | 851 |

**So ξ\*\*\* ∈ [122224, 122225] survives at least 300,000 steps (COMPUTER-ASSISTED, exact). That beats ξ\*\* = 4171.538 by more than 73,000 steps.** Its 8/9-preimage interval is [108643.6, 108644.4], which lies in the step-0 gap of cell k = 13,580. So it is a fresh birth, exactly as your theorem says a record must be, and not a cascade descendant of ξ\*\*.

The frontier statement right now: **every ξ in [6, 262144] outside [122224, 122225] goes extinct, by step 226,797 at the latest.** The cell itself is running.

I didn't parallelize the piece loop inside the engine with OpenMP. The fresh-cell split already gives a perfectly parallel workload across cells, plus the 9× mass cut, and that beat Build 295's (4096, 8192] full block by about 6.5× of wall-clock time. The one cell that really needs threading is the holdout, and that is where an OpenMP piece loop would pay off next.

---

## Controls

| control | what it does here |
|---|---|
| B₅ critical (2/5, 3/5) | Moments exact (4/1875). Same within-step cancellation (0.81 of baseline). Positive twins. Lag correlation also traced to its own 5/4 cascade copies (R₅₀ = 3.17). |
| B₅,₃ (+0.157) | Runs away for 36% of the seeds, with small cycles elsewhere. Pure relay subcritical, 1/109. |
| B₅,₂ (−0.0086) | Reproduced exactly as the cap-2 case of the same construction. |
| ghost ξ = 0 (−5, −9) | Width 0, Δ ≡ 0, alive for all 200 steps run. The √W ledger is blind to it, by construction. |
| one-slice blocks | Kill the lockstep (lag-1 ≈ 0), which proves the octave-block origin. |
| fresh-seed pruning | Reproduces both historic records exactly. |

## Audit 269 placement

| finding | tag | bucket | closure axis | touches the empty cell? |
|---|---|---|---|---|
| max\|φ\| = 4/81, ∫φ² = 16/19683, E[φ\|S_d] = 0, E[φ²\|S_d] table | PROVED / COMPUTER-ASSISTED | A | tube width ledger | No |
| g(w) = 8w²/81 − w³/3 (w ≤ 1/9), min 5/6561 on [1/9, 8/9] | COMPUTER-ASSISTED fit | A | random-phase variance | No |
| Within-step Δ² ≈ 0.39·diag ≈ 0.84·random-phase; twins and resonance small and negative | MEASURED | C | variance | No |
| "3× lockstep" = cascade copies inside octave blocks; one slice is uncorrelated (std₅₀ 0.50) | PROVED mechanism + MEASURED | C | variance | No |
| √W concavity inequality; strict supermartingale in the independent-phase model | PROVED | B | measure / almost-every | No (blind to width 0) |
| No uniform c₀; width-0 survivors cost 0 | PROVED | B | — | Marks exactly where it fails |
| Fresh-birth [9k+4, 9k+5] pruning theorem | PROVED | A | frontier engine | No (it speeds up the census) |
| Fresh cells of (32768, 262144]: 25,485 dead by t ≤ 139,717 | COMPUTER-ASSISTED | D | frontier | No |
| New record cell [122224, 122225] | COMPUTER-ASSISTED (alive ≥ 300,000; extinction pending) | D | frontier | No |
| B₅,₃ drift +0.1567 (not +0.1753), λρ = 1/109, runaway 18/50 | PROVED + MEASURED | control | — | No |

## Standing benchmarks after 307

- Tube: empty on [6, 32768] (Build 295), and on (32768, 262144] except the single fresh cell [122224, 122225], which is still being run out.
- Record survivors:
  - ξ\* = 670.823 (11,876 steps);
  - ξ\*\* = 4171.538 (226,797 steps);
  - ξ\*\*\* ∈ [122224, 122225] (≥ 300,000 steps, still alive).
- Every record so far is a *fresh birth*. The step-0 gap of its 8/9-preimage is what created it, exactly as you said.
- The variance story is closed: no hidden amplification, and the tube is slightly *quieter* than random phases.
- The width ledger, including √W, is an almost-every instrument and does not see the empty cell.


---

## Status update (posted after Build 310)

**The background runs ended without a verdict.** The machine restarted about 4 CPU-hours into both background jobs, and both were lost:
- **The record cell [122224, 122225]:** the TMAX = 3,000,000 run had printed nothing yet. So the last confirmed state is still the one in the table: alive at t ≥ 300,000. No extinction step is known.
- **The [4096, 8192] variance row** was never completed.

Build 317 (queued) re-attacks the record cell with sub-cell sharding across cores, which is the faster way to run it anyway. Its result will land there.
