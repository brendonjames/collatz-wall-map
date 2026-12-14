# Build 320: Milestone 320. The weight-2 identity 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ, closed for every exponent

**Folder:** `milestone320/`
- `scripts/`:
  - `milestone320.py`: P0 arithmetic checks and the census;
  - `cascade320.py`: the exact prime-relay engine;
  - `relays320.py`: all five hard cases run through the engine;
  - `shortchain320.py`: greedy search for the shortest chains;
  - `controls320.py`;
  - `mkbrief320.py`: the master-brief patcher.
- `raw/`: `P0.txt`, `E1_relays.txt`, `E1_shortchains.txt`, `controls.txt`, `selftest320.txt`.
- Campaign document: `harness294/MASTER_BRIEF_278_320.md`.

I synced from disk first:
- `mahlerfunc308/build308.md`, especially E2.2: the j < 10¹⁵³¹ theorem and its Lemmas A, B and C;
- `harness294/MASTER_BRIEF_278_310.md` and its successor `MASTER_BRIEF_278_318.md`;
- `twobit318/build318.md`;
- `pingpongtree319/build319.md`.

---

## Headline

**Your one-page proof works. Every line survives an exact check. Build 308's OPEN tag comes off:**

> **Theorem E1.1 (PROVED, by hand, no size bound).** In integers 0 ≤ i < j and 0 ≤ a < b, 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ has exactly three solutions:
> - 10 = 2 + 8 = 1 + 9;
> - 12 = 4 + 8 = 3 + 9;
> - 36 = 4 + 32 = 9 + 27.

**And the base-5 twin closes too:**

> **Theorem E1.2 (PROVED; one case uses a machine-found certificate whose every step is a one-line order check).** 2ⁱ + 2ʲ = 5ᵃ + 5ᵇ has exactly two solutions:
> - 6 = 2 + 4 = 1 + 5;
> - 130 = 2 + 128 = 5 + 125.

**Why this works when Build 308 thought it couldn't.** Build 308 read the equation as "2ʲ and 3ᵇ must nearly collide", and an all-j proof of that needs a permanent lower bound on |2ʲ − 3ᵇ|. That is hard.

Your case split shows the collision gap is **fixed**:
- 2ʲ − 3ᵇ = 3ᵃ − 2ⁱ;
- i ∈ {1, 2} is forced;
- a ≥ 3 dies outright.

So the gap is one of −3, −1, 1, 5, 7. Once the gap is a fixed number, you can subtract a true solution (an "anchor") and get two exact multiplicative clocks, C₁(2ᵘ − 1) = C₂(3ᵛ − 1). Clocks can be jammed by a few primes. Nothing about sizes is needed. That's the whole trick, and it's a good one.

---

## P0. Premise checks (`raw/P0.txt`: 29 of 29 OK)

Every number the proofs lean on was checked exactly.

**Pins:**
- 1 + 3ᶜ is 2 mod 4 when c is even and 4 mod 8 when c is odd;
- 1 + 3ᶜ is never a multiple of 3;
- 1 + 5ᶜ is always 2 mod 4.

**Case a ≥ 3:**
- 2⁹ ≡ −1 mod 27, and 2's clock mod 27 is 18;
- 2⁹ + 1 = 513 = 27·19;
- 3⁹ ≡ −1 mod 19, and 3's clock mod 19 is 18;
- 3⁹ + 1 = 19684 = 4·7·19·37;
- the powers of 2 mod 7 are {1, 2, 4}.

**Case a = 2, i = 1:**
- the anchors 16 − 9 = 7 and 8 − 1 = 7;
- v₃(2ⁿ − 1) = 1 + v₃(n) for even n;
- v₂(9ˣ − 1) = 3 + v₂(x);
- 63 = 9·7, and 9's clock mod 7 is 3;
- 9³ + 1 = 730 = 2·5·73;
- 2⁹ = 512 = 7·73 + 1 with 2³ = 8 ≢ 1 mod 73, so 2's clock mod 73 is 9.

**Case a = 2, i = 2:**
- the anchor 32 − 27 = 5;
- v₂(3ᵛ − 1) = 2 + v₂(v) for even v;
- 19 | 2¹⁸ − 1;
- 3⁹ − 1 = 19682 = 2·13·757, and 757 is prime;
- **2's clock mod 757 is 756 = 4·27·7.** The only thing the proof needs is 2²⁵² ≢ 1 mod 757 (it is 27 mod 757). That forces 27 | clock. Build 297 had already used 757 with this 2-clock.

**The brief's side claims are all right too:**
- 3's clock mod 73 is 12;
- 2's clock mod 41 is 20;
- 2¹² − 2⁶ + 1 = 4033 = 37·109, and 3's clock mod 109 is 27;
- 3⁸ + 1 = 2·17·193.

The one the brief left open is **3¹² + 1 = 531442 = 2·41·6481**.

**Census.** Every j ≤ 2000 was checked against every power pair (`milestone320.py`).
- Base 3 gives exactly (i, j, a, b) = (1, 3, 0, 2), (2, 3, 1, 2), (2, 5, 2, 3).
- Base 5 gives exactly (1, 2, 0, 1), (1, 7, 1, 3).

The census also confirms the brief's 130 = 2 + 128 = 5 + 125.

---

## E1.1 The proof (PROVED, hand-checkable start to finish)

**Two raw tools, built from scratch.**

*(T1) Lifting 3s and 2s.* If x ≡ 1 mod 3, then x³ − 1 = (x − 1)(x² + x + 1), and x² + x + 1 ≡ 3 mod 9. So cubing adds **exactly one** factor of 3 to x − 1. Any other power n with 3 ∤ n adds none, because 1 + x + … + x^(n−1) ≡ n mod 3. Starting from 4 − 1 = 3 this gives:
- **v₃(2ⁿ − 1) = 1 + v₃(n) for even n**;
- **v₃(2ⁿ + 1) = 1 + v₃(n) for odd n** (use −2 in place of 4).

The same squaring trick on the 2 side gives:
- **v₂(3ⁿ − 1) = 2 + v₂(n) for even n**;
- v₂(9ⁿ − 1) = 3 + v₂(n);
- v₂(5ⁿ − 1) = 2 + v₂(n).

Here x² − 1 = (x − 1)(x + 1), and x + 1 ≡ 2 mod 4 once x ≡ 1 mod 4.

*(T2) Clocks.* For a prime p, the powers of 2 mod p cycle with some period e (the "clock").
- 2ⁿ ≡ 1 exactly when e | n.
- 2ⁿ ≡ −1 is possible only when e is even, and then it happens exactly when n ≡ e/2 mod e.
- If n/d is odd, then (2ᵈ + 1) | (2ⁿ + 1). If d | n, then (2ᵈ − 1) | (2ⁿ − 1). The same holds for 3.

**Setup.** Write m = j − i ≥ 1 and c = b − a ≥ 1. Then

  2ⁱ(1 + 2ᵐ) = 3ᵃ(1 + 3ᶜ).   (★)

**Step 1: i ∈ {1, 2}.**
- 3ᶜ is 1 mod 8 (c even) or 3 mod 8 (c odd), so 1 + 3ᶜ is 2 mod 8 or 4 mod 8. The right side of (★) therefore carries exactly 2¹ or 2².
- 1 + 2ᵐ is odd, so the left side carries exactly 2ⁱ.
- Hence **i = 1 when c is even and i = 2 when c is odd.**
- Also, 1 + 3ᶜ ≡ 1 mod 3, so **v₃(1 + 2ᵐ) = a exactly.**

**Step 2: a ≥ 3 is impossible.**
1. 27 | 2ᵐ + 1. 2⁹ ≡ −1 mod 27 and the clock mod 27 is 18, so m ≡ 9 mod 18: m is an odd multiple of 9.
2. So 2⁹ + 1 = 27·19 divides 2ᵐ + 1, and **19** divides the left side of (★). Since 19 is coprime to 2 and 3, 19 | 1 + 3ᶜ.
3. 3⁹ ≡ −1 mod 19 and the clock is 18, so c is an odd multiple of 9.
4. So 3⁹ + 1 = 4·7·19·37 divides 1 + 3ᶜ, and **7** divides the right side, hence 2ᵐ + 1. That would need 2ᵐ ≡ 6 mod 7, but powers of 2 mod 7 are only 1, 2, 4. ∎

**Step 3: a = 0.** Equation (★) becomes 2ⁱ + 2ʲ = 1 + 3ᵇ.
- *i = 1 (b even, b = 2k):* 2ʲ = 9ᵏ − 1 = (3ᵏ − 1)(3ᵏ + 1). Two powers of 2 that differ by 2 are 2 and 4. So k = 1, b = 2, j = 3: **10 = 2 + 8 = 1 + 9.**
- *i = 2 (b odd):* 3ᵇ − 3 = 2ʲ, so 3 | 2ʲ. That is impossible.

**Step 4: a = 1.** Equation (★) becomes 2ⁱ + 2ʲ = 3 + 3ᵇ.
- *i = 1 (b odd, b ≥ 3):* 2ʲ = 3ᵇ + 1 ≡ 4 mod 8, so j = 2 and b = 1. That contradicts b > a.
- *i = 2 (b even, b = 2k):* 2ʲ = 9ᵏ − 1, which gives k = 1, j = 3: **12 = 4 + 8 = 3 + 9.**

**Step 5a: a = 2, i = 1** (b even, b = 2c′ ≥ 4). The equation is 2ʲ − 9^(c′) = 7.
- The anchor is 16 − 9 = 7. Small cases: j ≤ 4 forces c′ ≤ 1. So take j > 4 and x = c′ − 1 ≥ 1. Subtracting the anchor gives

  **16(2^(j−4) − 1) = 9(9ˣ − 1).**
1. 3s: 9ˣ − 1 ≡ −1 mod 3, so v₃(2^(j−4) − 1) = 2. By (T1), j − 4 is even and v₃(j − 4) = 1, which means **9 ∤ j − 4**.
2. 2s: 2^(j−4) − 1 is odd, so v₂(9ˣ − 1) = 4. By (T1), **x ≡ 2 mod 4**.
3. From step 1, 6 | j − 4, so 63 = 9·7 divides 2^(j−4) − 1. So 7 | 9ˣ − 1, and since 9's clock mod 7 is 3, **3 | x**. Together with step 2, **6 | x**.
4. So 9⁶ − 1 divides 9ˣ − 1, and 9⁶ − 1 contains 9³ + 1 = 2·5·**73**. So 73 | 2^(j−4) − 1. 2's clock mod 73 is 9, so **9 | j − 4**. That contradicts step 1. ∎

**Step 5b: a = 2, i = 2** (b odd, b ≥ 3). The equation is 2ʲ − 3ᵇ = 5.
- The anchor is 32 − 27 = 5. Small cases: j ≤ 5 forces b ≤ 3. So take u = j − 5 ≥ 1 and v = b − 3 ≥ 1 (v is even). Subtracting the anchor gives

  **32(2ᵘ − 1) = 27(3ᵛ − 1).**
1. 3s: v₃(2ᵘ − 1) = 3. So u is even and v₃(u) = 2, which means **18 | u and 27 ∤ u**.
2. 2s: v₂(3ᵛ − 1) = 5, so **v₂(v) = 3**.
3. 18 | u gives 19 | 2¹⁸ − 1 | 2ᵘ − 1, so 19 | 3ᵛ − 1. 3's clock mod 19 is 18, so **9 | v**.
4. So 3⁹ − 1 = 2·13·**757** divides 3ᵛ − 1, and 757 | 2ᵘ − 1. 2's clock mod 757 is 756 = 4·**27**·7, so **27 | u**. That contradicts step 1. ∎

Steps 2–5 cover every (a, i). **Theorem E1.1 is proved.** The only arithmetic is small multiplications and one clock computation (2²⁵² mod 757). Every number is in `raw/P0.txt`.

**Proofreading notes on the brief's draft.** None of these change the result.
- Step 2 of the draft says "2ʲ + 1 = 3^(2c)". The right equation is 2ʲ = 9ᶜ − 1, which is what the factoring uses.
- In the a = 2, i = 1 draft, the 13-and-12 | (j − 4) detour is correct but not needed. The 73 step alone finishes it.
- In the a = 2, i = 2 draft, the 41, 109, 193 and 6481 side calculations are correct (`raw/P0.txt`) but not needed. 19 → 757 finishes it.

---

## E1.2 The base-5 twin 2ⁱ + 2ʲ = 5ᵃ + 5ᵇ

With m = j − i and c = b − a: 2ⁱ(1 + 2ᵐ) = 5ᵃ(1 + 5ᶜ).

- **i = 1 always.** 5ᶜ ≡ 1 or 5 mod 8, so 1 + 5ᶜ ≡ 2 mod 4. Also v₅(1 + 2ᵐ) = a.
- **a = 0:** 5ᵇ − 1 = 2ʲ.
  - If b is odd, 5ᵇ − 1 = 4·(1 + 5 + … + 5^(b−1)) and the bracket is odd, so b = 1, j = 2: **6 = 2 + 4 = 1 + 5**.
  - If b is even, (5^(b/2) − 1)(5^(b/2) + 1) has a factor ≡ 2 mod 4 that would have to equal 2. That is impossible.
- **a ≥ 2 (PROVED by hand, three primes):**
  1. 25 | 2ᵐ + 1. 2¹⁰ ≡ −1 mod 25 and the clock is 20, so m is an odd multiple of 10.
  2. 2¹⁰ + 1 = 25·**41**, so 41 | 1 + 5ᶜ. 5¹⁰ ≡ −1 mod 41 with clock 20, so c is an odd multiple of 10.
  3. 5¹⁰ + 1 = 2·**13**·41·9161, so 13 | 2ᵐ + 1. That gives m ≡ 6 mod 12, and with step 1, m is an odd multiple of 30.
  4. 2³⁰ + 1 = 5²·13·41·**61**·1321, so 61 | 1 + 5ᶜ. 5's clock mod 61 is 30 with 5¹⁵ ≡ −1, so **c is odd**. But step 2 made c a multiple of 10. ∎
- **a = 1:** 2ʲ − 5ᵇ = 3. Both 8 − 5 and 128 − 125 equal 3, and the second one is **130 = 2 + 128 = 5 + 125**.
  - Small cases: j ≤ 7 forces b ≤ 3.
  - Subtracting the 128 − 125 anchor gives **128(2ᵘ − 1) = 125(5ᵛ − 1)**, with pins 100 | u, 125 ∤ u (from 5s) and v ≡ 32 mod 64 (from 2s).
  - This case is stubborn. The relay engine closes it with an **11-prime certificate**: 11, 13, 17, 31, 71, 97, 101, 113, 181, 193, 257 (`raw/E1_relays.txt`).
  - Each step has the same form: "this prime divides one side for every surviving class, so its clock pins the other side". The final step: 2's clock mod 257 is 16 and 5's is 256, and v ≡ 32 mod 64 can't be a multiple of 256.
  - A greedy search (`raw/E1_shortchains.txt`) also needs 11 primes. **I'd call this PROVED with a computer-found certificate: each of its 11 lines is checkable by hand, but finding the order took a machine.**

**The engine (`cascade320.py`).** It keeps u (or m) as an exact set of residues mod L_u, and v (or c) mod L_v.
- For a prime p, if every allowed u gives the same answer to "p | 2ᵘ ± 1", then v must give the same answer to "p | qᵛ ± 1", and vice versa. The set is lifted to the least common multiple of the moduli and filtered. No sampling is involved.
- It re-derives all four base-3 kills on its own (`raw/E1_relays.txt`):
  - a ≥ 3 by 7 → 19;
  - a = 2, i = 1 by a chain ending at 73;
  - a = 2, i = 2 by a chain ending at 241.
- Greedy shortest chains (`raw/E1_shortchains.txt`) reproduce your hand chains:
  - a = 2, i = 1 is **7 → 73**, exactly the brief's;
  - B₅ a ≥ 2 is **41 → 13 → 61**;
  - a = 2, i = 2 closes in 3 primes (41 → 331 → 271) as well as by your 19 → 757.

---

## Controls (`raw/controls.txt`)

| Control | What the engine must do | Result |
|---|---|---|
| **Base-4 family** 2ⁱ + 2ʲ = 4ᵃ + 4ᵇ (infinitely many solutions, i = 2a, j = 2b) | stay open | **Open**: it deduces m even (correct: m = 2c) and nothing more |
| **Planted solution** 8(2ᵘ − 1) = 45(3ᵛ − 1), true at (u, v) = (12, 6): 8·4095 = 45·728 | keep the planted point alive | **Open, with u = 12 and v = 6 still in the surviving classes** |
| **True solutions** 10, 12, 36 (base 3), 6, 130 (base 5) | not be killed | They are exactly the anchors and the small cases the proof sets aside. The census finds them and nothing else for j ≤ 2000 |
| **Base-5 {0,1} family** | same method, different primes | Closed (E1.2). The cases needing a short certificate are exactly where the gap 2ʲ − 5ᵇ has two anchors (3 = 8 − 5 = 128 − 125) |

The base-4 control is the lethal one. If the engine could "prove" emptiness there, every result above would be suspect. It can't: 2ᵐ + 1 and 4ᶜ + 1 agree on every prime whenever m = 2c, so no prime ever forces a class out.

---

## E2. Milestone 320 campaign document

**`harness294/MASTER_BRIEF_278_320.md` is written.** It is built by `scripts/mkbrief320.py` from `MASTER_BRIEF_278_318.md`, which was read against the build reports, and it adds 319 and 320 everywhere.
- **§1 master benchmark table (Before 278 → After 320):**
  - the weight-2 identity row is now **closed for all exponents**;
  - the multi-bit #406 row records weight 2 PROVED for every j;
  - the s_min row is at **K = 49: weight ≤ 49 ⇒ ≤ 78 long steps**;
  - the equivalence row adds **w_hand → ∞**;
  - the ping-pong row adds the 319 records and the next-run reading.
- **§0 and §2 catalog:**
  - (B) equivalences gain w_hand (319);
  - (C) slices gain the all-exponent weight-2 closure and the base-5 twin;
  - new barrier entries 45 (the weight meter can't see handoff starvation) and 46 (anchor relays close fixed-gap {2,3} equations, and say nothing about unbounded weight).
- **§5 directory and script index:** 43 builds, 278–320. Every report is confirmed on disk.
- **Project rule pass.** Person-named labels in the old prose were renamed to their mechanics ("large-deviation constant", "moment-interpolation exponent", "{0,1}-digit set", "frequency sum", "±1-character spectrum", "cross-determinant", "approximation exponent", and so on). Folder names are unchanged.

**Harness.**
- `python3 -I harness294/blindspot_harness.py --selftest` gives **SELFTEST PASSED** (32 of 32, `raw/selftest320.txt`).
- `BLINDSPOT_CHALLENGE.md` is **resynced to 320**. It had said "synced to 306", and its Rung 3(b) still listed rungs closed in 311–313.
  - Rung 3(b) now lists the live rungs: weight 16, co-weight s = 8, R = 4, and two-bit weight 4 with i ≥ 301.
  - Rung 4's do-not-resubmit list gains: weight ≤ 49 ⇒ ≤ 78; w_hand → ∞ is the same cell; and fixed-gap identities close by anchor relays but don't transfer to unbounded weight.
  - The pre-320 copy is in `harness294/raw/BLINDSPOT_CHALLENGE_pre320.md`.

---

## Verdict

1. **Theorem E1.1 (PROVED by hand, all exponents):** 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ only for 10, 12, 36. Build 308's OPEN entry is closed, and its continued-fraction bound is retired.
2. **Theorem E1.2 (PROVED, with an 11-prime certificate in one case):** 2ⁱ + 2ʲ = 5ᵃ + 5ᵇ only for 6 and 130.
3. **What it does and doesn't touch.** This finishes the weight-2 slice of multi-bit #406. It does not move #406 itself.
   - The method works because the case split fixes the gap between the two big powers.
   - A counterexample 2ⁿ ∈ 𝒞₃ has unbounded weight, so there is never a fixed gap to anchor on.
   - The empty cell is still empty.

### Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ ⟺ {10, 12, 36}, all exponents | PROVED (by hand) | A | weight slices | No |
| 2ⁱ + 2ʲ = 5ᵃ + 5ᵇ ⟺ {6, 130} | PROVED (machine-found certificate for a = 1) | A | weight slices | No |
| Anchor-relay method for fixed-gap {2,3}/{2,5} equations; relay engine `cascade320.py` | PROVED (each step) / tooling | A | — | No |
| Census j ≤ 2000, both bases | COMPUTER-ASSISTED | D | — | No |
| Base-4 and planted controls survive | COMPUTER-ASSISTED | control | — | No |
| MASTER_BRIEF_278_320, harness selftest, challenge resync | — | archive | — | — |
| #406 unbounded weight | OPEN | — | aperiodic | **Yes** |

### Milestone 320 standing benchmarks

| Benchmark | After 318 | **After 320** |
|---|---|---|
| Weight-2 identity 2ⁱ + 2ʲ = 3ᵃ + 3ᵇ | only 10, 12, 36 for j < 10¹⁵³¹; all j OPEN | **only 10, 12, 36, all exponents (PROVED)** |
| Base-5 twin 2ⁱ + 2ʲ = 5ᵃ + 5ᵇ | 6, 130 seen in scans | **only 6, 130 (PROVED)** |
| Two-bit #406 by weight | 1: {3, 9}; 2: {10, 12, 36} to 10¹⁵³¹; 3, 5, 7 empty; 4 for i ≤ 300 | **2: all j**; the rest unchanged; weight 4 with i ≥ 301 is OPEN |
| B₃,₂ weight tree | ≤ 44 ⇒ ≤ 70 | ≤ 49 ⇒ ≤ 78 (319) |
| Relay equivalences | s_min, M(K), ping-pong chain | + w_hand (319) |
| #406 floors | wt ≥ 16, co-weight ≤ D − 8, R ≥ 4, A_Q ≥ 13 | unchanged |
| Wall break | No | **No** |
