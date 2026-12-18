# Build 420 checkpoint (paused: queue is running strictly sequentially, Squad II waits for Squad I)

Done so far:
- Read `runfivetree395/build395.md` and `runfive363/build363.md` plus `r5full363.c` (the three-level sieve this build upgrades).
- `blindspot_harness.py --selftest`: SELFTEST PASSED.
- P0 (COMPUTER-ASSISTED): `scripts/p0_420.py` -> `raw/P0_lens.txt`. The gcd(3^E - 1, 2^E - 1) cofactor strips to 1, so these are the COMPLETE lens lists, not just primes below 5e7:
  - E = 4608: {5, 7, 13, 17, 19, 37, 73, 97, 193, 257, 577, 769, 1153, 18433} + mod 2048. Matches the brief exactly.
  - E = 13824: the 4608 list plus 109, 433, 3457 (17 primes).
  - E = 19968: 16 primes, top lens 39937 (3-clock 19968).

In progress (not yet compiling):
- `scripts/r5ghost420.c`: three levels A (eA = 144), B (eB = 576, adds 1153), C (EC = 4608: 257, 18433, mod 2048), with a 2-adic sub-lens at every level, per-thread memo, witness extraction with plain-pow recheck. Current state: brace mismatch near the witness block; fix, then validate against `r5brute363.py` at small clocks and the planted controls before the 4608 run.

Plan on resume: fix engine -> brute-force cross-checks -> planted controls -> E = 4608 over the 128 a-classes mod 2304 (a = 0 mod 18) -> two-clock union if survivors -> verdict.
