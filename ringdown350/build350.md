# Build 350: the skew chart as a tape-fed machine, and what happens once the tape runs out

Folder: `ringdown350/` (`scripts/ringdown350.py`, `raw/`, this file).
Synced from disk first: `skewadic347/build347.md`, `skewcarry348/build348.md`, `skewghosts349/build349.md`, `postseam299/build299.md`, `xray322/UNIVERSAL_SEAM_SPEC.md`, `harness294/`.
Every number here comes from exact integer or exact fraction arithmetic. No floating point enters any decision. Floats appear only in printed ratios.

---

## The short version

The transducer picture works, and it pays off in one clean, honest way. Here are the four results.

1. **The machine is exactly right (PROVED + 0 mismatches).** Feed the base-q digits of x₀ in one at a time. A carry register C_t, plus the known pump pᵗ, produces every skew digit exactly. That covers 3/2 ceiling, the 9/8 relay, 5/4, 9/8 ceiling, 3x+1 and 5x+1, with 10,000 random integers each, 40 digits past the end of the tape, and **0 digit mismatches**. Once the tape is blank, the carry register **is** the orbit: C_t = x_t, again with 0 mismatches. Before the tape runs out, C_t = Sᵗ(x₀ mod qᵗ) on 3,000 of 3,000 seeds.

2. **The ringdown slope is "log of how many seeds you have" divided by "log of how fast the ringdown kills".** That gives the three predictions (1/2, 1, 1.409). The census confirms both of their ingredients almost to the digit:

| machine | seeds per extra tape digit (measured at top B) | ringdown survival per step ρ | mean ringdown, predicted ρ/(1−ρ) | mean ringdown, measured | κ predicted from the ingredients | κ predicted in the brief |
|---|---|---|---|---|---|---|
| 9/8 relay {3,7} | 2.0003 | 1/4 | 0.333 | 0.334 (B = 20) | **0.5001** | 1/2 |
| 5/4 relay {1,3} (B₅) | 2.0000 | 1/2 | 1.000 | 0.997 (B = 20) | **1.0000** | 1 |
| 3/2 half tube | 1.4961 | 3/4 | 3.000 | 2.980 (B = 26) | **1.4003** | 1.4094 |

The raw maximum R_max(B) is noisy at these sizes. Its least-squares slopes over B ≥ 10 are 0.44, 1.21 and 1.15. But it sits on the extreme-value line log_{1/ρ}(number of seeds) with average gaps of −0.04, −0.95 and −1.14 digits. So **κ(B₅) = 1 vs κ(B₃,₂) = 1/2 is verified through the ingredients** (MEASURED to 4 digits). The R_max slope agrees to within its noise (MEASURED). That the whole thing behaves like a maximum of independent geometric lifetimes is HEURISTIC.

3. **The half tube's 2.41 steps per bit (8.0 per decade) now has a two-line mechanism.** First, about (3/2)^B templates reach the end of the tape. Second, each blank-tape step survives with probability 3/4. So the best survivor lasts about B·log(3/2)/log(4/3) extra steps. The census reproduces 321's champion depths **exactly** from a completely different direction. Cell 60983717 has depth 60, the best of all 26-bit cells. Cell 9547742 has depth 58, the best 7-decimal-digit cell. The census also found a 24-bit cell, **13272845, with depth 59**. 321 didn't list it because it has 8 decimal digits and loses to 60983717 there. It is not a contradiction.

4. **The three-switch table holds, with one honest caveat.** Turn off coprimality (4/2): the tape becomes invisible after one digit. Turn off slivering (the full odd 3/2 relay): every seed rings forever. Turn off the finite tape (2-adic ghosts): steering never stops. Turn off contraction (5x+1): 5,725 of the 7,660 16-bit cone seeds never come down within 3,000 steps. With every switch on, R_max(B) is linear in B on the three slivered targets. **The exception is the 3x+1 cone.** Its ringdown is not a geometric killer, and R_max(B)/B is still climbing at B = 24 (0.5 → 10.9). The cone does not fit the "κ·B" pattern in this window, and the reason is visible in the mechanics (E2).

The #406 dual, powers of two written in base 3, turns out to be the degenerate case. Its carry is always 0 or 1, and the ringdown is **at most one digit long**. All of its difficulty lives on the active tape, none in the ringdown.

**Wall break: No.** The transducer turns "does a positive survivor exist?" into "does some finite tape leave the carry tank in a state that rings forever?". That is a cleaner question. But for every slivered target, the tank is just the orbit, so we haven't gained leverage on the empty cell. We've gained a counting law for how long the best finite tapes last.

---

## P0. Premises (`raw/P0.txt`)

### P0.1 The transducer recurrence (PROVED, then checked)

Take a skew map with constant slope, S(y) = (p·y + e(y mod q))/q, with p coprime to q and p·r + e(r) ≡ 0 mod q. The one fact everything rests on is that **S is affine on each residue class**:

  S(y + q·z) = (p·y + p·q·z + e(y mod q))/q = S(y) + p·z.

Iterate that. Split x₀ = x₀^(t) + qᵗ·(b_t + q·tail), where x₀^(t) = Σ_{j<t} b_j q^j is the part already read. By induction on t:

  x_t = Sᵗ(x₀) = Sᵗ(x₀^(t)) + pᵗ·(b_t + q·tail).

Call **C_t := Sᵗ(x₀^(t))**, the carry tank. Then the skew digit at step t is x_t mod q. The tail term is a multiple of q, so it drops out:

  **ε_t = (C_t + pᵗ·b_t) mod q**,
  **C_{t+1} = S^{t+1}(x₀^(t+1)) = S(C_t + pᵗ b_t) = (p·(C_t + pᵗ b_t) + e(ε_t))/q.**

The second line needs one more use of the affine fact: x₀^(t+1) = x₀^(t) + qᵗ b_t, and Sᵗ maps that to C_t + pᵗ b_t.

For 3x+1 (and 5x+1) the slope varies, but the same argument goes through: each odd step multiplies the pending tail by m, each even step by 1. The pump is m^{U_t}, where U_t counts the odd digits so far. So v = C_t + m^{U_t}·b_t, ε_t = v mod 2, and C_{t+1} = T(v).

**Two phases.** For a positive integer of length B, b_t = 0 for every t ≥ B. From then on, ε_t = C_t mod q and C_{t+1} = S(C_t). The tank runs on its own. Also tail = 0 means x_t = C_t + 0. **The ringdown is literally the orbit of x₀ from step B on** (PROVED; it's near-tautological, and that matters for the verdict).

What steering means in the active phase: pᵗ is a unit mod q, so for every C_t and every target digit d there is exactly one b_t with (C_t + pᵗ b_t) ≡ d. **During the active phase you can force any digit sequence you like.** That's the flip-lemma bijection from 347, seen one digit at a time.

Checks (exact integers, 10,000 random x₀ per machine, sizes 1–30 decimal digits, 40 digits past the tape):

| machine | digit mismatches | C_t ≠ x_t after the tape |
|---|---|---|
| 3/2 ceiling | 0 / 10,000 | 0 / 10,000 |
| 9/8 relay chart | 0 / 10,000 | 0 / 10,000 |
| 5/4 (B₅ chart) | 0 / 10,000 | 0 / 10,000 |
| 9/8 ceiling | 0 / 10,000 | 0 / 10,000 |
| 3x+1 parity chart | 0 / 10,000 | 0 / 10,000 |
| 5x+1 parity chart | 0 / 10,000 | 0 / 10,000 |

Plus: C_t = Sᵗ(x₀ mod 2ᵗ) for every t < B on 3,000 of 3,000 seeds of the 3/2 ceiling ring.

### P0.2 The #406 dual: powers of two in base 3 (PROVED + checked)

The brief left two readings open. I took the one that's a real tape machine: **doubling in base 3**. The state is the trit string of 2ⁿ, low trit first. One doubling sweeps a carry up the string: v = 2·d + c, new trit v mod 3, new carry ⌊v/3⌋. Since 2·2 + 1 = 5 < 6, **the carry is always 0 or 1** (PROVED). So when the sweep passes the old top trit, the ringdown appends **at most one** new trit. It did so in every one of the 3,000 doublings checked, with 0 mismatches against direct base-3 expansion. Powers 2ⁿ with every trit in {0, 1}, for 1 ≤ n ≤ 3000: **n = 2 and n = 8 only** (4 = 11₃, 256 = 100111₃).

This is the opposite extreme from the skew rings. There the tank grows like pᵗ and the ringdown can run for a long time. Here the tank holds one bit, and the ringdown dies in one digit. **For #406, the entire question sits on the active tape**: can a long run of doublings keep every trit out of {2}? The ringdown frame says nothing new about it, which is a useful negative.

---

## E1. The ringdown census (`raw/E1.txt`, `raw/E1b.txt`, `raw/E1_extreme_value.txt`)

How the census is built. I don't enumerate integers. I enumerate **tank states**. At each tape digit, each live state branches once per allowed output digit, using the unique steering input. I keep only states whose output prefix is legal. A seed of length B is a state whose last input digit is nonzero, so x₀ really has length B. Then I run that seed's tank on a blank tape and count legal steps R. This is exactly "all integers of length B that survive their whole tape", without touching the other integers.

### E1.1 9/8 relay, digits {3, 7}: κ = 1/2

| B (octal digits) | seeds | R_max | R_max/B | mean R | P(R ≥ 1) |
|---|---|---|---|---|---|
| 10 | 898 | 4 | 0.400 | 0.366 | 0.276 |
| 14 | 14,327 | 7 | 0.500 | 0.334 | 0.2505 |
| 16 | 57,352 | 8 | 0.500 | 0.332 | 0.2492 |
| 18 | 229,381 | 8 | 0.444 | 0.333 | 0.2501 |
| 20 | 917,612 | 10 | **0.500** | **0.334** | **0.2501** |

The ingredients are crisp. Seeds double per octal digit (two allowed digits). Each blank-tape step survives with probability **1/4**: P(R ≥ 1) = 0.2501, and mean R = 0.334 against the geometric 1/3. That is 300's 3·4^{−(n−1)} law, seen from the tank. Two seeds per digit against a 1/4 killer gives log 2 / log 4 = **1/2**. R_max lands on log₄(seeds) within one digit for every B from 13 to 20.

### E1.2 B₅ relay (5/4 chart, digits {1, 3}): κ = 1

| B | seeds | R_max | R_max/B | mean R | P(R ≥ 1) |
|---|---|---|---|---|---|
| 10 | 769 | 9 | 0.900 | 1.027 | 0.498 |
| 16 | 49,153 | 16 | 1.000 | 0.998 | 0.4999 |
| 18 | 196,609 | 18 | 1.000 | 1.002 | 0.5000 |
| 20 | 786,433 | 23 | 1.150 | 0.997 | 0.4993 |

Here seeds also double per digit, but the blank-tape killer is only **1/2**. So κ = log 2 / log 2 = **1**, twice the 9/8 relay's slope. The brief asked for exactly this check, κ(B₅) = 1.00 vs κ(B₃,₂) = 0.50: **verified through both ingredients to four digits**. R_max/B wobbles between 0.79 and 1.15 because a maximum of geometric variables has an O(1) spread. B = 20's 23 is a lucky seed, 3.4 above log₂(seeds).

### E1.3 Half tube (3/2 ceiling, prefix rule): κ ≈ 1.41

| B (bits) | seeds | R_max | R_max/B | mean R | best total depth B + R + 1 |
|---|---|---|---|---|---|
| 13 | 149 | 25 | 1.923 | 3.168 | 39 |
| 20 | 2,574 | 26 | 1.300 | 2.922 | 47 |
| 23 | 8,726 | 31 | 1.348 | 2.962 | 55 |
| 24 | 13,101 | 34 | **1.417** | 2.972 | **59** |
| 25 | 19,661 | 32 | 1.280 | 2.973 | 58 |
| 26 | 29,414 | 33 | 1.269 | 2.980 | **60** |

Seeds grow by **1.4961 per bit** at the top (→ 3/2, the prefix count from 347). The mean blank-tape lifetime is **2.98**, against 3 for a 3/4 killer. Put those together: κ = log 1.4961 / log(4/3) = **1.4003**, heading to log(3/2)/log(4/3) = **1.4094**. The total is about 2.41 steps per bit, or 8.0 per decade. That is 321's figure, now derived from "how many tapes reach the seam" × "how fast a blank tape kills".

R_max/B itself bounces between 1.09 and 1.42 for B = 15–26. Small seed counts (a few thousand) make the maximum noisy. It sits a digit or two below log_{4/3}(seeds) on average (−1.14), which is the usual undershoot of a sample maximum.

**Cross-check against 321 (exact).** I re-ran the census, tracking which integer each best seed is, and recomputed its depth with 349's independent `cell_depth` routine:

| B | top cells (depth, cell) |
|---|---|
| 20 | (47, 690773), (46, 1036160), (45, 890654) |
| 23 | (55, 4607950), (54, 6911925), (53, 5941966) |
| 24 | **(59, 13272845)**, (58, 9547742), (57, 14321613) |
| 26 | **(60, 60983717)**, (56, 44795853), (56, 35962165) |

The two routines agree on every listed cell. 321's champions were by **decimal** length: 9547742 is the best 7-digit cell (58), 60983717 the best 8-digit cell (60). 13272845 is an 8-digit cell with 59, so 321 correctly didn't list it. Binary octaves just put it in a different bucket. The new fact is that **among 24-bit cells, 59 is the record**. Note also that 14321613 is 9547742's own next cell k₁ from 321's trajectory. A champion's first child is the runner-up, so the tube's best tapes come in families.

### E1.4 3x+1 cone: does NOT fit κ·B in this window

Seeds are B-bit integers whose orbit stays inside 3^{U_t} ≥ 2ᵗ for the whole tape. R is how long they stay in the cone after that.

| B | seeds | R_max | R_max/B | mean R |
|---|---|---|---|---|
| 5 | 2 | 53 | 10.6 | 51.5 |
| 10 | 31 | 70 | 7.0 | 10.3 |
| 16 | 1,056 | 118 | 7.4 | 14.0 |
| 20 | 13,680 | 162 | 8.1 | 12.9 |
| 22 | 46,611 | 201 | 9.1 | 13.6 |
| 24 | 143,201 | 262 | **10.9** | 15.6 |

The mean ringdown creeps up (10 → 15.6). R_max/B climbs from 7 to 11 over B = 10–24 instead of settling. The mechanism is different here, and it is visible in the transducer. In the slivered targets, every blank-tape step is a fresh coin with a fixed kill probability, a **memoryless** killer. In the cone, the killer is a **barrier with memory**. The tank carries a stored height, how far 3^U is above 2ᵗ, and the ringdown is a random walk with downward drift log₂3/2 − 1 ≈ −0.21 per step, starting from that height. The best tapes bank a height that grows with B, so the ringdown grows like (height)/0.21 plus fluctuations, not like a geometric tail. So the cone's R_max ought to be "height banked × 1/drift", and its slope is a different kind of number. Tag: MEASURED for the table, HEURISTIC for the drift-and-height reading. Also, R_max = stopping time − B − (constant) by construction, so this table is 347's "cone records = stopping time − 1" in a new coat.

### E1.5 B₃,₂ full map: matches 299 exactly

First passage τ(y) = first t with Rᵗ(y) < y, for every y in each octave, using 349's full B₃,₂ letters H/S/L/L′:

| octave holding y | [2⁹,2¹⁰) | [2¹⁰,2¹¹) | [2¹¹,2¹²) | … | [2¹⁵,2¹⁶) | [2¹⁶,2¹⁷) | [2¹⁷,2¹⁸) | [2¹⁸,2¹⁹) | [2¹⁹,2²⁰) |
|---|---|---|---|---|---|---|---|---|---|
| τ_max (this build) | 6 | **11** | 9 | 9, 9, 9 | **13** | 11 | **15** | 15 | 15 |
| 299's τ_max | — | 11 | 9 | 9, 9, 9 | 13 | 11 | 15 | 15 | 15 |

**10 of 10 octaves match** once you line up the labelling. My script names octaves by their top end, 299 by their bottom end. The champions are y = 2039, 45303, 213211 and so on. I did not re-derive 299's c* = 1.0314. On this range τ_max/log₂y runs from 0.62 to 1.00. c* is 299's fitted constant from its own larger run, and I'm quoting it, not confirming it. Unlike the relay, the full map has no blank-tape killer: it's a return-to-below-yourself question, so it's a cone-type quantity like E1.4.

### E1.6 5x+1 cone: the switch is off

| B | seeds | still in cone after 3,000 ringdown steps |
|---|---|---|
| 3 | 2 | 1 |
| 8 | 35 | 20 |
| 12 | 503 | 355 |
| 16 | 7,660 | **5,725 (74.7%)** |

With 5 > 4, the drift is upward (log₂5/2 − 1 ≈ +0.16 per step), and most cone seeds never come back. R_max = ∞ as far as the census can see. MEASURED, cap 3,000.

---

## E2. The three-switch ringdown table

| switch turned OFF | machine | what the transducer does | R_max | tag |
|---|---|---|---|---|
| **coprimality** | 4/2 | pᵗ = 4ᵗ ≡ 0 mod 2 for t ≥ 1, so the input digit can't reach the output: ε_t = C_t mod 2. Over all 4,095 tapes of length 12, only **2** distinct outputs exist. | no active phase at all: the tape is invisible after one digit | PROVED + checked |
| **slivering** (target = everything) | full odd 3/2 relay | every digit is legal, so nothing can kill the ringdown | ∞ for every seed (4,999 of 4,999; vacuous by design) | PROVED |
| **finite tape** | 2-adic ghosts: −5, −9 (relay), −1 (B₅), −9/19 (half tube), −1 (3x+1 cone) | the tape never goes blank, so steering never stops | ∞: all five legal for 200–300 steps; −9/19 outputs 100100100… | PROVED (periodic) + checked |
| **contraction** | 5x+1 | drift up; 13 and 17 cycle, 7 and 9 climb | ∞: 13, 17, 7, 9 never below themselves in 3,000 steps; 11 drops at step 3; 74.7% of 16-bit cone seeds still up at 3,000 | MEASURED (7 and 9 climbing for 3,000 steps is not a proof of escape) |
| **all ON** | 9/8 relay | 2 seeds/digit, ρ = 1/4 | κ = **0.5001** (ingredients), 0.44 (raw slope) | MEASURED |
| **all ON** | B₅ relay | 2 seeds/digit, ρ = 1/2 | κ = **1.0000**, 1.21 | MEASURED |
| **all ON** | half tube | 1.496 seeds/bit, ρ = 3/4 | κ = **1.4003** → 1.4094, 1.15 | MEASURED + HEURISTIC limit |
| **all ON** | B₃,₂ full | first passage, no blank-tape killer | matches 299 τ_max 10/10; c* = 1.0314 quoted, not re-derived | COMPUTER-ASSISTED |
| **all ON** | 3x+1 cone | barrier with memory, drift −0.21 | R_max/B still rising: 7 → 10.9 over B = 10–24 | MEASURED; no κ in this window |

**What the table says, in one line.** Each switch closes one escape route. Coprimality lets the tape steer. Slivering gives the ringdown something to die of. A finite tape guarantees there is a ringdown. Contraction makes the ringdown head downhill. With all four closed, the **slivered** targets get a clean memoryless killer, and their records are just "maximum of (seeds) geometric lifetimes", so κ = log(seed growth)/log(1/ρ). The **cone** targets get a killer with memory, and their records follow a different law.

That's the real dichotomy this build exposes. It isn't three switches. It's **memoryless killers vs barrier killers**, and every open seam instance sits on one side or the other.

---

## Controls (`raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`)

- **C1 (4/2):** 2 distinct outputs over 4,095 tapes. The steering dies after one digit, as the brief expected. What dies is the tape's influence, not the ringdown.
- **C2 (full odd 3/2):** 4,999 of 4,999 seeds still legal after 500 steps. This is vacuous by design: when every digit is legal, nothing can fail. It confirms the census code doesn't invent kills.
- **C3 (infinite tapes):** the relay ghosts −5 (tape 3,7,7,7,…) and −9 (tape 7,6,7,7,…), the B₅ ghost −1 (tape 3,3,3,…), the half-tube ghost −9/19 (output 100100…), and the 3x+1 tape 1^∞ = −1 (output all ones, inside the cone for 300 steps). All legal throughout.
- **C4 (5x+1):** 13 and 17 never drop (cycles). 7 and 9 never drop in 3,000 steps. 11 drops at step 3, so the drop test isn't rigged to say "never".
- **Harness:** `blindspot_harness.py --selftest` → **SELFTEST PASSED**.

---

## Audit 269 table (Build 350)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | transducer recurrence for every constant-slope skew ring and both parity charts; C_t = Sᵗ(x₀ mod qᵗ); ringdown = orbit; unique steering input per target digit; base-3 doubling carry ≤ 1 (all PROVED, checked with 0 mismatches) |
| **B** (heights and size) | the cone ringdown is a height-banking walk; nothing new proved about how high a finite tape can bank |
| **C** (statistics) | κ = log(seed growth)/log(1/ρ) with ingredients 0.5001 / 1.0000 / 1.4003; geometric ringdown with ρ = 1/4, 1/2, 3/4 (MEASURED); the extreme-value reading (HEURISTIC) |
| **D** (finite window) | relay and B₅ census to B = 20, half tube to 26, cones to 24/16; B₃,₂ first passage to 2²⁰ matching 299; new 24-bit half-tube record 13272845 (depth 59); 2ⁿ with trits in {0,1} only n = 2, 8 for n ≤ 3000 (COMPUTER-ASSISTED) |
| **Closure axis** | three-switch table: each switch off ⟹ R_max = ∞ or no active phase (C1–C4) |
| **Empty cell** | **Still empty.** The ringdown is the orbit, so "some finite tape rings forever" is the original question restated. What's new is the clean split between memoryless killers (slivered targets, κ·B law) and barrier killers (cones, no κ yet). |

## Standing benchmarks after 350

| Benchmark | Before | Now |
|---|---|---|
| Skew chart as a machine | prefix bijection (347) | **digit-by-digit transducer with carry tank, PROVED; 0 / 60,000 mismatches** |
| Relay record slope | 300's 3·4^{−(n−1)} law | **κ = 1/2 from 2 seeds/digit × ρ = 1/4 (0.5001)** |
| B₅ relay record slope | — | **κ = 1 (1.0000)** |
| Half tube 8.0 steps/decade | measured (321) | **derived: (3/2)^B seeds × (3/4)^R killer, 1.4003 → 1.4094** |
| Half-tube 24-bit record | 58 (9547742, best 7-digit cell) | **59 (13272845)** |
| B₃,₂ full first passage | 299 table | **reproduced 10/10** |
| #406 in transducer form | — | **carry ≤ 1, ringdown ≤ 1 digit: all difficulty on the active tape** |
| 3x+1 cone | records = stopping time − 1 | **barrier killer, R_max/B still rising to B = 24** |
| Wall break | No | **No** |

## What I'd weld next

- **The barrier killer as its own machine.** For the cone, add the banked height H_t = U_t·log₂3 − t to the tank state, and census the joint (C_B, H_B) distribution of seam-reaching seeds. If R ≈ H_B/0.21 + O(√H_B), then the cone records are a height question, and the right κ-type number is "max banked height per tape bit". That's a clean thing to measure to B = 30 with the state-branching trick.
- **Records come in families.** 9547742's runner-up is its own next cell. Check whether the top-k census seeds at each B are mostly one champion plus its first few children. If so, the effective number of independent seeds is smaller than N, and that would explain why R_max undershoots log_{1/ρ}N by about one digit.
- **Push the half tube to B = 32.** At about (3/2)^32 ≈ 430,000 seeds, the state-branching census is cheap. It would show whether R_max/B actually crosses 1.41 or stalls.
