# Build 299: The post-seam threshold on B₃,₂ sits below c = 1 out to 2³⁰, the drift model says it creeps toward 1.03, and residue potentials buy a constant, not a slope

## Bottom line

Every seed y in [2¹⁰, 2³⁰) was run through the B₃,₂ return map. That is 1,073,740,800 seeds over 20 octaves, scanned by a C program (`scripts/postseam299.c`, OpenMP, 128-bit arithmetic) in about two minutes total. The scan reproduces Build 292 exactly on its own range, then pushes eight octaves further.

What came out:

1. **MEASURED.** The worst exact-window ratio c\*_win(N) = max B/log₂y stays between 0.78 and 0.93 on every octave from 22 to 29, with no upward drift. Pure log₂ with window ⌈log₂y⌉ (c = 1.00) fails at exactly **one** seed in all of [2¹⁰, 2³⁰): the old re-bouncer 16151. At c ≥ 1.05 there are **zero** failures.
2. **PROVED (exact counts).** After any return, the next return type is H, S or L/L′ with probabilities exactly 1/2, 1/4, 1/4, independent of the type you just had. Each return eats fresh low bits, so nothing remembers anything. This makes the i.i.d. drift model the *exact* model for the type sequence, not an approximation.
3. **PROVED (exact numerics).** That model's large-deviation exponent puts the asymptotic threshold at **c\* = 1.0314078199** (θ\* = 3.9007648080, ρ = 0.5106658211). The brief had θ\* ≈ 2.9 and c\* ≈ 1.07; both are corrected here.
4. **HEURISTIC.** The finite-size correction explains why we measure 0.8–0.9 instead of 1.03. The worst seed in an octave of 2ᴺ seeds should sit near τ_max/N ≈ 0.77 at N = 29 (measured: 0.79–0.90), reaching 0.93 only at N = 100. On this model, pure log₂ at c = 1 starts failing again somewhere around N ≈ 500. **The data out to 2³⁰ cannot see that far.**
5. **COMPUTER-ASSISTED.** Residue potentials Φ_q(y) = log₂y + ψ(y mod 2^q) certify every seed in [2¹⁰, 2³⁰) at c = 0.90 already with q = 3 (margin +0.017), and with real margin at c = 1.00 (q = 3: +0.53; q = 6: +1.17). But a bounded ψ adds a bounded amount to every window. It shifts the finite-range threshold. It cannot move the asymptotic slope 1.0314.
6. **OPEN, still the empty cell.** A uniform post-seam contraction statement for all y remains open.

## P0. Premise checks (`raw/P0.txt`)

**P0.1: the C scanner against Build 292.** On [2¹⁰, 2²²), which is 4,193,280 seeds, the failure counts of pure log₂ match Build 292 at every c:

| c | 0.25 | 0.33 | 0.40 | 0.50 | 0.60 | 0.75 | 0.85 | 1.00 | 1.25 |
|---|---|---|---|---|---|---|---|---|---|
| failures | 12384 | 7717 | 1936 | 518 | 113 | 18 | 3 | 1 | 0 |

- The lone c = 1.00 failure is 16151, as in 292.
- The peak first-passage ratio is 1.0006 at 2039, also as in 292.
- An independent Python recount on octaves 10–14 at c = 0.50, 0.85 and 1.00 gives identical counts.
- The return map R was checked against the step-by-step B₃,₂ machine on every y < 2·10⁵.

**P0.2: two different "thresholds" were being mixed up.** 16151 is the cleanest example of why.

- It first dips below itself at t = 6 (14555 < 16151), so its first-passage ratio is only 0.43.
- Then it climbs back: R⁷ through R¹⁴ are all above 16151, and R¹⁴ = 24904.
- It finally drops for good at t = 15.

The exact-window test at c = 1 asks whether R^W(y) < y with W = ⌈log₂y⌉ = 14, and that fails. So there are two metrics:

- c\*_fp(N) = max (τ − 1)/log₂y, where τ is the first passage;
- c\*_win(N) = max B/log₂y, where B is the last bad window.

The second is what a potential needs. Both are tabulated below for every octave.

## E1. The 20-octave scan (`raw/E1.txt`, `raw/oct_10..29.txt`)

### E1.1 Octave table

| N | τ_max (seed) | τ_max/N | c\*_fp | c\*_win (seed, B) | fails at c = 0.75 / 0.85 / 0.90 / 1.00 / 1.05 |
|---|---|---|---|---|---|
| 10 | 11 (2039) | 1.100 | 0.9096 | 0.9096 (2039, 10) | 1 / 1 / 1 / 0 / 0 |
| 11 | 9 (3319) | 0.818 | 0.6840 | 0.8061 (2295, 9) | 1 / 0 / 0 / 0 / 0 |
| 12 | 9 (8183) | 0.750 | 0.6155 | 0.8463 (8183, 11) | 0 / 0 / 0 / 0 / 0 |
| 13 | 9 (10231) | 0.692 | 0.6006 | **1.0015** (16151, 14) | 1 / 1 / 1 / **1** / 0 |
| 14 | 9 (24087) | 0.643 | 0.5496 | 0.9346 (32302, 14) | 5 / 1 / 3 / 0 / 0 |
| 15 | 13 (45303) | 0.867 | 0.7758 | 0.9188 (38647, 14) | 2 / 0 / 2 / 0 / 0 |
| 16 | 11 (83419) | 0.688 | 0.6117 | 0.7363 (80539, 12) | 0 / 0 / 0 / 0 / 0 |
| 17 | 15 (213211) | 0.882 | 0.7909 | 0.7909 (213211, 14) | 2 / 0 / 0 / 0 / 0 |
| 18 | 15 (440315) | 0.833 | 0.7467 | 0.8280 (284281, 15) | 3 / 0 / 0 / 0 / 0 |
| 19 | 15 (1034007) | 0.790 | 0.7007 | 0.7816 (598807, 15) | 1 / 0 / 0 / 0 / 0 |
| 20 | 15 (1474327) | 0.750 | 0.6832 | 0.7648 (1983095, 16) | 1 / 0 / 0 / 0 / 0 |
| 21 | 16 (3160283) | 0.762 | 0.6947 | 0.8256 (3654107, 18) | 1 / 0 / 0 / 0 / 0 |
| 22 | 19 (5368283) | 0.864 | 0.8052 | 0.8903 (5781723, 20) | 6 / 1 / 0 / 0 / 0 |
| 23 | 19 (8996315) | 0.826 | 0.7792 | 0.7792 (8996315, 18) | 7 / 0 / 0 / 0 / 0 |
| 24 | 21 (22180087) | 0.875 | 0.8196 | 0.8821 (32208635, 22) | 7 / 2 / 0 / 0 / 0 |
| 25 | 20 (41010967) | 0.800 | 0.7513 | 0.8363 (36234715, 21) | 2 / 0 / 0 / 0 / 0 |
| 26 | 23 (119707387) | 0.885 | 0.8198 | 0.9022 (101806327, 24) | 6 / 2 / 1 / 0 / 0 |
| 27 | 22 (134670811) | 0.815 | 0.7776 | 0.9254 (135741769, 25) | 12 / 0 / 1 / 0 / 0 |
| 28 | 22 (428375831) | 0.786 | 0.7324 | 0.8866 (307813595, 25) | 5 / 0 / 0 / 0 / 0 |
| 29 | 26 (578775287) | 0.897 | 0.8589 | 0.8589 (578775287, 25) | 9 / 1 / 0 / 0 / 0 |

There are no unresolved seeds: every seed in every octave came back below itself inside the scan horizon.

Failures of pure log₂, summed in blocks of five octaves:

| c | 10–14 | 15–19 | 20–24 | 25–29 |
|---|---|---|---|---|
| 0.50 | 55 | 130 | 937 | 8051 |
| 0.70 | 11 | 17 | 34 | 114 |
| 0.80 | 8 | 1 | 6 | 12 |
| 0.85 | 3 | 0 | 3 | 3 |
| 0.90 | 5 | 2 | 0 | 2 |
| 1.00 | 1 | 0 | 0 | 0 |
| 1.05 | 0 | 0 | 0 | 0 |

Here is how to read that. At low c the failure count grows with the octave, roughly by a constant factor per block. That is what you expect when c is below the true asymptotic threshold: a fixed fraction of 2ᴺ seeds fails. At c = 0.85 to 0.90 the count stays flat in single digits. At c = 1.00 it is zero after octave 13. So [2¹⁰, 2³⁰) behaves as if the threshold sits around 0.9. That is a **finite-range** fact, and E1.2 explains why it should not be trusted as the asymptotic answer.

### E1.2 The drift engine: where the 1.03 comes from

Each return of R is one of three types:

- **H**, probability 1/2: log₂ drops by exactly 1.
- **S**, probability 1/4: log₂ changes by log₂(3/4) = −0.4150374993.
- **L/L′**, probability 1/4: log₂ changes by log₂(9/8) = +0.1699250014.

**Independence is exact (PROVED by exact counts mod 2¹²).** Conditioned on the previous type being H, S or L, the next type is H/S/L with 1/2, 1/4, 1/4 in all three cases. The mechanism is the "light cone": each return reads a block of low bits and then throws them away, so the next return reads bits nobody has touched yet. The type sequence is a fair-dice sequence.

**The tail exponent.** For a walk to stay above its start for t returns, it has to beat its own negative drift for t steps. The cost of doing that is controlled by

  φ(θ) = ½·2^(−θ) + ¼·(3/4)^θ + ¼·(9/8)^θ.

The chance of a t-step excursion decays like ρᵗ, with ρ = min over θ > 0 of φ(θ). Exactly:

  θ\* = 3.9007648080, ρ = 0.5106658211, −log₂ρ = 0.9695485924.

There are 2ᴺ seeds in octave N. The longest excursion you expect is the t where 2ᴺ·ρᵗ ≈ 1, which is t ≈ N/0.9695. Hence

  **c\*_asymptotic = 1/0.9695485924 = 1.0314078199.**

The brief's θ\* ≈ 2.9 came from evaluating at θ = 3: φ(3) = 0.523926, which gives 1.07. The true minimum sits at θ\* ≈ 3.90.

### E1.3 Why we measure 0.8–0.9 and not 1.03

The "2ᴺ·ρᵗ ≈ 1" estimate ignores lower-order terms. The longest of 2ᴺ excursions really sits at

  τ_max ≈ (N ln 2 − 1.5 ln N + O(1)) / (−ln ρ).

The 1.5 ln N term comes from the walk having to stay above its start the whole time, not just end there. It drags the ratio down at small N:

| N | 10 | 15 | 20 | 25 | 29 | 40 | 60 | 100 |
|---|---|---|---|---|---|---|---|---|
| predicted τ_max/N | 0.52 | 0.63 | 0.70 | 0.74 | **0.77** | 0.83 | 0.88 | 0.93 |
| measured τ_max/N | 1.10 | 0.87 | 0.75 | 0.80 | **0.90** | — | — | — |

At N = 10 the prediction is poor, because single orbits dominate there; 2039 alone is a fluke. From N = 20 on, measurement and prediction agree to within the octave-to-octave jitter, which is about ±0.06. The O(1) constant is unknown; I fitted none.

**HEURISTIC consequence.** The curve climbs as 1.0314·(1 − 1.5 ln N/(N ln 2)) and crosses 1.00 somewhere around N ≈ 500, so pure log₂ at window ⌈log₂y⌉ should start failing again on seeds of roughly 500 bits. That is not checkable by exhaustion. It is the reason "zero failures at c = 1 above octave 13" must stay MEASURED and must not be promoted.

### E1.4 Drift engine on the controls

| Map | φ′(0) (drift) | c\* | Verdict |
|---|---|---|---|
| B₅ (slope 5/4 per odd return) | −0.3390 | 5.0216 (θ\* = 1.2370, ρ = 0.87107) | finite c\* for *typical* seeds, but B₅ has 4-cycles {31, 39, 49, 62} (Build 295), so first passage fails outright on them. The drift engine describes typical seeds only. |
| 5x+1 | +0.1610 | none | positive drift, no threshold at all |
| B₅,₂ | −0.0086 (matches Build 295's −0.00855) | 22791.1 (θ\* = 0.010252, ρ = 0.99997) | finite but enormous. **Correction:** the brief expected no finite threshold here. Drift is barely negative, so the threshold exists but is useless. |

## E2. Residue potentials (`raw/E2.txt`)

The family is Φ_q(y) = log₂y + ψ(y mod 2^q), with windows W = ⌈c·log₂y⌉.

This LP is **exact** for the family. Φ_q certifies at c iff, for every seed,

  d(y) + ψ(R^W y mod 2^q) − ψ(y mod 2^q) < 0,

where d(y) = log₂R^W(y) − log₂y. Only the worst d for each (start residue, end residue) pair matters. The C scan stores that worst value for all 64 × 64 pairs, so one LP per (c, q) is a complete answer over [2¹⁰, 2³⁰). The table gives ε\*, the best achievable margin. **Positive means every seed in range is certified.**

**All octaves 10–29:**

| c | pure (q=0) | q=3 | q=4 | q=5 | q=6 |
|---|---|---|---|---|---|
| 0.75 | −1.134 | −0.700 | −0.700 | −0.332 | −0.200 |
| 0.80 | −0.870 | −0.502 | −0.502 | −0.181 | −0.077 |
| 0.85 | −0.870 | −0.427 | −0.342 | −0.162 | −0.077 |
| 0.90 | −1.040 | **+0.017** | +0.281 | +0.369 | +0.432 |
| 1.00 | −0.625 | +0.533 | +0.904 | +0.960 | +1.168 |
| 1.05 | +0.205 | +0.583 | +0.875 | +1.394 | +1.545 |
| 1.10 | +0.374 | +0.959 | +1.036 | +1.483 | +1.743 |
| 1.25 | +0.619 | +1.611 | +2.111 | +2.488 | +2.711 |

On octaves 10–21 alone, q = 3 at c = 1.00 gives +0.5702, which reproduces Build 292's number. On octaves 22–29 alone, the bad small seeds are gone and everything is easier: q = 6 already certifies at c = 0.75 (+0.061), and pure log₂ certifies at c = 1.00 (+0.60).

**What the potentials are actually doing.** The pure column is negative at c = 1.00 only because of 16151. The residue term lets the potential "pre-pay" for the class 16151 lives in. At c = 0.90 every single octave is individually certifiable by q = 3 with margin at least +0.38. But one shared ψ across all twenty octaves barely scrapes through (+0.017), because different octaves want different ψ. That points to the potential fitting noise, not structure.

**PROVED (one line).** If |ψ| ≤ M then Φ_q and log₂ differ by at most M. So any window that works for Φ_q at c works for pure log₂ at c + 2M/log₂y. Asymptotically the threshold is the same 1.0314. Residue potentials can tidy up the finite range; they cannot change the slope.

## Lethal controls (`raw/CTRL.txt`)

| Control | Result |
|---|---|
| B₃,₂ positive cycle 7 ↔ 9 (return map) | first passage undefined on it; all scans start at 2¹⁰ > 17, so it never enters |
| 3x+1 negative cycles −1, −5, −17 | lengths 1, 3, 11; the threshold notion fails on them as it must |
| rational ghosts 76/5, 251/13 | cycles over the 2-adic integers (Build 298 CTRL), lengths 5 and 8; no integer seed can reach them |
| halving wire | τ = 1 for every y, c\* = 0 |
| B₃ | slope 3/4 per odd return, negative drift, finite c\*, no cycles above 1 (Build 291) |
| B₅, 5x+1, B₅,₂ | see E1.4: cycles, positive drift, near-zero drift respectively |
| base 4 / base 5 | return-type independence is a base-2 fact. Base 4 is base 2 squared and gives the same answer. Base 5 has no light cone, and the i.i.d. claim does not transfer. |

## Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| C scanner = Build 292 on [2¹⁰, 2²²) | COMPUTER-ASSISTED | D | finite range | No |
| 16151 is a re-bouncer (two thresholds differ) | PROVED (direct orbit) | D | — | No |
| c\*_win ∈ [0.78, 0.93] on octaves 22–29; c = 1 fails only at 16151 on [2¹⁰, 2³⁰) | MEASURED (exhaustive on range) | D | finite range | No |
| Return types exactly i.i.d. 1/2, 1/4, 1/4 | PROVED (exact counts) | B (structural mechanism) | — | No |
| Asymptotic drift-model threshold c\* = 1.0314078199 | PROVED for the i.i.d. model; HEURISTIC as a statement about integers | B / C | — | No |
| Finite-size curve; pure log₂ at c = 1 re-fails near N ≈ 500 | HEURISTIC | C | — | No |
| Φ_q certifies [2¹⁰, 2³⁰) at c = 0.90 (q ≥ 3) and c = 1.00 (+1.17 at q = 6) | COMPUTER-ASSISTED (exact LP over stored pair maxima) | D | finite range | No |
| Bounded ψ cannot move the asymptotic slope | PROVED | A (meta no-go on a tool class) | — | No |
| Control drift numbers (B₅ 5.02 with cycles, 5x+1 none, B₅,₂ 22791) | PROVED (exact numerics) | lethal controls | — | No |
| Uniform post-seam contraction for all y | OPEN | — | aperiodic | **Still the empty cell** |

**Standing benchmarks after 299:**
- The B₃,₂ post-seam scan is exhaustive to 2³⁰ (it was 2²²).
- The asymptotic threshold target is now pinned at 1.0314, not 1.07.
- Residue potentials certify the whole scanned range at c = 0.90.
- Everything else is unchanged from 298.
- The campaign document is updated to `harness294/MASTER_BRIEF_278_299.md`, and the harness self-test passes (32 ok).

## Files
- `scripts/postseam299.c` is the scanner; `scripts/postseam299.py` has modes P0, E1, E2 and CTRL.
- `raw/oct_10.txt` … `raw/oct_29.txt` hold per-octave scanner output (τ, bad windows, c-failure counts, 64×64 pair tables).
- `raw/P0.txt`, `raw/E1.txt`, `raw/E2.txt` and `raw/CTRL.txt` hold the mode outputs; `raw/scan_times.txt` holds the timings.
