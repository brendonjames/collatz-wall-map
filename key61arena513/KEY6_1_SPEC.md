# KEY 6.1: spec sheet (Build 513)

Key 6.1 doesn't add a lock either. It takes Key 6.0 and bolts on what came off the bench in Builds 505–512, and the biggest pieces come from 510, 511 and 512. The referee is `scripts/key61_arena.py --verify`. It imports Key 6.0's arena read-only as layers 1–3 (112 checks), adds 38 of its own, and runs **150 checks in about 0.8 s of CPU time**. `--full` adds the harness selftest and two name scans, for 153.

**The score doesn't move: strict 5/7, workshop 6/7, the same as Key 5.0 and Key 6.0.** Builds 511 and 512 each prove new *sentences* inside the half-locks. One is an all-s floor, one is an anti-shadow length bound, and one is an exact drain recursion. But neither closes an all-K or all-d statement. Both open sentences are sharper again, and this time each one comes down to a single number.

## The machines (unchanged)

- **The (e₃, e₇) relay family:**
  - y ≡ 3 mod 8 ↦ (9y + e₃)/8 is letter L.
  - y ≡ 7 mod 8 ↦ (9y + e₇)/8 is letter L′.
- **The named relays:**
  - B₃,₂ = (+5, +9) is the main one.
  - B32P = (+5, −7) is the ghost control. It has a positive free fixed point at 7.
- **Free steps:** a step from y ≡ 3 mod 4 is free. F_K is the set of 2^(K−1) classes mod 2^(3K−1) that survive K free steps, and m_K is its least positive element.
- **The digit tree (Lock 5b):** node image z, coin c = (3 − z) mod 4, children t ∈ {c, c + 4}, child image step(z + t·P^d), weight x^(popcount t).

## Lock 5a, Key 6.1 edition

Here's the post-seam picture now. A positive start is a switch word ε with two shadows:

- the 2-adic sum Φ(ε) = Σ ε_t (8/9)^t = −N, with N = 9(y_0 + 5)/4 > 0;
- the real sum, which always lies in [0, 9], so its eternal point sits in the hull [−9, −5].

| part | statement | tag | arena |
|---|---|---|---|
| Exact ladder | m_K exact for every K ≤ 62. m₆₁ ≈ 2^121.95 and m₆₂ = 7,995,474,003,067,681,779,651,750,205,920,293,111 ≈ 2^122.59, so every y < m₆₃ coasts ≤ 62 free steps. Slope 1.997 per K. | COMPUTER-ASSISTED | K61-5a-1, -2, L3 |
| Forward certifier | The 2^m candidates below 8^m are exactly the m-free-step integers. K_max(36) = 56: every y < 2^108 coasts ≤ 55. It agrees with the join on 20/20 K. | PROVED reduction + COMPUTER-ASSISTED | K61-5a-3 |
| 3-adic mirror cube | Exactly 2^n residues mod 9^n have n integer backward steps. Every backward step is automatically free. | PROVED + live n ≤ 4 | K61-5a-4 |
| Carry-relay identity | (S_t − r)/8^t = −9^(−t)(y_t + 5). The carry automaton *is* the relay. | PROVED + live | K61-5a-5, L6 |
| Hull census | b odd ≤ 999, \|x\| ≤ 50,000: exactly 30 eternal rationals on B₃,₂. All of them are in [−9, −5] and eventually periodic, and the periodic ones have denominators dividing 9^p − 8^p. Outsiders die by step 16. | COMPUTER-ASSISTED, exact | K61-5a-6, -7, L4 |
| **All-s coupled run floor** | log₂(y_0 + 9) ≥ 2 + α(K − 2/3)/((1 + α/3)^(s+1) − 1), α = log₂(9/8). So m_K(≤ s switches) is exponential in K for **every** fixed s, and super-polynomial for s ≤ (1 − η) ln K / ln(1 + α/3). Tight at s = 0. | **PROVED** (511) | K61-5a-8, -9, L1 |
| **Anti-periodic-shadow** | A positive run can't follow a period-p word for l = mp steps from depth K₀ once 8^(K₀+l) ≥ 9^(K₀+p)(N + 9): l < 0.0566 K₀ + 1.0566 p + log₂(N + 9)/3. | **PROVED** (511) | K61-5a-10, -11, L2 |
| The open sentence | **The hull lemma:** every eternal rational lies in the hull, or equivalently, a rational 2-adic value of Φ forces an eventually periodic ε. | OPEN | — |

**Where 5a is stuck, in one line:** both new theorems run on one fuel, positivity (y + e > 0, N > 0), and they charge for runs and for periods. The records have neither. They switch 0.5 times per step, their subword complexity matches fair coins, and their periodic shadows stay at ≤ 0.55·K.

## Lock 5b, Key 6.1 edition

| part | statement | tag | arena |
|---|---|---|---|
| Horizon-free k-step identity | N_eff(d+k)/N_eff(d) = (E_ρ[M_k(ρ)])²/E_(ρ²)[M_k(ρ²)]. M_k sees only z mod 2^(3k−1), and that's the minimal period. | PROVED + exact polynomial check | K61-5b-1, -2 |
| Occupancy separator | π_30^(ρ²)(F₄) is 0.0029 (½) and 0.0034 (4/7) on B₃,₂, against 0.687 and 0.571 on B32P: 167× or more. | COMPUTER-ASSISTED, exact | K61-5b-3, L5 |
| Step certificates | k = 1 gives 21/27 and 25/27 (shell). With a 32-cell profile partition, k = 2, 3, 4 close at 26/26, 25/25, 24/24, with 0 deep B32P certs at k = 4 and 0 false certs anywhere. | COMPUTER-ASSISTED | K61-5b-4, -5 |
| Bridge | z_v ∈ F_r ⇒ z_v ≥ m_r, and z_v ≤ 9^d + 8(9/8)^d − 9. So π_d(F_r) = 0 for r > r_max(d) (r_max(30) = 46). | PROVED | K61-5b-6 |
| **Drain recursion** | Z_(d+1)(x; F_r) = Z_d(x; F_(r+1)) + I_(d+1)(x; F_r), exact. Telescoped: Z_d(F_r) = Σ_j I_(d−j)(F_(r+j)). | **PROVED** (512) + exact polynomials | K61-5b-7, -8 |
| Injection constant | c = I/(x·Z·4^(−r)) ≤ 3.94 across the whole triangle d ≤ 30, r ≤ 39 on B₃,₂. On B32P it's 1.9·10²², from one landing on the eternal cell 7. | COMPUTER-ASSISTED | K61-5b-9, L7 |
| The open sentence | **A depth-uniform bound on the injection constant** (B₃,₂). Equivalently: paid landings hit Lock 5a's cubes at bounded multiples of their density, at every depth. | OPEN | — |

**Where 5b is stuck, in one line:** the recursion turns the whole occupancy question into "is the injection constant bounded uniformly in d?". The only way to make it blow up is a cell with infinite free run. A positive cell like that is exactly Lock 5a's open sentence, so on this bench **the two half-locks are one statement, up to depth-uniformity.**

## Companion flags

| flag | statement | arena |
|---|---|---|
| 505 | H_max(24) = 275, closed over ℕ. Conservation ints(w + 1) = nodes(w) at every weight 1..23. | K61-F1, V-505 |
| 506 | Six-bit weight 3 closed at exactly the 22 census values (live recount for exponents < 48). | K61-F2, V-506 |
| 508–512 | Per-build verifiers all pass (20, 21, 23, 26, 27 checks). | K61-V-508..512 |

## The seven locks (score)

| Lock | Key 6.1 answer | strict | workshop |
|---|---|---|---|
| 1–4 (C1–C4) | unchanged | 4 | 4 |
| 5a | ladder to 62, all-s floor, anti-shadow, hull census; hull lemma OPEN | 0 | ½ |
| 5b | drain recursion, triangle injection constant, closed k ≤ 4 certificates; uniform injection OPEN | 0 | ½ |
| 6 | sign-quadrant law | 1 | 1 |
| **total** | | **5/7** | **6/7** |

The referee's `K61-SCORE` check asserts that Key 6.1's row equals Key 6.0's. Moving a half-lock to 1 would need one of the two OPEN sentences above proved for every K or every d, and neither build did that.
