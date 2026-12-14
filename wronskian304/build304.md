# Build 304: Prefix-ghost Wronskians, the gcd law and ghost heights

Folder: `wronskian304/`. The script is `scripts/wronskian304.py`, with modes P0, E1 and E2. Raw output is in `raw/P0.txt`, `raw/E1.txt` and `raw/E2.txt`.

Benchmarks are synced from `harness294/MASTER_BRIEF_278_303.md` and `excursion303/build303.md`.

## The short version

Your prefix ghost g_t = S_t/D_t is a good coordinate, and the Wronskian is exactly what you said it is. Three things came out clean, and one thing needs a correction that changes the punchline.

1. **The Wronskian identity is PROVED**, and so is the zero-drift reading. S_{t+1}D_t − S_tD_{t+1} = 2^{K_t}(c·D_t − d·S_t), with d = 2^{δK} − p^{δU}. The ghost stands still exactly when the next step's own ghost equals the current one (pure L keeps g = −5).
   - I asserted the identity 148,200 times across 3x+1, 5x+1, B₃,₂ and B₅,₂, with positive and negative starts.
   - **Correction:** the jump formula has one D too many in the brief. The right form is
     **g_{t+1} − g_t = 2^{K_t}·d·(g_step − g_t) / D_{t+1}**.
     The brief's version, with D_t·D_{t+1} underneath, only agrees in the 2,155 pairs where |D_t| = 1.
2. **The gcd law is PROVED.** D_t is always odd, and **gcd(S_t, D_t) = gcd(D_t, |y_t − y₀|)** exactly. This is the one-line gem from the brief, and it holds.
3. **Ghost heights blow up (PROVED).** Whenever g_t ≠ y₀:
   **q_t ≥ 2^{K_t} / |y₀ − g_t|**.
   On every {L, L′} relay, g_t stays inside [−9, −5], so **q_t ≥ 8^t/(y₀ + 9)**. That is slightly stronger than the brief's 8^t(1 − (8/9)^t)/(y₀ + 9).
4. **But it can't touch the empty cell, and the Roth exponent is not 1.11.**
   - The height bound is the product formula in disguise. g_t agrees with y₀ to K_t binary digits, so any real gap between them costs height.
   - Every positive integer at every finite t satisfies it, including diverging 5x+1 orbits.
   - Once the extra D_t is removed, the real jumps shrink like (8/9)^t, not (8/81)^t. So the approximation exponent is about **0.054**, not 1.1133.
   - Measured on the 70-step and 19-step record relays: 0.05 to 0.11.
   - Roth's theorem and Liouville-type bounds have nothing to bite on, because exponents below 1 are free for every real number.

The continued-fraction profile (E2) and the gcd census behave like random rationals of the same size, so they land in the statistics bucket. **Wall: unchanged.**

---

## P0. Premise checks (`raw/P0.txt`)

### P0.1 Bookkeeping

Each step has the form y_{t+1} = (p^{δU}·y_t + c)/2^{δK}. Then:
- 2^{K_t}·y_t = p^{U_t}·y₀ + S_t;
- S_{t+1} = p^{δU}·S_t + c·2^{K_t};
- D_t = 2^{K_t} − p^{U_t}.

**The identity everything rests on (PROVED):** D_t·y₀ − S_t = 2^{K_t}(y₀ − y_t). Multiply out 2^{K_t}y_t and it is immediate.

**(a) The Wronskian (PROVED).** Expand S_{t+1}D_t − S_tD_{t+1}. The two p^{U_t+δU}·S_t terms cancel, leaving

  **2^{K_t}·[(p^{δU} − 2^{δK})·S_t + c·D_t] = 2^{K_t}(c·D_t − d·S_t).**

Asserted 148,200 times.

**(c) The jump, corrected (PROVED).** Write c·D_t − d·S_t = d·D_t·(g_step − g_t), where g_step = c/d is the step's own ghost. Then divide the Wronskian by D_t·D_{t+1}. **One D_t cancels**, giving

  **g_{t+1} − g_t = 2^{K_t}·d·(g_step − g_t)/D_{t+1}.**

The local ghosts are:
- B₃,₂: H 0, S 1, L −5, L′ −9.
- 3x+1: −1.
- 5x+1: −1/3.

On a relay, λ_t = 8^t/(9^{t+1} − 8^{t+1}) lies in (0, 1], so each jump is a convex step toward the local ghost. That keeps g_t inside [−9, −5], which is the hull of the relay ghosts.

**(b) The gcd law (PROVED).**
1. For K ≥ 1, D_t = 2^K − p^U is odd.
2. Any common divisor of S_t and D_t divides 2^{K_t}(y₀ − y_t), by the identity. Being odd, it divides y₀ − y_t.
3. Conversely, any divisor of D_t and y_t − y₀ divides S_t.

So **gcd(S_t, D_t) = gcd(D_t, |y_t − y₀|)**, with gcd(D, 0) = |D|. Asserted 148,200 times.

**(d) Loops.** At multiples of the period, g equals the start itself:

| start | map | period | ghost at period multiples | q |
|---|---|---|---|---|
| −1 | 3x+1 | 1 | −1 | 1 |
| −5 | 3x+1 | 3 | −5 | 1 |
| −17 | 3x+1 | 11 | −17 | 1 |
| 1 | 3x+1 | 2 | 1 | 1 |
| 76/5 | 3x+1 | 5 | 76/5 | 5 |
| 251/13 | 3x+1 | 8 | 251/13 | 13 |
| −5, −9 | B₃,₂ | 1 | itself | 1 |
| 1 | B₃,₂ | 1 | 1 | 1 |
| 7 | B₃,₂ | 2 | 7 | 1 |
| 13 | 5x+1 | 7 | 13 | 1 |
| 1 | 5x+1 | 5 | 1 | 1 |

### P0.2 Height bound (PROVED, and what it really is)

Write g_t = p_t/q_t in lowest terms. Then

  y₀·q_t − p_t = 2^{K_t}(y₀ − y_t)/gcd(S_t, D_t).

The gcd is odd, so **this numerator keeps the whole 2^{K_t}**. Hence, whenever g_t ≠ y₀:

  **q_t·|y₀ − g_t| ≥ 2^{K_t}.**

Asserted on 2000 random orbits, 80 steps each, across 3x+1, B₃,₂ and 5x+1. The smallest ratio seen was 1,061,847, against a bound of 1.

**The mechanism, in plain terms.** g_t is the fixed point of the periodic word (W_t)^∞, so it agrees with y₀ in the bottom K_t binary digits. A rational that is 2-adically 2^{−K} close to an integer but sits a real distance ε away from it must have denominator at least 2^K/ε. That is the whole theorem. It is the product formula on the single rational y₀ − g_t.

On a relay, |y₀ − g_t| ≤ y₀ + 9, so q_t ≥ 8^t/(y₀ + 9). In the free zone (8^t ≤ y₀) this says nothing, and q_t can be 1: on a pure L-prefix, g = −5 exactly. Past the seam it forces exponential growth.

The brief's pure-Lᵐ sanity check also works exactly. For y₀ = 8^m − 5, y_m − y₀ = 9^m − 8^m = |D_m|, so gcd = |D_m| and q = 1.

---

## E1. The theorem, measured on the record relays (`raw/E1.txt`)

### E1.1 Height blowup past the seam (PROVED, Bucket B)

For any positive integer y₀ and any t with g_t ≠ y₀:
- in general, q_t ≥ 2^{K_t}/|y₀ − g_t|;
- on {L, L′} relays, q_t ≥ 8^t/(y₀ + 9).

The controls:
- **Ghosts −5, −9, −1, −17 and the rational ghosts 76/5, 251/13.** Here g = y₀, so the bound doesn't apply, and q stays at 1, 1, 1, 1, 5 and 13. ✓
- **Diverging 5x+1 (seed 7, 50 bits by t = 200).** The bound holds at every step. ✓ It *must* hold, so it cannot forbid divergence.
- **R₀⁺ = τ − 5.** It has infinite size, so the seam never arrives. ✓

**Where it sits.** The brief is right that it uses three ingredients: odd digits (the gcd), real size (|y₀ − g_t|) and the post-seam horizon (2^K > y₀). But the conclusion, "g_t can't stabilise at a rational", only separates a positive integer from a fixed point of its own word. Infinite positive relays already had that property, so nothing new is excluded.

An infinite relay would need two things at once:
- g_t → y₀ in ℤ₂ (automatic, since y₀ ≡ g_t mod 2^{K_t});
- g_t → y₀ − ξ in ℝ, with ξ the real-tube limit from Build 286.

Rationals of growing height can do both at once, so the bound gives no contradiction.

### E1.2 The seam, measured

**Y19 = 3,566,845,947** (Build 281's record; free zone 10.7 steps, relay of 19 steps):
- q_t = 1 for t ≤ 4, because the word starts L⁴ and g = −5 exactly;
- then q_t = |D_t| (gcd = 1) at almost every step;
- at t = 12 the gcd is 5 (log₂ gcd = 2.32).

**Y70** (Build 293's record; 194 bits, weight 44, free zone 64.7 steps, 70 steps long):

| t | log₂ q_t | log₂ \|D_t\| | log₂ gcd | log₂ lower bound |
|---|---|---|---|---|
| 4 | 4.09 | 11.27 | 7.18 | −181 |
| 20 | 56.07 | 63.25 | 7.18 | −133 |
| 60 | 182.43 | 190.19 | 7.76 | −13.2 |
| 64 | 198.79 | 202.87 | 4.09 | −1.2 |
| 65 | 206.04 | 206.04 | 0 | +1.8 |
| 66 | 196.93 | 209.21 | **12.29** | +4.8 |
| 70 | 221.89 | 221.89 | 0 | +16.8 |

So **q_t doesn't "jump" at the seam**. It was already about |D_t| ≈ 9^t long before. The bound 8^t/(y₀ + 9) only becomes non-trivial at the seam, and it sits far below the truth (about 2^17 against 2^222 at t = 70).

The biggest cancellation on Y70 is 2^12.3 at t = 66, just past the seam.

### E1.3 Approximation exponent, corrected

With the extra D_t removed, |g_{t+1} − g_t| ≈ (8/9)^t·|g_step − g_t|/9, so the real limit is approached at rate (8/9)^t. With q_t ≈ 9^t, that gives

  **μ = log₂(9/8)/log₂9 ≈ 0.0536**, or 0.0566 if q_t ≈ 8^t.

Measured μ_t, taking g_T as the limit:

| relay | range of t | measured μ_t |
|---|---|---|
| Y70 | 15 to 69 | 0.050 to 0.095 |
| Y19 | 10 to 18 | 0.065 to 0.11 |

These sit slightly above the asymptotic value because of constants, and they are falling.

The brief's **1.1133 = (4/3)·log₂3 − 1** comes entirely from the (8/81)^t jump, which is the spurious 1/D_t. The right moral is stronger than the brief's: these ghosts approach their limit *worse* than a random sequence of rationals of the same height, nowhere near 2. That makes approximation-exponent barriers, Roth's included, irrelevant here, not merely "not quite strong enough".

### E1.4 How much cancellation? (MEASURED)

I took 200 random 1000-bit seeds, ran 150 steps each, and looked at gcd(D_t, y_t − y₀):

| map | mean log₂ gcd | gcd > 1000 | largest |
|---|---|---|---|
| B₃,₂ | 0.348 bits | 13 of 30,000 | 615,223 |
| 3x+1 | 0.361 bits | 20 of 30,000 | 40,619 |
| 5x+1 | 0.564 bits | 35 of 30,000 | 274,329 |

Baselines for random pairs (odd 200-bit a, random b):
- with nothing excluded: 0.483;
- with 3 excluded: 0.295;
- with 5 excluded: 0.396.

Exclusion matters because **3 never divides 2^K − 3^U**, and 5 never divides 2^K − 5^U. The real orbits show slightly *more* cancellation than that baseline: +0.05 bits for B₃,₂, +0.07 for 3x+1, +0.17 for 5x+1. There is no sign of "prime-divisor repulsion". The cancellation is essentially random, minus the one excluded prime.

---

## E2. Continued-fraction profile (`raw/E2.txt`, MEASURED)

I used 60 seeds of 2000 bits for each map, and measured the number of partial quotients of g_t divided by ln q_t. For random fractions the expected value is 12·ln2/π² = 0.843.

| map | t = 50 | t = 100 | t = 200 |
|---|---|---|---|
| B₃,₂ | 0.845 | 0.860 | 0.847 |
| 3x+1 | 0.886 | 0.886 | 0.853 |
| 5x+1 | 0.847 | 0.873 | 0.849 |
| random p/q (150 / 300 / 600-bit q) | 0.860 | 0.855 | 0.847 |

- **Sums of partial quotients** are heavy-tailed, as for random fractions. The largest single partial quotient was 5,545,270 (3x+1, t = 200).
- **Forced zone.** I ran small seeds (27, 703, 5x+1 seed 7, Y19, Y70) past their seams and into their cycles. The same 0.6 to 1.1 band appears. Once 27 sits in the cycle {1, 2}, q_t = 2^t exactly.

**No map is distinguished.** This is Bucket C, and the lethal control (5x+1) looks the same as the others.

---

## Lethal-control gauntlet

| control | result |
|---|---|
| 5x+1 (divergent seed 7) | satisfies every identity and the height bound, as it must; same CF profile |
| B₅,₂ | Wronskian and gcd law asserted |
| negative cycles −1, −5, −17 | g = y₀, q = 1 at every period multiple |
| B₃ = accelerated 3x+1 | as 3x+1 |
| B₃,₂ ghosts −5, −9 | q = 1 forever; zero drift on L^∞ and L′^∞ |
| halving wire | S = 0, so g = 0 and q = 1; the bound applies only when y₀ ≠ 0, and then gives q ≥ 2^t/y₀ (here g = 0, \|y₀ − g\| = y₀) |
| rational ghosts 76/5, 251/13 | q = 5 and 13 at period multiples |
| base 4/5 | #406 controls; no prefix-ghost analogue (not applicable) |

---

## Verdict

1. **The Wronskian identity is PROVED**, with the corrected jump g_{t+1} − g_t = 2^{K_t}·d·(g_step − g_t)/D_{t+1}. Zero drift happens exactly when g_step = g_t. On relays the steps are convex, so g_t ∈ [−9, −5].
2. **The gcd law is PROVED:** gcd(S_t, D_t) = gcd(D_t, |y_t − y₀|), and D_t is odd.
3. **The height bound is PROVED:** q_t ≥ 2^{K_t}/|y₀ − g_t|, and on relays q_t ≥ 8^t/(y₀ + 9). It is the product formula, satisfied by every positive orbit including diverging 5x+1 ones, so it **does not touch the empty cell**.
4. **The approximation exponent is about 0.054, not 1.113.** Height-based Diophantine barriers have no grip on prefix ghosts. That explains, from scratch, why the abc and Roth-style oracles of Build 283 never bit.
5. **The CF profile and gcd sizes look random** (MEASURED). The only structure is the excluded prime p.

### Audit 269 placement

| finding | status | bucket | closure axis | empty cell? |
|---|---|---|---|---|
| Wronskian 2^{K_t}(cD_t − dS_t) and the corrected jump | PROVED | A | algebra of affine words | no |
| g_t ∈ [−9, −5] on relays (convex jumps) | PROVED | A | real hull | no |
| gcd(S_t, D_t) = gcd(D_t, \|y_t − y₀\|), D_t odd | PROVED | A (digits) | 2-adic / odd | no |
| q_t·\|y₀ − g_t\| ≥ 2^{K_t} | PROVED | B (size × 2-adic) | product formula | **no**: 5x+1 divergence satisfies it |
| approximation exponent μ ≈ 0.054 (brief's 1.113 retracted) | PROVED (rate) + MEASURED | B | real place | no; it explains why height oracles fail |
| gcd census, slight excess over the p-excluded baseline | MEASURED | C | — | no |
| CF length ≈ 0.85·ln q on all maps | MEASURED | C (killed by 5x+1 control) | — | no |

### Standing benchmarks after 304

All unchanged from 303:
- **Excursion meter:** weight ≤ 23 ⇒ drop within 85 returns.
- **Binge meter:** s_min(70) = 44.
- **#406:** weight ≥ 14, co-weight ≤ D − 6, A_Q ≥ 13, runs ≥ 3, no C₃ power for 8 < n ≤ 10¹⁰.
- **Rung 3a:** 0.925936.
- **Post-seam:** c* = 1.0314.

New this build: the product-formula height bound, and a catalog note that "prefix-ghost heights / Diophantine exponents" is a dead door, because of the 0.054 exponent.
