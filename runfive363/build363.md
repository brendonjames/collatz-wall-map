# Build 363: a minimal certificate for the R = 4 ghost, and the first real look at the R = 5 three-pair ghost

Folder: `runfive363/`. Scripts in `scripts/`, raw outputs in `raw/`.

Every statement is about counterexamples 2ⁿ with n > 8 whose base-3 digits are all 0 or 1 and whose 1-digits form exactly R runs.

---

## The short version

**The R = 4 kill now has a certificate you can read in one sitting (COMPUTER-ASSISTED, two tiny sieves).**
- 337's E = 3840 kill reproduces exactly in C: 52,224 → 0 survivors, and every control and switch-off matches. One new detail turned up: with the 2-adic lens fully off, there are 4 extra survivors at a ≡ −6.
- The kill comes from a clash between two small clocks, using **7 primes in all**:
  - **Clock 768:** the four primes **13, 97, 193, 769** with mod 1024 force **a ≡ 0 mod 384**.
  - **Clock 1280:** the three primes **17, 257, 641** with mod 1024 forbid **128 | a**.
  - Since 384 is a multiple of 128, no exponent can satisfy both. Each side is minimal: drop any one of its primes and the clash disappears.
- The collapse trace fits in eight lines (P0.2). At a single clock, a 6-prime core at E = 3840 is checked in P0.2 too.

**R = 5's three-pair ghost does NOT die at E = 3840 (COMPUTER-ASSISTED witness, PROVED mechanism).** I built an exact three-pair sieve that never loops over E⁶. It matches brute force exactly at three small clocks. Then:
- At E = 3840, with all 16 lens primes and the depth-10 lens, the ghost keeps an exact local solution:

  a ≡ 0, (x₁, x₂, x₃) = (0, 0, 176), c₁ = c₂ = c₃ = 1920 (mod 3840).

  It passes every lens, with no fudge. I call it the **triple half-turn**: each pair turns 3 by half its clock.
- The mechanism is PROVED for every clock whose 2-part is exactly 2⁸:
  - each half-turn pair is ≡ 0 modulo every lens prime except the "top" ones;
  - mod 1024, three halves make −512;
  - so the family lives exactly as long as 1 + 3ᵘ + 3ᵛ ≡ 0 can be solved modulo the top primes.
- 257 is the only top prime at 3840. A scan of clocks 256·m finds that the family first dies at **E = 13,056 = 256·51**, killed by the new top prime **26113**.
- Whether the *whole* three-pair ghost dies at 13,056 is OPEN. That clock is far beyond this build's sieve.

**Base-5 R = 5 closes completely (COMPUTER-ASSISTED)**, using 324's engine: 29 node evaluations and an all-ones fold with 0 of 240 residues alive, in 336 s. **Base-3 R = 5 is not run.** One node takes over 4 minutes in the Python engine. The C 4+4 engine the brief asked for was not built this round (scoped out honestly, see E1).

**Build 360 follow-up:** decade 18 finished clean. Record T = 143 at ξ = 439,797,727,552,450,048, 0 overflow cells, so every ξ ∈ [1, 10¹⁸) leaves the half tube (COMPUTER-ASSISTED). `build360.md` and the master brief are updated.

---

## P0. Premise checks

### P0.1 The C port reproduces 337 exactly (COMPUTER-ASSISTED)

`scripts/r4min363.c` is a direct port of 337's hash sieve.
- It covers every (x₁, c₁, x₂, c₂) mod E for each a: the target LHS(a) − pair₁ is looked up among all pair₂ values, keyed by the full lens vector.
- Every reported tuple is re-checked exactly, lens by lens.
- Runs are single-threaded, because the build shared the machine with decade 18.

| run | 337 | 363 (C) | file |
|---|---|---|---|
| E = 768, 8 primes + mod 1024, 6 \| a | 52,224, a ∈ {0, 384}, c₁ 2-profile {1:12, 5:4, 6:6} | **52,224**, a ∈ {0, 384}, same profile, 0 bad re-checks, 13.5 s | `P0_depth.txt` |
| E = 3840, 16 primes + mod 1024, a prefiltered by the 768 verdict | 0 | **0** (69 s) | `P0_E3840_prefilt.txt` |
| depth 9 (mod 512) switch-off | 29,809,920 | **29,809,920** | `P0_depth.txt` |
| depth 0 (2-adic lens off) | 29,809,920 | **29,809,924**: see below | `P0_depth.txt` |
| anchor world: a = 0 exactly, honest 2-adic side 2⁹ − 512 = 0 | 29.8 M, (0,7,0,9,0) found | **29,809,920, (0,7,0,9,0) FOUND** | `P0_anchor.txt` |
| 20 planted identities (K replaced, exponents up to 400, K up to 360 digits) | 20/20 | **20/20** | `P0_planted.txt` |
| planted 2423·2¹¹ and 2423·2¹³ | both found | **both found** (4 survivors each in their a class) | `P0_planted.txt` |

**The depth-0 detail.** With the 2-adic lens fully off, the correct prefilter is the E = 768 verdict *with the lens off too*. That verdict lets through a ∈ {0, 378, 384, 762} mod 768, not just {0, 384}.
- 337 used the depth-10 prefilter for its switch-offs, so it never looked at a ≡ 762.
- Lifted to 3840, a ≡ 3834 (that is, a ≡ −6) carries **4 extra survivors**. There 2^(a+9) ≡ 2³ = 8 at every odd lens, so the two pairs only have to make 8 − 512 = −504, and nothing odd objects.
- The real 2-adic side kills these at once: −504 has 2-part 2³, while −512 needs 2⁹.

The 337 switch-off conclusion stands unchanged: depth 10 does the killing.

On speed: the brief hoped for under 2 s at E = 3840. On one thread, the full 16-prime pass over 10 a-residues takes 69 s (6.6 s per a: 14.7 M hash probes, each touching 17 lenses). With 4 threads it would be about 17 s. Fast enough for everything below, but not 2 s.

### P0.2 The minimal certificate for R = 4

The ghost: 2⁹(2ᵃ − 1) = 3^x₁(3^c₁ − 1) + 3^x₂(3^c₂ − 1). G1 gives 6 | a and a ≥ 1458, so the depth-10 lens reads −512 on the left.

**First: no smaller clock works on its own.** With every lens prime that each clock has, plus mod 1024:

| clock E | lens primes | survivors | alive a-residues |
|---|---|---|---|
| 256 | 5, 17, 257 | 229,600 | all 128 even residues |
| 768 | 5, 7, 13, 17, 97, 193, 257, 769 | 52,224 | {0, 384} |
| 1280 | 5, 11, 17, 41, 257, 641 | 18,688 | 132 of 640 |
| 3840 | all 16 | **0** | none |

So E_min = 3840 among the clocks the depth-10 lens allows (those divisible by 256 and dividing 3840).

**The clash (COMPUTER-ASSISTED, two small sieves; the logic joining them is PROVED).**

1. *Clock 768 forces a ≡ 0 mod 384.* Lenses 13, 97, 193, 769 and mod 1024, over a ≡ 0 mod 6. The collapse trace (`raw/P02_trace.txt`):

   | primes on | survivors | alive a mod 768 | alive a not divisible by 128 |
   |---|---|---|---|
   | (mod 1024 only) | 130,459,631,616 | 128 | 126 |
   | + 769 | 214,753,280 | 128 | 126 |
   | + 193 | 40,140,800 | 22 | 20 |
   | + 97 | 38,961,152 | 4: {0, 378, 384, 762} | 2 |
   | + 13 | 37,355,520 | **2: {0, 384}** | **0** |

   Minimal: dropping 13, 97, 193 or 769 lets through a ≡ 378/762, a ≡ 96·k, a ≡ 120/156/…, or a ≡ 72/168/…, respectively (`raw/P02_clash_768.txt`). Note that 13's job is to evict a ≡ −6 mod 384, the same "−6" class that showed up in the depth-0 switch-off. The other four 768 primes (5, 7, 17, 257) turn out to be passengers for this step.

2. *Clock 1280 forbids 128 | a.* Lenses 17, 257, 641 and mod 1024, over the ten residues a ≡ 0 mod 128 (mod 1280):

   | primes on | survivors | alive a ≡ 0 mod 128 |
   |---|---|---|
   | (mod 1024 only) | 78,643,200,000 | all 10 |
   | + 641 | 185,907,200 | all 10 |
   | + 257 | 102,400 | all 10 |
   | + 17 | **0** | **none** |

   Over all 640 even residues, {17, 257, 641} leave 2,193,120 survivors at 620 residues. None of those residues is divisible by 128, which is why this clock can't finish the job alone. Minimal: {257, 641}, {17, 641} and {17, 41, 257} (so also {17, 257}) all leave multiples of 128 alive (`raw/P02_E1280_alive_b.txt`, `raw/P02_clash_1280.txt`).

3. *Joining them (PROVED).*
   - Any true solution gives a survivor at both clocks: reduce the exponents mod 768, and separately mod 1280.
   - Step 1 says a ≡ 0 mod 384, so 128 | a.
   - Step 2 says 128 ∤ a.
   - Contradiction. ∎

You can read this as two "shadows" of the same exponent a. The 768-world (all 3-orders dividing 48 or 256) pins a's 2-part to at least 2⁷ and its 3-part to at least 3. The 1280-world (641's order-640 3-clock, combined with 17 and 257) refuses a 2-part that large. Neither world sees the other's reason, and together they leave nothing.

**At a single clock: a 6-prime core at E = 3840 (COMPUTER-ASSISTED).** The set {5, 13, 97, 257, 7681, 15361} plus mod 1024 gives **0 survivors** at E = 3840.
- The run covers the 560 a-residues left after this set's own E = 768 verdict, which uses 5, 13, 97, 257 and leaves 112 residues mod 768. That prefilter is sound because every 3840 survivor projects to a 768 survivor. It took 689 s on 3 threads (`raw/P02_core6_E3840_verify.txt`).
- It is minimal. Dropping any one prime revives survivors: 5 → 4, 13 → 8, 97 → 60, 257 → 61,978,240, 7681 → 7,348, 15361 → 18,046.
  - Those counts come from the first greedy pass. Its prefilter bug (below) could only *remove* a-residues, so any survivor it reports is a real survivor. These are lower bounds, and positive is all minimality needs.
- So: **6 primes at one clock, or 7 primes split across two smaller clocks.** The two-clock version is the one a person can follow, because each side is a small sieve with an eight-line trace.
- The fixed greedy pass (`raw/P02_core_greedy_partial.txt`) got as far as dropping 11, 31, 41, 61, 241, 641, 769, 193 and keeping 7681, 15361, 257. I stopped it there, because each remaining step was taking about 28 minutes on one thread. Its set at that point, {5, 7, 13, 17, 97, 257, 7681, 15361}, contains the 6-prime core above.

(An honesty note: the first greedy pass had a bug. The C sieve printed at most 40 alive a-residues, and the driver read that line as the whole list. That silently thinned the E = 256 prefilter and could fake a kill. I found it while checking the 1280 numbers, fixed the print, and re-ran the whole pass. The bad pass is kept as `raw/P02_core_TRUNCATED_PREFILTER_BUG.txt` so it can be compared, and nothing in this write-up comes from it.)

---

## E2. The R = 5 three-pair ghost

On the 1110010 prefix (3³ − 3⁵ + 3⁶ = 513 = 2⁹ + 1), R = 5 leaves

  2⁹(2ᵃ − 1) = 3^x₁(3^c₁ − 1) + 3^x₂(3^c₂ − 1) + 3^x₃(3^c₃ − 1),  7 ≤ x₁ < x₁ + c₁ < x₂ < x₂ + c₂ < x₃ < x₃ + c₃.

### E2.1 G1 still holds with three pairs (PROVED)

**The 3-part of the right side is exactly 3^x₁.**
- Divide the right side by 3^x₁. You get (3^c₁ − 1) + 3^(x₂ − x₁)(3^c₂ − 1) + 3^(x₃ − x₁)(3^c₃ − 1).
- Both later shifts are at least 1, so mod 3 this is 3^c₁ − 1 ≡ −1. That is not 0.
- So v₃(right side) = x₁.

**The 3-part of 2ᵃ − 1, built by hand.**
- If a is odd, 2ᵃ ≡ −1 mod 3, so 3 ∤ 2ᵃ − 1.
- If a = 2m, then 2ᵃ − 1 = 4ᵐ − 1. Write y = 4ᵐ.
  - When 3 ∤ m: (4ᵐ − 1)/3 = 1 + 4 + … + 4^(m−1) ≡ m mod 3, which is not 0. So the 3-part is exactly 3.
  - Tripling m: 4^(3m) − 1 = (y − 1)(y² + y + 1). Since y ≡ 1 mod 3, write y = 1 + 3t. Then y² + y + 1 = 3 + 9t + 9t² ≡ 3 mod 9. So each tripling adds exactly one factor of 3.
- So v₃(2ᵃ − 1) = 1 + v₃(a/2).

**Putting them together.** x₁ ≥ 7 forces v₃(a/2) ≥ 6. So 2·3⁶ = 1458 divides a: a ≥ 1458, 6 | a, and 2^(a+9) ≡ 0 mod 2^1467. In particular the depth-10 lens reads the left side as −512 mod 1024, for free. Same as R = 4.

### E2.2 The 2-adic parity rule (PROVED)

- The left side has 2-part exactly 2⁹, because 2ᵃ − 1 is odd.
- Each term T = 3^x(3^c − 1) has 2-part:
  - 2¹ when c is odd (3^c ≡ 3 mod 8, so 3^c − 1 ≡ 2 mod 8);
  - 2^(2 + v₂(c)) when c is even (3^c − 1 = (3^(c/2) − 1)(3^(c/2) + 1), and induct).
- If exactly one c is odd, the sum has 2-part 2¹. If all three are odd, the sum of three numbers ≡ 2 mod 4 is ≡ 2 mod 4, so the 2-part is again 2¹. Either way it is not 2⁹.
- **So the number of odd c_r is 0 or 2.**

Sharper still: the sum must have 2-part exactly 2⁹. With two odd c's, the two 2¹-terms must cancel each other far enough that, together with the third term, exactly 2⁹ is left. With none odd, the terms' 2-parts 2^(2 + v₂(c_r)) must combine to exactly 2⁹. I didn't turn this into a clean case list. The mod 1024 lens in the sieve enforces it exactly anyway.

### E2.3 The degenerate shadows all fall back to dead ghosts (PROVED)

These are the ways three pairs can "pretend" to be fewer, working in residues mod E. Each reduces to a smaller ghost the depth-10 lens already handles.
- **Null pair** (c_r ≡ 0 mod E): that pair is ≡ 0 at every lens, including mod 1024, because 256 | E. What's left is the R = 4 two-pair ghost, dead at 3840 (P0.1).
- **Merge** (x_(r+1) ≡ x_r + c_r): 3^x(3^c − 1) + 3^(x+c)(3^d − 1) = 3^x(3^(c+d) − 1), which is again the R = 4 ghost. Dead at 3840.
- **Cancellation** (x_s ≡ x_r + c_r and c_s ≡ −c_r): the two pairs sum to 0 at every lens. What's left is the R = 3 one-pair ghost 2⁹(2ᵃ − 1) ≡ 3^x(3^c − 1). That dies at any clock with 256 | E and the lenses 193, 257, 1024 (all present from E = 768 up), by 324's two-prime argument run on residues:
  1. Mod 1024 the left side is −512 (G1), so 3^c − 1 has 2-part exactly 2⁹. Then c is even with v₂(c) = 7, and this is readable mod 256.
  2. Then 16 | c, so 193 | 3^c − 1 (3 has clock 16 mod 193). So 193 | 2ᵃ − 1 and 96 | a, which gives 16 | a.
  3. So 257 | 2ᵃ − 1 (2 has clock 16 mod 257), hence 257 | 3^c − 1 and 256 | c. That contradicts v₂(c) = 7. ∎

So at E = 3840 any survivor must be a *genuine* three-pair residue pattern. The question is whether one exists.

### E2.4 The sieve (COMPUTER-ASSISTED engine, cross-checked)

Looping over all six exponents is E⁶ ≈ 3·10²¹ at E = 3840: hopeless. The trick is that each lens prime only sees the exponents mod *its own* 3-clock, so the lenses can be stacked in levels.

- **Level A:** primes whose 3-clock divides e_A (at 3840: 5, 7, 13, 17, 41, 97, 193, 769, all with 3-clock dividing 48). A pair × pair × pair meet-in-the-middle over the 48² single pairs lists every ordered triple of pairs mod 48 that fits. At most 2304² lookups per a.
- **Level B:** primes whose 3-clock divides e_B (11, 31, 61, 241 divide 240). Each level-A triple lifts to (e_B/e_A)⁶ = 5⁶ residue patterns mod 240, each tested directly.
- **Level C:** the rest (257, 641, 7681, 15361 and mod 1024, all with 3-clock dividing 1280). They share only the exponents mod g = gcd(240, 1280) = 80 with level B. For each B-surviving pattern, the number of lifts mod 1280 that fit level C is counted by a second meet-in-the-middle and memoised by the pattern mod 80.
- Since lcm(240, 1280) = 3840, a residue tuple mod 3840 is *exactly* a B-lift and a C-lift agreeing mod 80. So the survivor count is exact.

Two programs implement this: `r5lift363.c` (C shares only what A already fixes) and `r5full363.c` (C also shares the B-lift's mod-5 part). Both were checked against an independent brute force, `r5brute363.py`, which counts the triples directly by convolving the pair histogram over ℤ/M:

| clock | levels | brute force | engine |
|---|---|---|---|
| E = 16 | A {5}, C {17, mod 64} | 109,304 | **109,304** (r5ghost363) |
| E = 48 | A {5, 7, 13}, C {17, mod 64} | 2,361,153 | **2,361,153** (both engines, two different level splits) |
| E = 80 | A {5}, B {41}, C {11, 17}, g = 8 not dividing e_A | 59,404,591 | **59,404,591** (r5full363) |

### E2.5 Results at E = 768 and E = 3840 (MEASURED counts, COMPUTER-ASSISTED verdicts)

- **E = 768** (all 8 primes + mod 1024), a = 0: **2,343,465,216** survivors. That is expected: the R = 4 ghost is alive at 768, and every R = 4 survivor plus a null third pair is an R = 5 survivor. I did not sweep all a at 768. 3840 is the real test.
- **E = 3840 without the three 640-clock primes** (13 primes + mod 1024), all 640 residues a ≡ 0 mod 6:
  - **638 of 640 a-classes die at level A** (no triple of pairs mod 48 fits at all).
  - Only **a ≡ 0 and a ≡ 1920** survive, with 315,371,577,600 tuples each (`raw/E2_E3840_no640family.txt`, 125 s).
- **E = 3840 with all 16 primes:** the full count did not finish in the time I gave it. The memo of level-C patterns mod 80 is large, and I stopped it to free the thread. But it isn't needed for the verdict, because of the next section.

### E2.6 The triple half-turn: an exact local witness at E = 3840 (COMPUTER-ASSISTED check; PROVED mechanism)

**The mechanism.** Take E with 2-part exactly 2⁸ (so the depth-10 lens is available), and set every c_r = E/2.
- **Lens primes whose 3-clock has 2-part below 2⁸.** That clock divides E/2, so 3^(E/2) ≡ 1 and each pair is ≡ 0.
- **"Top" primes, whose 3-clock has 2-part exactly 2⁸.** That clock divides E but not E/2, so 3^(E/2) is a square root of 1 other than 1, which is −1. Each pair is ≡ −2·3^x_r. The sum is ≡ 0 iff **3^x₁ + 3^x₂ + 3^x₃ ≡ 0 mod p**.
- **Mod 1024.** E/2 has 2-part 2⁷, so 3^(E/2) − 1 has 2-part exactly 2⁹, so 3^(E/2) ≡ 513. Each pair is ≡ 512·(odd) ≡ 512, and three of them make 1536 ≡ **−512**. That is exactly the depth-10 reading of the left side.
- **The left side.** With a ≡ 0 mod E, 2^(a+9) − 512 ≡ 0 at every odd lens. And a ≡ 0 mod E is compatible with 1458 | a.

So the half-turn family survives a clock exactly when 1 + 3ᵘ + 3ᵛ ≡ 0 is solvable modulo all of that clock's top primes at once.

**At E = 3840 the only top prime is 257.**
- The 3-clocks' 2-parts are: 5:4, 7:2, 11:1, 13:1, 17:16, 31:2, 41:8, 61:2, 97:16, 193:16, 241:8, 257:**256**, 641:128, 769:16, 7681:128, 15361:128.
- 3 has clock 256 mod 257, so every nonzero residue is a power of 3. 1 + 3ᵘ + 3ᵛ ≡ 0 has 255 solutions (u, v) mod 256.
- `scripts/halfturn363.py` checks the tuple a = 0, x = (0, 0, 176), c = (1920, 1920, 1920) against all 16 primes and mod 1024: **no lens fails.** The family has **220,320,000** tuples mod 3840 at a = 0 (`raw/E2_halfturn.txt`).
- At a = 1920 the same tuple fails at 7681 and 15361 (their 2-clocks are 3840, so 2^1920 ≡ −1 there). The half-turn needs a ≡ 0.

**Yes, and:** this is the R = 5 cousin of the R = 4 "2⁸ shadow".
- At R = 4, two pairs cancelling left 0 against −512, and depth 10 killed it.
- At R = 5, three pairs can each carry *half* of 1024. Three halves make an odd number of halves, which is exactly −512's signature.
- The depth-10 lens can't object, because 3·512 ≡ 512 mod 1024. Three pairs have just enough room to fake the 2-adic side.

**Deeper 2-adic lenses kill the half-turn shape, but need a bigger clock.** With 2-part 2⁹ in E and depth 11, each half-turn pair has 2-part 2¹⁰ and three of them give 1024 mod 2048 ≠ −512. So the *same* trick fails at depth 11. Other 2-adic arrangements might replace it; that is not tested.

### E2.7 Which clocks kill the half-turn family? (COMPUTER-ASSISTED scan)

`scripts/hscan363.py` lists every top prime p ≤ 2·10⁷ that is a lens at some clock 256·m (m odd, m ≤ 400). There are 36. For each clock it then tests whether 1 + 3ᵘ + 3ᵛ ≡ 0 can be solved modulo all of that clock's top primes together (u mod E, with each prime fixing v mod its own 3-clock, then a consistency check). Output: `raw/E2_halfturn_scan.txt`.

- Most clocks have only 257 as a top prime, and the family survives (for example 3840: 3,825 of 3,840 u-classes have a solution).
- A second top prime cuts the family down hard. 3329 at E = 3328 leaves 6 u-classes; 7937 at E = 7936 leaves 48.
- **The first clock that kills the family is E = 13,056 = 256·3·17**, with top primes 257 and **26113**. 26113 has 2-clock 13,056 and 3-clock 4,352 = 256·17.
- Other killing clocks: 18,688 (112129), 23,296 (3329, 23297), 26,368, 28,928, 36,608, 39,168, … 20 of them below 102,400.

**What this does and doesn't say.** It kills one explicit family, the one that kept 3840 alive. Whether *every* three-pair pattern dies at 13,056 (or at any clock) is **OPEN**.
- E = 13,056 has many more lens primes than I listed, which only helps.
- But its pair space is 1.7·10⁸ per level, far beyond this build's sieve.
- The honest frontier statement: **R = 5's three-pair ghost has a genuine local solution at E = 3840. Its simplest family dies at E = 13,056. The full ghost at larger clocks is OPEN.**

---

## E1. The R = 5 prefix tree

### Base 5 (COMPUTER-ASSISTED, closed)

I copied 324's engine verbatim (`scripts/eng363.py`) and its drivers (`scripts/tree363.py`, with only the output folder and pool size changed). The run used base 5, stages 60 → 120 → 240, and an all-ones fold at depth 12 (j mod 240). Output: `raw/E1_R5_base5.txt`.

| level | nodes | outcome |
|---|---|---|
| 0–12 | 29 evaluations | 14 dead by lenses, 13 all-ones (expanded, the last one folded), 2 alive at levels 1–2 whose children all died by level 3; nothing reaches the fold depth alive |
| all-ones fold | 240 residues of j, first zero at j ≥ 13 | **0 alive** |

So no power of two past the trivial ones has base-5 digits in {0, 1} with exactly 5 runs. There's no ghost at all, just as in base-5 R = 4. The fold is legitimate because every lens prime's 2-clock has 5-part at most 5⁴, below the fold depth 12, so the verdict depends on j only through j mod 240.

### Base 3 (not run; scoped honestly)

The brief asked for a C 4 + 4 signed meet-in-the-middle engine. I did not build it this round.
- I timed 324's Python engine on the first real R = 5 node, `10` (8 free boundaries, 4 + 4 sides, cold stages 48 → 144 → 432). It did not finish in 4 minutes. The 4-multisets at 144 number C(147, 4) ≈ 1.97·10⁷, as the brief said.
- At R = 4 the tree had a few dozen nodes. At R = 5 the same Python tree is several hours at least.
- Given that E2 already shows the 1110010 ghost survives at 3840, the base-3 tree would end at "1110010 alive, ghost OPEN" anyway, unless some *other* branch survived. That is the one new thing the tree could tell us.
- **OPEN, and the obvious next build:** port the side-value builder to C, the same way r4min363 ported 337.

---

## Controls

| control | what it would catch | result |
|---|---|---|
| R = 4 anchor world (a = 0, honest 2-adic side) | a sieve that kills the true 2⁸ | 29,809,920 survivors, (0,7,0,9,0) found ✓ |
| depth 9 / depth 0 switch-offs | that the kill comes from depth 10 | 29,809,920 / 29,809,924 ✓ (the 4 extras are explained in P0.1) |
| 20 planted R = 4 identities, 2423·2¹¹, 2423·2¹³ | a sieve that misses real solutions | 20/20, both found ✓ |
| three-pair engines vs brute force at E = 16, 48, 80 | any counting or lifting error, including the g ∤ e_A case | exact match, 3/3 ✓ |
| half-turn witness checked lens by lens with plain modular powers | an engine artefact posing as a survivor | passes all 17 lenses ✓ |
| half-turn at a = 1920 | the witness being too easy | fails at 7681 and 15361, as predicted ✓ |
| base-5 R = 5 tree | the base-5 control asked for | closes, 0/240 fold residues ✓ |
| cold rerun of the R = 4 kill | a one-off kill | the clash (768 + 1280) and the single-clock 3840 sieve are two independent routes to 0 ✓ |
| truncated-prefilter bug | a fake kill | found, fixed, the pass re-run; the bad output kept for comparison ✓ |
| `blindspot_harness.py --selftest` | harness drift | not re-run this build: no harness code changed |

Not run: the planted 5-run c·2ⁿ controls through a base-3 R = 5 tree (no base-3 tree this round), and the base-4 one-run control.

---

## #406 scoreboard (four axes)

| axis | before | after 363 |
|---|---|---|
| run count R (base 3) | R ≤ 4 closed (337) | **R = 4 closed by a 7-prime two-clock certificate ({13, 97, 193, 769} at 768 + {17, 257, 641} at 1280), or a 6-prime single-clock core at 3840**; R = 5 ghost alive at 3840 via the triple half-turn; its simplest family dies at 13,056; full R = 5 OPEN |
| run count R (base 5) | R ≤ 4 closed (324) | **R = 5 closed** |
| co-weight s | s ≤ 8 (324) | unchanged |
| digit-2 relaxations | as in 335 | unchanged |

## Audit 269 placement

| bucket | items |
|---|---|
| **A** (proved, every exponent) | G1 for three pairs (1458 \| a); parity rule (#odd c ∈ {0, 2}); shadow reductions (null, merge, cancellation); half-turn mechanism at any clock with 2-part 2⁸ |
| **B** (finite certificate, exact) | R = 4 closure via the 768/1280 clash (7 primes) and the 6-prime 3840 core; R = 4 at 3840 (reproduced); base-5 R = 5 closure |
| **C** (measured) | three-pair survivor counts at 768 and 3840 (no 640 family); top-prime scan up to 2·10⁷ |
| **D** (finite window) | half-tube decades to 10¹⁸ (360) |
| **Open** | base-3 R = 5 tree; the full three-pair ghost at E ≥ 13,056 |

## Status ledger

| claim | tag |
|---|---|
| C port reproduces 337 (52,224 / 0 / 29,809,920 / anchor / 20/20 / 2423) | COMPUTER-ASSISTED |
| 4 extra depth-0 survivors at a ≡ −6 mod 3840 | COMPUTER-ASSISTED |
| R = 4 closed by the clash: {13, 97, 193, 769} at 768 force 384 \| a; {17, 257, 641} at 1280 forbid 128 \| a; both sides minimal | COMPUTER-ASSISTED (two sieves) + PROVED (joining) |
| 6-prime single-clock core {5, 13, 97, 257, 7681, 15361} at 3840, minimal | COMPUTER-ASSISTED |
| G1 for three pairs; parity rule; shadow reductions | PROVED |
| three-pair engines exact (3 brute-force matches) | COMPUTER-ASSISTED |
| E = 3840 without the 640 family: only a ≡ 0, 1920 survive | COMPUTER-ASSISTED |
| triple half-turn witness at E = 3840, all 16 primes + mod 1024 | COMPUTER-ASSISTED (exact check), mechanism PROVED |
| half-turn family first dies at E = 13,056 (top prime 26113) | COMPUTER-ASSISTED (scan over top primes ≤ 2·10⁷) |
| full three-pair ghost at any clock | OPEN |
| base-5 R = 5 closed | COMPUTER-ASSISTED |
| base-3 R = 5 tree | OPEN (not run) |
| half tube: every ξ ∈ [1, 10¹⁸) leaves (360, decade 18) | COMPUTER-ASSISTED |

## Files

- Scripts:
  - R = 4: `r4min363.c` (R = 4 C sieve), `p0_363.py` (P0.1 driver), `core363.py` (greedy core and kill tests), `clash363.py` (shrinking the two-clock clash), `trace363.py` (collapse trace);
  - three-pair sieves: `r5ghost363.c` and `r5lift363.c` (two-level), `r5full363.c` (three-level), `r5brute363.py` (brute force);
  - E2 analysis: `halfturn363.py`, `hscan363.py`, `lens363.py`;
  - E1: `eng363.py` (324's engine), `tree363.py`, `node363.py`.
- Raw:
  - P0: `P0_depth.txt`, `P0_anchor.txt`, `P0_planted.txt`, `P0_E3840_prefilt.txt`;
  - P0.2: `P02_trace.txt`, `P02_clash_768.txt`, `P02_clash_1280.txt`, `P02_core6_E3840_verify.txt`, `P02_core_greedy_partial.txt`, `P02_E1280_alive.txt`, `P02_E1280_alive_b.txt`, `P02_E768_alive.txt`, `P02_core_TRUNCATED_PREFILTER_BUG.txt`, `P02_core1280_ABORTED.txt` (a pass started from a wrong premise and stopped);
  - E2: `E2_E3840_no640family.txt`, `E2_E3840_full16_STOPPED_unfinished.txt`, `E2_halfturn.txt`, `E2_halfturn_scan.txt` (+ `.json`);
  - E1: `E1_R5_base5.txt` (+ `.json`).
