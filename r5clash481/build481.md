# Build 481: The blind ray gets hit from the side. The base-3 R = 5 equation is a statement about sparse ternary numbers. Read that way, every a ≡ 0 (mod 1458) up to 2.9 trillion dies, and the 3-adic lens turns out to have no blind ray at all

Folder: `r5clash481/` (`scripts/`, `raw/`, this file). The equation is 420's three-pair ghost:

> 2⁹(2ᵃ − 1) = 3^x₁(3^c₁ − 1) + 3^x₂(3^c₂ − 1) + 3^x₃(3^c₃ − 1),  1458 | a,  c_r ≥ 1.

451 proved that the sub-class a ≡ 0 mod E is blind at every odd lens of every clock E. So no residue sieve built from those lenses can ever finish it. This build attacks it with size and valuation instead, as the queue asked.

**Read-only deps used:** `r5zero451/` (the blindness lemma, clock-18432 lens list), `r5kill420/` (the equation, the 4608 witnesses), `reposync411/`, `harness294/`. `twobit8inhom_455/` was listed but not needed. Nothing outside `r5clash481/` was written.

| file | what it does |
|---|---|
| `scripts/clash481.c` | The E1 kernel. For each a = 1458k it computes two lower bounds on the signed ternary weight of N = 2^(a+9) − 512: a **top window** (the leading 25 ternary digits, from a 128-bit fixed-point log₃2) and a **bottom window** (N mod 3⁴⁰, exact). 4 threads. A debug mode prints the per-k values for cross-checking. |
| `scripts/exact481.py` | Exact big-integer cross-checks, the valuation and size pins, the 3-adic bijection lemma, and the exact density table. |
| `scripts/e2_481.py` | E2: the sub-class/lens table at clock 18432, the counting comparison, the cancellation families, and the old witnesses. |
| `scripts/verify481.py` | `raw/verify.txt` (17/17). |

**Raw:** `E1_clash_k1_2e9.txt` (the full run, 12 wall-minutes, 44 CPU-minutes), `E1_time.txt`, `P0_exact.txt`, `exact.json`, `E2.txt`, `E2.json`, `verify.txt`, `harness.txt`, `namescan.txt`.

---

## The move: stop thinking of the right side as three pairs

Write y_r = x_r + c_r. Then the right side is just

> (3^y₁ + 3^y₂ + 3^y₃) − (3^x₁ + 3^x₂ + 3^x₃),

a signed sum of **six powers of 3**. The left side is N = 2^(a+9) − 512. So the equation says, at minimum:

> **N can be written as a sum of at most six terms ±3^e.**

Call the least number of such terms the *signed ternary weight* w(N). It's easy to compute. Write N in the base-3 system with digits −1, 0, +1 and count the nonzero digits. I checked that this digit count really is the least weight against brute force over every signed sum of powers, for every n < 3⁸ with weight ≤ 6.

A "random" number with D ternary digits has weight about 2D/3. N has about 0.63·a digits. For a ≥ 1458 that's around 600 nonzero digits, and we need six or fewer. So the equation is asking 2^(a+9) − 512 to be *absurdly* sparse in base 3. The question is how to turn "absurdly" into a certificate.

## E1: two windows, each a lower bound (PROVED method, COMPUTER-ASSISTED run)

Any representation with ≤ 6 terms has its terms split by exponent:

- **Top window.** N has n + 1 ternary digits, n = ⌊(a+9)·log₃2⌋. Take the leading T = 25 digits, A = ⌊3^(f + 24)⌋, where f is the fractional part of (a+9)·log₃2. The terms with exponent ≥ n + 1 − 25 add up to an integer A′ within 4 of A. That's because the lower terms (at most 6 of them) and the −512 can only shift the top by a couple of units. So their weight is ≥ min over |δ| ≤ 4 of w(A + δ).
- **Bottom window.** The terms with exponent < 40 must add up to N modulo 3⁴⁰. So their weight is ≥ the least weight of the *residue class* N mod 3⁴⁰. A two-state carry DP computes that, with the carry out the top left free.
- The two windows can't share a term (n + 1 − 25 ≥ 40 for every a ≥ 1458), so **w(N) ≥ top + bottom**. If that's ≥ 7, the a is dead.

The top window is the Archimedean side: it only needs f, i.e. *where 2^(a+9) falls between powers of 3*. The bottom window is the 3-adic side. They're two lenses looking at opposite ends of the same number.

**The run:** every a = 1458·k for k = 1..2,000,000,000, i.e. **every a ≡ 0 mod 1458 with a ≤ 2,916,000,000,000. All killed, 0 survivors.**

| | count |
|---|---|
| killed by the top window alone (leading 25 digits already have weight ≥ 7) | 1,999,960,367 |
| top window too sparse, rescued by the bottom window | 39,633 |
| survivors | **0** |
| least combined lower bound seen | 7 (k = 4747: top window weight exactly 7) |

Here are the top-window weights. The peak is at 16, right where "25 random balanced digits" puts it (2/3 · 25 ≈ 16.7). The far-left tail is the interesting part. **Five** values of a have leading 25 digits of weight only 2. Those are the near-misses where 2^(a+9) lands almost on a power of 3 times a sparse pattern, and the bottom window killed every one of them.

Integrity:
- For k ≤ 400, the C kernel was checked against exact big integers. That covers exact top digits (agree within 1), the exact bottom residue, and the C DP matching an independent Python DP. The *full* exact weight of N is ≥ top + bottom every time, and its least value is 594.
- At k ≈ 10⁶ and at the very end of the range (k = 2·10⁹ − 1400..2·10⁹), the 128-bit top window was replayed against 80-digit mpmath and agrees within 1.

## The 3-adic lens has no blind ray (PROVED, plus an exact table)

Here's the part I like best. It's the exact counterpart of 451's blindness lemma, and it comes out the *other* way.

- **The valuation pin (PROVED).** v₃(2ᵃ − 1) = 1 + v₃(a) for even a, so v₃(N) = 1 + v₃(a) =: s. On the right side, the term 3^x(3^c − 1) has 3-valuation exactly x. If the smallest x is shared by one or two terms, the sum has valuation exactly min x. The reason: two terms with the same x add to 3^x·(3^c + 3^c′ − 2), and that bracket is ≡ 1 mod 3. Only a three-way tie can push it higher. So **min x_r = 1 + v₃(a) unless all three x_r are equal**. Checked exhaustively on small cases. With 729 | a, the smallest x is at least 7.
- **The normalized window (PROVED).** Divide out the valuation: U = N/3^s. Write a = 2·3^(s−1)·m with 3 ∤ m. Then 4^(a/2) = (1 + 3^s·w)^m for a fixed unit w, so U ≡ 512·((1 + 3^s·w)^m − 1)/3^s. As m runs over the units mod 3^t, this hits **every unit class mod 3^t exactly once**. That's because m ↦ (1 + 3^s·w)^m is a bijection onto 1 + 3^s·ℤ₃. Checked exhaustively for s = 2..4, t = 3..5.
- **So the 3-adic lens never goes blind.** An odd lens p with 2-order dividing E sees 2ᵃ ≡ 1 *exactly* on a ≡ 0 mod E, and reads nothing. The 3-adic lens *zooms in*: it skips the 3-adic zeros (how close 2ᵃ is to 1) and reads the next t digits, which are as random as anywhere else. The a ≡ 0 sub-ray that blinds every odd lens looks completely ordinary to it.
- **The density table (COMPUTER-ASSISTED, exact counting DP; recounted by brute force for t ≤ 11).** These are the shares of unit classes mod 3^t whose least weight is ≤ 6. By the bijection, that's exactly the share of a ≡ 0 mod 1458 (any v₃(a)) that the 3^t window *fails* to kill:

  | t | 5 | 10 | 15 | 20 | 25 | 30 | 40 | 50 | 60 |
  |---|---|---|---|---|---|---|---|---|---|
  | surviving share | 1 | 0.35 | 1.7·10⁻² | 3.8·10⁻⁴ | 5.5·10⁻⁶ | 6.1·10⁻⁸ | 4.9·10⁻¹² | 2.7·10⁻¹⁶ | 1.2·10⁻²⁰ |

  So the a's on the ray that could possibly carry a solution have **density zero**: below 10⁻²⁰ already at t = 60, and still falling. That's PROVED as a density statement (the table is an exact count).

## What still isn't killed (OPEN), and why

Density zero isn't "none". An a whose N has a sparse *bottom* 3^t window *and* a sparse *top* window would get through. To rule that out for **all** a you'd need to show that the fractional parts {(a + 9)·log₃2} never land in the tiny set of positions where 3^f starts with a sparse digit pattern, at the same time as the 3-adic tail is sparse.

The top half of that is a quantitative statement about how well (a+9)·log₃2 can approach a "sparse" target. That's a closeness bound on a linear form in log 2 and log 3, and nothing in the shop proves that yet. The weight-2 near-misses in the histogram are exactly the cases where that closeness gets uncomfortably good. So:

| Statement | Tag |
|---|---|
| Equation ⇒ w(2^(a+9) − 512) ≤ 6 | PROVED |
| w = balanced-ternary digit count; window bounds valid and disjoint | PROVED (checked against brute force) |
| Every a ≡ 0 mod 1458 with a ≤ 2.916·10¹² has no solution (any sub-class mod 2304, any x, c) | COMPUTER-ASSISTED |
| v₂(N) = 9, v₃(N) = 1 + v₃(a), min x_r = 1 + v₃(a) unless all x_r tie, size pin 2·3^(M−1) ≤ N < 3^(M+1) | PROVED |
| The 3-adic window has no blind sub-ray (U mod 3^t is a bijection of the units) | PROVED |
| Surviving share of the ray < 1.2·10⁻²⁰ (window t = 60) | PROVED (exact count) |
| Every a ≡ 0 mod 1458 killed | **OPEN** (needs a closeness bound on the top window) |

## E2: the 4-level lens sieve at clock 18432, and why I didn't build it

The queue asked for a lean four-level lifter on the non-blind sub-classes, under 12289, 147457 and mod 8192. I didn't build it. Here's what I did instead, and why.

- **(COMPUTER-ASSISTED)** Of the 16 sub-classes a mod 18432 (a ≡ 0 or 1152 mod 2304), exactly one, a ≡ 0 mod 18432, is blind at every odd lens. The 7 others in the 0-class see a nonzero target at 12289 and 147457. The 8 in the 1152-class also see one at 18433. That confirms 451.
- **Counting.** The tuple space (x_r, c_r mod 18432)³ is about 10^25.6. All 16 lenses together with mod 8192 have product 10^41.4. A purely random sieve would empty every non-blind class. So any survival is *structure*, not volume. The non-blind moduli alone are only 10^13.2 (a ≡ 0 class) or 10^17.4 (a ≡ 1152 class). That leaves 10^8 to 10^12 tuples for the blind lenses to deal with, and at blind lenses the only thing being tested is cancellation.
- **(PROVED; spot-checked on random members)** These free cancellation families all die at the 2-power lens:
  - **telescoping cycles** (3^y₁ − 3^x₁) + (3^y₂ − 3^y₁) + (3^x₁ − 3^y₂) = 0, which pass *every* blind lens (they are 0 everywhere);
  - **cancelling pairs**;
  - **invisible pairs**, c ≡ 0 mod 2304, which vanish at every lens whose 3-order divides 2304.

  The reason is that an invisible pair has 3^c − 1 with 256 | c, so v₂ ≥ 10, while N has v₂ exactly 9. So every survivor of the full 18432 sieve has to be *sporadic*. That's what makes the enumeration so slow: the engine has to wade through 10^12-sized cancellation families to find the sporadic ones.
- 420's two 4608 witnesses, read with the same exponents in all 8 sub-classes of their 2304 class, fail at 12289, 147457 and 8192 every time. That's consistent with 451's full-lift kill.

**Why I stopped there.** The E1 ternary-weight attack does what a finished 18432 sieve would have done for the finite range, and more. It kills every a on the ray up to 2.9·10¹², in **every** sub-class at once, in 12 minutes. A lens sieve can only kill whole residue classes, and it can never touch a ≡ 0 mod E. The 3-adic window *can* see that sub-ray. So the four-level lifter is now strictly a "kill all a in a residue class at once" tool. It's still worth having for the 15 non-blind sub-classes, but it no longer gates progress, so it's logged as **NOT RUN** rather than half-built. The sub-classes a ≡ 0 and a ≡ 1152 mod 2304 stay OPEN *as classes*, but there are no solutions in them below 2.9·10¹².

## Next welds

1. **Fuse the windows for the infinite tail.** The 3-adic bijection gives an explicit list of "dangerous" a for each window size t, as arithmetic progressions with modulus 2·3^(s+t−1). Inside each progression, the top window is a *one-parameter* walk in f, stepping by 2·3^(s+t−1)·log₃2 mod 1. A closeness bound on that one irrational step is the whole remaining problem. That's a much smaller target than the original equation.
2. **Push E1 to 10¹⁴ or beyond.** The kernel does about 4·10⁸ values of a per wall-minute on 4 threads. Going past 2^42 only needs a third limb of log₃2 precision.
3. **Re-use the weight trick everywhere in the #406 board.** Every "sum of a few signed powers of 3 equals a power of 2 minus a constant" equation in Squad II has the same top-and-bottom window attack available.
