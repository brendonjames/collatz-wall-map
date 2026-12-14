# Build 337: The R = 4 two-pair ghost has no solutions. A depth-10 two-adic lens, which G1 makes legal, kills every residue at exponent clock 3840

Folder: `r4ghost337/` (`scripts/`, `raw/`, this file).

**Scripts:**
- `lib337.py`: exact discrete logs on the ghost's two clocks: base 2 mod 3^K and base 3 mod 2^K. Both use the log series, and both are checked with `pow()` before they return.
- `p0_337.py`: the P0.1 and P0.2 checks.
- `cert337.py` + `nm337.py`: the two-clock floor certificate and the test that never materializes a power.
- `slice337.py`: fixed (a3, c1) slices.
- `full337.py`: the whole ghost through finite lenses, plus the controls.
- `cold337.py`: the cold rerun.
- `ctrl337.py`: replays 324's controls into this folder.

**Synced:** `axes324/` (build, `ghost324.py`, `axes324.py`, `eng324.py`), `runthree313/`, `milestone320/` and `harness294/` (master brief 278–335).

**Ghost (from 324, n > 8, a = n − 8):**

  2⁹(2ᵃ − 1) = 3^a3 (3^c1 − 1) + 3^a4 (3^c2 − 1),  with 7 ≤ a3 < b3 = a3 + c1 < a4 < T = a4 + c2.

Equivalently: 2^(a+9) = 512 + 3^b3 − 3^a3 + 3^T − 3^a4.

---

## The headline, in plain words

**1. The ghost is empty (COMPUTER-ASSISTED), and that makes R = 4 closed in base 3.** Every R = 4 branch except this one equation was already dead in 324. So the run count of any counterexample 2ⁿ (n > 8) is now **at least 5**. That had been CONDITIONAL on the ghost; it is now COMPUTER-ASSISTED, resting on 324's tree and on this sieve.

**2. The lever is your "STOP AND READ THAT AGAIN" line, taken literally.** G1 forces a ≥ 1458. So the left side is a huge power of 2 minus 512: 2^(a+9) ≡ 0 mod 2^1467, and the equation says

  3^a3 (3^c1 − 1) + 3^a4 (3^c2 − 1) ≡ −512 (mod 2^1467).

324 said no finite set of lenses could touch the ghost, because the residue class of 2⁸ itself is a solution of every congruence. That argument is right for odd prime lenses. But its class representative is a = 0, where 2^(a+9) = 512 and the 2-adic left side is 0. **Once a is known to be large, a 2-adic lens of depth 10 sees −512 on the left and 0 on the right of the 2⁸ class, and evicts it.** Depth 10 is exactly one more bit than 512 = 2⁹ has.

What's left after that are genuine 2-adic solutions. The P0.1 table shows they exist at density 3·2⁻¹⁶, but they need very specific 2-power patterns in c1 and c2. Odd prime lenses whose 3-clocks carry 2⁸ (257 has 3-clock 256) and whose clocks carry a factor 5 demand patterns that can't all hold at once:

| exponent clock E | lens primes | 2-adic depth | surviving (a, a3, c1, a4, c2) mod E |
|---|---|---|---|
| 1440 | 16 primes | 7 (too shallow) | every fixed slice keeps 2 (the cancellation shadow, E1.1) |
| 768 | 5, 7, 13, 17, 97, 193, 257, 769 | 10 | 52,224 tuples; a ≡ 0 or 384; c1 in 22 classes |
| 1536 | same 8 primes | 11 | 835,584 (the same fraction: no new primes) |
| 2304 | 13 primes (adds 19, 37, 73, 577, 1153) | 10 | 156,672; c1 in 18 classes, all with v2(c1) = 6 |
| **3840** | **16 primes (adds 11, 31, 41, 61, 241, 641, 7681, 15361)** | **10** | **0** |

**3. Independently, a two-clock floor certificate (COMPUTER-ASSISTED): no ghost solution with n ≤ 10¹⁰⁰.** This doesn't use the lens sieve at all, so it is a cross-check of a different kind. The 3-adic clock pins a once (a3, b3) are fixed. The 2-adic clock pins T once (a3, b3, a4) are fixed. Between them every branch is either an astronomic lower bound or one lone candidate. All 3,439 lone candidates were killed by size without ever writing 3^T down.

**4. P0 is clean.**
- P0.1 (PROVED): opposite parities of c1, c2 are dead, and both-even with unequal v2 forces min(v2 c1, v2 c2) = 7 exactly. The exact mod 2¹⁶ table agrees on every class.
- P0.2 (PROVED): the 3-adic root theorem; planted recovery is 100/100.

---

## P0. Premise checks (`raw/P0.txt`)

### P0.1 Two-adic parity and valuation (PROVED; table COMPUTER-ASSISTED)

**(a) The valuation of 3^c − 1.** v2(3^c − 1) = 1 for c odd and 2 + v2(c) for c even. The mechanics:
- 3 ≡ −1 mod 4, so an odd power of 3 is 3 mod 4.
- For c = 2m, 3^c − 1 = (3^m − 1)(3^m + 1), and 9 − 1 = 8 starts the doubling ladder.

Checked exactly for c ≤ 4000, with 0 failures.

**(b) The parity lemma.** G1 makes a even, so 2ᵃ − 1 is odd and **v2(left side) = 9 exactly**. If c1 and c2 have opposite parity, one pair has v2 = 1 and the other has v2 ≥ 3, so the sum has v2 = 1 ≠ 9. **DEAD.**

**(c) Exact table.** I counted every (a3, c1, a4, c2) mod 2¹⁴ (3 has order 2¹⁴ mod 2¹⁶) with 3^a3(3^c1 − 1) + 3^a4(3^c2 − 1) ≡ −512 mod 2¹⁶. That is 2⁵⁶ tuples, done by convolution.
- Survivors: exactly **3·2⁻¹⁶ of all tuples**.
- Surviving (v2 c1, v2 c2) classes:

| class | share of survivors |
|---|---|
| (odd, odd) | 1/3 |
| (1, 1) | 1/3 |
| (2, 2) | 1/6 |
| (3, 3) | 1/12 |
| (4, 4) | 1/24 |
| (5, 5) | 1/48 |
| (6, 6) | 1/96 |
| (7, ≥ 8) and (≥ 8, 7) | the remaining 1/96, split geometrically |

- **No opposite-parity class.** Equal v2 = j survives only for j ≤ 6. Unequal even v2 survives only with min = 7. Each matches the lemma.

**What the table says about the ghost.** The 2-adic lens alone is satisfiable, and generously so. So 2-adic depth on its own can never kill the ghost. It has to be tied to the odd lenses through shared clocks, which is what E1 does.

### P0.2 The three-adic root theorem (PROVED; planted check COMPUTER-ASSISTED)

**Statement.** Fix 7 ≤ a3 < b3 and set h = 1 + (3^b3 − 3^a3)/512 ∈ 1 + 3^a3·ℤ₃. Then v3(h − 1) = a3 exactly.

There is a unique 3-adic exponent α(a3, b3), which is even and has v3(α) = a3 − 1, such that "2^α = h". Every ghost solution with fourth boundary a4 has

  **a ≡ α(a3, b3) (mod 2·3^(a4 − 1)).**

**Mechanics.**
- Mod 3^a4 the two top terms vanish, so the ghost reads 512·2ᵃ ≡ 512 + 3^b3 − 3^a3.
- 2 generates the units mod 3^K, with clock 2·3^(K−1). So the target picks out exactly one residue of a.
- Writing a = 2m, 4^m = 1 + 3·(unit)·m + …, and each extra factor of 3 in m buys one extra factor of 3 in 4^m − 1. That is the ladder that gives v3(α) = a3 − 1.
- `lib337.dlog2_mod3k` computes α with the log series on 1 + 3ℤ₃ and checks the result with `pow`.

**Planted check.** I planted 100 tuples (a3, b3, a4, a), with a up to 2·3³⁹·10¹². The planting replaces 512 by a constant X that makes the congruence true mod 3^a4.
- Exact recovery of a mod 2·3^(a4−1), with v3 = a3 − 1: **100/100**.
- Slowest: 0.5 ms.

---

## E1. The lens sieve, and why it now works (`raw/full_*`, `raw/E1_slices_*`, `raw/cold*`)

### E1.1 Fixed slices first (what the brief asked)

Fix (a3, c1), so C = 512 + 3^a3(3^c1 − 1) is a number. Then sieve 2^(a+9) − C = 3^a4(3^c2 − 1) over all (a, a4, c2) residues mod E.

**At E = 1440 (2-adic depth 7), all 180 slices (a3 = 7..15, c1 = 1..20) survive, each with exactly 2 residue triples.** I pulled them out:

  a ≡ 0,  a4 ≡ b3,  c2 ≡ −c1   (and a copy with a4 shifted by 720)

**That is a new shadow: the cancellation ghost.** With a4 = b3 and T = a4 + c2 = a3, the two pairs cancel each other exactly: 3^b3 − 3^a3 + 3^a3 − 3^b3 = 0. What remains is 2^(a+9) = 512, which is 2⁸ again.

So your "READ THAT TWICE" point is half right. Fixing c1 ≠ 0 does kill the c1 ≡ 0 anchor, but the anchor just moves: the second pair grows a negative twin of the first. (The +720 copy exists because every 3-clock in that lens set divides 720.)

**At E = 768 (2-adic depth 10), all 180 of 180 slices close, over every (a, a4, c2).** The cancellation shadow needs 2^(a+9) ≡ 512 at the 2-adic lens. With a large, 2^(a+9) ≡ 0 mod 2¹⁰ ≠ 512.

The same happens at E = 1536, 2304 and 3072: 180 of 180 every time. (The anchor control lines in those raw files were rewritten for the final version; see Controls.)

### E1.2 The whole ghost, every exponent free

**`full337.py real E`:** every (a, a3, c1, a4, c2) mod E, with a ≡ 0 mod gcd(E, 2·3⁶) from G1 and a + 9 ≥ 10. The left side minus the first pair is hashed against the second pair over all E² pairs.

A zero count is an exact kill: equal residue vectors always give equal hashes. A collision could only fake a survival, never a kill. Positive counts were rechecked exactly on the tuples found, with no mismatches.

The table is in the headline. The squeeze in plain words:
- **E = 768:** the 2⁸ class is gone. a must be 0 or 384 mod 768. c1 sits in 22 classes mod 768, with mod-128 residues {32, 54, 64, 74, 96}. Only v2(c1) ∈ {1, 5, 6} survives, so every odd c1 is gone too.
- **E = 2304** (adds the 3-part primes 19, 37, 73, 577, 1153): only v2(c1) = 6 is left, in 18 classes.
- **E = 3840** (adds the 5-part primes 11, 31, 41, 61, 241, 641, 7681, 15361): **nothing is left.**

**So the ghost equation has no solution with a ≥ 1** (COMPUTER-ASSISTED). Every step is exact:
1. G1 gives a ≥ 1458, so a + 9 ≥ 10.
2. G1 also gives 6 | a.
3. Each lens is a true consequence of the equation.
4. The sieve covers every residue.

**Cold rerun (`cold337.py`):** **Cold rerun: 0 survivors.** Settings: fresh hash keys (seed 99 instead of 3371), no prefilter (all 640 residues a ≡ 0 mod 6, not just the 10 that the E = 768 verdict allows), and 4 shards. Each shard took 24 minutes, and every shard reports 0 surviving tuples (`raw/cold_E3840.txt`). The prefiltered run took 99 s and also gave 0 (`raw/full_real_E3840.txt`).

### E1.3 Why it needed both the deep 2-adic lens and the 5-part primes
**The lens switch-offs (`raw/full_depth_E3840_k0.txt`, `_k9.txt`).** Same 16 primes and the same clock 3840, with the 2-adic lens changed:

| 2-adic lens | surviving tuples, a ∈ {0, 384} |
|---|---|
| off | 29,809,920 (all in a ≡ 0: the 2⁸ shadow, c1 ≡ c2 ≡ 0) |
| depth 9 (mod 512) | 29,809,920 (identical: −512 ≡ 0 mod 2⁹, so depth 9 is blind) |
| **depth 10 (mod 1024)** | **0** |

Depth 9 is exactly as blind as no 2-adic lens at all, and depth 10 is the switch. That is the "one more bit than 512" mechanism, measured.

The 5-part primes are the other half. E = 768 and 2304 both have the depth-10 lens, but not the primes with a 5 in their clocks, and both leave survivors. The last survivors at E = 2304 all have v2(c1) = 6. That is one of the equal-v2 classes from the P0.1 table, so the 5-part lenses are what shut the last 2-adic door.

**In words.** The 2-adic lens wants c1, c2 with particular 2-power patterns (P0.1). The prime 257 reads exponents of 3 mod 256 and 2-exponents mod 16. The 5-part primes read exponents mod 5, 10, 20, 40, 60, 80, 120, 240, 640, 3840. Tied together through the one shared exponent of each boundary, no residue satisfies them all.

---

## E2. Two-clock floor certificate (`raw/E2_floor_1e100*.txt`, `raw/E2_nonmaterializing_1e30.txt`)

The brief's 3-adic leapfrog plus its 2-adic twin. Certified: **no ghost solution with n ≤ 10¹⁰⁰** (COMPUTER-ASSISTED). The case split is complete:

| case | the mechanism | bound |
|---|---|---|
| a3 > 209 | G1: a ≥ 2·3^(a3−1) > 10¹⁰⁰ | — |
| b3 ≥ 222 | mod 3²²², 512·2ᵃ ≡ 512 − 3^a3, so a ≥ r0(a3) | min r0 = 3.85·10¹⁰³ |
| b3 < 222 ≤ a4 | mod 3²²², a ≥ r(a3, b3) = α(a3, b3) reduced | min r = 1.15·10¹⁰¹ |
| a4 < 222 | **2-adic twin:** mod 2^(a+9), 3^T ≡ 3^a4 + 3^a3 − 3^b3 − 512, so T is pinned mod 2³⁴⁰ to one class. 3 generates the units ≡ 1, 3 mod 8, and 414,020 tuples die at once by landing on 5 or 7 mod 8 | 1,633,135 tuples |

**The 2-adic twin is the brief's 3-adic leapfrog run in the other direction.**
- The 3-adic version freezes a once the low boundaries are fixed.
- The 2-adic version freezes the top T once the three lower boundaries are fixed.

Size (G2) then turns "T is in one class mod 2³⁴⁰" into "n > 1.58·2³⁴⁰ − 2, or T is the single smallest member".

**Lone candidates.** 3,439 tuples had a smallest member small enough to matter, each about 10⁹⁹–10¹⁰⁰. Each went through `nm337.py`:
- **Size lens:** rigorous interval arithmetic places a + 9 in [T·log₂3 + log₂(1 − ε), T·log₂3 + log₂(1 + ε)], with ε ≤ 3^(a4+1−T) bounded exactly.
- **Residue lens:** tests 2^m − 3^T − E mod ten 62-bit primes. pow() only, so 3^T is never formed.

**All 3,439 had an empty size window.** The closest distance of T·log₂3 to an integer was 3.4·10⁻⁴, against a needed 3^(−10⁹⁹).

A second run with M2 = 420 has 0 candidates and floor n > 1.05·10¹⁰⁰. Wall time: 2 min on 4 cores.

**nm337 controls:**
- 100 true identities 2^m = 3^T + E, with |E| < 3^(T−3) and T ≤ 6000: never killed, 100/100.
- 100 planted mod-P targets at T, m up to 2³⁴⁰: residue lens consistent, 100/100.
- 100 off-by-small identities: killed, 100/100.

E1 makes E2 redundant as a closure. It still stands as an independent check by a different mechanism (archimedean plus both p-adic clocks, no lens primes), and the two agree.

---

## Controls

| control | what it guards against | result |
|---|---|---|
| **Anchor world** (`full_anchor_E3840`): a = 0 exactly, with an honest 2-adic left side 2⁹ − 512 = 0 | a sieve that kills the real 2⁸ | 29.8 M survivors; the true 2⁸ tuple (0, 7, 0, 9, 0) is found ✓ |
| **Planted identities** (`full_planted_E3840`): 20 genuine equations 2^(a+9) − K = two pairs, with K replaced, a + 9 ≥ 10 and exponents up to 400 | a sieve that misses real solutions in the a-large world | 20/20 found at their exact tuple ✓ |
| **Planted 2423·2¹¹ and 2423·2¹³** (`full_planted2423_E3840`): genuine 4-run numbers (multiplier 2423), top two runs as the pairs and the rest as K | the 324 standing controls, in sieve form | both found ✓ (a + 9 = 12 and 14, both ≥ 10) |
| **2-adic switch-offs** (depth 0 and 9) | that the kill really comes from depth 10 | 29.8 M survivors at both; 0 at depth 10 ✓ |
| **Cold rerun** (fresh keys, no prefilter) | hash or prefilter artefacts | 0 ✓ |
| **Slice anchor worlds** (`E1_slices_E768`, `E1_slices_E1440`) | the slice sieve killing the 2⁸ shadow | 1 or 2 surviving pairs in each of 3 slices at both clocks ✓ |
| **R = 2 tree** (`CTRL_R2_anchor`), via 324's engine | the true n = 8 anchor | tally {allones 21, dead 22, alive 3, small 1}: the 'small' node is 2⁸ ✓ |
| **R = 3 regression** (`CTRL_R3_regress`) plus the (193, 257) relay lemma (`P0_1_relay`) | R = 3 staying closed | ghost node 1110010 killed by the relay, 0 open ✓ |
| **Base 4** | commensurability | structural (324): in base 4 every even power of 2 is a one-run number. The depth-10 lens needs the base to be a 2-adic unit, and 4 isn't, so the method has nothing to run on. It does not claim anything there ✓ |
| **nm337** | the no-materialization test | 100/100 true identities never killed; 100/100 planted mod-P consistent; 100/100 off-by-small killed ✓ |
| `blindspot_harness.py --selftest` | harness | SELFTEST PASSED ✓ |

Note: the anchor-control lines inside `raw/E1_slices_E1536/2304/3072.txt` come from an earlier version that wrongly expected the 2⁸ shadow to survive in the a-large world. It can't: that is the whole point. The closure counts in those files are valid. The corrected anchor controls are in the E768 and E1440 files.

---

## Status ledger

| statement | tag |
|---|---|
| v2(3^c − 1) ladder; opposite parities dead; unequal even v2 ⇒ min = 7 | PROVED |
| mod 2¹⁶ class table (density 3·2⁻¹⁶, 21 classes) | COMPUTER-ASSISTED (exact count) |
| 3-adic root theorem: a ≡ α(a3, b3) mod 2·3^(a4−1) | PROVED; 100/100 planted |
| 2-adic twin: T ≡ γ(a3, b3, a4) mod 2^(a+7) | PROVED (3 generates the units ≡ 1, 3 mod 8; G1 gives a + 9 ≥ 1467) |
| Ghost has no solution with n ≤ 10¹⁰⁰ (two-clock floor) | COMPUTER-ASSISTED |
| Fixed slices a3 = 7..15, c1 = 1..20 close over all (a, a4, c2) at E = 768 | COMPUTER-ASSISTED |
| Cancellation shadow a4 ≡ b3, c2 ≡ −c1 survives every lens of 2-adic depth ≤ 9 | PROVED (mechanism) + MEASURED (E = 1440) |
| **Ghost has no solution at all (a ≥ 1)** | **COMPUTER-ASSISTED** (E = 3840 sieve + cold rerun) |
| **runs₁(2ⁿ) ≥ 5 for every counterexample 2ⁿ, n > 8** | **COMPUTER-ASSISTED** (324's tree + this sieve) |

## Audit 269 table

| Result | Tag | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| P0.1 parity and valuation lemma | PROVED | A | 2-adic | No |
| P0.2 3-adic root theorem | PROVED | A | 3-adic | No |
| Two-clock floor n ≤ 10¹⁰⁰ | COMPUTER-ASSISTED | D | size + both clocks | No |
| Cancellation shadow and its eviction at depth 10 | PROVED (mechanism) | A | 2-adic depth | No |
| **R = 4 ghost empty; R = 4 closed in base 3** | **COMPUTER-ASSISTED** | D | finite lenses, clock 3840, 2-adic depth 10 | No: the ghost thread closes |
| Unbounded-weight / unbounded-R 2ⁿ ∈ 𝒞₃ | OPEN | — | aperiodic | **Still the empty cell** |

## Standing benchmarks (counterexamples 2ⁿ ∈ 𝒞₃, n > 8)

| Axis | After 324 | After 337 |
|---|---|---|
| run count R | ≥ 5 outside one ghost (box to a ≈ 7·10¹⁴) | **≥ 5 (COMPUTER-ASSISTED)** |
| co-weight | ≤ D − 9 | unchanged |
| weight | ≥ 16 | unchanged |
| A_Q | ≥ 13 | unchanged |
| R = 4 ghost | OPEN | **empty**; independently, none with n ≤ 10¹⁰⁰ |

---

## Where this leaves things

324 drew the line at "local lenses provably can't help, because the residue class of 2⁸ is a true local solution." That was true for the lenses 324 had. **Your brief spotted the crack: a ≥ 1458 is not a congruence condition, it's a size condition, and the 2-adic lens can read size.** Once the lens knows 2^(a+9) is 0 mod 2¹⁰ rather than 512, the 2⁸ class stops being a local solution. Then ordinary finite lenses at clock 3840 finish the job.

I'd describe the mechanism as "G1 converts 3-adic depth into 2-adic depth." The bottom boundary a3 ≥ 7 forces a to be a multiple of 1458, so a is large. Large a means the 2-adic left side is −512 exactly, and that forbids the shadow. Both clocks pull on the same a, from opposite sides.

**Caveats, stated plainly:**
- **This is a finite computation, not a proof by pen.** The closure is COMPUTER-ASSISTED: 16 lens primes, a 2-adic lens, about 9.4·10⁹ hash lookups that cover every residue tuple (a, a3, c1, a4, c2) mod 3840, two independent runs, and controls that do find real solutions. The pen-proof skeleton is short (each lens is one line), but the "no residue survives" step is a machine count.
- **"R ≥ 5" inherits 324's reduction.** 324's R = 4 tree is itself COMPUTER-ASSISTED, with a cold rerun.

**Where this points.**
- **The same trick should hit other "2⁸-shadow" ghosts.** Any place a previous build said "the 2⁸ class is a local solution" is worth re-sieving with a depth-10 2-adic lens, whenever some 3-adic depth (like G1) forces a large. R = 5 in base 3 is the obvious next target. It will have more pairs, so more freedom, so it may need a bigger clock. But the anchor eviction is free.
- **A minimal certificate.** Which of the 16 primes are actually needed is a cheap greedy-deletion run (about 100 s per test). That would turn this into a lens list a person could check by hand in an afternoon. I didn't run it here.
- **The empty cell is unchanged.** This closes a bounded-R axis. Unbounded R is still aperiodic territory.
