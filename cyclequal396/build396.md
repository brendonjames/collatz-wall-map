# Build 396: Why cycles score high and runaways don't, and what the radical-height oracle really does to a 3x+1 cycle

Folder: `cyclequal396/` (`scripts/`, `raw/`). Synced from `radheight364/` (its `radlib364.py` exact-radical helper is imported, read-only), `collatzcone329/build329.md` (the 2³⁸ drop floor), `ostrowski283/build283.md` (the loop floor of 10,781,274 odd steps, and the exact continued fraction), `skewcarry348/`, `bingeexit332/build332.md` (the machine table for B₃,₂ and B₅), and `harness294/`.

The oracle is used in the two forms the brief names. Both are statements about coprime A + B = C:
- `RH-Strong`: C ≤ K_ε · rad(ABC)^(1+ε).
- `RH-Log`: C ≤ C₀ · rad(ABC) · (log rad(ABC))^κ, with κ ≥ 1.

Quality is q = log C / log rad(ABC).

## The headline

Your picture is right, and it lands even harder than the brief expected. The one-line reason is this:

**A cycle's lap triple doesn't know the cycle exists.** One lap of any 3x+1 cycle with L halvings and U odd steps collapses (dividing out exactly x_min) to 3^U + (2^L − 3^U) = 2^L. That identity depends only on (L, U). It is true whether or not any integer cycle has those exponents. Worse, for every (L, U) with 2^L > 3^U, a **rational** cycle with exactly that triple really exists: any word closes on x₀ = C_W / (2^L − 3^U). Examples are 19/5 at (5, 3) and 251/13 at (8, 5), both checked by running the map on the fractions.

So no true inequality about triples can ever forbid a pair (L, U). What it *can* do is cap how big x_min is, through one honest, unconditional size link:

  **x_min < U · 2^L / (3B), where B = 2^L − 3^U (PROVED, no oracle).**

Everything the oracle buys goes through that single inequality. Here is the scorecard:

| tool | what it gives a positive 3x+1 cycle | status |
|---|---|---|
| size link, exact B (no oracle) | x_min < U·2^L/(3B) for each (L, U) | PROVED |
| size link + the 2³⁸ floor + exact best-gap windows | **no cycle with fewer than 301,994 halvings (so U ≥ 190,537)**, self-contained | PROVED + COMPUTER-ASSISTED |
| `RH-Strong` | x_min < 2U·K_ε^(1/(1+ε))·2^(εL/(1+ε)) | CONDITIONAL |
| `RH-Log` | **x_min < 2C₀·U·(L ln 2 + ln 6)^κ**, a polynomial cap | CONDITIONAL |
| either oracle | **cannot exclude** a cycle with 2³⁸ ≤ x_min ≤ that polynomial cap | PROVED (mechanism) |

The window the brief pointed at, x_min of the order of L or L^κ with L astronomically large, is exactly what no radical inequality can touch. And at any L we can actually reach, the oracle adds nothing that exact arithmetic on B doesn't already give for free.

**Why cycles score high and runaways don't (PROVED mechanism, MEASURED numbers).** A runaway's prefix triple carries the current value z_t in its radical, a whole free number growing like the orbit itself. So its quality settles at a ceiling below 1. For the eternal (3, 2) relay from 3 that ceiling is 0.7304, measured at 0.7308 by t = 70. A cycle's lap divides z_t out completely, because z_L = x₀, the gcd is exactly x_min, and it cancels. What is left is a pure {2, p} identity whose radical is 2·p·rad(B), with B small (the cycle forces it to be small). Small radical against a big C is exactly what makes q > 1. The 5x+1 lap 125 + 3 = 128 scores 1.4266 because the cycle squeezed B down to 3.

## P0. Premise checks (`raw/P0.txt`, `raw/P0_named_B.txt`)

### P0.1 The lap identity and the gcd (PROVED, checked on every cycle)

For a machine y ↦ (p^a y + h)/2^k, one lap from x₀ gives the exact identity

  p^A x₀ + C_W = 2^K x₀.

So C_W = (2^K − p^A)·x₀. Then gcd(p^A x₀, C_W, 2^K x₀) = |x₀|·gcd(p^A, 2^K − p^A, 2^K) = |x₀|, because 2^K − p^A is odd and prime to p. **The reduced triple is p^A + (2^K − p^A) = 2^K, independent of x₀.** For negative-direction cycles (p^A > 2^K) it reads 2^K + (p^A − 2^K) = p^A.

The script asserts the running identity at every step and the gcd = |x₀| claim on all 16 cycles below.

**The two-sided squeeze.** On a positive 3x+1-type cycle, 2^K/p^U = ∏ over odd x_t of (1 + 1/(p x_t)). This is an exact Fraction identity, checked. Write λ = log(2^K/p^U). Then:
- **Upper side (PROVED):** λ < U/(p·x_min). This gives the clean size link with no case split: B = 2^K(1 − e^(−λ)) < 2^K·λ < 2^K·U/(p·x_min). Hence **x_min < U·2^K/(p·B)**. The brief split this into "Case 1, U < 3x_min". That isn't needed. It holds for every cycle.
- **Lower side: the brief's form fails (lethal).** The brief wrote U/(p·x_max) < λ. On the trivial 3x+1 cycle {1, 4, 2}, λ = log(4/3) = 0.2877 but U/(3·x_max) = 1/3. **FAILS.** The cause is that log(1 + y) < y, so the bound goes the other way. The true lower side is λ ≥ U·log(1 + 1/(p·x_max)), which holds on every cycle checked. The upper side is the one that matters, and it's fine.

### P0.2 The exact quality table of every known cycle

| machine | cycle | A | K | lap triple | rad | q |
|---|---|---|---|---|---|---|
| 3x+1 | {1, 4, 2} | 1 | 2 | 3 + 1 = 4 | 6 | 0.7737 |
| 3x+1 | {−1, −2} | 1 | 1 | 2 + 1 = 3 | 6 | 0.6131 |
| 3x+1 | −5 (5 elements) | 2 | 3 | 8 + 1 = 9 | 6 | **1.2263** |
| 3x+1 | −17 (18 elements) | 7 | 11 | 2048 + 139 = 2187 | 834 | **1.1433** |
| 3x−1 | 1, 5, 17 | same as −1, −5, −17 | | (mirror) | | 0.6131 / 1.2263 / 1.1433 |
| 5x+1 | {1, 6, 3, 16, 8, 4, 2} | 2 | 5 | 25 + 7 = 32 | 70 | 0.8158 |
| 5x+1 | 13 and 17 (10 elements each) | 3 | 7 | 125 + 3 = 128 | 30 | **1.4266** |
| B₃,₂ | {1} | 1 | 2 | 3 + 1 = 4 | 6 | 0.7737 |
| B₃,₂ | {7, 9} | 3 | 5 | 27 + 5 = 32 | 30 | **1.0190** |
| B₅ | {1, 2} | 1 | 3 | 5 + 3 = 8 | 30 | 0.6114 |
| B₅ | {31, 39, 49, 62}, {37, 47, 59, 74}, {61, 77, 97, 122} | 3 | 7 | 125 + 3 = 128 | 30 | **1.4266** |

Every gcd equals the cycle's minimum in size (1, 5, 17, 13, 17, 7, 31, 37, 61), as P0.1 says.

Things the table shows:
- **Three different machines share one lap.** 5x+1's 13 and 17 and B₅'s three 4-cycles all collapse to 125 + 3 = 128. The triple only sees (p, A, K), never the machine or the word.
- B₃,₂'s {7, 9} has the **same triple as the 3x+1 rational cycle 19/5**, namely 27 + 5 = 32. The 3x+1 rational cycle 251/13 sits on 243 + 13 = 256 (q = 1.2728). That is a higher score than any integer 3x+1 cycle, for a cycle that can never be an integer.
- −5 / 5 scores 1.2263 on 8 + 1 = 9, the first time a cycle lap lands on a pure {2, 3} triple with B = 1.

**Rational-cycle census (PROVED by running the words):**
- (K, U) = (5, 3): 6 genuine rational cycle starts (19/5, 23/5, 29/5, 31/5, 37/5, 49/5).
- (8, 5): 35 starts (211/13, 227/13, **251/13**, …).
- All of them share one triple each.

**Corrections to the brief's numbers.**
- 2²⁷ − 3¹⁷ = **5,077,565** = 5·71·14303, not 5,077,589.
- 2⁴⁶ − 3²⁹ = **1,738,366,812,781** = 39409·44110909, not 1,738,676,653.
- 2⁶⁵ − 3⁴¹ = 420,491,770,248,316,829 = 19·29·17021·44835377399.

## E1. What the oracle can and cannot do

### E1.1 The conditional caps (PROVED CONDITIONAL)

Start from the size link x_min < U·2^L/(3B). On a positive 3x+1 cycle B is odd and prime to 3, so rad(ABC) = 6·rad(B) ≤ 6B.

**Under `RH-Strong`:** 2^L ≤ K_ε(6B)^(1+ε), so 2^L/B ≤ 6·K_ε^(1/(1+ε))·2^(εL/(1+ε)). Therefore

  x_min < 2U · K_ε^(1/(1+ε)) · 2^(εL/(1+ε)).

This kills "short period, exponentially huge minimum" at every fixed rate 2^(αL), α > 0. That is your first point, confirmed.

**Under `RH-Log`:** 2^L ≤ C₀·R·(ln R)^κ with R = 6·rad(B) ≤ 6B < 6·2^L, so 2^L/B ≤ 6C₀(L ln 2 + ln 6)^κ. Therefore

  **x_min < 2C₀ · U · (L ln 2 + ln 6)^κ ≤ C′ · L^(κ+1).**

That is the polynomial cap the brief predicted, with the constant made explicit.

### E1.2 Why neither oracle closes the polynomial window (PROVED mechanism)

1. Every pair (L, U) with 2^L > 3^U carries a true identity 3^U + B = 2^L, and a rational cycle sits on it (P0.2). A true oracle holds on every true identity. So **the oracle is satisfied by every (L, U), with or without a cycle.** It can never exclude a pair.
2. The only channel from the triple to the cycle is x_min < U·2^L/(3B). The oracle can only make B bigger in the worst case, so it can only lower the cap.
3. So a cycle with 2³⁸ ≤ x_min ≤ 2C₀·U·(L ln 2 + ln 6)^κ is untouched by `RH-Log`, and one with x_min ≤ 2U·K_ε'·2^(εL') is untouched by `RH-Strong`. Your window "x_min ≍ L, L ≈ 10¹²" sits squarely inside both.

**What actually kills cycles is additive, not radical.** Integrality, B | C_W, is a statement about the word. The triple has thrown the word away. At (8, 5) and (27, 17) the census below shows x_min < 2^5.04 and 2^7.23 from size alone, so with the 2³⁸ floor those pairs are dead long before anyone asks about B | C_W.

### E1.3 Census of (L, U), L ≤ 250, 0 < L − U·log₂3 < 20 (`raw/E1_census.*`) (COMPUTER-ASSISTED)

- 3025 pairs. **2664 values of B fully factored** within 3 s each; (214, 135) was factored separately in `raw/E1_214_135.txt`.
- **Largest x_min cap over all 3025 pairs: 2^12.72**, at (233, 147). No pair comes within 25 bits of 2³⁸. So no positive 3x+1 cycle has L ≤ 250, unconditionally.
- Quality: 229 of 2664 have q > 1. The top ones are (7, 1) at 1.4266 (B = 125 = 5³, which is 125 + 3 = 128 seen from the other side), (16, 1) at 1.2867, and (8, 5) at 1.2728. Band by band:

| L band | factored | mean q | max q | share with q > 1 | max C/(rad·(ln rad)²) | mean log₂(B/rad B) |
|---|---|---|---|---|---|---|
| 2–50 | 501/501 | 0.927 | 1.4266 | 9.2% | 0.369 | 0.38 bits |
| 51–100 | 631/631 | 0.974 | 1.0979 | 8.7% | 0.055 | 0.41 |
| 101–150 | 624/631 | 0.984 | 1.1048 | 7.7% | 0.264 | 0.38 |
| 151–200 | 538/631 | 0.989 | 1.0423 | 9.5% | 0.0087 | 0.41 |
| 201–250 | 370/631 | 0.991 | 1.0202 | 7.8% | 0.00092 | 0.40 |

The brief's convergents and semiconvergents:

| (L, U) | gap L − U·log₂3 | B bits | q | C/(rad·ln rad) | C/(rad·(ln rad)²) | x_min cap |
|---|---|---|---|---|---|---|
| (8, 5) | 0.0752 | 4 | 1.2728 | 0.753 | 0.173 | 2^5.04 |
| (27, 17) | 0.0556 | 23 | 1.0861 | 0.256 | 0.0148 | 2^7.23 |
| (46, 29) | 0.0361 | 41 | 1.0637 | 0.225 | 0.0075 | 2^8.61 |
| (65, 41) | 0.0165 | 59 | 1.0633 | 0.345 | 0.0081 | 2^10.23 |
| (149, 94) | 0.0135 | 143 | 1.0702 | **9.07** | 0.094 | 2^11.71 |
| (214, 135) | 0.0301 | 209 | 1.0143 | 0.055 | — | 2^11.09 |
| (233, 147) | 0.0105 | 226 | 1.0198 | 0.145 | 0.00092 | 2^12.72 |

Reading it:
- At the near-collisions the quality is 1 + (a few bits)/L, falling toward 1, as the brief predicted. The excess is log₂(2^L/B) plus any square part, against L bits of height. That is O(log L)/L while B stays near-squarefree (MEASURED: the mean square excess is a flat 0.4 bits in every band).
- C/(rad·(ln rad)²) shrinks band by band, from 0.37 to 0.0009. The κ = 2 log oracle is nowhere near threatened.
- **Yes-and: (149, 94) is the one to watch.** Its B carries 7³, which is 5.6 bits of square, and C/(rad·ln rad) jumps to 9.07. So the κ = 1 log oracle needs C₀ ≥ 9 already at L = 149. A κ = 1 oracle is fragile. It survives only because near-collisions are rare and squares in B are small. Whether `C/(rad ln rad)` stays bounded along all near-collisions is **OPEN**. It is controlled by the partial quotients of log₂3 (a big partial quotient makes 2^L/B big) and by square parts of B.

### E1.4 The self-contained floor from best gaps (`raw/E1_convergents.txt`) (PROVED + COMPUTER-ASSISTED)

The partial quotients of log₃2 come from exact integer comparisons only: [0; 1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, …]. This matches 283.

The pairs with 3^U < 2^L and record-small gap are exactly the lower mediants of the walk. I checked this by brute force for L ≤ 3000, and it is PROVED in general by the mediant argument: no fraction strictly between two neighbours has a smaller denominator than their mediant.

On each window [L_i, L_(i+1)) the gap is at least g_i and U < L·log₃2, so x_min < L_(i+1)·log₃2 / (3(1 − 2^(−g_i))). Results:

- Every window below L = 301,994 has a cap under 2³⁸. The worst is [125,743, 301,994) with cap 2^34.01. **So the 2³⁸ floor alone forces L ≥ 301,994 and U ≥ 190,537.**
- At the lower mediant (190537, 301994) itself, the cap is 2^39.84, which is the first to clear 2³⁸. At 283's convergent (10781274, 17087915) it is 2^48.06.
- So 283's loop floor of 10,781,274 odd steps is the stronger fence. Consistent: both say "enormous L".

## E2. Many laps: q drifts to 1, never below (`raw/E2_laps.txt`)

Take B_k = |2^(kL) − p^(kU)| = ∏ over d | k of Φ_d(2^L, p^U), the homogeneous cyclotomic pieces. Each piece was factored separately (the product is asserted equal to B_k), for k = 1 to 24, on five lap triples. All 120 rows factored.

**PROVED:**
1. **A floor that tends to 1.** rad(ABC) ≤ 2p·B_k < 2p·C, so q_k > log C / (log C + log 2p), which tends to 1. Laps can never push q below 1 in the limit. Checked on all 120 rows.
2. **Old primes can't build squares.** For an odd prime r | B₁ with r ∤ p, the lifting rule gives v_r(B_k) = v_r(B₁) + v_r(k). Checked 120/120. So B₁'s primes contribute at most B₁·k to the square part of B_k, which is O(log k) bits against kL bits of height.
3. **The equivalence.** q_k → 1 if and only if log(B_k / rad B_k) = o(k). By point 2, the only thing that could stop it is the *new* primes of the cyclotomic pieces carrying high powers. That is the same "squares are rare" input the oracle itself encodes. So **q_k → 1 is CONDITIONAL**, not provable from the lifting rule alone as the brief hoped. The lifting rule controls the old primes and nothing else.

**MEASURED, k ≤ 24.** The quality doesn't drop smoothly. It hugs 0.98–1.0 with sporadic spikes whenever a new prime square appears:

| lap triple | k = 1 | typical k ≤ 24 | spikes |
|---|---|---|---|
| 125 + 3 = 128 (5x+1 13/17, B₅) | 1.4266 | 0.985–0.997 | 1.113 (k = 3, 3²), 1.055 (k = 18, 8.4 bits square) |
| 25 + 7 = 32 (5x+1 cycle 1) | 0.8158 | 0.93–0.97 | 1.080 (k = 10, 6.9 bits) |
| 27 + 5 = 32 (B₃,₂ {7, 9}, 19/5) | 1.0190 | 0.92–0.97 | 1.022 (k = 5, 5²) |
| 243 + 13 = 256 (251/13) | 1.2728 | 0.984–0.988 | 1.046 (k = 6), 1.021 (k = 13) |
| 2048 + 139 = 2187 (±17 cycles) | 1.1433 | 0.986–0.991 at odd k | **every even k is above 1** (1.213 at k = 2), because 11² | 3¹⁴ − 2²² = 588,665 = 5·7·11²·139 and then the lifting rule carries it to every even k |

That last row is the nicest find here. The ±17 lap's double, 3¹⁴ − 2²², picks up a square 11². By the lifting rule it carries 11² into every even multiple, which keeps q > 1 at every even k ≤ 24. It still decays like 3.46 bits over 11k bits of height, so it tends to 1 at the rate the floor says.

## Controls

| control | result |
|---|---|
| 5x+1 cycles 1, 13, 17 | 0.8158 / 1.4266 / 1.4266; k-laps 2–24 ✓ |
| 3x−1 cycles 1, 5, 17 | mirror of −1, −5, −17 exactly (2048 + 139 = 2187, q = 1.1433) ✓ |
| 3x+1 rational cycles 19/5, 251/13 | found among 6 and 35 genuine rational cycles on (5, 3), (8, 5); same triples as B₃,₂ {7, 9} and the (8, 5) collision ✓ |
| B₅ 4-cycles 31, 37, 61 | all three on 125 + 3 = 128, gcd = 31, 37, 61 ✓ |
| B₃,₂ {7, 9} | 27 + 5 = 32, q = 1.0190, gcd 7 ✓ |
| eternal (3, 2) relay u₀ = 3 (`raw/CTRL_C2.txt`) | q at t = 10…80: 0.733, 0.7316, 0.7312, 0.7310, 0.7466, 0.7308, 0.7308, 0.7454; ceiling 0.7304; max over prefixes 0.8915 (t = 2) < 1 ✓ |
| brief's lower squeeze | FAILS on {1, 4, 2} (lethal, reported) |
| `blindspot_harness.py --selftest` | SELFTEST PASSED ✓ |

## Audit 269 placement

| result | tag | bucket |
|---|---|---|
| Lap identity reduces to p^A + (2^K − p^A) = 2^K with gcd exactly x_min | PROVED | A |
| Size link x_min < U·2^L/(3B) (no case split) | PROVED | A |
| Brief's lower squeeze U/(p x_max) < λ is false (trivial cycle); true form U·log(1 + 1/(p x_max)) | PROVED | A |
| Every (L, U) carries a rational cycle with the same triple, so no triple inequality excludes a pair | PROVED | A (no-go) |
| `RH-Strong` ⇒ x_min < 2U·K_ε'·2^(εL/(1+ε)); `RH-Log` ⇒ x_min < 2C₀·U·(L ln 2 + ln 6)^κ | CONDITIONAL | A (conditional) |
| Neither oracle closes 2³⁸ ≤ x_min ≤ poly(L) | PROVED (mechanism) | A (no-go) |
| No cycle with L ≤ 250 (cap ≤ 2^12.72); no cycle with L < 301,994 from the 2³⁸ floor | COMPUTER-ASSISTED / PROVED | B |
| Quality table of all 16 known cycles | COMPUTER-ASSISTED (exact) | B |
| q > 1 on 229/2664 census pairs, mean square excess 0.4 bits, C/(rad·(ln rad)²) ≤ 0.37 | MEASURED | C |
| q_k floor → 1 and old-prime lifting control | PROVED | A |
| q_k → 1 along laps | CONDITIONAL (square parts of new primes) | C / D |
| Boundedness of C/(rad·ln rad) along near-collisions (κ = 1 oracle) | OPEN | D |

## Status ledger

- **PROVED:** the gcd-exact reduction; the size link; the squeeze correction; the rational-cycle no-go; the lap floor q_k > log C/(log C + log 2p); lifting control of old primes; the best-gap windows.
- **CONDITIONAL:** both oracle caps on x_min; q_k → 1.
- **COMPUTER-ASSISTED:** the 16-cycle table; the 3025-pair census (2664 factored); the windows to 301,994; 120 lap rows.
- **MEASURED:** band statistics; the (3, 2) control at 0.7308.
- **OPEN:** whether the κ = 1 log oracle's constant stays bounded along near-collisions (the (149, 94) jump to 9.07 says watch it).

## What I'd weld next

1. **Feed the word back in.** The oracle sees only (L, U). The cycle's real fingerprint is B | C_W, an additive condition on the word. A radical-style inequality on the *unreduced* identity 3^U x₀ + C_W = 2^L x₀ (before dividing by x₀) keeps C_W's radical in play. That is the only place a radical argument can still bite. It is the cycle analogue of the 364 runaway ceiling: measure rad(C_W) along the census words.
2. **Square-hunt along near-collisions.** Track C/(rad·ln rad) at every lower mediant to L ≈ 3·10⁵ (factoring permitting). (149, 94) at 9.07 is the first sign that a κ = 1 log-oracle constant must grow, and it is worth knowing how fast.
3. **The ±17 even-lap square.** Find every "seeded square" prime like 11 for 3¹⁴ − 2²² for the small lap triples. Each one is a permanent q > 1 subsequence along laps, decaying at a known rate.
