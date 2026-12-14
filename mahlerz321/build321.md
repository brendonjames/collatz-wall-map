# Build 321: The 2·3ᵏ slivering tower, and the 3/2 tubes on one exact engine

**Folder:** `mahlerz321/`
- `scripts/`:
  - `tube32_321.py` (P0.1: the critical 3/2 tube);
  - `fresh321.py` (P0.2);
  - `dictionary321.py` (E1);
  - `znumber321.c` (E2: exact C engine);
  - `zcheck321.py` (an independent Fraction engine with open/closed endpoint flags);
  - `champ321.py` (record anatomy);
  - `sweep.sh`.
- `raw/`: `P0_tube32.txt`, `P0_fresh.txt`, `E1_dictionary.txt`, `E2_crosscheck.txt`, `E2_z_c{0,1}_d*.txt`, `E2_champions.txt`.

I synced from disk first: Build 305's base-(8/9) {0,1}-digit form, Builds 295/307/317's tube engines and the fresh-birth theorem, and Build 320.

A note on names: the brief's titles name people. Per the project rules, I call the two objects by their mechanics. They are **the half tube**, {(3/2)ᵗξ} ∈ [0, 1/2) for all t (λρ = 3/4), and **the critical 3/2 tube**, {(3/2)ᵗx} ∉ (1/3, 2/3) for all t (λρ = 1).

---

## Headline

1. **Your critical-tube counterexample is real (PROVED).** For every odd u₀ ≥ 3, the odd relay u ↦ (3u ∓ 1)/2 never stops, and its real limit ξ(u₀) puts the point x = ξ(u₀)/4 into the critical 3/2 tube forever.
   - That tube has λρ = (3/2)(2/3) = 1, a centred gap, p − q = 1, and the same sawtooth neutrality as B₃,₂'s (4/9, 5/9) tube. **Yet it has survivors above every ξ₀.**
   - On [4, 8] and [8, 16] the exact interval engine keeps **exactly 8 and exactly 16 pieces for all 500 steps**. That is one piece for each odd u₀ in range. Each piece shrinks onto its ξ(u₀)/4 like (2/3)ᵗ.
   - **Meta no-go:** any tube-emptiness argument that only uses λρ = 1, a centred gap and neutral sawtooth averages proves something false at (3, 2). A real proof for (9, 8) has to use something (3, 2) doesn't have.
2. **The dictionary (PROVED, tabulated for k = 0…6).** What (3, 2) lacks is **slivering**.
   - #406's exponent tree, the backward odd-preimage tree, base-5 #406, B₃,₂ and B₅ are all exact binary trees: each node has exactly 2 surviving children. They differ only in how many lifts each node has to choose from: 3, 3, 5, 8, 4.
   - The critical 3/2 relay has 2 lifts and keeps both: it never slivers, so every odd integer survives.
   - So the 2-adic sliver ratio (2 kept out of 8 for B₃,₂) is the invariant a proof has to lean on. The real place alone isn't enough.
3. **The half tube, swept exactly to ξ ≤ 10¹⁰ (COMPUTER-ASSISTED).**
   - The engine reduces each unit cell to **one interval and one integer sequence k_(t+1) = ⌈3k_t/2⌉** (PROVED). That makes it fast: 10⁹ cells in 32 s on 4 cores.
   - **Every ξ ∈ [1, 10¹⁰) leaves within 77 steps.** The deepest survival is **77 steps** (cell k = 5,328,275,054), and 75 below 10⁹. Record depths grow about 8 steps per decade, which matches the subcritical survival law P(T > t) ∝ (3/4)ᵗ visible in the histogram.
4. **Fresh-birth pruning holds for the half tube (PROVED, checked 400 of 400).** Only x ∈ [3m/2 + 3/4, 3m/2 + 3/2) can set records. All four records below 600 were set there.

---

## P0. Premise checks

### P0.1 The critical 3/2 tube has eternal survivors (`raw/P0_tube32.txt`, PROVED + COMPUTER-ASSISTED)

**The odd relay.**
- If u = 4k + 1, then (3u − 1)/2 = 6k + 1.
- If u = 4k + 3, then (3u + 1)/2 = 6k + 5.

Both are odd, so every odd integer relays forever (checked on all odd |u| ≤ 10001 as well). Starting from 3: 3, 5, 7, 11, 17, 25, 37, 55, 83, 125, 187, 281, 421, … The fixed points are ±1.

**The real limit.** Write u_(t+1) = (3/2)u_t + e_t/2 with e_t = −1 (u_t ≡ 1 mod 4) or +1 (u_t ≡ 3 mod 4). Then

  ξ(u₀) = u₀ + Σ_(t≥0) (2/3)^(t+1)·e_t/2,  and in general  (3/2)ᵗξ = u_t + Σ_(r≥0) (2/3)^(r+1)·e_(t+r)/2.

The tail sum lies in [−1, 1]. Its first term is −1/3 when u_t ≡ 1 mod 4 and +1/3 when u_t ≡ 3 mod 4, so:
- u_t ≡ 1 (mod 4) ⇒ (3/2)ᵗξ ∈ [u_t − 1, u_t + 1/3], which is [0, 4/3] mod 4;
- u_t ≡ 3 (mod 4) ⇒ (3/2)ᵗξ ∈ [u_t − 1/3, u_t + 1], which is [8/3, 4] mod 4.

Either way, {(3/2)ᵗ·ξ/4} ∈ [0, 1/3] ∪ [2/3, 1] for every t. ∎ Also ξ(u₀) ∈ [u₀ − 1, u₀ + 1].
- ξ(3) = 3.24454100573…, ξ(5) = 4.86681150862…, ξ(7) = 7.30021726296…
- All odd u₀ ≤ 99 were checked against exact enclosures to depth 48.

**The exact interval run.** Retention is closed, [0, 1/3] ∪ [2/3, 1], computed with Fractions.

| block (x = ξ/4) | t = 0 | t = 1 | t = 2 | t = 5 … 500 | width W₅₀₀ (x₀ units) |
|---|---|---|---|---|---|
| [4, 8] | 5 pieces | 7 | 8 | **8** at every logged t | 2.4·10⁻⁸⁸ |
| [8, 16] | 9 | 13 | 15 | **16** | 4.8·10⁻⁸⁸ |

The 8 surviving pieces on [4, 8] sit at ξ = 16.43, 19.02, 21.09, 23.59, 24.64, 26.97, 28.52, 31.63. Those are ξ(17), ξ(19), …, ξ(31), one per odd u₀ in (16, 32).
- W_t falls exactly like (2/3)ᵗ. Each piece keeps a constant width in its own moving coordinates, while the pieces' positions in x₀ converge to points.
- **The tube never goes extinct. It narrows onto exactly the integer-relay points and nothing else** (MEASURED to t = 500: no extra piece appears).

**Why it's critical and still alive.** Every condition that Build 295 gave for a critical tube holds:
- λ = 3/2 and ρ = 2/3, so λρ = 1;
- the gap is centred;
- p − q = 1.

Your read is exactly right: the real place can't tell this tube from B₃,₂'s.

**The meta no-go (PROVED, as a counterexample).** Take any argument that, from λρ = 1, a centred gap and neutral sawtooth averages alone, concludes "the tube is empty above some ξ₀". That argument is false, because (3, 2) satisfies every hypothesis and has survivors ξ(u₀)/4 → ∞. So a proof for the (9, 8) tube has to use a feature that (3, 2) lacks. E1 names that feature.

### P0.2 Fresh-birth pruning on the half tube (`raw/P0_fresh.txt`, PROVED + checked)

If x = 3y/2 and {y} < 1/2, then x's orbit is y's orbit shifted by one step. So x survives exactly one step less than y. Therefore, once (0, B] holds no survivor past T, the part of (B, 3B/2] whose preimage y had {y} < 1/2 dies by T − 1. Only the **fresh** part can set a record: x = 3y/2 with {y} ∈ [1/2, 1), that is, x ∈ [3m/2 + 3/4, 3m/2 + 3/2).

Exact check on every cell [k, k + 1/2), k = 2…600, split at the fresh boundaries:
- 400 of 400 non-fresh sub-pieces have depth exactly one less than their preimage;
- all four records (k = 2, 4, 53, 149, depths 3, 12, 25, 29) were set by the fresh part.

**The endpoint subtlety you flagged.** The half-open [0, 1/2) and the closed relaxation [0, 1/2] really do differ.
- A point that lands exactly on n + 1/2 is removed in the half-open tube. In the closed tube it lives one more step: it dies if n is even (it goes to 3/4) and continues if n is odd (it goes to 1/4).
- Both are run exactly. The closed survivors contain the half-open ones, so closed extinction on a range implies half-open extinction there.

---

## E1. The slivering dictionary (`raw/E1_dictionary.txt`, PROVED + tabulated k = 0…6)

**The common mechanism (PROVED).** Each object is a tree. At level k a node has a fixed number of lifts to level k + 1, and **exactly 2 of them survive at every node**.

- **#406, base 3.** 2 has order 2·3ᵏ mod 3^(k+1) (it generates every unit). The residues mod 3^(k+1) with k + 1 trits in {0, 1} and last trit 1 number 2ᵏ. Each is 2ⁿ for exactly one n mod 2·3ᵏ.
  - Going up one level: the three lifts n + j·2·3^(k−1), j = 0, 1, 2, multiply 2ⁿ by 2^(j·2·3^(k−1)) ≡ 1 + j·w·3ᵏ (3 ∤ w). So the new top trit runs through all three values, and **exactly one lift (trit 2) dies**.
- **#406, base 5.** The same argument with 2 of order 4·5ᵏ: 5 lifts, the top digit runs through all five values, and 2 survive.
- **Backward odd-preimage tree.** x′ = (2ᵃx − 1)/3 needs 2ᵃx ≡ 1 mod 3, which fixes a mod 2. Mod 6, the three admissible a give 2ᵃx ≡ 1, 4, 7 mod 9, so x′ ≡ 0, 1, 2 mod 3. **Exactly one is a multiple of 3**, which is a dead end with no preimages.
- **B₃,₂.** A residue mod 8ᵏ running k relay steps has 8 lifts, and exactly the two letters' digits survive: (3 − z) & 7 and (7 − z) & 7.
- **B₅:** 4 lifts, 2 survive. **B₅,₃'s long relay:** 16 lifts, 2 survive.

**The table** (every count exact, by enumeration):

| level k | #406 base 3: classes mod 2·3ᵏ kept | backward words kept / admissible (from 1; same from 5, 7) | base-5 #406: mod 4·5ᵏ | B₃,₂: mod 8ᵏ | B₅: mod 4ᵏ | critical (3,2): mod 2ᵏ |
|---|---|---|---|---|---|---|
| 0 | 1 / 2 | 1 / 1 | 1 / 4 | 1 / 1 | 1 / 1 | 1 / 1 |
| 1 | 2 / 6 | 2 / 3 | 2 / 20 | 2 / 8 | 2 / 4 | 1 / 2 |
| 2 | 4 / 18 | 4 / 6 | 4 / 100 | 4 / 64 | 4 / 16 | 2 / 4 |
| 3 | 8 / 54 | 8 / 12 | 8 / 500 | 8 / 512 | 8 / 64 | 4 / 8 |
| 4 | 16 / 162 | 16 / 24 | 16 / 2500 | 16 / 4096 | 16 / 256 | 8 / 16 |
| 5 | 32 / 486 | 32 / 48 | 32 / 12500 | 32 / 32768 | 32 / 1024 | 16 / 32 |
| 6 | 64 / 1458 | 64 / 96 | 64 / 62500 | 64 / 262144 | 64 / 4096 | 32 / 64 |
| **kept per node** | **2 of 3** | **2 of 3** | **2 of 5** | **2 of 8** | **2 of 4** | **2 of 2** |

**How far the isomorphism goes, and where it stops.**
- **Yes:** as rooted trees, all of them are the full binary tree, because every node keeps exactly 2 children. #406's exponent tree and the backward-preimage tree slice at the same rate, (2/3)ᵏ. You can match them node for node.
- **It stops here:** they're the same *shape*, not the same *question*.
  - #406 asks whether one specific branch, the 2-adic sequence n, n, n, … read at every level, stays in the tree forever.
  - The backward tree asks nothing like that. Every non-multiple of 3 has infinitely many live backward words, so that tree is never in danger. The hard Collatz question is forward.
  - B₃,₂ asks whether some branch is the 2-adic expansion of an ordinary positive integer: finitely many nonzero digits, or Build 305's "negative integer in the digit set".
- So the dictionary transfers **counting and density statements** across all the objects. It doesn't transfer the pointwise statements, and those are the empty cell.

**The two controls that don't sliver.**
- **Critical (3, 2):** after the first step both odd lifts survive, so the tree is the whole 2-adic odd tree. Every odd integer is a branch, which is exactly P0.1's infinitely many survivors. **Sliver ratio 2 of 2 ⟺ integer survivors everywhere.**
- **Base 4:** 2 isn't a unit mod 4, so there's no exponent tree. 2^(2m) = 4ᵐ is always a digit-{0,1} number (in [0, 200), 193–199 of the n pass at every level), and the family of solutions is infinite. This is the commensurable degeneration.

**The 2-adic budget (HEURISTIC).** Among integers up to X, those running m relay steps number about X·(kept/lifts)ᵐ:
- X·(1/4)ᵐ for B₃,₂;
- X·(1/2)ᵐ for B₅;
- X·1 for (3, 2).

Only the last never thins out. That is the cleanest way to say why (9, 8) can plausibly be empty and (3, 2) can't. It is also the clearest pointer: **the missing ingredient in any tube proof is the 2-adic sliver factor (1/4 per step), which the real tube alone never sees.**

---

## E2. The half tube {(3/2)ᵗξ} ∈ [0, 1/2), swept exactly

### The reduction (PROVED)

The allowed part of the unit cell [k, k + 1) is [k, k + 1/2). Under x ↦ 3x/2 it becomes an interval of length 3/4, which meets the allowed set in **at most one piece**:
- k even: the image is [3k/2, 3k/2 + 3/4), and only [3k/2, 3k/2 + 1/2) survives;
- k odd: the image is [(3k−1)/2 + 1/2, (3k−1)/2 + 5/4), and only the part in [(3k+1)/2, (3k+1)/2 + 1/4) survives.

So every surviving piece lives in the cell k_(t+1) = ⌈3k_t/2⌉. Its offset δ ∈ [A/D, B/D), with D = 2^(t+1), moves exactly by

  ε = k_t mod 2,  A′ = max(3A − εD, 0),  B′ = min(3B − εD, D),  D′ = 2D.

Every number stays ≤ 2^(t+2). That is pure integer arithmetic, with no rounding anywhere. The piece dies when A′ ≥ B′ (half-open) or A′ > B′ (closed).
- In the closed case, a k-odd step with A = 0 also leaves the single point (3k−1)/2 + 1/2. The engine follows it exactly.

**In your language:** a positive ξ survives forever ⟺ the integer orbit k_(t+1) = ⌈3k_t/2⌉ from k₀ = ⌊ξ⌋ has a parity word ε₀ε₁ε₂… with every tail sum Σ_s ε_(t+s)(2/3)ˢ < 3/2.
- In particular **"11" is forbidden**, because 1 + 2/3 > 3/2. So is any tail heavy enough, such as 101001 (1 + 4/9 + 32/243 = 1.58). Most records die on a final "11". The 10¹⁰ champion dies on "101001"
- The ones must be sparse, while ⌈3k/2⌉ orbits look like fair coins.

### Cross-check (`raw/E2_crosscheck.txt`)

`zcheck321.py` runs the plain tube with no reduction: Fraction endpoints, explicit open/closed flags, every unit cell [k, k + 1).
- For k = 1…400, the whole depth histogram matches `znumber321.c` for both half-open and closed.
- An early version disagreed on the closed variant, because a second closed point-branch overwrote the depth of the first. The check caught it, and the engine was fixed before any sweep.

### Results (`raw/E2_z_c0_d*.txt`, half-open; the closed variant is in E2.4)

| range of ⌊ξ⌋ | deepest survival T_max | record cell | wall |
|---|---|---|---|
| [1, 9] | 12 | 4 | — |
| [10, 99] | 25 | 53 | — |
| [100, 999] | 29 | 149 | — |
| [10³, 10⁴) | 39 | 8,101 | — |
| [10⁴, 10⁵) | 38 | 12,152 | — |
| [10⁵, 10⁶) | 47 | 690,773 | 0.04 s |
| [10⁶, 10⁷) | 58 | 9,547,742 | 0.3 s |
| [10⁷, 10⁸) | 60 | 60,983,717 | 3.1 s |
| [10⁸, 10⁹) | **75** | **396,683,704** | 32 s |
| [10⁹, 10¹⁰) | **77** | **5,328,275,054** | 320 s |

**Every ξ ∈ [1, 10¹⁰) leaves the half tube within 77 steps (COMPUTER-ASSISTED, exact; no overflow flags anywhere).**
- ξ ∈ (0, 1) is excluded, because cell 0 contains ξ → 0⁺, which survives about log_(3/2)(1/ξ) steps.

**The survival law (MEASURED, exact on residue classes).** The fraction of cells dying at step 2, 3, 4, 5, 6, 7, 8 is 1/4, 1/8, 1/8, 1/8, 3/32, 9/128, 7/128. From there the histogram falls by a ratio that hovers at **3/4 per step** (0.750, 0.750, 0.778, 0.714, 0.750, 0.767, … on [1, 10⁷], averaging 0.749 over 25 steps). 3/4 is λρ.
- So P(T > t) ≈ c·(3/4)ᵗ, and T_max(X) ≈ log_(4/3) X, which is **8.0 steps per decade** (HEURISTIC).
- Measured: 29 → 75 from 10³ to 10⁹, which is 7.7 per decade.
- That is the O(log X) extinction you predicted for a subcritical tube.

### E2.4 Closed relaxation [0, 1/2]

The closed relaxation gives the same records, each lasting 1–4 steps longer. The extra life comes from the exact half-points n + 1/2 with n odd.

| range | closed T_max | record cell |
|---|---|---|
| [1, 9] | 14 | 4 |
| [10, 99] | 26 | 53 |
| [100, 999] | 31 | 149 |
| [10³, 10⁴) | 43 | 8,101 |
| [10⁴, 10⁵) | 42 | 12,152 |
| [10⁵, 10⁶) | 48 | 690,773 |
| [10⁶, 10⁷) | 62 | 4,607,950 |
| [10⁷, 10⁸) | 64 | 99,308,813 |
| [10⁸, 10⁹) | **77** | 396,683,704 |

The closed tube contains the half-open one, so **every ξ ∈ [1, 10⁹) leaves even [0, 1/2] within 77 steps**. That certifies the half-open statement on that range twice over.

### Record anatomy (`raw/E2_champions.txt`)

Every record's live piece has width at most (1/2)(2/3)ᵗ in ξ: at k = 396,683,704 it is **[396683704.1326733827…, +2.3·10⁻¹⁴)**.
- Its parity word is 17 ones in 75 letters (density 0.23), with no "11" until the fatal last pair. The 10¹⁰ champion k = 5,328,275,054 has 17 ones in 77 letters and never contains "11" at all: it dies on the heavy tail 101001.
- From k = 149 on, the record words have one-density 0.19–0.25. A survivor has to keep the 1s sparse for as long as it lives.

### Side by side

| tube | λρ | 2-adic sliver | outcome |
|---|---|---|---|
| half tube, (3/2), [0, 1/2) | 3/4 (subcritical) | — | every ξ ∈ [1, 10¹⁰) dies within 77 steps; records +8 per decade |
| B₃,₂ critical (9/8), gap (4/9, 5/9) | 1 | 2 of 8 | finite, heavy-tailed: 226,797-step records; one cell alive at t = 460,050 (317) |
| critical (3/2), gap (1/3, 2/3) | 1 | 2 of 2 (none) | **never extinct: one eternal point per odd integer** |

---

## Controls

| Control | Result |
|---|---|
| **Base-4 commensurable tower** | No unit, no exponent tree: 2^(2m) = 4ᵐ always passes, an infinite family. The dictionary flags it as degenerate, correctly |
| **Base-5 tower 4, 20, 100, 500, …** | Exact 2-of-5 tree (table). It slivers faster than base 3 |
| **B₅** | 2-of-4 sliver; its real tube is extinct on [4, 4096] (317), consistent with "slivering ⇒ thinning" |
| **B₅,₃** | 2-of-16 long relay, subcritical (1/109, Build 307). It grows by mixed steps, which no tube sees |
| **Negative ghosts −5, −9** (and ±1 for the 3/2 relay) | The constant-letter branches of each tree. They are infinite branches that are not positive integers. For the 3/2 relay, u = 1 is a fixed point with ξ(1) = 0, the trivial survivor |
| **Rational ghosts** | A periodic parity word with no "11", such as (100)^∞, gives a perfectly good offset δ: it is a 2-adic phantom, the analogue of −5 and −9. Whether a positive integer orbit of ⌈3k/2⌉ can follow such a word forever is exactly the OPEN question. Every rational in [1, 10¹⁰) is covered by the sweep. I did not attempt a general argument |
| **Endpoint flags** | Half-open and closed are both exact; closed ≥ half-open everywhere, as it must be |

---

## Verdict

1. **The critical (3, 2) point-survivor theorem (PROVED).** λρ = 1, a centred gap and sawtooth neutrality do not force extinction, because every odd integer gives an eternal survivor ξ(u₀)/4. Any generic p − q = 1 tube proof must separate (9, 8) from (3, 2). The thing that separates them is the 2-adic sliver.
2. **The 2·3ᵏ dictionary (PROVED).** #406, the backward preimage tree, base-5 #406, B₃,₂ and B₅ are all exact "2 children per node" trees inside 3-, 3-, 5-, 8- and 4-lift trees. They share shape and density, not their pointwise questions.
3. **The half tube (COMPUTER-ASSISTED).** It reduces exactly to one interval plus the ⌈3k/2⌉ orbit. Every ξ ∈ [1, 10¹⁰) dies within 77 steps, the records grow about 8 per decade (the (3/4)ᵗ law), and fresh-birth pruning holds.
4. The empty cell is still empty. The 3/2 example tells us which ingredient a tube proof has to use.

### Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Critical (3, 2) tube has eternal survivors ⇒ generic critical-tube arguments fail | PROVED | A (meta no-go) | — | No (constrains attacks on it) |
| Exact 2-of-p slivering for #406 (p = 3, 5), backward preimages, B₃,₂, B₅ | PROVED + tabulated | A | — | No |
| Dictionary transfers density, not pointwise questions | PROVED (by the controls) | A | — | No |
| Half-tube reduction to ⌈3k/2⌉ + one interval; no "11" in a survivor's parity word | PROVED | A | — | No |
| Fresh-birth pruning for the half tube | PROVED + checked | A | — | No |
| Half tube: every ξ ∈ [1, 10¹⁰) dies within 77 steps | COMPUTER-ASSISTED | D | finite window | No |
| (3/4)ᵗ survival law, 8 steps per decade | MEASURED / HEURISTIC | C | — | No |
| (3, 2) tube: exactly 8 / 16 pieces on [4, 8] / [8, 16] to t = 500 | COMPUTER-ASSISTED | D | — | No |
| Does any ξ > 0 stay in the half tube forever? | OPEN | — | aperiodic | a cousin of the cell |

### Standing benchmarks after Build 321

| Benchmark | Before | After 321 |
|---|---|---|
| Critical-tube meta no-go | — | **(3, 2) counterexample: λρ = 1 + neutrality ⇏ emptiness** |
| Half tube {(3/2)ᵗξ} ∈ [0, 1/2) | — | **every ξ ∈ [1, 10¹⁰) exits within 77 steps; record 75 steps below 10⁹** |
| Slivering dictionary | informal (305) | **exact 2-of-p trees, k ≤ 6, five objects + two controls** |
| B₃,₂ / #406 floors | as at 320 | unchanged |
| Wall break | No | **No** |
