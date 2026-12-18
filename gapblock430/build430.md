# Build 430: the gap blocks, the forbidden Δ list, and B₅'s "minus one"

## The short version

Two open questions from the archive came apart cleanly, and a third one turned into a sharper question.

1. **B₅'s minus-one law is PROVED for every B ≥ 1.** Exactly 2^(B−1) − 1 of the 2^B legal B₅ tapes leave an odd tank. Here is why:
   - The B₅ map has a mirror, z ↦ −4 − z, that commutes with it and swaps the digits 1 ↔ 3.
   - Inside the window [1, 4^B] the mirror becomes m ↦ 4^B − 4 − m, and it pairs tapes whose tanks add up to 5^B − 4, which is odd. So every pair contains exactly one odd tank.
   - Exactly two tapes fall outside the pairing: the constant tapes `11…1` and `33…3`. They shadow the B₅ map's two negative fixed points, −3 and −1, and both of their tanks are even (5^B − 3 and 5^B − 1).
   - So the count is (2^B − 2)/2. The "single exceptional tape" is really an exceptional **pair**, and it costs exactly one odd tank. Brute force agrees for B = 1 … 10, and 383's transducer data agrees for B = 10 … 30.
2. **Δ = 12 and Δ = 15 are impossible for every cell (PROVED).** The gap depends only on the parity bits from T\* onward. Every one of those bits either follows the greedy word g (the greedy expansion of 3/2 in powers of 2/3) or leaves it in one of two ways:
   - an **overshoot** (a 1 where g has a 0) crosses on the spot;
   - an **undershoot** (a 0 where g has a 1) opens a short detour that dies within 17 steps.

   The whole set of possible gaps is therefore readable from g. The exhaustive tree to depth 16 has 84 nodes, and nothing in it crosses at length 12 or 15. That listing is the proof certificate.
3. **The forbidden list is infinite-looking and lives on g's 1s.** Forbidden Δ ≤ 3000 (exact): **1, 12, 15, 49, 52, 66, 119, 161, 180, 183, 186, 189, 224, 244, 251, 305, 329, 332, 358, 394, 397, …**, 136 values in all. Every forbidden Δ sits on a 1 of g (PROVED: every 0 of g is reachable by an overshoot). The "tiers" 380 saw are just the first three: 12, 15, then nothing until 49.
4. **c\*/c_open = E[(3/4)^Δ] holds exactly, and the number is 0.271235 (COMPUTER-ASSISTED).** I computed the exact joint law of (T_cell, Δ) under uniform parity bits to depth 52. It reproduces 334's c_open = 1.5510452 to 7 digits. The conditional gap law freezes by T_cell ≈ 35. E[(3/4)^Δ] = 0.271235 and the direct c\*/c_open = 0.42070/1.55105 = 0.27124 agree to 5 digits, and 380's measured 0.2713 sits right there. The mean deep gap is 5.27236.
5. **Can η\*(k₀) be rational?** Still OPEN. "Yes, and": the denominator lock can't decide it, and I can show why. η\*(k₀) is **the same parity string summed twice**, once in the reals and once 2-adically: η\* = (τ_real − τ_2adic)/3. The 2-adic sum is just −3k₀. So η\* is rational exactly when the real base-3/2 value of the parity string is rational. That is the same as an eternal rational, and the lock only says its denominators blow up, which cuts both ways.

Folder: `gapblock430/` (`scripts/`, `raw/`, this file).

---

## P0. B₅'s tank law (`scripts/b5tank430.py`, `raw/P0_b5tank.txt`)

**The map in its cleanest form.** B₅'s odd branch sends z ≡ 1 mod 4 to (5z + 3)/4 and z ≡ 3 mod 4 to (5z + 1)/4. Write z = 4a + r with r ∈ {1, 3}. Then

  **T(4a + r) = 5a + r + 1.**

You read off the lowest base-4 digit, drop it, multiply what's left by 5, and add the digit plus one. From that form:
- **Parity of the next value:** T(z) ≡ a mod 2, so T(z) is odd iff z ≡ 5 or 7 mod 8.
- **Shift rule:** T(z + 4k) = T(z) + 5k. Iterated, a legal B-step run gives T^B(z + 4^B·k) = T^B(z) + 5^B·k.
- **The mirror (PROVED):** take z = 4a + r. Then −4 − z = 4(−a − 2) + (4 − r), and 4 − r is again an allowed digit (1 ↔ 3). So T(−4 − z) = 5(−a − 2) + (4 − r) + 1 = −5a − r − 5 = −4 − T(z). The mirror φ(z) = −4 − z commutes with T, and it sends odd to odd, so it maps legal runs to legal runs with the tape digits swapped. Checked on all odd |z| ≤ 4001.
- **Its fixed points:** T(−1) = −1 and T(−3) = −3. They are the two negative cycles, and φ swaps them.

**The count.** For m ∈ [1, 4^B], being legal for B steps depends only on m mod 4^B. There are exactly 2^B legal m, one per tape. N_{B+1}(4^B) counts the legal m whose tank T^B(m) is odd.

- **Pairing.** For legal odd m ≤ 4^B − 5, set m′ = 4^B − 4 − m. It is legal, and since m′ = φ(m) + 4^B, the shift rule gives
  **T^B(m′) = 5^B − 4 − T^B(m).**
  5^B − 4 is odd, so exactly one tank of each pair is odd. The pairing has no fixed point, because m = m′ would force m = 2·4^(B−1) − 2, which is even.
- **The exceptional pair.** The only legal m the pairing misses are 4^B − 3 and 4^B − 1. As 2-adic numbers they agree with −3 and −1 to B base-4 digits, so their tapes are the constant tapes `1…1` and `3…3`. By the shift rule their tanks are −3 + 5^B and −1 + 5^B, **both even**.
- **Total:** (2^B − 2)/2 = **2^(B−1) − 1** odd tanks. ∎

Checks: brute force over every m ≤ 4^B for B = 1 … 10 confirms the legal count, the odd count, the exact pairing identity, and both exceptional tanks (5^B − 3, 5^B − 1). 383's relay histograms (read-only) give N_{B+1} = 2^(B−1) − 1 at every B = 10 … 30.

**So 383's "one tape short of half" is a mirror with two fixed shadows.** Half the tapes would be odd if every tape had a partner. The two tapes that ride the map's own negative cycles have no partner, and both land even.

---

## E1. The gap Δ = T_cell − T\* in greedy-block language

### The reduction (PROVED)

With k_{t+1} = ⌈3k_t/2⌉, ε_t = k_t mod 2 and tail τ_t = Σ_s ε_{t+s}(2/3)^s:
- every start u < T\* has τ_u < 3/2, so none of its finite windows ever reaches 3/2. That means T_cell is decided by windows that start at T\* or later;
- so **Δ is a function of the bit string e = ε_{T\*}, ε_{T\*+1}, …** alone: Δ(e) is the first length j at which some window Σ_{s=u}^{j−1} e_s(2/3)^{s−u} reaches 3/2;
- every e with τ_0(e) > 3/2 actually occurs, with T\* = 0. Any finite prefix is some k₀ mod 2^n, and a tail of 1s pushes τ_0 over. Exact ties τ = 3/2 need an eventually all-ones string, which no k₀ ≥ 1 has.

So **the set of possible gaps is {Δ(e) : τ_0(e) > 3/2}**. A prefix of length i can still reach τ_0 > 3/2 iff S_0(i) + 3(2/3)^i > 3/2. In integers that is 2A_i + 2^(i+1) > 3^i, where A_i = Σ_{s<i} e_s 2^s 3^(i−1−s).

### Remainders and the greedy word

Give each window a remainder r = (3/2 − its partial sum)·(3/2)^length:
- it starts at r = 3/2 and updates r ↦ (3/2)(r − e);
- it **crosses** when r ≤ 0;
- it can **never** cross once r ≥ 3, because then (3/2)(r − 1) ≥ 3.

The start-0 window has to keep r < 3 for the string to stay "alive".

The **greedy word** g takes e = 1 whenever r ≥ 1. It is the greedy expansion of 3/2 in powers of 2/3:

g = `101000001001001010000000001000000100001000000100100101…`

This is the same word as 392's g (the greedy expansion of 1 in base 3/2), shifted by one place. Along g every remainder stays in [0, 3/2), so no window of g ever crosses.

**Overshoot (PROVED).** At any position p where g_p = 0, the remainder is below 1. Put a 1 there and the start-0 remainder becomes (3/2)(r − 1) < 0, so the string crosses at length p + 1, and nothing crossed earlier. So **Δ = p + 1 is possible for every 0 of g.**

**Undershoot.** At a position q where g_q = 1, put a 0 instead. The start-0 remainder jumps to (3/2)r ∈ [3/2, 9/4), and the string goes into a **detour**: it must stay alive (r < 3) and avoid every window crossing until it finally crosses. I followed every continuation of every undershoot exactly, for every q < 1200 (`scripts/detour430.py`, `raw/E1_detours.txt`):
- **every detour ends within 17 steps** (lifetimes 3, 5, 6, 7, 8, 9, 11, 12, 14, 17);
- it crosses at offsets j − q ∈ {3, …, 12, 14, 15, 17}.

Each detour is a short greedy-like run of its own: either "skip a 1, then 011" or "skip a 1 and ride a short greedy stretch".

**So the gap set, in block language, is:**

  **Δ ∈ { p + 1 : g_p = 0 } ∪ ⋃_{q : g_q = 1} J(q)**, where J(q) ⊂ [q + 3, q + 17] is the crossing set of the undershoot detour at q.

A value j is forbidden iff g_(j−1) = 1 **and** no detour from a 1 of g in the last 17 places lands exactly on j.

### Δ ≠ 12 and Δ ≠ 15 (PROVED, finite certificate)

Both 11 and 14 are 1-positions of g (g = `1 0 1 0 0 0 0 0 1 0 0 [1] 0 0 [1] 0 1 …`), so no overshoot reaches 12 or 15. The only undershoots that could reach them start at the 1s at q = 0, 2, 8 and 11. Their exact crossing sets are:

| undershoot at q | J(q) |
|---|---|
| 0 | {3, 5} |
| 2 | {5, 6, 7, 8, 9, 10} |
| 8 | {11, 13} |
| 11 | {14, 16} |

Neither 12 nor 15 is in any of them. ∎

The full alive tree to depth 16 has 84 nodes and is printed in `raw/E1_tree16_certificate.txt`; it is short enough to check by hand. At length 11 exactly two strings are alive: the greedy prefix `10100000100` and the q = 8 detour `10100000010`. Their four children at length 12 are 3 alive, 1 dead, and **0 crossing**. At length 14 there are again two alive strings, and their four children at length 15 are again 3 alive, 1 dead, and **0 crossing**.

### The exact forbidden sequence (COMPUTER-ASSISTED to Δ ≤ 3000)

Two independent engines agree on every value up to 1199: the word tree (`gapset430.py`, `gapdfs430.c`) and the live-window state machine with merged states (`gapset2_430.py`). The frontier never holds more than 5 states.

**1, 12, 15, 49, 52, 66, 119, 161, 180, 183, 186, 189, 224, 244, 251, 305, 329, 332, 358, 394, 397, 428, 431, 434, 455, 467, 474, 477, 480, 513, 584, 601, 657, 660, 672, 708, 711, 725, 732, 735, 742, 768, 781, 784, 787, 814, 830, 845, 911, 918, 926, 943, 960, 971, 1006, 1072, 1075, 1082, 1094, 1101, 1104, 1147, 1165, 1168, 1183, 1207, 1237, 1249, 1264, 1277, …** (136 values ≤ 3000; full list in `raw/E1_gapset_3000.txt`).

- Every forbidden Δ sits on a 1 of g (PROVED for all Δ). 136 of g's first 600 ones are forbidden.
- Counts per range are 21 (≤ 400), 33 (401–1000), 43 (1001–2000) and 39 (2001–3000). That is a steady ~4.5% of all integers, so the sequence looks infinite (MEASURED; OPEN as a proof).
- **The runs of 3** (180, 183, 186, 189; 428, 431, 434; 1423, …, 1435) sit exactly on g's `100100100…` stretches. There every undershoot detour is the short {q + 3, q + 5} kind, so the 1s in the middle of the run have nobody to reach them.

That is 380's tier picture with the mechanism attached. The "three-letter block" hunch was right: it is the `100` block of g.

---

## E2. The constant and the rational question

### c\*/c_open = E[(3/4)^Δ], exactly (`scripts/gaplaw430.py`, `raw/E2_gaplaw_52.txt`)

**Phase 1** counts every crossing-free parity string by its live-window state (age, remainder). This is exact, there are 150 states at depth 52, and it gives P(T_cell = n).

**Phase 2** handles what happens at the first crossing. It follows every earlier-started live window under uniform bits for 32 more steps, because one of them may still cross later and that would move T\* earlier. The unresolved mass is 1.6·10⁻⁶.

| quantity | value |
|---|---|
| P(T_cell > 52)·(4/3)^52 | **1.55104518** (334's c_open = 1.5510452) ✓ |
| conditional gap law π_n = law of Δ given T_cell = n | frozen to 5 digits from n ≈ 35 |
| π(2 … 16) at n = 50 | .12389, .15286, .12953, .21293, .09559, .11618, .09650, .01611, .01808, .01995, **0**, .00642, .00588, **0**, .00187 |
| mean deep Δ | **5.27236** (380: 5.27) |
| **E[(3/4)^Δ]** | **0.271235** |
| c\* from P(T\* > 30)·(4/3)^30 | 0.42070 (380: 0.4208) |
| **c\*/c_open direct** | **0.27124** |

The identity holds because Δ's law given T_cell = n converges. Then P(T\* > t) = Σ_j P(Δ = j, T_cell > t + j) → c_open·Σ_j π_j(3/4)^(t+j). The two sides agree to 5 digits. Status: COMPUTER-ASSISTED, with the convergence of π_n MEASURED. 380's 0.2707 used pooled deep cells (T_cell ≥ 10). Those include the still-settling n = 10 … 20 laws (E = 0.2736 at n = 10), which explains the small offset.

### Can η\*(k₀) be rational? (OPEN, with a sharper statement)

**The double-sum identity (PROVED).** From k_{t+1} = (3k_t + ε_t)/2 you get k_t = (2k_{t+1} − ε_t)/3. Unrolling that 2-adically, where 2^t k_t/3^t → 0, gives

  **k₀ = −(1/3)·Σ_s ε_s (2/3)^s   (summed in the 2-adics).**

And η\* = k₀ + (1/3)·Σ_s ε_s (2/3)^s (summed in the reals). So

  **η\*(k₀) = (τ_real(ε) − τ_2adic(ε))/3:** one digit string, summed in two worlds.

Consequences:
- **An eventually periodic parity string gives η\* = 0.** Its two sums are the same rational, so every cell k₀ ≥ 1 has an aperiodic parity string (PROVED).
- **η\* is rational iff τ_real(ε) is rational.** The 2-adic side is the integer −3k₀. So the question is: can the real value of a cell's parity string, read in base 3/2, be rational?
- **The lock theorem can't answer that.** For η\* = A/B the offset δ_t = τ_t/3 has exact denominator 2^(a + t − v₂(A))·3^(…)·Q, so it grows by one power of 2 per step. That rules out a pigeonhole argument but forbids nothing. A real number in [0, 1] can have any denominator, and 380's ghost-locked family lives N + 1 steps with a fixed odd part. The lock is a speed limit, not a wall.
- **What a rational η\* would have to do.** For η = A/B rational and every t, frac((3/2)^t η) < 2/3 whenever ⌊(3/2)^t η⌋ is even, and ≥ 1/3 whenever it is odd. That is an eternal rational. 380's census (B ≤ 500, η < 10⁴) has none living past 28 steps. OPEN.

---

## Controls

| control | result |
|---|---|
| C1: B₅ brute force vs the mirror proof, B = 1 … 10 | counts, pairing identity and exceptional tanks all exact ✓ |
| C2: 383's relay data (read-only), B = 10 … 30 | N_{B+1} = 2^(B−1) − 1 at all 21 B, and 2^B legal tapes ✓ |
| C3: forbidden-gap engines: word tree (Python big integers, C __int128) vs merged live-window states vs per-undershoot detours | identical lists on the shared ranges (to 40, 400 and 1199) ✓ |
| C4: lethal control for the gap law: c_open must reappear | 1.55104518 against 334's 1.5510452 ✓; Δ = 12, 15 have exactly zero mass in the law ✓ |
| 380 cross-check | 380's 10⁹-cell histogram has zeros at exactly 12 and 15; its pooled deep shares sit within 0.008 of π (380 pools the unsettled n = 10–20 laws) ✓ |
| `blindspot_harness.py --selftest` | SELFTEST PASSED (`raw/CTRL_harness_selftest.txt`) ✓ |

## Claim ledger

| claim | tag |
|---|---|
| N_{B+1}(4^B) = 2^(B−1) − 1 for all B ≥ 1, via the mirror z ↦ −4 − z and the exceptional pair (constant tapes, tanks 5^B − 3 and 5^B − 1) | **PROVED** |
| Δ depends only on bits from T\* on; gap set = {Δ(e) : τ_0(e) > 3/2} | PROVED |
| every j with g_(j−1) = 0 is a possible gap (overshoot) | PROVED |
| Δ = 12 and Δ = 15 never occur, for any k₀ | **PROVED** (finite certificate) |
| forbidden gaps ≤ 3000: 136 values starting 1, 12, 15, 49, 52, 66, 119, … | COMPUTER-ASSISTED |
| undershoot detours end within 17 steps (q < 1200) | COMPUTER-ASSISTED; uniform bound OPEN |
| infinitely many forbidden gaps (~4.5% density) | MEASURED / OPEN |
| c\*/c_open = E[(3/4)^Δ] = 0.27124; π frozen; mean gap 5.27236 | COMPUTER-ASSISTED |
| η\* = (real sum − 2-adic sum)/3; periodic strings give 0 | PROVED |
| some η\*(k₀) rational | OPEN |

## Welds for later

1. **A uniform detour bound.** Prove that an undershoot detour dies within 17 steps for every q. Then the forbidden rule is a pure 17-letter window rule on g plus remainder data, and "infinitely many forbidden gaps" should follow from g having infinitely many `1001001` stretches.
2. **The minus-one law on other maps.** The mirror trick needs a map with T(c − z) = c − T(z) and two fixed shadows. The 9/8 relay has digits {3, 7} and its own negative cycles. Does it have a mirror, and is its over-dispersion the cost of not having one?
3. **Rational η\* as a two-world problem.** A string whose real base-3/2 value is rational has to satisfy infinitely many congruences 2-adically. Try a finite-automaton search: for each small denominator, does any string keep both the real and the 2-adic remainder bounded?
