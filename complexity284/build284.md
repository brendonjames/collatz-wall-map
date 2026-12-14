# Build 284: Finite-string complexity in the empty cell: polynomial annihilators, recurrence-length floors on #406, and string complexity along orbits

**Bottom line.**

1. **The annihilator identity is exact, and the (X − 3) trap is real but harmless (PROVED; 2,000 random low-rank sequences plus exhaustive checks).** Q(X)f(X) = P_low(X) + X^(d+1)·P_high(X), with exactly r coefficients in each boundary piece, holds exactly when the string satisfies the recurrence on r ≤ j ≤ d. Evaluating at 3 gives Q(3)·2ⁿ = P_low(3) + 3^(d+1)·P_high(3). Your catch is right: (X−1)(X−3) kills 111…1 only because X − 1 already does. The **deflation lemma** is proved from scratch. If Q(3) = 0 and ‖Q‖₁(q−1)(3^r − 1)/2 < 3^(d+1), then P_low(3) and P_high(3) both vanish. Dividing by the monic X − 3 is then exact in Z[X], and the identity drops one order. As a sanity check, every one of the 79,833 {0,1} strings (length 4 to 16) and 62,967 {0,1,2} strings (length 4 to 10) whose shortest recurrence is unique has a shortest-recurrence polynomial with Q(3) ≠ 0. One orientation note: in the P0.1 convention a factor (X − 3) is the *decaying* mode 3^(−j), not the growing one. Both readings force an all-zero string on {0,1}.

2. **The pigeonhole collapse lemma is true (PROVED). Your "four states" hunch is the whole proof.** A digit string over {0,…,q−1} that obeys any order-r′ rational recurrence with both end coefficients nonzero has a step that runs forwards *and* backwards. So the first repeated state must be the starting state, and the string is purely periodic with period ≤ q^(r′) − 1. Two fixes to the brief's statement:
   - the length condition is on the periodic *tail* (≥ q^(r′) + r′ − 1);
   - the brief flips its index convention between P0.1 and E2.3. Each version is fine on its own.

   **Over the rationals the cap is never reached for r ≥ 3, which is your "linear threshold kills most cycles" guess.** With complexity ≤ 3, only 13 {0,1} cycles exist (counting rotations), and none is longer than 4. The period-7 cycle 1110100 has complexity 3 over F₂ but 7 over Q, because it needs the seventh-root-of-unity factor.

3. **E1 as briefed is closed for every n (COMPUTER-ASSISTED, every certificate re-checked by a second routine).**
   - Every eventually periodic {0,1} expansion with prefix a = 0 and period p ≤ 8, or prefix a ≤ 3 and period p ≤ 4, is dead. That's 4,782 exponential equations (3^p − 1)·2ⁿ − E·3^m = F, and every one is killed past n ≥ 18, m ≥ 10.
   - Extension: a = 0 with p up to 12, and a ≤ 6 with p ≤ 4, also close (`raw/E1_ext.txt`).
   - The engine closes all of them without trying hard. It sees one free power on each side, so it needs only a 2-adic pin, a 3-adic pin and a handful of primes. The small anchors (n = 0, 2, 8) sit below the pins and never interfere. Planted large solutions correctly stall it.

4. **The pigeonhole-to-sieve pipeline gives proved complexity floors much higher than the brief's target of 4.**
   - **Every #406 counterexample has annihilator order ≥ 11 (COMPUTER-ASSISTED).** More precisely, if 2ⁿ ∈ 𝒞₃ with n > 8, then no nonzero rational polynomial of degree ≤ 10 annihilates the interior of its trit string. That holds even with free blocks allowed at the bottom *and* the top, so the shortest-recurrence length is ≥ 11 too. Every shape of order ≤ 10 closes: 659,601 equations, 0 open.
   - **Unconditional, for every 2ⁿ (all digits 0, 1, 2): A_Q(W₃(2ⁿ)) ≥ 8 for every n ≥ 23 (COMPUTER-ASSISTED).**
     - The sieve covers n > 3600: 494,664 equations at order ≤ 7, 0 open.
     - A direct exact rank certificate covers 23 ≤ n ≤ 3600.
     - Below n = 23 the string is too short for anything but its maximal value.
     - The order-≤ 6 run alone already gives ≥ 7 for every n ≥ 20.
   - This squeezes #406 from the dense, structured side. Builds 280–282 showed a counterexample can't be sparse (weight ≥ 10). It now also can't be built from ≤ 10 rational modes plus free end blocks.

5. **E2: 2ⁿ in base 3 looks exactly like a random ternary string (MEASURED, n ≤ 400).**
   - Over Q, the shortest-recurrence length and the square shift-matrix (Hankel) rank are *exactly* maximal, ⌈N/2⌉ and full, for every n from 20 to 400. The general annihilator order agrees, certified for all 400.
   - Over F₃ and F₂ the deviations stay within ±3 and ±4, the same as random strings of the same length.
   - Block counts p₄ climb to 75 of the 81 possible blocks, and the LZ phrase rate is 1.180 against 1.177 for random strings.
   - Base 5 behaves the same. Base 4 is the opposite extreme: annihilator order 1 and shift rank ≤ 1. Read bottom-up, though, the shortest recurrence for 0…01 is the *whole length*. That orientation trap is why E1 has to allow a free top block.
   - **So the proved floor (≥ 8 for all n ≥ 23) sits far below the true value (≈ n·0.315) and nothing in the data points to hidden structure.**

6. **E3: string complexity does not separate fates (MEASURED).** In the forced zone, 3x+1, B₃,₂ (both relay seeds, during and after the 160-step binge), B₃, 5x+1 from 7, and plain halving all sit at F₂ recurrence ratio 0.50 ± 0.01 and LZ rate about 1.1, the same as random integers of that size. 5x+1, which runs away, is indistinguishable from 3x+1, so this is a control-killed statistic (Bucket C).
   - **The "complexity pump" question:** 3^T saturates its F₂ recurrence length at once. L_F2(3^T) − ⌈L/2⌉ stays in [−5, 5] for every T ≤ 600.
   - On the climb from 2^T − 1, the bottom-up recurrence length follows **max(T − t, bitlength/2)**: the run of T − t trailing ones dominates until the 3^t − 1 block is long enough. That is orientation again, not dynamics.
   - The ghosts (−1, −5, −17, 76/5, 251/13) have bounded complexity (1 to 13 on a 256-bit window), as the brief said. They are infinite strings without a top.

**Standing wall:**
- loop floor **10,781,274 ups**, #406 count **2N^(log₃2)** and weight floor **≥ 10**, all unchanged;
- new: **counterexample annihilator order ≥ 11** and **A_Q(W₃(2ⁿ)) ≥ 8 for every n ≥ 23**.

**No wall break.** Every closed shape has a bounded description (a fixed number of modes plus fixed end blocks). Like W4, W6 and W8, these results land in Bucket D on the closed side. The empty cell (aperiodic, unbounded-description strings) is untouched, and E2 says that is where 2ⁿ actually lives.

Folder: `complexity284/`.
- Scripts in `scripts/`:
  - `common284.py`: digits; exact recurrence length over Q (fraction-free) and over F_p; ranks; block counts; LZ76; the prime harvest; the two-power sieve and its independent re-checker.
  - `p0_284.py`;
  - `e1_284.py`: modes `main` and `r3`, the brief's (a, p) list and its extension;
  - `e1b_284.py`: modes `c3 R` and `all R`, the pigeonhole pipeline;
  - `e2_284.py`: modes `profile` and `floor R nmax`;
  - `e3_284.py`.
- Output in `raw/`. Run `python3 -I scripts/<name>.py …` from `complexity284/`.
- All arithmetic is exact: Python integers, F_p with p < 2³¹ in numpy int64, and fraction-free elimination over Z. Profiles and averages are tagged MEASURED.

**About names.** "BM" in the brief is the shortest-recurrence length, which I write L_Q, L_F3 and L_F2 by field; I compute it with the standard shortest-recurrence update, done fraction-free over Z for Q. "Hankel rank" is the rank of the square shift matrix H_(u,v) = d_(u+v). "LZ76" is the phrase count of the greedy "new phrase whenever the current block hasn't appeared before" parse. I also use **A_Q**, the *annihilator order*: the least r for which some nonzero Q of degree ≤ r kills coefficients r…d of Q·f. It allows zero end coefficients, so free blocks are allowed at both ends, and A_Q ≤ L_Q.

---

## P0. Premise checks (`raw/P0.txt`)

### P0.1a The annihilator identity (PROVED)

Coefficient j of Q·f is Σᵢ qᵢ ε_(j−i), with the sum over 0 ≤ j − i ≤ d. When r ≤ j ≤ d, every i = 0…r is in range, so that coefficient *is* the recurrence evaluated at j. The leftover coefficients sit at j < r (that's P_low, r of them) and at d < j ≤ d + r (that's X^(d+1)·P_high, r of them, since deg(Qf) ≤ d + r = (d+1) + (r−1)). Evaluating at X = 3 gives Q(3)·2ⁿ = P_low(3) + 3^(d+1)·P_high(3). ∎

**Checked:** 2,000 random low-rank integer sequences, with r = 1…6, d ≤ 60 and Q having zero top coefficients half the time.
- The interior vanishes.
- Each boundary piece has exactly r coefficients.
- The identity matches coefficient for coefficient.
- The X = 3 evaluation matches.
- On random (non-recurrent) sequences, the interior coefficients equal the recurrence residuals entry by entry, so the "if and only if" holds.

### P0.1b The Q(3) = 0 trap

- **Orientation:** with Σ qᵢ ε_(j−i), the sequence λʲ satisfies the recurrence exactly when Q(1/λ) = 0. So a root at 3 is the mode 3^(−j). The brief's line "ε_j = 3ε_(j−1)" uses the opposite reading. Both force ε = 0 on {0,1}: X − 3 kills no nonzero {0,1} string of length 2…12.
- (X−1)(X−3) kills exactly the all-ones strings (13 of them, lengths 2…12), and (X−3)(X+2) kills only 4, all of them all-ones of length ≤ 3. **Your catch is right:** the (X − 3) factor is piggybacking on X − 1.
- **Can a *minimal* annihilator have the root 3?** Exhaustive check over every {0,1} string of length 4–16 (79,833 strings) and every {0,1,2} string of length 4–10 (62,967 strings) whose shortest recurrence is unique (2L ≤ N): **zero cases.**

### P0.1c The (X − 3) deflation lemma (PROVED)

**Lemma.** Let ε have digits in {0,…,q−1}. Let Q ∈ Z[X] have degree ≤ r and annihilate the interior, and suppose Q(3) = 0. If ‖Q‖₁(q−1)(3^r − 1)/2 < 3^(d+1), then (X−3) divides Q, P_low and P_high, and Q/(X−3) annihilates the same string with the deflated boundary pieces.

**Proof.**
1. 0 = Q(3)·2ⁿ = P_low(3) + 3^(d+1)·P_high(3).
2. Each P_low coefficient is a sum Σ_(i≤j) qᵢ ε_(j−i), so it is at most ‖Q‖₁(q−1) in size. Hence |P_low(3)| ≤ ‖Q‖₁(q−1)(3^r − 1)/2 < 3^(d+1).
3. A nonzero P_high(3) would make the right side of step 1 at least 3^(d+1) in size. So P_high(3) = 0, and then P_low(3) = 0.
4. Long division by the monic X − 3 never creates a denominator, and a polynomial that vanishes at 3 leaves remainder 0. So all three polynomials factor over Z.
5. That gives (X − 3)·[Q′f − P′_low − X^(d+1)P′_high] = 0 in Z[X]. Z[X] has no zero divisors, so the bracket is 0, with deg P′ ≤ r − 2. ∎

**Checked:** 2,000 planted cases Q = (1 − X^p)(X − 3) on periodic strings over {0,1} and {0,1,2}. The boundary values vanish at 3, the division is exact, and the deflated identity is reproduced coefficient for coefficient.

**Honest scope:** the size condition matters. It is automatic for short annihilators of long strings (‖Q‖₁ ≪ 3^(d+1−r)). It is not automatic for annihilators with r near d/2 and huge coefficients. Nothing in this build needs that range.

### P0.1d The pigeonhole collapse lemma (PROVED; see Bottom line 2)

Take a string over {0,…,q−1} with c₀ε_j + … + c_L ε_(j−L) = 0 on L ≤ j < N, where c₀ ≠ 0. Let a be the number of vanishing oldest coefficients, and let r′ = L − a.
- On the tail ε_a, ε_(a+1), … the relation has order r′ with both ends nonzero.
- The state step s_i → s_(i+1) is forced forwards (divide by c₀) and backwards (divide by c_(L−a)). So it is injective on the states that occur.
- The zero state maps to itself both ways, so a nonzero tail never visits it.
- Among q^(r′) states there are only q^(r′) − 1 nonzero values, so two coincide. Take the first repeat s_i = s_k. If i > 0, injectivity gives the earlier repeat s_(i−1) = s_(k−1). So i = 0, and the tail is purely periodic with period k ≤ q^(r′) − 1.
- If a = L, the tail is zero. ∎

**Checked exhaustively:**
- all {0,1} strings of length 14 and 16 with L_Q ≤ 3: 0 violations; the largest tail period is 4 (cap 7);
- all {0,1,2} strings of length 11 with L_Q ≤ 2: 0 violations; the largest period is 2 (cap 8).

**The general-annihilator version (needed for E1, PROVED the same way).** If Q has t vanishing *low* coefficients (newest side) and its core has order r″ with both ends nonzero, then the string splits into three parts:
- a free bottom block of b = r − r″ − t digits;
- a purely periodic middle;
- a free top block of t digits.

Here b + t + r″ = r, and the middle's periodic extension has Q-complexity ≤ r″. A purely periodic sequence is killed by X^p − 1, which is a product of distinct cyclotomic factors. So the middle's minimal polynomial is a product of distinct cyclotomic factors Φ_e of total degree ≤ r″, and **E1 can enumerate every possible middle exactly**: run each product recurrence from every initial state and keep the ones that stay in the alphabet.

| Q-complexity ≤ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| {0,1} cycles (counting rotations) | 1 | 3 | 13 | 27 | 85 | 167 | 479 | 891 | 2081 |
| longest period | 1 | 2 | 4 | 6 | 8 | 10 | 12 | 18 | 18 |
| pigeonhole cap 2^r − 1 | 1 | 3 | 7 | 15 | 31 | 63 | 127 | 255 | 511 |
| {0,1,2} cycles | 2 | 8 | 54 | 152 | 734 | 1968 | 8406 | | |

### P0.2 Base-4 control

W₄(2ⁿ) = 10…0₄ (or 20…0₄). In annihilator form, f = X^d is killed by **Q = X** (order 1, with zero coefficient on the newest digit): Q·f = X^(d+1)·1, which reads 4·2ⁿ = 4^(d+1). **That's true**, and it's why base 4 passes. In base 3 the same shape reads 3·2ⁿ = 3^(d+1)·P_high(3), which is impossible for n ≥ 1.

The trap: the bottom-up shortest recurrence (the brief's BM convention) calls 0…01 **maximally** complex (L_Q = N, checked at n = 10, 20, 40, 41), while read top-down it is 1. So a floor stated only in the bottom-up convention would miss "free top block" shapes. E1 therefore closes the general annihilator order A_Q, which allows free blocks at both ends.

### P0.3 Sieve controls

- **Planted large solutions stall the engine:** c₁2ⁿ − E·3^m = F built from (n, m) = (60, 37), (100, 61), (200, 120) and (45, 28) never closes.
- **Small anchors are stepped over:** 2ⁿ − 3^m = 13 has (4, 1) and (8, 5), and the engine closes n ≥ 12, m ≥ 8 with primes 5, 7, 17, 19, 97, 109, 193, 257. Likewise 2ⁿ − 3^m = 5, which has (3, 1) and (5, 3), closes with 5, 7, 17.

---

## E1. Closing eventually periodic {0,1} expansions (`raw/E1.txt`, `raw/E1_ext.txt`)

**The reduction (PROVED, from P0.1).** The string has a prefix A of a trits, then a tail with pattern π of period p, length kp + s, and phase s at the top. Put
- B = Σ πⱼ3ʲ,
- C_s = the value of the first s pattern trits,
- m = a + kp.

Multiplying by 3^p − 1 telescopes the tail:

  (3^p − 1)·2ⁿ − E·3^m = F, with E = B + (3^p − 1)·C_s and F = (3^p − 1)·A − 3^a·B.

For each fixed (a, p, π, s, A) this is one equation with **one free power of 2 and one free power of 3**. That's your observation, and it's exactly why these close.

**The engine (COMPUTER-ASSISTED; `sieve_two_power`, independently re-checked by `verify_cert`).** Suppose a solution has n ≥ J and m ≥ K.
- **2-adic pin:** E·3^m ≡ −F (mod 2^J). That pins m mod 2^(J−2) to a list R₂, usually one class or none.
- **3-adic pin:** (3^p−1)·2ⁿ ≡ F (mod 3^K). That pins n mod 2·3^(K−1) to a list R₃.
- **Lift:** lift n to N = lcm(2·3^(K−1), 2^x) and m to M = lcm(2^(J−2), 3^y).
- **Filter:** test every candidate pair against every harvested prime ℓ whose ord_ℓ(2) divides N and ord_ℓ(3) divides M. The harvest is 46 primes ≤ 3·10⁶ with both orders {2,3}-smooth.
- **Escalate:** raise J, K, x, y until no pair survives.

Small anchors such as n = 8 sit below the pins, so they can't keep a class alive.

**Why that's enough for #406:** by exhaustive search, 2ⁿ ∈ 𝒞₃ for n ≤ 5000 only at n = 0, 2, 8. So any counterexample has n > 5000, d + 1 ≥ 3155, and m > 3000, far above every J ≤ 20 and K ≤ 11 used.

**Worked certificate, p = 1 (the string 11…1).** The equation is 3^m − 2^(n+1) = 1.
- 3-adic pin (K = 8): 2^(n+1) ≡ −1 (mod 3⁸), so n + 1 is odd.
- 2-adic pin (J = 12): 3^m ≡ 1 (mod 2¹²), so 1024 | m.
- Mod 5: 3^m ≡ 1, while 2^(n+1) ∈ {2, 3}, so the difference is 4 or 3, never 1. Dead.

The p = 2 string 1010…1 reduces to the same equation (3^(m+2) − 2^(n+3) = 1), which is a cute coincidence.

**Theorem E1.1 (COMPUTER-ASSISTED, all n).** For n > 8, 2ⁿ has no {0,1} base-3 expansion that is periodic, at any phase and with any pattern, in any of these classes:

| class | equations | closed | open | how they die (2-adic / 3-adic / prime sieve) |
|---|---|---|---|---|
| a = 0, p = 1…8 | 3,550 | 3,550 | 0 | see raw |
| a = 1…3, p = 1…4 | 1,232 | 1,232 | 0 | see raw |
| **brief's list total** | **4,782** (2,774 distinct) | **4,782** | **0** | 548 / 1,027 / 1,199 distinct; max J = 18, max K = 10 |
| a = 0, p = 9…12; a = 4…6, p ≤ 4 | 96,342 (53,212 distinct) | 96,342 | 0 | max J = 18, max K = 10; `raw/E1_ext.txt` |

The small genuine fits are as expected. n = 8 (LSB-first 111001) fits, for example, (a = 0, p = 5, π = 11100, s = 1) and (a = 2, p = 3, π = 100). Only n = 0, 2 and 8 appear.

**Brief's landmark claim, checked:** these strings have Hamming weight about cn/p, which grows with n, so W4/W6/W8 can't touch them. E1.1 kills them from the dense side. ✔

### E1.2 / E2.3 The pigeonhole-to-sieve pipeline: proved complexity floors (`raw/E1_2_*.txt`)

Combine the general-annihilator lemma with the exact cycle enumeration. Every string with A_Q ≤ R is one of these shapes:
- a free bottom block (b digits);
- a periodic middle of complexity c;
- a free top block (t digits);

with b + t + c ≤ R. (If c = 0, the middle is all zeros and t ≥ 1, which is the two-cluster sparse shape 2ⁿ − Top·3^(m′) = A.) A top block just adds (3^p − 1)·3^s·Top to E, so the equation keeps one free power per side.

| run | equations | open | max J, K | consequence |
|---|---|---|---|---|
| {0,1}, A_Q ≤ 9 | 227,964 | **0** | 18, 10 | **every #406 counterexample has A_Q ≥ 10, hence L_Q ≥ 10** |
| {0,1}, A_Q ≤ 10 | 659,601 | **0** | 18, 10 | **every #406 counterexample has A_Q ≥ 11** |
| {0,1,2}, A_Q ≤ 6 | 95,398 | **0** | 20, 11 | all shapes dead for n > 1200 (middle ≥ 734 trits) |
| {0,1,2}, A_Q ≤ 7 | 494,664 | **0** | 22, 11 | all shapes dead for n > 3600 (middle ≥ 2,193 trits) |

**Direct certificate for small n (`raw/E2_3b_R*.txt`).** A full column rank of the (N − R) × (R + 1) shift matrix over F_p (p < 2³¹) forces full rank over Q, so A_Q > R. Failures happen only where the string is too short to have anything but its maximal value (L_Q = ⌈N/2⌉ there):
- R = 6: every n in (19, 1200] passes;
- R = 7: every n in (22, 3600] passes.

**Theorem E2.3 (COMPUTER-ASSISTED).**
- **(a)** If 2ⁿ ∈ 𝒞₃ and n > 8, then no rational polynomial of degree ≤ 10 annihilates the interior of its trit string. So **R\* ≥ 11** for counterexamples, against the brief's target of 4.
- **(b)** For **every** n ≥ 20, A_Q(W₃(2ⁿ)) ≥ 7, unconditionally. With order ≤ 7 closed as well, **A_Q(W₃(2ⁿ)) ≥ 8 for every n ≥ 23.**

**Read it honestly.** These floors are tiny next to the truth. E2 measures L_Q = ⌈N/2⌉ ≈ 0.315n exactly. But they are proved for every n, from scratch, with no imported height bounds. The only thing stopping them from going higher is the count of shapes, which grows like the number of cyclotomic mode sets. The sieve never broke a sweat: across all runs, J ≤ 20 and K ≤ 11.

---

## E2. Profile of W₃(2ⁿ), n ≤ 400 (`raw/E2.txt`, `raw/E2_profile.json`) — MEASURED

| n | N | L_Q | A_Q | L_F3 | L_F2(d mod 2) | L_F2(1[d=2]) | shift rank / size | p₂ | p₃ | p₄ | LZ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 6 | 3 | 3 | 3 | 3 | 0 | 3/3 | 4 | 4 | 3 | 3 |
| 20 | 13 | 7 | 7 | 7 | 6 | 8 | 7/7 | 8 | 10 | 10 | 6 |
| 50 | 32 | 16 | 16 | 16 | 14 | 16 | 16/16 | 8 | 16 | 21 | 10 |
| 100 | 64 | 32 | 32 | 31 | 32 | 33 | 32/32 | 9 | 24 | 42 | 19 |
| 200 | 127 | 64 | 64 | 63 | 64 | 61 | 64/64 | 9 | 27 | 62 | 32 |
| 300 | 190 | 95 | 95 | 95 | 95 | 95 | 95/95 | 9 | 27 | 71 | 43 |
| 400 | 253 | 127 | 127 | 127 | 126 | 127 | 127/127 | 9 | 27 | 75 | 52 |

**Summary over n = 20…400:**

| string | L_Q − ⌈N/2⌉ | A_Q − ⌈N/2⌉ | L_F3 dev | L_F2 dev | shift-rank deficiency | LZ rate (phrases·ln N/N) |
|---|---|---|---|---|---|---|
| W₃(2ⁿ) | **0 always** | **0 always** | −3…3 | −4…4 | **0 always** | 1.180 |
| W₅(2ⁿ) | 0 | 0 | −2…2 | −5…3 | 0 | 1.589 |
| random ternary, same length | 0 | 0 | −3…2 | −4…4 | 0 | 1.177 |
| W₄(2ⁿ) | L_Q = N (bottom-up 0…01) | **A_Q = 1** | | | rank ≤ 1 | p₄ = 2 |

**The answer to E2.2 ("random string vs hidden algebraic rank"): random string, exactly.** Over Q every measure is pinned at its maximum, as it is for random strings. Over Q that's generic: a random integer string almost never has a short rational recurrence. Over F₃ and F₂ the fluctuations match random strings of the same length. All 27 three-blocks appear from n ≈ 200 on. Base 5 does the same, and base 4 is the only collapse. That is the base-4 control working as intended, and only because 4 is a power of 2.

---

## E3. String complexity along orbits (`raw/E3.txt`, `raw/E3_summary.json`) — MEASURED

LZn is the LZ phrase count × log₂L / L. It's about 1.08–1.24 for random strings at these sizes and → 0 for periodic ones. BM2/L is the F₂ recurrence length over bitlength (0.50 for random). BM3/L3 is the same in base 3 over F₃.

**Zone averages (mean [min, max]), states with ≥ 40 bits:**

| orbit / zone | LZn | BM2/L | BM3/L3 |
|---|---|---|---|
| random integers (64–512 bits) | 1.08–1.24 | 0.500 | 0.50 |
| 3x+1 from 2¹⁶⁰ − 1, climb | 0.73 [0.14, 1.14] | 0.59 [0.48, 0.99] | 0.66 [0.01, 0.99] |
| 3x+1 from 2¹⁶⁰ − 1, forced zone | 1.14 | **0.502** [0.468, 0.529] | 0.499 |
| B₃,₂ Thue–Morse seed, binge (160) / after | 1.08 / 1.09 | **0.500 / 0.500** | 0.501 / 0.501 |
| B₃,₂ alternating seed, binge / after | 0.66 / 1.09 | 0.61 / **0.501** | 0.61 / 0.495 |
| 5x+1 from 7, t = 300…1500 | 1.18 | **0.502** | 0.503 |
| random 400-bit seed: 3x+1 / B₃ / B₃,₂ / 5x+1 | 1.10 / 1.12 / 1.11 / 1.09 | 0.501 / 0.501 / 0.501 / 0.500 | ≈ 0.50 all |
| plain halving | 1.14 | 0.501 | 0.502 |
| B₃ from 2^T − 1 | 0.2–0.3 | **0.98** | 0.50 |

**E3.2, complexity pump vs drain: neither. Every chaotic map lands on the random-string value.**
1. **3^T pumps F₂ complexity at once.** L_F2(3^T) − ⌈L/2⌉ ∈ [−5, 5] for every T ≤ 600, from T ≈ 5 on. The pump finishes before the climb even starts.
2. **The climb from 2^T − 1 is an orientation effect.** x_t = 3^t·2^(T−t) − 1 is the block 3^t − 1 sitting on T − t trailing ones (verified exactly for t ≤ T). A bottom-up recurrence can't escape a run of length k until it reaches length ≈ k. So BM2 ≈ **max(T − t, bitlength/2)**. For T = 160 the values are 159, 158, 156, 152, 120, 104, 127 at t = 1, 2, 4, 8, 40, 80, 160. At the seam, 3^T − 1 = 22…2₃, so BM3/L3 drops to 1/L3. That's the base-3 shadow of the binge, and it's gone one step later.
3. **B₃ from 2^T − 1 drains in about T steps through 3·2^k.** That's 0…011 bottom-up, so BM2/L ≈ 0.98 ("maximal") while LZ is about 0.2 (trivial). It's the same orientation trap as base 4.
4. **Forced zone: all four maps are identical.** 3x+1, B₃,₂, B₃ and 5x+1 all sit at 0.50 ± 0.01 on F₂ and F₃. 5x+1 from 7, the apparent runaway, cannot be told apart from 3x+1 or B₃,₂. **Bucket C: a statistic the lethal control reproduces.**
5. **Ghosts:** on a 256-bit 2-adic window, the F₂ recurrence length is 1 (−1), 4 (−5), 6 (−17), 8 (76/5), 13 (251/13) and 2 (−5/7). Block counts are O(1). As the brief says, every ghost has bounded complexity. But positive orbit strings are *finite with a top*, and a finite random-looking string is what every chaotic map produces. Complexity sees "has a top" no better than the digit-sum lens did in Build 282.

---

## Lethal-control gauntlet

| Control | E1 / E2.3 (annihilator floors) | E2 (profile) | E3 (orbit complexity) |
|---|---|---|---|
| **Base 4** | Q = X annihilates 10…0₄, and 4·2ⁿ = 4^(d+1) has solutions. Correctly **not** killable; this is why free top blocks are in the pipeline | A_Q = 1, shift rank ≤ 1 | n/a |
| **Base 5** | Same shape equations as base 3 (not run) | Saturates exactly like base 3 | n/a |
| **Planted large solutions** | Engine stalls on all four (P0.3) | n/a | n/a |
| **5x+1** | n/a | n/a | **Identical to 3x+1** in the forced zone (0.502 vs 0.502), so the measure is fate-blind |
| **Negative cycles −1, −5, −17** | n/a | n/a | Recurrence length 1, 4, 6; bounded |
| **76/5, 251/13** | n/a | n/a | 8, 13; bounded |
| **B₃** | n/a | n/a | Forced zone 0.501 like everyone; drain from 2^T − 1 is an orientation artifact |
| **B₃,₂** | n/a | n/a | Relay seeds are random-looking (Thue–Morse) or briefly structured (alternating), and both saturate after the seam |
| **Plain halving** | n/a | n/a | 0.501: halving just truncates a random string |

---

## Verdict and Audit 269 placement

1. **Pigeonhole collapse lemma and (X − 3) deflation lemma: PROVED.** An order-r rational recurrence on a {0,1} string forces a periodic tail with period ≤ 2^(r−a) − 1. With the free-top-block version included, any short annihilator collapses f(3) = 2ⁿ into the three-term {2,3} equation (3^p − 1)·2ⁿ − E·3^m = F.
2. **New unconditional #406 complexity benchmarks:**
   - every periodic {0,1} shape on the brief's list is closed for all n > 8 (4,782 equations), and so is the extension;
   - **counterexample annihilator order ≥ 11** (against the target of 4);
   - **A_Q(W₃(2ⁿ)) ≥ 8 for every n ≥ 23.**
3. **Profiles: random to the last digit.** Over Q, W₃(2ⁿ) has maximal recurrence length and full shift rank for every n ≤ 400. Orbit strings of every chaotic map, 5x+1 included, saturate at ½.

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Annihilator identity, X = 3 evaluation | PROVED | A (exact algebra) | — | No |
| (X − 3) deflation lemma; no minimal annihilator with root 3 (exhaustive small) | PROVED / COMPUTER-ASSISTED | A | — | No |
| Pigeonhole collapse lemma (both conventions, free end blocks) | PROVED | A (finite-state) | — | No |
| E1.1: periodic {0,1} expansions closed, brief's list + extension | COMPUTER-ASSISTED | D | closed, pointwise all n | No |
| Counterexample A_Q ≥ 11 | COMPUTER-ASSISTED | D | closed, pointwise all n | No: bounded description |
| A_Q(W₃(2ⁿ)) ≥ 8 for all n ≥ 23 | COMPUTER-ASSISTED | D | closed, all n | No |
| W₃(2ⁿ) has maximal complexity over Q for n ≤ 400 | MEASURED (exact per n) | B/C (statistics) | — | No |
| Orbit-string complexity saturates for every map | MEASURED | C (control-killed) | — | No |
| Ghosts have bounded complexity | PROVED (periodic 2-adic expansions) | A | — | No |
| B₃,₂ infinite relay / aperiodic 3x+1 / unbounded-description 2ⁿ | OPEN | — | aperiodic | **Still the empty cell** |

### Standing benchmarks

| Benchmark | After Build 283 | After Build 284 |
|---|---|---|
| Collatz loop floor | 10,781,274 ups | unchanged |
| #406 unconditional count | ≤ 2N^(log₃2) | unchanged |
| #406 weight floor | ≥ 10 | unchanged |
| #406 periodic {0,1} expansions | — | **closed**: a = 0 with p ≤ 12, and a ≤ 6 with p ≤ 4 |
| #406 counterexample annihilator order | — | **≥ 11** |
| A_Q(W₃(2ⁿ)) | — | **≥ 8 for every n ≥ 23** (≥ 7 for n ≥ 20) |
| Wall break | No | **No** |

## Corrections recorded

1. In P0.1's convention a factor (X − 3) is the decaying mode 3^(−j); the brief's "ε_j = 3ε_(j−1)" reads it the other way. Harmless: both force 0 on {0,1}.
2. The pigeonhole length condition belongs on the periodic tail (≥ q^(r′) + r′ − 1), not on the whole string, and the brief's two sections use opposite coefficient orders.
3. Over Q the period cap 2^r − 1 is far from attained. Complexity ≤ 3 allows periods only up to 4, and period 7 needs complexity 7. (Over F₂ the cap is attained.)
4. The bottom-up shortest recurrence (the brief's BM) is orientation-fragile. It calls 10…0₄ and 3·2^k maximally complex. The floor theorems therefore use A_Q, which allows free blocks at both ends.
5. W₃(2ⁿ) uses digits {0,1,2}, so the brief's {0,1} chain (r = 3 → L_Q ≥ 4) is a statement about counterexamples. The unconditional statement needs the {0,1,2} pipeline, and gets ≥ 8 (n ≥ 23).

## On the bench

1. **Push the counterexample floor further.** The cost is the shape count, which is the number of {0,1} sequences built from cyclotomic mode sets of total degree ≤ r, times the end blocks. A smarter enumeration (quotienting by rotation, or sieving the middle and the end blocks separately) could reach r ≈ 15–20.
2. **Bridge to weight.** A shape with a periodic middle has weight ≈ cn/p, while the weight floor attacks the sparse side. A string that is sparse *and* low-complexity is already dead twice. The open middle is strings that are dense and aperiodic, which is exactly where E2 says 2ⁿ lives.
3. **A growing floor.** Any proved floor that grows with n (even log n) would need shapes with unboundedly many modes. That means equations with unboundedly many free powers, which is the same wall as Build 283's term counting.
