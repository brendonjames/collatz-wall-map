# Build 400: Key 2.0. Thinness is the wrong ruler; the carry tax is the right one

Folder: `key2audit400/` (`scripts/`, `raw/`, `KEY2_SPEC.md`, this file). Read-only dependencies: `skewspec356/` (ring definitions, controls), `frobmod366/` (TWIN98, the 227-bit champion seed), `twoshell344/`, `collatzjump345/`, `skewgibbs355/`, `floors368/` and `carryjump371/` (imported benchmarks), `harness294/`, `partypooper367/`.

## The short version

1. **Key 2-naive is dead on arrival, and it is worse than the brief thought (P0, PROVED + exhaustive to m = 20).**
   - B₃,₂ and B₅ do have the identical live count 2^m.
   - But B₅ lives in 4^m residues, not 8^m. Its measure is 2^(−m) and its dimension is 1/2, against B₃,₂'s 4^(−m) and 1/3. So the brief's "identical measure 4^(−m), dimension 1/3" is only half right.
   - B₅ is the **fatter** set, and B₅ is the one with positive cycles. If thinness scored anything, it would score in the wrong direction.
   - 3x+1 and 5x+1 have identical parity cylinders: a bijection mod 2^m for m ≤ 20, and h = Q₅⁻¹∘Q₃ keeps every 2-adic distance. Yet 5x+1 has the cycles 13 and 17.
   - Every ghost neighbourhood holds positive integers: −5 + 8^m·t relays ≥ m steps (m ≤ 20, t ≤ 50, 0 failures).
2. **Key 2.0's carry tax separates all four lethal controls (24/24 checks, 4.2 s, COMPUTER-ASSISTED / PROVED per item).**
   - τ* is 1 on C1, 1 on TWIN98 and 2 on the full 3/2 relay.
   - It is 3m − 1 → ∞ on the ghost cylinders (PROVED formula).
   - It is ≤ 3 on B₅ and ≤ 2 on 5x+1, in the cones that hold their cycles.
   - Key 1 separates 0/4, Key 2-naive 1/4, Key 2.0 4/4.
3. **The ghost branch is the heaviest branch.** At every depth 2 ≤ m ≤ 22, the two ghost cylinders carry the maximum weight 3m − 1 among all 2^m branches. The ghosts sit at the top of the tax scale, not at the bottom.
4. **B₃,₂'s tax climbs: τ_m* = 18 at m = 22**, exact over all 4,194,304 branches. The 227-bit champion caps τ₇₈* ≤ 48. A random-residue model says the slope should settle near 0.52 per step (HEURISTIC). It is 0.82 at m = 22 and 0.62 at the champion.
5. **Three corrections to the brief's premises:**
   - **(i) B₅ "pinned" survival.** 31's cycle uses a halving. In the pure B₅ relay, 31 → 39 → 49 → 62 dies at step 3, and the pure relay's tax climbs too (8 at m = 22). C4 lives in the full map's floor cone, not in the pinned relay.
   - **(ii) "τ* ≤ 3 on {7, 13, 17}" for 5x+1.** It is ≤ 2, via 17. Seed 7's eternity is OPEN; it is only checked to 20,000 steps.
   - **(iii) Theorem K2.1 is false as stated whenever the target has a trivial positive eternal point.** #406's n = 8 has shadows n = 8 + 2·3^(m−1) whose tax stays at 6 forever. The repaired theorem, K2.1 plus the trivial-shadow dichotomy K2.1′, is PROVED.

## P0. Falsifying Key 2-naive (`scripts/naive_key2_check.py` → `raw/P0_naive.txt`, 7 s)

**(a) Counts, measures, dimensions.** I enumerated the live classes of both pinned relays to depth 20 by exact lifting. The lift law is T^m(r + q^m j) = T^m(r) + p^m j, so every class has exactly one live child per letter. The counts are 2^m for both, m = 0..20.

| | ratio | live / total at depth m | measure | dimension |
|---|---|---|---|---|
| B₃,₂ | 9/8 | 2^m / 8^m | 4^(−m) | log 2 / log 8 = 1/3 |
| B₅ | 5/4 | 2^m / 4^m | 2^(−m) | log 2 / log 4 = 1/2 |

You can only make B₅ "look like" B₃,₂ by comparing counts. As sets, B₅ is fatter, and that fatter set is the one whose full map has positive cycles (31, 37, 61). A thinness key has nothing to grab on to.

**(b) 3x+1 against 5x+1.** The map x ↦ (parity of x_t)_{t<m} is a bijection ℤ/2^m → {0,1}^m for both maps. That was checked exhaustively at m = 8, 12, 16 and 20. So every parity cylinder has measure 2^(−m) in both systems. The conjugacy h = Q₅⁻¹∘Q₃, built mod 2^16, keeps |x − x′|₂ exactly on every tested pair, so it is an isometry. That is 348's conjugacy, re-run (h(13) = 15723 and h(17) = 65007 mod 2^16). The 5x+1 cycles [13, 33, 83, 208, 104, 52, 26] and [17, 43, 108, 54, 27, 68, 34] are invisible to anything measure-theoretic.

**(c) Ghosts.** −5 and −9 are relay fixed points, so they are points of the pinned set. −5 + 8^m t and −9 + 8^m t relay ≥ m steps for every m ≤ 20 and t ≤ 50. Every open ball around a ghost holds positive integers, so a purely topological key can't tell a ghost cylinder from any other.

## E1. Key 2.0 and the scoreboard (`scripts/key2_scoreboard.py --verify` → `raw/scoreboard_verify.txt`)

### The functional

τ_m(ω) = min{S₂(y₀) : y₀ ≥ 1 in the depth-m cylinder}. For the relays this is exactly S₂(r_m(ω)), with r_m the representative in [0, q^m): adding q^m·t only writes bits above, so it can never lower the weight (PROVED). The tax is non-decreasing along every branch (K2.0, PROVED), so τ_m* never goes down.

Why this is a *bi-ended* object:
- the past shadow η₋ says **where** the cylinder shrinks to (a ghost, or nowhere positive);
- the tax says **how much it costs** a positive integer to get in.

Ghosts are cheap to approach 2-adically and maximally expensive in bits. That is exactly the tension Key 1 and Key 2-naive couldn't see.

### The 24 checks

| id | system | what runs | result |
|---|---|---|---|
| S01 | C1 | 4^k base-4 digits ⊂ {0,1}, k ≤ 300 | τ* = 1 forever ✓ |
| S02 | C1 | 4:2 ring, 2 prefixes per length, n ≤ 16 | collapse ✓ |
| S03 | C2 TWIN98 | z ≥ 4 ⇒ (9z + d)/8 > z; z₀ = 4..5000 × 200 steps | all eternal (PROVED) ✓ |
| S04 | C2 TWIN98 | z₀ = 2^k, k = 2..60, 1000 steps | all 8 letters used, no tuning: τ* = 1 ✓ |
| S05 | C2 3/2 relay | odd u ≥ 3 stays odd ≥ 3; u₀ = 3 for 5000 steps | τ* = 2 exactly ✓ |
| S06 | C3 | S₂(8^m − 5) = 3m − 1, m ≤ 500 | PROVED ✓ |
| S07 | C3 | S₂(8^m − 9) = 3m − 1, 2 ≤ m ≤ 500 | PROVED ✓ |
| S08 | C3 | ghost branch = heaviest of 2^m, 2 ≤ m ≤ 22 | ✓ |
| S09 | C3 | −5 + 8^m t in the depth-m ghost cylinder, m ≤ 25 | ✓ |
| S10 | C4 B₅ | cycles [31, 39, 49, 62], [37, 47, 59, 74], [61, 77, 97, 122] | floor cone τ* ≤ 3 ✓ |
| S11 | C4 premise | pure relay: 31 → 39 → 49 → 62 dies; pure τ_m* to 8 | correction ✓ |
| S12 | C4 5x+1 | cycles 13, 17 (7 steps, 3 odd) | floor cone τ* ≤ 2 ✓ |
| S13 | C4 5x+1 | strict cone: 7 stays > 7 for 20,000 steps (3107 bits) | τ* ≤ 3 so far; 7's eternity OPEN |
| S14 | B₃,₂ | 8190 periodic words L ≤ 12 → rationals in [−9, −5] | trivial positive set empty ✓ |
| S15 | B₃,₂ | τ_m* non-decreasing, = 18 at m = 22 | ✓ |
| S16 | K2.1 | weight-≤ B closure; y < 2^66 with S₂ ≤ 3 die in ≤ 1 relay step | ✓ |
| S17 | K2.1′ | #406 shadows n = 8 + 2·3^(m−1): 2ⁿ ≡ 256 mod 3^m, S₃(n) = 6, m ≤ 200 | bounded trivial tax ✓ |
| S18 | #406 | no 8 < n ≤ 30,000 with 2ⁿ ∈ C₃ | ✓ (371's floor 46 imported) |
| S19 | #406 | live n-classes mod 2·3^(m−1): 2^(m−1), m ≤ 14 | same 2-child law ✓ |
| S20 | 3x+1 cone | x₀ < 2⁶⁰, S₂ ≤ 3 drop within 7 steps | 345 imported ✓ |
| S21 | half tube | 2^B rides B steps carry-free, B ≤ 60 | why odd cores ✓ |
| S22 | B₃,₂ cone | y₀ < 2⁶⁰, S₂ ≤ 3 drop within 2 steps | 344 imported ✓ |
| S23 | scoreboard | verdicts vs truth on C1–C4 | 4/4 ✓ |
| S24 | separation | Key 1 / naive / 2.0 | 0/4, 1/4, 4/4 |

**24/24 passed in 4.2 s.** The first run had three honest failures, all in the brief's framing or my first guesses, and all now fixed in the checks:
- S08: at m = 1 the l-branch 7 has weight 3 > 2, so "heaviest" starts at m = 2.
- S17: S₃(8 + 2·3^(m−1)) is 6 only from m = 3; at m = 1 and 2 it is 2 and 4.
- S19: the #406 live count is 2^(m−1), not 2^m. The class modulus is 2·3^(m−1), and the first trit is always a unit.

### Theorem K2.1, repaired

The brief's version: "a nontrivial eternal positive orbit exists ⇔ lim τ_m* < ∞".

- **(⇒) always holds.** An eternal y₀ sits in one cylinder at every depth.
- **(⇐) holds when the target is cylinder-closed and has no trivial positive eternal point (PROVED).** Take bounded-weight witnesses. Their bit sets have size ≤ B, so a subsequence converges in ℤ₂ to an integer y* ≥ 0 of weight ≤ B. The live set at each depth is closed, so y* is eternal, and y* ≠ 0 because 0 is not a relay residue. That covers the B₃,₂ pinned relay: all its periodic points are ≤ 0 (S14), so nothing trivial is positive.
- **(⇐) fails as stated when a trivial positive eternal point exists.** The limit y* can just be the trivial point. #406 is the clean example: n = 8 + 2·3^(m−1) agrees with 256 in the low m trits and pays only S₃ = 6. **K2.1′ (PROVED):** remove the trivial cylinders. Then bounded tax means either a nontrivial eternal point, or bounded-weight survivors peeling off the trivial point ever later. 371's shadow-ray analysis is exactly a study of that second branch.
- **On real-size targets (3x+1 cone, half tube) it needs odd cores.** 2^B survives B steps at weight 1 and converges to 0. That is why 355 measures s_min^odd and not the raw tax.

## E2. Where the carries are created (`scripts/e2_tax400.py` → `raw/E2_tax.txt`, `raw/E2_tax.json`, 20 s)

**Why TWIN98 pays 1 bit and B₃,₂ climbs (PROVED mechanism).** TWIN98 picks d_t ≡ −z_t mod 8 out of all eight letters, so *every* residue of z_t is legal. z₀ = 2^k just follows z ↦ ⌈9z/8⌉-type steps with whatever letter its residue asks for, and no bit of z₀ above bit 0 is ever constrained (S04: all eight letters show up along the 2^k orbits). Pinning d ∈ {−2, +2} kills 6 of the 8 letters. Then every step fixes 3 more low bits of y₀ up to a binary choice, and y₀ ≡ r_m(ω) mod 8^m is welded to a word of the relay. The ghost words L^m and l^m weld y₀ to the 2-adic expansions of −5 and −9, which are all ones at the top, so they cost 3m − 1. Every other word costs less, but still climbs.

**The table (all 2^m branches, exact):**

| m | B₃,₂ τ_m* | B₃,₂ mean S₂ (of 3m bits) | ghost branch | B₅ pure relay τ_m* | B₅ mean (of 2m bits) |
|---|---|---|---|---|---|
| 1 | 2 | 2.50 | 2 | 1 | 1.50 |
| 4 | 6 | 8.25 | 11 | 3 | 5.38 |
| 8 | 9 | 14.48 | 23 | 4 | 9.49 |
| 12 | 11 | 20.50 | 35 | 4 | 13.50 |
| 16 | 14 | 26.50 | 47 | 7 | 17.50 |
| 20 | 17 | 32.50 | 59 | 8 | 21.50 |
| 22 | **18** | 35.50 | 65 | **8** | 23.50 |

- The mean sits at exactly 3m/2 + 2.5 for B₃,₂ (and m + 1.5 for B₅) from m ≈ 12 on. The live residues are as random as can be, apart from a fixed low-bit bias.
- The **minimum** is the interesting number. It grows like a large-deviation tail. The random model has 2^m branches among 2^(3m) residues, so the cheapest should sit at the weight w where 2^m·2^(3m(H(w/3m) − 1)) ≈ 1, i.e. H(h) = 2/3, h = 0.1740. That predicts a slope of 0.522 per step (HEURISTIC). Measured: 18/22 = 0.82, and the champion gives 48/78 = 0.62 as an upper bound, so the slope is sliding toward the model.
- For B₅'s pure relay the same model gives 0.220. Measured: 8/22 = 0.36.

**Excess over the model.** At m = 22 the model's minimum would be 11.5, and the measured one is 18. Six and a half bits of "carry tax excess" is the finite-depth signature. Whether it stays positive, grows, or shrinks is a clean question for m ≤ 30 with a C walker (2^30 branches).

## Lethal controls and hygiene

| control | result |
|---|---|
| C1 base 4 / 4:2 | τ* = 1, collapse ✓ |
| C2 TWIN98 / full 3/2 relay | τ* = 1 / 2, eternal ✓ |
| C3 ghosts | τ = 3m − 1 → ∞, heaviest branch ✓ |
| C4 B₅ / 5x+1 | τ* ≤ 3 / ≤ 2 in the floor cone ✓; pure-relay premise corrected |
| `blindspot_harness.py --selftest` | SELFTEST PASSED ✓ |
| `namescan367.py` on both `.md` files and all scripts | NAME SCAN CLEAN ✓ |

## Status ledger

| claim | tag |
|---|---|
| Live counts 2^m for B₃,₂ and B₅; measures 4^(−m), 2^(−m); dimensions 1/3, 1/2 | PROVED (lift law) + exhaustive m ≤ 20 |
| Parity cylinders of 3x+1 and 5x+1 identical; isometric conjugacy | PROVED (348) + exhaustive m ≤ 20 |
| τ_m(ω) = S₂(r_m(ω)); τ monotone along branches | PROVED |
| Ghost tax 3m − 1 | PROVED |
| Ghost branch is the heaviest, 2 ≤ m ≤ 22 | COMPUTER-ASSISTED |
| K2.1 on cylinder-closed targets with empty trivial set | PROVED |
| K2.1 as stated with a trivial point | FALSE (#406 shadow) |
| K2.1′ dichotomy | PROVED |
| B₃,₂ τ_m* table to m = 22; τ₇₈* ≤ 48 | COMPUTER-ASSISTED |
| slope 0.522 (B₃,₂), 0.220 (B₅ pure) | HEURISTIC |
| Key 2.0 separates C1–C4 | COMPUTER-ASSISTED (24/24) |
| τ_m* → ∞ for any target | **OPEN** |

## Audit 269

| bucket | what landed |
|---|---|
| A (local / meta) | Key 2.0 schema, K2.0, K2.1 repaired, K2.1′; 24-check scoreboard |
| B (heights) | the tax is a height of the cheapest positive cylinder member; ghost heights 3m − 1 |
| C (statistics) | mean S₂ = 3m/2 + 2.5; random-model slopes 0.522 / 0.220 (HEURISTIC) |
| D (finite window) | τ table to m = 22; 5x+1 seed 7 to 20,000 steps |
| Closure axis | ghosts are 2-adically close and bit-expensive: the tax is the first functional in this arc that sees the gap |
| **Empty cell** | **Still empty.** Key 2.0 turns it into "τ_m* → ∞" on the B₃,₂ pinned relay (equivalent by K2.1). It does not prove it. |

## What I'd weld next

1. **Push the exact table to m = 30 in C.** It's 2^30 branches with 90-bit residues, a few minutes. The question is whether the excess over the 0.522 model (6.5 bits at m = 22) shrinks like log m, which would mean the model is right, or stays linear. A linear excess would be the first quantitative hint that the relay is thinner in bits than chance.
2. **A branch-and-bound for τ_m* at m ≈ 80.** The tax is monotone along branches, so any branch whose partial weight already exceeds the best complete one can be cut. With the champion's 48 as the incumbent, that might certify τ₇₈* exactly. It would be the first exact data point at the depth where 344's cone lives.
3. **Weld the tax to 399's cone.** On #406, after removing the trivial cylinder of n = 8 as K2.1′ asks, the remaining tax lives on the shadow ray that 399 just pinned to one class mod a 78-digit number. The trivial-shadow branch of K2.1′ *is* 399's object. That's the same wall seen from the input side and from the output side.
