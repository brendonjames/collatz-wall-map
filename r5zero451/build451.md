# Build 451: the two surviving zero-sector classes of base-3 R = 5 are still standing, but they're weaker. Build 420's two witnesses both die on the new clock 18432, and 15 of the 16 sub-classes they split into are no longer "blind" at the top lenses. The very last sub-class, a ≡ 0 mod 18432, is blind at *every* clock, by a one-line argument. So no lens sieve alone can ever finish it

Folder: `r5zero451/` (`scripts/`, `raw/`, this file). The equation is 420's three-pair ghost on the 1110010 prefix:

  2⁹(2ᵃ − 1) = 3^x₁(3^c₁ − 1) + 3^x₂(3^c₂ − 1) + 3^x₃(3^c₃ − 1),  1458 | a.

A clock E sieves it with every prime p ("lens") whose 3-order and 2-order both divide E, plus a 2-power lens.

**Read-only deps used:** `r5kill420/` (its sieve engine, compiled to /tmp and run unchanged, and its witnesses), `runfivetree395/` (not touched: see P0), `reposync411/`, `harness294/`. Nothing outside `r5zero451/` was written.

| file | what it does |
|---|---|
| `scripts/hunt451.c` | Lens-prime hunt: for each clock E, every prime p < 2·10⁹ whose 3-order divides E with 2-part ≥ 256, and whose 2-order divides E. It scans p ≡ 1 mod d over the divisors d of E. 9 s for 10 clocks. |
| `scripts/lift451.py` | Lifts 420's two witnesses to clock 18432 and tests every lift on all 18432 lenses. |
| `scripts/verify451.py` | `raw/verify.txt` (11/11). |

**Raw:** `E1_hunt.txt`, `E2_lift18432.txt/.json`, `E2_18432_a0.txt` (the capped exhaustive run), `verify.txt`, `harness.txt`, `namescan.txt`.

---

## The short version

1. **The prime hunt (COMPUTER-ASSISTED, orders rechecked independently).** You want lenses whose 3-clock has a big 2-part. Here's what each clock actually offers above 2-part 256:

   | clock E | multiple of 2304? | lens primes with 2-part of the 3-order ≥ 256 |
   |---|---|---|
   | 4608, 13824, 27648, 32256, 41472 | yes | only 257 and 18433 (already used by 420) |
   | **9216** | yes | **nothing new** |
   | **18432** | yes | **12289** (3-order 512, 2-order 6144) and **147457** (3-order 18432, 2-order 18432) |
   | 19968 | no | 3329, 39937 |
   | 26112 | no | 26113 |
   | 37376 | no | 112129 |

   The queue's first idea, E = 9216 with "mod 4096 plus any 1024-clock primes", turns out to be empty. There are no such primes below 2·10⁹. The right move is **E = 18432 = 4·4608**, which brings two genuinely new lenses and keeps the a-classes mod 2304 intact. The clocks 19968, 26112 and 37376 have good primes, but they aren't multiples of 2304. Using them means gluing to 4608 at a joint clock of 59904 or more, which is beyond this engine (420 said the same).

2. **Both of 420's witnesses die at 18432 (COMPUTER-ASSISTED, exact powers).** I took every lift of each witness: 8 values of a mod 18432 in its class × 4⁶ lifts of (x, c). That's 32,768 tuples per class, tested on all 16 odd lenses plus mod 8192. **0 survive.** As a control, the same witnesses still pass every 4608 lens plus mod 2048, so the kill comes from the new lenses, not from a harness error.

3. **What changes in the sector (PROVED).** At clock 4608 all lenses have 2-order dividing 1152, so the left side is 0 at every lens whenever 1152 | a. That's 420's "blind" zero sector. At 18432, the new lenses have 2-orders 6144 and 18432. Of the 8 sub-classes of a ≡ 0 mod 2304, **7 are no longer blind**, and **none** of the 8 sub-classes of a ≡ 1152 are. So the sieve now gets a real target in 15 of 16 sub-classes.

4. **The last sub-class can't be closed by lenses at all (PROVED).** Take any clock E and any lens p of it. By definition ord_p(2) | E, so a ≡ 0 mod E forces 2ᵃ ≡ 1, and the left side is 0 mod p. **The sub-class a ≡ 0 mod E is blind at every odd lens of every clock.** Only the 2-power lens (which reads −512) sees anything. So for the class a ≡ 0 mod 2304, a residue sieve can shrink the problem to "three pairs that cancel at every odd lens and leave −512 mod 2^D". It can never empty it, unless that pure cancellation problem happens to have no solution at some clock. This is the structural reason the zero sector keeps surviving, and it points straight at a size argument (424's continued-fraction clash) for a ≡ 0.

5. **The exhaustive 18432 run hit its cap (recorded, no verdict).** The full zero-sector sieve at E = 18432 (a = 0, levels 144 / 576 / 18432) needs a 2.7 GB pair table plus the degenerate level-A cancellation families. It ran 8 wall-minutes (31 CPU-minutes) without finishing a single a-value, so I stopped it. **a ≡ 0 and a ≡ 1152 remain OPEN.**

## P0: the cold R = 5 tree

Not attempted. The two-sector hunt above used the build's compute budget, and 395's hot certificate stands as before. A second, independent cold certificate is still OPEN, same as after 420.

## Status ledger

| Statement | Tag |
|---|---|
| Lens lists above 2-part 256 at the 10 clocks (p < 2·10⁹) | COMPUTER-ASSISTED (orders rechecked) |
| 9216 adds no new lens with a large 2-part | COMPUTER-ASSISTED |
| 420's witnesses: 0 of 65,536 lifts survive clock 18432 | COMPUTER-ASSISTED (exact) |
| 15 of the 16 sub-classes mod 18432 are no longer blind | PROVED |
| a ≡ 0 mod E is blind at every odd lens of every clock E | PROVED |
| a ≡ 0 and a ≡ 1152 (mod 2304) killed | **OPEN** (exhaustive 18432 run capped) |
| Cold R = 5 certificate | OPEN (not attempted) |

## What I'd weld next

1. **Size clash for a ≡ 0.** Since lenses can't see it, attack a ≡ 0 mod 18432 with the archimedean side. a ≥ 18432 forces 2^(a+9) to be matched by three pair terms, and that's a strong closeness condition on the exponents.
2. **A four-level engine.** Level D at 18432 would let the 15 non-blind sub-classes be settled exactly. 420's three-level design forces a 2.7 GB table and a slow level C.
