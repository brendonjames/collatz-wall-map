# Build 525: the size clash on the a ≡ 0 (mod 1458) ray now reaches a ≤ 1.87·10¹³, 6.4 times past 481. The four-level lifter works and keeps its plants alive, but the blind class a ≡ 1152 is too fat to enumerate

Folder: `r5fourlevel525/` (`scripts/`, `raw/`, this file).

**Read-only deps used:**
- `r5clash481/`: the E1 kernel being upgraded, and its window argument.
- `r5kill420/`: the three-level engine. The lifter is grafted onto it, and its a ≡ 1152 witness is the regression target.
- `r5zero451/`: the 18432 lens list (12289, 147457, mod 8192) and the "every lift of 420's witness dies" result.
- `reposync411/` and `harness294/`.

Nothing outside this folder was written. Scratch binaries live in `/tmp`.

| file | what it does |
|---|---|
| `scripts/clash525.c` | The E1 kernel. It keeps 481's certificate: a top window plus a bottom window must hold at least 7 nonzero signed ternary digits. The plumbing is new: a 192-bit fixed-point log₃2, T = 30 top digits, a 3⁴⁴ bottom window in 128-bit arithmetic, and an incremental top window. The work is handed out in blocks, and every finished block is printed, so a capped run still leaves an exact partial certificate. |
| `scripts/selftest525.py` | Cross-checks the kernel against exact big integers (k ≤ 400) and against 400-bit logs (k ≈ 10⁶ and k ≈ 2·10¹⁰). |
| `scripts/lift525.c` | The E2 four-level lifter. It uses 420's levels A/B/C at clock 4608. Its new level D lifts every C-survivor to clock 18432 on the fly and tests 12289, 147457 and mod 8192 with a 16 × 16 meet-in-the-middle. A PLANT mode serves as the lethal control, and a PRICE mode counts the work before you spend it. |
| `scripts/verify525.py` | Writes `raw/verify.txt`. |

**Raw files:**
- `P0_selftest.txt`
- `E1_clash_k1_2e10.txt` (the block log) and `E1_time.txt`
- `E2_plants.txt` and `E2_price_a1152.txt`
- `E2_lift_a1152.txt`: the header of the killed full run. It holds no verdict.
- `verify.txt`, `harness.txt` and `namescan.txt`

---

## The picture, before the numbers

The equation on this ray is 2⁹(2ᵃ − 1) = Σ 3^{x_r}(3^{c_r} − 1) with three pairs on the right. Each pair is the difference of two powers of 3, so the right side is a signed sum of at most six powers of 3. Turn that around: N = 2^{a+9} − 512 has to be absurdly sparse in signed base 3, with six or fewer nonzero digits out of about 0.63·a.

The kernel puts N under two magnifying glasses at opposite ends:

- **The top window.** The leading 30 ternary digits of N are set by the fractional part of (a+9)·log₃2. Six signed terms can only nudge those digits by a couple of units, so we take the cheapest signed spelling of anything within ±5 of them. That gives a lower bound on how many terms must live up there.
- **The bottom window.** N mod 3⁴⁴ is exact, and a tiny carry DP prices the cheapest signed spelling of that residue class. Any terms with exponent below 44 must pay at least that much.

The two windows don't overlap, so their costs add. If the sum is 7 or more, that a is dead.

## P0: the kernel upgrade (COMPUTER-ASSISTED)

**What changed against 481, and why each change is safe:**

1. **192-bit log₃2.** The fractional part of (a+9)·log₃2 is now carried in three 64-bit limbs. At a ≈ 3·10¹³ the accumulated error is below 2⁻¹⁴⁷ of a unit, so the wrap, the moment N gains an extra ternary digit, is detected *exactly* by the carry out of a 192-bit add.
2. **T = 30 and a ±5 slop.** Six terms below the window can shift the top integer by at most 2, and the floor adds one more, which is what 481's ±4 already covered. The extra unit absorbs any float error in the window value. The measured float error is far smaller: under 0.01 of a unit at every re-anchor.
3. **3⁴⁴ bottom window.** 3⁴⁴ ≈ 2^69.7 no longer fits in 64 bits. Products are split at 2³⁵ so that every intermediate fits in 128 bits.
4. **Speed.** These changes swap work out; the certificate itself is unchanged.
   - The top window X = 3^{f+29} is advanced by one multiplication per step (and divided by 3 on a wrap). It is re-anchored from the exact fixed point with one `powl` every 2,048 steps, and the drift at each anchor is logged.
   - The cheapest signed spelling of floor(X) + d, for the 11 values of d, uses 8-digit lookup tables: a table for the low chunk, and the same tables chunk-by-chunk for the high part.
   - Net effect: about **8·10⁶ values of a per thread-second**, against 481's 7·10⁵. That's roughly 11 times faster per thread.

**Cross-check (`raw/P0_selftest.txt`): 802 values of k, 0 mismatches.**
- For k ≤ 400, the test builds N = 2^{a+9} − 512 exactly (up to 583,000 bits). It reads off the true top 30 digits and N mod 3⁴⁴, and recomputes the cheapest spelling with an independent DP. The kernel's top digits agree within 1, its top bound never exceeds the exact one, and its bottom residue and cost match exactly.
- On those k the **full** signed weight of N is at least top + bottom every time, with a margin of 548 or more. Real N are nowhere near sparse.
- At k ≈ 10⁶ and k ≈ 2·10¹⁰, a 400-bit log replaces the big integer. Same checks, same result.

## E1: the push (COMPUTER-ASSISTED, capped, exact partial certificate)

The target was k ≤ 2·10¹⁰ (a ≤ 2.9·10¹³). The run shared the box with three other jobs, so at the 18-minute cap I stopped it and kept every finished block:

| | |
|---|---|
| finished blocks | 64 × 2·10⁸, **contiguous k = 1 … 12,800,000,000** |
| a covered | **every a = 1458k ≤ 18,662,400,000,000 ≈ 1.87·10¹³** |
| survivors | **0** |
| least lower bound in any block | 7 |
| top-window kills / bottom-window rescues | 12,799,996,394 / 3,606 |
| largest top-window drift at a re-anchor | 0.0091 units |
| wall time | about 17 minutes (on a shared machine) |

**Claim (COMPUTER-ASSISTED):** for every a ≡ 0 (mod 1458) with a ≤ 1.866·10¹³, 2^{a+9} − 512 has signed ternary weight ≥ 7. So the R = 5 three-pair equation has **no solution on this ray up to that size, in any sub-class**. 481 stopped at 2.9·10¹². The remaining stretch, k = 1.28·10¹⁰ … 2·10¹⁰, is about 6 more minutes on an idle box. It's logged as not run.

**What the top window is doing.** At T = 30 the cheapest signed spelling of 30 "random" ternary digits needs about 20 terms. Values as low as 6 are rare enough that only about 1 in 3.5 million a needs the bottom window. The bottom window then always finds enough extra cost, at least 1, to reach 7.

**Lethal control.** Spread-out numbers that really do have signed ternary weight 6 (200 random plants, exponents up to 900) are **never** killed by the same top + bottom rule. So the windows can't kill a genuinely sparse number. That's in the verifier.

## E2: the four-level lifter on a ≡ 1152 (mod 2304)

**Built and controlled (COMPUTER-ASSISTED):**

- **The engine.** Levels A (clock 144, 11 small primes), B (576, adds 1153) and C (4608: 257, 18433, mod 2048) are 420's working engine, unchanged.
  - The queue named `r5ghost420.c` as the base. That file is 420's abandoned checkpoint and does not compile: its witness block has a brace mismatch, as its own checkpoint note says. So the graft went onto the sibling engine that 420 actually ran.
- **Level D is new.** Each ordered C-survivor (x_r, c_r mod 4608) is lifted to clock 18432 on the fly: four lifts per exponent, 4,096 per tuple. It is tested at 12289, 147457 and mod 8192 by a 16 × 16 meet-in-the-middle against the third slot.
  - **No 18432 × 18432 pair table is ever built.** That removes 451's 2.7 GB wall. D only needs three power tables of 18,432 entries each.
- **All eight sub-classes at once.** Every lens at levels A..C has a 2-clock dividing 2304. So the 8 sub-classes a = 1152 + 2304i (mod 18432) share levels A..C exactly and differ only in their level-D targets, and one pass serves all eight.
- **Lethal control:** planted random tuples mod 18432, seeds 1, 2 and 3, with every target replaced by the plant's own value. **3/3 come out ALIVE** at level D and pass a plain-power recheck.
- **Regression:** 420's a ≡ 1152 witness passes all 15 lenses at 4608. **0 of its 8 × 4,096 lifts survive level D**, which is 451's finding reproduced by an independent check.

**The run itself: priced, not finished (CAP, no verdict).** The full run went 17 minutes without a verdict. The PRICE mode says why (`raw/E2_price_a1152.txt`, 17 s):

| | at the blind target a ≡ 1152 |
|---|---|
| sorted A-triples | 5,321,520 |
| B-surviving lift triples (counted with orderings) | 1,237,075,776 |
| C work per B-triple | a 64 × 64 scan against 64 |

That's about 2·10⁸ distinct B-triples, each with a C scan of about 2.6·10⁵ steps: **about 5·10¹³ operations** before level D even starts.

The reason is the same blindness 420 named. At a ≡ 1152 every level-A and level-B lens sees a target of 0, so the sieve can only ask the three pairs to *cancel*. Cancellation shapes are everywhere:
- the pair (x, c) cancels (x + c, −c) exactly;
- pairs with c ≡ 0 vanish at every lens whose 3-clock divides c.

The bottom two levels let all of that through, and the top lenses have to sort it out one tuple at a time.

So **the question "does a ≡ 1152 (mod 2304) close at clock 18432?" stays OPEN.** What this build adds is a tested level D and an honest bill.

**What the bill says to do next.** Turn the engine upside down. Start the meet-in-the-middle at the *sharp* lenses: 147457 has 3-clock 18432 and 2-clock 18432, so it sees every exponent bit. Only pull the blind small primes in as filters at the end. The pair table at 147457 alone is 18432² values mod a 17-bit prime, so it can be stored as 3-byte residues in about 1 GB, or streamed by x.

## Status ledger

| claim | tag |
|---|---|
| clash525 windows agree with exact big integers (k ≤ 400) and 400-bit logs (k ≈ 10⁶, 2·10¹⁰), 802/802 | COMPUTER-ASSISTED |
| Window argument with T = 30, ±5 slop, 3⁴⁴ bottom: weight(N) ≥ top + bottom | PROVED (the same argument as 481, with one unit more slop) |
| **No solution of the R = 5 three-pair equation with a ≡ 0 (mod 1458), a ≤ 1.866·10¹³** | COMPUTER-ASSISTED |
| a ≡ 0 (mod 1458), 1.866·10¹³ < a ≤ 2.9·10¹³ | not run (cap) |
| Four-level lifter: 3/3 plants ALIVE; 420's witness lifts all dead at D | COMPUTER-ASSISTED |
| a ≡ 1152 (mod 2304) closes at clock 18432 | OPEN (priced: about 5·10¹³ C-level operations) |
| The blind class is flooded by cancellation shapes at levels A and B | MEASURED (5.3 M A-triples, 1.24·10⁹ ordered B-triples) |
