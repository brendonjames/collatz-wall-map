# Build 390: the per-lap leak spectrum and the weight tax on B₃,₂

## The short version

**The vise is real, and it is tighter than the brief pitched.** On B₃,₂ you can make the cone leak per lap as small as you like. Every rational approximation 2^Kb > 3^U is realized by actual letter words (PROVED, one line). But **a closed loop costs seed weight unless its periodic point is an integer**, and that cost is linear in the number of laps. Measured in long steps bought per bit of weight, every non-integer loop pays about the same toll:

- **(8, 5)**, leak 0.0752: all **12** words (not 63; see P0) have x(W) = C/13. Every tape has one-density exactly 1/2, so the tax is 4 bits per lap and the yield is **0.5000 long steps per weight bit for every word**. PROVED (exact).
- **(27, 17)**, leak 0.0556: all 38,400 words were checked exactly. The best yield is **0.6004** (word `lLllLllSLH`, which reduces to denominator 14303, density 3529/7151). COMPUTER-ASSISTED.
- **(46, 29)** and **(65, 41)**: 200 random words each, tapes measured over 10⁶ bits. The density is 0.4987–0.5014, and the yield peaks at **0.6165**. (65, 41) is the first record whose leak (0.0165) beats B₅'s 0.0342. MEASURED.
- **Every contracting B₃,₂ word with Kb ≤ 17 (149,276 words):** the best yield is **0.8627** (`LHHHllHHl`, denominator 89, density 3/11). The only integer periodic points are **0, 1, 7, 9**. COMPUTER-ASSISTED.
- **Ceiling (PROVED):** a lap has l ≤ Kb/3 long letters, so **yield ≤ 1/(3ρ)**, where ρ is the one-density of the tape. To beat the cone saddle of 4.2553, a loop needs ρ < 0.0783. The thinnest tape anywhere in the Kb ≤ 17 census has ρ = 1/5, on denominator 31.

So shadowing any non-integer loop is **5 to 8.5 times worse** than the aperiodic stitching the cone already does. That is why B₃,₂'s records never ride a loop. E2 confirms it: the K = 25 champion repeats a contracting loop for only 16% of its letters, and never for more than 2.5 laps.

**One "actually", after the "yes".** The brief says the closer the leak gets to 0, the heavier the tax per lap. That is true, because the tax is ≈ Kb/2 and small leaks need big Kb. But the long steps per lap grow with Kb at the same rate, so **the price per long step stays flat at about 1/0.55 ≈ 1.8 weight bits**. The real vise isn't "small leak ⇒ heavy tax". It is:

- **zero tax ⟺ integer periodic point**, and
- **B₃,₂'s integer loops (S → 1, lS → 7/9) all leak ≥ 0.245.**

B₅ escapes because it has an integer loop with a tiny leak (37, at −0.0342). That is the whole difference.

Folder: `lapleak390/` (`scripts/`, `raw/`, this file).

---

## The machine, restated

B₃,₂ has four letters. Each one reads a block of low bits, multiplies by a power of 3 and adds a constant:

| letter | reads | acts on | map | factors of 3 | pure-cone slack |
|---|---|---|---|---|---|
| H | 1 bit | y even | y/2 | 0 | −1 |
| S | 2 bits | y ≡ 1 mod 4 | (3y+1)/4 | 1 | −0.4150 |
| L | 3 bits | y ≡ 3 mod 8 | (9y+5)/8 | 2 | +0.1699 |
| L′ (`l`) | 3 bits | y ≡ 7 mod 8 | (9y+9)/8 | 2 | +0.1699 |

A word W composes to y = (3^U·X + C_W)/2^Kb, with Kb = h + 2s + 3l and U = s + 2l. **The pure-cone leak per lap** is Kb − U·log₂3. It is positive exactly when 2^Kb > 3^U, and then the loop contracts.

**The periodic point.** A contracting loop has exactly one 2-adic point that follows W forever: x(W) = C_W/D, with D = 2^Kb − 3^U. (It is the fixed point of the inverse branch x ↦ (2^Kb·x − C)/3^U, which is a 2-adic contraction.) Any integer seed X that follows W for R laps must agree with x(W) on its low R·Kb bits. So **the seed's weight is at least the weight of the low R·Kb bits of x(W)'s tape.**

---

## P0. Premise checks (`scripts/p0_390.py`, `raw/P0.txt`)

### P0.1 Realizability (PROVED)

A nonempty word with given (Kb, U) exists **iff 3U ≤ 2Kb**.

*Proof.* Pick l and set s = U − 2l, h = Kb − 2s − 3l = Kb − 2U + l. We need 0 ≤ s and 0 ≤ h, which means max(0, 2U − Kb) ≤ l ≤ ⌊U/2⌋. That range is nonempty iff 2U − Kb ≤ ⌊U/2⌋, which is 3U ≤ 2Kb (for odd U the bound tightens to 3U + 1 ≤ 2Kb, the same thing since 3U is odd and 2Kb is even). ∎

**Every contracting pair is realizable.** 3^U < 2^Kb gives U < Kb/log₂3 < 2Kb/3, because log₂3 > 3/2 (i.e. 9 > 8). So the brief's one-liner holds. Checked by brute force for Kb ≤ 120 (0 mismatches) and the implication for Kb ≤ 2000 (0 violations).

### P0.2 Record-small leaks, Kb ≤ 500 (exact signs, values to 20 digits)

| Kb | U | leak (bits/lap) | D = 2^Kb − 3^U | factorization | ord_D(2) | (h, s, l): words |
|---|---|---|---|---|---|---|
| 2 | 1 | 0.41504 | 1 | — | 1 | (0,1,0): 1 |
| 5 | 3 | 0.24511 | 5 | 5 | 4 | (0,1,1): 4 |
| **8** | **5** | **0.075187** | **13** | 13 | 12 | **(0,1,2): 12** |
| **27** | **17** | **0.055637** | **5,077,565** | 5·71·14303 | 1,001,140 | (0,3,7): 15,360; (1,1,8): 23,040 |
| 46 | 29 | 0.036087 | 1,738,366,812,781 | 39409·44110909 | 3.62·10¹⁰ | three triples, 136,757,248 words |
| **65** | **41** | **0.016537** | 420,491,770,248,316,829 | 19·29·17021·44835377399 | 3.43·10¹⁵ | four triples, 5.2·10¹¹ words |
| 149 | 94 | 0.013525 | 6.66·10⁴² | 7³·30809·… | | |
| 233 | 147 | 0.010512 | | | | |
| 317 | 200 | 0.0075 | | | | |
| 401 | 253 | 0.0044873 | | | | |
| 485 | 306 | 0.0014748 | | | | |

The full rows, with every triple and word count, are in `raw/P0.txt`.

**Corrections to the brief, all minor:**
- **(8, 5) has only one triple, (0, 1, 2), so 12 words, not 63.** The other triples named in the brief need 10 bits or more: (1, 3, 1) reads 1 + 6 + 3 = 10.
- D(27, 17) = 5,077,565 (the brief has 5,077,589), and its leak is 0.055637.
- D(46, 29) = 1,738,366,812,781.
- **(84, 53) is on the wrong side:** 3^53 − 2^84 = 40,432,553,845,953,101,497,907 > 0, so that pair expands instead of contracting. The brief flagged this itself. The records from above are (65, 41), (149, 94), (233, 147), (317, 200), (401, 253) and (485, 306).
- The first record below B₅'s leak log₂(128/125) = 0.034216 is **(65, 41)**.

So yes: Δ_lap → 0⁺ along these records, and every record is realizable.

---

## E1. The weight-tax lemma and the loop census

### The tape of a rational, built from scratch (PROVED)

Let x = a/Dr in lowest terms, with Dr odd and > 1. To read its binary tape 2-adically, peel bits one at a time: bit = x mod 2, then x ← (x − bit)/2. Each step keeps the denominator Dr. After a short preperiod (about log₂ x bits) the numerator falls into the window −Dr < k < 0, and it stays there. Write k = r − Dr with 0 < r < Dr. Then:

- **The next bit is 1 exactly when r is even.** That is because Dr is odd, so k and r have opposite parity.
- The next r is r·2⁻¹ mod Dr. So r runs over the coset a·⟨2⟩ of (ℤ/Dr)ˣ, and the period is π = ord_Dr(2).

So **the one-density of the tape is ρ = #{even r in the coset of a} / π**. This is an exact rational, and it gives a very cheap exact computation.

**Lemma (PROVED).** Take x = a/Dr > 0 with Dr > 1. Its tape is eventually periodic and is neither eventually all 0s (that would make x a nonnegative integer) nor eventually all 1s (that would make x a negative integer). So every period holds **at least one 1 and at least one 0**, i.e. 1/π ≤ ρ ≤ 1 − 1/π.

**Corollary (PROVED).** Any X that follows W for R laps has weight ≥ ⌊(R·Kb − pre)/π⌋, and asymptotically weight ≈ ρ·Kb·R. If x(W) is an integer, its tape ends in 0^∞, and R laps cost O(1) weight for every R.

**With a prefix U₀ (PROVED, with a correction).** If X follows U₀·W^R, then X agrees on K₀ + R·Kb bits with x′ = (2^{K₀}x − C₀)/3^{U₀}, the U₀-preimage of x(W). If x′ were an integer, x = T_{U₀}(x′) would be one as well, because each letter maps integers in its class to integers. So x′ is also a non-integer rational with odd denominator, and its tape has a positive density ρ′. **The tax stays linear in R**, with slope ρ′·Kb. The brief's "−O(|U₀| + π)" is an additive constant. The honest form is "same linear law, with the preimage's density". For the census below that density is ρ itself.

Brute check (`raw/CTRL.txt` C6). For every contracting word with Kb ≤ 10 and R ≤ 6, 6,816 pairs in all:
- the real map follows W^R from x(W) mod 2^{R·Kb};
- the bound ⌊(R·Kb − pre)/π⌋ is never violated.

### The census (`scripts/e1_390.py`, `scripts/loops390.py`, `raw/E1_census.txt`, `raw/E1_census_K17.txt`)

**Yield** = long letters per lap ÷ (ρ·Kb), i.e. long steps bought per bit of seed weight when the loop is shadowed for R → ∞ laps.

**(8, 5): all 12 words, exact.**
- D = 13 is prime and 2 is a primitive root mod 13. So every coset is the whole unit group, and every tape has ρ = 6/12 = 1/2.
- The tax is 4 bits per lap and the yield is **exactly 1/2 for all 12 words**. That is 8.51× below the cone saddle 4.2553.
- x(W) ranges over 319/13 … 693/13.
- Real-map check: each word was shadowed for 12 laps from x(W) mod 2⁹⁶ (+2⁹⁹). Letters = W¹² in all 12 cases, at a measured weight of 4.0–4.33 per lap.

**(27, 17): all 38,400 words, exact.** No x(W) is an integer. The reduced denominators split into 8 (Dr, ρ) classes:

| Dr | ρ | words |
|---|---|---|
| 14303 | 3529/7151, 3622/7151 | 60, 60 |
| 71515 | 14209/28604, 14395/28604 | 180, 210 |
| 1015513 | 125096/250285, 125189/250285 | 3620, 3980 |
| 5077565 | 500477/1001140, 500663/1001140 | the rest |

**Best yield 0.6004** (`lLllLllSLH`: l = 8, gcd(C, D) = 355, Dr = 14303, ρ = 3529/7151, tax 13.32 bits/lap). The worst is 0.5119. The ratio to the saddle is 7.09×. The real map follows 8 laps from the tape (weight 13.5 per lap).

**(46, 29) and (65, 41): sampled** (`scripts/e1b_390.py`, `raw/E1_sampled.txt`, 200 uniform random words each, ρ measured over 10⁶ tape bits):

| (Kb, U) | ρ min / mean / max | yield min / mean / max | ceiling at ρ = ½: l_max/(Kb/2) |
|---|---|---|---|
| (27, 17) | 0.49349 / 0.49997 / 0.50651 (matches the exact classes 3529/7151 … 3622/7151) | 0.5183 / 0.5619 / 0.5929 | 0.5926 |
| (46, 29) | 0.49867 / 0.50002 / 0.50103 | 0.5209 / 0.5680 / 0.6100 | 0.6087 |
| (65, 41) | 0.49894 / 0.50000 / 0.50139 | 0.5216 / 0.5700 / 0.6165 | 0.6154 |

**Every contracting word with Kb ≤ 17, exact** (149,276 words, `raw/E1_census_K17.txt`). The best yield per (Kb, U), top of the list:

| (Kb, U) | best word | Dr | ρ | yield |
|---|---|---|---|---|
| (17, 8) | `LHHHllHHl` | 89 | 3/11 | **0.8627** |
| (12, 6) | `LlHHlH` | 3367 | 11/36 | 0.8182 |
| (13, 8) | `LHLLl` | 1631 | 35/87 | 0.7648 |
| (4, 2), (8, 4), (16, 8) | `LH`, `LHLH`, `lLlHHLHH` | 7 | 1/3 | 0.7500 |

- **Thinnest tape anywhere: ρ = 1/5**, at Dr = 31 = 2⁵ − 1, word `SHHSLHlH` at (14, 6). That is the sparse-coset effect: a denominator of the form 2^k − 1 can give density 1/k. But such words carry few long letters per bit, and the yield is only 0.714.
- **Integer periodic points, all Kb ≤ 17: {0, 1, 7, 9}** (`raw/E1_integer_loops_K17.txt`). These are the empty H-loop, S → 1, and the {7, 9} pair lS/Sl. **No other zero-tax loop exists in this range.**

### The ceiling (PROVED) and what it would take to break it

Every lap has 3l ≤ Kb, so **yield = l/(ρKb) ≤ 1/(3ρ)**. To beat 4.2553 a loop needs ρ < 0.0783, so its tape must be thinner than 1 one in 12.8 bits. That requires a denominator Dr with a coset that is almost all odd residues. The 2^k − 1 family does this (density 1/k), so it is not impossible in principle. But the loop's own D = 2^Kb − 3^U would have to hide a large factor 2^k − 1 (k ≥ 13), and the census shows nothing below 1/5. **Whether any B₃,₂ loop has ρ < 0.0783 is OPEN.** It is a clean target: "D = 2^Kb − 3^U divisible by a big 2^k − 1, with C_W landing in the sparse coset".

---

## E2. Anatomy of 358's champions (`scripts/e2_390.py`, `raw/E2_anatomy.txt`)

I scanned each record word for stretches that repeat a **contracting** loop (2^Kb > P^U, period ≤ 12 letters, at least 2 full laps, not pure H):

| word | letters / long | covered by repeated contracting loops | what the loops are |
|---|---|---|---|
| B₃,₂ K = 25, long-step record | 94 / 72 | **15 letters (16%)**, 4 stretches, all ≤ 2.5 laps | `lS` ×2.5 (x = 7), `SLL` ×2 (x = 421/13, ρ = ½), `S` ×2 twice (x = 1) |
| B₃,₂ K = 25, most-binges record | 75 / 56 | 29 letters (39%), 5 stretches, ≤ 2.5 laps | `LHLL` (353/59), `SL` (29/5), `lS` (7), `LSl` (495/13), `Sl` (9) |
| B₅ K = 4 record | 77 / 59 | **74 letters (96%)** | `LLHl` ×18.5, x = **47** (the 37-cycle, read from 47) |
| B₅ K = 13, long-step record | 302 / 229 | 32 letters (11%), 6 stretches ≤ 2 laps; **0 laps of the 4-cycles** | `lHl` (39/7), `lLH` (19/7), `LLHL` (77/3), `HL` (2/3) |
| B₅ K = 13, most-binges record | 269 / 204 | 116 letters (43%) | **15 laps of `lLLH` (37) at the start**, 2 laps of `LLlH` (31), `lH` (1) |

**Reading it:**
- **B₃,₂'s champion is essentially aperiodic.** It never repeats a loop for more than 2.5 laps. Two of its four repeats are the integer loops ({7, 9} and {1}), and those cost 0 weight but bleed 0.245–0.415 slack per lap. One is an (8, 5) loop (2 laps, which costs ~8 weight bits for 4 long steps, yield ½). There are 0 occurrences of two consecutive full laps of LLS/LlS/lLS/llS anywhere.
- **B₅ is not one story either.** The weight-4 record and the K = 13 most-binges record are 37-cycle shadows (18 and 15 laps). But the K = 13 long-step record has **no** 4-cycle laps at all. By weight 13 there is enough budget that aperiodic stitching at B₅'s saddle (28.4 long steps per bit) beats parking on the cycle: one lap there buys 3 long steps for 0.034 bits of slack, and the cone already earns slack at 0.32 bits per long letter. So the cycle is the cheapest trick at tiny weight, and a starter move at large weight. **The brief's guess that the K = 13 champion "still spends long stretches shadowing" is wrong for the long-step record and right for the binge record.**

---

## Controls (`scripts/ctrl390.py`, `raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`)

| control | expected | observed |
|---|---|---|
| **B₅ 37-cycle** | integer periodic point, zero tax | x(`lLLH`) = 111/3 = **37**. The rotations give 47, 59 and 74 (x(`HlLL`) = 74 = 2·37, because the lap starting on H must start at an even point). The least seed of (HlLL)^R is 74, weight 3, for R = 1, 5, 18, 50, 200, and the real map follows every time. The 358 weight-4 record ends with 0.99 bits of slack: in the cone. |
| **B₃,₂ {7, 9}** | zero tax, leak 0.2451 | x(lS) = 7 and x(Sl) = 9. The least seed of (lS)^R is 7 for R = 1, 10, 100. R laps need 0.2451·R bits of banked slack, which costs 5.88 long letters per bit. |
| **5x+1 cycles 13, 17** | integer, D = 3 | patterns oooeeee and ooeeoee, D = 2⁷ − 5³ = 3, C/D = 13 and 17, lap slack −0.0342 |
| **3x+1 ghosts 76/5 (5, 3), 251/13 (8, 5)** | rational cycle points, density ½ | both appear among the exact cycle points (10 and 56 of them). Orbit of 76/5: 76/5 → 38/5 → 19/5 → 31/5 → 49/5 → back. ρ = 1/2 for both, so the tax is 5/2 and 4 bits per lap. B₃,₂'s (8, 5) words built from H, S, L only (LLS, LSL, SLL) are 3x+1 cycle points too. Words with L′ = (9y+9)/8 are not, since L′ is not a 3x+1 composite. |
| **Negative ghosts −5 = x(L), −9 = x(l)** | expanding laps, tape → 1^∞ | 2³ − 3² = −1; 239 of 240 tape bits are 1, so ≈ 3 weight bits per 3-bit lap |
| **Tax lemma brute check** | no violation | 6,816 (word, R) pairs, 0 violations, real map = W^R in every case |
| `blindspot_harness.py --selftest` | pass | **SELFTEST PASSED** |

---

## Status ledger

| claim | tag | bucket |
|---|---|---|
| (Kb, U) realizable ⟺ 3U ≤ 2Kb; every contracting pair is realizable | PROVED | A |
| Leak records Kb ≤ 500; (84, 53) is expanding; (65, 41) is the first below B₅'s leak | PROVED (exact integer signs) | A |
| Tape density formula ρ = #even r in a⟨2⟩ / ord; ≥ 1 one and 1 zero per period for non-integer x > 0 | PROVED | A |
| Shadow tax is linear in laps (with or without a prefix); zero ⟺ integer periodic point | PROVED | A |
| (8, 5): 12 words, all ρ = ½, yield ½ | PROVED (exact) | A |
| (27, 17): 38,400 words, max yield 0.6004 | COMPUTER-ASSISTED | B |
| Kb ≤ 17: 149,276 words, max yield 0.8627, min ρ = 1/5; integer loops only {0, 1, 7, 9} | COMPUTER-ASSISTED | B |
| (46, 29), (65, 41): ρ ≈ ½, yield ≤ 0.62 | MEASURED | C |
| Yield ≤ 1/(3ρ) | PROVED | A |
| No B₃,₂ loop has ρ < 0.0783 (needed to beat 4.2553) | OPEN (none for Kb ≤ 17) | — |
| B₃,₂ K = 25 champion is ≥ 84% loop-free; B₅ K = 13 long-step champion has 0 cycle laps | COMPUTER-ASSISTED (exact scan) | D |

## Audit 269 table (Build 390)

| bucket | this build |
|---|---|
| A local / meta | the tape-density formula, the tax lemma, realizability and the yield ceiling: all exact, all small |
| B heights / size | the exhaustive censuses at (8, 5), (27, 17) and Kb ≤ 17 |
| C statistics | the sampled ρ ≈ ½ at (46, 29) and (65, 41) |
| D finite window | E2's scan of the 358 champions |
| Closure axis | shadowing non-integer loops is closed as a runaway mechanism *at this yield* (≤ 0.87 ≪ 4.26); integer loops are closed by leak (≥ 0.245) |
| Empty cell | **a loop with a sparse tape**: ρ < 0.078, i.e. a big 2^k − 1 inside 2^Kb − 3^U with the loop's constant landing in its sparse coset. Nobody has looked for one. |

## Standing benchmarks after 390

| benchmark | value |
|---|---|
| Best non-integer loop yield, B₃,₂, Kb ≤ 17 | 0.8627 long steps per weight bit (`LHHHllHHl`) |
| Best at (27, 17) | 0.6004 |
| Thinnest loop tape found | ρ = 1/5 (Dr = 31) |
| Cone saddle to beat | 4.2553 (358) |
| B₃,₂ integer periodic points, Kb ≤ 17 | {0, 1, 7, 9} |
| First leak record below B₅'s 0.0342 | (65, 41), 0.016537 |

## What I'd weld next

1. **Hunt the sparse coset.** Look for (Kb, U) where 2^Kb − 3^U has a factor 2^k − 1 (or a divisor whose ⟨2⟩-cosets include an almost-all-odd one), then check whether any word's C_W lands there. This is the only door left for a loop to beat the cone saddle. It is a finite, exact search per Kb.
2. **Mix loops with stitching.** The cone saddle charges about 0.235 weight per long step, and loops charge about 1.8. A hybrid word that uses a loop only as a *slack bank* (the B₅ trick at low weight) is never worth it on B₃,₂ at these prices. But a coin model with a "loop letter" added would put an exact number on that.
3. **Exploit the B₅ crossover.** Find the weight where B₅'s long-step records stop parking on the 37-cycle. That is between K = 4 and K = 13, and the K = 13 binge record still parks. That weight is where "integer loop + tiny leak" stops being the best trick.

## Files

- Scripts:
  - `scripts/p0_390.py`: realizability and leak records.
  - `scripts/loops390.py`: periodic points, tapes and exact coset densities.
  - `scripts/e1_390.py`: exact censuses.
  - `scripts/e1b_390.py`: sampled big loops.
  - `scripts/e2_390.py`: champion anatomy.
  - `scripts/ctrl390.py`: controls.
- Raw outputs:
  - `raw/P0.txt`;
  - `raw/E1_census.txt` (Kb ≤ 12) and `raw/E1_census_K17.txt`;
  - `raw/E1_integer_loops.txt` and `raw/E1_integer_loops_K17.txt`;
  - `raw/E1_sampled.txt`, `raw/E2_anatomy.txt`;
  - `raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`.
