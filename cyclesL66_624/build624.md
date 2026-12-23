# Build 624: loops of length 64, all five slices closed. No primitive cycle of 3x+1 or 5x+1 with L ≤ 64

**Short version.** 589 stopped at L = 63 with one slice left: 5x+1 at (L, U) = (63, 28). That slice has |D| = 5²⁸ − 2⁶³ ≈ 2.8·10¹⁹, too wide for the engine's 64-bit residues. This build widens the engine with a **divisor route**:

- If |D| ≥ 2⁶³, search modulo D/p instead, where p is the least prime that divides D and brings D/p under 2⁶³.
- Then drop every hit that doesn't survive the exact test D | N.

A search mod D/p can only find more candidates than a search mod D, never fewer. So nothing gets lost, and the exact re-check throws out the extras.

Then I ran that slice plus all four floor/ceil slices at L = 64, five engines in parallel on a box shared with everything else. **All five came back empty: 0 words with D | N, 0 cycles, 0 primitive cycles.** With 589, that gives the result below. (COMPUTER-ASSISTED)

> **3x+1 and 5x+1 have no primitive cycle of length L ≤ 64 on the floor/ceil slices.**

Folder: `cyclesL66_624/`. Read-only deps:
- `cyclesL64_589/` (engine `mitm589.c`, driver, the L = 61..63 slices)
- `reposync411/` and `harness294/`

C ran only in `/tmp/b624_w` and `/tmp/b624_verify`, both deleted. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/mitm624.c` | 589's split-word engine. One marked block changed: the divisor route, forced on with env `MITM_FORCEDIV` for testing. Still refuses L > 64, since the word mask is 64 bits. |
| `scripts/cycles624.py` | Driver. It turns hits into rational starting points x = N/D, re-checks D \| N exactly, drops filter hits, and sorts the real cycles into primitive and wound. |
| `scripts/run624.sh` | Five slices, one engine each, 3000 MB cap each. |
| `raw/E2_cycles_L63_64.txt` | One line per slice. |
| `scripts/verify624.py` | Verifier. |

## What a slice is (from scratch)

A cycle of length L with U up-steps (x → (m·x + 1)/2 on odd x, x → x/2 on even x) is a word of L bits with U ones. Walk the loop once and you get x·2^L = x·m^U + N(w), where N(w) is an exact integer built from the positions of the ones. So x = N(w)/D with D = 2^L − m^U. A word gives an integer cycle exactly when D | N(w).

The engine splits the word into two halves. It lists the residues of each half mod |D|, then matches halves whose residues add to 0. That's the meet-in-the-middle. Only the U next to the balance point m^U ≈ 2^L can hold a loop. That gives the floor slice on the positive side and the ceil slice on the negative side, which is what 589 swept.

## The slices (COMPUTER-ASSISTED)

| map | L | U | D | side | route | words with D \| N | cycles | wall |
|---|---|---|---|---|---|---|---|---|
| 5x+1 | 63 | 28 | −28,029,530,947,764,364,817 | x < 0 | mod \|D\|/113, 126 filter hits dropped | 0 | none | 6,196 s |
| 3x+1 | 64 | 40 | +6,289,078,614,652,622,815 | x > 0 | plain | 0 | none | 8,645 s |
| 3x+1 | 64 | 41 | −18,026,252,303,461,234,787 | x < 0 | mod \|D\|/23, 0 filter hits | 0 | none | 7,900 s |
| 5x+1 | 64 | 27 | +10,996,163,476,785,723,491 | x > 0 | mod \|D\|/4,568,471, 350,400 filter hits dropped | 0 | none | 8,941 s |
| 5x+1 | 64 | 28 | −18,806,158,910,909,589,009 | x < 0 | mod \|D\|/3, 0 filter hits | 0 | none | 8,802 s |

The walls are long because five 2 GB engines shared four cores with three other builds. Each one got roughly 0.4 to 0.6 of a core, so about an hour of CPU per slice. The original 75-minute wall would have cut all five at about 90% of the way. I lifted the wall mid-run and set a new watchdog for 01:13 UTC. All five finished before it.

The (5x+1, 64, 27) slice is the only one where the divisor got big: the smallest prime factor of its D is 4,568,471. So the coarser filter let through 350,400 words, and every one of them failed the exact test. That's the price of the route, paid in seconds of Python big-integer checks, not in missed cycles.

## Why the divisor route can't miss anything (PROVED)

If D | N, then (D/p) | N. So every real hit mod D is also a hit mod D/p, and the engine's list mod D/p contains every word with D | N. The driver then keeps exactly the words with D | N, tested in exact big integers. That's the whole proof, and the verifier exercises it live:
- the known cycles come back through both routes: the −17 cycle of 3x+1 on (11, 7), and the 13 and 17 cycles of 5x+1 on (7, 3);
- on (5x+1, 35, 15), the plain route and the forced divisor route agree word for word. That's the 13 and 17 cycles wound five times.

## Honest tag table

| claim | status |
|---|---|
| divisor route finds every word with D \| N | PROVED |
| no primitive cycle of 3x+1 or 5x+1 on the floor/ceil slices with L ≤ 64 (with 589 for L ≤ 63) | COMPUTER-ASSISTED |
| L = 65 and up | OPEN (needs a 128-bit word mask; the engine refuses L > 64) |
| 6/7 | not claimed |
