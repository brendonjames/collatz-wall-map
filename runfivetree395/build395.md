# Build 395: the run-five tree in C, and the depth-11 test on the three-pair ghost

Folder: `runfivetree395/` (`scripts/`, `raw/`). Synced from `runfive363/` (engine, tree driver, ghost scripts, brute counter), `axes324/build324.md`, `cosetsieve311/raw/P0_catalog.json` and `harness294/`.

## The headline

1. **Base-3 R = 5 closes everywhere except the 1110010 ghost (COMPUTER-ASSISTED, hot configuration).** The full prefix tree with the new C lifting kernel gives allones 21, alive-and-refined 14, dead 33, ghost 1, and the all-ones fold over j mod 432 has 0 of 432 residues alive. Nothing is open except the ghost prefix `1110010` (the 2⁸ three-pair equation). The hot run takes 198 s for the whole tree, against the more than 4 minutes per node that 363's Python engine needed.
2. **Depth 11 (mod 2048) does NOT kill the ghost at E = 7680 (COMPUTER-ASSISTED witness, every lens checked with plain `pow()`).** The half-turn arrangement does die at mod 2048, exactly as 363 predicted. But the quarter-turn takes its place: a ≡ 0, c = (1920, 1920, 1920), x = (0, 1, 224) passes all 16 odd lens primes at 7680 and the new mod-2048 lens. The trick is one odd exponent in x. It flips one of the three ±512 terms, and that turns −512 + −512 + −512 into the target.
3. **The quarter-turn is immune to every 2-adic lens, at any depth (PROVED).** A v₂(c) = 7 triple can hit −512 mod 2^D for every D, with explicit solutions checked up to D = 40. No amount of 2-adic depth will ever kill it. It has to die on odd primes.
4. **Odd primes do kill the whole all-quarter-turn family, first at E = 4608 = 512·9 (COMPUTER-ASSISTED).** The killing lens is 18433, whose 3-clock has 2-part 512. Other kill clocks are 13824, 19968, 23040, 26112, 32256, 37376, 41472 and more. Whether the full three-pair ghost (every valuation pattern, not just c = E/4) dies at 4608 is **OPEN**. That is the next weld.

One correction to the brief: with 128 ‖ c, 3^c mod 257 is **−1**, not a primitive 4th root. The 3-clock mod 257 is 256, so 3^(128·odd) = (3^128)^odd = (−1)^odd = −1. So 3^c − 1 ≡ −2 mod 257, the same value a half-turn gives at a 256-clock prime. The primitive-4th-root picture would need a 3-clock of 512 at 257, and 257 only has 256. The real 512-clock lenses are rarer primes like 18433, and they are exactly what does the killing in point 4.

## P0. Premise checks

### P0.1a The mod-2048 valuation table for three pairs (PROVED, exhaustive)

The equation is Σ_{r=1..3} 3^{x_r}(3^{c_r} − 1) ≡ −512 (mod 2048), with x, c ranging over ℤ/512 (the 3-clock mod 2048 is 512). I enumerated all 512⁶ ≈ 1.8·10¹⁶ tuples through a pair-value histogram:

- **Total solutions: 21,990,232,555,520.** That is exactly 1/2048 of 2^54 multiplied by 2.5. An independent brute count (direct histogram and triple loop, `ctrl395.py`) gives the same number.
- **47 unordered valuation patterns** have solutions. They follow a ladder. Two equal low valuations cancel each other's leading bit, and a third, higher one supplies what is left. Examples: (0,0,1) with 2.2·10¹², down through (6,6,7), (7,7,7) and (7,8,8). Here 9 marks a null pair with c ≡ 0.
- **Half-turn shape (8,8,8): DEAD, 0 solutions.** With v₂(c) = 8, every pair is 3^x(3^c − 1) ≡ 1024 mod 2048, whatever x is. Three of them make 3072 ≡ 1024, which is not 1536 ≡ −512. This is 363's prediction, confirmed.
- **Quarter-turn shape (7,7,7): 536,870,912 solutions.** With v₂(c) = 7, each pair is ±512 mod 2048, so its value lies in {512, 1536}. The sign is set by (3^x mod 4) times (3^c − 1)/512 mod 4. That is why x's parity matters.

### P0.1b Lens primes at clocks 512, 1536, 2560, 3840, 7680 (COMPUTER-ASSISTED)

I took the primes p < 5·10⁷ with ord_p(3) | E and ord_p(2) | E, from gcd(3^E − 1, 2^E − 1) with trial division.

| E | 2-part | primes | top primes (3-clock 2-part = 2-part of E) |
|---|---|---|---|
| 512 | 512 | 5, 17, 257 | none (257 has 256) |
| 1536 | 512 | 5, 7, 13, 17, 97, 193, 257, 769 | none |
| 2560 | 512 | 5, 11, 17, 41, 257, 641 | none |
| 3840 | 256 | the 16 primes below | 257 |
| 7680 | 512 | **the same 16 primes as 3840** | none |

The 16 primes are 5, 7, 11, 13, 17, 31, 41, 61, 97, 193, 241, 257, 641, 769, 7681 and 15361.

So doubling 3840 to 7680 buys **no new odd lens at all**. The only new lens is the 2-adic one, mod 2048. That is why everything at 7680 rides on the 2-adic question. P0.1a and E2 show the 2-adic lens can be dodged.

### P0.2 Engine regression (COMPUTER-ASSISTED)

`r5tree395.c` with the hot configuration reproduces 324 exactly:

| R | allones | alive | dead | ghost | fold | open | time |
|---|---|---|---|---|---|---|---|
| 3 | 21 | 5 | 24 | 1 (1110010) | 0/432 | 0 | 58 s |
| 4 | 21 | 13 | 32 | 1 (1110010) | 0/432 | 0 | 75 s |

The R = 3 ghost is the one-free-pair equation 2⁹(2^a − 1) = 3^{a₃}(3^{c₁} − 1), which 324 already killed. So R = 3 has **0 open**. At R = 4 only `1110010` is open, as in 324. In both runs `recheck_bad` = 0: every survivor was independently rechecked with `powm` against every lens, without the tables.

## E1. Base-3 R = 5 prefix tree

### The C kernel

`r5tree395.c` keeps 363's meet-in-the-middle for the base level (numpy, at L₀ = 36 hot or 72 cold). After that it lifts each survivor depth first, e → e + L_{s−1}·k, through the stages. At each lift it splits the boundaries on the single most selective new lens with a coset of at most 4096, and matches the halves. Every final survivor gets a full recheck with modular powers, independent of the tables.

The brief's sizing was right in spirit. The 4+4 signed multiset base is small at L₀ = 36. The cost lives in the lifting (36 → 72 → 144 → 432 multiplies the classes by 2⁸, 2⁸ and 3⁸). That is exactly what killed the Python engine at 707k × 6561 and what the C depth-first walk handles in seconds.

### Hot (stages 36 → 72 → 144 → 432, 2⁴ lens, 7 base primes, 59-bit cap): `raw/E1_R5_hot.*`

- **Tally: allones 21, alive-and-refined 14, dead 33, ghost 1 (`1110010`).** Every refined alive node's children die.
- **All-ones fold, j ≥ 21 and j mod 432: 0 of 432 residues alive.**
- **Open: 0** beyond the ghost.
- One node overflowed the base cap (more than 10⁶ base survivors). An overflow is treated as alive, which is the safe direction, and that node then died on refinement.
- recheck_bad 0. Total time 198 s.

**Verdict (COMPUTER-ASSISTED): every branch of base-3 R = 5 dies except the 1110010 three-pair ghost.** No relaxed digit-2 prefix needs refinement, because none survives to the fold.

### Cold (stages 72 → 144 → 432, 2⁵ lens, 6 base primes, 40-bit cap): `raw/E1_R5_cold.txt`

- Tally: allones 21, alive-and-refined 49, dead 60, ghost 1 (`1110010`). The tree shape is the same; more nodes need refining because the base is weaker.
- 39 nodes overflowed the base cap and were kept alive by fiat. recheck_bad 0.
- Folds: `11100111111111111` and `1111111111111111110` close (0/432). `11100000000000000` and `11111100000000000` each leave 12/432 alive, exactly j ≡ 5 mod 36.
- **All-ones fold: 48/432 alive**, all with j ≡ 0 mod 3 (3, 6, 18, 27, 39, 42, …).
- Open: 3 items (two folds and the all-ones fold). Time 1353 s.

The cold run is weaker on purpose. It has a smaller base prime set and a 40-bit cap, so 39 nodes overflowed and were kept alive by fiat. It reaches the same tree shape and the same single ghost, but its folds leak along clean residue lines (j ≡ 5 mod 36 on two folds, j ≡ 0 mod 3 on the all-ones fold). So cold **does not certify** R = 5 on its own (MEASURED). The certificate is the hot run. My reading (HEURISTIC, not isolated) is that the hot run's stage-36 base and its larger 59-bit prime set are what kill those residue classes. This is the first time cold and hot disagree on this tree. At R = 4, 324's cold run matched hot exactly. Five runs means nine free boundaries, and that is where the 40-bit base runs out of grip.

### Base-5 R = 5 cross-check: `raw/E1_R5_base5.txt`

- Tally: allones 13, alive-and-refined 2, dead 14, for **29 node evaluations, the same count as 363**. There is no ghost (the 1110010 prefix is a base-3 object).
- **All-ones fold: 0 of 240 residues alive. Open: 0.** One overflow-alive node died on refinement. recheck_bad 0. Time 119 s, against 336 s for 363's engine.
- **Base-5 R = 5 closes completely, reproduced on the new engine (COMPUTER-ASSISTED).**

## E2. Depth 11 on the three-pair ghost

### (1) Half-turn versus quarter-turn, a = 0, plain `pow()` on every lens: `raw/E2_quarterturn.txt`

| E | half-turn c = E/2, x = (0,0,176) | quarter-turn c = E/4 witness | failing lenses |
|---|---|---|---|
| 512 | dies at 2048 only | x = (0, 0, 176) | none |
| 1536 | dies at 2048 only | x = (0, 1, 224) | none |
| 2560 | dies at 2048 only | x = (0, 0, 176) | none |
| **7680** | dies at 2048 only | **x = (0, 1, 224), c = 1920 ×3** | **none** |

Controls (`raw/CTRL_misc.txt`):

- 363's own triple, x = (0, 0, 176) with c = 1920 ×3, has lhs ≡ 512 mod 1024 (**pass**). Mod 2048 it is 512 against a target of 1536 (**dies**). This is the brief's requested control. Note that mod 2048 is only a legal lens when 512 | E, and 3840's 2-part is 256. So at 3840 itself that death is formal, and it only becomes real at 7680.
- The 395 witness, x = (0, 1, 224), is 512 mod 1024 (pass) and 1536 mod 2048 (**pass**).

Why the same c survives: 3^1920 − 1 ≡ −512 mod 2048 (1920 = 128·15, and 15 ≡ 3 mod 4). With all x even, three copies give −1536 ≡ 512, which is wrong. Make one x odd and that pair is multiplied by 3 ≡ −1 mod 4, so its −512 becomes −1536 ≡ +512. Then the sum is −512 + −512 + 512 = −512. **Correct.** The ghost doesn't need a different clock. It only needs one shifted exponent.

### (2) 2-adic immunity of the quarter-turn (PROVED)

Claim: for c with v₂(c) = 7 and every D ≥ 10, there is x with Σ 3^{x_r}(3^c − 1) ≡ −512 (mod 2^D).

Mechanism. Write 3^c − 1 = 512·u with u odd. We need 3^{x₁} + 3^{x₂} + 3^{x₃} ≡ −1/u (mod 2^{D−9}). Powers of 3 mod 2^k fill exactly the classes ≡ 1 or 3 mod 8. Set x₁ = x₂ = 0 (sum 2) or x₁ = 1, x₂ = 0 (sum 4). Then we need 3^{x₃} ≡ −1/u − 2 or −1/u − 4. Exactly one of those is ≡ 1 or 3 mod 8, and the parity choice of x₁ picks which one. So x₃ always exists.

Explicit check up to D = 40, e.g. D = 40: x = (0, 0, 329896218). All the listed depths 10 to 40 verify with exact integers.

**Consequence: no 2-adic lens, at any depth G1 allows, can ever kill the quarter-turn.** The brief's hope that depth 11, 12 or 13 would close the ghost is refuted for this family (PROVED). The kill has to come from odd primes with a large 2-part in their 3-clock.

### (3) Odd-prime kill scan for the all-c = E/4 family (COMPUTER-ASSISTED)

At clocks E = 512·m, m odd ≤ 120, I took the "top" lenses (3-clock with 2-part 256 or 512, and 2-clock | E, up to 2·10⁷). For each, I counted the u-classes (c = E/4 · u) that still have a solution across all tops together with 2048.

- **First kill: E = 4608 = 512·9**, by top 18433 (3-clock 4608 = 512·9, whose 2-part is 512). There, 3^c with 128 ‖ c is a genuine primitive root of order 4 or 8, as the brief imagined for 257. Its values can't combine to the target.
- Also killed at 13824, 19968, 23040, 26112 (top 26113), 32256, 37376, 41472, 46592, 47616, 50688, 52736, 57856, 58880 and 59904.
- Survives at, e.g., 6656 (6 classes), 11776 (48), 15872 (48), 17920 (54), 28160 (66), 29184 (78), 45568 (198) and 51712 (216).

This kills **only the c = E/4 diagonal**. The full ghost (mixed valuations, the 47-pattern ladder, every a) at 4608 has not been sieved. It is **OPEN**.

### (4) Brute cross-check at small clocks (COMPUTER-ASSISTED)

These are the three-pair counts with target −512 and x, c ∈ ℤ/E:

| E, modulus | direct triple loop (`ctrl395.py`) | 363's `r5brute363.count` |
|---|---|---|
| 32, mod 128 | 20,971,520 | 20,971,520 |
| 96, mod 128 | 15,288,238,080 | 15,288,238,080 |
| 512, mod 2048 | 21,990,232,555,520 | (P0.1a: same) |

## Controls

| control | result |
|---|---|
| R = 3 regression | 0 open (ghost reduces to 324's dead one-pair equation) ✓ |
| R = 4 regression | only 1110010 open, tallies match 324 exactly ✓ |
| 6/6 planted 5-run c·2ⁿ: (85,16), (509,15), (2155,10), (2375,11), (3125,11), (3581,9) | every path node ALIVE, exact identity with 9 pinned boundaries holds, 6/6 survive ✓ |
| Base-5 R = 5 | 29 nodes (same as 363), fold 0/240, 0 open ✓ |
| 363 triple witness mod 1024 / 2048 | pass / die ✓ |
| Half-turn at 512, 1536, 2560, 7680 under 2048 | dies, 2048 the only failing lens ✓ |
| Base-4 one-run control | 2ⁿ for n ≤ 4000 all have exactly one nonzero run; R = 1 lens test over primes 5 to 2000: 0 false kills ✓ |
| Brute counts at E = 32, 96, 512 | match exactly ✓ |
| `blindspot_harness.py --selftest` | SELFTEST PASSED ✓ |
| Independent `powm` recheck of every survivor | recheck_bad 0 in every run ✓ |

## Audit 269

| result | tag | bucket |
|---|---|---|
| (8,8,8) half-turn has 0 solutions mod 2048; (7,7,7) has 536,870,912; 47 patterns, total 21,990,232,555,520 | PROVED (exhaustive) | A |
| 3^(128·odd) ≡ −1 mod 257 (brief's root-of-unity claim corrected) | PROVED | A |
| E = 7680 has the same 16 odd lens primes (< 5·10⁷) as 3840 | COMPUTER-ASSISTED | D |
| Quarter-turn is immune to every 2-adic depth | PROVED (+ explicit to D = 40) | A |
| Quarter-turn witness at 7680: a ≡ 0, c = 1920 ×3, x = (0,1,224) passes all lenses | COMPUTER-ASSISTED | D |
| All-c = E/4 family dies at 4608 (18433) and the other listed clocks | COMPUTER-ASSISTED | D |
| Base-3 R = 5: all branches dead except 1110010 (hot), fold 0/432 | COMPUTER-ASSISTED | D |
| Cold configuration leaves j ≡ 5 mod 36 on two folds | MEASURED | C |
| Full three-pair ghost at 4608 or any clock | OPEN | D |

## Status ledger

- **PROVED**: the mod-2048 pattern table; half-turn death at depth 11; quarter-turn 2-adic immunity; the 257 correction; R = 3 closed (reduces to 324).
- **COMPUTER-ASSISTED**: base-3 R = 5 reduced to the single 1110010 ghost; R = 4 regression; the 7680 witness; the family kill at 4608; brute counts.
- **MEASURED**: cold-versus-hot gap at R = 5; per-node timings.
- **OPEN**: the full ghost at 4608 (and so whether runs₁(2ⁿ) ≥ 6 in base 3 closes); the 3840-to-7680 doubling gives nothing, so the next useful clocks are odd multiples of 512 carrying 512-clock primes.

## #406 scoreboard (four axes)

| axis | after 363 | after 395 |
|---|---|---|
| run count R (base 3) | R = 4 closed; R = 5 ghost alive at 3840; full R = 5 tree OPEN | **R = 5 tree closed except the 1110010 ghost (hot, fold 0/432)**. The ghost survives 7680 + 2048 via the quarter-turn, the quarter-turn family dies at 4608, and the full ghost is OPEN |
| run count R (base 5) | R = 5 closed | R = 5 closed (reproduced on the C engine, 119 s) |
| co-weight s | s ≤ 8 | unchanged |
| digit-2 relaxations | as in 335 | no relaxed prefix survives the R = 5 hot tree |

## Benchmarks

- Hot R = 5 full tree with fold: 198 s on 3 workers (363's Python engine: more than 4 min per node).
- R = 3 / R = 4 regressions: 58 s / 75 s.
- Cold R = 5: 1353 s (and it leaves 3 fold items open).
- P0.1a exhaustive 512⁶ count: seconds, through the pair histogram.

## What I'd weld next

1. **The full three-pair ghost at E = 4608.** Upgrade `r5full363.c` to mod 2048 with the full lens set {5, 7, 13, 17, 19, 37, 73, 97, 193, 257, 577, 769, 1153, 18433} (every p < 2·10⁷ with both clocks dividing 4608, checked). If it hits 0, **runs₁(2ⁿ) ≥ 6 in base 3 closes**. The quarter-turn family is already dead there, so the remaining fight is the mixed-valuation ladder (0,0,1) … (7,8,8), which the 18433 lens hits with different root-of-unity orders.
2. If 4608 leaves survivors, take the two-clock union with 13824 or 19968, as 363 did for R = 4.
3. Strengthen the cold configuration (a stage-36 helper) so the cold run certifies on its own too, which gives a second independent certificate.
