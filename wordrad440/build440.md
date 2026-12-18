# Build 440 — wordrad440: put the word back in, and watch the log-oracle constant climb

Harvests Build 396. Read-only deps: `cyclequal396/`, `reposync411/`, `harness294/`.

## What came out of the shop

1. **Keeping the word kills the high scores of rational cycles (COMPUTER-ASSISTED).** Cut a lap partway, so the starting value and the value at the cut are different numbers, and the triple can't cancel them. For the rational cycles, every split triple scores **below 0.67**:
   - (8, 5): all 7 cycles, 36 splits, max q = 0.555. The full lap scores 1.2728.
   - (19, 12): all 2,652 cycles, 40,744 splits, max q = 0.669. The full lap scores 1.2359.

   The integer cycles keep a few q > 1 splits (−5: 1 of 5; −17: 7 of 103; 5x+1's 13: 10 of 32). Each of those happens only where the two cut values share a big common factor, so the gcd strips them back down to a pure {2, p} identity. So the word does what 396 hoped: it puts a free number back into the radical, and q drops into the sub-1 range where the runaways live.
2. **The κ = 1 log-oracle constant must be at least 12.34, and no factoring is needed (PROVED).** rad(3^U·B·2^L) = 6·rad(B) ≤ 6B, and x/ln x increases, so C/(rad·ln rad) ≥ 2^L/(6B·ln 6B). That floor depends only on the gap g = L − U·log₂3.
   - At the lower mediant **(301,994, 190,537)**, the floor is **12.34**. That beats 396's 9.07 at (149, 94), and it is a proof, not a factorization.
   - Along all 201 lower mediants up to L = 10⁴⁰, the floor tracks 1/(6(ln 2)²·g·L), which is set by the partial quotients of log₂3. Its record stays 12.34; the next highest are 12.20 at L ≈ 4.9·10²² and 8.29 at L ≈ 3.3·10²⁰.
   - Whether the constant stays bounded is the same question as whether log₂3 has bounded partial quotients (plus squares on top). That is OPEN, and now the open part is sharp.
3. **Square parts only add (COMPUTER-ASSISTED / CONDITIONAL).** Trial division along the mediants finds squares that push the ratio well above the floor:
   - 31² at L = 6,809 (ratio 1.44, against a floor of 0.047);
   - 97² at L = 12,079 (ratio **3.57**, against 0.037);
   - 5² at L = 24,727 (2.67).

   These are lower bounds on Q, assuming the unfactored cofactors are squarefree.
4. **Seeded squares are everywhere (COMPUTER-ASSISTED + PROVED lifting).** The search covered p ∈ {3, 5}, L, U ≤ 30, d ≤ 12 and primes below 10⁴. It found **1,395 seeds**: a prime r whose square first divides the d-lap gap, and then every multiple of d by the lifting rule. 1,094 of them appear only at d ≥ 2, like the −17 cycle's 11² at d = 2. The lifting rule v_r(B_dk) = v_r(B_d) + v_r(k) was re-checked on 8,370 (seed, k) pairs, with 0 failures. Seeds on known laps:

   | lap | seeds |
   |---|---|
   | ±17 (3, 11, 7) | 11² at d = 2 |
   | 251/13 (3, 8, 5) | 7² at d = 6 |
   | 5x+1 cycle 1 (5, 5, 2) | 11³ at d = 10, 13² at d = 12 |
   | −5, 5x+1 13/17, B₃,₂ {7, 9} | none below 10⁴ and d ≤ 12 |

---

## P0. Split-lap triples (`scripts/p0_440.py`, `raw/P0_splits.txt`)

**The identity.** Use the shortcut map x ↦ (px + 1)/2 (odd) or x/2 (even) on rationals with odd denominators. Parity there is the 2-adic one, so **every** binary word is the parity word of exactly one such rational, and every word is a genuine rational cycle. A j-letter prefix with u ones gives p^u·x₀ + C = 2^j·x_j. Write x₀ = N/D and x_j = N_j/D. Then

  **p^u·N + D·C = 2^j·N_j**,

reduced by the gcd and rearranged so a + b = c with a, b, c > 0. On a full lap x_j = x₀, and N cancels: that's 396's "the triple forgets the cycle". On a split, nothing cancels.

| cycle | L | U | full-lap q | best split q | where | half-lap q | splits with q > 1 |
|---|---|---|---|---|---|---|---|
| 3x+1, 1 | 2 | 1 | 0.7737 | 0.7737 | 1 + 3 = 4 | 0.7737 | 0/1 |
| 3x+1, −5 | 3 | 2 | 1.2263 | 1.2263 | j = 2: 1 + 8 = 9 | 0.5065 | 1/5 |
| 3x+1, −17 | 11 | 7 | 1.1433 | 1.1433 | j = 8: 139 + 2048 = 2187 | 0.5776 | 7/103 |
| 5x+1, 1 | 5 | 2 | 0.8158 | 0.8158 | 7 + 25 = 32 | 0.8158 | 0/14 |
| 5x+1, 13 | 7 | 3 | 1.4266 | 1.4266 | j = 3: 3 + 125 = 128 | 1.4266 | 10/32 |
| 5x+1, 17 | 7 | 3 | 1.4266 | 1.4266 | j = 5 | 0.7418 | 6/36 |
| 3x+1 rational (8, 5), 7 cycles | 8 | 5 | 1.2728 | **0.5545** | x₀ = 908/13, j = 6: 845 + 18387 = 19232 | mean 0.441 | **0/36** |
| 3x+1 rational (19, 12), 2,652 cycles | 19 | 12 | 1.2359 | **0.6687** | x₀ = −18104/23, j = 18 | mean 0.439 | **0/40,744** |

**What it means.** The high-q integer splits are never a free victory. Take −5 at j = 2: 9·(−5) + 5 = 4·(−10). The two cut values share 5, and once it is divided out, only the pure 1 + 8 = 9 is left. Without the reduction, that same split scores 1.119 (C4b). For the rational cycles, the two cut numerators are generic, so their radicals are big free numbers. That puts these triples in the same regime as 364/396's runaway prefixes, with ceilings well below 1. So a radical inequality on split triples can never single out cycles; the triples just look like ordinary ones. That closes the brief's weld #1 as a **no-go, with the mechanism visible**.

---

## E1. The κ = 1 ratio along lower mediants (`scripts/e1_440.py`, `scripts/e1b_440.py`, `raw/E1_mediants.txt`, `raw/E1b_free.txt`)

**The floor (PROVED).** Q = 2^L/(rad·ln rad), with rad = 6·rad(B) ≤ 6B, and x/ln x increasing. So

  Q ≥ Q_free = 2^L/(6B·ln 6B),  2^L/B = 1/(1 − 2^(−g)),

which is about 1/(6(ln 2)²·g·L). The two forms agree to 4–6 digits in every row.

**Exact rows, L ≤ 10⁶.**
- The brute-force record list of gaps agrees with the semiconvergents of the continued fraction (C2).
- B was fully factored for L ≤ 200. Above that it was trial-divided by primes below 10⁶ (below 2·10⁴ for L > 10⁵).

| (L, U) | gap | Q_free | square bits found | Q (cofactors assumed squarefree) |
|---|---|---|---|---|
| (149, 94) | 0.01352 | 0.178 | 5.6 (7³) | **9.07** (fully factored) |
| (233, 147) | 0.01051 | 0.145 | 0 | 0.145 |
| (485, 306) | 0.00147 | 0.493 | 0 | 0.493 |
| (3647, 2301) | 0.00129 | 0.074 | 2.3 (5²) | 0.371 |
| (6809, 4296) | 0.00110 | 0.047 | 5.0 (31²) | 1.443 |
| (12079, 7621) | 0.00078 | 0.037 | 6.6 (97²) | **3.568** |
| (24727, 15601) | 2.6·10⁻⁵ | 0.535 | 2.3 (5²) | 2.674 |
| (75235, 47468) | 1.6·10⁻⁵ | 0.292 | 0 | 0.292 |
| (125743, 79335) | 5.3·10⁻⁶ | 0.522 | 0 | 0.522 |
| **(301994, 190537)** | **9.3·10⁻⁸** | **12.34** | 0 found | ≥ **12.34** (proved) |

**Far out, gap only, L ≤ 10⁴⁰.** There are 201 lower mediants. The largest floors are 12.34 (L = 301,994), 12.20 (L ≈ 4.9·10²²), 8.29 (L ≈ 3.3·10²⁰) and 3.61 (L = 630,138,897). Each spike sits just before a big partial quotient of log₂3 = [1; 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, …]. The 12.34 is the 55 talking.

**Reading it, "yes, and".** 396 asked whether C/(rad·ln rad) stays bounded along near-collisions. The answer splits cleanly in two:
- **The free part has nothing to do with factoring.** It is about 1/(gap × length), so it grows with every big partial quotient. If log₂3 has unbounded partial quotients, the κ = 1 oracle with *any* fixed constant fails somewhere along the mediants, and that conclusion needs no factoring at all. If they are bounded, the free part stays bounded.
- **Squares only add to it.** We see up to 6.6 bits.

Either way, the κ = 1 constant is already forced past **12.3**. Nothing we know caps how big it must be.

---

## E2. Seeded squares (`scripts/e2_440.py`, `raw/E2_seeds.txt`)

B_k = |2^(kL) − p^(kU)|. A prime r ∉ {2, p} *seeds* at d when d is the first lap with r | B_d, and r² | B_d too. The lifting rule (PROVED in 396) gives v_r(B_dk) = v_r(B_d) + v_r(k), so r² sits in every B_dk. That is a permanent subsequence along the laps on which the square part never drops below 2 log r.

- **Census** (p ∈ {3, 5}, 1 ≤ L, U ≤ 30, d ≤ 12, r < 10⁴): 1,395 seeds.
  - By first lap d = 1…12: 301, 291, 137, 140, 80, 130, 32, 34, 44, 74, 68, 64.
  - Most common primes: 3 (on p = 5 laps), 7, 5, 11, 13, 23, 19, 17.
- **Lifting re-check:** 8,370 (seed, k = 1..6) pairs, **0 failures**.
- **Known laps.** The ±17 lap's 11² at d = 2 (396's find) is here, with v = 2. Two new ones turn up:
  - **7² on the 251/13 lap at d = 6.** It sits in every 6k-lap.
  - **11³ (at d = 10) and 13² (at d = 12) on 5x+1's trivial cycle lap 25 + 7 = 32.**

  The −5 lap, the shared 125 + 3 = 128 lap and the B₃,₂ {7, 9} lap have no seed with r < 10⁴ and d ≤ 12.
- **Why seeds are common.** r | B_d with r² | B_d is a single "mod r²" coincidence. Heuristically it costs about 1/r once r is in play, so small primes seed often, which fits the counts above. Every lap triple with a small-r seed carries a permanent square subsequence. That's yet another way a κ = 1 constant gets pushed up along multiples, and it is decay-limited exactly as 396 said (2 log r bits against kL bits of height).

---

## Controls (`scripts/ctrl440.py` → `raw/CTRL.txt`; selftest → `raw/CTRL_harness_selftest.txt`)

| control | result |
|---|---|
| C1 396 reproduction | full-lap q = 1.2263, 1.1433, 1.4266, 1.2728; split identities asserted on every prefix (and in p0 on all 40,744 + splits) |
| C2 mediant list and anchor | continued-fraction list = brute-force records (L ≤ 10⁶); Q(149, 94) = 9.06924 |
| C3 the floor | Q ≥ Q_free on all fully factored mediants |
| C4a lethal: wrong rational | −251/13 does not follow 251/13's word ✓ |
| C4b lethal: skip the gcd | −5 split goes 1.2263 → 1.1192 ✓ |
| C4c lethal: fake seed | 11 never squares on the (3, 5, 3) lap for d ≤ 12, while 11² ∣ 3¹⁴ − 2²² ✓ |
| harness294 selftest | SELFTEST PASSED |

## Claim ledger

| claim | tag |
|---|---|
| split identity p^u N + D C = 2^j N_j; every binary word is a genuine odd-denominator rational cycle | PROVED (2-adic parity) + asserted |
| rational split triples: max q 0.555 (8, 5), 0.669 (19, 12); integer q > 1 splits only through shared factors | COMPUTER-ASSISTED |
| Q ≥ 2^L/(6B ln 6B); Q ≥ 12.34 at (301994, 190537) | PROVED |
| floor ≈ 1/(6 ln²2 g L) along 201 mediants to 10⁴⁰, max 12.34 | COMPUTER-ASSISTED |
| Q = 3.57 at L = 12,079 with 97² | CONDITIONAL (cofactor squarefree) |
| boundedness of the κ = 1 ratio ⇔ (mod squares) bounded partial quotients of log₂3 | OPEN (equivalence HEURISTIC) |
| 1,395 seeds; lifting on 8,370 pairs; new seeds 7² (251/13 lap, d = 6), 11³ and 13² (5x+1 trivial lap) | COMPUTER-ASSISTED (+ lifting PROVED) |

## Files

| file | what |
|---|---|
| `scripts/p0_440.py` | split-lap triples → `raw/P0_splits.txt` |
| `scripts/e1_440.py` | mediants, factoring, Q → `raw/E1_mediants.txt` |
| `scripts/e1b_440.py` | gap-only floor to 10⁴⁰ → `raw/E1b_free.txt` |
| `scripts/e2_440.py` | seeded squares → `raw/E2_seeds.txt` |
| `scripts/ctrl440.py`, `scripts/verify440.py` | controls, build gate |
