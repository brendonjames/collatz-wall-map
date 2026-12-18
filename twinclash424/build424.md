# Build 424 — the size clash kills the one-copy twins that no prime could see

**Result:**
- **The 389 wall breaks at one copy.** The one-copy lifted twins that held weight 8 open were invisible to every prime below 10¹³, and there are two such families:
  - the 683 family at i = 15;
  - the 65 family at its base point i = 23.

  Both have **no solution with any lifted exponent below 10³⁰⁰⁰** (COMPUTER-ASSISTED, from an exact best-approximation argument).
- **Why it works.** A one-copy twin with i fixed is a three-term equation, 2^j − 3^Y = D, with D fixed. The only way to satisfy it is for 3^Y to sit absurdly close to a power of 2. The continued fraction of log₂3 forbids that throughout the window.
- **3-adic pins (brief's P0).** Freezing the exact low slots gives joint pins on (i, m) modulo 2·3¹⁴ and 2·3¹⁶. In the 65 family, lifting both copies of 15 forces i ≥ 2,497,577 at the first compatible class.
- **Not done within the cap:** the refine391 prime-lift and C meet-in-the-middle sweep on i = 6, 7, 8 (brief's E1).

## E2 — the size clash (`scripts/sizeclash424.py` → `raw/E2_sizeclash.txt/.json`)

### The collapse

A one-copy twin keeps every slot of the ghost exact except one copy of the repeated exponent, which moves to y = r + L·t with t ≥ 1.

**683 family at i = 15** (a₁ = 1):
- Ghost: 2¹⁵ + 2²⁶ = 3·683·2¹⁵, with 683·2¹⁵ = 1 + 3⁵ + 3⁶ + 3¹⁰ + 2·3¹³ + 3¹⁴ + 3¹⁵.
- Twin: 2¹⁵ + 2^j = 3(A + 3^y), with A = 1 + 3⁵ + 3⁶ + 3¹⁰ + 3¹³ + 3¹⁴ + 3¹⁵.
- With A = 683·2¹⁵ − 3¹³, this is exactly **2^j − 3^Y = 2²⁶ − 3¹⁴ = 62,325,895**, where Y = y + 1.
- The ghost is (j, Y) = (26, 14).

**65 family at i = 23** (a₁ = 0):
- Ghost: 2²³ + 2²⁹ = 65·2²³ = 1 + 3⁴ + 3⁵ + 3⁶ + 2·3¹⁵ + 3¹⁷ + 3¹⁸.
- Twin: 2²³ + 2^j = A + 3^y.
- This is **2^j − 3^Y = 2²⁹ − 3¹⁵ = 522,522,005**.
- The ghost is (29, 15).

So each twin asks for a *second* pair (j, Y) with the same difference as the ghost. Congruences can't see the difference between the two pairs, which is the twin wall from 389. Sizes can.

### The argument (PROVED for a stated window; elementary)

1. **Closeness.** If 2^j − 3^Y = D and |D| < 3^Y/2, then j = Y·log₂3 + log₂(1 + D/3^Y), so |Y·log₂3 − j| < 3|D|/3^Y.
2. **Best approximation.** Let q_k be the convergent denominators of log₂3. For q_k ≤ Y < q_(k+1), |Y·log₂3 − j| ≥ 1/(q_k + q_(k+1)).
3. **Contradiction.** So there is no solution in [max(Y₀, q_k), q_(k+1)) whenever 3^max(Y₀, q_k) > 3|D|(q_k + q_(k+1)).

**The computation:**
- log₂3 to 9,200 digits.
- 5,756 convergents, up to q ≈ 10³⁰⁰⁰. The largest partial quotient is 8,228.
- The alternating brackets p_k/q_k around log₂3 were checked at full precision.
- The condition in step 3 holds for every k, for both D, from Y₀ = 400 up.
- Below 400 an exact search finds only the ghost itself in each family.

| family | equation | solutions with Y < 10³⁰⁰⁰ |
|---|---|---|
| 683 at i = 15 | 2^j − 3^Y = 2²⁶ − 3¹⁴ | only the ghost (26, 14) |
| 65 at i = 23 | 2^j − 3^Y = 2²⁹ − 3¹⁵ | only the ghost (29, 15) |

**Consequence (COMPUTER-ASSISTED).** A one-copy twin in either family needs a lifted exponent ≥ 10³⁰⁰⁰. Pushing to all Y is only a question of whether log₂3 ever has a partial quotient comparable to 3^(q_k). No such quotient exists among the first 5,756, where the largest is 8,228.

**This is the "empty cell" 389 pointed at:** a non-congruence weapon that reads the twin's huge exponent directly.

### What it does not reach

- **The 65 family at i = 23 + 1458s, s ≥ 1.** There the twin is 2^i(1 + 2^m) − 3^y = A, with two large exponents on the left. The single best-approximation argument becomes an inhomogeneous one: log₂(1 + 2^m) has to be matched by Y·log₂3 − i. That is the next weld.
- **Twins with two or more lifted copies.** These are 4-term and larger equations, out of reach of the three-term clash.

## P0 — 3-adic pins from the frozen slots (`scripts/pins424.py` → `raw/P0_pins.txt`)

Every alive twin keeps the small slots exact (4, 5, 6 in the 65 family; 5, 6, 10 in the 683 family). That freezes the right side mod 3^s₀, where s₀ is the smallest exponent that could still move. Since 2 is a primitive root mod 3^k, each m then pins i.

| family / split | modulus | m-classes compatible with the engine pin | (i, m) pairs after the i pin | ghost inside |
|---|---|---|---|---|
| 65, rest ≥ 15 | 3¹⁵ | 19,683 | 6,561 (mod 2·3¹⁴) | yes |
| 65, both 15s lifted (rest ≥ 17) | 3¹⁷ | 177,147 | 59,049 (mod 2·3¹⁶) | — |
| 683, rest ≥ 13 (a₁ = 1) | 3¹⁴ | 6,561 | 729 (mod 2·3¹³) | yes |

**Notable:** in the 65 family, a twin that lifts *both* copies of 15 can't sit at (i, m) = (23, 6). The smallest compatible i in the sample is 2,497,577, and at m = 6 itself the pin is i ≡ 9,565,961 mod 2·3¹⁶. Feeding this pin into the size clash for the larger-i case is the obvious next step.

## E1 — not run within the cap

The refine391-style prime lifts (18433, 97, 577, 769, 1153, 26113) and the C meet-in-the-middle for i = 6, 7, 8 were not run. Those cases need at least 4 lifted copies (389), so the three-term clash doesn't apply to them either.

## Ledger

| claim | tag |
|---|---|
| One-copy twins of 683@15 and 65@23 collapse to 2^j − 3^Y = 2^j₀ − 3^Y₀ | PROVED (exact identity) |
| No solution with Y < 10³⁰⁰⁰ other than the ghost | COMPUTER-ASSISTED (best approximation, 5,756 certified convergents) |
| Joint 3-adic pins on (i, m) from frozen slots | COMPUTER-ASSISTED (exact) |
| 65 family at i ≥ 1481, and twins with ≥ 2 lifted copies | OPEN |
| Weight 8 overall | OPEN |

## Checks

- `scripts/verify424.py` → `raw/verify.txt`.
- Harness selftest: PASSED.
- Name scan: clean.
- Folders 389 and 391 were only read.
