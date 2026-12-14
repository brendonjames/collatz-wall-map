# Build 296: one-variable p-adic interpolation on #406 and B₃,₂: roots always exist, and the handoff clock

**Folder:** `padicsml296/`
- `scripts/padicsml296.py` (modes `P0 | E1 | E2 | CTRL`)
- `raw/`: `P0.txt`, `E1.txt`, `E2.txt`, `CTRL.txt`
- this report
- updated campaign brief `harness294/MASTER_BRIEF_278_296.md`

House rule: no names on tools. The "dominant-coefficient root bound" below is the elementary fact that a convergent p-adic power series has at most as many roots as the index of its last smallest-valuation coefficient. It comes from comparing coefficient sizes: if one coefficient strictly dominates all the later ones, the series behaves like a polynomial of that degree on ℤ_p.

## Bottom line

1. **On ℤ₃, every Cantor integer has a root (PROVED).**
   - For every K ≡ 1 mod 3, the equation 4ᵐ = K has **exactly one** root m̂(K) in ℤ₃. The reason is that log 4 has 3-adic valuation exactly 1, so m ↦ 4ᵐ is a bijection from ℤ₃ onto 1 + 3ℤ₃.
   - The root bound is 1 for all 512 Cantor K below 3¹⁰. The roots that are honest nonnegative integers are exactly K = 1, 4, 256, which is **n = 0, 2, 8**.
   - So a 3-adic power-series argument can never exclude a single K. Your three-line argument is right, and it's a clean meta no-go.
2. **On ℤ₂, the twin statement holds (PROVED).**
   - Write the prefix sum as S = 1 + Σ 3^(aᵢ). Then S + 3ᶜ = 0 has a unique root ĉ ∈ ℤ₂ exactly when S ≡ 5 or 7 mod 8. That is 45 of the 55 weight-4 prefixes; it depends on the prefix, not on w.
   - When the root exists, **v₂(S + 3ᶜ) = 2 + v₂(c − ĉ)** for every integer c of the matching parity. There were 0 failures on every prefix 0 < a < b ≤ 12 against c < 300.
   - The prefix (1, 2) gives ĉ = log₃(−13) ≡ 5, 5, 5, 69, 69, 69, 581, 581, 2629 (mod 2⁴ … 2¹²). The integer 5 agrees with ĉ to exactly 6 bits, and **13 + 3⁵ = 2^(2+6) = 256 is n = 8**.
3. **The handoff-fuel clock (PROVED + COMPUTER-ASSISTED).** A ghost-−5 run of length m that hands off to −9 deposits:
   - fuel **3** if u ≡ 1 mod 4;
   - fuel **4** if u ≡ 3 mod 8;
   - fuel **5 + v₂(m − m̂(u))** if u ≡ 7 mod 8, where m̂(u) ∈ ℤ₂ is the 2-adic "time" with 9^m̂ = −1/u.
   - The mirror law holds for −9 → −5.
   - Checks: 12,400 + 12,400 identity checks, and 1,000 live B₃,₂ orbits whose word, landing, fuel and the ⌊fuel/3⌋ L′ steps that follow all match. 0 failures anywhere.
4. **Each place alone always has a root. Only the two places plus size together see integers.** That's the honest verdict of the interpolation lens on both problems. The empty cell stays empty.

---

## P0. Premise checks (`raw/P0.txt`)

| # | Premise | Verdict |
|---|---|---|
| P0.1 | 4ᵐ = Σ C(m,k)·3ᵏ converges on all of ℤ₃ | **Right.** Checked as an identity for m < 60. |
| P0.2 | Trit j of 4ᵐ is locally constant on balls of radius 3^(−j), not one power series | **Right.** It depends only on m mod 3ʲ: 0 violations for j ≤ 6. A non-constant, locally constant function is not analytic. |
| P0.3 | 4ᵐ = 1 + 3ᵃ has exactly one 3-adic root; at a = 1 it's m = 1 | **Right.** The bound is 1 for every a. For a = 2…6 the root is a non-integer ghost (for example m̂ ≡ 276789 mod 3¹² at a = 2). |
| P0.4 | 1 + 3ᵃ = 0 has no 2-adic root | **Right.** 3^(ℤ₂) is exactly the classes 1 and 3 mod 8, and −1 ≡ 7. Consequence (PROVED): v₂(1 + 3ᵃ) ≤ 2, so 1 + 3ᵃ = 2ⁿ forces n ≤ 2. |
| P0.5 | ĉ = log₃(−13) ≡ 5 mod 64 and 69 mod 128 | **Right.** |
| P0.6 | "S ≡ 5 or 7 mod 8 for every even w ≥ 4" | **Half right.** A root exists iff S ≡ 5 or 7 mod 8, but that's a property of the prefix. For w = 4 it fails exactly when both a and b are even (10 of 55 prefixes). Those prefixes have v₂ ≤ 2 forever, so they're closed outright. |
| P0.7 | v₂(9ᵐu + 1) = 3 + v₂(m − m̂(u)) for u ≡ 7 mod 8 | **Right.** The side remark "(9ᵐu + 1)/8 ≡ (u + 1)/8 − m mod 4" is true and in fact holds mod 8, because (9ᵐ − 1)/8 = m + 8·C(m, 2) + … |
| P0.8 | "v₂(m − m̂) can't exceed log₂ m unless …" | **A restatement, not a bound.** The real ceiling is size: 3 + v₂(m − m̂) = v₂(9ᵐu + 1) ≤ log₂(9ᵐu + 1). Large values do occur, exactly at m ≡ m̂ mod 2ᵏ. |

---

## E1. #406 through one-variable interpolation (`raw/E1.txt`)

### E1.1 The 3-adic side (PROVED + COMPUTER-ASSISTED)

**The mechanism, from scratch.**
- Write log(1 + 3) = 3 − 9/2 + 27/3 − … . Term k has valuation k − v₃(k), which is at least 2 for k ≥ 2, so v₃(log 4) = 1.
- Then F_K(m) = 4ᵐ − K = (1 − K) + Σ (log 4)ᵏ/k!·mᵏ.
- Its coefficients have v₃(c_k) = k − v₃(k!). That is 1 at k = 1 and at least 2 for every k ≥ 2.
- So when K ≡ 1 mod 3, the linear term is the last smallest one: at most one root.
- One root does exist, because log maps 1 + 3ℤ₃ onto 3ℤ₃ and exp maps it back. So there is exactly one.
- When K ≡ 2 mod 3 the constant term dominates and there is no root. That's the odd-n case.

**Computation.** Every one of the 512 Cantor K < 3¹⁰ has bound 1 and a root, found mod 3³⁰. The roots that are nonnegative integers are only **K = 1, 4, 256**.

The other roots look like "random" 3-adic integers. The longest stretch over which a root mimics a small integer (m̂ mod 3ᵏ ≤ 2k + 2) is k = 2 for 264 of the K values, and the counts fall off geometrically after that.

**Reading, yes-and.** Your instinct to put n into an analytic variable is exactly what makes fixed-term equations finite. But here it backfires on #406: **every** Cantor K has its own exact 3-adic exponent. That's 2^ℵ₀ Cantor 3-adic integers and 2^ℵ₀ roots. The 3-adic place alone is blind, and the only thing that kills a K is that m̂(K) isn't a nonnegative integer, which is a size fact.

### E1.2 The 2-adic twin (PROVED + COMPUTER-ASSISTED)

**The law.** On each parity class, 3ᶜ = 3^(c₀)·9ᶻ is analytic, with v₂(log 9) = 3. The image 3^(ℤ₂) is exactly {1, 3 mod 8}. Since v₂(3ˣ − 1) = 2 + v₂(x) for even x:

- **S + 3ᶜ has a root ĉ ∈ ℤ₂ iff S ≡ 5 or 7 mod 8.**
- In that case, v₂(S + 3ᶜ) = 1 when c ≢ ĉ mod 2, and = 2 + v₂(c − ĉ) otherwise.

This was checked on every prefix 0 < a < b ≤ 12 and every c < 300, with 0 failures. The only integer solution in that range is (1, 2, 5) → n = 8.

**Closing one family by its 2-adic digits.** Any solution S + 3ᶜ = 2ⁿ needs c ≡ ĉ mod 2^(n−2) with n > 1.585·c. Each dyadic range [2ʲ, 2^(j+1)) holds at most one candidate, namely ĉ mod 2^(j+1). For prefix (1, 2):

| range of c | candidate | verdict |
|---|---|---|
| [8, 16), [16, 32), [32, 64) | none (ĉ mod 2^(j+1) = 5 is too small) | closed |
| [64, 128) | 69 | needs ĉ ≡ 69 mod 2¹⁰⁸: **fails** |

So 13 + 3ᶜ = 2ⁿ has no solution with 8 ≤ c < 128, read straight off the digits of ĉ. Doing this per prefix is finite work per range. But there are infinitely many ranges and infinitely many prefixes, so the lens closes one family at a time, never all of them.

**The two places at n = 8.** On the 3-adic side, m̂(256) = 4 is an honest integer. On the 2-adic side, ĉ(13) agrees with 5 for exactly 6 bits, and 2 + 6 = 8. **n = 8 is the moment both clocks read an integer at once.** Everywhere else, at least one of them is a ghost.

---

## E2. The B₃,₂ handoff-fuel clock (`raw/E2.txt`)

**Setup (Build 281).** A ghost-−5 run starts from x + 5 = 2^(3m + r)·u with u odd. After m long steps, x_m + 5 = 2ʳ·9ᵐ·u. With r = 2, x_m + 9 = 4(9ᵐu + 1), so the fuel on ghost −9 is f = 2 + v₂(9ᵐu + 1).

**The law (PROVED, two lines).**
- 9 = 1 + 8, so the powers 9ˣ (x ∈ ℤ₂) fill exactly 1 + 8ℤ₂, and v₂(9ˣ − 1) = 3 + v₂(x).
- If u ≡ 7 mod 8, then −1/u ≡ 1 mod 8, so −1/u = 9^m̂ for a unique m̂(u) ∈ ℤ₂.
- Then 9ᵐu + 1 = u·9^m̂·(9^(m − m̂) − 1), which gives **v₂ = 3 + v₂(m − m̂(u))**.
- For u ≡ 3 mod 8: 9ᵐu + 1 ≡ u + 1 ≡ 4 mod 8, so v₂ = 2 and the fuel is 4.
- For u ≡ 1 mod 4: v₂ = 1 and the fuel is 3.

| u class | fuel on −9 | depends on m? |
|---|---|---|
| 1 mod 4 | 3 | no |
| 3 mod 8 | 4 | no |
| **7 mod 8** | **5 + v₂(m − m̂(u))** | yes, through the 2-adic clock |

The mirror law holds as well: −9 → −5 with u ≡ 1 mod 8 gives fuel 5 + v₂(m − m̌(u)), where 9^m̌ = 1/u.

**Checks (COMPUTER-ASSISTED).**
- All u ≡ 7 mod 8 below 500 and all 1 ≤ m ≤ 200, with m̂ known mod 2⁷⁰⁰: 12,400 cases, 0 failures.
- The mirror law: 12,400 cases, 0 failures.
- 1,000 live orbits x₀ = 2^(3m+2)·u − 5 (u < 200, m ≤ 40). In every one:
  - the word is Lᵐ;
  - the landing is 4·9ᵐu − 5 ≡ 7 mod 8;
  - the fuel is 5 + v₂(m − m̂);
  - exactly ⌊fuel/3⌋ L′ steps follow.

**The ghost clock (MEASURED).** Up to run length M, the record fuel is 5 + (the largest k such that some 1 ≤ m ≤ M has m ≡ m̂ mod 2ᵏ). That's about 5 + log₂M, and the prediction matches the measured record in every case:

| u | m̂ mod 2¹⁶ | record fuel at M = 10 / 100 / 1000 / 10000 |
|---|---|---|
| 7 | 64937 | 10 / 12 / 15 / 18 |
| 15 | 57722 | 9 / 11 / 18 / 19 |
| 23 | 4083 | 9 / 11 / 14 / **24** |
| 127 | 9552 | 8 / 13 / 15 / 21 |
| 511 | 34112 | 8 / 13 / 15 / 20 |

**Reading, yes-and.**
- Your formula is exactly right, and it gives the handoff a clock face. A big tank is only handed over when the run length m happens to agree with a fixed 2-adic target m̂(u) in many low bits. u = 23 is a good example: m = 4083 shares 19 bits with its target and hands over fuel 24.
- A long binge strings handoffs together. Each new (m, u) is set by the previous tank, so the targets move.
- The open question is whether the landings can keep hitting moving targets. That's a chained statement this build doesn't prove (CONDITIONAL / OPEN).
- The per-handoff law is clean, but it is machine-blind (see CTRL).

---

## CTRL. Lethal controls (`raw/CTRL.txt`)

| control | result |
|---|---|
| **5x+1 / B₅** | The same clock law holds with 5 = 1 + 4: v₂(5ᵐu + 1) = 2 + v₂(m − m̂₅(u)), with 0 failures. **5x+1 diverges, so the clock law can never prove convergence on its own.** It's tank bookkeeping, and it works on any machine. |
| Negative cycles | u = −1 gives root m̂ = 0, an honest integer: the ghost itself is the case where the clock reads an integer time. Checked for m < 300. −17 and −1 run single-ghost 3x+1 relays, where the law is vacuous. |
| Rational ghosts 76/5, 251/13 | Any 2-adic unit u obeys the clock. 251/13 (≡ 7 mod 8 2-adically) follows the law with 0 failures; 76/5 ≡ 4 mod 8 has constant fuel. **Rationals with odd denominators tick exactly like integers.** |
| B₃, halving | One ghost or none, so there is no handoff to measure. |
| **Base-5 {0,1} analogue** | 16 = 1 + 15 and v₅(log 16) = 1, so every K ≡ 1 mod 5 has an exact 5-adic root (199 checked mod 5¹¹). Same no-go. |
| **Base 4** | 4ᵏ is always a {0,1} string. Every root is a genuine integer, and there are infinitely many true solutions. The lens says "root exists" and is right: no false alarm, and also no way to tell real from ghost. |

---

## Verdict

- **The single-place interpolation theorem (PROVED).** For every K ≡ 1 mod 3 (in particular every Cantor K), 4ᵐ = K has exactly one root in ℤ₃. For every prefix with S ≡ 5 or 7 mod 8, the last exponent has exactly one root ĉ in ℤ₂, with v₂(S + 3ᶜ) = 2 + v₂(c − ĉ). Prefixes with S ≡ 3 mod 8 have no root and are closed for all large n. So single-place power-series arguments cannot close #406. Separation needs both places together with size, which is the same weld Build 280 isolated.
- **The handoff-fuel formula (PROVED).** v₂(x′ + 9) = 5 + v₂(m − m̂(u)) for u ≡ 7 mod 8, constant 3 or 4 otherwise, with the mirror law for −9 → −5.

## Status and Audit 269 placement

| finding | status | bucket | closure axis | empty cell? |
|---|---|---|---|---|
| 4ᵐ = K has exactly one ℤ₃ root for every K ≡ 1 mod 3; integer roots only for n = 0, 2, 8 (K < 3¹⁰) | PROVED / COMPUTER-ASSISTED | A (meta no-go on single-place tools) | — | No |
| 2-adic last-exponent root iff S ≡ 5, 7 mod 8; v₂(S + 3ᶜ) = 2 + v₂(c − ĉ) | PROVED (0 failures to c < 300) | A | — | No |
| Prefix (1, 2) closed for 8 ≤ c < 128 from the digits of ĉ | COMPUTER-ASSISTED | D | — | No |
| Handoff-fuel clock 5 + v₂(m − m̂(u)), mirror law | PROVED + COMPUTER-ASSISTED (25,800 identities, 1,000 live orbits) | A (2-adic digits) | — | No |
| Record fuel ≈ 5 + log₂M | MEASURED | C | — | No |
| Chained handoffs hitting moving clock targets | OPEN | — | — | **Yes, it lives here** |
| The clock law holds on 5x+1 and on rational u | PROVED | A (lethal control) | rational ghosts | No |

## Standing benchmarks

No #406 floor moved; this build is a no-go plus a structural law. The new entries are:
- the single-place interpolation no-go on both problems;
- the exact handoff clock.

Everything else is as in `harness294/MASTER_BRIEF_278_296.md`, which is saved and verified. It now carries:
- Build 295's frontier (tube empty on [6, 32768], record 226,797);
- the width-neutral lattice;
- the B₅ / B₅,₂ phases;
- Build 296's two theorems, as barrier-catalog entries 19 and 20;
- the folder index through 296.
