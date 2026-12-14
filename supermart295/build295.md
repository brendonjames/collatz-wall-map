# Build 295: the age-lattice leak, B₅ vs B₅,₂, and [4096, 32768] driven to extinction

**Folder:** `supermart295/`
- `scripts/supermart295.py`, with modes `P0 | E1 | LEAK | E2 | CTRL`
- `scripts/agetube295.c`, the new lazy-age C engine
- `raw/`
- this report

## Bottom line

1. **The age-2 mystery is solved, and your fix is exactly right (PROVED).**
   - An edge only reaches age 2 if it survived age 1. That removes 8 of the 64 residues of k mod 64.
   - None of the removed residues is a hitter. The 7 hitters at age 2 are r = 29…35 (mod 64), which are 5, 6, 7, 0, 1, 2, 3 mod 8, and none of them is 4.
   - So the conditional rate is **7/56 = 1/8**. Build 289 divided by the wrong population.
   - The full conditional table out to d = 9 matches every measured row of Build 289, including the dip at age 3: **43/392 = 0.1097** predicted, 0.1103 / 0.1102 measured.
2. **The clip-rate excess does not remove any width. The "leak" is the bill for dying, not its cause (PROVED + COMPUTER-ASSISTED).** This is the big turn in this build, and it reshapes your supermartingale idea rather than killing it.
   - The width removed from a piece is exactly s/9 + φ(R) − φ(L), with an explicit sawtooth φ.
   - φ is odd about 1/2, and the survivor lattice is mirror-symmetric. So **E[φ | survived to age d] = 0 at every age**, exactly. The lattice hazard is width-neutral.
   - Build 289's 0.111253 is forced: **removed/stretched = 1/9 + W₀/ΣS_t, exactly, for any block that dies.** I checked it with exact fractions at every one of 11,876 steps.
3. **[4096, 8192], [8192, 16384] and [16384, 32768] all go extinct (COMPUTER-ASSISTED).**
   - Extinction times: **t = 226,797**, **226,791** and **226,785**.
   - All three are killed by the same point, the new record survivor **ξ\*\* = 4171.538312721420161872916201869…**, cascading upward by exactly (9/8)⁶ per doubling.
   - The new C engine matches the Python engine step for step and runs 23× faster at [512, 1024], and 466× faster against the U engine on B₅.
4. **B₅ is critical and goes extinct too. B₅,₂ is not supercritical: its pure long relay is *sub*critical (λρ = 1/17), and its drift is negative by a hair (−0.0086 bits/return).**
   - B₅'s tube dies on every block. [64, 128] dies at t = 5,476, about 15× longer than B₃,₂ on the same block.
   - B₅ has three positive 4-cycles besides {1, 2}: {31, 39, 49, 62}, {37, 47, 59, 74} and {61, 77, 97, 122}.
   - B₅,₂ converges on all of y < 2²⁰ into four cycles, but with excursions up to 533 bits from a 20-bit start.

---

## P0. Premise checks (`raw/P0.txt`)

| # | Premise | Verdict |
|---|---|---|
| P0.1a | B₅ converges on positive integers | **Right, with a surprise.** Every y < 2²⁰ falls into a cycle (0 unresolved). There are **four** cycles: {1, 2} (basin 663,635), {31, 39, 49, 62} (138,199), {37, 47, 59, 74} (205,692) and {61, 77, 97, 122} (41,049). Each 4-cycle is three 5/4-steps and one halving, with slope product **125/128 < 1**. Drift is −0.339 bits/return, as you computed. |
| P0.1a | B₅'s fixed points are −1, −3 (u = ±1, ξ = 0) | **Right.** In the midpoint u = y + 2 the relay is u → (5u ∓ 1)/4. |
| P0.1b | "B₅,₂ has positive drift > 1 and diverges" | **Wrong, but only just.** Returns are y/2 (prob ½), (5y+1)/4 (¼), and (25y+7)/8 or (25y+11)/8 (¼). Drift = −½ + ¼·log₂(5/4) + ¼·log₂(25/8) = **−0.00855 bits/return**, a geometric mean of 0.99409. Every y < 2²⁰ converges, into {1, 2, 4} or three 4-cycles {17, 54, 27, 34}, {21, 67, 84, 42} and {23, 29, 92, 46}, each again with slope product 125/128. The longest stopping run is 124,945 returns, and the tallest excursion is **533 bits** from y₀ = 747,225. |
| P0.1b | B₅,₂'s real relay tube has λρ > 1 | **Wrong. It's 1/17, subcritical.** See P0.1c. |
| P0.1d | B₅'s tube goes extinct on [4, 8] … [64, 128] | **Right.** It dies at 27, 27, 80, 79, 112 and **5,476**. All are exact, cross-checked against the independent U engine at every step. |
| P0.1d | The 5/4 cascade G(5ξ/4) = G(ξ) − 1 | **PROVED** with the same one-line proof as 9/8: a_t(5ξ/4) = a_(t+1)(ξ). There were 0 violations in 300 exact random checks. |
| P0.1d | Age-1 clip rate on B₅ is 1/4 > 1/5 | **PROVED.** The point 2/4 is the only one of the 4 lattice points inside (2/5, 3/5). |
| P0.2 | c_d table | **PROVED closed form: c_d = (8ᵈ − (−1)ᵈ) / (9·8ᵈ).** This gives 1/8, 7/64, 57/512, 455/4096, … The excess over 1/9 alternates in sign: **+1/72, −1/576, +1/4608, …** The count of integers in (4N/9, 5N/9) is set by N mod 9, and 8ᵈ ≡ (−1)ᵈ. |
| P0.2 | The age-2 rate is 7/56 = 1/8 | **PROVED** for both e = 4 and e = 5. See bottom line 1. |

### P0.1c Which relay tubes are critical (PROVED)

Write a single-branch relay in its midpoint coordinate as u → (p·u + ε)/q. The residue class picks the sign of ε. Then:

- The tail d_t = Σ (q/p)^(r+1) ε/q fills a range of length **Δ = 2|ε|/(p − q)**.
- With n_c allowed classes per period q, the allowed fraction of a/q mod 1 is ρ = n_c·(q/p)·Δ/q.
- So **λρ = 2·n_c·|ε| / (q·(p − q))**, as long as the class translates don't overlap.

| relay | λ | \|ε\| | classes | λρ | phase |
|---|---|---|---|---|---|
| B₃,₂ long (u = y + 7) | 9/8 | 2 | 2 | **1** | critical |
| B₅ odd (u = y + 2) | 5/4 | 1 | 2 | **1** | critical |
| B₅,₂ long (u = y + 9/17) | 25/8 | 2 | 2 | **1/17** | subcritical |
| 5x+1 odd (u = y + 1/3) | 5/2 | 0 | 1 | 0 | empty (a single ghost) |

So Build 289's "general law for single-branch relays" really holds only when **p − q = 1**. B₃,₂ and B₅ both sit at p − q = 1. B₅,₂ has p − q = 17, so its long relay's tails are tiny: |d| ≤ 2/17.

Its ghosts are not integers: −7/17 and −11/17. The relay tube is a Cantor dust: the allowed hull is ρ ≤ 8/425, and the tail set has dimension log 2 / log(25/8) = 0.608.

**What actually drives B₅,₂ is drift, not a relay tube.** It is the 5x+1 kind of machine (5x+1 sits at +0.161 bits/step), parked a hair below the line at −0.0086. That is why it climbs 500 bits before coming home.

---

## E1. The conditional age-lattice hazard (`raw/E1.txt`)

### E1.1 Exact hazards on survivor sets (COMPUTER-ASSISTED, exact integers)

S_d is the set of birth residues k mod 8ᵈ that survive ages 1 … d − 1. h_d is the fraction of S_d that lands in the gap at age d.

**B₃,₂.** The table is the same for e = 4 and e = 5, by the mirror symmetry below.

| d | \|S_d\| | h_d | Build 289 measured (L / R) | ∏(1 − h) = \|S_(d+1)\|/8ᵈ | (8/9)ᵈ | ratio |
|---|---|---|---|---|---|---|
| 1 | 8 | **1/8** = 0.12500 | 0.1264 / 0.1258 | 0.87500 | 0.88889 | 0.98438 |
| 2 | 56 | **7/56 = 1/8** | 0.1242 / 0.1256 | 0.76563 | 0.79012 | 0.96899 |
| 3 | 392 | **43/392** = 0.10969 | 0.1103 / 0.1102 | 0.68164 | 0.70233 | 0.97054 |
| 4 | 2,792 | 313/2792 = 0.11211 | 0.1119 / 0.1126 | 0.60522 | 0.62430 | 0.96945 |
| 5 | 19,832 | 0.11098 | 0.1106 / 0.1099 | 0.53806 | 0.55493 | 0.96960 |
| 6 | 141,048 | 0.11109 | (6+ pooled: 0.1109 / 0.1111) | 0.47828 | 0.49327 | 0.96962 |
| 7 | 1,003,032 | 0.11113 | | 0.42513 | 0.43846 | 0.96960 |
| 8 | 7,132,536 | 0.11111 | | 0.37789 | 0.38974 | 0.96960 |
| 9 | 50,720,104 | 0.11111 | | 0.33591 | 0.34644 | 0.96960 |

- **The edge-survival product sits strictly below (8/9)ᴰ for every D ≤ 9.** Your inequality holds.
- The gap opens in the first two ages (both 1/8). After that h_d oscillates around 1/9 and the ratio locks at **0.96960**.
- So cut-born edges are about 3% *less* likely to live long than chance says. That's a one-time head-start penalty, not a rate: there is no exponential gain after age 2.

**B₅** (5/4, gap (2/5, 3/5), lattice mod 4ᵈ, d ≤ 13):

- h₁ = h₂ = 1/4, h₃ = 7/36 < 1/5, h₄ = 25/116 > 1/5, …, then h_d → 1/5.
- ∏(1 − h) < (4/5)ᴰ for every D ≤ 13, with the ratio locking at **0.8687**, a 13% head-start penalty.
- That is a much bigger age-1 excess than B₃,₂'s, exactly as your brief predicted (+1/20 vs +1/72).

### E1.2 Why clip rate is not width loss (PROVED)

This is the piece I'd hang on the wall.

**Ledger identity.**
- Let G(x) be the cumulative gap measure on [0, x]. Over the reals it equals x/9 + φ(frac x), where φ(x) = G(x) − x/9 is a 1-periodic sawtooth:
  - φ(x) = −x/9 below the gap;
  - φ rises with slope 8/9 inside the gap;
  - φ(x) = (1 − x)/9 above the gap.
- So for any closed piece [L, R] of stretched length s, the open gaps remove exactly
  - **removed = s/9 + φ(frac R) − φ(frac L).**
- This also holds for pieces that are swallowed whole.
- Writing W_t for the total x-width after the step-t cut, it follows that **W_t = W_(t−1) − excess_t**, where excess_t = Σ_pieces [φ(R) − φ(L)].
- **Width changes only through edge positions.** The 1/9 is the stretch exactly paying for the average cut.

**Neutrality theorem.**
- φ(1 − x) = −φ(x), because the gap is centred: 4 + 5 = 9.
- The map k ↦ k\* = −k − 2a·p⁻¹ (mod qᵈ) sends p^(j−1)(pk + a) to its negative at every age j ≤ d. That means it negates the whole survival history, so it maps S_d onto itself.
- Hence **E[φ | S_d] = 0 exactly, at every age, for both edge types.**
- It is printed as an exact 0 for d = 1…9 (B₃,₂) and d = 1…13 (B₅).
- Under any equidistribution of birth cells, the expected excess of a piece is E[φ(R)] − E[φ(L)] = 0. This holds even with arbitrary correlation between the two edges, because expectation is linear.
- **So E1.2's hoped-for strict inequality E[W_(t+D)] ≤ (1 − ε_D)·W_t is false in the lattice model: ε_D = 0 for every D.**
- Clipped at rate 1/8 or not, an age-1 edge removes 1/18 when it's in the gap, and the lattice points outside the gap give the width back on average.

**The leak, exactly (`raw/LEAK.txt`).**
- Sum the ledger over a run that dies at T, so W_T = 0: Σ excess = W₀.
- Therefore removed/stretched = **1/9 + W₀/Σ S_t**, as an identity.

| block | T_ext | W₀ | Σ excess = W₀ exactly? | removed/stretched | 1/9 + W₀/ΣS |
|---|---|---|---|---|---|
| [256, 512] | 1,773 | 28.444… | yes (Fractions) | 0.112984 | 0.112984, exactly equal |
| [512, 1024] | 11,876 | 56.888… | yes | **0.111253** | 0.111253, exactly equal |

- Build 289's 0.111253 is just "56.9 units of width had to be removed somewhere over 11,876 steps".
- A fair martingale that happens to die shows the same number.
- Living blocks show a *negative* "leak": [4096, 8192] grew from W₀ = 455 to W ≈ 3,163 at t = 65,000.
- The empirical mean φ by side and age on the real run is ±10⁻⁴, scattered around the lattice's exact 0 (MEASURED).

**Reading, yes-and.**
- Your instinct that the tube "leaks" was right about *where to look*: at the edges, on the lattice.
- But the leak isn't in the averages. The averages are exactly neutral by a mirror symmetry.
- What kills the tube is what Build 289 called lockstep:
  - every piece reads the same cut lattice, so the ±φ terms are strongly correlated across pieces;
  - W_t takes big collective swings, with about 3× the independent-model variance;
  - a critical walk with big swings hits zero sooner.
- The real supermartingale engine, if there is one, has to be a **variance** statement about Σ φ, not a drift statement. That's the next target, and it's a good one.

---

## E2. The C lazy-age engine and the new frontier (`raw/E2*.txt`)

### The trick (it builds on your 2⁶⁴ ≡ 4 mod 9 idea, but goes further)

An endpoint is stored as its **birth numerator** X₀ plus its birth step. Its position is x_t = 9^(j−1)·X₀ / 8ʲ, where j is its age.

- X₀ **never changes**, so there's no per-step multiply.
- The gap test needs only frac(x_t), which depends on **X₀ mod 8ʲ alone**. That's one machine word for ages ≤ 21 and two for ≤ 42, with exact fixed-point beyond that up to age 256.
- The big integer is touched only when a cut actually happens, to compute the cell index k = ⌊9^(j−1)X₀/8ʲ⌋ for the new edge 9k + 4 or 9k + 5.
- The engine is fully exact and needs no GMP. It aborts rather than round if an edge ever gets older than the fixed-point range; that never happened.

### Cross-checks (`raw/E2_crosscheck.txt`)

| system | block | reference | piece count at every step | last survivor | speed-up |
|---|---|---|---|---|---|
| B₃,₂ | [6,8], [64,96], [64,128], [256,512], [512,1024] | Python run_X | identical (all 11,877 steps at 512) | identical, exact | **23×** at 512 |
| B₅ | [4,8] … [64,128] | Python run_U (p = 5, q = 4) | identical (5,477 steps) | — | **466×** at [64,128] |

### Extinction frontier (COMPUTER-ASSISTED)

| block | T_ext | peak pieces | CPU | last survivor |
|---|---|---|---|---|
| [512, 1024] | 11,876 | 906 | 0.4 s | ξ\* = 670.823… (Build 289) |
| **[4096, 8192]** | **226,797** | 33,496 | 848 s | **ξ\*\* = 4171.538312721420161872916201869…** |
| **[8192, 16384]** | **226,791** | 41,109 | 945 s | (9/8)⁶·ξ\*\* = 8456.90342884439… |
| **[16384, 32768]** | **226,785** | 42,280 | 1,003 s | (9/8)¹²·ξ\*\* = 17144.5664029254… |

- The three last survivors are related by **exactly (9/8)⁶**, checked as rational equalities. That is the 9/8 cascade carrying one record up the axis, losing 6 steps per doubling because (9/8)⁶ = 2.027.
- **ξ\*\* is a fresh record, not an inherited one.** (8/9)·ξ\*\* = 3708.03 falls into the gap at step 0 (frac 0.50426 ∈ (4/9, 5/9)), so nothing below 4096 feeds it. That's consistent with [2048, 4096] dying at 11,866.
- At death, the last piece was a single interval of x-width 0.0477, identical in all three runs.
- The frontier moved from 11,876 to 226,797, **19× in one octave**. That's the heavy-tailed record picture from Build 289 again: rare deep records, each one owning every block above it until a deeper one is born.

---

## B₅ vs B₃,₂ vs B₅,₂ phase table

| machine | odd-return slopes | drift (bits/return) | relay λ | relay λρ | tube | integer orbits < 2²⁰ |
|---|---|---|---|---|---|---|
| B₃,₂ | 3/4, 9/8 | −0.561 | 9/8 | **1 (critical)** | dies; [64, 128] at t = 370; 32768 at 226,785 | → {1} or {7, 9} |
| B₅ | 5/4 | −0.339 | 5/4 | **1 (critical)** | dies; [64, 128] at t = 5,476 | → {1, 2} or three 4-cycles (125/128) |
| B₅,₂ | 5/4, 25/8 | **−0.0086** | 25/8 | **1/17 (subcritical)** | dust | → four cycles, excursions to 533 bits |
| 5x+1 | 5/2 (no cooldown) | **+0.161** | 5/2 | 0 | empty | diverges (by drift) |

Two different axes are moving here.

- **The relay tube's phase** is set by p − q. It is critical exactly when p − q = 1.
- **Global growth** is set by drift. B₅,₂ is the interesting one: a nearly-zero-drift machine whose tube is irrelevant.

As for why B₅ outlives B₃,₂ on the same ξ-block:
- B₅ has 1.8× the initial cell mass (12.8 vs 7.1).
- It has a wider gap (1/5 vs 1/9), so bigger per-step swings.
- Its head-start penalty (0.869) is far bigger.
- The net effect is a longer but still finite life (MEASURED: 5,476 vs 370).

---

## CTRL. Lethal controls (`raw/CTRL.txt`)

| control | result |
|---|---|
| Other critical tubes (3/2, 5/4, 9/8, 17/16; centred gaps) | E[φ \| S_d] = 0 exactly for all of them. Neutrality is universal for centred gaps. |
| **Off-centre gap (3/9, 4/9)** | E[φ \| S_d] = 7/576, 11/896, … ≠ 0. **Neutrality fails without the mirror.** This is the control that shows the theorem has content: it is a symmetry fact, not luck. |
| Negative cycles (−5, −9 on B₃,₂; −1, −3 on B₅; −17 → −9) | They sit at ξ = 0, which survives every step (a_t = 0, never in the gap). Every lattice argument is symmetric under ξ → −ξ. **So lattice hazards alone can never prove extinction**: they cannot tell positive blocks from the ghost side. |
| 5x+1 | Single class, ε = 0, so λρ = 0. It diverges by drift (+0.161), which no tube statement sees. |
| B₃, halving | Contracting relays (3/4, 1/2), so there is no tube. |
| Rational ghosts 76/5, 251/13 | Bounded orbits give ξ = 0: they sit at the permanent survivor, outside every block. Not tested by tube arguments. |
| Base 4 / base 5 | B₅ is the mod-4ᵈ instance. Same neutrality and same extinction. |

---

## Status and Audit 269 placement

| finding | status | bucket | closure axis | empty cell? |
|---|---|---|---|---|
| Conditional age-2 rate 7/56 = 1/8; c_d = (8ᵈ − (−1)ᵈ)/(9·8ᵈ) | PROVED | D | — | No |
| Hazard table d ≤ 9 (B₃,₂), d ≤ 13 (B₅); survival below ((p−1)/p)ᴰ, ratios 0.9696 / 0.8687 | COMPUTER-ASSISTED | D | — | No |
| Ledger identity W_t = W_(t−1) − Σ[φ(R) − φ(L)] | PROVED | C | — | No |
| Neutrality: E[φ \| S_d] = 0 (centred gap, mirror map) | PROVED | C (no drift from the lattice) | — | No |
| Leak = 1/9 + W₀/ΣS for any dying block (0.111253 reproduced exactly) | PROVED + COMPUTER-ASSISTED | C | — | No |
| "Lattice supermartingale ε_D > 0" | **Refuted** (ε_D = 0) | C | — | No |
| λρ = 2·n_c·\|ε\|/(q(p − q)); critical iff p − q = 1; B₅,₂ = 1/17 | PROVED (hull bound) | B | — | No |
| B₅ cascade; B₅ extinct on all blocks to 128 | PROVED / COMPUTER-ASSISTED | D | — | No |
| B₅ has 4-cycles (125/128); B₅,₂ converges below 2²⁰ with negative drift −0.0086 | COMPUTER-ASSISTED / HEURISTIC drift | closure (cycles) | B₅ cycles | No |
| [4096, 8192], [8192, 16384], [16384, 32768] extinct at 226,797 / 791 / 785 | COMPUTER-ASSISTED | D | — | No |
| ξ\*\* = 4171.5383…, a fresh record; the three survivors are related by exactly (9/8)⁶ | COMPUTER-ASSISTED + PROVED (cascade) | D | — | No |
| Lockstep variance as the real extinction engine | HEURISTIC | C | — | **OPEN** |
| Tube extinction for every block [A, 2A] | OPEN | — | — | **Yes, this is still the empty cell** (all finite windows die; no uniform argument) |

## Standing benchmarks (updated)

- **B₃,₂ critical tube extinction frontier:** every block up to [16384, 32768] is extinct. The record is **T = 226,797** at ξ\*\* = 4171.538…, up from 11,876.
- **B₅ tube:** extinct on every block up to [64, 128], at t = 5,476.
- **Engines:** C lazy-age engine, exact, 23× faster than run_X (B₃,₂) and 466× faster than run_U (B₅).
- **Age lattice:** conditional hazard exact to d = 9. Width-neutral by symmetry. The "leak" is identically W₀/ΣS.

## Corrections to the brief, all yes-and

1. The age-2 fix is right, and it generalizes: conditioning explains every row of Build 289's table, including the age-3 dip below 1/9.
2. The excess clip rate is real, but it isn't width loss: neutral by the mirror. So the leak is a consequence of extinction, not a mechanism, and the supermartingale has to come from variance or correlation.
3. B₅,₂ isn't supercritical. Its long relay is subcritical (1/17), and its drift is −0.0086, which is negative but within a hair of zero.
4. B₅ isn't cycle-free: it has three positive 4-cycles with slope product 125/128.
5. The "λρ = 1 for every single-branch relay" law holds only when p − q = 1.
