# Build 477: Lock 5b. The ρ⁴ shot bound is real and it does what 445 promised: on B₃,₂ it shrinks by ×0.88 per level, because the squared-tilt ball count grows ×1.30 per level, while on the ghost it sits flat and almost exactly on top of the true shot noise. Cutting off the top four trunk levels removes about two-thirds of the ancestor-pair cross terms. And the resonance calendar holds at age 5 too: period exactly 8⁵, phase sum exactly zero, on all three machines

Folder: `rho4shot477/` (`scripts/`, `raw/`, this file). Kernel, machines, trees and ball units exactly as in `ballcov446` (itself `ancientspec416`'s kernel): the age-j sibling kernel D_j(u) at ancestor phase h = P^d, the net 2·Σ_v w_v²·D_j(u_v)/Z_m(ρ²) over depth-d = m − j ancestors, and the shot term shot² = (2/Z_m(ρ²))²·Σ_v w_v⁴·(D − D̄)².

**Read-only deps used:** `ballcov446/` (its kernel code, its 774-point cross-term data `raw/cov_*.txt` and its calendar `raw/P0_calendar.json`), `masssplit445/` (the ρ⁴ starvation rates, context), `ancientspec416/` (context), `reposync411/`, `harness294/`. Nothing outside `rho4shot477/` was written.

| file | what it does |
|---|---|
| `scripts/cov477.c` | `bound`: Z_n(ρ²) and Z_n(ρ⁴) for n ≤ 24, and max_u \|D_j(u) − D̄_j\| for every (j, d) with j ≤ 6 (446's kernel, verbatim). `cal`: the age-j calendar in **exact integer arithmetic** (weights 2^(3j − S) carried as integers) over the whole phase orbit, OpenMP over phases. Age 5 is 131,072 phases and takes 5.5 minutes per machine. |
| `scripts/ana477.py` | P0 bound vs the exact shot term (`raw/P0.txt`), E1 trunk split (`raw/E1.txt`), `raw/ana.json`. |
| `scripts/calana477.py` | E2 calendar: exact period, exact phase sum, resonant and never-collide phases (`raw/E2_calendar.txt/.json`). |
| `scripts/verify477.py` | `raw/verify.txt`. |

---

## The short version

1. **The ρ⁴ shot bound (PROVED, one line).** Pull the worst kernel deviation out of the shot sum:

   > shot(m, j)² = (2/Z_m(ρ²))²·Σ_v w_v⁴·(D − D̄)² ≤ 4·max_u \|D_j(u) − D̄_j\|²·Z_d(ρ⁴)/Z_m(ρ²)².

   Here's the nicer way to read it. Write N_d = Z_d(ρ²)²/Z_d(ρ⁴) (that's 445's squared-tilt ball count) and g_j = Z_m(ρ²)/Z_d(ρ²) (the last j levels' mass). Then

   > **shot ≤ 2·(max_u \|D − D̄\| / g_j) / √N_d.**

   It's kernel size over the square root of the ball count. Many balls means small shot noise, one fat ball means none of it averages out. It holds at all **774/774** archived (machine, tilt, m, j) points.

2. **It decays on the real machines and not on the ghost (COMPUTER-ASSISTED rates).** Per-level rates over d = 10..20:

   | machine | ρ | Z(ρ²) per level | Z(ρ⁴) per level | ball count N_d per level | bound per level at fixed j |
   |---|---|---|---|---|---|
   | B₃,₂ | ½ | 0.445 | **0.152** | **×1.301** | **×0.877** |
   | B₃,₂ | 4/7 | 0.561 | 0.225 | ×1.398 | ×0.846 |
   | B₅,₂ | ½ | 0.465 | 0.183 | ×1.179 | ×0.921 |
   | B₅,₂ | 4/7 | 0.571 | 0.259 | ×1.262 | ×0.890 |
   | B32P | ½ | 1.0005 | **1.0000** | **×1.001** | ×0.9995 |

   It's 445's ρ⁴ starvation doing exactly the job 446 asked of it. On B₃,₂ the ρ⁴ partition function shrinks much faster than the square of the ρ² one, so the ball count grows and the bound falls. At j = 2 (ρ = ½) it goes 2.80 → 1.48 → 1.32 → 0.58 ball units at m = 12, 16, 20, 24. On B32P both partition functions are pinned by the weight-1 ghost path, the ball count stays at 1, and the bound sits still. It's also **nearly tight** there: median bound/shot 1.03 at j ≤ 2, and at the ghost's worst point (j = 2, m = 21) the bound is 9.8 against a true shot of 9.5. The queue's "O(10) on B32P" is right on the nose.

3. **But it pays a growing price in j (MEASURED, the honest catch).** The prefactor max|D − D̄|/g_j grows with age on B₃,₂ at ρ = ½: 26, 3.8, 9.4, 67, 74, 560 for j = 1..6. So at j ≥ 4 the bound is 20–400× the true shot. The median bound/shot is 4.4 at j ≤ 2 and 20 overall. The worst single cell u is far worse than the ρ⁴-weighted typical cell. The bound decays in m at every fixed j, but it isn't uniform in j. The fix is to replace the max over u by the ρ⁴-weighted distribution of cells. That's the next weld.

4. **Trunk excision (MEASURED, exact split of 446's data).** Give each ancestor pair the depth of its common ancestor x. Pairs whose x sits in the top r₀ levels are the **trunk**: at most 2^(r₀+1) − 1 nodes, a finite exact sum. Everything else is the **deep bulk**. Pooled over 446's m ≥ 16 points, in pooled shot units:

   | machine, ρ | all ages Σ\|cross\| | deep bulk, r₀ = 2 | **r₀ = 4** | r₀ = 6 | trunk at r₀ = 4, signed | worst single point, deep, r₀ = 4 |
   |---|---|---|---|---|---|---|
   | B₃,₂, ½ | 2.70 | 1.46 | **1.00** | 0.77 | +0.98 | **3.41** |
   | B₃,₂, 4/7 | 2.26 | 1.46 | **1.05** | 0.82 | +0.34 | 3.27 |
   | B₅,₂, ½ | 3.37 | 1.88 | **1.14** | 0.55 | +0.05 | 2.79 |
   | B₅,₂, 4/7 | 3.29 | 1.92 | **1.10** | 0.58 | −0.10 | 2.90 |
   | B32P, ½ | 0.05 | 0.05 | 0.05 | 0.05 | 0 | — |

   **Yes, cutting the top four levels crushes the bulk.** That's the ≤ 31-node trunk 446 pointed at. Pooled Σ\|cross\| drops from 2.3–3.4 to 1.0–1.1 shot units, and even the single worst (m, j) point is down to 3.4 at most, from 6.4 before excision. The trunk's own contribution is a short exact sum. On B₃,₂ at ρ = ½ it's +0.98 shot units signed, which is nearly the whole signed cross total of +1.04. So the bump at split ages a ≈ 10–15 really was a handful of near-root nodes.

5. **The age-5 calendar (COMPUTER-ASSISTED, exact integers).** I rewrote the calendar kernel in integer arithmetic so the sums are exact by construction (446 used dyadic doubles). Then I ran ages 2–5 over the full phase orbits.

   | machine | j | orbit | **exact period** | Σ D̄ over one period | resonant phases | never-collide | max D̄/T̄ |
   |---|---|---|---|---|---|---|---|
   | B₃,₂ | 5 | 131,072 | **32,768 = 8⁵** | **0 exactly** | 5,830 = 17.8% | 1,008 | 14.90 |
   | B₅,₂ | 5 | 131,072 | **32,768** | **0** | 6,105 = 18.6% | 1,080 | 8.64 |
   | B32P | 5 | 131,072 | **32,768** | **0** | 5,846 = 17.8% | 770 | 10.37 |

   Ages 2–4 reproduce 446's calendar exactly on all three machines: period, the full resonant phase list, never-collide count and max. So 446's all-j conjecture ("period 8^j, zero phase sum from age 2 on") now stands on j = 2, 3, 4, 5. One new wrinkle is that the resonant share **drops** at age 5 (23.6% → 17.8% on B₃,₂) after holding near 24% at ages 3–4. The max excess is creeping down too (15.8, 15.7, 15.4, 14.9).

---

## P0 details (`raw/P0.txt`)

Per (machine, tilt) the file lists the bound and the exact shot at m = 12, 16, 20, 24 for every j ≤ 6. At age 1 the bound swings with the d ≡ 7 mod 8 resonance (0.24 at m = 12, 6.3 at m = 16 on B₃,₂ at ρ = ½), because max|D − D̄| is a resonant phase's worst cell. The exact shot swings the same way (0.18 and 1.51), so the bound stays within ×4.4 at j = 1.

Both of this build's partition functions were checked against independent exact Fraction trees for n ≤ 12 (to 10⁻¹⁴ relative: the C sums are doubles). Z(ρ²) and D̄ match 446's archived values on all six runs.

## E1 details (`raw/E1.txt`)

All five cut-offs r₀ ∈ {0, 2, 4, 6, 8}, deep and trunk parts, both signed and absolute. The worst-point deep ratio falls steadily as r₀ grows (B₃,₂, ½: 6.4, 5.8, 3.4, 2.6, 2.4), so there's no hidden heavy pair deeper down. On B32P nothing changes with r₀: its cross terms are negligible at every depth, because it's one ball.

## E2 details (`raw/E2_calendar.txt`, `raw/cal_*_j*.txt`)

The exact period test checks every divisor of the orbit length and takes the least one that makes the whole integer sequence (Σ D, Σ T) periodic, so "period 8⁵" also rules out 8⁵/2. The phase sum is an integer sum, so "zero" means zero.

## Verifier (`raw/verify.txt`)

28 checks. The bound at all 774 points. Agreement with 446 (Z, D̄, calendars at ages 2–4). Exact Fraction trees for Z(ρ²) and Z(ρ⁴). The decay rates and the ghost's flat rate, the bound's fall on B₃,₂ and its near-tightness on B32P. The honest looseness at j = 6. The trunk cut (pooled < 1.2 and less than half, worst point ≤ 3.5, monotone in r₀) on both real machines and tilts. B32P's vanishing cross terms. The age-5 periods and zero sums on all three machines. Plus the harness and the name scan.

## Status ledger

| Statement | Tag |
|---|---|
| shot ≤ 2·(max\|D − D̄\|/g_j)/√N_d with N_d = Z_d(ρ²)²/Z_d(ρ⁴) | **PROVED** (+ 774/774 points) |
| N_d grows ×1.30/level (B₃,₂, ½), ×1.18–1.40 on the real machines; flat on B32P | COMPUTER-ASSISTED (d ≤ 24) |
| The bound decays ×0.85–0.92/level at fixed j on the real machines; flat and nearly tight on B32P | COMPUTER-ASSISTED |
| The bound is uniform in j | **NO** (prefactor 26 → 560 over j = 1..6) |
| Trunk excision r₀ = 4: pooled deep Σ\|cross\| ≤ 1.14 shot units, worst point ≤ 3.41 | MEASURED (446's 774 points) |
| Calendar period exactly 8^j and zero phase sum at j = 2, 3, 4, 5 on B₃,₂, B₅,₂, B32P | COMPUTER-ASSISTED (exact integers) |
| Same for every j | CONJECTURE |
| Σ_a \|cross_a\| ≤ C·shot² for all m | OPEN (deep bulk: C ≈ 3.4 at r₀ = 4) |

## What I'd weld next

1. **Swap the max for a ρ⁴-weighted cell distribution.** shot² = Σ_v w_v⁴·(D − D̄)(u_v)² is a ρ⁴-weighted average of the squared kernel. If the ancestors' cells u_v are spread out under ρ⁴ weight the way they are under fair coins, the prefactor becomes the root-mean-square of D − D̄, not its max. That would kill the j-growth.
2. **Freeze the trunk.** The top four levels are 31 nodes. Their contribution can be carried as an exact finite correction in Key 6.0's Lock 5b. Then all that needs bounding is the deep bulk, which sits at about one shot unit.
