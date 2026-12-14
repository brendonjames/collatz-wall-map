# Build 285: The tank-weight inequality, log-log windows on B₃,₂, cyclotomic sumset ghosts, and #406 weight 10

**Bottom line.**

1. **#406 weight 10 is closed, so the weight floor moves from ≥ 10 to ≥ 12 (COMPUTER-ASSISTED, independently re-verified).** No power 2ⁿ with n > 8 has a base-3 string of only 0s and 1s with exactly ten 1s. Weight 11 is impossible on parity grounds: the digit sum has the same parity as 2ⁿ, which is even. So a counterexample now needs **at least twelve 1-trits**.
   - The certificate has 19 rows and took 26 minutes.
   - The pattern that stalled Build 282, {2} with 8 free terms, dies in one fiber row: base modulus 162, extras 487 · 139969, one survivor, and that survivor doesn't lift.
   - The hardest part was a real integer shadow, `2²⁴ = 1 + 3² + 3⁶ + 3⁸ + 2·3¹⁰ + 3¹¹ + 3¹² + 3¹³ + 3¹⁵`. That is a genuine weight-10 identity, except one trit is a 2 instead of two separate 1s.
     - No congruence can ever kill it, because it is true.
     - The search tree has to separate the two copies of 3¹⁰ by refining one level at a time.
     - Once separated, the leftover is a ghost that matches n = 24 on 9 trits of n but not the 10th. It took a prime that reads n to 10 trits to kill it: 472393 = 2³·3¹⁰ + 1, whose 2-order is exactly 3¹⁰.
   - Weight 8 re-proves in 76 s, against 19 min in Build 282.

2. **Your tank-weight hunch is exactly right, and the constant is sharp (PROVED).** For every positive integer y and every c ≥ 1, v₂(y + c) ≤ S₂(y) + S₂(c − 1). For the two tanks, c = 5 and c = 9, both have c − 1 a single bit, so **max(v₂(y+5), v₂(y+9)) ≤ S₂(y) + 1**. Equality holds on y = 3, 11, 27, 59, … and 7, 23, 55, ….
   - The mechanics fit in one line. A deep tank means the low bits of y equal −c, which is the bitwise complement of c − 1. A complement of a sparse number is mostly 1s, and every one of those 1s is a bit you pay for in S₂(y).
   - **The ceiling over many steps is linear in m, not exponential (PROVED).** Along any word of m relay steps, S₂(y_m) ≤ (3.17m + 1)·S₂(y₀) + 6.17m.
   - **The real growth is far tamer (MEASURED).** The weight can roughly double once, with a max ratio of 1.9 after one step. After that it saturates: over 15 steps the max ratio stays at 4–5 and the absolute gain at 8–11 ones. Nothing compounds.

3. **The binge cost is exact, and it is much cheaper than "3 bits per step" (COMPUTER-ASSISTED).** s_min(m) is the least binary weight of any seed that runs m long steps.
   - s_min = 2, 4, 4, 6, 6, 8, 8, 9, 10, 10 for m = 1–10; 17 at m = 20; 27 at m = 40.
   - Pure L^m or L′^m costs 3m − 1 (not the brief's 3m − 2). Mixed words cost far less, 0.675 bits per step at m = 40 and still falling.
   - A HEURISTIC branching-walk model predicts the limit is about 0.52 bits per step.
   - So a long binge needs a seed whose weight grows linearly with the binge length, and the slope is about ½, not 3.

4. **No window of length o(log y) can certify B₃,₂ with any potential log₂ y + α·S₂ + β₅·v₂(y+5) + β₉·v₂(y+9) (PROVED).** Four explicit families (doubling gadget, L′ collapse, recharge, L-run) beat every coefficient choice. They were evaluated exactly on 44 of 55 test cases; the other 11 need more than 2¹⁷ bits to fit. Build 270's one-step-per-bit window is the right order. Your log-log window idea breaks here, and the witnesses show exactly where.

5. **Cyclotomic ghosts are classified (PROVED).**
   - A p-tuple of exponents in arithmetic progression with step ord₃(ℓ)/p cancels mod ℓ.
   - The **parity shield**: no such tuple vanishes mod 2^J for J ≥ 3.
   - **Even-shift invisibility**: when the step is even, a triple equals one single power of 3 mod 2^J, so the 2-adic filter can't see it. That is the 487 ghost (step 162), and it explains why 487 alone never kills anything.
   - Base 5: weights 2, 4 and 6 all die to the sieve alone. A mod-4 parity argument independently kills every w ≢ 0 mod 4.

**Standing wall:**
- Loop floor 10,781,274 ups and #406 count ≤ 2N^(log₃2) are unchanged.
- **#406 weight floor ≥ 12** (was ≥ 10).
- Counterexample annihilator order ≥ 11 and A_Q(W₃(2ⁿ)) ≥ 8 are unchanged.

**No wall break.** Everything closed here is still a bounded description: a fixed number of 1-trits, or a finite binge. The empty cell (an infinite B₃,₂ relay, an aperiodic 3x+1 orbit, an unbounded-weight 2ⁿ) is untouched. What this build adds is a price tag. An infinite relay needs infinite binary weight, which only the 2-adic ghosts −5 and −9 have. A finite seed pays about ½ bit per long step, and its weight can't keep pace because it only grows linearly and in practice saturates.

Folder: `logwindow285/`.
- Scripts in `scripts/`:
  - `tank285.py`: modes `P0` and `E1`.
  - `mitm285.py`: the two-key meet-in-the-middle engine, the bitset prefilter, and the fiber (base + lift) engine.
  - `wdriver285.py W KMAX TL`: the pattern-tree driver.
  - `verify285.py W`: the independent checker.
  - `e3_285.py`: base-5 sieve and ghost table.
- Output in `raw/`. Run `python3 -I scripts/<name>.py …` from `logwindow285/`.
- All arithmetic is exact: Python integers, Fraction, and two-key int64 residues with every modulus < 2⁶². The only real-number items are the growth-ratio table and the branching-walk velocity, and both are tagged MEASURED or HEURISTIC.

---

## P0. Premise checks (`raw/P0.txt`)

### P0.1 The tank-weight inequality (PROVED, sharp)

Let v = v₂(y + c). Then y ≡ −c mod 2^v.
- If 2^v ≥ c, the low v bits of y are 2^v − c = (2^v − 1) − (c − 1). That is c − 1 with every bit flipped inside a v-bit box, so it has exactly v − S₂(c − 1) ones. Those ones are bits of y, so **S₂(y) ≥ v − S₂(c − 1)**.
- If 2^v < c, only finitely many v are possible, and a finite check shows a short tank never beats the formula for any c ≤ 64.

The worst case is y = 2^v − c with nothing above it, which hits v₂(y+c) − S₂(y) = S₂(c−1) exactly. So **C(c) = S₂(c − 1)**:

| c | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | **9** | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C(c) | 0 | 1 | 1 | 2 | **1** | 2 | 2 | 3 | **1** | 4 | 1 |

This was brute-force checked for all y < 2²⁴ at c = 5 and c = 9, and for all y < 2¹⁶ at every c ≤ 64.

Your "+1" is the truth. The tanks −5 and −9 are the cheapest deep tanks there are (apart from c = 1, 2^k + 1), because 4 and 8 are single bits. The reading I'd keep: **depth in a tank is paid for in ones, one for one.** The 2-adic ghosts −5 = …11011 and −9 = …10111 have infinite depth *and* infinite weight, so the inequality is vacuous for them. It bites only on finite strings, which is the point.

### P0.2 The composite map and the multi-step ceiling (PROVED)

Along any word of m return steps:

  2^K·y_m = 3^U·y₀ + S_W.

The per-letter increments of (U, K) are H (0,1), S (1,2), L (2,3) and L′ (2,3), and S_W updates as S_W ← 3^(ΔU)·S_W + c·2^(K_before). This was checked exactly on 10,000 seeds × 40 steps.

**How big is S_W?** Put ρ = S_W / (3^U 2^K). Each step gives ρ′ ≤ ρ/2 + c/(3^(ΔU) 2^(ΔK)), and that last term is at most 1/8 (it is exactly 1/8 for L′). Starting from ρ = 0, **ρ < 1/4 forever**. So bitlength(S_W) ≤ U·log₂3 + K − 1 ≤ 6.17m − 1. Measured, S_W never gets closer than 2.17 bits to the cap.

**The ceiling.** S₂ is subadditive and S₂(2^K·y_m) = S₂(y_m). Write y₀ as S₂(y₀) powers of 2. Each one, times 3^U, has weight at most bitlength(3^U). That gives

  **S₂(y_m) ≤ (⌊U log₂3⌋ + 1)·S₂(y₀) + ⌊U log₂3⌋ + K − 1 ≤ (3.17m + 1)·S₂(y₀) + 6.17m.**

The bound held at every step of all 10,000 trajectories. The same argument gives (1.585m + 1)·S₂ + 2.585m for 3x+1, and the analogue with log₂5 for 5x+1.

**True growth (MEASURED, all y₀ < 2²⁰):**

| m | 1 | 2 | 3 | 4 | 5 | 8 | 10 | 13 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| max S₂(y_m)/S₂(y₀) | 1.9 | 2.8 | 3.25 | 4.0 | 4.33 | 4.0 | 4.0 | 4.5 | 5.0 |
| max S₂(y_m) − S₂(y₀) | 9 | 10 | 10 | 11 | 11 | 10 | 9 | 10 | 8 |

The big ratios all come from 2- and 3-bit seeds. The absolute gain never tops 11. Build 282's doubling family 8·2^j(4^k − 1)/3 + 3 (k = 30) shows the shape most clearly: 32 → 61 in one step, then a slow leak back down to 28 over 30 steps, and never a second doubling.

So yes, and: **weight behaves like a battery with one big surge and then a leak**, not a compounding pump. The proved ceiling is linear in m with slope ~3 per step. The measured behaviour is a one-time jump of ~10 bits.

---

## E1. Binge caps and the window no-go (`raw/E1.txt`)

### E1.1 s_min(m): the exact price of a binge (COMPUTER-ASSISTED)

A seed runs a given word W of m long steps (each L or L′) iff y₀ ≡ r_W mod 8^m, because each letter fixes 3 more bits. Every such seed has the m·3 low bits of r_W, so **S₂(y₀) ≥ S₂(r_W)**, with equality at y₀ = r_W. So s_min(m) = min over all words of S₂(r_W) is the exact least weight of anything that binges m steps.

| m | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 15 | 20 | 25 | 30 | 35 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| s_min | 2 | 4 | 4 | 6 | 6 | 8 | 8 | 9 | 10 | 10 | 14 | 17 | 20 | 22 | 26 | 27 |
| per step | 2.0 | 2.0 | 1.33 | 1.5 | 1.2 | 1.33 | 1.14 | 1.13 | 1.11 | 1.0 | 0.93 | 0.85 | 0.80 | 0.73 | 0.74 | 0.675 |

- For m ≤ 20 this is exhaustive over all 2^m words. For m = 21–40 it uses a best-first search, which is exact because the weight of the forced prefix only grows.
- For m ≤ 6 it was cross-checked by brute force over all y < 8^m.
- The cheapest words mix the letters, e.g. `LllLlLllLLLllllllLLLllLLLLlLllLLLLLLllLL` at m = 40 (l = L′).
- **Pure L^m costs 8^m − 5, weight 3m − 1, and so does L′^m.** That is the single-ghost cost: three bits per step, minus the one free bit from P0.1.

**Why mixing is cheap (HEURISTIC, E1.1c).** At each step the next 3 bits for L and for L′ differ only in the bit of value 4. So the two children of a node cost u and u + 1, where u is a 0–2 coin count. Treat the y_m mod 8 as fresh coins and this is a branching random walk with two children. Its minimum advances at about **0.522 per step**, against 0.675 measured at m = 40 and still drifting down. The O(log m) correction is why the measured value hasn't arrived yet.

### E1.1b Binge caps (PROVED from P0 + E1.1)

- (a) A run of m consecutive L steps needs S₂(y₀) ≥ 3m − 1, and the same holds for L′.
- (b) Any mixed relay of m long steps needs S₂(y₀) ≥ s_min(m).
- (c) Combined with P0.2: a seed of weight s₀ has weight at most (3.17t + 1)s₀ + 6.17t at step t. So it can't *start* an m-binge at step t until that number reaches s_min(m).

This is your energy budget, made literal. A binge is a withdrawal of about ½ to 3 bits per step from the weight account. The account can only be topped up linearly, and in practice it saturates after one surge.

**E1.3 check (brief's sparse seed 2^N + 3):** the binge stops after one L for N = 10, 20 and 50, as the brief said.

### E1.2 No sublinear window certifies B₃,₂ (PROVED; witnesses exact)

Take Ψ(y) = log₂ y + α·S₂(y) + β₅·v₂(y+5) + β₉·v₂(y+9) and a window W(y) = o(log₂ y). For every real (α, β₅, β₉) there are y with Ψ(R^W y) − Ψ(y) as large as you like. The four witness families:

| Sign case | Witness | What happens | ΔΨ |
|---|---|---|---|
| α > 0 | 2^(W−1)·(2^N + 8·2^j(4^k − 1)/3 + 3) | W − 1 halvings, then one L doubles weight k+3 → 2k+3; 2^N keeps the length | −(W−1) + log₂(9/8) + αk |
| α < 0 | 2^(W−1)·(2^N + 2^k − 1) | L′ collapses weight k+1 → 4 | −(W−1) + log₂(9/8) + \|α\|(k−3) |
| α = 0, β > 0 | 2^W·(2^(N−1) − 5) (or −9) | W halvings land on a tank of depth N − 1 | −W + β(N−1) |
| α = 0, β ≤ 0 | 2^N − 5 | W straight L steps drain the tank 3 bits per step | 0.17W + 3\|β₅\|W |

Each witness needs only N ≳ W/min(|α|, |β|, …) bits, so any W = o(log y) loses. Evaluated exactly for W ∈ {⌈log log⌉, ⌈3 log log⌉, ⌈√log⌉, ⌈log^0.9⌉, ⌈log/20⌉} × 11 coefficient choices:
- **44 of 55 have ΔΨ > 0 at N ≤ 2¹⁷ bits.**
- The other 11 (small coefficients with the two near-linear windows) need N beyond 2¹⁷.
- For a truly *linear* window with a large enough coefficient the witnesses don't exist at all. That is the expected boundary: a linear window is the right order.

Your log-log window had a good instinct behind it: the tank inequality says the junk you can hide is only one bit per tank. It breaks because a potential that counts weight must see the weight *change*, and the doubling gadget and L′ collapse change it by k in one step while costing only one log-bit. A window has to be at least as long as the battery is big, and the battery can be as big as log y.

---

## E2. #406 weight 10 by fibered meet-in-the-middle (`raw/w*_cert285.json`, `raw/W*_verify285.txt`)

### The engine

The question is whether 2ⁿ = 1 + 3^(e₁) + … + 3^(e_(w−1)) has a solution with distinct e_i > 0 and n > 8. The pattern tree fixes which small exponents ≤ k are used (the pattern E) and leaves r = w − 1 − |E| free exponents > k. Fixing the small part pins n mod 2·3^k through the 3-adic side. Each node is then killed by a modulus M = 2^J·∏ℓ over primes ℓ whose 3-order divides a period L, by showing no r-multiset of residues mod L hits the target.

- **Plain rows:** a two-key int64 meet-in-the-middle. The h-fold multiset sums are sorted on key 1, a bitset prefilter mod M₀ ≤ 2²⁹ comes first (7.5× faster), and key 2 confirms.
- **Fiber rows** for the heavy nodes:
  - A base stage (L_b = 162, nine primes 7, 13, 19, 37, 109, 163, 433, 1297, 3889, about 2⁶⁵) lists *every* surviving residue multiset.
  - A lift stage tries every lift e_i = u_i + 162·v_i up to a larger period L_x against extra primes, by a second meet-in-the-middle.
  - The rule of thumb that made it work: **the combined extra modulus must be far bigger than the lift space f^r**, where f = L_x/162.

### Weight 6 and 8: cross-checks

- w = 6 closes in 10 rows, in under a second.
- **w = 8 closes in 12 rows, in 76 s** (Build 282 took 19 min). Its one fiber row is (1,2) at level 6, with extra 139969 and 1 survivor that doesn't lift.
- Both are verified by `verify285.py`.

### Weight 10: closed (COMPUTER-ASSISTED)

```
DEAD  level 2 ()            free 9: L=48 J=6 9 primes, M~2^59
DEAD  level 2 (1,)          free 8: L=12 J=4 4 primes, M~2^20
DEAD  level 6 (2,)          free 8: FIBER 162 + [487, 139969]                 (Lx=972)    1 survivor, 0 lifts
DEAD  level 8 (2,6)         free 7: FIBER 162 + [487, 139969, 17497, 52489]   (Lx=8748)   1 survivor, 0 lifts
DEAD  level 10 (2,6,8)      free 6: FIBER 162 + [472393, 629857, 139969]      (Lx=78732)  1 survivor, 0 lifts
DEAD  level 10 (2,6,8,10)   free 5: FIBER 162 + [472393, 629857, 139969]      (Lx=78732)  1 survivor, 0 lifts
DEAD  level 9 (2,6,8,9) · level 7 (2,6,7) · level 5 (2,5) · level 4 (2,4): plain, L=12
DEAD  level 5 (2,3)         free 7: FIBER 162 + [1459] (0 survivors) · (2,3,5), (2,3,4): plain
DEAD  level 6 (1,2)         free 7: FIBER 162 + [139969]                      (Lx=972)    2 survivors, 0 lifts
DEAD  (1,2,6), (1,2,5): L=12 · (1,2,4), (1,2,3): L=162, 2^65 · (1,2,3,4): L=81
weight 10: ALL PATTERNS DEAD; certificate rows 19; time 1549 s
```

**Independent verification (`raw/W10_verify285.txt`, 403 s): VERIFIED.**
1. **Coverage:** every 9-subset of {1..16} lands in exactly one row.
2. **Rows re-run:**
   - Plain rows are re-run with the two keys swapped and the opposite split.
   - Fiber rows have every base survivor re-summed exactly.
   - Lifts are brute-forced over all f^r vectors where f^r ≤ 3·10⁶. Otherwise they are re-checked by an opposite-split hash join, which is a separate code path from the driver's sorted search.
3. **Planted controls:** 399 planted weight-10 solutions of c·2ⁿ = 1 + 9 powers of 3 (c < 6·10⁵) all survive their rows, so the rows don't over-kill.
4. **Brute force:** 2ⁿ has only trits 0 and 1 for n ≤ 3000 exactly at n = 0, 2, 8.

### The 2²⁴ shadow: the most interesting part of the run

Among all 2ⁿ with n < 80, the ones with base-3 digit sum ≤ 10 are n ≤ 14 and **n = 24**. And

  2²⁴ = 1 + 3² + 3⁶ + 3⁸ + **2·3¹⁰** + 3¹¹ + 3¹² + 3¹³ + 3¹⁵.

That is a weight-10 #406 solution in every respect except one: a single trit is 2. The sieve works on multisets of exponents, so this is a real solution of the relaxed equation. **No congruence will ever kill it, because it's true.** It sits in the branch (2,6,8) as the multiset (10,10,11,12,13,15). Three things happened:

1. At level 9 it survived every row, correctly.
2. Refining to level 10 splits "10 is used once" from "10 is not used". Now the true identity is excluded from *both* children, because neither allows 3¹⁰ twice. What's left is its **shadow**: one copy of 10 replaced by some 10 + 162t, which every base prime (3-order | 162) sees as identical.
3. The shadow agrees with n = 24 mod 2·3⁹ but not mod 2·3¹⁰. So killing it needs a prime that reads n to **10 trits**, one with 3¹⁰ | ord_ℓ(2). The cheapest is **472393 = 2³·3¹⁰ + 1**, with 2-order exactly 3¹⁰ = 59049 and 3-order 78732. Pairing it with 629857 (same 3-order) and 139969 gives a modulus of about 3·10¹⁷ against a lift space of 486⁶ ≈ 10¹⁶, and both level-10 children die.

The same thing, one level shallower, is why the (2,6) node needed the four-prime extra at level 8.

**In your language:** the near-miss 2²⁴ throws a shadow down the search tree, and each level deeper the shadow gets one trit sharper. You need a "lens" prime ground to exactly that trit to burn it off. This tells us what weight 12 will cost. Any n whose trit string has digit sum ≤ 12 with a few 2s becomes a shadow anchor, and its depth in the tree sets how many trits the lens must read.

---

## E3. Base-5 control and the ghost classification (`raw/E3.txt`)

### E3.1 Base 5 {0,1} (PROVED + COMPUTER-ASSISTED)
- Exhaustive: 2ⁿ has only base-5 digits 0 and 1 for n ≤ 5000 only at n = 0.
- **Mod-4 parity (PROVED):** 5 ≡ 1 mod 4, so a {0,1} string's value ≡ its weight mod 4. For n ≥ 2 that forces w ≡ 0 mod 4. One level up, mod 8 with an odd number of odd exponents, it forces w = 4 to use an odd count of them.
- **The sieve alone, with no parity input, kills weights 2, 4 and 6** (w = 4 needs L = 200 with six primes, about 2⁵⁰; the others are trivial).
- Planted control: 12 planted solutions of c·2ⁿ = 1 + 3 powers of 5 all survive their 9 row tests.

### E3.2 Cyclotomic sumset ghosts (PROVED)
- **Progression lemma.** If p | o = ord_ℓ(3) and s = o/p, then 3^s is a primitive p-th root of 1 mod ℓ, so 3^e + 3^(e+s) + … + 3^(e+(p−1)s) ≡ 0 mod ℓ. Any p free exponents in that progression vanish mod ℓ, so the r-fold sumset mod ℓ contains the (r−p)-fold one. This is the mechanism behind every "this prime suddenly stops helping" moment.
- **Parity shield.** No such tuple vanishes mod 2^J for J ≥ 3. For odd p it is a sum of p odd numbers. For p = 2, 1 + 3^s ≡ 0 mod 8 would need 3^s ≡ 7, but powers of 3 are 1 or 3 mod 8. So a ghost is never *total* in a sieve that carries 2^J.
- **Even-shift invisibility.** If 2^(J−2) | s, then 3^s ≡ 1 mod 2^J and a triple equals 3·3^e = 3^(e+1) mod 2^J. It looks *exactly* like one free term to the 2-adic filter and to every prime with 3^s ≡ 1, while it is 0 at ℓ.

The table covers every prime in the w = 6, 8 and 10 certificates:
- **Invisible cube-root ghost** (even step): 7, 19, 37, 73, 163, 487, 1297, 1459, 2917, 139969, 472393, 629857.
- **Visible** (odd step): 13, 109, 433, 3889, 17497, 52489.

487 (step 162) is the classic case. Its triples hide from 2^J and from every base prime with 3-order | 162, which is why 487 alone never killed an anchor. The primes that actually did the killing (139969, 472393) aren't ghost-free. They work because their **2-order carries a high power of 3**, so they pin n to extra trits. **Killing power comes from the 2-side 3-adic depth, not from avoiding ghosts.**

---

## Lethal-control gauntlet

| Control | P0 (tank inequality, S₂ ceiling) | E1 (s_min, window no-go) | E2 (#406 sieve) | E3 (base 5, ghosts) |
|---|---|---|---|---|
| **5x+1** | Same composite-map ceiling with log₂5 holds, and 5x+1 still runs away. **The ceiling is fate-blind**: it bounds weight, not descent | Not run | n/a | n/a |
| **−1, −5, −17** | Negative = infinite 2-adic weight, so the inequality is vacuous (C(1) = 0 matches the −1 fixed point of B₃) | The ghosts −5 and −9 are the *only* infinite binges, at infinite weight, consistent with s_min → ∞ | n/a | n/a |
| **B₃** | v₂(y+1) ≤ S₂(y) (C(1) = 0), sharp at 2^k − 1 | Single-ghost binge cost is 2^k − 1 weight k: same 1-bit-per-step pattern | n/a | n/a |
| **B₃,₂** | Holds (the target) | Exact s_min; no-go proved | n/a | n/a |
| **Plain halving** | S₂ invariant; trivially obeys | No binges | n/a | n/a |
| **Base 4** | n/a | n/a | 2ⁿ is always {0,1} in base 4, so a correct engine must not kill it. Build 282's base-4 control stands. Here the 399 (w10) and 1111 (w8) planted solutions all survive their rows | n/a |
| **Base 5** | n/a | n/a | n/a | w = 2, 4, 6 killed by the sieve alone; parity proof agrees |
| **76/5, 251/13** | Periodic 2-adic expansions, infinite weight, vacuous | Ghost-type, infinite binges only | n/a | n/a |
| **Planted large solutions** | n/a | n/a | Every planted solution survives (w8 and w10) | 12/12 survive (base 5) |
| **The 2²⁴ near-miss** | n/a | n/a | Survives every congruence (correct). Dies only by refinement + a 10-trit lens | Explained by E3.2 + 3-adic depth |

---

## Verdict and Audit 269 placement

1. **Tank-weight inequality and the linear S₂ ceiling: PROVED.** Both are fate-blind arithmetic (5x+1 obeys them too), so they are Bucket A tools, not descent proofs.
2. **Binge pricing:** a long relay of m steps costs ≥ s_min(m) bits of weight, exact to m = 40, ≈ ½ bit per step asymptotically (HEURISTIC). Weight can't grow fast enough to keep paying, but "can't grow fast enough *forever*" is exactly the infinite relay, which is the empty cell.
3. **No sublinear window: PROVED.** This closes the log-log window idea and confirms Build 270's linear window is the right order.
4. **#406 weight floor ≥ 12** (weight 10 closed, weight 11 parity-dead).

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Tank-weight inequality C(c) = S₂(c−1), C₀ = 1 for c = 5, 9 | PROVED | A (exact arithmetic) | — | No |
| Composite map, ρ < 1/4, S₂ ceiling (3.17m+1)S₂ + 6.17m | PROVED | A | — | No |
| S₂ growth saturates (ratio 4–5, gain ≤ 11) | MEASURED | C (5x+1-blind) | — | No |
| s_min(m) exact, m ≤ 40; pure words 3m − 1 | COMPUTER-ASSISTED | D | closed: finite binges | No |
| s_min(m) ≈ 0.52m | HEURISTIC | — | — | No |
| Binge caps (a)–(c) | PROVED | A/D | closed: finite binges | No |
| Sublinear-window no-go | PROVED | A (a no-go) | — | No |
| #406 weight 10 closed (19 rows, verified) | COMPUTER-ASSISTED | D | closed, pointwise all n | No: bounded weight |
| Base-5 w = 2, 4, 6 dead; w ≡ 0 mod 4 forced | PROVED / COMPUTER-ASSISTED | D | closed | No |
| Ghost lemmas (progression, parity shield, even-shift invisibility) | PROVED | A | — | No |
| Infinite B₃,₂ relay / aperiodic 3x+1 / unbounded-weight 2ⁿ | OPEN | — | aperiodic | **Still the empty cell** |

### Standing benchmarks

| Benchmark | After Build 284 | After Build 285 |
|---|---|---|
| Collatz loop floor | 10,781,274 ups | unchanged |
| #406 unconditional count | ≤ 2N^(log₃2) | unchanged |
| **#406 weight floor** | ≥ 10 | **≥ 12** |
| #406 counterexample annihilator order | ≥ 11 | unchanged |
| A_Q(W₃(2ⁿ)) | ≥ 8 for n ≥ 23 | unchanged |
| B₃,₂ binge cost | — | **s_min(m) exact to m = 40 (27 bits at m = 40)** |
| B₃,₂ window order | linear (Build 270) | **linear is necessary: o(log y) proved impossible** |
| Wall break | No | **No** |

## Corrections recorded

1. **S_W size.** The brief's bound bitlength(S_W) ≤ 6.17m + 4 is right but loose. The sharp statement is S_W < 3^U 2^K / 4, so the bound is ≤ 6.17m − 1, and measured it is never within 2.17 bits. My own first draft claimed a ratio of 1/6, which is **wrong** (measured 2^(−2.17) ≈ 0.22); 1/4 is the proved bound.
2. **s_min(m).** The brief's guess 3m − 2 is off by one for pure words (it is **3m − 1**) and far too high for mixed words: 0.675m at m = 40, heading toward about 0.52m.
3. **"Weight doubles each step."** It doesn't. It doubles once at most, then saturates and leaks. The proved ceiling is linear in m.
4. **487 as a killer.** On its own it can't kill an anchor survivor. Its cube-root triples are invisible to 2^J (even step 162). The kills came from 139969 and 472393, whose 2-orders carry 3⁶ and 3¹⁰.
5. **E2 driver tuning.** The first w = 10 runs (w10a–c) were too slow or stalled on the 2²⁴ shadow, so they were killed. The certificate is from the final run with the bitset prefilter, class-penalised menus and the deep-trit extras.

## On the bench

1. **Weight 12.** The cost now is anchors, not raw search. List every n with base-3 digit sum ≤ 12 (2 trits of slack). Each one is a shadow that needs a lens prime reading n to its depth in the tree. Prebuilding a lens ladder (primes 2^a·3^b + 1 with 2-order 3^b, b = 10…16) would make w = 12 a scheduling problem.
2. **The binge-weight race as a closed loop.** Pair s_min(m) ≈ 0.52m (cost) with the measured gain ceiling of about 11 (income). A proof that the gain is bounded *uniformly* in m would cap binges at O(S₂(y₀)) steps. That is the step from "finite binges" toward the empty cell, and it is where I'd push next.
3. **A potential with a log-length window.** E1.2 says the window must be linear. Combining P0.1 (one bit per tank level) with s_min (½ bit per step) suggests the right potential pays about ½ per long step and 1 per tank level. That is worth fitting as an exact LP on the s_min words.
