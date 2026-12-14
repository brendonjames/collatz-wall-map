# Build 366: Why the multiplicative bundle can't see digit slivering

Folder: `/mnt/project-files/frobmod366/` (scripts in `scripts/`, raw output in `raw/`). The brief asked us to write each relay orbit as a chain of rank-2 lattice modifications (a "global power-map modification bundle", with one place-valuation leg at 2 and one at 3), push every multiplicative invariant we could think of through it (radicals, adelic slope-degree, the trajectory curve Y² = X(X − A)(X + B) and its discriminant-conductor ratio), and see whether any of it separates B₃,₂ (which we believe dies) from C2 (which provably lives forever).

## The short version

- **The bundle is exact, and it is blind.** Every step z ↦ (pz + d)/q is the matrix M = [[p/q, d/q], [0, 1]] acting on (z, 1). The product of the first t of them is [[(p/q)ᵗ, Cₜ/qᵗ], [0, 1]], so "the state vector stays in ℤ²" is literally "zₜ is an integer" (PROVED, checked with exact fractions at every step of all three ledgers).
- **The strongest new fact is a twin.** The B₃,₂ champion (227-bit seed, 78 steps) turns out to be a literal prefix of an orbit that never dies. That orbit is the full-alphabet map at the same ratio, z ↦ (9z + d)/8 with d ≡ −z mod 8 and d ∈ {−3, …, 4}, which I'll call TWIN98. It agrees with B₃,₂ on every zₜ, every Cₜ and every letter for all 78 steps, then keeps going: it is checked to t = 500, strictly increasing, and it increases at every z ≥ 4 (PROVED). Before death, the two orbits have identical multiplicative data. These are not merely analogous numbers: they are the same integers, the same radicals and the same curves.
- **The sliver is a valuation pin, and it is not a lattice past one step.** In centred coordinates, a B₃,₂ step has a letter exactly when v₂(z) = 1, so one step of survival is the lattice condition z ∈ 2 + 4ℤ. But the k-step survivor set is 2ᵏ separate cosets of 8ᵏℤ, and from k = 2 on it is not a single coset of anything (COMPUTER-ASSISTED for k ≤ 5). A single bundle (one letter word) only ever sees one coset. The dying lives in the union over words, which is the additive part.
- **The curve ratio sits where the algebra says, for every orbit, dying or not.** The measured discriminant-conductor ratio tracks a squarefree model built from the same identity to within +0.004 to +0.17 on average (seven orbits). Unconditionally, ρ is at least that model. Asymptotically the model gives 6/(2 − κ), which is below 6 for every expansive map. The B₃,₂ champion reads 3.33 and its eternal twin reads 3.98 at t = 156. Both are on the same seeded curve, and the death step leaves no kink.
- **The controls bite.** Read backwards, a contractive orbit's death identity *is* a 3/2 expansion identity, so the curve can't even tell which way time runs (ρ = 4.33 at the kill, against 4.38 for C2). The 5x+1 cycles, which are eternal and bounded, are the only orbits that poke above ρ = 6 and q = 1. The threshold invariants fire on the wrong things.

So the brief's blindness theorem holds, and in a stronger form than asked. What separates B₃,₂ from its eternal twin is exactly one number per step: whether the exact 2-adic depth of the state is pinned at 1. A positive integer can't keep a pinned depth forever (that is the open problem, renamed). Nothing on the multiplicative side of the ledger even looks at it.

---

## P0. The model and its premises (`scripts/model366.py`, `raw/P0.txt`)

**P0.1, the integrality equivalence (PROVED).** Take any step z ↦ (pz + d)/q with gcd(p, q) = 1 and write sₜ = (zₜ, 1)ᵀ. The step is sₜ₊₁ = M sₜ with M = [[p/q, d/q], [0, 1]]. Every factor has bottom row (0, 1), so the product does too, and induction gives

  Mₜ₋₁ ⋯ M₀ = [[(p/q)ᵗ, Cₜ/qᵗ], [0, 1]],  Cₜ = Σⱼ pᵗ⁻¹⁻ʲ qʲ dⱼ.

Hence sₜ ∈ ℤ² ⟺ zₜ ∈ ℤ ⟺ qᵗ | pᵗz₀ + Cₜ. The script checks the identity sₜ = (zₜ, 1) and the closed form of the product with exact fractions at every step of all three ledgers. There were 0 failures.

**P0.2, one word, one coset (PROVED, checked).** Fix a letter word d₀ … dₜ₋₁. The integral seeds are the z₀ with pᵗz₀ ≡ −Cₜ mod qᵗ. Since p is invertible mod q, that is exactly one class mod qᵗ. Checked on all 256 C2 words of length 8 and all 16 B₃,₂ words of length 4. This is the bundle's whole view of integrality: one fixed modification sees one coset.

**P0.3, the three ledgers.** For each orbit the ledger records the letter dₜ, the exact depth v_q(pzₜ + dₜ), the depths of zₜ at both legs, log|zₜ|, the slope degree t·log(p/q), and the drift log|zₜ| − log|z₀| − t log(p/q).

| orbit | slope | what the ledger shows |
|---|---|---|
| contractive (2, 3), z ↦ (2z − e)/3, e ≡ 2z mod 3, z₀ = 10³⁰ + 7 | log(2/3) < 0 | det valuations −t at 3, +t at 2; drift ≈ 0; reaches \|z\| ≤ 1 at **t = 170**; proved bound 171.37 |
| C2, u₀ = 3 | log(3/2) > 0 | v₂ of every numerator exactly 1; integral at all 120 steps; drift → **+0.0784** (the orbit is 3·e^0.0784·(3/2)ᵗ in shape) |
| B₃,₂ champion, centred z₀ = y₀ + 7 (227 bits) | log(9/8) > 0 | v₂(9zₜ + dₜ) = **4 exactly** at steps 1 to 77 and **3** at step 78 (output odd, no letter left); drift ≈ 0 because the seed dwarfs Cₜ |

**The contractive kill (PROVED).** |2z − e|/3 ≤ (2|z| + 1)/3, so |zₜ₊₁| − 1 ≤ (2/3)(|zₜ| − 1). That forces |zₜ| ≤ 1 once (2/3)ᵗ(|z₀| − 1) < 1, so the kill comes by t ≤ log_{3/2}(|z₀| − 1) + 1. That is inside the brief's log_{3/2}|z₀| + 4. COMPUTER-ASSISTED: every 2 ≤ |z₀| ≤ 20,000 dies within the bound (largest excess 0.000), and 10³⁰ + 7 dies at 170 against a bound of 171.37.

**A premise worth flagging.** In centred coordinates the ghosts are z = 2 (y = −5) and z = −2 (y = −9). The positive centred integer z = 2 is a fixed point. So "positive" has to mean y > 0, which is z ≥ 8, not z > 0. That costs nothing, but it matters for how you state the target.

---

## E1. What the multiplicative side sees (`scripts/frob_audit366.py`, `scripts/fit366.py`, `raw/E1_*.txt|json`, `raw/E1_fit.txt`)

For each orbit, the identity pᵁz₀ + Cₜ = qᴷzₜ is reduced to a positive coprime triple A + B = C (dividing by the gcd). We then take the trajectory curve Y² = X(X − A)(X + B). Its discriminant is 16(ABC)², and after the usual 2-adic reduction (available whenever the even term has depth ≥ 4, which was 97 to 99% of steps) its conductor is rad(ABC). The script reports:

- q = log C / log rad(ABC);
- ρ_raw = log(16(ABC)²) / log rad(ABC);
- ρ_red = log((ABC)²/256) / log rad(ABC);
- ω(zₜ) and log rad(zₜ) / log zₜ for the state itself.

Factoring budgets: 8 s per number (5 s for the big-seed orbits), and steps that time out are left out and counted.

### E1.1 The measured table

| orbit | steps (identity factored) | q max / tail mean | ρ_raw max / tail mean | ω(zₜ) mean | rad share of zₜ |
|---|---|---|---|---|---|
| C2 u₀ = 3 | 100 (100) | 0.929 / 0.737 | 5.365 / 4.403 | 2.40 | 0.971 |
| C2 u₀ = 7 | 100 (99) | 0.815 / 0.728 | 4.605 / 4.340 | 2.44 | 0.971 |
| C2 u₀ = 11 | 100 (100) | 1.292 / 0.733 | 5.976 / 4.339 | 2.45 | 0.971 |
| C2, 227-bit seed #0 | 78 (45) | 0.565 / 0.557 | 2.663 / 2.575 | 4.16 | 0.998 |
| C2, 227-bit seed #1 | 78 (41) | 0.561 / 0.549 | 2.644 / 2.506 | 4.15 | 0.998 |
| **B₃,₂ champion** | 78 (51) | 0.661 / 0.634 | 3.328 / 3.102 | 5.45 | 0.998 |
| **TWIN98 from the champion seed** | 156 (72) | 0.740 / 0.712 | 3.978 / 3.746 | 5.33 | 0.996 |
| 3x+1 champion 12235060455 (first 200 of its 445 odd steps) | 200 (161) | 0.898 / 0.882 | 5.231 / 5.121 | 2.77 | 0.992 |
| 5x+1 seed 7 | 100 (94) | 0.876 / 0.833 | 5.224 / 4.983 | 2.25 | 0.987 |

C2 seeds 3, 5, 7 and 11 are the same orbit (3 → 5 → 7 → 11 → …). Their state statistics coincide, but their identities differ, because z₀ is different. The q = 1.29 and ρ = 5.98 spike on u₀ = 11 is an early small-number step. Small numbers do that; the tail settles at 0.733 and 4.34.

### E1.2 The theorem behind the numbers

**Theorem E1.1 (floor PROVED; ceiling CONDITIONAL).** Take a fixed-ratio expansive map, p > q ≥ 2 coprime, with bounded letters and a fixed seed z₀, and let κ = log q / log p (for the variable-halving maps, κ = K log q / (U log p)). Then:

1. **The model is a floor (PROVED).** rad(ABC) divides rad(pq)·z₀·|Cₜ|·zₜ, so

   ρₜ ≥ ρ_sf(t) := 2 log(ABC) / [log rad(pq) + log z₀ + log|Cₜ| + log zₜ].

   This holds at every step. Measured: ρ − ρ_sf ≥ 0 at every factored step of all seven orbits, with mean gaps from +0.004 to +0.17, and the largest belongs to small-seed C2, where small squares show up.
2. **Its limit is below 6 (PROVED, algebra).** With |Cₜ| ≍ pᵗ (it is Cₜ = pᵗ·(z₀e^drift − z₀), and the drift has a nonzero limit off the ghosts) and log zₜ = t log(p/q) + O(1), the seeded closed form is

   ρ_sf ≈ 2(3U log p + 2h₀) / (2h₀ + U log(p²/q)),  h₀ = log z₀.

   This climbs from 2 at U = 0 to 6/(2 − κ) as U → ∞. Since κ < 1 for every expansive map, the limit is strictly below 6, and q → 1/(2 − κ) < 1. Numbers: C2 4.3825 / 0.7304, B₃,₂ and TWIN98 5.6947 / 0.9491, ratio 5/4 5.2694 / 0.8782.
3. **The ceiling (CONDITIONAL).** ρ ≤ 6/(2 − κ) + ε holds if z₀·Cₜ·zₜ keeps all but a vanishing fraction of its log in its radical. Measured, the state keeps 97 to 99.8% of its log in its radical.

The seeded closed form nails the big-seed orbits:

| orbit, last factored step | measured ρ | squarefree model | seeded closed form |
|---|---|---|---|
| B₃,₂ champion, t = 76 | 3.3284 | 3.3143 | 3.3285 |
| TWIN98, t = 156 | 3.9778 | 3.9567 | 3.9782 |
| C2 227-bit #0, t = 78 | 2.6631 | 2.6456 | 2.6486 |
| C2 u₀ = 3, t = 100 | 4.4139 | 4.3359 | 4.3482 |

**A yes-and on the brief's asymptotics.** They are right, but they are a floor that the champion hasn't reached yet. The champion is seed-dominated: U log(p²/q) = 180.6 nats against 2h₀ = 314. So it sits at 3.33, not at 5.69. Its twin, at twice the steps, has climbed to 3.98 along the same curve, with no kink at t = 78. This also corrects a word in Build 364: there I called 1/(2 − κ) a "trajectory ceiling". It is unconditionally a floor, and a ceiling only under near-squarefreeness.

---

## E2. The blindness theorem (`scripts/blind366.py`, `raw/E2.txt`)

**Theorem E2.1 (the twin, PROVED).** Write the centred B₃,₂ step as z ↦ (9z + d)/8 with d = −2 on z ≡ 2 and d = +2 on z ≡ 6 mod 8, and no step otherwise. The twin uses the same ratio with the full alphabet, d ≡ −z mod 8 and d ∈ {−3, …, 4}. On z ≡ 2 that choice is d = −2, and on z ≡ 6 it is d = +2. Hence:

- for every seed, the B₃,₂ orbit is a prefix of the TWIN98 orbit: the same zₜ, Cₜ and letters up to the B₃,₂ death time T;
- every TWIN98 orbit from z₀ ≥ 4 is eternal, integral and strictly increasing, since 9z + d ≥ 9z − 3 > 8z.

Checked on the champion: 78 matching steps, then the twin plays letter d = 1 and runs on to t = 500, increasing at every step.

**Corollary E2.2 (blindness, PROVED for the structural invariants).** Let Φ be any yes/no combination of the following, evaluated on an orbit prefix:

- the leg support {2, 3, ∞};
- the determinant's valuation at every prime, step by step (−3 at 2 and +2 at 3, for both maps);
- integrality of s₁ … sₜ;
- the sign of the slope degree;
- or any function of the identity triples (A, B, C) up to time t, such as radicals, qualities, curve discriminants, conductors and ratios.

Then Φ takes the same value on the B₃,₂ prefix and on the TWIN98 prefix, for every t ≤ T. So a rule of the form "Φ on the first t steps ⇒ the orbit dies" is false on TWIN98. That holds whenever the rule fires before T, because TWIN98 shows the same data and never dies.

For the threshold invariants specifically (q ≤ 1, ρ ≤ 6), the twin also satisfies them after T: measured to t = 156 (ρ ≤ 3.98, q ≤ 0.74), and asymptotically by E1.1 (the limits 0.949 and 5.69, CONDITIONAL on near-squarefreeness). C2 gives the same verdict at the slope 3/2, PROVED eternal in Build 321.

**What the brief guessed, confirmed and sharpened.** The separating fact is additive, but it has a precise multiplicative face, and that is worth knowing:

| k | B₃,₂ survivors mod 8ᵏ | fraction | single coset? | TWIN98 | C2 (odd domain) |
|---|---|---|---|---|---|
| 1 | 2 of 8 | 1/4 | **yes**: {v₂(z) = 1} = 2 + 4ℤ | all | all |
| 2 | 4 of 64 | 1/16 | no | all | all |
| 3 | 8 of 512 | 1/64 | no | all | all |
| 5 | 32 of 32,768 | 4⁻⁵ | no | all | all |
| 7 | 128 of 2,097,152 | 4⁻⁷ | n/a | all | all |

TWIN98 was checked to k = 6 and C2 to k = 20.

One step of survival is an exact-valuation condition: v₂(zₜ) = 1, a floor (v ≥ 1) minus a floor (v ≥ 2). The ledger sees it as "the numerator's depth is exactly 4". It is visible to an exact-valuation bookkeeping, and it is invisible to integrality, which only asks v ≥ 0.

But t steps of survival is the condition "v₂(zⱼ) = 1 for every j < t". That set is a union of 2ᵗ cosets of 8ᵗℤ that does not collapse to any single coset for t ≥ 2. Every individual modification chain (one word) sees exactly one coset (P0.2). The dying, the 4⁻ᵗ thinning, lives in how many words there are compared with how many classes there are. That count is digit arithmetic, not bundle arithmetic.

**The picture.** The bundle is a ladder of lattices, and each rung only knows its own floor. B₃,₂ asks the state to stand on a rung with the rung above it removed, every step, forever. The twin stands on the same rungs and is allowed to stray; it never dies. The open question is whether a positive integer can keep its 2-adic depth pinned at exactly 1 forever under z ↦ (9z ± 2)/8. Pillar 2 of the seam spec ("exact valuations, not congruences") was pointing at this; it is now pinned to a single number per step.

---

## Controls (`scripts/ctrl366.py`, `raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`)

| control | what it is | result | lethal for |
|---|---|---|---|
| contractive (2, 3) | z ↦ (2z − e)/3 | kill at t = 170 (bound 171.37); every \|z₀\| ≤ 20,000 within bound. **Time reversal:** each step read backwards is z = (3z′ + e)/2, a full-alphabet 3/2 expansion, so the death identity *is* a C2-type identity. Measured at the kill of z₀ = 10¹² + 39 (t = 67): ρ = 4.334 and q = 0.723, the C2 values (4.38, 0.73) rather than the contractive seedless ceiling (14.46, 2.41). | any curve invariant claimed to see the direction of the dynamics |
| contractive B₃ (3/4) | z ↦ (3z ± 1)/4 on odd z | all 20,002 odd \|z₀\| ≤ 20,001: 2 fixed ghosts (±1), the other 20,000 die at an even value; longest life 15 steps | sanity: the harness kills what must die |
| C1, base 4 | 4ᵐ = 2^(2m) | m ≤ 60: base-4 digits in {0, 1}; the step matrix [[2, 0], [0, 1]] has **one** leg; the identity 4ᵐ + 0 = 2^(2m) has B = 0, so the curve is singular (discriminant 0) | anything that never uses gcd(p, q) = 1: with one leg there is no curve to read |
| C3, ghosts | y = −5, y = −9 (centred z = ±2); u = −1 for C2 and 3x+1 | eternal, integral, fixed. The identity after dividing by \|z\| is the pure unit relation qᵗ + (pᵗ − qᵗ) = pᵗ. B₃,₂ ghosts: ρ = 5.51, 5.62, 5.94, 5.78, 5.91 and q up to 0.998 at t = 5 to 40; C2 ghost: ρ ≈ 5.30, q ≈ 0.996 | anything that never uses "integer and positive (y > 0)": the ghosts sit closer to the ρ = 6 wall than any honest orbit, and they live forever |
| 5x+1 cycles 13 and 17 | eternal bounded orbits | both cycles have the same lap shape (U, K) = (3, 7), and after the gcd both laps are **125 + 3 = 128**. Per-lap ρ = 7.15, 6.13, 6.47, 5.92, 5.90, 6.12 and q = 1.43, 1.09, 1.11, 1.005, 0.995, 1.03 | the threshold invariants: the only orbits that cross ρ = 6 or q = 1 are eternal cycles, so "crosses the wall" does not mean "dies", and "stays inside" does not mean "lives" |
| 5x+1 seed 7 | presumed divergent | ρ tail 4.98, q tail 0.83, inside the walls like everything else | |
| harness | `blindspot_harness.py --selftest` | SELFTEST PASSED | |

The 5x+1 row is the funniest. The curve ratio's wall at 6 is crossed by cycles, which are eternal and bounded. Diverging and dying orbits both stay well inside. A threshold on ρ separates "periodic" from "aperiodic", not "dies" from "lives".

---

## Audit 269 placement

| bucket | items |
|---|---|
| **A** (proved) | the integrality equivalence and the closed form of the product; one word ⇒ one coset; the contractive kill bound; TWIN98 extends every B₃,₂ orbit and is eternal from z₀ ≥ 4; blindness of every function of the prefix's multiplicative data (Corollary E2.2); the curve-ratio floor ρ ≥ ρ_sf; the limit 6/(2 − κ) < 6 and 1/(2 − κ) < 1 for every expansive map; time-reversal of contractive identities into 3/2 expansions; one-step survival ⟺ v₂(z) = 1 |
| **B** (computer-assisted) | the ledgers (120, 78 and 170 steps); survivor counts 2ᵏ of 8ᵏ (k ≤ 7) and the non-coset property (2 ≤ k ≤ 5); twin increase to t = 500; contractive kill on \|z₀\| ≤ 20,000; base-4 to m = 60 |
| **C** (measured) | E1 table: q and ρ on 9 orbits; the gap ρ − ρ_sf (mean +0.004 to +0.17); rad shares 0.97 to 0.998; ghost and cycle ratios |
| **Conditional** | ρ → 6/(2 − κ) from above (needs near-squarefreeness of z₀Cₜzₜ) |
| **Open** | whether any positive integer keeps v₂(zₜ) = 1 forever under z ↦ (9z ± 2)/8, equivalently whether the B₃,₂ survivor union contains a positive integer at every depth |

## Status ledger

| claim | tag |
|---|---|
| sₜ ∈ ℤ² ⟺ zₜ ∈ ℤ; product = [[(p/q)ᵗ, Cₜ/qᵗ], [0, 1]] | PROVED; COMPUTER-ASSISTED check on 3 ledgers, 0 failures |
| a fixed letter word has integral seeds = one class mod qᵗ | PROVED; checked on 256 + 16 words |
| contractive (2, 3) kills by log_{3/2}(\|z₀\| − 1) + 1 | PROVED; checked to \|z₀\| ≤ 20,000 and at 10³⁰ + 7 |
| B₃,₂ champion: v₂(numerator) = 4 on steps 1 to 77, 3 at step 78 | COMPUTER-ASSISTED |
| every B₃,₂ orbit is a prefix of an eternal TWIN98 orbit | PROVED; the champion checked to t = 500 |
| no yes/no function of prefix multiplicative data predicts B₃,₂ death | PROVED (Corollary E2.2) |
| twin and C2 satisfy q ≤ 1 and ρ ≤ 6 along the whole orbit | MEASURED (t ≤ 156 and 100); asymptotically CONDITIONAL |
| ρ ≥ ρ_sf at every step; limit 6/(2 − κ) < 6 | PROVED (floor and limit); MEASURED fit within +0.004 to +0.17 |
| k-step B₃,₂ survivors are 2ᵏ cosets of 8ᵏℤ, not one coset, for k ≥ 2 | COMPUTER-ASSISTED (k ≤ 5); the count 2ᵏ is PROVED from P0.2 |
| contractive death identities are 3/2 expansion identities reversed | PROVED (algebra); MEASURED ρ = 4.334 at the kill |
| 5x+1 cycles 13 and 17 share the lap triple 125 + 3 = 128 and cross ρ = 6 | COMPUTER-ASSISTED |
| a positive integer can keep v₂ = 1 forever under B₃,₂ | OPEN |

## Files

- Scripts:
  - `lib366.py`: maps C2, B32, TWIN98, the contractive controls, identities, curve stats;
  - `model366.py`: P0;
  - `frob_audit366.py`: E1, per orbit;
  - `fit366.py`: floor model and seeded closed form;
  - `blind366.py`: E2;
  - `ctrl366.py`.
  - All of them reuse `radheight364/scripts/radlib364.py` for timed factoring.
- Raw:
  - `P0.txt` / `.json`;
  - `E1_{c2_3, c2_5, c2_7, c2_11, c2_big0, c2_big1, b32_champ, twin_champ, c3x1_champ, c5x1_7}.txt` / `.json`;
  - `E1_fit.txt` / `.json`;
  - `E1_lane*.log`;
  - `E2.txt` / `.json`;
  - `CTRL.txt` / `.json`;
  - `CTRL_harness_selftest.txt`.
