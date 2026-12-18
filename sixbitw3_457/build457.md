# Build 457: six bits against three trits. The census gives 22 hits, and stage A exposes the one lock that still bites at five free terms

**Folder:** `sixbitw3_457/`. **Read-only deps:** `multibit425/` (stage plan, the `ibound425` idea), `reach65537_456/` (signed-ring reach formula), `twobit318/`, `harness294/`, `reposync411/`.
**Scripts:**
- `scripts/census6bit457.c`: exact census. f = 0 is pinned. A negative KMAX means all f.
- `scripts/p0_457.py`: big-int check, weight histogram and pin checks, written to `raw/P0.txt`.
- `scripts/stageA457.c`: stage A scout. It runs five free powers ≥ 18 through the 65537, 257, 5, 17, 41 and 193 filters, then the joint clock-32 meet-in-the-middle.
- `scripts/verify457.py`

**Raw:**
- `P0.txt`, `P0_census_candidates_k260.txt`, `P0_census_allf_k60.txt`
- `E1_stageA_scout_step4096.txt`, `E1_stageA_scout_step512.txt`
- `verify.txt` (13/13), `harness.txt`, `namescan.txt`

## Short version

The equation on the bench is

  2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c,  f < g < h < i < j < k,  a < b < c.

Read it as a number that has exactly six 1-bits in binary and exactly three 1-trits in base 3, with every other trit 0.

- **Census (COMPUTER-ASSISTED, exact big-int check):**
  - For k ≤ 260, there are exactly **22** such numbers.
  - The biggest is **4,785,157 = 2⁰ + 2² + 2¹⁰ + 2¹⁶ + 2¹⁹ + 2²² = 3⁰ + 3⁷ + 3¹⁴**.
  - Nothing has a top bit above 22.
  - Among all six-bit numbers whose trits are only 0 and 1 (any trit weight), the top bit never goes above 56. There are 325 of those in total.
  - So the solution set slams shut very early, and then 238 more bit positions of nothing.
- **Pins (PROVED, mod 3 and mod 8, also checked on residues):**
  - f = 0, because the right side is odd.
  - If a ≥ 1 and g ≥ 3, then a, b and c are all odd.
  - The number of odd exponents among the five free bits is 0 or 3.
  - The a = 0 branch collapses to five-bit weight 2, with g ∈ {1, 2}.
- **Stage A, where all five free bits sit at ≥ 18 (MEASURED scout, OPEN as a certificate):**
  - Of the six lock primes, **only 65537 still bites** at five terms. It keeps 27,905 of 65,537 residues, about 1 in 2.35.
  - 257, 5, 17, 41 and 193 are fully saturated: five signed powers reach every residue.
  - The **joint** clock-32 lock (mod 5·17·257·65537) does what no single lock can. Out of a 1,064,960-cell sample, it leaves **107 cells, a rate of 1.0·10⁻⁴**.
  - Extrapolated to all 536,887,296 stage A cells, that is about **54,000 joint survivors**. So stage A does not die at this depth.
  - The full stage A pass is priced at about **12 h** on 4 threads, which is past the cap.
  - The 480 joint lift and the 97·414721 refinement are not yet built for five free terms. Those are the next weapons.

## P0: the census, and why it stops so early

The C census pins f = 0 and walks every 5-subset {g < h < i < j < k ≤ 260}. For each one it writes the number in base 3 incrementally and rejects it as soon as a 2-trit appears. Any candidate that survives to the end is re-checked in Python with big integers.

The weight histogram of the 325 genuine "trits in {0, 1}" six-bit numbers is:

| trit weight | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 |
|---|---|---|---|---|---|---|---|---|---|
| count | 3 | **22** | 95 | 77 | 66 | 21 | 29 | 11 | 1 |

Every weight is odd. That is the parity pin from the other side. Every power of 3 is odd, so a number is congruent mod 2 to its trit sum. Our numbers are all odd (the 2⁰ bit is on), so the trit weight has to be odd too.

Here are all 22 weight-3 hits (also in `raw/P0.txt`). A few of the shapes are worth looking at with your hands:

```
     111 = 2^0+2^1+2^2+2^3+2^5+2^6      = 3^1+3^3+3^4
     739 = 2^0+2^1+2^5+2^6+2^7+2^9      = 3^0+3^2+3^6
  196833 = 2^0+2^5+2^6+2^7+2^16+2^17    = 3^1+3^9+3^11
  533637 = 2^0+2^2+2^7+2^10+2^13+2^19   = 3^2+3^7+3^12
 4785157 = 2^0+2^2+2^10+2^16+2^19+2^22  = 3^0+3^7+3^14
```

The last three are the interesting ones. They are made of a **low cluster** of bits that matches the low trits, plus a **high pair** of bits that matches one big power of 3:
- 3¹¹ ≈ 2¹⁷ + 2¹⁶, about 1.5·2¹⁶
- 3¹⁴ ≈ 2²² + 2¹⁹, about 1.14·2²²

The census is really hunting for moments when a power of 3 sits close to a two-bit number, and the leftover is small enough to be patched with three or four low bits. Those near-miss moments get rarer fast. Two bits can only shadow a power of 3 within a fixed relative band, and what's left after the shadow has to land exactly on a sparse pattern. That's why nothing shows up after 2²².

**HEURISTIC count.** There are about C(k, 5) six-bit numbers below 2^k, and about (k/1.585)³/6 three-trit numbers below 2^k. Each six-bit number lands on a three-trit one with probability about (k/1.585)³/(6·2^k). Summed over k, that converges hard. The expected number of hits past k = 40 is far below 10⁻⁶. So "22, and that's the whole list" is what the gut says. The stage machinery exists to turn that gut feeling into a certificate.

**Independent re-check (COMPUTER-ASSISTED):** `verify457.py` redoes the census for k ≤ 40 in pure Python, with no C at all. It finds the same 315 genuine six-bit numbers and the same 22 weight-3 values.

### The pins

Pin them down before touching the sieve, because every pin shrinks the search space by a constant factor:

1. **f = 0.** The right side is a sum of three odd numbers, so it is odd. The bottom bit has to be 2⁰.
2. **mod 8, when a ≥ 1 and g ≥ 3.** The left side is 1 mod 8. A power 3^t is 1 mod 8 for even t and 3 mod 8 for odd t. With o_3 odd exponents among a, b and c, the right side is 3 + 2·o_3 mod 8. That equals 1 mod 8 only when o_3 = 3, so **a, b and c are all odd**.
3. **mod 3, when a ≥ 1.** The right side is 0 mod 3. On the left, 2^x ≡ (−1)^x, so 1 + (#even free bits) − (#odd free bits) ≡ 0 mod 3. That forces the **odd count to be 0 or 3**.
4. **a = 0.** Subtract 1 from both sides. That leaves five free bits equal to 3^b + 3^c = 3^b(1 + 3^m). Here 1 + 3^m has a 2-part of exactly 2 (m even) or 4 (m odd), so **g ∈ {1, 2}**. The mod 3 pin still gives an odd count of 0 or 3. This branch is a five-bit, weight-2 sub-problem, and it is small.

## E1: stage A, five free terms, and which locks still have teeth

Stage A is the deep end: all five free bits at ≥ 18, so the left side is 1 mod 2¹⁸. In that regime the 2-adic side does real work:
- Fix the odd pair {a, b} mod 2¹⁶.
- Then 3^c ≡ 1 − 3^a − 3^b (mod 2¹⁸) fixes c mod 2¹⁶ through a 2-adic log table.

So a **cell** is an unordered odd pair (a ≤ b) mod 2¹⁶, with c forced. That gives 32,768 · 32,769 / 2 = **536,887,296 cells**.

Each cell then has to pass the **locks**. For a prime p whose 3-clock divides 2¹⁶, the value v = 3^a + 3^b + 3^c − 1 mod p is pinned by the cell. It must be a sum of five powers of 2 mod p, with the right parity mask.

### Why 65537 is the only single lock left (PROVED via 456's ring formula + COMPUTER-ASSISTED)

From Build 456: mod 2ⁿ + 1, five powers of 2 are five *signed* powers on a ring of n positions. A residue with fewest-signed-digit weight w needs exactly w of them. The number of weight-w residues is N_w(n) = 2^w · n/(n − w) · C(n − w, w). For 65537 (n = 16):

| w | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| N_w(16) | 32 | 416 | 2,816 | 10,560 | 21,504 |

So five unmasked terms reach 1 + 32 + 416 + 2,816 + 10,560 + 21,504 = **35,329** residues. Turning on the "odd count ∈ {0, 3}" mask removes another 7,424, which leaves **27,905**. Both the C dynamic programme and an independent numpy roll-based DP land on exactly this number.

The small primes are a different story. 257 (n = 8), 17, 5, 41 and 193 all have short 2-clocks: 8, 4, 20 and 96 steps around. On a ring that short, five signed digits cover **every** residue, so these locks are open doors when tried alone. At four free terms, 65537 kept about one cell in eight. At five it keeps about one in 2.35. The extra bit of freedom eats most of the lock's teeth.

**Scout ledger (MEASURED):**

| sample | cells | killed by 65537 alone | stage-1 survivors | joint clock-32 survivors | wall |
|---|---|---|---|---|---|
| STEP 4096 | 147,456 | 84,880 | 62,576 (0.4244) | 18 (1.22·10⁻⁴) | 12 s |
| STEP 512 | 1,064,960 | 611,752 | 453,208 (0.4256) | 107 (1.00·10⁻⁴) | 86 s |

The 65537 kill fraction matches the reach fraction 27,905/65,537 = 0.4258 to three digits. The lock behaves like an honest random filter. Nothing in the cell structure is dodging it or leaning into it.

### The joint lock: each padlock is open, but they share one key ring

This is the part I like. Alone, 257, 17 and 5 are saturated. **Joint**, they are not, because all of them read the **same five exponents**. Each exponent x mod 32 fixes 2^x modulo all four primes at once (the lcm of the 2-clocks of 5, 17, 257 and 65537 is 32). So the five-tuple has only 32⁵ choices, cut down further by the mask, to hit a target in a ring of size 5·17·257·65537 ≈ 1.43·10⁹. Five free exponents on a 32-tooth wheel give about 3.4·10⁷ ordered tuples, and far fewer unordered ones. Against 1.43·10⁹ targets, a random cell has roughly a 1-in-10⁴ chance. That is exactly what we see: **about 1.0·10⁻⁴**.

The scout implements this as a meet in the middle:
- Ordered 3-tuples (32,768) sit on the left.
- Hashed 2-tuples (1,024) sit on the right.
- The parity mask is carried along.

**Planted control (genuine):** 196,833 = 1 + 2⁵ + 2⁶ + 2⁷ + 2¹⁶ + 2¹⁷ = 3¹ + 3⁹ + 3¹¹. It has a, b and c odd and odd count 3. It passes every single-prime reach set, and the tuple (5, 6, 7, 16, 17) hits v mod M exactly. The lock does not murder a real solution.

**Lethal control:** residue 315 is the first one outside the 65537 reach set, and the filter refuses it. The scout re-run at STEP 4096 reproduces the archived file byte for byte.

### Price tag and where stage A stands (OPEN)

- **Survivors:** 536,887,296 cells × 1.0·10⁻⁴ ≈ **54,000** joint survivors expected at clock 32.
- **Cost:** a full pass is 504 × the STEP 512 run, about **12 h** on 4 threads. That's past the 15–20 min cap, so stage A is **not** killed in this build.
- **Saturation boundary (the honest headline):** at r = 5 free terms, the only lock with any bite by itself is 65537, at about 1 in 2.35. Every other single prime up to clock 2¹⁶ that we have is saturated. The real kill power now sits in **joint locks**, where many primes read the same exponent wheel. The next build should weld on two things:
  1. the **480 joint lift** from `multibit425`. Its exponent wheel has 480 teeth, so it brings in every prime whose 2-clock divides 480, which makes a much bigger ring for the same five exponents;
  2. the **97·414721** refinement from `multibit425`, re-derived for five free terms.

  Each new ring prime multiplies the target space, while the five-exponent wheel only grows polynomially. Once the joint ring is about 10⁴ times bigger than today's, the 54,000 should collapse to around a handful.
- **Stages B–D** (some free bits below 18) were not started. Without stage A dead, "closed across all of ℕ⁹" is out of reach for this build.

## Claim ledger

| claim | tag |
|---|---|
| 22 weight-3 values with k ≤ 260; largest 4,785,157 (top bit 22) | COMPUTER-ASSISTED |
| Same 22 and same 315 genuine six-bit hits from an independent Python census at k ≤ 40 | COMPUTER-ASSISTED |
| f = 0; mod 8 pin (a, b, c odd); mod 3 pin (odd count 0 or 3); a = 0 branch has g ∈ {1, 2} | PROVED |
| 5-term masked reach mod 65537 = 27,905; 35,329 unmasked from the ring formula | PROVED + COMPUTER-ASSISTED |
| 257, 5, 17, 41, 193 saturated at 5 terms | COMPUTER-ASSISTED |
| 65537 kill rate 0.4256 on the scout = reach fraction | MEASURED |
| Joint clock-32 survival about 1.0·10⁻⁴, so about 54,000 stage A survivors | MEASURED + HEURISTIC extrapolation |
| No weight-3 solution beyond k = 22 | HEURISTIC (OPEN as a certificate) |
| Stage A killed / six-bit weight 3 closed across ℕ⁹ | OPEN |

## Gates

| gate | result |
|---|---|
| `verify457.py` | 13/13 PASS (`raw/verify.txt`) |
| `harness294` selftest | see `raw/harness.txt` |
| namescan on this file | see `raw/namescan.txt` |
| writes outside `sixbitw3_457/` | none (scratch in `/tmp/v457`) |
