# Build 623: the eight-term reach counts, all eleven rows proved for every even n

**Short version.** 584 put the carry machine on r = 7 and closed all ten rows. This build bolts the same machine onto **r = 8**, the eight-power reach, and runs all eleven rows:
- one row for each exact odd count o = 0..8,
- the "any o" row,
- the "o ≡ 0 mod 3" row. That's the trivial-1 convention 1 + (8 − o) − o ≡ 0 mod 3, so o ∈ {0, 3, 6}.

**Every row closes.** Each is now a degree-8 polynomial in n, PROVED for every even n from its start (computer-assisted, exact integers).

R₈,ₒ(n) counts the residues v mod 2ⁿ + 1 that are a sum of eight powers of 2 with exactly o of the exponents odd. Each row is R(n) = 1 + num/den.

| row (o) | mask | min. machine K | holds for even n ≥ | R(16) | R(32) | num / den |
|---|---|---|---|---|---|---|
| 0 | 1 | 159 | 16 | 51,857 | 23,402,529 | (−81545856n + 33108032n² − 5745600n³ + 517104n⁴ − 21504n⁵ + 168n⁶ + n⁸) / 40320 |
| 1 | 2 | 294 | 16 | 61,345 | 66,031,681 | (48079968n − 18960936n² + 3289272n³ − 315686n⁴ + 15792n⁵ − 119n⁶ − 27n⁷ + n⁸) / 5040 |
| 2 | 4 | 880 | 16 | 64,865 | 136,564,673 | (526930752n − 226100112n² + 40373424n³ − 3674132n⁴ + 153468n⁵ + 322n⁶ − 264n⁷ + 7n⁸) / 10080 |
| 3 | 8 | 1,807 | 16 | 65,505 | 209,173,185 | (88267488n − 39581832n² + 7163592n³ − 640946n⁴ + 25302n⁵ + 112n⁶ − 42n⁷ + n⁸) / 720 |
| 4 | 16 | 2,367 | 16 | **65,537** | 240,574,465 | (460111872n − 209389568n² + 38072256n³ − 3392640n⁴ + 132048n⁵ + 648n⁶ − 216n⁷ + 5n⁸) / 2880 |
| 5 | 32 | 1,904 | 16 | 65,505 | 209,173,185 | same as row 3 |
| 6 | 64 | 963 | 16 | 64,865 | 136,564,673 | same as row 2 |
| 7 | 128 | 341 | 16 | 61,345 | 66,031,681 | same as row 1 |
| 8 | 256 | 240 | 16 | 51,857 | 23,402,529 | same as row 0 |
| any | 511 | 83 | 10 | **65,537** | 351,404,033 | (−56315904n + 33903616n² − 8733760n³ + 1249248n⁴ − 107296n⁵ + 5544n⁶ − 160n⁷ + 2n⁸) / 315 |
| o ∈ {0, 3, 6} | 73 | 2,269 | 16 | **65,537** | 277,580,289 | (1868679168n − 1778484352n² + 436942464n³ − 45333120n⁴ + 1865472n⁵ + 17472n⁶ − 3744n⁷ + 85n⁸) / 40320 |

**The starts are sharp.** One step below each start, the polynomial misses the true count:
- at n = 14: off by 2 for rows 0 and 8, −14 for rows 1, 2, 6 and 7, 32 for rows 3 and 5, 4 for row 4, and 86 for the mod-3 row;
- at n = 8: off by 256 for the "any" row.

## Things worth staring at

- **The 65537 lock is open at r = 8.** At r = 7 the "any" row reached 65,025 of the 65,537 residues mod 2¹⁶ + 1, missing 512. Add one more power of 2 and the miss is gone: **every residue mod 65537 is a sum of eight powers of 2**. The brute force shows the same thing at small n: 257, 1,025 and 4,097 at n = 8, 10 and 12. That's the whole ring each time. So the eight-power reach covers the full ring up to n = 16 at least, and the polynomial says when it stops: at n = 32 it reaches 351 million of 4.3 billion, about 8%.
- **Even a single parity fills the ring.** Row 4 (exactly four odd exponents) and the mod-3 row both reach all 65,537. Row 0 is the tightest filter and still keeps 79%. So at r = 8, a mod-65537 test is no filter at all, whichever parity you pin.
- **The mirror law, one degree up.** Row o and row 8 − o are the same polynomial with the same start. The reason is a bijection: multiplying by 2 shifts every exponent by one (mod 2n) and flips its parity, and it's a bijection of the ring. The verifier checks it on every pair.
- **Machine sizes peak in the middle.** The minimal machine has 159 states at o = 0 and 2,367 at o = 4, and "any" needs only 83. Exact parity counts are the expensive thing to track; "any parity" throws that away and gets cheap.

Folder: `nafreach8_623/`. Read-only deps:
- `nafpoly487/` (the machine builder `reachauto487.py`, imported and never written)
- `nafreach7_584/` (the proof pattern)
- `reposync411/` and `harness294/`

Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. No C was needed. Scratch went to `/tmp/b623_w` and `/tmp/b623_verify`, both deleted. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/reach8_623.py` | Builds the subset machine once (220,711 states, 454 s, about 4.4 GB peak). Then for each row it minimises, extracts values, fits the degree-8 polynomial, and proves it. |
| `scripts/verify623.py` | Verifier. |
| `raw/E1_reach8.txt`, `raw/E1_reach8.json` | The eleven rows: K, start, polynomial, values to n = 40, sharpness. |

## The proof pattern (same as 584, one degree up)

1. **Values.** A(m) = s·Mᵐ·acc counts accepted carry paths of length m, and A obeys a linear recurrence whose order is the minimal machine size K.
2. **The extra residue.** The "−1" indicator (whether the residue −1 ≡ 2ⁿ is reached) is constant from some m₀ on. This is checked on the machine's tail and cycle.
3. **Closing it.** R(n) − 1 − Q(n), with Q of degree 8, then obeys a recurrence of order K + 9. So K + 9 consecutive zeros from m₀ force it to vanish for every m ≥ m₀. That's the window the run checks for every row.

## Checks (verifier, `raw/verify.txt`)

- All 11 rows PROVED. Each polynomial matches the automaton counts at every even n from its start to 40.
- **Independent brute force:** every multiset of 8 exponents mod 2n at n = 8, 10 and 12 (7.9 million multisets at n = 12). It equals the machine's counts in all 11 rows.
- The mirror law holds on all pairs, and both masks are right.
- R(16) never exceeds 65,537.
- **Live re-proof** of the "any" row from a fresh run: same K, same start, same polynomial.
- **Planted faults:** a coefficient nudged by 1, a brute count one short, and a swapped row. Each one is caught.

## Honest tag table

| claim | status |
|---|---|
| all 11 r = 8 reach polynomials, every even n ≥ start | PROVED (computer-assisted, exact) |
| mirror law o ↔ 8 − o | PROVED |
| eight powers of 2 reach every residue mod 2¹⁶ + 1 (any parity, o = 4, or o ∈ {0, 3, 6}) | PROVED (exact count) |
| r = 9 and up | OPEN |
