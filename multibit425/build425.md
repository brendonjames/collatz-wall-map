# Build 425: five-bit weight 3 is closed in all of ℕ⁸ (20 values); the pair + pair split does not dodge the three-bit weight-4 wall

**Headline.** For 0 ≤ g < h < i < j < k and 0 ≤ a < b < c, the equation

> 2ᵍ + 2ʰ + 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ

has **exactly 20 solutions in all of ℕ⁸**:

> 31, 91, 93, 109, 117, 271, 279, 327, 333, 837, 1053, 2197, 2217, 9477, 19713, 20493, 65611, 65613, 65619, 65637.

The largest power of 2 used anywhere is 2¹⁶. Tag: **PROVED + COMPUTER-ASSISTED.**

The telescope from 391 went through one rung higher than 391 itself. The step everyone (me included) expected to break, **four free powers of 2 in the ghost cell**, didn't. The prime 65537 turned out to see only 8,193 of its 65,537 residues as "one odd or four odd" four-power sums, which is a 1-in-8 filter instead of the 1-in-1.6 I'd guessed. A meet-in-the-middle joint pass then cut the cells to 1,986, a two-prime refinement cut them to 4 triples, and one more prime (23041) killed those 4.

The E2 scout on three-bit weight 4 came back as a clean **no**. The "pair + pair" split runs the same search about 6× cheaper per probe, but it can't shrink the number of survivors, which is around 1.3 × 10⁸ at clock 32 whichever way you organise the hunt. That count is the actual wall.

The new sieve is about 50× faster than 391's. It reruns 391's stage 1 in **8 s** (391 took 411 s) and matches it exactly, kill for kill.

Folder: `multibit425/`.

| piece | file | what it does |
|---|---|---|
| census | `scripts/census5bit425.c` | all five-bit numbers up to 2²⁶⁰, filtered mod 3³⁹ |
| P0 | `scripts/p0_425.py` | exact check of every candidate, plus every pin checked on residues |
| sieve | `scripts/ibound425.c` + `scripts/drive425.py` | ghost-cell sieve for 2, 3 or 4 free powers of 2, any parity rule, meet-in-the-middle joint stage, built-in refinement at 97 and 414721, plant mode, cell mode |
| refinement | `scripts/refine425.py` | greedy lift onto further primes, for any number of free exponents |
| stages B/C | `scripts/stagesBC425.py` | the fixed-h and fixed-(h, i) runs, both branches merged |
| stage D | `scripts/slices425.py` | 680 slices through 318's weight-3 lens (imported read-only) |
| E2 | `scripts/e2_425.py` | the pair + pair scout |
| verifier | `scripts/verify425.py` | writes `raw/verify.txt` |

---

## P0. Census and pins (`raw/P0.txt`, `raw/P0_census_candidates_k260.txt`)

### Census (COMPUTER-ASSISTED)

`census5bit425.c` ran **every** 0 ≤ g < h < i < j < k ≤ 260. That's about 9.6 × 10⁹ quintuples in 23 s. I didn't use a g = 0 shortcut, so the g = 0 pin gets tested rather than assumed.
- 1,808 candidates passed the mod-3³⁹ filter, and 458 of them really are five-bit numbers whose ternary digits are all 0 or 1.
- Their ternary weights: {1: 1, 2: 7, 3: 20, 4: 63, 5: 48, 6: 95, 7: 28, 8: 91, 9: 21, 10: 27, 11: 1, 12: 27, 13: 3, 14: 15, 15: 3, 16: 5, 18: 1, 22: 2}.
- **Weight 3 gives exactly the 20 values in the headline.** The top exponent among all 458 hits is 59, and among the weight-3 hits it is 16.

One family is worth a look. 65611, 65613, 65619 and 65637 all sit on 3⁸ + 3¹⁰ = 65610 = 2¹⁶ + 74. Each one is 65610 + 3ᵃ for a ∈ {0, 1, 2, 3}, and 74 + 3ᵃ happens to be a three-bit number (75 − 64 = 11 = 1 + 2 + 8, and so on). That near-miss between 3⁸ + 3¹⁰ and 2¹⁶ is what lets a five-bit value reach exponent 16.

### Pins (PROVED, every one checked on residues)

1. **g = 0.** The right side is a sum of three odd numbers, so it's odd, and so is the left side. The census agrees: all 20 hits have g = 0.
2. **The a = 0 branch is not a 391 or 359 case.** The queue said a = 0 reduces to an earlier build, but that's not what happens. Cancel the 1 and you get 2ʰ + 2ⁱ + 2ʲ + 2ᵏ = 3ᵇ + 3ᶜ with b ≥ 1. That's a new problem: **four-bit, two powers of 3**. Its own pins:
   - 3ᵇ + 3ᶜ = 3ᵇ(1 + 3ᵐ), and 1 + 3ᵐ is 2 or 4 mod 8, so **h ∈ {1, 2}**;
   - mod 3: **exactly two of h, i, j, k are odd** (checked on all 16 patterns).
   - I didn't run it as a separate problem. I folded it into stages B and C by OR-ing its parity mask into the a ≥ 1 runs, and the census and slices cover it too. Its six hits are 31, 91, 109, 271, 2197 and 65611.
3. **a ≥ 1, mod 3.** 1 + (−1)ʰ + (−1)ⁱ + (−1)ʲ + (−1)ᵏ ≡ 0 holds exactly when **one or all four** of h, i, j, k are odd (checked on all 16 patterns).
4. **a ≥ 1, mod 8.** The right side is 3 + 2o (mod 8), where o counts the odd exponents among a, b, c:

| low bits | forced o | cells used |
|---|---|---|
| h ≥ 3 | 3 (all odd) | odd pairs |
| h = 1, i ≥ 3 | 0 (all even) | even pairs |
| h = 2 | 1 | even pair, odd ghost |
| (h, i) = (1, 2) | 2 | odd pair, even ghost |

   All 14 a ≥ 1 hits match the table.
5. **The ghost pin.** In the h ≥ 3 branch, R = 1 − 3ᵃ − 3ᵇ ≡ 3 (mod 8). So R = 3^γ in the 2-adic integers, and h = 2 + v₂(c − γ). **So h ≥ 18 forces c ≡ γ (mod 2¹⁶).** This is 391's stage 1, except there are **four** free powers of 2 (h, i, j, k) in place of three.

---

## E1. The telescope, all four stages

### The new sieve (`ibound425.c`)

391's sieve built its joint tuples by brute force at clock 32, which works for three free exponents. With four free exponents that's 52,360 tuples per cell, times 67 million stage-1 survivors, so it's out. The rebuild uses three facts:

- **One modulus for four primes.** M = 5 · 17 · 257 · 65537 = 1,431,655,765 = (2³² − 1)/3, so 2ˣ mod M already repeats with period 32. The four clock-32 primes collapse into one modulus.
- **Meet in the middle.** Take a cell's target ρ mod M. For every ordered half-tuple (x₀, x₁) on the left, look up ρ − 2^x₀ − 2^x₁ in a hash of the 1,024 right halves. That's 1,024 probes per cell instead of 52,360 checks.
- **Built-in refinement at two primes whose 2-clocks divide 480.**
  - 97: 2-clock 48, 3-clock 48.
  - 414721: 2-clock 160, 3-clock 13824 = 2⁹ · 27.
  - The free tuples need no lift at either prime. The cell lifts to (a, b, c) mod 27 · 2¹⁶, which is 27³ = 19,683 states per cell, filtered by 97 · 414721 ≈ 4 × 10⁷.

**Regression (`raw/CTRL_regression391.txt`).** Run on 391's own stage-1 setup (E = 1, three free, two odd), it reproduces 391 exactly:

| | 391 | this sieve |
|---|---|---|
| killed by 65537 | 522,457,113 | 522,457,113 |
| killed by 257 | 4,407,958 | 4,407,958 |
| stage-1 survivors | 10,022,225 | 10,022,225 |
| joint survivors | 21 | 21 |
| after refinement | 0 | 0 |
| time | 411 s | **8 s** |

### Stage A: h ≤ 17 when a ≥ 1 (`raw/E1_stageA_h18.txt`, `E1_stageA_states.txt`, `E1_stageA_refine.txt`). COMPUTER-ASSISTED

The setup: E = 1, four free exponents, "one odd or four odd", and the cells are odd pairs {a, b} mod 2¹⁶, **536,887,296** of them.

| step | result |
|---|---|
| 65537 alone: **8,193 / 65,537** residues reachable | killed 469,778,824 |
| 257, 5, 17, 41, 193 alone (every residue reachable) | 0 |
| stage-1 survivors | 67,108,472 |
| joint, clock 32 by meet-in-the-middle, then lifted to 160 (41) and 480 (193) | **1,986 cells**, 70,926 tuples |
| refinement at 97 + 414721 | **12 cells** = 4 triples × 3 orderings, one state each |
| `refine425.py`: the greedy pick is **23041** (2-clock 480, so no tuple lift; 3-clock 11520 = 2⁸ · 45, so the cell lifts 5³) | **all 4 triples die** |

The whole stage took 409 s. The four last triples were {9701, 43589, 63331}, {25311, 59721, 61445}, {37661, 38467, 49197} and {40981, 50985, 59503}. They are 2-adic near-misses that agree at 9 primes, and the tenth prime kills them.

**Why 65537 bites harder than I expected (MEASURED).** I guessed that four free powers of 2 would reach almost every residue. They don't. Mod 65537, 2¹⁶ ≡ −1, so every 2ˣ is ±2^(x mod 16), and a four-power sum is a signed sum of four of the sixteen powers 1, 2, …, 2¹⁵. The parity rule "one odd or four odd" then cuts it down to 8,193 residues. That's 2¹³ + 1, which is a suspiciously clean count, and I haven't proved where it comes from. It's a 1-in-8 filter, and that made the rest of the stage cheap.

> **For a ≥ 1: every solution has h ≤ 17.** (For h ∈ {1, 2} that's automatic.)

### Stage B: i ≤ 17 for every h ≤ 17 (`raw/E1_stageB.txt`). COMPUTER-ASSISTED

E = 1 + 2ʰ, three free exponents (i, j, k), and the ghost pin i = 2 + v₂(c − γ). The parity masks come from P0, with the a = 0 branch merged in for h ∈ {1, 2}:

| h | cells | free odd-count allowed |
|---|---|---|
| 1 | even | 0, 1, 3 (a ≥ 1: 0 or 3; a = 0: 1) |
| 2 | even | 1, 2 (a ≥ 1: 1; a = 0: 2) |
| 3..17 even | odd | 1 |
| 3..17 odd | odd | 0 or 3 |

**All 17 runs: 0 survivors.** Each run did 536,887,296 cells in a few seconds. The joint stage left between 0 and 72 cells per run, and refinement at 97 + 414721 emptied every one.

### Stage C: j ≤ 17 for every h < i ≤ 17 (`raw/E1_stageC.txt`). COMPUTER-ASSISTED

E = 1 + 2ʰ + 2ⁱ with two free exponents, over **136 pairs, both branches merged: 0 survivors in every pair.**

Rational ghosts are exact small (a, b, g) with E − 3ᵃ − 3ᵇ = 3^g. They show up in 9 pairs, for example (h, i) = (4, 8): 273 = 3 + 27 + 243. Every one of them has the free part 2ʲ + 2ᵏ ≡ 0 at every prime, which no pair of powers of 2 can manage at once, so they die in the sieve like everything else. (391 explained the same death through incompatible clock halves.)

### Stage D: every slice h < i < j ≤ 17 (`raw/E1_stageD_slices.txt`). COMPUTER-ASSISTED

For each of the **680** slices, C = −(1 + 2ʰ + 2ⁱ + 2ʲ), and 2ᵏ = C + 3ᵃ + 3ᵇ + 3ᶜ goes through 318's weight-3 lens (imported unchanged). Small k get a direct check.

**680/680 slices are certified, with 0 open leaves, in 3 s.** The solution values are exactly the 20 census values. That's an independent cross-check, since the lens never looked at the census.

### The theorem

- g = 0 (pin).
- a ≥ 1 ⟹ h ≤ 17 (stage A); for a = 0, h ≤ 2 anyway.
- Every h ≤ 17 ⟹ i ≤ 17 (stage B).
- Every (h, i) ⟹ j ≤ 17 (stage C).
- Every slice is closed (stage D).

> **2ᵍ + 2ʰ + 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ ⟺ the value is one of the 20 listed.** PROVED + COMPUTER-ASSISTED.

---

## E2. Three-bit weight 4, o = 2: does "pair + pair" dodge the 2⁴⁵ wall? (`raw/E2_pairpair_scout.txt`). MEASURED + HEURISTIC

Split the right side as P + Q, with P = 3ᵃ + 3ᶜ and Q = 3ᵇ + 3ᵈ (a, b odd; c, d even). Each half is ≡ 4 (mod 8). For a fixed free tuple x, the condition **P + Q ≡ Σ2ˣ (mod M) and P + Q ≡ 0 (mod 2ᵀ)** is a pure hash join between left pairs and right pairs.

**Toy rung.** Exponents mod 2⁸, precision 2¹⁰, joint modulus 21845 = 5 · 17 · 257. Here both routes can be run to completion:

| | ghost cells (a, c, b) | pair + pair |
|---|---|---|
| work | 2,097,152 cells | 11,403,264 probes |
| survivors (E = 0) | 67,308 | 67,308, **the identical set** |
| planted quadruple (5, 8, 41, 100) | found | found |
| survivors vs. the formula pairs² · reach / M / (2-adic classes) | 1.01× | 1.01× |

**Scaled to the real rung.** Exponents mod 2¹⁶, precision 2¹⁸, M = 1,431,655,765. At clock 32 the three-power sums reach 5,488 values.
- Ghost route: 2⁴⁵ ≈ 3.5 × 10¹³ cell visits.
- Pair + pair: 5,488 × 2³⁰ ≈ 5.9 × 10¹² probes, plus a 2³⁰-entry table (about 16 GiB).
- **That's 6× less work, but the same 1.35 × 10⁸ survivors at clock 32.** That number doesn't depend on the method. It's fixed by how much information the 2-adic condition and the joint modulus carry.

**Verdict.** The split reorganises the search but can't shrink it. To break the d = 3 wall, I'd need a joint modulus where the three-power reach set is **tiny**. Five-bit stage A just showed what that looks like: 65537 at 1-in-8. For three free powers at 65537 the reach is 1,761/65,537 (391), which is good, but that filter acts only after the 2⁴⁵ enumeration. The idea I'd test next is to bucket the right pairs by their residue mod 65537 against the 1,761 reachable targets, which would put the 1-in-37 inside the join instead of after it. I haven't tested it.

> **Three-bit weight 4, o = 2: still OPEN.** The pair + pair split by itself doesn't avoid the explosion (MEASURED on the toy rung, extrapolated: HEURISTIC).

---

## Controls

| control | result |
|---|---|
| **4/4 plants with four free exponents** (stage A shape), e.g. (5, 41, 97; 18, 25, 70, 72) and (131075, 7, 9; 41, 1001, 3003, 5001) | **4/4 survive** the sieve, the joint stage, the 97 + 414721 refinement **and 40 more primes** in `refine425.py`, with the planted exponents present in the final states (`raw/CTRL_plants_stageA.txt`) |
| Lethal check of the parity rule: the same plant with x = 73 in place of 72 (two odd, which is illegal) | **killed** at the joint stage, which is correct |
| **8/8 plants with three or two free exponents** (both cell parities) | **8/8 survive** through the 13920 lift and the refinement (`raw/CTRL_plants_BC.txt`) |
| Regression on 391 stage 1 | identical kill counts and 21 survivors (`raw/CTRL_regression391.txt`) |
| Lens vs. census | 680 slices give exactly the 20 census values |
| E2 toy: two independent routes | identical survivor sets; plant found by both |
| `harness294/blindspot_harness.py --selftest` | SELFTEST PASSED (`raw/verify.txt`) |

---

## Multi-bit `#406` scoreboard after 425

| statement | status |
|---|---|
| 2ʰ + 2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ + 3ᶜ ⟺ {39, 85, 325, 2433} | closed (391) |
| **five-bit weight 3 ⟺ the 20 values above** | **closed (425)** |
| four-bit, two powers of 3 (b ≥ 1) | closed as a side effect: it's the a = 0 branch, and the census + stages give {30, 90, 108, 270, 2196, 65610} |
| three-bit weight 4 | OPEN (o = 2 untouched; pair + pair is not the escape) |
| two-bit weight 8, 10 | OPEN (389, 423) |

The four-bit-two-powers line deserves a short justification. The a = 0 branch of five-bit weight 3 is exactly 1 + (four-bit) = 1 + 3ᵇ + 3ᶜ, so closing five-bit weight 3 closes it too, provided b ≥ 1. With b = 0 it would be 1 + 3ᶜ with a repeated 1, which isn't this equation.

## Status ledger

| finding | tag |
|---|---|
| g = 0; mod-3 and mod-8 pins; ghost pin with four free exponents | PROVED |
| a = 0 branch is four-bit/two-powers (not a 391/359 instance), with h ∈ {1, 2} and two odd | PROVED |
| census to 2²⁶⁰: 20 weight-3 values | COMPUTER-ASSISTED |
| stage A: 536,887,296 → 67,108,472 → 1,986 → 12 → 0 (23041) | COMPUTER-ASSISTED |
| stage B (17 runs), stage C (136 runs): 0 survivors | COMPUTER-ASSISTED |
| stage D: 680 slices, 0 open leaves | COMPUTER-ASSISTED |
| **five-bit weight 3 ⟺ 20 values, all of ℕ⁸** | **PROVED + COMPUTER-ASSISTED** |
| 65537 reach for four free exponents is 8,193 = 2¹³ + 1 | MEASURED (the clean count is unexplained) |
| pair + pair gives 6× less work and the same survivors | MEASURED (toy) + HEURISTIC (scaling) |
| three-bit weight 4 | OPEN |

## What I'd weld next

1. **Explain 8,193.** If signed four-term sums of the sixteen powers of 2 mod 65537 always land on 2¹³ + 1 residues under the parity rule, there may be a formula for the reach at any number of free exponents. Then you could know in advance which multi-bit problems fit in this sieve.
2. **Put the filter inside the join** for three-bit weight 4: bucket the right pairs by their residue mod 65537 against the 1,761 reachable three-power targets, instead of filtering after the join.
3. **Six-bit weight 3 and four-bit weight 4** now look like they're in reach with this sieve, if the reach numbers cooperate the way they did here.
