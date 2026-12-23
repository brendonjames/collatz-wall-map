# Build 611: seven-bit weight 3, stage C (two low bits fixed): 18 of 136 slices dead

**Short version.** This build opens stage C of the seven-bit, weight-3 equation

  1 + 2^f + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c,  1 ≤ f < g < … < k,  a ≥ 1.

The first two stages are already closed. 550 closed stage A, where every bit sits at 18 or above. 581 closed stage B, where exactly one bit sits at 17 or below. Stage C fixes the two lowest bits f < g ≤ 17, which gives 136 slices, and leaves the other four free at 18 or above. **This build finished 18 of the 136 slices: every (1, g) for g = 2 … 17, plus (2, 3) and (2, 4). All 18 are dead (COMPUTER-ASSISTED).** The other 118 are OPEN.

- 17 of the 18 slices are dead inside the sieve itself: nothing gets past 241.
- Slice (1, 10) (E = 1027) let 9 states past 241. That's 3 distinct trit/bit patterns, each one 3 times. **286721 killed all 9 on its first try.** That's the prime 596 found, and I put it at the front of the teeth on purpose.
- The engine runs at about 10 minutes per slice on one core under load (5 minutes on two). The rest of stage C is about 20 core-hours on this box (MEASURED rate, extrapolated).

No 6/7 claim. Verifier: `raw/verify.txt` (0 FAIL).

Folder: `sevenbitC1_611/`. Read-only deps:
- `sevenbitw3_581/` (sieve, teeth method, plant recipe)
- `reposync411/`, `harness294/`

C ran only in `/tmp/b611_w` and `/tmp/b611_verify`, both deleted before the gate. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/sieve611.c` | Byte copy of 581's sieve, which is 550's sieve verbatim. |
| `scripts/stageC611.py` | Stage C driver: one slice at a time, one JSON line per finished slice, so a restart skips finished slices. |
| `scripts/plants611.py` | 581's lethal control, cut down to four free bits, plus one more plant with exactly two odd trits. |
| `scripts/verify611.py` | Verifier. |
| `raw/stageC.jsonl` | The 18 finished slices: full JOB line, every state past 241, teeth trail. |
| `raw/E1_stageC_log.txt` | Run log from two runs. The second resumed from the checkpoint. |
| `raw/CTRL_plants611.txt` | Lethal control: 7 of 7. |
| `raw/A.json` | Done and open slices. |

## The two pins (PROVED; the verifier rebuilds them by brute force mod 24 on all 136 slices)

Write E = 1 + 2^f + 2^g. The equation becomes 3^a + 3^b + 3^c − E = 2^h + 2^i + 2^j + 2^k with h, …, k ≥ 18.

- **Mod 8.** Every free bit vanishes. A power of 3 is 3 mod 8 at an odd exponent and 1 at an even one, so the right side is 3 + 2·o₃ mod 8, where o₃ is the number of odd trits. So **o₃ ≡ (E − 3)/2 mod 4.** That pins the trit-parity pattern for the whole slice. With o₃ ∈ {2, 3}, two trits are odd, so the cells are odd pairs (CP = 1). With o₃ ∈ {0, 1}, two trits are even (CP = 0).
- **Mod 3 (a ≥ 1).** The right side is 0, and 2^x ≡ (−1)^x. So 1 + (#even bits − #odd bits) ≡ 0 over all six non-zero bits, which means the number of odd bits is 2 or 5. With q odd bits among f and g, the free odd count n has to satisfy q + n ∈ {2, 5}. That's the sieve MASK.

Together they cut every slice to one cell parity and one or two free odd counts before the sieve even starts.

## What each slice does (same machine as 550 and 581)

A cell is an unordered pair of trits mod 2^16 of the pinned parity. The third trit is forced by the 2-adic log. There are 536,887,296 cells per slice, which is every one of them; the verifier checks that count on every slice. Each cell goes through:
- the lock primes 65537, 257, 5, 17, 41, 193;
- the clock-480 bit wheel;
- 97 and 414721;
- 23041;
- finally 241.

Anything that survives 241 is a "state": trits mod 135·2^16, bits mod 480. It goes to the cheap teeth. For each tooth prime, the script counts the lift tuples that still balance, and zero lift tuples kills the state.

## The nine states of slice (1, 10)

E = 1 + 2 + 2^10 = 1027. Three distinct states made it past 241. All three share the trit triple (2073602, 4008962, 5460492) mod 135·2^16, with bit patterns (10, 10, 12, 19), (11, 11, 11, 19) and (11, 12, 18, 18) mod 480. Each one showed up three times. Repeated bits mod 480 are legal, because distinct exponents can share a residue. 286721 has a 2-clock of 640 against the bit wheel's 480, so each bit gets only 4 lifts. It leaves zero tuples for all nine. So the very first tooth closes the slice. (MEASURED: in this build 286721 is 9 for 9 as a first tooth.)

## Lethal controls (live in the verifier)

Seven exact identities 3^a + 3^b + 3^c − E = 2^x₁ + … + 2^x₄ go through the sieve in plant mode, each on its own cell:
- they cover both cell parities;
- they cover free odd counts 1 to 4;
- one of them has exactly two odd trits.

All 7 come out of 241 with their own state. Moving E by 2^200 kills all 7. So the sieve isn't killing blindly, and it isn't letting junk through.

## Honest tag table

| claim | status |
|---|---|
| the two pins (mod 8, mod 3) | PROVED (and rebuilt by brute force on every slice) |
| stage C slices (1, 2) … (1, 17), (2, 3), (2, 4): no solution with a ≥ 1 | COMPUTER-ASSISTED |
| the other 118 slices | OPEN |
| seven-bit weight 3, a ≥ 1, globally | OPEN (needs stage C, then the three- and more-low-bit stages) |
| the rest of stage C is about 20 core-hours on this box | MEASURED rate, extrapolated |
