# Build 389: evicting the two digit-2 ghosts at weight 8 (and closing weight 11 on the way)

## The short version

- **Weight 11 is closed for every exponent pair. COMPUTER-ASSISTED.** No 2^i + 2^j has ternary digit sum 11.
  - Odd weight forces i = 0 (318, PROVED).
  - The exact census covers j ≤ 600.
  - The 357 engine, extended to w = 11 with the cold9 chain, empties every main class at level 8 (11.2 s) and every tail class at level 5 (434.5 s). That covers all j ≥ 9.
  - Four planted weight-11 solutions, with exponents up to 1.2·10^7, survive all 9 levels.
- **Weight 8 at small i is closed: i = 1, 2, 3, 4, 5 have no solution for any j. COMPUTER-ASSISTED.**
  - i = 0 is impossible by parity.
  - i = 1, 2, 4, 5 die in a fixed-i rerun of the engine.
  - i = 3 leaves 4 relaxed states, and the new split sieve kills all of them (24 splits, 0 alive).
- **The ghosts are evicted, but their lifted twins are not.** Weight 8 stays **OPEN**, and the blockage now has an exact shape.
  - The brief's move works on the ghost itself. Once the engine is forced to treat each free exponent as either *exact* (it equals its residue) or *lifted* (residue + L·t, with t ≥ 1), distinctness bans the two exact 15s (and the two exact 13s). The ghost dies in every split where it would need the repeat.
  - What does not die is a **lifted twin**: a copy y = r + L·t with t ≡ 0 mod every period on the board. That copy is congruent to the ghost modulo everything we can test, so no congruence can tell them apart.
  - **683 family, class mode (i ≥ 18).** Every split with 1, 2 or 3 lifted copies is dead (22 of 22 per class, both classes). That needed 65537: its 3-clock is 2^16, so it reads bit 6 of t. Without it, the 1-copy split survives with t = 192.
  - **683 family at i = 15 exactly, and the whole 65 family.** Twins with t = 0 survive from one lifted copy upward. Separating them needs a prime whose 3-clock is divisible by 2^22 (2^24 for 683 at i = 15) and whose 2-clock still fits the board. There is no such prime below 10^13 (exhaustive C scan).
  - **i = 6, 7, 8.** Only splits with ≥ 4 lifted copies survive. These are genuine alive splits at |Y| = 4, plus untested CAP splits at |Y| ≥ 5.
- **The controls behaved.**
  - Ghost survival: with distinctness off, the split with no lifted copies is ALIVE at the ghost's own (m, i). With it on, that split does not exist.
  - Planted solutions: 4 at weight 8 (split sieve) and 4 at weight 11 (engine) all survive.
  - The base-4 run refuses, the harness selftest passed, and the name scan is clean.

Folder: `twobit8_389/`.
- Engine: `scripts/tb389.py` (357's engine plus a fixed-i mode), driven by `scripts/run389.py`.
- Split sieve: `scripts/splitsieve389.py`, with plants from `scripts/plant389.py`.
- P0: `scripts/p0_389.py` and `scripts/dump389.py`.
- Weight-11 plants: `scripts/ctrl389.py`.
- Prime hunts: `scripts/psearch*.c`.
- All outputs are in `raw/`.

---

## P0. Premise checks (`raw/P0.txt`, `raw/P0_w8_level7_states.json`)

**P0.1 census (exact integers, 0 ≤ i < j ≤ 600, S₃ ≤ 11).**
- Only weights 1, 2 and 4 have true values: {3, 9}, {10, 12, 36} and {40, 768, 1056, 2304}.
- S₃ = 8 occurs at 41 pairs, and every one of them has a digit 2. That list is the full ghost roster up to j = 600. (15, 26) and (23, 29) are the last two, and they are the two families the engine keeps.
- S₃ = 11 occurs only at i = 0, j ∈ {12, 14, 23, 24, 25}, all with a digit 2.
- So weights 8 and 11 have no true value with j ≤ 600.

**The two ghost identities hold as exact integers:**
- 2^23 + 2^29 = 65·2^23 = 1 + 3^4 + 3^5 + 3^6 + **2·3^15** + 3^17 + 3^18. That is i = 23, m = 6, and in the class picture m ≡ ±6.
- 2^15 + 2^26 = 3·683·2^15, with 683·2^15 = 1 + 3^5 + 3^6 + 3^10 + **2·3^13** + 3^14 + 3^15. That is i = 15, m = 11, a1 = 1.

**P0.2: the 357 engine still produces exactly 4 weight-8 main states at level 7** (L = 31104, N = 9, 33 s). The classes are the brief's four:

| class (a1, m mod 31104) | exact low E | i | free residues | family |
|---|---|---|---|---|
| (0, 6) | {4} | 23 | 5, 6, 15, 15, 17, 18 | 65 |
| (0, 31098) | {4} | 29 | same | 65 (mirror) |
| (1, 11) | — | 15 | 5, 6, 10, 13, 13, 14, 15 | 683 |
| (1, 31093) | — | 26 | same | 683 (mirror) |

The repeated residue (15, 15 or 13, 13) is the ghost's digit 2, carried into the relaxed picture.

**P0.3 parity pins (PROVED).** Modulo 8, 3^a is 1 when a is even and 3 when a is odd. So eight powers with o odd exponents sum to 8 + 2o ≡ 2o mod 8. On the left, 2^i + 2^j mod 8 is 0 when i ≥ 3, 2 or 6 when i = 1, and 4 when i = 2. That gives:
- o ∈ {3, 7} is impossible. The only way to make 6 mod 8 is 2 + 4, and that pair is far below the 3280 minimum.
- o ∈ {1, 5} forces i = 1.
- o ∈ {2, 6} forces i = 2.
- o ∈ {0, 4, 8} forces i ≥ 3.
- i = 0 is impossible, because an even count of odd terms gives an even sum.

---

## E1.1 Fixed-i closure (`raw/E1_fixi_*.txt`, `raw/E1_ssfix_*.txt`)

357's engine only proves things for i ≥ N, where N is the 2-adic depth. For small i I added a **fixed-i mode** to the engine (`tb389.py`). In this mode i = I0 is a number, not a class:
- the leaf filter reads the ternary digits of Q·2^{I0} mod 243;
- each prime's target becomes Q·2^{I0} − 1 − T;
- the 2-adic test becomes 3^{−a1}·2^{I0} ≡ 1 + T mod 2^N. That test is valid once m ≥ N, which the census covers below.

| i | engine (main + tail) | split sieve on what is left | status |
|---|---|---|---|
| 0 | — | — | impossible (parity, PROVED) |
| 1 | 0 survivors at level 8 (N = 10) | — | **closed** |
| 2 | 0 at level 7 | — | **closed** |
| 3 | 4 survivors at level 9 (the 683 shape scaled by 2^3) | 24 splits, **0 alive** | **closed** |
| 4 | 0 at level 5 | — | **closed** |
| 5 | 0 at level 9 | — | **closed** |
| 6 | 16 survivors at level 9 | 48 splits: 1 alive at \|Y\| = 4, 38 CAP at \|Y\| ≥ 5 | open (≥ 4 lifts) |
| 7 | 4 survivors | 20 splits: 4 alive at \|Y\| = 4, 4 CAP at \|Y\| = 5 | open (≥ 4 lifts) |
| 8 | 10 survivors | 36 splits: 5 alive at \|Y\| = 4, 18 CAP | open (≥ 4 lifts) |
| 9..300 | 357 level 7 leaves only the i-classes of 15, 23, 26, 29 (i pinned mod 1458) | see E1.2 | — |

"CAP" means the meet-in-the-middle table for that split would have more than 6·10^7 rows, so it was **not tested**. It is counted as alive, which is the conservative choice.

---

## E1.2 The split sieve: exact versus lifted (`scripts/splitsieve389.py`, `raw/E1_ss683_S9.txt`, `raw/E1_ss65_S9.txt`, `raw/E1_ssfix_15.txt`)

### The idea, built from scratch

The relaxed engine sees each free exponent only through its residue r mod L. The ghost survives because the relaxation lets two exponents share a residue, so "3^15 twice" fits. The real problem forbids an exact repeat, and that leaves only two honest options for each residue slot:
- **EXACT:** the exponent is r itself (r < L). Then its power of 3 is a known integer.
- **LIFTED:** the exponent is r + L·t with t ≥ 1. Then its power of 3 is a free variable, and we only know it through the clock of each prime.

Distinctness now has teeth. Two equal residues cannot both be exact, and a residue below 5 has to be lifted because the leaf already handles those exactly. For each split (X exact, Y lifted), the equation becomes

  (1 + 2^m)·2^i = 3^{a1}·(A + Σ_{y∈Y} 3^y), with A = 1 + Σ_{E ∪ X} 3^x a fixed integer.

The sieve runs over the lifted slots' t-residues mod T = 2^S·3. Each prime turns "Σ_Y 3^y ≡ target" into a table lookup, and a meet-in-the-middle matches the two halves of Y. The 2-adic test is taken mod 2^{S + v₂(L) + 2}, which is the depth where t mod 2^S is fully visible.

The globals are handled as follows:
- m is enumerated mod 2^9·3^{6+a1};
- i is pinned mod 2·3^6 by the 3-adic discrete log of A/Q mod 3^7, then checked against the state's own i mod 486;
- the low bits of i are enumerated.

The prime board is (p, 2-clock, 3-clock, t-period):
- 257 (16, 256, 2) and 65537 (32, 65536, 512);
- 1459 (486, 1458, 3) and 2917 (972, 1458, 3);
- 746497 (7776, 23328, 3) and 5038849 (10368, 11664, 3);
- 139969 (5832, 972, 1), 18433 (2304, 4608, 4) and 1492993 (124416, 746496, 24).

### What died (COMPUTER-ASSISTED, class mode, valid for i ≥ 18)

**683 family, both mirror classes.** Every split with 1, 2 or 3 lifted copies is dead: 22 of 22 per class. In particular the ghost's own repair is dead. That repair keeps one 13 exact and lifts the other to 13 + 31104·t.
- The S = 7 run (no 65537, t mod 384) kept that 1-copy split alive with t = 192.
- At S = 9, with 65537 on the board, it is dead. The deciding information sits in t's low 9 bits (the surviving t = 192 = 3·2^6 at S = 7), and 65537 is the only prime on the board whose 3-clock (2^16) gives a t-period as long as 512 = 2^9, so it is what reads them.

So for every i ≥ 18 in the 683 family, any solution must lift **at least 4** of its seven free exponents. Ten |Y| = 4 splits per class are genuinely alive, and the |Y| ≥ 5 splits hit CAP.

### What did not die, and why it cannot by congruence

**The 65 family (both classes, i ≥ 18).** The split with one lifted copy is ALIVE, and the sample is t = (0,):
- (0, 31098): 32 splits, 9 alive. By |Y|: 1: 1/1, 2: 3/5, 3: 3/10, 4: 1/10, 5: 1/5 (that one is CAP), 6: 0/1.
- (0, 6): the identical pattern, 32 splits and 9 alive with the same |Y| profile (`raw/E1_ss65_S9.txt`, 18 alive in total).
- Every alive split keeps 5 and 6 exact, and its sample is t ≡ 0. Any split that lifts 5 or 6 dies.

**683 at i = 15 exactly (fixed mode).** 64 splits, 48 alive. By |Y|: 1: 1/1, 2: 5/6, 3: 10/15, 4: 10/20, and |Y| ≥ 5 is CAP. The samples are again t ≡ 0.

**The lifted-twin mechanism (PROVED as a statement about congruences).** Take the ghost and lift one of its repeated copies by y = r + L·t, with t a multiple of every t-period on the board. Mod every prime on the board, 3^y ≡ 3^r, because the prime's 3-clock divides L·t. Mod 2^K, 3^y − 3^r = 3^r(3^{Lt} − 1), and its 2-adic valuation is v₂(L·t) + 2, so it is invisible below that depth.

So the twin passes every test the board can run, while it is a *different integer equation*: it does not inherit the ghost's digit 2, because the two copies are now distinct exponents. To refute it, a test has to read the twin at the bit where it really differs from the ghost:
- **65 family:** the ghost's 2-adic valuation is 23. A twin that matches 2^i + 2^j at i ≥ 18 must have v₂(L·t) + 2 ≈ 23, so t's bit 14 (v₂(L) = 7) carries the information. Reading it needs a prime with 2^22 | (3-clock) and a 2-clock that fits the board.
- **683 at i = 15:** the same story one notch deeper. The twin must satisfy 3·(twin difference) = 2^{m+15} − 2^26, so v₂(L·t) + 2 = 26, t's bit 17 carries the information, and reading it needs 2^24 | (3-clock).
- **683 at i ≥ 18:** here i is free, and the 2-adic test plus 65537 jointly pin the twin's t mod 512. Every 1- to 3-copy twin lands on a residue that some prime on the board refuses. That is why that family fell and the others did not.

**Prime hunt (exhaustive, C):**
- Primes p < 10^12 with 2^14 | p − 1 and a 2-clock that fits the board: only 65537.
- Primes p < 10^13 with 2^22 | p − 1 and a smooth 2-clock: **none** (so 2^24 is out too).
- Primes below 4·10^11 with 3-clock | 31104 and a smooth 2-clock: only 139969 (2-clock 5832 = 2^3·3^6, 3-clock 972).
- Coset primes (with 2^m exact) only bite for a fixed m: 282429005041 (3-clock 72) and 150094634909578633 (3-clock 108). With m running over a class, the cofactor cosets wash them out.

**One more twin wall.** With k lifted copies, the 2-adic twin family has k − 1 free directions. So even a lucky 2^22 prime kills only finitely many directions, and a finite prime board cannot close k ≥ 4 by congruence alone. This is a structural limit of the method, and the exact shape of the open part of weight 8.

---

## E2. Weight 11 (`raw/E2_w11_main.txt`, `raw/E2_w11_tail.txt`, `raw/CTRL_plant_w11.txt`)

Odd weight forces i = 0, so the equation is Q = 1 + Σ_{10} 3^x with Q = (1 + 2^j)/3^{a1}. Ten free exponents chase one number. The engine runs at w = 11 with the cold9 chain (stage 1 at period 36, then 72, 144, 432, 864, 2592, 7776, …). It keeps the 3-adic digit filter: Q mod 243 must have only 0/1 digits where low exponents land.
- **Main (a1 < 6):** 1782 classes → 160 queries → 211 relaxed survivors at stage 1 → … → **0 survivors at level 8** (L = 62208, N = 9), 11.2 s.
- **Tail (a1 ≥ 6):** **0 survivors at level 5** (L = 2592, N = 7), 434.5 s.

The 2-adic test needs m = j ≥ N = 9. The census covers j ≤ 600 exactly, so the two ranges overlap and there is no gap. **Weight 11 is closed for all (i, j). COMPUTER-ASSISTED.**

---

## Controls (all in `raw/`)

| control | what must happen | what happened |
|---|---|---|
| Ghost survival, distinctness OFF (fixed i = 15, class (1, 11)) | the split with Y = [] is ALIVE at the ghost | **ALIVE** at m ≡ 11, i = 15; 65 of 96 splits alive (`CTRL_nodistinct.txt`) |
| Ghost death, distinctness ON | the Y = [] split is banned | it is not generated; the 1-copy repair dies in class mode (E1.2) |
| Weight-8 plants (4 synthetic solutions with real lifted slots, exponents up to 5.4·10^7, 2^20 2-adic depth) | the plant's own split is ALIVE | all 4 alive at their true split (`CTRL_plants_w8.txt`) |
| Weight-11 plants (9 random exponents < 400 plus one huge exponent solved 2-adically, a1 ∈ {33, 35, 51, 53}) | present at every level 0..8 | **ALL PLANTS SURVIVE**, each the sole survivor of its class (`CTRL_plant_w11.txt`) |
| Base-4 refusal | the leaf pin cannot be formed | refused: 2 has no inverse mod 4 (`CTRL_base4.txt`) |
| Cold ordering | the w = 11 run starts at period 36 with no knowledge of the answer | the cold9 chain, no seeds (`E2_*`) |
| Harness `--selftest` | passes | **SELFTEST PASSED** (`CTRL_harness_selftest.txt`) |
| S = 7 vs S = 9 | removing 65537 should revive the 683 1-copy repair | revived at t = 192 (`E1_ss683_S7.txt`) |

One honest bug found by a control: the first weight-11 plant generator hung forever. I had given it 10 random exponents plus 1, which makes 12 terms. The parity is then wrong, so no 2-adic solution exists. Fixed to 9 + 1 = 11 terms. The generator now finds plants immediately, and all four survive.

---

## Weight table w = 1..11

| weight | solutions | status |
|---|---|---|
| 1 | {3, 9} | PROVED (318) |
| 2 | {10, 12, 36} | PROVED (320) |
| 3 | none | COMPUTER-ASSISTED (earlier builds) |
| 4 | {40, 768, 1056, 2304} | COMPUTER-ASSISTED (331 + 318) |
| 5 | none | COMPUTER-ASSISTED |
| 6 | none | COMPUTER-ASSISTED (357) |
| 7 | none | COMPUTER-ASSISTED |
| 8 | none with j ≤ 600 | **OPEN**. Closed for i ≤ 5. i = 6, 7, 8 need ≥ 4 lifted copies. The 683 family at i ≥ 18 needs ≥ 4 lifted copies. The 65 family and 683 at i = 15 are held up by t ≡ 0 lifted twins that no prime below 10^13 can see |
| 9 | none | COMPUTER-ASSISTED (357) |
| 10 | none with j ≤ 600 | untested beyond the census |
| 11 | none | **COMPUTER-ASSISTED (this build)** |

---

## Status ledger

| claim | tag | bucket |
|---|---|---|
| Census: no weight-8 or weight-11 value with j ≤ 600; the two ghost identities | PROVED (exact integers) | D |
| Parity pins for weight 8 | PROVED | A |
| 357 engine at level 7 leaves exactly the 4 ghost classes | COMPUTER-ASSISTED (reproduced) | B |
| Weight 8, i = 1..5 closed for all j | COMPUTER-ASSISTED | B |
| 683 family, i ≥ 18: ≤ 3 lifted copies impossible | COMPUTER-ASSISTED | B |
| Lifted twins with t ≡ 0 are invisible to any board of fixed clocks | PROVED | A (meta) |
| No prime < 10^13 with 2^22 \| p − 1 and a smooth 2-clock | COMPUTER-ASSISTED | B |
| Weight 11 closed for all (i, j) | COMPUTER-ASSISTED | B + D |
| Weight 8 overall | OPEN | — |
| A finite prime board cannot close k ≥ 4 lifted copies | HEURISTIC (dimension count) | A |

## Audit 269 table (Build 389)

| bucket | what lives here | this build |
|---|---|---|
| A local / meta | the method's own limits | the lifted-twin invisibility (PROVED) and the k − 1 dimension count (HEURISTIC) say *why* weight 8 resists: congruences cannot separate a twin from a ghost |
| B heights / size | exponent ranges handled by the engine | i ≤ 5 closed; weight 11 closed for j ≥ 9; 683 family limited to ≥ 4 lifts |
| C statistics | — | nothing statistical here; every kill is exact |
| D finite window | the census | j ≤ 600 for both weights; it overlaps the engine's j ≥ 9 / i ≥ N |
| Closure axis | — | weight 11 closes; weight 8 does not |
| Empty cell | what nobody has tried | a **non-congruence** test: a size or growth argument that sees a twin's huge exponent directly |

## Standing benchmarks after 389

| benchmark | value |
|---|---|
| Weights closed for every exponent pair | 1–7, 9, **11** |
| Weight 8 | open; ghosts evicted; twins at ≥ 1 lifted copy (65, 683@15), ≥ 4 (683@i ≥ 18, i = 6..8) |
| Finest 3-clock 2-power on the board | 2^16 (65537); needed: 2^22 |
| Engine speed, weight 11 | main 11.2 s, tail 434.5 s (Python + numpy) |

## What I'd weld next

1. **A size weapon for single-lift twins.** A twin with one lifted copy is V = (ghost integer) + 3^r(3^{Lt} − 1) with L·t ≥ 31104·1536. That is a number whose binary expansion must have exactly two 1s, sitting right next to a huge power of 3. Compare the ternary length of 2^j with the binary length of 3^y. Being "within two bits of a power of 3" is a very thin target, and a carry-count argument might kill |Y| = 1 and 2 outright with no prime at all.
2. **Lift the digit filter onto the twin.** In the 65 family, keep 5 and 6 exact (every alive split does). That freezes the low 20 ternary digits of the right side. Then demand that 2^i(1 + 2^m) matches them, which is a 3-adic pin on (i, m) much finer than mod 3^7. That cuts the m enumeration and may starve the twins.
3. **Build the 2^22 prime the other way round.** Instead of looking for p with 2^22 | p − 1, use a composite modulus: the product of two primes whose 3-clocks share the 2-power. Or move to a prime-power modulus 2^K directly, with K ≈ 25, and lengthen the period of the t-variable just for the lifted slots, keeping the exact slots at L = 31104.
4. **Weight 10** is the last untested even weight below 12. Run 357/389 at w = 10 to see whether it has ghosts.

## Files

- `scripts/tb389.py`, `scripts/run389.py`: the engine with fixed-i mode, and its driver.
- `scripts/dump389.py`: the level-7 state dump.
- `scripts/splitsieve389.py`: the exact/lifted split sieve.
- `scripts/plant389.py`: weight-8 plants.
- `scripts/ctrl389.py`: weight-11 plants.
- `scripts/p0_389.py`: census and pins.
- `scripts/partb389.py`: the first split-sieve prototype (c = 8).
- `scripts/psearch.c`, `psearch2.c`, `psearch3.c`: the prime hunts.
- `raw/P0.txt`, `raw/P0_w8_level7_states.json`.
- `raw/E1_fixi_{1..8}.txt` (+ .json), `raw/E1_ssfix_{3,6,7,8,15}.txt`.
- `raw/E1_ss683_S9.txt`, `raw/E1_ss683_S7.txt`, `raw/E1_ss_S7.txt`, `raw/E1_ss65_S9.txt`, `raw/pb_c8.txt`.
- `raw/E2_w11_main.txt`, `raw/E2_w11_tail.txt`.
- `raw/CTRL_plants_w8.txt` (+ .json), `raw/CTRL_plant_w11.txt`, `raw/CTRL_nodistinct.txt`, `raw/CTRL_base4.txt`, `raw/CTRL_harness_selftest.txt`.
- `raw/primes_ps*.txt`.
