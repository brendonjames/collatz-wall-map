# Build 592: the seam weld (one auditor for 552..591)

**Short version: one Python file, `seamweld592.py`, re-derives the load-bearing facts of 40 builds (552 through 591) with fresh code and exact integers and fractions, then reads every one of those builds' own verifier records. It comes back with 34 PASS, 0 FAIL across ten sections plus the ledger, and the ledger counts 825 recorded PASS lines and 0 FAIL lines over the 40 folders. It found one real slip, and it's cosmetic: 552 printed the crossover θ₀ = ln(9/8)/ln 8 as 0.056643, but the correct 6-digit rounding is 0.056642 (θ₀ = 0.0566417…). Nothing downstream used the printed digits, so nothing moves. It's recorded here and not edited in 552, because 552 is sealed.**

No 6/7 claim. Verifier: `raw/verify.txt` (0 FAIL). Auditor output: `raw/seamweld.txt`.

Folder: `seamweld592/`. Read-only deps: the 40 build folders 552..591, plus `reposync411/` and `harness294/`. Nothing outside this folder was written. No C.

| file | what it does |
|---|---|
| `scripts/seamweld592.py` | The auditor. It is self-contained: no `sys.path` tricks, no imports from the archive, and it only opens archive files for reading. Sections 1..10 plus the ledger. |
| `scripts/verify592.py` | Runs the auditor afresh, checks its totals, sections and ledger line, plus the shared gate tail (controls, harness, name scan, hygiene). |
| `raw/seamweld.txt` | The auditor's full output from the gate run. |

---

## Why weld the seams

Each build verifies itself, but every build also leans on numbers it read from earlier folders: a record m_K, a τ rung, a cone count. A seam is a place where build N+1 trusted build N's file. This auditor re-derives what's on both sides of the important seams in one process, with code that never imports any of the builds' own scripts. So if a number was copied wrong across a seam, or an old verifier was too lenient, it shows up here.

## What gets re-derived (all exact; PROVED = checked over a finite complete range, COMPUTER-ASSISTED = a finite search)

| § | builds | what the fresh code checks | tag |
|---|---|---|---|
| 1 | 552 | Free run in the y chart = 1 + (W-tests passed), on 53,000 starts. The W chart climbs strictly along every record run m_10..m_83, since 8(W′ − W) = W + e > 0. The two-place divisibility 9^L S_0 = 8^L S_L, with 8^L dividing S_0, holds for every integer kernel vector of the anti-diagonal letter matrix (398 exact tests). θ₀ = 0.0566417 (see the slip above). | COMPUTER-ASSISTED |
| 2 | 553, 554 | The height ceiling Y(e) ≤ 9^e + 8(9/8)^e − 9 ≤ 2·9^e, for e = 1..80. Leaves of the depth-e tree, read in octal, are exactly the starts in [0, 8^e) that survive e free steps (e ≤ 6). The zero-injection wedge: R_wall(46) = 73. | PROVED (finite ranges) |
| 3 | 555, 560 | The branchless step W + ((W+1) >> 3) = (9W + e)/8, for every W in [−4096, 2^17). The alternating law and the mod-8 law on every record run K = 10..83. The exact free runs of m_73..m_78. All 82 stored records free-run ≥ K, and the ladder never decreases. | PROVED / COMPUTER-ASSISTED |
| 4 | 556–558 | B32P in the W chart: 8W′ = 9W − 3e. The ghost y = 7 is a fixed point. | PROVED |
| 5 | 560, 561 | Λ(L) = (9^L − 1)/8 ≡ L mod 8 for L ≤ 500. The block costs 8^(−L) sum to exactly 1/7. k_t is the first difference of W. | PROVED |
| 6 | 562, 574 | The desert table D_max(r) for r ≤ 44: every argmax has binary weight r + 2 and the stated exact free run, and the table never decreases (top value 75). | COMPUTER-ASSISTED |
| 7 | 566, 567 | The switch-register closed form, on 300 random runs. The collision identity Σ\|χ\|² = M·ΣP² − 1 in exact complex rationals a + bi (a, b in Q). | PROVED instances |
| 8 | 572, 573 | Survivor cube: \|C_t\| = 2^t, brute-forced for t ≤ 4. Pair repulsion: v₂(W − W′) = 3r exactly, on 3,000 pairs. | PROVED instances |
| 9 | 571, 565, 591 | C(e) and R_max(e) = 26 at e = 54, 55. The τ ladder through 565, then through 591 (τ_89 = 55, floor 55). The 591 witness is re-derived here in big integers. | COMPUTER-ASSISTED |
| 10 | 583–590 | Unit witnesses re-sum to 2^n (n = 71, 73..76). The two-bit trit solutions. The 584 brute force at n = 12, [3889, 4081, 4097, 4097, 4097, 4097, 4081, 3889], with the mirror holding. The 587 maxima 279 and 264. The 588 defect law at 90 exact points. The 589 soft landing (306, 485) with 3^306 < 2^485 < 5·3^306. The 590 a_6 = 4,490,480 and a_11 = 22,559,547,424,480. | mixed, as tagged in each build |
| ledger | 552..591 | Every folder has a `raw/verify.txt` whose last line shows 0 FAIL, with no FAIL line anywhere in it. | COMPUTER-ASSISTED |

## The θ₀ slip, done properly

θ₀ = ln(9/8)/ln 8. This is the one place the auditor uses a float, and it says so in the check's label: double precision gives 0.0566417 to within 10^(−7), and the nearest rounding boundary for the sixth decimal (0.0566425) is 8·10^(−7) away, far beyond any float error here. So six decimal places give 0.056642, not 0.056643. 552 used the value only in prose, as the slope where the W chart's growth crosses the octal digit rate, so no table and no certificate inherits the last digit.

## Honest tag table

| claim | status |
|---|---|
| 34 seam checks, 0 FAIL | COMPUTER-ASSISTED (this auditor) |
| 40/40 build verifier records clean | COMPUTER-ASSISTED (ledger) |
| 552's printed θ₀ digit | slip recorded; the value used is unaffected |
| Lock 5a / 5b all-K laws | OPEN (no 6/7) |
