# Build 485: The deep-board hunt comes back empty, and that's a result. Below 10¹² the only primes with 2¹⁰ in their 3-clock and a 2-clock dividing 2⁹·3⁶ are 65537 and 1492993, both already on the board. Every other deep prime needs a ×5 or ×17 clock lift

Folder: `twobit10board_485/` (`scripts/`, `raw/`, this file). This is the two-bit weight-10 board at the fixed-i state period L = 124,416 = 2⁹·3⁵. 454 said the split sieve kills mostly through forced lifts, not by *reading* the free exponent t, because L has already swallowed most of every board prime's 3-clock. To read t again you need primes whose 3-clock has 2¹⁰ or more, while the 2-clock still divides the global clock 2⁹·3⁶.

**Read-only deps used:** `twobit10split_454/` (board and t-periods), `twobit8inhom_455/` (the ×5 lift audit), `twobit8_389/` (the original prime-hunt idea; the hunter here is new), `reposync411/`, `harness294/`. Nothing outside `twobit10board_485/` was written.

| file | what it does |
|---|---|
| `scripts/hunt485.c` | Scans **every** p ≡ 1 mod 1024 below P_max. It keeps p with 2^(2⁹·3⁶·85) ≡ 1, runs deterministic Miller–Rabin, then reports ord_p(2), ord_p(3), v₂(ord_p(3)) and the t-period ord_p(3)/gcd(ord_p(3), 124416). 4 threads; P_max = 10¹² in 32 s. |
| `scripts/verify485.py` | `raw/verify.txt` (5/5). It recomputes every order independently and rescans below 10⁸ in pure Python. |

**Raw:** `P0_hunt_1e12.txt` (all 45 primes that pass the 2-clock test), `P0_hunt_time.txt`, `verify.txt`, `harness.txt`, `namescan.txt`.

---

## P0: the hunt (COMPUTER-ASSISTED, exhaustive below 10¹²)

There's no clever sieve here, just a complete one. 2¹⁰ | ord_p(3) forces p ≡ 1 mod 1024, so the scan visits all 9.8·10⁸ such p below 10¹². The 2-clock condition is one modular power: 2^N ≡ 1 mod p with N = 2⁹·3⁶·5·17, which covers all four clock options at once. 45 primes pass. Sorted by what they need:

| 2-clock divides | primes with 2¹⁰ ∣ ord_p(3) ("deep") | t-period at L = 124,416 |
|---|---|---|
| **2⁹·3⁶ (no lift)** | **65537, 1492993 (and nothing else below 10¹²)** | 128, 6 |
| 2⁹·3⁶·5 | 286721, 921601, 16588801 | 80, 50, 200 |
| 2⁹·3⁶·17 | 350318593, 2439069697, 51251484673 | 2,924; 264,656; 1,853,714 |
| 2⁹·3⁶·85 | 87041, 14100481, 23447531521, 171727482881 | 170, 170, 1,272,110, 335,405,240 |

So **the pure-clock deep board below 10¹² is exactly the two primes 454 already had.** That's why 454's board couldn't read t past 128 or 6. It isn't a search gap. There is nothing else there.

Every genuinely new t-reader needs the global 2-clock lifted by 5 or 17. 455 tried a ×5 lift, and its engine didn't finish a single i = 7 state inside the cap. The ×17 primes have huge t-periods (264,656 and up), so they'd read t almost injectively, but only after a ×17 lift of every clock in the state machine.

**Bonus (COMPUTER-ASSISTED):** the shallow primes also land in `raw/P0_hunt_1e12.txt` with their t-periods. For example, 783361 (t-period 85) and 71285761 (t-period 7,735) need the ×85 lift too.

## E1/E2: the C sorted-merge 4-/5-copy MITM (NOT RUN, OPEN)

The queue asked for a new C join (`mitm485.c`) to replace numpy's 6·10⁷-row cap. It would run on weight 8 at fixed i = 6, 7, 8 and weight 10 at fixed i = 2, 3, 4, 6, 7, 8, 9, with planted 5-copy controls. I didn't build it this session. Two reasons:

1. **P0 changes what it can achieve.** With the pure-clock board fixed at {257, 65537, 1459, 2917, 746497, 5038849, 139969, 18433, 1492993}, a bigger MITM only *enumerates* more ≥ 4-copy splits against lenses that can't see t (periods 1–128). It would mostly confirm survivors. The kills need the ×5/×17 primes, and those need the lifted state machine first.
2. **Budget.** A correct port of 389's split sieve into C with streaming radix buckets is a full build of its own. It has to be done carefully, with bit-for-bit regression against 454's ≤ 4-copy ledger, and that wasn't possible alongside the rest of the campaign.

## Status ledger

| claim | tag |
|---|---|
| Below 10¹², primes with 2¹⁰ ∣ ord_p(3) and ord_p(2) ∣ 2⁹·3⁶ are exactly 65537 and 1492993 | COMPUTER-ASSISTED (exhaustive; orders rechecked independently) |
| New deep primes below 10¹² all need a ×5, ×17 or ×85 clock lift (10 primes, listed) | COMPUTER-ASSISTED |
| Weight 8 fixed i = 6, 7, 8 and weight 10 fixed i = 2..9 strips | OPEN (MITM not run) |

## Next welds

1. **Lift by 17, not 5.** 2439069697 has t-period 264,656 at L = 124,416. One lens like that reads t almost completely. If the state machine can be lifted by 17 once, a single such lens could replace a whole board.
2. **Then build the C join**, with the lifted board compiled in, regressed against 454's ≤ 4-copy ledger.
