# Build 431: the all-C fuel-gauge beam: 100× faster, wider, and the slope keeps climbing

## The short version

1. **The C beam is an exact twin of 408's beam, and about 650 times faster (COMPUTER-ASSISTED).** All pooling, window walks, scoring, the top-W cut and child construction now run in `cbeam431.c`. Against 408's archived runs it reproduces **146 of 146 levels, record lengths and seed bits identical**, at W = 256 and at W = 1024. W = 256 to K = 150 took about 1 s against 408's 654 s, and W = 1024 took 5 s.
2. **P0, the fuel gauge, comes with a plot twist (MEASURED).** On 408's exact 12,045-child dataset, the **mean** headroom over the last 160 steps predicts the two-bit future better than 408's **peak** headroom:
   - within-stem R² 0.8172 against 0.8075; partial correlation 0.664 against 0.641; one unit of mean headroom is worth **9.53 steps**.
   - The "area above h ≥ 10" term adds almost nothing (R² 0.8212, with a small *negative* weight).
   - The headroom-gated landing (h(b₁) ≥ h_cut) is useless: the best cut, h_cut = 4, gains 0.002.
   - **But the better predictor steers worse.** At W = 1024 every mean-headroom variant ends 360–430 steps *below* the peak gauge (21,845–21,915 against 22,275). Predicting one bit ahead is not the same job as ranking a beam.
3. **Width keeps paying, with no ceiling in sight (MEASURED, all records certified).**

   | W | L(150) | slope K = 50..150 | slope K = 100..150 |
   |---|---|---|---|
   | 64 | 20,328 | 140.5 | 140.1 |
   | 256 | 20,965 | 144.2 | 146.1 |
   | 1,024 | 22,275 | 155.1 | 151.7 |
   | 4,096 | 22,534 | 155.4 | 155.4 |
   | 16,384 | 23,051 | 159.3 | 160.9 |
   | **32,768** | **23,203** | **161.0** | **162.5** |

   The late slope climbs about 2.2 steps per doubling of W, from W = 1024 to 32,768, and it **clears the 158–162 band** the queue asked about. It doesn't bend. Both the full-range and late-range slopes are still rising at the widest beam that fits in RAM (321 MB).
4. **127 new certified floors (COMPUTER-ASSISTED, `verify345.py`: ALL OK).**
   - **Emax(14) ≥ 1443** (was 1428), **Emax(50) ≥ 7119** (was 7046), **Emax(100) ≥ 15,131** (was 14,817), **Emax(120) ≥ 18,339** (was 17,946), **Emax(150) ≥ 23,203** (was 22,485).
   - The rest are in `raw/BEST_floors431.txt` → `raw/VERIFY_BEST_floors431.txt`.

Folder: `cbeam431/` (`scripts/`, `raw/`, this file).

---

## E1. The engine (`scripts/cbeam431.c`)

The checkpoint left a draft. Finishing it took three fixes:
- The K + 1 record line is now taken from the pre-cut candidate index, so it is captured before the threshold step reorders the pool.
- The exact walk's step-cap guard now fires only when headroom is being recorded. The two-bit future walks of long stems were tripping it by mistake.
- I tried, then **reverted**, a version that read the parent's headroom for t < b₁. 408's scorer takes the peak over [max(b₁, L₁ − 120), L₁], so b₁ is a floor on the window. Matching that exactly is what makes the 146/146 replica possible. With the "more complete" window, the runs diverge at K = 20.

How it works:
- **Restart identity:** for b ≥ bitlen(x), T^b(x + 2^b) = T^b(x) + 3^(U_b).
- Every beam member stores its exact full state at t₀ = max(L − 250, b₁ + 1), plus a 768-bit window snapshot at every candidate landing spot.
- Child walks run on the window and track which bits are still valid. A walk that runs out of valid bits is redone exactly (fallbacks: **0** in every run here).
- The top-W cut uses a quickselect threshold on S, then an exact sort by (S desc, L₁ desc, x asc). That is 408's ordering, and the score uses the same float expression.

Cost: W = 16,384 to K = 150 is 2.1·10¹⁰ window steps in 81 s on 4 threads. W = 32,768 is 4.1·10¹⁰ steps in 146 s, at 321 MB peak.

## P0. Which late-profile gauge? (`scripts/p0fit431.py`, `raw/P0_dump.txt`, `raw/P0_fit.txt`)

The `dump` mode rebuilds 408's dataset exactly: the 53 stems are 374's record setters at K = 8..60, with every one-bit child in [L − 250, L] and its best two-bit future. **12,045 children**, the same count as 408. 408's fit comes back at **5.322** steps per unit of peak headroom (408: 5.32).

Fits are within-stem demeaned and pooled:

| model | within-stem R² | weights (steps of own life per unit) |
|---|---|---|
| L₁ | 0.6730 | — |
| L₁ + Hpeak (408) | 0.8075 | 5.32 |
| **L₁ + Hmean** | **0.8172** | **9.53** |
| L₁ + A10 | 0.7303 | 0.12 |
| L₁ + Hmean + A10 | 0.8212 | 11.13, −0.044 |
| L₁ + Hpeak + Hmean | 0.8184 | 1.42, 7.22 |
| L₁ + Hpeak + gate[h(b₁) ≥ 4] | 0.8093 | 5.3, gate 11 |

Partial correlations with the two-bit future, given own life: Hmean 0.664, Hpeak 0.641, landing headroom 0.585, A10 0.419.

**Reading it.** The fuel gauge is real, and the *average* altitude over the last ~160 steps reads it better than the single highest point. The area-above-10 term is a weaker copy of the mean. A gate at the landing spot carries nothing that the late profile doesn't already know.

**And then the beam disagreed.** At W = 1024:

| gauge | L(150) |
|---|---|
| peak (408) | 22,275 |
| mean | 21,891 |
| mean + A10 | 21,915 |
| peak + mean | 21,845 |

My read on why: Hmean rewards children that land early and ride a high plateau. Those children are good bets one bit later, but they crowd the beam with near-copies of the same plateau, and the beam loses diversity. The peak gauge only looks 120 steps back from each child's own end, so it scores children that end in different places more evenly. That's a HEURISTIC; the measurement is the 360–430 step gap. At W = 16,384 the two gauges end on the **same champion** (23,051). Width washes the scoring difference out.

The control without any gauge, W = 16,384, gives L(150) = 22,626, slope 157.2. So the gauge is still worth about 425 steps at that width.

## E2. Certificates and the slope question (`scripts/ana431.py`, `raw/E1_table.txt`)

- All 127 record levels where the envelope of this build's runs beats 408's certified best were written to `raw/BEST_floors431.txt` and checked by `collatzjump345/scripts/verify345.py`. That script walks the exact integer orbit, checks 3^(U_t) ≥ 2^t and T^t(x) ≥ x for every t ≤ L, and checks that step L + 1 leaves the cone. Result: **ALL OK** (`raw/VERIFY_BEST_floors431.txt`). The K = 150 champion has 22,998 bits, and its true drop is at step 23,204.
- **Slope(W):** the K = 50..150 slope goes 140.5 → 144.2 → 155.1 → 155.4 → 159.3 → 161.0 across W = 64 … 32,768. The late slope (K = 100..150) goes 140.1 → 146.1 → 151.7 → 155.4 → 160.9 → 162.5. That is about +2.2 per doubling from W = 1024 on, with no flattening between the last two points (+1.6 for one doubling). A carry ceiling, if there is one, sits above 162.5 at K ≤ 150. MEASURED.
- **The fan structure is still there.** Every wide champion keeps 408's stem {0, 1, 2, 6, 39, 47, 98, 339, 464, 476} and then branches. The W = 32,768 champion takes 579, 612, 705, … where 408's W = 256 line took 637, 721, …. The biggest single-bit jumps along the W = 32,768 record line are +323 (K = 133), +287 (K = 46) and +272 (K = 66).

## Controls

| control | result |
|---|---|
| C1: replica of 408's W = 256 and W = 1024 headroom beams | 146/146 levels identical in L and bits, both widths ✓ |
| C2: P0 dataset rebuilt | 12,045 children, peak-headroom weight 5.322 (408: 5.32) ✓ |
| C3: exact certificates for every new floor | `verify345.py` ALL OK on 127 levels ✓ |
| C4: window-walk exactness | 0 fallbacks in every run; a long-stem guard bug caught and fixed before any result was used ✓ |
| `blindspot_harness.py --selftest` | SELFTEST PASSED ✓ |

## Claim ledger

| claim | tag |
|---|---|
| C beam is identical to 408's beam (146/146, W = 256, 1024) | COMPUTER-ASSISTED |
| Hmean predicts the two-bit future better than Hpeak (R² 0.817 vs 0.808); A10 and the landing gate add nothing | MEASURED |
| Better predictor ≠ better steering (W = 1024: −360 to −430 steps) | MEASURED; diversity explanation HEURISTIC |
| L(150) ≥ 23,203; 127 new floors from K = 14 to K = 150 | COMPUTER-ASSISTED (certified) |
| slope(W) climbs past 162 at W = 32,768, about +2.2 per doubling, no bend yet | MEASURED |

## Welds for later

1. **Diversity-aware cut.** If Hmean loses because the beam fills with copies of one plateau, cap the number of children per parent, or per landing window. Then re-test whether the better predictor wins.
2. **W = 65,536 and beyond.** That needs either a leaner member record (store the state at t₀ only every few members, and rebuild) or candidate streaming. The RAM budget, not time, is the wall now.
3. **The slope law.** +2.2 per doubling at K ≤ 150 suggests slope ≈ a + b·log W. Find where that has to stop: the beam can't beat the exhaustive census slope at small K, and that gives a ceiling.
