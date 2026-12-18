# Build 420 — the E = 4608 ghost sieve on base-3 runs ≥ 6

**Verdict:** base-3 `runs_1(2^n) >= 6` is **NOT closed** (OPEN).

The E = 4608 sieve kills 126 of the 128 legal a-classes, and every one of those dies at the cheapest level. The last two classes, a ≡ 0 and a ≡ 1152 (mod 2304), survive. Each comes with an explicit local witness, rechecked with plain modular powers on all 14 odd lenses and mod 2048.

Moving up to the 13824 clock (3 more lenses: 109, 433, 3457) doesn't kill them either. The ghost has retreated into one sector, the one where the left side reads zero at every small lens.

## The equation

On the 1110010 prefix, R = 5 leaves the three-pair ghost

  2⁹(2ᵃ − 1) = 3^x₁(3^c₁ − 1) + 3^x₂(3^c₂ − 1) + 3^x₃(3^c₃ − 1)

with 1458 | a. That gives a ≡ 0 mod 18 within the 2-clock period 2304, so there are 128 a-classes. Mod 2048 the left side reads −512, as in 363.

## P0 — lenses (COMPUTER-ASSISTED, from the checkpoint plus the verifier)

- **E = 4608:** the 14 odd lenses are 5, 7, 13, 17, 19, 37, 73, 97, 193, 257, 577, 769, 1153 and 18433, plus mod 2048. The cofactor of gcd(3^E − 1, 2^E − 1) strips to 1, so the list is complete.
- **Backup clocks:** 13824 adds 109, 433 and 3457. 19968 has 16 lenses, with top 39937. Table in `raw/P0_lens.txt`.
- **Level structure:**

| Level | Lenses | 3-clock divides |
|---|---|---|
| A | 11 primes: 5, 7, 13, 17, 19, 37, 73, 97, 193, 577, 769 | 144 |
| B | 1153 | 576 |
| C | 257, 18433, mod 2048 | 4608 |

## E1 — the engine and the 4608 run

I didn't revive the checkpoint's half-built engine. `scripts/r5kill420.c` is a fresh three-level design:
- **Level A:** unordered triples of pairs mod eA, found by pair plus hash lookup.
- **Level B:** a direct triple loop over the (eB/eA)² lifts per slot.
- **Level C:** pair × pair plus a sorted lookup over the (E/eB)² lifts.
- **Count:** sorted A-triples × orderings × lift-triples. This is the exact count of ordered tuples mod E.
- **Witnesses:** every witness is rechecked with plain `pow`, with no tables.

**Cross-check against brute force (COMPUTER-ASSISTED):** 13/13 a-classes match exactly on three configurations. The tests cover E = 48 with two different level splits (including the 2-adic lens) and E = 80 with a real B level. Totals: 2,411,256, 2,461,359 and 61,568,560 (`raw/CTRL_brute.txt`).

**Run results at E = 4608, all 128 classes:**

| a-class | Outcome | Time |
|---|---|---|
| 126 classes with a ≢ 0 mod 1152 | **DEAD at level A**: 0 triples mod 144 fit the 11 small primes, so 1153, 257, 18433 and 2048 are never consulted | 51 s total (`raw/E1_4608_generic126.txt`) |
| a ≡ 0 | **ALIVE**: x = (0, 3464, 2040), c = (1464, 3456, 3144) | |
| a ≡ 1152 | **ALIVE**: x = (4176, 3744, 869), c = (1152, 4032, 4032) | |

The ALIVE witnesses are in `raw/E1_4608_zero_sector_exist.txt`.

**Why those two classes (PROVED):** every level-A prime has a 2-clock dividing 1152. So when a ≡ 0 mod 1152, the left side is ≡ 0 mod all 11 primes. Level A then only asks the three pairs to *cancel*, and cancellation shadows are abundant. This is the same shape 363 met at 3840, where 638 of 640 classes died at level A.

**Exact count in the zero sector: not obtained.** I stopped it at the cap (more than 6 minutes for a single class). The degenerate cancellation families at level A are very large. The verdict needs only one witness per class, and both classes have one.

## E2 — the backup clock and the cold tree

- **E = 13824** (eB = 1728 adds 109, 433, 1153 and 3457), on the two surviving classes: **both stay ALIVE** (100 s, `raw/E2_13824_exist.txt`).
  - At a ≡ 0 the 4608 witness simply lifts: the same x, the same c₂ and c₃, and c₁ shifted by 9216.
  - At a ≡ 1152: x = (8784, 3744, 5477), c = (10368, 8640, 8640).
  - Both rechecked on all 17 odd lenses + mod 2048.
- **E = 19968:** not run. Its joint clock with 4608 is 59904, which is too big for the pair table in this engine. A gluing run would need the zero-sector survivors enumerated mod 1536, and the count above shows that this set is large.
- **The cold stage-36 helper** for 395's R = 5 tree: not done within this build's cap. 395's hot certificate stands on its own (COMPUTER-ASSISTED). A second, independent cold certificate is still OPEN.

## What the survivors look like (HEURISTIC read)

In the a ≡ 0 witness, the second pair spans exponents 3464 and 3464 + 3456 ≡ 2312 mod 4608. Those differ by 1152. At every lens whose 3-clock divides 1152, which is all of them except 18433 and mod 2048, that pair behaves like a pair that almost cancels against itself. So the survivors are "near-cancellation" shapes that only the top lenses can see. The lens set at 4608 isn't sharp enough for them.

So the useful next lenses are new primes whose 3-clock has a large 2-part *and* a 3-part that doesn't divide 9: a clock like 512·27 = 13824 or beyond, with a top prime at that clock. 13824's new primes (109, 433, 3457) have small 2-parts, which is why they did nothing.

## Ledger

| Claim | Tag |
|---|---|
| Lens lists at 4608, 13824, 19968 are complete | COMPUTER-ASSISTED |
| Engine = brute force, 13/13 | COMPUTER-ASSISTED |
| 126/128 a-classes die at 4608, all at level A | COMPUTER-ASSISTED |
| Zero sector a ≡ 0 mod 1152 is exactly where level A goes blind | PROVED |
| Witnesses at 4608 and 13824 for a ≡ 0, 1152 | COMPUTER-ASSISTED (plain-pow recheck) |
| Base-3 runs ≥ 6 closed | **OPEN, not closed** |
| Cold R = 5 certificate | OPEN (not attempted within cap) |

## Checks

- `scripts/verify420.py`: 12/12, saved in `raw/verify.txt`.
- `harness294 --selftest`: SELFTEST PASSED.
- Name scan: clean.
- Folders up to 414 were only read.
