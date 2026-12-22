# Build 579: the blind R = 5 ray is dead past 5·10¹³, and the 2⁸ shadow ray now carries at least 20 zeros. The L = 96 modulus turned out to be dead weight

**Short version.** Two fronts, both pushed.

1. **Base-3 R = 5, the blind ray a ≡ 0 (mod 1458).** I took 525's size-clash kernel and ran it from where 525's cap stopped it, k = 12.8·10⁹ + 1, to k = 3.44·10¹⁰. That's another 21.6 billion values of a, done in 11.5 minutes on a quiet box, with **0 survivors**. Together with 525: **for every a ≡ 0 (mod 1458) with a ≤ 50,155,200,000,000 (≈ 5.02·10¹³), 2^{a+9} − 512 has signed ternary weight ≥ 7, so the three-pair R = 5 equation has no solution on that ray.** The other blind class, a ≡ 1152 (mod 2304), is still the 5·10¹³-operation bill that 525 priced. I didn't touch it here, and it stays OPEN.
2. **The 2⁸ shadow ray.** 523 left the |Z| ≥ 20 step needing the s = 10 cone on four more moduli (96, 108, 120, 144), about 1.4 hours. **Then I noticed the sieve doesn't need 96 at all.** Re-run on {72, 84, 108, 120, 144} alone (pins mod 15,120 instead of 30,240), it still kills every one of the 307 families k = 2..12 for a ≥ 1, and still keeps exactly the true lift in all 307 for the a = 0 control. 96 was also the modulus with the weak 34-bit key, the one whose fingerprint noise stalled 523. So the cone only had to run at L = 108, 120 and 144, and all three came out exactly the 45 families with 0 off the ray (L = 144 alone took 53 minutes with an 8 GiB table). **So a power 2ⁿ, n > 8, on the 2⁸ shadow ray has at least 20 zeros below its top trit.** As a bonus, the sieve kills all **178 families at k = 13 (|Z| = 22)** too: 3.9·10¹⁴ lifted tuples, 0 alive, with the a = 0 control 178/178.

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `base3r5_579/`. Read-only deps:
- `r5fourlevel525/` for the kernel, its selftest and the k ≤ 1.28·10¹⁰ log
- `rayclash523/` for the cone, the sieve and the s = 10 log at L = 72 and 84
- `ray16_483/` (`families483.py`) and `carryjump371/` (`lib341.py`), both imported with bytecode off
- `reposync411/`, `harness294/`

C ran only in `/tmp/b579_w` (the verifier uses `/tmp/b579_verify` and removes it). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/clash579.c` | 525's kernel, verbatim. |
| `scripts/selftest579.py` | 525's exact cross-check, verbatim. |
| `scripts/cone579.c` | 523's fingerprint + rank cone engine, verbatim. |
| `scripts/cone579.py` | 523's driver. Only the `/tmp` paths changed, plus one output file per L. |
| `scripts/sieve579.py` | 523's sieve. The only change: the k range comes from env KMIN..KMAX. |
| `scripts/verify579.py` | Fresh-code verifier. |
| `raw/E1_clash_k128e8_344e8.txt` | Block log of the sweep (108 blocks of 2·10⁸ plus the RANGE/TOPHIST summary). |
| `raw/P0_selftest_endpoints.txt` | Kernel vs 400-bit logs at both ends of the new range. |
| `raw/E2_cone_s10_split5_L{108,120,144}.{txt,json}` | The three new cones. |
| `raw/E2_sieve_five_no96.{txt,json}` | The sieve without 96. |
| `raw/E3_sieve_k13_six.{txt,json}` | The k = 13 sieve. |

---

## E1. The blind ray, pushed to 5·10¹³ (COMPUTER-ASSISTED)

Here's the picture again, because it's a lovely one. On this ray the equation says N = 2^{a+9} − 512 is a signed sum of at most six powers of 3. That means it has to look almost *empty* in balanced base 3. The kernel just checks how un-empty it is at both ends:

- **Top window.** The leading 30 ternary digits of N are fixed by the fractional part of (a+9)·log₃2. The cheapest signed spelling of anything within ±5 of them is a lower bound on how many terms live up there.
- **Bottom window.** N mod 3⁴⁴ is exact. A tiny carry DP prices the cheapest spelling of that residue.
- **Verdict.** The windows don't overlap, so their costs add. If the sum is 7 or more, that a is dead.

**The run.**

| | |
|---|---|
| range | k = 12,800,000,001 … 34,400,000,000, contiguous with 525's k = 1 … 12,800,000,000 |
| a covered (both runs together) | every a = 1458k ≤ 50,155,200,000,000 |
| survivors | **0** |
| top-window kills / bottom-window rescues | 21,599,993,836 / 6,164 |
| least lower bound anywhere | 7 |
| largest anchor drift | 0.0091 units (the slop budget is a whole unit) |
| wall | 11 min 29 s, 4 threads, about 3.1·10⁷ values per second |

**Checks.**
- **The kernel still reads the top digits right this far out.** At both ends of the new range (k ≈ 1.28·10¹⁰ and 3.44·10¹⁰, 200 rows each), it agrees with a 400-bit-log recomputation: 0 mismatches. That's MEASURED by the selftest, and the verifier re-runs it.
- **The top-window histogram looks like random digits.** The cheapest 30-digit spelling peaks at 19–20 terms. The lowest value seen is 3, in 4 values of k, and the bottom window lifts every one of those to at least 7.

**What it means.** On the a ≡ 0 (mod 1458) ray there's no R = 5 three-pair solution with a ≤ 5.02·10¹³. The kernel is good well past this point (192-bit fixed point), so the limit is just CPU time: about 32 seconds per 10¹² of a on four quiet cores.

## E2. The shadow ray: |Z| ≥ 20 (COMPUTER-ASSISTED)

**Recap of the machine.** A power 2ⁿ sitting on the ray with |Z| = 9 + s zeros below its top trit has to satisfy two things.

- **The cone.** For each modulus L, its zero positions mod L (and its exponent mod 2L) must be one of a short list of key candidates. The cone engine lists every candidate and checks it against the reverse-carry families.
- **The sieve.** Gluing the family pins over all the moduli fixes the zeros mod PIN = lcm of the moduli. The sieve then lifts every family by 8 per zero to the clock 8·PIN and asks a stack of lens primes whether any lifted tuple fits a ≥ 1. It does that by counting, not by listing.

**The trick: drop the bad modulus.** 523 found that the three moduli {72, 84, 96} can't carry the sieve, since 40 tuples survive. But nobody asked whether all six are needed. Dropping 96 changes the pin from 30,240 to 15,120 (96 is the only one with 2⁵ in it), so the lifts get coarser. The lens set changes too. 36 odd lenses see past the pins instead of 31. 257 drops out, because its 3-clock (256) no longer divides the lift clock 8 · 15,120 = 120,960. The MITM join runs on 512, 449, 641, 1153, 2689 and 3457 instead. I ran the sieve on {72, 84, 108, 120, 144}:

| k (\|Z\|) | families | survive the 2¹⁰ lens | survive the MITM lenses | alive on every lens (a ≥ 1) | a = 0 control: exact lift kept |
|---|---|---|---|---|---|
| 9 (18) | 30 | 2.0·10⁹ | 0 | **0** | 30/30 |
| 10 (19) | 45 | 2.4·10¹⁰ | 1 | **0** | 45/45 |
| 11 (20) | 73 | 3.1·10¹¹ | 12 | **0** | 73/73 |
| 12 (21) | 111 | 3.8·10¹² | 67 | **0** | 111/111 |
| all k = 2..12 | 307 | | | **0** | **307/307** |

The five-modulus sieve leaks a few more tuples past the six MITM lenses (67 at k = 12, against 0 with 96 in the set). The 30 extra lens primes then kill every one. So the coarser pin costs nothing, and the expensive modulus is gone.

**The cones at s = 10** (stored 5-multisets, streamed 5-multisets, fingerprint + rank):

| L | stored | lookups | survivors | off the exact ray | = the 45 families | time |
|---|---|---|---|---|---|---|
| 72 (523) | 1.8·10⁷ | 2.7·10⁹ | 45 | 0 | yes | 28 s |
| 84 (523) | 3.9·10⁷ | 6.6·10⁹ | 45 | 0 | yes | 102 s |
| 108 | 1.3·10⁸ | 2.9·10¹⁰ | 45 | **0** | yes | 353 s |
| 120 | 2.3·10⁸ | 5.4·10¹⁰ | 45 | **0** | yes | 700 s |
| 144 | 5.5·10⁸ | 1.6·10¹¹ | 45 (82 key candidates, 37 killed by the lenses) | **0** | yes | 3,209 s |

> **Verdict (COMPUTER-ASSISTED).** Take a 2ⁿ, n > 8, on the shadow ray with |Z| = 19. At each of the five moduli its zeros fall in one of the 45 k = 10 families, and the five-modulus sieve kills every family for a ≥ 1. **So |Z| ≥ 20.** The floor goes 11 → 14 → 16 → 18 → 19 → **20**.

**A note on the L = 144 run.** My first launch of L = 144 started while L = 120 still held 4 GB. The engine needs an 8 GiB table, so it died in 9 seconds with no output. That attempt is logged as discarded. The rerun started after L = 120 finished. It was on course to hit its own 50-minute wrapper cap right at the end, so I removed the wrapper (the engine kept running untouched) and it finished at 3,209 s. That run is the one recorded, and `raw/E2_cone_runlog.txt` has the timeline.

## E3. k = 13 (|Z| = 22): the sieve side, done early (COMPUTER-ASSISTED)

There are 178 reverse-carry families at k = 13. On all six moduli that's **3.9·10¹⁴ lifted tuples**, and the sieve takes them to **0 alive for a ≥ 1** in under 3 minutes. The a = 0 control keeps the exact lift in **178/178**. For the record, k = 11 and 12 (|Z| = 20, 21) were already dead on the sieve side in 523.

So the sieve isn't the bottleneck for the next three rungs. The cone is: going from |Z| ≥ 20 to ≥ 23 needs the cone at s = 11, 12 and 13. With a 5 + 6 split, the streamed 6-multisets at L = 144 are about 1.3·10¹⁰ × 288 lookups, roughly a day at this engine's rate. **The cone, not the sieve, is the wall now.** One idea worth trying is to drop more moduli. The sieve has lots of slack: the k ≤ 12 survivors past the MITM lenses are in the tens. Every dropped modulus is a whole cone run saved, so the next build should ask how few moduli the sieve can live with (HEURISTIC that some can go).

## Honest tag table

| claim | status |
|---|---|
| kernel agrees with 400-bit logs at k ≈ 1.28·10¹⁰ and 3.44·10¹⁰ (400 rows, 0 mismatches) | COMPUTER-ASSISTED |
| window argument: weight(N) ≥ top + bottom | PROVED (525's argument, unchanged) |
| **no R = 5 three-pair solution on a ≡ 0 (mod 1458) with a ≤ 5.0155·10¹³** | COMPUTER-ASSISTED |
| a ≡ 1152 (mod 2304) closes | OPEN (not attempted here) |
| five-modulus sieve (no 96) kills all 307 families k = 2..12, a = 0 control 307/307 | COMPUTER-ASSISTED |
| cone s = 10 at L = 108, 120, 144: exactly the 45 families, 0 off-ray | COMPUTER-ASSISTED |
| **no 2ⁿ (n > 8) on the shadow ray with 19 zeros: \|Z\| ≥ 20** | COMPUTER-ASSISTED |
| all 178 k = 13 families die in the sieve | COMPUTER-ASSISTED |
| \|Z\| ≥ 21, 22, 23 | OPEN (cone at s = 11..13 needed) |
| some further moduli can be dropped from the sieve | HEURISTIC |
| 6/7 | not claimed |
