# Build 346: the piece-length renewal law, the 454000 holdout, and the next octave of the 9/8 tube

Folder: `tuberenewal346/`.
- `scripts/windowtube346.c` is Build 330's exact window engine with one change: the STEPS log writes "t n W" every step, so the count law can be checked step by step. `scripts/windowtube330_copy.c` is the unchanged engine, kept for the controls.
- `scripts/sweep346.sh` is 330's sweeper with the binary as a parameter; `scripts/watch346.sh` polls a checkpoint and histograms it every time it moves.
- `scripts/renewal346.py` is power iteration on the exact renewal kernel (any λ, any g, any grid). `scripts/p0_346.py` does the champion digit check, the fixed-point orbit and the exact phase integrals with Fractions.
- `scripts/hist346.py` reads a checkpoint and histograms the post-cut lengths against the law; `scripts/steps346.py` checks the count law along a STEPS file; `scripts/e1_346.py` builds the tail tables across three octaves.

Raw output (`raw/`): `P0.txt`, `P0_2_nu_{B32,B5,C2,halftube}.txt`; `E1_454000_progress.txt`, `E1_hull_454_t700033.txt`, `E1_hull_454_final.txt`; `E1_octave_524288_1048576.txt`, `E1_tails.txt`; `E2_hist_B32_454000.txt`, `E2_hist_B5_108252.txt`, `E2_B5_steps.txt.gz`, `E2_B5_steps_identity.txt`, `E2_B5_progress.txt`, `E2_W_over_N.txt`; `CTRL.txt`, `CTRL_C2_steps_{4,5,8}.txt`.

**Synced from disk:** `windowtube330/` (engine, sweep, the 122224 log), `holdout317/` (its sharded engine, used as the block-size reference), `lockstep307/` and `seamslice314/` (earlier octaves and the old 1/t constant), `mahlerz321/` (the subcritical half tube), `harness294/`.

**Words.** A "tube" is the map x ↦ λx with λ = p/q, keeping only points whose orbit never lands in a gap (k + a/p, k + (a+1)/p) of width g = 1/p. B₃,₂ is (p, q) = (9, 8), B₅ is (5, 4), C2 is (3, 2). A "piece" is one surviving interval; N is the piece count, W the total width. A "cell" is a starting interval [n, n+1]. "Fresh edge" is an edge made by the cut one step ago.

---

## The short version

1. **The renewal law closes exactly, and the mean piece sits right on the split line (PROVED).** Uniform phase turns "stretch by λ, cut out the gap" into a linear operator on piece lengths. Pairing its stationary law ν with ℓ and with 1 gives two exact identities:
   - the count grows as fast as the width, **ρ = λ(1 − g)**;
   - the mean length is **μ\* = (1 − g)(1 − 1/λ)**, which for a critical tube is **q/p²**. That is also exactly the length above which a piece can split. 8/81 on B₃,₂, 4/25 on B₅, 2/9 on C2.
   The grid solver agrees to 6 digits, and the subcritical half tube gives ρ = 3/4 and μ = 1/6 on the nose.

2. **Real tubes sit a fixed amount above the law, and the reason is a dead zone of width g/2 (PROVED mechanism, MEASURED size).** A fresh edge lands on the 1/q lattice, which never comes closer than g/2 to a gap edge, so a fresh edge can't leave a sliver. Measured W/N: **B₃,₂ 0.10135 (+2.6%), B₅ 0.17607 (+10%), C2 exactly 1/3 (+50%)**. On B₅ the count runs 2.009% per step below the law, flat over 400,000 steps. The histograms show the missing mass is exactly the short-sliver bin; everything above 0.11 fits the law.

3. **[454000, 454001] is alive at t ≥ 1,270,000 and was stopped by the clock, not by death (COMPUTER-ASSISTED).** 4.6× the octave's old finished record. Peak 83,244 pieces, 47,640 at the stop, W/N = 0.1012 throughout. Its hull froze at 10⁻²²²¹ from 700k to 1.2M, so its last survivor's ξ is already known to 2,226 digits. The "30–40 minutes" estimate missed that each step touches every piece; this needs hours, and 10⁷ needs most of a day.

4. **The octave (2¹⁹, 2²⁰] is empty except six holdouts alive past 500,000 (COMPUTER-ASSISTED).** All 58,254 fresh-birth cells were run. The finished record is **414,951 at [868684, 868685]**.

5. **The critical tail holds across three octaves (MEASURED).** x·P(T > x) plateaus at about 31–36 from x = 300 to 30,000 in every octave, the median is 40 every time, and the exponent is 1.05, 0.98, 0.95. One fresh cell survives t steps with probability about 34/t.

6. **Three corrections to the brief.** The champion's 12,007 digits certify about 234,000 orbit steps, not 23,400. The law's support is (0, 1 − g], not (0, 8]. The C2 lock is 4 and 1 pieces with W/N = 1/3, not 8 and 2 with 2/3.

7. **One engine finding.** With block size B = 7 the window engine carries one extra piece for 28 steps (t = 21,290…21,317) on 454000; B = 37, 128 and 223 agree with each other and with Build 317's engine. Every run in this build used B = 128.

---

## P0. Premises

### P0.1 The 2,364,280 champion (`raw/P0.txt`)

- **Digits.** The last survivor of [122224, 122225] (both endpoints mapped back to ξ, 12,007 characters) agrees with the frozen-hull ξ\*\*\* of t = 1,000,065 on **all 9,854 of its 9,854 characters**.
- **Orbit check, direct.** I ran x_t = ξ·(9/8)^t/8 on the 12,000-digit truncation as a fixed-point integer with 39,855 fraction bits. Each step is Y ← ⌊9Y/8⌋, the truncation error stays below 2⁻⁶⁴ throughout, and the precision certifies t = 0…**234,144**. One small correction to the brief: 12,007 digits buy about 234,000 steps, not 23,400, because each step only costs log₁₀(9/8) = 0.0512 digits.
  - The orbit **never enters the gap ninth** (4/9, 5/9) in those 234,145 steps. Its closest approach to a gap edge is 1.0·10⁻⁶.
  - The eight allowed ninths hold 0.1257, 0.1256, 0.1249, 0.1250, —, 0.1245, 0.1222, 0.1263, 0.1258 of the time: **flat 1/8**. Over 11 segments of 20,000 steps, no allowed ninth strays more than 0.0071 from 1/8.

  So the champion is a typical-looking orbit that simply never lands in the forbidden ninth, which matches Build 317's ninth-bin finding.

### P0.2 The piece-length renewal operator (PROVED; `raw/P0.txt`, `raw/P0_2_nu_*.txt`, `scripts/renewal346.py`)

**Setup.** Take a tube x ↦ λx, with gaps (k + a/p, k + (a+1)/p) of width g = 1/p. A piece just after a cut has length ℓ and lies inside one allowed stretch, so 0 < ℓ ≤ 1 − g. One step stretches it to L = λℓ, places it at a uniform phase u ∈ [0, 1) against the gaps, and cuts. In every critical tube here λ(1 − g) = 1, so L ≤ 1.

**The daughters, by cases on u (PROVED).** Put a gap at (0, g). For L ≤ 1, the segment [u, u + L] leaves at most two daughters, each piecewise linear in u with slope 0 or ±1. Pushing the uniform phase forward gives:
- density 1 on (0, min(L, 1−g)): the piece runs off the right end of an allowed stretch;
- density 1 on (max(L−g, 0), min(L, 1−g)): it starts inside a gap and comes out the other side;
- density 1 on (0, L − g), when L > g: the right half of a split;
- an atom at L of mass (1 − L − g)₊: no cut at all;
- an atom at 1 − g of mass (L + g − 1)₊: a whole allowed stretch.

Adding these up gives two exact identities, valid for every L ≤ 1:

  **E[total daughter width] = L(1 − g)** and **E[number of daughters] = 1 + L − g.**

I checked both with exact rational integrals over u on 6,000 random rational lengths for (9, 8), (5, 4) and (3, 2): 0 failures.

**Your three claims, with one correction:**
1. **Exact criticality at every length.** E[Σ daughter widths | ℓ] = λℓ(1 − g) = (p/q)(1 − 1/p)ℓ = ℓ, since p − q = 1. So h(ℓ) = ℓ is an exact eigenfunction with eigenvalue 1. ✓
2. **The split threshold.** A piece can split only if its stretched length exceeds the gap: L > g ⟺ ℓ > g/λ = **q/p²**. That is 8/81 = 0.098765 on B₃,₂, 4/25 = 0.16 on B₅ and 2/9 on C2. ✓
3. **The support.** It is (0, 1 − g] = (0, 8/9] on B₃,₂, not (0, 8]. A piece can never be longer than one allowed stretch. There is also a tiny atom at exactly 1 − g, for whole allowed stretches (mass 1·10⁻⁶ on B₃,₂, 6.7·10⁻⁴ on B₅, 0.023 on C2).

**The yes-and: the stationary mean is the split threshold, exactly (PROVED).** Let ν be the stationary length law, a left eigenmeasure νK = ρν. Pair it with h(ℓ) = ℓ and with the constant 1:
- ρ⟨ν, ℓ⟩ = ⟨ν, Kℓ⟩ = λ(1 − g)⟨ν, ℓ⟩, so **ρ = λ(1 − g)**. The count grows exactly as fast as the width.
- ρ⟨ν, 1⟩ = ⟨ν, K1⟩ = (1 − g)⟨ν, 1⟩ + λ⟨ν, ℓ⟩, so **μ\* = ⟨ν, ℓ⟩/⟨ν, 1⟩ = (ρ − 1 + g)/λ = (1 − g)(1 − 1/λ)**.

For a critical tube this is **μ\* = q/p²**: **8/81 = 0.0987654 on B₃,₂, 4/25 = 0.16 on B₅, 2/9 on C2.** The mean piece sits exactly on the split threshold. The brief guessed 0.1014, "just above 8/81"; under uniform phase it is 8/81 on the nose, and the 0.101 that Build 330 measured is a real departure from uniform phase (E2 below).

The grid solver confirms all of this independently: power iteration on the exact kernel, with 1000/2000/4000 bins and extrapolation.
- B₃,₂: ρ = 0.999996, μ\* = 0.0987617 (8/81 = 0.0987654).
- B₅: μ\* = 0.1599997.
- C2: μ\* = 0.2222222.
- Subcritical 3/2 half tube (g = ½, λ = 3/2): **ρ = 0.7500000 and μ = 0.1666667 = (1 − g)(1 − 1/λ) = 1/6**. The count decays at exactly (3/4)ᵗ, the same rate as the width, which is 321's law.

The stationary density on B₃,₂ falls off roughly geometrically: 38% of the pieces are shorter than 0.049, 24% are in [0.049, 0.099), and 38% are above the threshold, 0.2% above 0.5.

---

## E2. Real tubes against the law (`raw/E2_hist_*.txt`, `raw/E2_B5_steps_identity.txt`, `raw/E2_W_over_N.txt`)

**The headline.** Every real tube sits a fixed amount above the uniform-phase law, and the amount grows as the 2-power q shrinks.

| tube | law μ\* = q/p² | measured W/N | ratio | extra deaths per piece per step, λ·W/N − g | run |
|---|---|---|---|---|---|
| B₃,₂ (9, 8) | 0.098765 | **0.10135** | 1.026 | 0.0029 | [122224, 122225] all 2.36M steps (330's log) and [454000, 454001] to 900k, both 0.10135 |
| B₅ (5, 4) | 0.16 | **0.17607** | 1.100 | 0.0201 | [108252, 108253], t = 1k…400k, every step |
| C2 (3, 2) | 0.2222 | **1/3 exactly** | 1.5 | 1/6 | [4, 8], [5, 6], [8, 16], t ≤ 5000 |

**The B₅ count law, step by step (MEASURED, every step to 400,000).** Under uniform phase, E[N(t+1)] = (1 − g)·N(t) + λ·W(t). Along the real orbit the actual count is lower by a constant **2.009% of N per step**. It reads 2.006%, 2.010%, 2.010% and 2.007% in four disjoint windows. W/N is 0.17608, 0.17608, 0.17607, 0.17606 in those same windows, while N itself swings from 17,753 down to 1,225. **It's a fixed bias, not a transient.** On B₃,₂ the same number is 0.29% per step, and W/N doesn't drift between 10k–200k (0.10147), 200k–500k (0.10136) and 500k–900k (0.10131).

**Where the bias comes from: fresh edges can't make slivers (PROVED mechanism, MEASURED size).** A cut creates its new edge at x = (pk + c)/q with c ∈ {a, a+1}, so a fresh edge has fractional part j/q. The distance from j/q to a gap edge c/p is |jp − cq|/(pq), and its minimum over j is a/(pq). With a = q/2 that is **exactly g/2**: 1/18 on B₃,₂, 1/10 on B₅, 1/6 on C2. So **one step after it is born, an edge is never closer than g/2 to a gap edge**, and a cut there can't leave a sliver shorter than g/2. Only older edges, whose phases have spread over finer lattices (age 2 can come within 1/144 on B₃,₂), make the short pieces the uniform law expects. The histograms show exactly this:

B₃,₂, [454000, 454001] at t = 200,065 (9,378 pieces) against ν:

| post-cut length | tube | law |
|---|---|---|
| [0, 0.056) | **0.365** | **0.416** |
| [0.056, 0.111) | 0.295 | 0.249 |
| [0.111, 0.167) | 0.150 | 0.147 |
| [0.167, 0.222) | 0.090 | 0.085 |
| [0.222, 0.278) | 0.048 | 0.048 |
| [0.278, 0.333) | 0.024 | 0.027 |
| [0.333, 0.500) | 0.026 | 0.026 |
| ≥ 0.5 | 0.004 | 0.004 |

From 0.11 up, the law fits to within the noise. All of the excess mass comes from the first bin, the sliver zone below g/2 = 1/18, getting pushed just above it. On B₅ (t = 200,065, 6,417 pieces) the zone is twice as wide and the effect is bigger: 0.146 of the pieces sit below 0.05 against the law's 0.246. The B₅ histogram is also visibly lumpy, with bumps at [0.10, 0.15), [0.35, 0.40) and [0.45, 0.50). That is lattice structure the uniform law can't see. C2 is the extreme case: its edges never leave the half-lattice, and every piece is exactly 1/3 long.

So the brief's picture is right, and the numbers say how right. On (9, 8) and (5, 4) the pieces really do live in the critical branching regime with the predicted shape. The 2-adic lattice of fresh edges leaves a dent of size about g/2 at the short end, and that dent is the whole 2.6% (B₃,₂) and 10% (B₅). On (3, 2) the lattice is the whole story.

**The C2 lock (COMPUTER-ASSISTED, exact).** On (3, 2, a = 1):
- [4, 8] has **4 pieces** from t = 1 on (3 at t = 0);
- [5, 6] has **1** piece;
- [8, 16] has **8** pieces (5 at t = 0, 7 at t = 1);
- W/N = 1/3 exactly at every step to t = 5000.

The brief predicted 8 and 2 pieces with W/N = 2/3. The structure is right but the numbers are half that: each locked piece is a third of a unit, not two thirds. The mechanism is plain: a piece [m + 1, m + 4/3] with an integer left end stretches to [3m/2 + 3/2, 3m/2 + 2], and the gap (1/3, 2/3) only ever clips its end and never sits inside it. A segment of length ½ > g = 1/3 could split under uniform phase with probability 1/6, but the locked phase never lets it. The count law therefore over-predicts by exactly 1/6 per piece per step, and N stays constant forever.

---

## E1. The holdout and the next octave

### E1.1 [454000, 454001] (`raw/E1_454000_progress.txt`, `raw/E1_hull_454_*.txt`)

Nothing about this cell was saved on disk (330's single-thread run was never logged), so it restarted from t = 0. It ran on **2 threads** (the project's 3-thread cap, with one core kept for the octave sweep), checkpointing every 100,000 steps, with a hard wall stop at 06:30.

**Status: ALIVE at t ≥ 1,270,000 (COMPUTER-ASSISTED, exact engine). It did not die within this build.** That already makes it the second-longest-lived B₃,₂ cell on record, about 4.6× the old octave record of 274,227, and still behind [122224, 122225]'s 2,364,280.

| t | N(t) | W(t) | W/N | wall |
|---|---|---|---|---|
| 100,000 | 6,769 | 693.2 | 0.1024 | 18 s |
| 200,000 | 9,526 | 960.6 | 0.1008 | 69 s |
| 300,000 | 25,585 | 2,606.9 | 0.1019 | 189 s |
| 500,000 | 62,827 | 6,393.8 | 0.1018 | 858 s |
| 600,000 | 66,507 | 6,751.4 | 0.1015 | 1,493 s |
| 800,000 | 34,718 | 3,513.7 | 0.1012 | 2,766 s |
| 1,000,000 | 59,988 | 6,098.6 | 0.1017 | 4,064 s |
| 1,200,000 | 64,982 | 6,591.2 | 0.1014 | 5,704 s |
| 1,270,000 | 47,640 | 4,819.1 | 0.1012 | 6,397 s |

Peak 83,244 pieces. The count swings by a factor of two in both directions, like 122224's did. W/N doesn't move.

**Why it didn't finish in "30–40 minutes".** The brief's estimate divided 10⁷ steps by 32.8 M piece-steps/s, which forgets that every step touches every piece. With 50,000–65,000 pieces the engine does about 140 steps per second on 2 threads. Matching 122224's lifetime would take another 2.5 hours or so; 10⁷ steps would take most of a day.

**The frozen hull, again (PROVED by monotonicity + exact computation).** Mapped back to ξ, the leftmost and rightmost survivors at t = 700,033 and at t = 1,200,001 are **the same two numbers**. The hull is 10⁻²²²¹ wide, and the common digits are

  ξ\*\*\*\* = **454000.99824242057124601634613665511746015175229924915859807316112218439220448678588675338527353911969972740056…**

(2,226 digits, `raw/E1_hull_454_final.txt`). Whenever this cell dies, its last survivor carries these digits.

**Coalescence (HEURISTIC reading).** A piece's ξ-width shrinks like (8/9)ᵗ. So a hull 10⁻²²²¹ wide means every survivor from 700k to 1.2M descends from one ancestor alive around **t ≈ 2221/log₁₀(9/8) ≈ 43,400**. For [122224, 122225] the same reading gives ancestors at about 21,600 (hull at 100k), 48,000 (150k–250k) and 192,500 (460k–1M), the last being the brief's number. The ancestor time jumps in steps, each time an outer family dies. That is what a critical branching tree conditioned to survive does: the founding line keeps being replaced by a younger one. But the ratio t_coal/t ranges from 0.04 to 0.4 here, so "t_coal = c·T" with a fixed c isn't supported by two cells.

**Resume command.** The 1,200,001 checkpoint is 1.5 GB, so it stays on the container rather than going into `raw/`. With the engine copy in `scripts/`:
`RESUME=ck454.txt CKPT=ck454.txt CKEVERY=100000 windowtube 9 3 4 454000 454001 TMAX 128 10000`.

### E1.2 The octave (2¹⁹, 2²⁰] (`raw/E1_octave_524288_1048576.txt`, `raw/E1_tails.txt`)

**All 58,254 fresh-birth cells [9k + 4, 9k + 5], k = 58,254 … 116,507, were run (COMPUTER-ASSISTED).**
- Pass 1: cap 500,000 for the first 7,155 cells. Then the cap dropped to 100,000, because a single long cell blocks a one-thread sweep (the first one, [588685, 588686], ran 11 minutes before I switched).
- Pass 2: every cell alive at 100,000 (23 of them), rerun to 500,000.

Result:
- **58,248 cells are extinct.** The median lifetime is 40 and the mean 369 (with the alive cells counted at their caps).
- **6 cells are still alive at t = 500,000:** [588685, 588686], [638527, 638528], [736825, 736826], [916681, 916682], [975127, 975128] and [1003432, 1003433]. [588685, 588686] had 42,145 pieces at 500k and [975127, 975128] had 11,441, so both look like real long-lived cells. Their status is OPEN, with floor 500,000 each.
- **The finished-cell record ladder** (ξ order, past 50k): 50,469 at [526405, 526406] → 96,348 at [529168, 529169] → 167,217 at [606280, 606281] → 169,603 at [682699, 682700] → 194,781 at [687343, 687344] → 344,011 at [702535, 702536] → **414,951 at [868684, 868685]**, the octave's longest finished cell (peak 7,901 pieces).
- The cell [1048576, 1048577], which starts exactly at 2²⁰, belongs to the next octave and was not run.

So the B₃,₂ tube on (2¹⁹, 2²⁰] is **empty except for six holdouts alive past 500,000**, and on (2¹⁸, 2¹⁹] it is empty except [454000, 454001], alive past 1,270,000 (COMPUTER-ASSISTED, together with the fresh-birth theorem of 307/317 that only cells [9k + 4, 9k + 5] can set records).

**The tail law across three octaves (MEASURED).**

| octave | cells | median T | P(T > 100) | P(T > 1000) | P(T > 10⁴) | P(T > 10⁵) | x·P(T > x) at 10³ / 10⁴ / 3·10⁴ | α over [10², 10⁵] |
|---|---|---|---|---|---|---|---|---|
| (2¹⁷, 2¹⁸] (307's sweep + 122224) | 14,563 | 40 | 0.264 | 0.0337 | 0.00302 | 0.00021 | 33.7 / 30.2 / 22.7 | 1.05 |
| (2¹⁸, 2¹⁹] (330 + 454000) | 29,127 | 40 | 0.258 | 0.0348 | 0.00343 | 0.00031 | 34.8 / 34.3 / 35.0 | 0.98 |
| (2¹⁹, 2²⁰] (this build) | 58,254 | 40 | 0.262 | 0.0334 | 0.00360 | 0.00039 | 33.4 / 36.0 / 36.6 | 0.95 |

**So the critical 1/x tail holds across three octaves and four decades of x (MEASURED).** x·P(T > x) rises to a plateau of about 31–36 between x = 300 and x = 30,000 in every octave. The fitted exponents over [10², 10⁵] are 1.05, 0.99 and 0.95; the last one is pulled down by the cells held at the 100,000 cap. The median lifetime is 40 in all three octaves. This is the conditioned critical branching law: P(survive t) ≈ C/t with C ≈ 34 for a single fresh-birth cell. Build 314's 115/t was a different object (slice integers, not fresh cells), so the constants aren't comparable, but the exponent agrees.

---

## Controls (`raw/CTRL.txt`, `raw/CTRL_C2_steps_*.txt`)

| control | what it must show | result |
|---|---|---|
| ξ = 0 ghost, cell [0, 1] | refused: 0 is the fixed point of x ↦ λx, an eternal non-orbit | **GHOST REFUSED, exit 7** |
| [5, 6] on B₃,₂ | dies at t = 33 (the known short life) | **extinct at 33, peak 2**, at B = 128 and at B = 7 |
| block-size invariance on [454000, 454001], per-step counts to t = 30,000 | identical hash for every block size | B = 37, 128, 223 **identical**; **B = 7 differs** |
| cross-engine check | B = 128 equals Build 317's sharded engine | **identical per-step counts for t ≤ 21,400** |
| C2 (3, 2, a = 1) vs B₅ | C2 locks with constant N and W/N; B₅ doesn't | C2: N = 4, 1, 8 forever, W/N = 1/3 exactly; B₅ wanders 17,753 ↔ 1,225 with W/N fixed at 0.176 |
| subcritical half tube in the renewal solver | ρ = 3/4, μ = 1/6 exactly | **0.7500000 and 0.1666667** |
| exact phase integrals | count and width laws hold for every ℓ | **0 failures in 6000** (after adding the breakpoint g − L that the first version missed) |
| `blindspot_harness.py --selftest` | pass | **SELFTEST PASSED** |

**The B = 7 finding.** At t = 21,290 the B = 7 run has 2,353 pieces where every other block size and Build 317 have 2,352, and the extra piece lives until t = 21,317. So the bug is in how the engine handles a piece that crosses a block boundary when blocks are tiny. It doesn't reach the results here, because every production run used B = 128, which matches 317 exactly. But small block sizes shouldn't be trusted until someone finds the extra piece. The cheap way is to dump both piece lists at t = 21,290 and diff them.

## Audit 269 table (Build 346)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | renewal kernel for "stretch by λ, cut the gap": ρ = λ(1 − g), μ\* = (1 − g)(1 − 1/λ) = q/p² at criticality, split threshold = q/p², support (0, 1 − g] (PROVED); fresh-edge dead zone exactly g/2 = a/(pq) (PROVED) |
| **B** (heights and size) | none new |
| **C** (statistics) | W/N excess +2.6% / +10% / +50% on B₃,₂ / B₅ / C2; B₅ count bias 2.009% per step, flat over 400k steps; survival P(T > x) ≈ 34/x across three octaves, median 40 (MEASURED); coalescence time readings for 454000 and 122224 (HEURISTIC) |
| **D** (finite window) | B₃,₂ tube on (2¹⁹, 2²⁰]: 58,248 cells extinct, 6 alive ≥ 500k, finished record 414,951; [454000, 454001] alive ≥ 1,270,000, hull frozen to 2,226 digits (COMPUTER-ASSISTED); champion 122224 orbit avoids the gap ninth for 234,145 steps (COMPUTER-ASSISTED) |
| **Closure axis** | ξ = 0 refused; C2 lock is a closed lattice orbit, not a survivor of the branching process |
| **Empty cell** | **Still empty.** The renewal law explains the size of the living population, not whether any cell lives forever. The g/2 dent shifts the mean piece length but leaves W/N constant, so count and width still grow at the same exactly critical rate. Critical populations die out one cell at a time, but nothing here turns that into a proof that every cell dies. |

## Standing benchmarks after 346

| Benchmark | Before | Now |
|---|---|---|
| B₃,₂ tube, (2¹⁷, 2¹⁸] | empty except 122224 (dies at 2,364,280) | unchanged |
| B₃,₂ tube, (2¹⁸, 2¹⁹] | empty except [454000, 454001], alive at cap | **[454000, 454001] alive ≥ 1,270,000**; finished record 274,227 |
| B₃,₂ tube, (2¹⁹, 2²⁰] | not run | **empty except 6 cells alive ≥ 500,000; finished record 414,951** |
| B₃,₂ finished ladder | 274,227 | **414,951** ([868684, 868685]) |
| B₅ tube | record 527,616 | unchanged |
| Survival law | 1/t exponent, two octaves | **≈ 34/x, three octaves, exponents 1.05 / 0.98 / 0.95** |
| Mean piece length | measured 0.101 on B₃,₂, no law | **law q/p² exact; real tubes +2.6% / +10% / +50%, explained by the g/2 dead zone** |
| Wall break | No | **No** |

## What I'd weld next

- **Put the dead zone into the operator.** Split the renewal kernel by edge age: fresh edges on the 1/q lattice, older edges spread out. A two-type kernel (age 1 and age ≥ 2) should predict 0.10135 and 0.17607 without any fitting. If it does, you have the exact law of real tubes, and C2 drops out as the case where no edge ever gets old.
- **Finish 454000.** The 1.2M checkpoint is on the container (1.5 GB) and resumes with the command in E1.1. Another three hours on 3 threads either kills it or pushes it past 122224.
- **The six holdouts.** [588685, 588686] at 42,145 pieces is the one to watch. Resume them one at a time at 2M caps.
- **Count the 1/t constant from the renewal law.** C ≈ 34 should come out of the variance of the branching step under ν. The law gives you every ingredient now.
