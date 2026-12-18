# ATLAS 1–506: the theorem and no-go atlas

*Build 501, brought to 506 by Build 507: entries III.7 and IV.3 now carry the six-bit closure (506) and the weight-24 half-tube closure (505). Forty results, five chapters. Each entry has four parts: the exact statement, its tag, the build that made it, and where to reproduce it. Every number quoted here is cross-checked against the build's own archived report by `v2release507/scripts/atlas_verify507.py`. Where a number is cheap to recompute, the checker recomputes it live too.*

**How to read the tags.**

- **PROVED** means a complete argument is in the report.
- **COMPUTER-ASSISTED** means an exact, exhaustive computation backs it. A finite search, an interval enclosure or a certificate tree all count.
- An entry can carry both tags: a proved reduction plus a computed finite part.
- Nothing MEASURED, HEURISTIC or CONDITIONAL made the forty. Those live in the build reports and the master briefs.

**What "top forty" means here.** I picked for reach, not for fame. Each entry either shuts a door for a whole class of tools, or it pins an exact constant or set that later builds stand on. Builds 1–277 come in only through what the 278+ campaign re-proved or re-checked. The archive's executable record starts at 278, so that's where every reproduction pointer starts too.

**The empty cell is untouched.** Nothing below proves either of the two aperiodic statements the whole campaign circles:

- no unbounded family of 2ⁿ in 𝒞₃ (the #406 question);
- every B₃,₂ relay from a positive integer is finite.

The atlas is a map of the walls around that cell, and of the ground we've already cleared.

---

## Chapter I. Decoupled no-go walls

These are theorems about *tools*. Each one says that a whole family of arguments can't reach the empty cell on its own, and why.

**I.1 The real-shadow overlap wall.** The two ±2 letter maps of the relay send [−2, 2] onto two overlapping halves whose union is the whole interval, because the contraction 8/9 is bigger than ½. So every real number has ±2 expansions, and **no real-interval argument can force an exit**. Every exit is 8-adic. Exit times follow (3/4)(1/4)^(k−1) exactly. The exit census below 2³⁰ (268,435,454 seeds) has 0 disagreements.
*Tag:* PROVED (wall) + COMPUTER-ASSISTED (census). *Origin:* 401. *Reproduce:* `twinexit401/build401.md`.

**I.2 The 3-adic countdown.** Every step loses exactly two 3s from any power-of-3 denominator. So an infinite positive relay exists in ℤ[1/3] if and only if it exists in ℤ (and likewise for ℤ[1/5] on B₅). All the randomness lives in one 2-adic kick bit per step. That's checked on 23,318 of 23,318 steps of the record holdout.
*Tag:* PROVED. *Origin:* 393. *Reproduce:* `nineadic393/build393.md`.

**I.3 Product-modulus surjectivity.** For even L, v₂(3^L − 1) = v₂(L) + 2, so 2⁹ divides it exactly when 128 | L. The product modulus is surjective onto the low {0, 1} trits, so **no congruence obstruction exists at any weight**.
*Tag:* PROVED. *Origin:* 394. *Reproduce:* `mixedmod394/build394.md`. The valuation law is recomputed live.

**I.4 Rational-cycle reduction.** A cycle's lap triple 3^U + (2^L − 3^U) = 2^L doesn't know whether the cycle exists. A rational cycle exists for every (L, U) with 2^L > 3^U, so everything a height oracle buys has to go through one unconditional size link:

> x_min < U·2^L/(3B), with B = 2^L − 3^U.

*Tag:* PROVED. *Origin:* 396. *Reproduce:* `cyclequal396/build396.md`.

**I.5 Window potentials are dead.** Take any machine with an exact halving seed 2^W·x ↦ x. A pure window potential is forced to satisfy Ψ(2^W x) = Ψ(x), and the seed then gives Ψ(x) < Ψ(x). They're also dead in every base that isn't a power of 2. In power-of-2 bases the nullity is (2^gcd(W,k) − 1)·B^(r−1).
*Tag:* PROVED. *Origin:* 312, 362. *Reproduce:* `carrymix312/build312.md`, `oddwrap362/build362.md`.

**I.6 The fiber-sum wall.** The hope was that the top-3-bit fiber sums of the age kernel D_j vanish. They don't, anywhere: 0 phases out of 175 per machine, for every age j ≤ 7. Ancient noise is shot noise and can't be cancelled by fibers.
*Tag:* COMPUTER-ASSISTED (exact). *Origin:* 416. *Reproduce:* `ancientspec416/scripts/verify416.py`.

**I.7 The zero sector is blind to every lens.** On the base-3 run-count equation, clock 18432 brings the lens primes 12289 and 147457 and kills 15 of the 16 sub-classes. The last one, a ≡ 0 mod E, is blind at every odd lens of every clock E. So **no residue sieve alone can finish it**.
*Tag:* PROVED (no-go). *Origin:* 451. *Reproduce:* `r5zero451/scripts/verify451.py`.

**I.8 Bundling buys a constant, never a base.** For every fixed bundle depth j, in both groupings, the grouped t-diagonal grows at exactly √288. So grouped pairing can't beat 0.89969 per trit.
*Tag:* PROVED. *Origin:* 406. *Reproduce:* `groupgram406/build406.md`.

---

## Chapter II. The counterfeit-twin gauntlet and the Key 1–6 seam hierarchy

The gauntlet is the set of lethal controls: machines that look like the empty cell but are known to be finite (C1, C3) or known to have eternal points (C2, C4). A key is only worth anything if it scores every control correctly.

**II.1 The carry tax separates all four controls (Key 2.0).** Here τ\* is the fewest input bits a positive start needs to survive m steps. It's 1 on C1 and TWIN98, 3m − 1 → ∞ on the ghost cylinders, and bounded on B₅ and 5x+1. Bounded tax ⟺ an eternal positive point. Key 1 scores 0/4, Key 2-naive 1/4, Key 2.0 4/4. B₃,₂'s τ\*₂₂ = 18 is exact over 4,194,304 branches.
*Tag:* PROVED + COMPUTER-ASSISTED. *Origin:* 400. *Reproduce:* `key2audit400/scripts/key2_scoreboard.py --verify`.

**II.2 The twisted operator ring fingerprints every relay (Key 2D).** Letters act as orthogonal partial injections in a free semigroup whose commutator never cancels. That's equally true on TWIN98, the 3/2 relay and B32P. The two-time carry cost scores 3/4, failing C2. Verifier 24/24.
*Tag:* PROVED. *Origin:* 410. *Reproduce:* `skewring410/build410.md`.

**II.3 The post-seam identity.** After the last input digit, every remaining step must be free:

> L − n = freerun(y_n) exactly.

*Tag:* PROVED. *Origin:* 418. *Reproduce:* `postseam418/scripts/verify418.py`.

**II.4 The sign-quadrant law (Lock 6).**

- Every periodic-word fixed point of an (e₃, e₇) relay lies in [−e_max, −e_min].
- (++) relays have no positive periodic orbit, and every orbit diverges at (9/8)^t.
- A negative offset e hands you the positive free fixed point −e.

The 30-relay sweep splits 30/30.
*Tag:* PROVED + COMPUTER-ASSISTED (sweep). *Origin:* 448, scored in 450. *Reproduce:* `signalign448/scripts/verify448.py`, `key5arena450/scripts/key5_arena.py --verify`.

**II.5 No eternal free run on an eventually periodic word, and the switch floor.** No positive integer free-runs forever on an eventually periodic word. A run with at most s switches forces y₀ + 9 ≥ (8/9)^(K−ℓ)·8^ℓ, with ℓ = ⌈K/(s+1)⌉. The free-run ladder is exact to K = 44, with m₄₄ = 377,116,958,760,730,747,068,258,043.
*Tag:* PROVED + COMPUTER-ASSISTED (ladder). *Origin:* 447. *Reproduce:* `freecarry447/scripts/verify447.py`.

**II.6 Word cost and the switch refund.**

- Every K-letter word owns exactly one class mod 2^(3K−1).
- Each class has a closed form, r_w = 9^−(K−1)·(3·8^(K−1) − C_w).
- At a switch, v₂(9^ℓ·u + (e′ − e)/4) = 3·(length of the next run). So one run's stop bit pays the next run's first zero, and every word costs exactly 3K − 1 bits.

*Tag:* PROVED. *Origin:* 475. *Reproduce:* `cofactor475/scripts/verify475.py`, and live in `key6milestone500/scripts/key6_arena.py`.

**II.7 F_K is a projected switch cube, and the ghosts sit at its corners.**

- F_K = {r₀ + Σ ε_j·D_j} with D_j = −(e₇ − e₃)·8^j·9^(−(j+1)).
- The overall min gap is exactly |e₇ − e₃|, and it's always achieved by the shadows of the two negative fixed points.

*Tag:* PROVED (cube) + COMPUTER-ASSISTED (gaps, K = 2..23). *Origin:* 479. *Reproduce:* `aperiodic479/scripts/verify479.py`.

**II.8 Key 6.0: the horizon-free factor, the ρ⁴ shot bound, and the honest score.**

- With the height H fixed, the ghost's 8-block factor is set by H alone, so the earlier contraction was a horizon artifact.
- The shot noise is at most kernel size over √N_d, where N_d = Z_d(ρ²)²/Z_d(ρ⁴).
- The seven-lock score stays strict 5/7, workshop 6/7. The referee runs 114/114.

*Tag:* PROVED (bookkeeping, shot bound, score) + COMPUTER-ASSISTED (tables). *Origin:* 476, 477, 500. *Reproduce:* `key6milestone500/scripts/key6_arena.py --verify`.

---

## Chapter III. Single-bit and multi-bit #406 theorems

The #406 question asks whether infinitely many powers of 2 (or short sums of them) have base-3 digits in {0, 1}. 𝒞₃ is the set of numbers whose base-3 digits are all 0 or 1.

**III.1 The weight floor.** Every 2ⁿ in 𝒞₃ with n > 8 has at least 52 ternary 1s. Weight 52 is closed: all 9,323 open cells of the L = 72 chain are certified.
*Tag:* COMPUTER-ASSISTED. *Origin:* 482, closing the chain 311 → 405 → 421 → 452. *Reproduce:* `fast108_482/scripts/verify482.py`.

**III.2 The co-weight ceilings.** wt₃(2ⁿ) ≤ D − 12 globally (the coverage walk is complete), and ≤ D − 44 off the 2⁸ shadow ray.
*Tag:* COMPUTER-ASSISTED. *Origin:* 399, 421. *Reproduce:* `shadowray399/scripts/verify_co399.py`, `floors50_421/scripts/verify421.py`.

**III.3 The shadow ray floor.** No power 2ⁿ with n > 8 on the 2⁸ shadow ray has fewer than 18 zeros below its top trit. That comes from the one-residue lemma on the moduli {72, 84, 96, 108, 120, 144}.
*Tag:* COMPUTER-ASSISTED. *Origin:* 483. *Reproduce:* `ray16_483/scripts/verify483.py`.

**III.4 The direct scan.** There's no 2ⁿ in 𝒞₃ with 8 < n ≤ 10¹¹. The record near-miss is n = 56,470,544,504.
*Tag:* COMPUTER-ASSISTED. *Origin:* 302 → 306. *Reproduce:* `baseswitch306/build306.md`.

**III.5 The weight-2 identity.** 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ holds for exactly the values 10, 12, 36, for all exponents.
*Tag:* PROVED. *Origin:* 320. *Reproduce:* `milestone320/build320.md`. A small search is replayed live.

**III.6 Three-bit and four-bit weight 3.**

- 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ holds for exactly 13, 37, 273.
- The four-bit version holds for exactly 39, 85, 325, 2433. Stage 1 of that proof covered 536,887,296 cells.

*Tag:* PROVED + COMPUTER-ASSISTED. *Origin:* 359, 391. *Reproduce:* `threebitw3_359/build359.md`, `fourbitw3_391/build391.md`. Both lists are replayed live in a box.

**III.7 Five-bit and six-bit weight 3.**

- Five bits: closed in all of ℕ⁸, with exactly 20 values. The largest is 65637 = 3¹⁰ + 3⁸ + 3³.
- Six bits: 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c is closed in all of ℕ⁹, with exactly the 22 census values. The largest is 4,785,157 = 2⁰ + 2² + 2¹⁰ + 2¹⁶ + 2¹⁹ + 2²² = 3⁰ + 3⁷ + 3¹⁴. The bottom bit is forced to 2⁰, the a = 0 branch is closed, and a ≥ 1 forces g, h ≤ 17. Then three stages: stage C (136 slices, 73.0 billion sieve cells) gives i ≤ 17, stage D (680 slices, 365.1 billion cells) gives j ≤ 17, and stage E (2,380 slices) is certified slice by slice with 0 open leaves. The only value with k ≥ 18 is 533,637. Every one of the 38/38 stragglers past the first modulus is the shadow of an exact small identity, such as 177,153 = 3 + 3 + 3¹¹.

*Tag:* PROVED + COMPUTER-ASSISTED. *Origin:* 425; 457 → 486 → 506. *Reproduce:* `multibit425/scripts/verify425.py`, `sixbitclose_506/scripts/verify506.py`.

**III.8 Run count R ≥ 4.** A counterexample 2ⁿ has at least four blocks of 1-trits.

- R = 1 is done by hand, R = 2 by the signed sieve.
- R = 3 is CLOSED by the coset lens: the all-ones ray is folded mod 432, and all 432 residues are dead.
- The run identity 2ⁿ⁺¹ + 1 = Σ3^(b_r) − Σ3^(a_r) is PROVED.

*Tag:* PROVED + COMPUTER-ASSISTED. *Origin:* 302, 313. *Reproduce:* `runthree313/scripts/verify_r3.py`.

---

## Chapter IV. 3/2 half-tube, width-resonance and renewal theorems

**IV.1 The half tube empties to 10¹⁸.** Every ξ ∈ [1, 10¹⁸) leaves the 3/2 half tube. The 192-bit exact engine has 0 overflow cells, and the decade-16 record is T_max = 137 at 9,850,069,454,682,037.
*Tag:* COMPUTER-ASSISTED. *Origin:* 334 → 360. *Reproduce:* `rationaltube360/build360.md`.

**IV.2 The closed drip and c_closed to 70 decimals.** The leftover drip is a three-letter local readout, so y(n) ∈ {0, 1, 2} for every n. That gives

> c_closed = 3.4591830565470626238955725952317445865307756763717119273187865211407961…

with two independent enclosures.
*Tag:* PROVED. *Origin:* 392. *Reproduce:* `closeddrip392/build392.md`.

**IV.3 The full K = 23 and K = 24 half-tube certificates.**

- K = 23: H_max(23) = 258 for 100% of N, over 4255 root tasks, with every newborn cell state on one chain (573,484,043 births at weight 19). Also, C(½) = 3/M in closed form.
- K = 24: H_max(24) = 275 for 100% of N. The 4,255 weight-8 roots split exactly into 493's 1,818 and 505's 2,437, and the glued tree holds 185,802,869,624 weight-24 integers, exactly the weight-24 children 464's tree predicts. One integer reaches 275 (`0 2 4 5 24 37 61 70 75 90 93 106 115 121 126 159 164 179 201 211 213 216 218 222`), and the runner-up is 267. R(24) ≈ 1.4802150489.

*Tag:* PROVED + COMPUTER-ASSISTED. *Origin:* 464; 493 → 505. *Reproduce:* `halfk23full_464/scripts/verify464.py`, `halfk24close_505/scripts/verify505.py`.

**IV.4 Resonance above ½.**

- Generic and mixed widths have closed = open at every depth.
- Pure-3 widths resonate through the top edge, and dyadic widths through the bottom edge.

The criterion is checked 146/146.
*Tag:* PROVED + COMPUTER-ASSISTED. *Origin:* 465. *Reproduce:* `resabovehalf_465/scripts/verify465.py`.

**IV.5 The width-phase ratio.** Closed ≠ open only at threshold widths, and c_closed/c_open = 62/27 − (2/9)·S₁₀₁(2/3).
*Tag:* PROVED. *Origin:* 439. *Reproduce:* `widthphase439/scripts/verify439.py`.

**IV.6 The renewal law.** On the B₃,₂ tube, ρ = λ(1 − g) and μ\* = q/p².
*Tag:* PROVED. *Origin:* 346. *Reproduce:* `tuberenewal346/build346.md`.

**IV.7 The tie tube is a coupon collector.** The escape time of the TWIN98 tie tube is exactly a 7-coupon collector, with mean 726/35. The maximum escape on [4, 10⁹] is 153.
*Tag:* PROVED (law) + COMPUTER-ASSISTED (max). *Origin:* 441. *Reproduce:* `softtree441/scripts/verify441.py`.

**IV.8 The mod-4 tank law and the minus-one law.** On the 9/8 machine, for every B ≥ 2, the counts mod 4 are exactly 2^(B−2) + (x_B + 1, −x_B, −x_B, x_B − 1), via the mirror z ↦ −14 − z. On the 9/8, 5/4 and 7/4 mirror machines there are exactly 2^(B−1) − 1 odd tanks at every B ≥ 2.
*Tag:* PROVED. *Origin:* 430, 467, 496. *Reproduce:* `parkfree467/scripts/verify467.py`, `reson98_496/scripts/verify496.py`.

---

## Chapter V. Rung 3a, swap-gap and {2,3}-unit decomposition theorems

**V.1 The proved Rung 3a rate.**

- The character-sum rate over 𝒞_s is proved at 0.897791 per trit globally.
- Block equidistribution holds uniformly while g ≤ 0.10882·r.

*Tag:* PROVED (+ COMPUTER-ASSISTED interval sup). *Origin:* 301 → 339 → 369. *Reproduce:* `thetacouple369/scripts/ivcheck369.py`, `fibercancel339/scripts/ivcheck339.py`.

**V.2 The ridge ceiling is an eigenvalue.** 0.892762 = √(λ/4), where λ = 3.188092634(4) is the top eigenvalue of the ridge's two-branch operator, with cell-rigorous bracket [3.1880715, 3.1881137].
*Tag:* COMPUTER-ASSISTED. *Origin:* 458. *Reproduce:* `overlap458/scripts/verify458.py`. The square root is recomputed live.

**V.3 The swap lemma.** Two words one swap apart never share a residue. The resulting collision gap explains 92% of the "56-sigma" evenness.
*Tag:* PROVED (lemma). *Origin:* 428. *Reproduce:* `swapwalk428/scripts/verify428.py`.

**V.4 The swap gap d₀ ≥ 3.**

- Distance-2 collisions force |D| | 3 or |D| | m^α ± 2^β.
- No candidate appears on any of the 120 slices of 3x+1 and 5x+1.
- Extended exactly to every slice up to L = 5000, and by size on 45–80% of all slices forever.

*Tag:* PROVED + COMPUTER-ASSISTED. *Origin:* 466, 495. *Reproduce:* `swapgap466/scripts/verify466.py`, `allLgap495/scripts/verify495.py`.

**V.5 The unconditional {2,3}-unit rate.** The fewest {2,3}-units summing to 2ⁿ satisfies w(n) ≤ (1 + o(1))·n/log₂log₂n for every n. The only arithmetic input is |2^p − 3^q| ≥ 1.
*Tag:* PROVED. *Origin:* 398. *Reproduce:* `exactdbns398/build398.md`.

**V.6 The gap theorem.** For the largest circular gap, N·g < r + 2. So a greedy step removes φ ≥ log₂m − log₂(a_(k+1) + 2) − 0.136 bits. With the certified partial quotients this gives φ ≥ log₂m − 16.00 out to about 10¹³⁰⁰⁰ bits.
*Tag:* PROVED + COMPUTER-ASSISTED. *Origin:* 461. *Reproduce:* `dbns64close_461/scripts/verify461.py`.

**V.7 Exact minima to n = 64, brackets to n = 84.** w_min(2ⁿ) is exact for every n = 64 and below, with w_min(2⁶³) = w_min(2⁶⁴) = 10. Also w_min(2ⁿ) ≥ 9 for every n = 65..84.
*Tag:* COMPUTER-ASSISTED. *Origin:* 442 → 461 → 490. *Reproduce:* `dbnsdip490/scripts/verify490.py`.

**V.8 The log oracle.** 25,384 partial quotients of log₂3 are certified. The largest is a₂₁₁₅₀ = 59,599, and the cycle-length constant is C₀ ≥ 13,044.40.
*Tag:* COMPUTER-ASSISTED. *Origin:* 460. *Reproduce:* `logoracle460/scripts/verify460.py`.

---

## One table

| # | short name | tag | build |
|---|---|---|---|
| I.1 | real-shadow overlap wall | PROVED + C-A | 401 |
| I.2 | 3-adic countdown | PROVED | 393 |
| I.3 | product-modulus surjectivity | PROVED | 394 |
| I.4 | rational-cycle reduction | PROVED | 396 |
| I.5 | window potentials dead | PROVED | 312, 362 |
| I.6 | fiber-sum wall | C-A | 416 |
| I.7 | zero-sector blindness | PROVED | 451 |
| I.8 | √288 bundling | PROVED | 406 |
| II.1 | Key 2.0 carry tax 4/4 | PROVED + C-A | 400 |
| II.2 | Key 2D 3/4 | PROVED | 410 |
| II.3 | post-seam identity | PROVED | 418 |
| II.4 | sign-quadrant law | PROVED + C-A | 448 |
| II.5 | periodic-word theorem, m₄₄ | PROVED + C-A | 447 |
| II.6 | word cost 3K − 1, switch refund | PROVED | 475 |
| II.7 | projected switch cube | PROVED + C-A | 479 |
| II.8 | Key 6.0 | PROVED + C-A | 476, 477, 500 |
| III.1 | weight floor 52 | C-A | 482 |
| III.2 | co-weight D − 12, D − 44 | C-A | 399, 421 |
| III.3 | shadow ray ≥ 18 | C-A | 483 |
| III.4 | direct scan to 10¹¹ | C-A | 306 |
| III.5 | weight-2 identity | PROVED | 320 |
| III.6 | three-, four-bit weight 3 | PROVED + C-A | 359, 391 |
| III.7 | five- and six-bit weight 3 | PROVED + C-A | 425, 506 |
| III.8 | run count R ≥ 4 | PROVED + C-A | 313 |
| IV.1 | half tube to 10¹⁸ | C-A | 360 |
| IV.2 | c_closed to 70 decimals | PROVED | 392 |
| IV.3 | H_max(23) = 258, H_max(24) = 275 | PROVED + C-A | 464, 505 |
| IV.4 | resonance above ½ | PROVED + C-A | 465 |
| IV.5 | width-phase ratio | PROVED | 439 |
| IV.6 | renewal law | PROVED | 346 |
| IV.7 | 7-coupon tie tube | PROVED + C-A | 441 |
| IV.8 | mod-4 and minus-one tank laws | PROVED | 467, 496 |
| V.1 | Rung 3a 0.897791 | PROVED | 369 |
| V.2 | ridge eigenvalue | C-A | 458 |
| V.3 | swap lemma | PROVED | 428 |
| V.4 | swap gap d₀ ≥ 3 | PROVED + C-A | 466, 495 |
| V.5 | n/log log n rate | PROVED | 398 |
| V.6 | gap theorem | PROVED + C-A | 461 |
| V.7 | w_min exact to 64, ≥ 9 to 84 | C-A | 461, 490 |
| V.8 | log oracle, C₀ | C-A | 460 |

(C-A = COMPUTER-ASSISTED.)

## Reproducing the atlas

```
python3 -I -B v2release507/scripts/atlas_verify507.py      # writes v2release507/raw/atlas_verify.txt
```

The checker parses this file for the 40 entries. It confirms each entry has a statement, a tag from the allowed list, an origin and a pointer, and that every pointer exists in the archive. It confirms each pinned constant appears both here and in the origin build's own report. It replays the cheap ones live (the weight-3 identities in a box, the six-bit census, the weight-24 champion's walk, the valuation law, the eigenvalue root, the 8/9 overlap, m₄₄'s free run, the five-bit maximum). And it runs the name scan.
