# ATLAS 1–629: the theorem and no-go atlas, version 2.4

*Build 630. Every entry of version 2.3 (Chapters I–V) carried word for word, plus 19 new ones from Builds 601–630, in the same five chapters; the freshness table and the one table extended; and the Chapter VI sentences that 601–629 moved rewritten. Each entry has four parts: the exact statement, its tag, the build that made it, and where to reproduce it.*

**How to read the tags.**

- **PROVED** means a complete argument is in the report.
- **COMPUTER-ASSISTED** means an exact, exhaustive computation backs it. A finite search, an interval enclosure or a certificate tree all count.
- An entry can carry both tags: a proved reduction plus a computed finite part.
- Nothing MEASURED, HEURISTIC or CONDITIONAL made the fifty. Those live in the build reports and the master briefs.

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

**I.9 The fourth-moment identity of the trit sums.** For every α and every start A0, the fourth moment of the level-k trit sums is exact: Σ_t |G_t|⁴ = 3^(k−1)6^(k−1). So the flat-line ratio is pinned, FL/√2^(k−1) = κ_j 2^(−j)/12, and κ_j² is bounded by the t-averaged fourth moment, because a mean squared never beats the mean of the squares. The eighth moment then has a single unknown, its off-diagonal part.
*Tag:* PROVED. *Origin:* 530. *Reproduce:* `eighthmoment530/build530.md`.

**I.10 The compression threshold.** Along a relay record of length M, the three-place product 9(8/9)^M · 8^(−M) · 9^(M−1) = 1 exactly. So an eternal positive run is ruled out as soon as the denominators compress by more than δ* = 1 − log 8/log 9, and the lemma says nothing below that threshold. The records sit at δ ≈ 0.5, paid for by N ≈ 4^K. This is a wall in the I.x sense: **no counting argument on denominators alone reaches the empty cell from below δ*.**
*Tag:* PROVED. *Origin:* 515. *Reproduce:* `cubecomplexity515/build515.md`.

---

## Chapter II. The counterfeit-twin gauntlet and the Key 1–7 seam hierarchy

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

**II.9 The carry identity: the octal certifier and the forward free run are one machine.** On B₃,₂, with S_t the running cube sum and r the target, the carry after t octal digits is c_t = (S_t − r)/8^t = −9^(−t)(y_t + 5). So the gates of the bottom-to-top carry automaton are exactly the free steps, and the forced switch is exactly the letter. The prefix map is a bijection onto the 2^m integers below 8^m with m free steps. Every positive y < 2^108 coasts at most 55 free steps.
*Tag:* PROVED (identity, bijection) + COMPUTER-ASSISTED (the 2^108 certificate). *Origin:* 510, 519. *Reproduce:* `hypercarry510/build510.md`, `relaysweep519/build519.md`.

**II.10 Key 6.1 and Key 7.0: the honest score, unchanged and sharper.** Key 6.1's referee runs 150/150 checks and Key 7.0's runs 193/193, each in under 1.5 s of CPU. Both score strict 5/7, workshop 6/7. Seven more builds' theorems were bolted on as live checks, including the calendar period, the drain theorem and the exact relay tax τ_86 = 53 (UNSAT(86,52) with a SAT witness at 53). The two open sentences, Lock 5a and Lock 5b, are now one question up to depth-uniformity.
*Tag:* COMPUTER-ASSISTED (referees, certificates) + PROVED (the score rule). *Origin:* 513, 516, 521. *Reproduce:* `key61arena513/build513.md`, `tau86close_516/build516.md`, `key7arena521/build521.md`.

**II.11 The zero-sum calendar holds for every j ≥ 2.** Move the cell and the phase together: Φ_β(u, h) = (u − c₀·2^β, h + 2^β) with c₀ = (3 − u) mod 4. Sibling 0's start doesn't move, and sibling 1's moves by 2^(β+2). With β = 3j − 1 the pair gives D^(2) + D^(2)∘Φ = 2D^(1); with β = 3j − 2 it gives D^(1) + D^(1)∘Φ = 0, pair by pair. Both shifts keep the phase at 1 mod 8 only when β ≥ 3, which is j ≥ 2, so the age-j calendar sums to zero over every full period for b = 1..5 on B₃,₂, B₅,₂ and B32P. j = 1 is the lone exception (±800): it has no legal partner phase. The same build carried the exact free-run ladder to K = 72 on a 256-bit join: m₇₁ = m₇₂ = 8,449,389,247,459,291,323,266,991,217,345,804,193,846,807, and m₇₃ > 2^148.
*Tag:* PROVED (bijection, both identities) + COMPUTER-ASSISTED (51,130,368 exhaustive pairs; the ladder). *Origin:* 544. *Reproduce:* `calendarzero544/scripts/verify544.py`.


**II.12 The τ ladder steps to 55.** τ_87 = τ_88 = 54 and **τ_89 = 55**: no weight-54 path of the B₃,₂ relay tree survives 89 levels (all 262,136 depth-18 cones exhausted, 399,472,527,788 nodes, stitched from two runs), and a weight-55 word of length 89 does. Because a prefix of a survivor survives, **τ_d* ≥ 55 for every d ≥ 89**. Independently, no positive start of binary weight ≤ 46 free-runs more than 75 steps, which re-derives τ_68..τ_75 by a second algorithm.
*Tag:* COMPUTER-ASSISTED (+ PROVED monotonicity). *Origin:* 564, 565, 574, 591. *Reproduce:* `tau95final591/scripts/verify591.py`, `desert45_574/scripts/verify574.py`.

**II.13 The free-run ladder to m₈₃.** Every start y < 2^167 with free run ≥ 68 is listed (2,147,462,591 of them). The ladder gains m₈₁ (log₂ 162.658), m₈₂ (log₂ 165.136) and m₈₃ = 117598356414881206494106421505722877262546725046263 (log₂ 166.330), and m₈₄ > 2^167. On the universal ceiling, C(54) = 80, C(55) = 81, and R_max = 26 at both shells.
*Tag:* COMPUTER-ASSISTED. *Origin:* 560, 570, 571. *Reproduce:* `mitm84_571/scripts/verify571.py`.

**II.14 The block-jump survival law.** In u_i = (q_i + s_i)/8 the block jump is a clean 2-adic map. A closed block of length L costs exactly 8^(−L), so the block costs sum to 1/7 and 6/7 of survivors die at every switch, with block lengths independent from switch to switch. One real number β fixes every block integer by rounding, and survival is the statement that each rounded integer passes its 2-adic gate (1,548 blocks, 1,469 gates on the records K = 2..80, 0 failures).
*Tag:* PROVED (+ audited). *Origin:* 561, 564. *Reproduce:* `blockjump561/scripts/verify561.py`, `realblock564/scripts/verify564.py`.

**II.15 The switch register and the collision operator.** The bottom of the base-9 carry is a 9-adic number in closed form, B_(s+1) mod 9^k = Σ_(t=1..k) e_(s+1−t)·9^(t−1)·8^(−t). Two weighted copies run through the borrow wave agree on a column with an excess chance equal to that column's character energy, and one uniform base-9 digit kills every mod-8 character by exactly 1/9.
*Tag:* PROVED. *Origin:* 566, 567. *Reproduce:* `switchreg566/scripts/verify566.py`, `borrowwave567/scripts/verify567.py`.

**II.16 Key 7.2 and the seam weld.** One self-contained auditor re-derives the load-bearing facts of 552..591 in exact arithmetic (34 PASS, 0 FAIL), and the Key 7.2 referee keeps all 222 Key 7.1 checks and adds 66 more (full mode), with four planted faults that it must catch. Score unchanged: strict 5/7, workshop 6/7.
*Tag:* COMPUTER-ASSISTED. *Origin:* 592, 593. *Reproduce:* `seamweld592/scripts/verify592.py`, `key72arena593/scripts/key72_arena.py --verify --full`.


**II.17 The s0-stratified corner law.** Split the nonzero corners of depth d by the step s0 of their first switch. With x = 16/49 the B₃,₂ step factors are exactly max 1 + x = 65/49 and min x²(1 + x) = 16640/117649. The full top-state energy E_d = 8·Σ_q P(q)² − 1 never exceeds the mixture bound Σ share(s0)·E(s0) (convexity of Σ P²), and the share of corners whose first switch comes in the last L0 steps is at most an explicit constant times (x³/min step)^d. Both are checked in exact fractions on every row d = 2..37 for B₃,₂ and its twin.
*Tag:* PROVED (convex bound, tail bound) + COMPUTER-ASSISTED (rows to d = 37). *Origin:* 595. *Reproduce:* `borrowweld595/scripts/verify595.py`.

**II.18 Key 7.3 and the clean gate over 416..599.** The Key 7.3 referee keeps every Key 7.2 check and adds layer 8 for 593..599 (corner law, off-ray kill, hot-leaf cover, nine-unit ledgers, τ₉₀ checkpoint, K = 25 coverage, eighth moment), with four planted faults it must catch. The clean gate runs every per-build verifier 416..599 on a scratch copy bound over the archive inside a private mount namespace and leaves 0 bytes and 0 timestamps changed. Score unchanged: strict 5/7, workshop 6/7.
*Tag:* COMPUTER-ASSISTED. *Origin:* 600. *Reproduce:* `milestone600/scripts/key73_arena.py --verify --full`, `milestone600/scripts/clean_gate600.py`.


**II.19 τ₉₀ = τ₉₁ = 56.** All 262,137 depth-18 cones of the (90, 55) search are exhausted with no cost-55 path, so τ₉₀ ≥ 56, and big-integer-checked witnesses of weight 56 survive 90 and 91 levels. So τ₉₀ = 56, τ₉₁ = 56, and τ_d\* ≥ 56 for every d ≥ 90.
*Tag:* COMPUTER-ASSISTED (per-cone certificates + exact witnesses). *Origin:* 591, 599, 602. *Reproduce:* `tau90close602/scripts/verify602.py`.

**II.20 The free-run plateau cracks at shell 56.** The start y = 324870967240229926118287643148236746999934385620759 (log₂ 167.796) free-runs exactly 85 steps: its walk stays in the y ≡ 3 mod 4 lane for 85 steps and leaves on the 86th. It sits in [2^165, 2^168), so R_max(56) ≥ 29, up from the flat 26 of shells 52..55; with 571's empty search below 2^167, 2^167 < m_84 ≤ m_85 ≤ y.
*Tag:* PROVED (exact walk of the witness) + COMPUTER-ASSISTED (the 571 bracket). *Origin:* 571, 603. *Reproduce:* `mitm86_603/scripts/verify603.py`.

**II.21 The desert tree to weight 47.** The streaming bit-desert tree runs complete to binary weight 47 (30,158,117,856 nodes on the last level, no overflow, 574 reproduced shard by shard). No positive start of binary weight ≤ 47 free-runs more than 75 steps at any size, so τ\*_d ≥ 48 for every d ≥ 76, and the relay partition function's coefficients are read straight off the tree's level counts.
*Tag:* COMPUTER-ASSISTED. *Origin:* 574, 605. *Reproduce:* `desert48_605/scripts/verify605.py`.

**II.22 The proportional tail and the two-copy weld (Lock 5b side).** The share of corners whose first switch lands past θ·d dies exponentially for every θ > 0.61492 (one-step factors), sharpened to 0.54384 with five-step blocks on B₃,₂. The energy splits exactly as E_d = self + cross, and √E_d ≤ Σ share(s0)·√E(s0 | d) sits between E_d and 595's convex bound at every depth.
*Tag:* PROVED (+ exact tables d = 4..37). *Origin:* 595, 601. *Reproduce:* `twocopy601/scripts/verify601.py`.

**II.23 Aligned windows and the ghost-pair law (Lock 5a side).** The aligned-window count has one exact identity, in frequency and in pair form; pairs sharing ≥ m switches are invisible to both kernels; and the off-diagonal ghost term is exactly −2(1 − 8^(−m)) whenever 8^m ≤ g2(t), breaking at the very next m for every t = 3..14.
*Tag:* PROVED (+ exact check t = 3..14). *Origin:* 572, 573, 604. *Reproduce:* `gatecorr604/scripts/verify604.py`.

**II.24 The seam weld over 592..627.** One self-contained exact auditor re-derives the load-bearing facts of 592..627 in eleven sections (τ witnesses, the weight-54 chain, the seven-bit census, the K = 25 cover, decade 17, the unit ledgers, the lattice caps, the reach polynomials, the cycle slices, three-bit weight 4, every verifier and gate record), and catches faults planted in a scratch copy of the archive.
*Tag:* COMPUTER-ASSISTED. *Origin:* 628. *Reproduce:* `seamweld628/scripts/verify628.py`.

**II.25 Key 7.4 and the clean gate over 416..629.** The Key 7.4 referee keeps every Key 7.3 check and adds layer 9 for 601..628 (τ, weight 54, seven-bit, K = 25, lattice, reach, three-bit weight 4, every verifier and gate record), with four more planted faults. The clean gate re-runs every verifier 416..629 and every Key referee on a private copy of the archive and leaves the real tree untouched.
*Tag:* COMPUTER-ASSISTED. *Origin:* 629, 630. *Reproduce:* `key74arena629/scripts/key74_arena.py --verify --full`, `milestone630/scripts/clean_gate630.py`.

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

**III.7 Five-bit weight 3.** It's closed in all of ℕ⁸: there are exactly 20 values, and the largest is 65637 = 3¹⁰ + 3⁸ + 3³.
*Tag:* PROVED + COMPUTER-ASSISTED. *Origin:* 425. *Reproduce:* `multibit425/scripts/verify425.py`.

**III.8 Run count R ≥ 4.** A counterexample 2ⁿ has at least four blocks of 1-trits.

- R = 1 is done by hand, R = 2 by the signed sieve.
- R = 3 is CLOSED by the coset lens: the all-ones ray is folded mod 432, and all 432 residues are dead.
- The run identity 2ⁿ⁺¹ + 1 = Σ3^(b_r) − Σ3^(a_r) is PROVED.

*Tag:* PROVED + COMPUTER-ASSISTED. *Origin:* 302, 313. *Reproduce:* `runthree313/scripts/verify_r3.py`.

**III.9 Six-bit weight 3 is closed.** 1 + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c has exactly the 22 census values, across all of ℕ⁹. Stage C (136 slices), stage D (680 slices) and stage E (2,380 slices) all fall, so no free bit can reach 18.
*Tag:* PROVED (pins) + COMPUTER-ASSISTED (sieves). *Origin:* 506. *Reproduce:* `sixbitclose_506/build506.md`.

**III.10 Co-weight 12 is closed on every top leaf.** Co-weight 12 leaves j = 5..22 are dead, and the last leaf (4, [4]) is closed by a complete 12-node split tree with all 7 terminal nodes dead. So all 19 top leaves j = 4..22 are closed. Two planted co-weight-12 solutions survive in their own leaves, as they must.
*Tag:* COMPUTER-ASSISTED. *Origin:* 524. *Reproduce:* `coweight12c_524/build524.md`.

**III.11 Seven-bit weight 3: the a = 0 branch is closed, and stage A is empty.** With a = 0, the equation 1 + 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c has exactly the 18 census solutions across all of ℕ⁹. The largest is 531,523 = 1 + 3⁴ + 3¹². Every sieve state that got through the cheap locks was the shadow of an exact small identity, and all 640 of them died to the deep-2 primes while 8 planted identities lived. With a ≥ 1, prime 241 is welded into the sieve at no lift cost (2 and 3 have orders 24 and 120 mod 241, and both divide the state's clocks). It takes all 536,887,296 stage-A cells down to one state, and 7, another free tooth (orders 3 and 6), kills that one. So every solution with a ≥ 1 has f ≤ 17.
*Tag:* PROVED (pins, the free 241 tooth) + COMPUTER-ASSISTED (sieve, ghost killer, box). *Origin:* 550. *Reproduce:* `sevenbit_241_550/scripts/verify550.py`.

**III.12 Three-bit weight 4, stage A, is dead at K = 16.** In the stage-A shape 2^i + 2^j + 2^k = (3^a + 3^c) + (3^b + 3^d), with a, b odd, c, d even and exactly one odd bit, there is no solution with every trit exponent below 2¹⁶. The three-lens join (65537, 641, 6700417) over all 32,768 two-adic buckets leaves 1,944 survivors. Every one of them dies to the 480-wheel lenses 97·414721·23041, while all 30 genuine small identities pass those lenses.
*Tag:* COMPUTER-ASSISTED. *Origin:* 548. *Reproduce:* `threebitw4_close548/scripts/verify548.py`.


**III.13 Weight 54 on 9,500 cells.** wt₃(2ⁿ) ≥ 54 for every n > 8 in 9,500 of the 30,465 parent cells (522's 1,450, 549's 1,100, then 3,500 and 3,450). The two stubborn batches each came down to one cell whose L = 108 bound sat at 52, killed at L = 90 (c = 354,026) and at L = 120 over 160.5 billion lifts (c = 703,644).
*Tag:* COMPUTER-ASSISTED. *Origin:* 522, 549, 577, 578. *Reproduce:* `wt54batchB_578/scripts/verify578.py`.

**III.14 The hot leaf (3, [3]) is down to its spine.** Splitting from the root's children instead of searching the root, 13 sub-cones closed dead with exact certificates, and everything under (3, [3]) is dead except the one sub-cone (7, [3, 4]).
*Tag:* COMPUTER-ASSISTED. *Origin:* 575. *Reproduce:* `coweight12_575/scripts/verify575.py`.

**III.15 More weight-3 and weight-4 stages closed.** Seven-bit weight 3: stage B is dead, so with a ≥ 1 every solution has its two lowest free bits at 17 or below. Three-bit weight 4: below 2¹⁴ the shape equation has exactly 22 solutions, and stage B closes in the window K = 14. Eight-bit weight 3, the a = 0 branch: six solutions in the box, stages A and B dead.
*Tag:* COMPUTER-ASSISTED (+ PROVED reductions). *Origin:* 580, 581, 582. *Reproduce:* `sevenbitw3_581/scripts/verify581.py`, `threebitw4_580/scripts/verify580.py`, `eightbitw3_582/scripts/verify582.py`.

**III.16 Two-bit census and the seven-term reach.** No two-bit 2^i + 2^j of trit weight 8, 10 or 12 up to 2³⁰⁰⁰⁰⁰, and weight 13 is empty up to 2^(10⁸). The seven-power masked reach counts close in all ten rows, each a degree-7 polynomial in n, for every even n from its start.
*Tag:* COMPUTER-ASSISTED (+ PROVED carry machine). *Origin:* 583, 584. *Reproduce:* `twobitw13_583/scripts/verify583.py`, `nafreach7_584/scripts/verify584.py`.


**III.17 The off-ray ceiling reaches D − 45.** wt₃(2ⁿ) ≤ D − 45 for every n > 8 off the 2⁸ shadow ray. The lone 47 cell clears 48: all 132 classes of its L = 120 kill are dead, 278,694,268,908 lifts with 0 survivors and every bound ≥ 48. The other 175 off-ray cells, certified only at threshold 44 before, all come back with no survivors at threshold 45.
*Tag:* COMPUTER-ASSISTED. *Origin:* 421, 549, 576, 596. *Reproduce:* `offray7bit596/scripts/verify596.py`.

**III.18 Co-weight 12 is closed: wt₃(2ⁿ) ≤ D − 13 for every n > 8.** The co-weight 12 tree splits into the tail j ≥ 23 (453), the top leaves j = 4..22 (524) and the three hot leaves j = 1, 2, 3. Entered through their children, the hot leaves are covered by 27 dead sub-cones with nothing open: (3, [3]) by 16 (its spine (k, [3, 4]) snaps at k = 9), (2, [2]) by 6 (its spine (k, [2, 4]) snaps at k = 7), (1, [1]) by 5, every one killed by 6481 alone.
*Tag:* COMPUTER-ASSISTED. *Origin:* 453, 524, 575, 597. *Reproduce:* `coweight12spine597/scripts/verify597.py`.


**III.19 The off-ray ceiling reaches D − 46.** All 175 off-ray cells of `offray7bit596/raw/cells175.txt` end NO SURVIVORS at threshold 46 through 549's exact chain, and the lone 47 cell already clears 48. So wt₃(2ⁿ) ≤ D − 46 for every n > 8 off the 2⁸ shadow ray.
*Tag:* COMPUTER-ASSISTED. *Origin:* 596, 606, 607. *Reproduce:* `offray48_607/scripts/verify607.py`.

**III.20 Co-weight 13 is dead for every first zero j ≥ 5.** The tail j ≥ 24 falls 432 / 432 by the batching lemma at s = 13 (every relevant modulus has 3-clock dividing 36), the top leaves j = 14..23 fall 10 of 10, and leaves j = 5 … 13 fall in 609. Only leaves 1..4 stand between this and wt₃(2ⁿ) ≤ D − 14 on the shadow ray.
*Tag:* PROVED (batching lemma) + COMPUTER-ASSISTED. *Origin:* 608, 609. *Reproduce:* `coweight13tail608/scripts/verify608.py`, `coweight13hot609/scripts/verify609.py`.

**III.21 Weight 54 on 11,000 cells.** wt₃(2ⁿ) ≥ 54 for every n > 8 whose residue mod o₇₂ lies in one of 11,000 of the 30,465 parent cells: sorted parents 0..10,049 and 10,100..10,899, every batch cleared at L = 108 with nothing below 54. The stubborn batch 10,050..10,099 has 49 of its 392 L = 120 classes clean.
*Tag:* COMPUTER-ASSISTED. *Origin:* 522, 549, 577, 578, 610, 615, 626. *Reproduce:* `wt54batchE_626/scripts/verify626.py`.

**III.22 Seven-bit weight 3, stages C, D, E and F opened.** Two exact pins (mod 8 and mod 3) cut every slice; stage C slices 0..26 of 136 hold no solution with a ≥ 1; stage D slices 0 to 14 hold none; the bounded census splits its 57 solutions by stage; and in each of the 14 slices that hold a genuine stage E or F solution, the sieve plus teeth keep all 14 genuine stage E/F solutions and kill everything else.
*Tag:* PROVED (pins) + COMPUTER-ASSISTED. *Origin:* 611, 612, 613, 614. *Reproduce:* `sevenbitFclose_614/scripts/verify614.py`.

**III.23 Three-bit weight 4 off the o = 2 road.** By odd-trit count o, stage A is empty for o = 0, 1, 3, 4 by a mod 8 pin; outside a tiny box the o = 1 case is exactly 4 trits = 6 + 2^k, and o = 0, 3, 4 pin their smallest 2-exponent (exact residues mod 2¹²). The census with trit exponents below 160 has 13 / 6 / 63 / 20 / 9 solutions for o = 0..4, matching 580.
*Tag:* PROVED (mod 8 pin) + COMPUTER-ASSISTED. *Origin:* 580, 625. *Reproduce:* `threebitw4all625/scripts/verify625.py`.

**III.24 The eight-term reach.** All 11 reach polynomials for sums of eight powers of 2 (any parity, each odd count o, mod 3) are proved for every even n from their starts, with the mirror law o ↔ 8 − o; eight powers of 2 reach every residue mod 2¹⁶ + 1 = 65537.
*Tag:* PROVED (exact automaton count, computer-assisted). *Origin:* 584, 623. *Reproduce:* `nafreach8_623/scripts/verify623.py`.

---

## Chapter IV. 3/2 half-tube, width-resonance and renewal theorems

**IV.1 The half tube empties to 10¹⁸.** Every ξ ∈ [1, 10¹⁸) leaves the 3/2 half tube. The 192-bit exact engine has 0 overflow cells, and the decade-16 record is T_max = 137 at 9,850,069,454,682,037.
*Tag:* COMPUTER-ASSISTED. *Origin:* 334 → 360. *Reproduce:* `rationaltube360/build360.md`.

**IV.2 The closed drip and c_closed to 70 decimals.** The leftover drip is a three-letter local readout, so y(n) ∈ {0, 1, 2} for every n. That gives

> c_closed = 3.4591830565470626238955725952317445865307756763717119273187865211407961…

with two independent enclosures.
*Tag:* PROVED. *Origin:* 392. *Reproduce:* `closeddrip392/build392.md`.

**IV.3 The full K = 23 half-tube certificate.** H_max(23) = 258 for 100% of N: 4255 root tasks, with every newborn cell state on one chain (573,484,043 births at weight 19). Also, C(½) = 3/M in closed form.
*Tag:* COMPUTER-ASSISTED + PROVED (closed form). *Origin:* 464. *Reproduce:* `halfk23full_464/scripts/verify464.py`.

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

**IV.9 H_max(24) = 275.** Over every odd integer with exactly 24 binary ones, the half-tube walk dies at step 275 at the latest, and exactly one integer gets there. The glued tree has exactly 185,802,869,624 members at weight 24, which is 464's promised child count to the last integer.
*Tag:* PROVED (reduction) + COMPUTER-ASSISTED (exhaustive tree). *Origin:* 505. *Reproduce:* `halfk24close_505/build505.md`.

**IV.10 The exact fat-window density.** For the map r ↦ (3/2)(r − g), the density h = Σ(2/3)^t[y < r_t] is invariant. Its jumps sit exactly on g's 1-remainders 3/2, 9/8, 729/512, …, and there are infinitely many, all distinct. No two-piece constant density is invariant, because the cut at 729/512 breaks it.
*Tag:* PROVED. *Origin:* 532. *Reproduce:* `fatwindow532/build532.md`.


**IV.11 The weight-25 tree is 36.1657% dug.** With 505's exact engine, 201,590,522,396 of the 557,408,600,212 weight-25 integers are walked, and their exact maximum is the incumbent 279. A checkpoint lists the 2,645 roots left.
*Tag:* COMPUTER-ASSISTED. *Origin:* 536, 587. *Reproduce:* `halftubeK25_587/scripts/verify587.py`.

**IV.12 The half tube's mirror twin and the staircase defect.** The negative tube is clean on decades 1–16, and a positive slice [10¹⁸, 1.1·10¹⁸) tops out at 135. The staircase density obeys an exact finite-horizon defect law, P h_T − h_T = (2/3)^(T+1)([y < r_(T+1)] − (2/3) r_(T+1)).
*Tag:* PROVED (defect law) + COMPUTER-ASSISTED (sweeps). *Origin:* 588. *Reproduce:* `halftubedec18_588/scripts/verify588.py`.


**IV.13 The weight-25 tree is 51.1333% dug.** 637 more of the 2,645 checkpointed roots are walked with 587's engine, unchanged: 83,430,962,975 more weight-25 integers, so 285,021,485,371 of the 557,408,600,212 are walked, and their exact maximum is still the incumbent 279. The 2,008 roots left are listed for the next resume.
*Tag:* COMPUTER-ASSISTED. *Origin:* 536, 587, 599. *Reproduce:* `tau90halftube599/scripts/verify599.py`.


**IV.14 H_max(25) = 279.** Every one of the 557,408,600,212 odd integers of binary weight 25 is walked through the half tube, across 4,255 roots (536, 587, 599, 616, 617, 618) whose union is checked once, with no root twice. The maximum is exactly 279, at the champion bits 0 2 4 5 24 37 61 70 75 90 93 106 115 121 126 159 164 179 201 211 213 216 218 222 273.
*Tag:* COMPUTER-ASSISTED (complete exact walk). *Origin:* 536, 587, 599, 616, 617, 618. *Reproduce:* `halftubeK25_close618/scripts/verify618.py`.

**IV.15 The mirror tube, a third of decade 17.** Every ξ ∈ [−4·10¹⁶, −10¹⁶) leaves the negative half tube, with 0 overflow over 3·10¹⁶ cells; the record is 133 steps at cell 25,161,129,681,864,775, against 124 in decade 16, re-walked in exact Fractions.
*Tag:* COMPUTER-ASSISTED. *Origin:* 588, 619. *Reproduce:* `mirror17_619/scripts/verify619.py`.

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

**V.9 The double valuation pin, and the swap gap to L = 25,000.** Any close-strip hit m^a + s·2^b = k·D is m^a·(1 + k·m^(U−a)) = 2^b·(k·2^(L−b) − s), with k odd, v₂(1 + k·m^(U−a)) = b and v_m(k·2^(L−b) − s) = a. For |k| = 1 that forces |D| ≤ mL + 8U. The strip sweep by odd k then clears every floor/ceil slice 9 ≤ L ≤ 25,000 for m = 3, 5, 7, so d₀ ≥ 3 holds there.
*Tag:* PROVED (pins) + COMPUTER-ASSISTED (sweep). *Origin:* 535. *Reproduce:* `stripswap535/build535.md`.

**V.10 The unique landing.** Landings on gate pairs come only from seeds 2^a3^b. Among the 185,757 gate pairs with N ≤ 80,000, the landing (306, 485) is the only non-trivial one with eps < 0.0046 for any positive integer.
*Tag:* PROVED + COMPUTER-ASSISTED. *Origin:* 533. *Reproduce:* `nextladders533/build533.md`.

**V.11 Rung 3a at 0.8927645 for every primitive h.** Add s·3^r to a point of the window [−1, 0]: the first r steps of the ridge recursion only read positions mod 3, so the path weights are the window's own and the shift surfaces as a plain integer s at the bottom. That unrolling closes the last lattice sliver: F_(d+1)(θ; u) ≤ 0.909686·λ₊^(d+1) there for every d ≥ 10, so every depth group sits under 0.970415·λ₊^(d+1), and the chain gives M_s(h) ≤ 2.5705·(λ₊/4)^⌊s/2⌋. That is 0.8927645 per trit for 100% of primitive h, with no cutoff.
*Tag:* PROVED (unrolling, chain) + COMPUTER-ASSISTED (rigorous cells). *Origin:* 545. *Reproduce:* `rung3aclose545/scripts/verify545.py`.

**V.12 The dip at n = 70.** Nine units 2^a·3^b can't sum to 2^69 − 1: the search walked or soundly cut every branch (45.2 billion nodes, 137 first terms). So w_min(2^69) = 11 exactly, and with the nine-unit witness at 70, w_min(2^70) = 10. The minimum goes down as n goes up. Eight units are refuted at n = 65, 66, 67, 68, 70, 72, so w_min = 10 exactly at all six.
*Tag:* COMPUTER-ASSISTED. *Origin:* 547. *Reproduce:* `dip70_72_547/scripts/verify547.py`.


**V.13 The second certified dip, and n = 73.** Nine units can't make 2^71 − 1 (REFUTED twice, the second time in one shot over 67,772,318,132 nodes), so w_min(2^71) = 11 and 71 → 72 is a second certified dip. Nine units can't make 2^73 − 1 either, so w_min(2^73) = 11.
*Tag:* COMPUTER-ASSISTED. *Origin:* 585, 586. *Reproduce:* `unitmin71_585/scripts/verify585.py`, `unitmin75_586/scripts/verify586.py`.

**V.14 The sixth moment of the rung-3a product.** The sixth-moment class sum is 3^(k−1)(a_k − b_k), with (a, b) → (20a + 30b, a + 6b) from (1, 0), so a_(k+1) = 26a_k − 90a_(k−1) and a_k = [(7 + √79)(13 + √79)^(k−1) + (√79 − 7)(13 − √79)^(k−1)]/(2√79). a_11 = 22,559,547,424,480.
*Tag:* PROVED (+ exact check to k = 11). *Origin:* 590. *Reproduce:* `rung3amoment590/scripts/verify590.py`.

**V.15 Cycles, the swap gap and the soft landing, pushed.** The swap-gap strip is clean to L = 40,000. Cycle slices at L = 61..63 hold no primitive cycle. (306, 485) is still the unique landing below 0.0046 for N ≤ 130,000. The B₃,₂ cone is exact at B = 68, with Tmax(68) = 61 at 61,454,877,920,834,717,463.
*Tag:* COMPUTER-ASSISTED. *Origin:* 589. *Reproduce:* `cyclesL64_589/scripts/verify589.py`.


**V.16 No third dip: w_min(2⁷⁴) = w_min(2⁷⁵) = w_min(2⁷⁶) = 11.** Nine units 2^a·3^b never sum to 2ⁿ − 1 at n = 74, 75, 76: every first term (147, 149 and 151 of them) is dug to the bottom, across ledgers resumed from 586. Ten units do (586's witnesses, re-summed).
*Tag:* COMPUTER-ASSISTED. *Origin:* 586, 598. *Reproduce:* `unitdip76_598/scripts/verify598.py`.

**V.17 The eighth moment in closed form.** The carry machine's eighth-moment step is (a, b) → (70a + 112b, 8a + 29b) from (1, 0), so a_(k+1) = 99·a_k − 1134·a_(k−1), the class sums obey C_(k+1) = 297·C_k − 10206·C_(k−1) with minimal order 2, and a_k = (1/2 + (41/1170)√65)·r₊^(k−1) + (1/2 − (41/1170)√65)·r₋^(k−1), r± = (99 ± 9√65)/2, exactly in Q(√65). The per-trit RMS ladder reads 2^(1/2), 6^(1/4), (13 + √79)^(1/6), r₊^(1/8) = 1.41421, 1.56508, 1.67251, 1.74451.
*Tag:* PROVED. *Origin:* 590, 600. *Reproduce:* `milestone600/scripts/octic600.py`.


**V.18 n = 78: w_min(2⁷⁸) is 10 or 11.** Eight units 2^a·3^b never sum to 2⁷⁸ − 1 (all 147 first terms, 2,570,278,795 nodes), and ten units do: 2⁷⁸ = 1 + 2¹³3⁴¹ + 2⁴³3¹⁸ + 3⁴¹ + 2³3³⁵ + 2²⁶3¹⁷ + 2²3²⁵ + 2²¹3¹³ + 2²⁶3² + 2⁵3¹¹ + 2³3³.
*Tag:* COMPUTER-ASSISTED (ledger) + PROVED (witness). *Origin:* 620. *Reproduce:* `unitdip78_620/scripts/verify620.py`.

**V.19 One carry machine for every even moment.** A single carry machine with carry invariant ⌊m/2⌋ and reachable range ⌊(m − 1)/2⌋ produces the class, total and zero-class sums of the 2m-th moment for every m from one vector-matrix product, and ρ(M^(2m))^(1/(2m)) → 2.
*Tag:* PROVED (+ exact recurrences for 2m = 10, 12, 14). *Origin:* 590, 600, 621. *Reproduce:* `allmoments621/scripts/verify621.py`.

**V.20 The lattice floor drops to 0.898210.** The m = 2 lattice piece is capped at 0.737 (from 0.9097), with m = 3, 4, 9 and ≥ 10 at 0.674, 0.652, 0.649 and 0.750; with 600's untouched m = 5..8 caps the assembled per-depth constant is κ(d) ≤ 0.898210 for every d ≥ 10.
*Tag:* COMPUTER-ASSISTED. *Origin:* 545, 600, 622. *Reproduce:* `rungalattice622/scripts/verify622.py`.

**V.21 No primitive cycle of length ≤ 64.** On every floor/ceil slice with L ≤ 64, 3x+1 and 5x+1 have no primitive cycle. The (5, 63, 28) slice and the four L = 64 slices ran through a widened engine that searches mod D/p for a prime p | D when |D| ≥ 2^63 and keeps exactly the words with D | N; the (5x+1, 64, 27) slice used p = 4,568,471.
*Tag:* PROVED (divisor route) + COMPUTER-ASSISTED. *Origin:* 535, 589, 624. *Reproduce:* `cyclesL66_624/scripts/verify624.py`.

---

## Freshness: which entries newer builds have overtaken

An entry stays in the atlas when a newer build extends it, because the older statement is still true. The `supersedes` column says which number to quote today.

| newer entry | supersedes | what changed |
|---|---|---|
| IV.9 (505) | IV.3 (464) | H_max(23) = 258 is still exact; the frontier moved to H_max(24) = 275. A weight-25 incumbent of 279 is known (536), but H_max(25) is OPEN |
| III.9 (506) | III.6, III.7 (359, 391, 425) | the weight-3 ladder now closes at six bits (22 values), on top of three, four and five bits |
| III.10 (524) | III.2 (399, 421) | the co-weight-11 ceiling of III.2 is joined by co-weight 12 closed on all 19 top leaves |
| II.10 (513, 521) | II.8 (476, 477, 500) | Key 6.0 is replaced as the live referee by Key 7.0 (193 checks); the score is unchanged at strict 5/7, workshop 6/7 |
| V.9 (535) | V.4 (466, 495) | the computer-checked range of d₀ ≥ 3 goes from L = 5000 to L = 25,000; the size-lemma half is unchanged |
| III.11 (550) | III.9 (506) | the weight-3 ladder reaches seven bits: the a = 0 branch closes at 18 values and stage A of the a ≥ 1 branch is empty |
| II.11 (544) | II.10 (513, 516, 521) | the calendar's period, a live check in Key 7.0, now has its zero sum PROVED for every j ≥ 2; the ladder runs to K = 72 |
| V.11 (545) | V.1 (339, 369) | the global Rung 3a rate drops from 0.897791 to 0.8927645 per trit, for 100% of primitive h |
| V.12 (547) | V.7 (461, 490) | w_min is exact at n = 65–70 and 72, with the certified dip 11 → 10 at 69 → 70 |
| V.13 (585, 586) | V.12 (547) | the third dip is closed: w_min(2^71) = 11, a second certified dip at 71 → 72, and w_min(2^73) = 11 |
| II.12 (591) | II.10 (516, 564) | the τ ladder steps from the 54 plateau to τ_89 = 55; the all-d floor is now 55 for d ≥ 89 |
| II.13 (571) | II.11 (544) | the free-run ladder runs to m₈₃, not 72 |
| II.16 (593) | II.10, II.11 (521, 551) | Key 7.2 replaces Key 7.1 as the live referee; the score is unchanged at strict 5/7, workshop 6/7 |
| IV.11 (587) | IV.9 (505, 536) | H_max(25) is still OPEN, but the dug share goes from 9.09% to 36.1657% with the max still 279 |
| V.15 (589) | V.9, V.10 (533, 535) | swap gap clean to L = 40,000; the (306, 485) landing is unique to N = 130,000 |
| II.18 (600) | II.16 (593) | Key 7.3 replaces Key 7.2 as the live referee; the score is unchanged at strict 5/7, workshop 6/7 |
| III.18 (597) | III.10, III.14 (524, 575) | co-weight 12 is closed on every leaf, so the global bound wt₃(2ⁿ) ≤ D − 13 is no longer OPEN |
| III.17 (596) | VI.10 of version 2.2 | the off-ray ceiling is D − 45, certified; 421 had certified its other 175 cells at threshold 44 only, so the earlier "below D − 47" reading was too generous |
| IV.13 (599) | IV.11 (587) | the dug share of the weight-25 tree goes from 36.1657% to 51.1333%, max still 279 |
| V.16 (598) | V.13 (586) | w_min is 11 at n = 74, 75, 76: no third dip in 73..76 |
| V.17 (600) | V.14 (590) | the moment ladder reaches the eighth moment, driven by (99 ± 9√65)/2 |
| II.19 (602) | II.12 (591), VI.12 of version 2.3 | τ₉₀ is no longer OPEN: τ₉₀ = τ₉₁ = 56 |
| II.20 (603) | II.13 (571) | the free-run ladder reaches 85; the flat R_max = 26 of shells 52..55 breaks at shell 56 |
| II.25 (630) | II.18 (600) | Key 7.4 replaces Key 7.3 as the live referee; the score is unchanged at strict 5/7, workshop 6/7 |
| III.19 (607) | III.17 (596) | the off-ray ceiling moves from D − 45 to D − 46 |
| III.20 (608, 609) | VI.9 of version 2.3 | co-weight 13 is dead for every first zero j ≥ 5; only leaves 1..4 remain |
| III.21 (626) | III.13 (578) | weight 54 is certified on 11,000 parent cells, up from 9,500 |
| III.22 (611..614) | III.15 (581), VI.7 of version 2.3 | stages C–F of seven-bit weight 3 are no longer "never run" |
| IV.14 (618) | IV.13 (599), VI.4 of version 2.3 | H_max(25) is closed at 279 |
| V.18 (620) | VI.11 of version 2.3 | n = 78 is searched: eight units dead, ten units reach, nine OPEN |
| V.20 (622) | VI.13 of version 2.3 | the per-depth constant drops from 0.909677 to 0.898210; the bottleneck moves to the m = 5..8 pieces |
| V.21 (624) | V.15 (589), VI.13 of version 2.3 | the (5, 63, 28) cycle slice is closed and L = 64 is done |

## Chapter VI. The standing open sentences

These are the sentences no entry above proves. Each is stated so a later build can close it or break it, and each names the cheapest next move.

**VI.1 The empty cell, part one.** No unbounded family of 2ⁿ lies in 𝒞₃ (the #406 question). OPEN.

**VI.2 The empty cell, part two.** Every B₃,₂ relay from a positive integer is finite. OPEN.

**VI.3 Lock 5a and Lock 5b.** The two half-locks of Key 7.0 are one question up to depth-uniformity: an infinite paid injection needs an eternal cell. OPEN. Next move: a depth-uniform injection constant.

**VI.4 H_max(26).** H_max(25) = 279 is closed (IV.14). The next rung, K = 26, has never been run. OPEN. Next move: the same root split and half-tube engine at weight 26.

**VI.5 The swap gap for every L.** d₀ ≥ 3 on every floor/ceil slice. The |k| = 1 case reduces to 2^L and m^U never agreeing to L − O(log L) leading bits; it is certified to L = 10⁶ (535). OPEN for all L.

**VI.6 The β₅ tail.** lim β₅ = 2 is CONDITIONAL on the word-pair bound staying under 0.8465·B(t) for t ≥ 32. It sits at 0.35–0.37 for every t ≤ 26 (538). Next move: W\* to j = 32, priced at about 3.5 hours on 4 threads.

**VI.7 Seven-bit weight 3.** The census has 57 solutions with trit exponents ≤ 60, 18 with a = 0 and 39 with a ≥ 1. The a = 0 branch is closed at its 18 (550). With a ≥ 1, stages A and B are dead (550, 581), stage C slices 0..26 of 136 and stage D slices 0..14 of 680 are dead (611, 612, 613), and the engine keeps every genuine stage E/F solution in its slice (614). Stage C slices 27..135, stage D slices 15..679, and the full E (2,380) and F (6,188) sweeps are OPEN; a closure has to list 57 values.

**VI.8 15x+1's fat foliage.** A one-step lineage chain on (Y mod 16, m^U mod 16) is supercritical for 15x+1 and explains about half its excess (538). The rest is OPEN, and the next test is a mod-32 state.

**VI.9 Co-weight 13's last four leaves.** Co-weight 13 is dead for every first zero j ≥ 5 (III.20). Leaves 1..4, including the hot frontier (5, [4]), (7, [4, 5]), (7, [4, 5, 7]) of leaf 4, are OPEN, and with them wt₃(2ⁿ) ≤ D − 14. Next move: the child-start split driver that closed co-weight 12's hot leaves.

**VI.10 Weight 54, and the off-ray ceiling.** wt₃(2ⁿ) ≥ 54 is certified on 11,000 of 30,465 parent cells (III.21); the rest, and the stubborn batch 10,050..10,099 (343 of 392 L = 120 classes), are OPEN. Off the shadow ray the ceiling is D − 46 (III.19); D − 48 waits on the 175 cells at threshold 48, about three times the threshold-46 cost. OPEN.

**VI.11 The dips past 76.** w_min(2ⁿ) = 11 at n = 73..76 (586, 598), and w_min(2⁷⁸) is 10 or 11 (V.18): nine units at n = 78 is the open question, priced at about 1.6·10¹¹ nodes. n = 77 has not been searched. OPEN.

**VI.12 τ₉₂.** τ₉₀ = τ₉₁ = 56 (II.19). Whether a weight-56 word survives 92 levels is OPEN: 12,883 of 262,140 cones of (92, 56) are finished with no witness (602, 627), well past cone ~6,200 where the 90 and 91 witnesses sat; the checkpoint `tau92surge627/raw/cones/cones_m92_K56.txt` resumes with `freecap627.c`.

**VI.13 The leftover sweeps.** Negative half-tube decade 17 slices 4..9 (ξ ∈ (−10¹⁷, −4·10¹⁶]) are OPEN (619). Cycle slices with L ≥ 65 need a 128-bit word mask (624). The lattice constant κ(d) ≤ 0.898210 is now set by 600's m = 5..8 caps; redoing them is the next move toward 0.75 (622). The entry-depth question of 595 stays OPEN: only a weighted entry can hold.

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
| I.9 | fourth-moment identity | PROVED | 530 |
| I.10 | compression threshold δ* | PROVED | 515 |
| II.1 | Key 2.0 carry tax 4/4 | PROVED + C-A | 400 |
| II.2 | Key 2D 3/4 | PROVED | 410 |
| II.3 | post-seam identity | PROVED | 418 |
| II.4 | sign-quadrant law | PROVED + C-A | 448 |
| II.5 | periodic-word theorem, m₄₄ | PROVED + C-A | 447 |
| II.6 | word cost 3K − 1, switch refund | PROVED | 475 |
| II.7 | projected switch cube | PROVED + C-A | 479 |
| II.8 | Key 6.0 | PROVED + C-A | 476, 477, 500 |
| II.9 | carry identity | PROVED + C-A | 510, 519 |
| II.10 | Key 6.1 / Key 7.0 | C-A + PROVED | 513, 516, 521 |
| II.11 | zero-sum calendar, every j ≥ 2 | PROVED + C-A | 544 |
| II.12 | τ_89 = 55, floor 55 | C-A + PROVED | 564, 565, 574, 591 |
| II.13 | free-run ladder to m₈₃ | C-A | 570, 571 |
| II.14 | block-jump survival law | PROVED | 561, 564 |
| II.15 | switch register, collision operator | PROVED | 566, 567 |
| II.16 | Key 7.2, seam weld | C-A | 592, 593 |
| II.17 | s0-stratified corner law | PROVED + C-A | 595 |
| II.18 | Key 7.3, clean gate 416..599 | C-A | 600 |
| II.19 | τ₉₀ = τ₉₁ = 56 | C-A | 591, 599, 602 |
| II.20 | free run 85, shell 56 cracks | PROVED + C-A | 571, 603 |
| II.21 | desert tree to weight 47 | C-A | 574, 605 |
| II.22 | proportional tail, two-copy weld | PROVED | 595, 601 |
| II.23 | aligned windows, ghost-pair law | PROVED | 572, 573, 604 |
| II.24 | seam weld 592..627 | C-A | 628 |
| II.25 | Key 7.4, clean gate 416..629 | C-A | 629, 630 |
| III.1 | weight floor 52 | C-A | 482 |
| III.2 | co-weight D − 12, D − 44 | C-A | 399, 421 |
| III.3 | shadow ray ≥ 18 | C-A | 483 |
| III.4 | direct scan to 10¹¹ | C-A | 306 |
| III.5 | weight-2 identity | PROVED | 320 |
| III.6 | three-, four-bit weight 3 | PROVED + C-A | 359, 391 |
| III.7 | five-bit weight 3 | PROVED + C-A | 425 |
| III.8 | run count R ≥ 4 | PROVED + C-A | 313 |
| III.9 | six-bit weight 3, 22 values | PROVED + C-A | 506 |
| III.10 | co-weight 12 closed | C-A | 524 |
| III.11 | seven-bit a = 0 branch, stage A | PROVED + C-A | 550 |
| III.12 | three-bit weight 4, K = 16 | C-A | 548 |
| III.13 | weight 54 on 9,500 cells | C-A | 522, 549, 577, 578 |
| III.14 | hot leaf down to (7, [3, 4]) | C-A | 575 |
| III.15 | weight-3 / weight-4 stages | C-A + PROVED | 580, 581, 582 |
| III.16 | two-bit census, seven-term reach | C-A + PROVED | 583, 584 |
| III.17 | off-ray ceiling D − 45 | C-A | 421, 549, 576, 596 |
| III.18 | co-weight 12 closed, D − 13 | C-A | 453, 524, 575, 597 |
| III.19 | off-ray ceiling D − 46 | C-A | 596, 606, 607 |
| III.20 | co-weight 13 dead for j ≥ 5 | PROVED + C-A | 608, 609 |
| III.21 | weight 54 on 11,000 cells | C-A | 610, 615, 626 |
| III.22 | seven-bit stages C–F opened | PROVED + C-A | 611..614 |
| III.23 | three-bit weight 4, mod 8 pin | PROVED + C-A | 580, 625 |
| III.24 | eight-term reach | PROVED | 584, 623 |
| IV.1 | half tube to 10¹⁸ | C-A | 360 |
| IV.2 | c_closed to 70 decimals | PROVED | 392 |
| IV.3 | H_max(23) = 258 | C-A + PROVED | 464 |
| IV.4 | resonance above ½ | PROVED + C-A | 465 |
| IV.5 | width-phase ratio | PROVED | 439 |
| IV.6 | renewal law | PROVED | 346 |
| IV.7 | 7-coupon tie tube | PROVED + C-A | 441 |
| IV.8 | mod-4 and minus-one tank laws | PROVED | 467, 496 |
| IV.9 | H_max(24) = 275 | PROVED + C-A | 505 |
| IV.10 | fat-window density | PROVED | 532 |
| IV.11 | weight-25 tree 36.1657% dug | C-A | 536, 587 |
| IV.12 | mirror tube, defect law | PROVED + C-A | 588 |
| IV.13 | weight-25 tree 51.1333% dug | C-A | 536, 587, 599 |
| IV.14 | H_max(25) = 279 | C-A | 536, 587, 599, 616..618 |
| IV.15 | mirror tube, decade 17 first third | C-A | 588, 619 |
| V.1 | Rung 3a 0.897791 | PROVED | 369 |
| V.2 | ridge eigenvalue | C-A | 458 |
| V.3 | swap lemma | PROVED | 428 |
| V.4 | swap gap d₀ ≥ 3 | PROVED + C-A | 466, 495 |
| V.5 | n/log log n rate | PROVED | 398 |
| V.6 | gap theorem | PROVED + C-A | 461 |
| V.7 | w_min exact to 64, ≥ 9 to 84 | C-A | 461, 490 |
| V.8 | log oracle, C₀ | C-A | 460 |
| V.9 | valuation pin, L ≤ 25,000 | PROVED + C-A | 535 |
| V.10 | unique landing (306, 485) | PROVED + C-A | 533 |
| V.11 | Rung 3a 0.8927645 | PROVED + C-A | 545 |
| V.12 | dip at n = 70 | C-A | 547 |
| V.13 | second dip, n = 71 and 73 | C-A | 585, 586 |
| V.14 | sixth moment, 13 ± √79 | PROVED | 590 |
| V.15 | cycles, swap gap, soft landing | C-A | 589 |
| V.16 | no third dip at 74..76 | C-A | 586, 598 |
| V.17 | eighth moment, (99 ± 9√65)/2 | PROVED | 590, 600 |
| V.18 | n = 78: w_min 10 or 11 | C-A + PROVED | 620 |
| V.19 | one carry machine, every moment | PROVED | 590, 600, 621 |
| V.20 | lattice floor 0.898210 | C-A | 545, 600, 622 |
| V.21 | no primitive cycle, L ≤ 64 | PROVED + C-A | 535, 589, 624 |

(C-A = COMPUTER-ASSISTED.)

## Reproducing the atlas

```
python3 -I -B milestone630/scripts/make_atlas630.py      # rebuilds this file from milestone600/ATLAS_1_599.md
python3 -I -B milestone630/scripts/verify630.py          # checks the atlas, the lootbox and the clean-gate record; writes milestone630/raw/verify.txt
```

The 630 verifier parses this file for every entry, the freshness table and Chapter VI. It confirms each entry has a statement, a tag from the allowed list, an origin and a pointer, and that every pointer exists in the archive. It confirms the version-2.1 text is carried word for word, and that each new entry's pinned numbers appear in its origin build's own report. It runs the name scan too.
