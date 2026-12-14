# Build 331: Weight 4 is closed for every (i, j). The only two-bit values of ternary weight 4 are 40, 768, 1056 and 2304. Weight 6 is empty whenever i ≤ 300

Folder: `twobitfold331/`
- `scripts/fold331.c`: the gap fold engine, in a main build (exponent residues mod 7776) and a small-clock build `-DSMALL` (residues mod 144) for the 3-power gaps.
- `scripts/classes331.py`: class generator for fold classes, exact gaps and the 3-power tail.
- `scripts/lift331.py`, `scripts/lifttail331.py`: the 2-adic / Fermat lifters.
- `scripts/plant331.py`: planted large-i controls.
- `scripts/w6sweep331.py`: weight 6, fixed i.
- `scripts/clocks331.py`, `scripts/census331.py`.
- Everything else is in `raw/`.

Loaded from disk:
- `twobit318/` (`build318.md`, `scripts/lens318.py`, `scripts/fixedi.py`);
- `cosetsieve311/raw/P0_catalog.json`;
- `milestone320/build320.md` (weight 2 closed for all exponents);
- `harness294/`.

## The short version

1. **Your lever 3 is the backbone, and it turns the two-variable core into a finite fold.**
   - From 2ⁱ(1 + 2ᵐ) = 3^a₁ + 3^a₂ + 3^a₃ + 3^a₄, the bottom exponent is pinned: **a₁ = v₃(1 + 2ᵐ)**. That is 0 when m is even and 1 + v₃(m) when m is odd. It holds because the bracket 1 + 3ˣ + 3ʸ + 3ᶻ is 1 mod 3.
   - So every gap m reduces to **Q·2ⁱ = 1 + 3ˣ + 3ʸ + 3ᶻ**, with Q = (1 + 2ᵐ)/3^a₁. That's a three-power equation with a multiplier.
   - Everything a congruence sieve needs about m is m mod 7776 = 2⁵·3⁵. So I folded over **m**, not i.
   - Inside each class, the 3-adic pin fixes i mod 2·3ᵏ. I then split i over its classes mod 7776, which pins 2ⁱ exactly at every prime whose 2-clock divides 7776.
   - The three free exponents are found by a 3-sum against a precomputed table of all pair sums.
2. **The main fold kills 7,753 of the 7,760 gap classes outright (COMPUTER-ASSISTED, 294 s).** Every one of the 47 survivors has a name:
   - the anchors 768 (m ≡ 1, i ≡ 8) and 2304 (m ≡ 3, i ≡ 8);
   - their mirror images at m ≡ −1, −3, and the diagonal ghost at m ≡ 0 (2⁷ + 2⁷ = 256 = 1 + 3 + 9 + 243);
   - a repeated-exponent ghost at m ≡ ±9: 19·2⁶ = 1216 = 1 + 3⁵ + 3⁵ + 3⁶, a solution of the relaxed equation with a digit 2.
3. **Your lever 2 is what finishes them.** Lift the exponent residues 2-adically. Since i is large, the bracket is 0 mod 2^(e+2), and the Fermat-type primes 257 (3-clock 256) and 1153 (3-clock 576) switch on along the way.
   - The ghosts die at e = 6, and the anchor copies and mirrors at e = 7–8.
   - So in the anchor classes the true solutions survive only at their own small i, exactly as you predicted. The lift needs i ≥ 10.
4. **The 3-power gaps (243 | m, m odd) needed one new fact (PROVED).** For m = 3^(a₁−1)·u with a₁ ≥ 6, **Q mod 3⁵ depends only on u, never on a₁**. Expanding 1 − (1−3)ᵐ binomially gives Q ≡ u·Σ_(n≤6) 3^(n−1)/n mod 3⁵.
   - With the small-clock primes (both clocks dividing 288: 5, 7, 13, 17, 19, 37, 73, 97, 193, 577), the tail is (a₁ mod 144) × (u mod 7776) = **373,248 classes, swept in 12 s**.
   - 414 survivors came out, and **all 414 die at e = 6**, killed by 1153 alone.
   - That looked too clean, so I checked it. The 24,768 lifted states reach only 360 of the 1,153 residues, and never 0. The same 1153 code keeps the true anchors alive when the 2-adic test is off, so this is structure, not a bug.
5. **Exact gaps m ≤ 1000, every i (COMPUTER-ASSISTED).**
   - Only m = 1, 3, 9 leave survivors, and all lift to death.
   - A direct check of i ≤ 11 returns exactly 40 (m = 2), 768 (m = 1), 1056 (m = 5) and 2304 (m = 3).
6. **Theorem (COMPUTER-ASSISTED): wt₃(2ⁱ + 2ʲ) = 4 ⟺ 2ⁱ + 2ʲ ∈ {40, 768, 1056, 2304}, for all (i, j) ∈ ℕ².**
   - The fold covers i ≥ 10 for every j.
   - Build 318 covers i ≤ 300 for every j.
   - The two overlap on 10 ≤ i ≤ 300 and agree there.
7. **Weight 6.**
   - **Pins (PROVED):** o ∈ {2, 6} ⇒ i = 1; o = 3 ⇒ i = 2; o ∈ {1, 5} ⇒ i ≥ 3; o ∈ {0, 4} is impossible.
   - **Theorem (COMPUTER-ASSISTED):** weight 6 is empty for every i ≤ 300, at every j. That covers i = 1, 2 (13 and 14 certificates) and all 298 values 3 ≤ i ≤ 300 (at most 23 certificates each).
   - i ≥ 301 is **OPEN**. The reason is cost (§E2), not a ghost.
8. **Weight 9 is OPEN at this budget.** Odd weight forces i = 0 (318), so the fold has no i at all. But the 8-term relative sum needs a 4 + 4 meet-in-the-middle of about 1.9·10⁷ per class, and the 3-power tail has 124k classes, which comes to roughly 10 hours.

---

## P0

### P0.1 Clocks (`raw/P0_1_clocks_raw.txt`, `scripts/clocks331.py`)

I searched every prime below 10⁸ from scratch, testing 2⁷⁷⁷⁶ ≡ 1 and 3⁷⁷⁷⁶ ≡ 1.

**Both clocks divide 7776: 17 primes.** Each is listed as (2-clock, 3-clock):

| prime | clocks | prime | clocks | prime | clocks |
|---|---|---|---|---|---|
| 5 | (4, 4) | 37 | (36, 18) | 433 | (72, 27) |
| 7 | (3, 6) | 73 | (9, 12) | 487 | (243, 486) |
| 13 | (12, 3) | 97 | (48, 48) | 577 | (144, 48) |
| 17 | (8, 16) | 109 | (36, 27) | 1297 | (648, 162) |
| 19 | (18, 18) | 163 | (162, 162) | 2593 | (81, 648) |
| | | 193 | (96, 16) | 3889 | (648, 81) |

**Corrections to the brief's list.**
- **257 and 65537 are not in the smooth core.** Their 2-clocks (16, 32) divide 7776, but their 3-clocks are 256 and 65536. They join through the 2-adic lift (lever 2), not the core. 17's 3-clock is 16, so 17 does sit in the core.
- 487 has 2-clock 243 and 3-clock 486.
- Three primes the brief didn't list also qualify: 1297, 2593 and 3889.

**Sizing (HEURISTIC).** The product of the 17 core primes is about 10³⁵·³. The residue space of (four exponents, i, j) mod 7776 is about 10²³·³. That 10¹² margin is why a full fold can close everything except structured families.

**Coupling (lever 2) in the lifter.** These primes have 2-clock dividing 7776 and 3-clock of the form 2ᵉ·3^≤5: 257, 1153, 10369 and 65537, in addition to the core. At level e, exponents are known mod 2ᵉ·243. This pins 3ˣ mod 2^(e+2) and mod every such prime exactly, while 2ⁱ and Q are pinned by the class.

### P0.2 Soundness

| control | expected | result |
|---|---|---|
| exact m = 1..12, 2-adic OFF (`raw/P0_2_anchors_2adic_off.txt`) | 40, 768, 1056, 2304 survive in their exact classes | ✓ (m, i) = (2, 3), (1, 8), (5, 5), (3, 8). Plus the m = 9 digit-2 ghost |
| same, N = 7 (`raw/P0_2_anchors_N7.txt`) | 40 and 1056 die (v₂ = 3, 5); 768 and 2304 live (v₂ = 8) | ✓ |
| small-clock build, 2-adic OFF | the same four anchors | ✓ |
| lifter with the 2-adic test OFF on the four anchors (`raw/P0_2_lifter_anchor_control.txt`) | must survive 257, 1153 and every other prime | ✓ alive at e = 9 |
| **planted large-i solutions** (`raw/P0_2_planted.txt`): x, y random; z solved so that 1 + 3ˣ + 3ʸ + 3ᶻ ≡ 0 mod 2²⁰; i₀ random; Q defined to fit | the fold finds the plant at i₀ with the right residues; the lift keeps it to e = 16 | ✓ 4/4 (z up to 203,579), all alive at e = 16 |
| tail Q formula vs exact (1 + 2ᵐ)·3^(−a₁) mod 1153, 2,000 random (a₁, u) | identical | ✓ 0 mismatches |

**Your partial-leaf ancestors.** With mod 2^large on, the leaves of 40 (E = {0, 1, 2, 3}) and 1056 (E = {1, 4, 5, 6}) die at N = 7. The leaves of 768 (E = {1, 2, 3, 6}) and 2304 (E = {2, 3, 4, 7}) die at e = 8. That's 2¹⁰ with 257 and 1153.

---

## E1. Weight 4

### The reduction (PROVED)

- 2ⁱ + 2ʲ = 2ⁱ(1 + 2ᵐ). The sum of four powers of 3 is 3^a₁·(1 + 3ˣ + 3ʸ + 3ᶻ), with x, y, z ≥ 1, so the bracket is 1 mod 3.
- Hence a₁ = v₃(1 + 2ᵐ): 0 if m is even, and 1 + v₃(m) if m is odd (2 ≡ −1 mod 3, and each extra factor of 3 in m adds exactly one).
- Put Q = (1 + 2ᵐ)/3^a₁. Then **Q·2ⁱ = 1 + 3ˣ + 3ʸ + 3ᶻ**.

### The fold (`scripts/fold331.c`)

**Class.** m mod 7776, for m even or 243 ∤ m. That gives:
- a₁ exactly;
- Q mod every core prime, since 2ᵐ mod G needs only m mod the 2-clock;
- Q mod 3^(6−a₁), from 2ᵐ mod 3⁶, which needs m mod 486.

So the class supports 3-adic depth k = 5 − a₁.

**Leaf.** E′ is the set of relative exponents ≤ k, exactly, with |E′| ≤ 3. Put T = Σ_(E′) 3ˣ.
- **3-adic pin:** 2ⁱ ≡ (1 + T)/Q mod 3^(k+1). Since 2 generates the units mod 3ⁿ, this fixes i mod 2·3ᵏ.
- **Split:** every i mod 7776 in that progression.
- **Targets:** the free sum S ≡ Q·2ⁱ − 1 − T mod G for each core prime, and S ≡ −1 − T mod 2⁷ (the 2-adic test, valid for i ≥ 7).

**Search.** Free exponents are residues mod 7776, with order, size and distinctness all dropped (relaxation). A 3-sum loops z over 7,776 values against a 30-million-entry pair-sum table keyed mod R₁ = 2⁷·5·7·13·17·19·37·73·97·109·487. Hits are verified mod 163, 193, 433, 577, 1297, 2593 and 3889.

**Result (`raw/E1_fold_N7.txt`).** 7,760 classes and 5,349,888 queries, in 293.6 s on 4 threads. **7,753 classes are dead.** The 7 that are alive hold 47 survivors:

| class | survivors | what it is |
|---|---|---|
| m ≡ 1, i ≡ 8 | E′ = {1, 2}, z ≡ 5 | 768 = 3(1 + 3 + 9 + 243) |
| m ≡ 3, i ≡ 8 | E′ = {1, 2}, z ≡ 5 | 2304 = 9(1 + 3 + 9 + 243) |
| m ≡ 0, i ≡ 7 | E′ = {1, 2, 5} | diagonal ghost: 2⁷(1 + 1) = 256 = 1 + 3 + 9 + 243 |
| m ≡ −1, i ≡ 9; m ≡ −3, i ≡ 11 | E′ = {1, 2}, z ≡ 5 | mirror images of 768 and 2304 (i and j swapped) |
| m ≡ ±9 | 21 each | digit-2 ghost 19·2⁶ = 1 + 2·3⁵ + 3⁶ and its twists by 3^3888 |

**Lift (`raw/E1_fold_lift.txt`).** Every survivor dies:
- the ghosts at e = 6;
- the diagonal at e = 7;
- the anchor copies and mirrors at e = 8.

The deepest test used is mod 2¹⁰, so the fold is valid for **i ≥ 10**.

### The 3-power gaps (`raw/E1_tail_N6.txt`, `raw/E1_tail_lift.txt`)

**Lemma (PROVED).** Let m = 3^(a₁−1)·u with 3 ∤ u and a₁ ≥ 6. Then Q ≡ u·Σ_(n=1..6) 3^(n−1)/n (mod 3⁵).

**Proof.**
- 1 + 2ᵐ = 1 − (1 − 3)ᵐ = Σ_(n≥1) (−1)^(n+1)·C(m, n)·3ⁿ.
- Divide by 3^a₁, using C(m, n) = (m/n)·C(m−1, n−1). Term n becomes u·(−1)^(n+1)·C(m−1, n−1)·3^(n−1)/n.
- For n ≥ 7, 3^(n−1)/n is 0 mod 3⁵.
- For n ≤ 6, C(m−1, n−1) = Π_(t<n)(−1 + m/t) ≡ (−1)^(n−1) mod 3^(a₁−2), and the error times 3^(n−1)/n has v₃ ≥ a₁ − 1 ≥ 5.

So the a₁-dependence drops out. Checked numerically for a₁ = 6..29.

**Small-clock fold.**
- Primes with both clocks dividing 288: 5, 7, 13, 17, 19, 37, 73, 97, 193, 577. Exponents mod 144, 2-adic mod 2⁶, i mod 2592.
- Class = (a₁ mod 144, u mod 7776). The primes see a₁ only mod 144, and m mod 288 is fixed by a₁ mod 8 and u mod 32.
- Q mod 3⁵ comes from the lemma, so depth k = 4.
- 373,248 classes and 89.6 M queries in **12 s**. 180 classes alive, 414 survivors.

**Tail lift.** a₁ is lifted mod 2ᵉ·9 alongside the exponents, so 257 and 1153 can see 3^(−a₁).
- **All 414 die at e = 6.**
- With the primes off, the 2-adic lift kills nothing (414/414 alive at e = 9), and 1153 alone kills all 414.
- The 24,768 states reaching the 1153 test hit only 360 distinct residues, never 0. Uniform residues would have let about 21 through.

### E1.1 Exact gaps m ≤ 1000 (`raw/E1_1_*.txt`)

- 1,000 exact classes (Q exact, depth 5) in 4.6 s. Survivors only at m = 1, 3, 9, and all 11 die in the lift (valid for i ≥ 9).
- Direct check of i ≤ 11 for all m ≤ 1000: exactly **40, 768, 1056, 2304**.

### The theorem

> **wt₃(2ⁱ + 2ʲ) = 4 ⟺ 2ⁱ + 2ʲ ∈ {40, 768, 1056, 2304}, for every 0 ≤ i < j (COMPUTER-ASSISTED).**
>
> - i ≥ 10: this build's fold (main classes plus the 3-power tail), which is independent of 318.
> - i ≤ 300: Build 318's fixed-i lens.

---

## E2. Higher weights

### Weight 6 (`raw/E2_w6_*.txt`)

**Pins (PROVED).** Six powers of 3 with o odd exponents sum to 6 + 2o mod 8.

| o | Σ mod 8 | forces |
|---|---|---|
| 2, 6 | 2 | i = 1 |
| 3 | 4 | i = 2 |
| 1, 5 | 0 | i ≥ 3 |
| 0, 4 | 6 | 2ⁱ + 2ʲ = 6, i.e. i = 1, j = 2 — impossible, since six distinct powers sum to at least 364 |

**i = 1 and i = 2, every j:** empty, with 13 and 14 certificates (318's lens, C = −2 and −4, w = 6).

**3 ≤ i ≤ 300, every j:** empty for all 298 values. At most 23 certificates per i, 893 s of CPU in total.

> **Theorem (COMPUTER-ASSISTED): wt₃(2ⁱ + 2ʲ) = 6 has no solution with i ≤ 300, for any j.** The census adds nothing new below j = 600; Build 308 found none up to j = 10⁵.

**i ≥ 301 is OPEN, on cost.**
- The relative equation has 5 free powers. With the small-clock residues that's a 2 + 3 meet-in-the-middle with about 5·10⁵ probes per query.
- The main classes alone would need about 2·10¹⁰ probes, which is feasible.
- The 3-power tail would need 373k classes × 16 × 5·10⁵ ≈ 3·10¹², which is not.
- So the obstruction to closing it is the tail's class count, not a ghost.

### Weight 9

- Odd weight forces i = 0 and every exponent ≥ 1 (318). There is no i to split, and a₁ = 1 + v₃(j).
- The relative sum has 8 free powers: a 4 + 4 meet-in-the-middle over residues mod 144, about 1.9·10⁷ probes per class.
- The main classes (j mod 2592) are feasible, at roughly 3·10¹⁰ probes.
- The 3-power tail (81 | j) has about 124k classes, which is roughly 2.5·10¹² probes, or about 10 hours.
- **OPEN.** Census: none for j ≤ 10⁵ (Build 308).

---

## Controls (`raw/CTRL_bases.txt`, `raw/selftest331.txt`, `raw/P0_census_j600.txt`)

| control | result |
|---|---|
| census 0 ≤ i < j ≤ 600 | exactly 318's 9 values: weights {1: 2, 2: 3, 4: 4} |
| planted, anchors, lifter-anchor | see P0.2: all pass |
| **base 4 (commensurable)** | **refused loudly.** 2 is not a unit mod 4, so the pin 2ⁱ = (1 + T)/Q mod 4^(k+1) can't be formed. The census shows why that is right: weight 2 is an infinite family (5,050 even-even pairs up to j = 200) |
| base 5 {0, 1} | premise holds (2 is a primitive root mod 25). Census to j = 600: weight 1 {5}, weight 2 {6, 130}, and weight 4 **{2⁴ + 2¹⁴ = 16400}**, a data point for Build 333 |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** |

---

## Two-bit #406 by ternary weight, after Build 331

| weight | solutions | status |
|---|---|---|
| 1 | {3, 9} | PROVED (318) |
| 2 | {10, 12, 36} | PROVED, all exponents (320) |
| 3, 5, 7 | none | COMPUTER-ASSISTED, all j (318) |
| **4** | **{40, 768, 1056, 2304}** | **COMPUTER-ASSISTED, all (i, j) (331 + 318)** |
| **6** | none with i ≤ 300 | **COMPUTER-ASSISTED, all j (331)**; i ≥ 301 OPEN |
| 8 | none for j ≤ 10⁵ | pins: o ≡ 2 mod 4 ⇒ i = 2, o ≡ 0 mod 4 ⇒ i ≥ 3, o odd ⇒ i = 1 (o ≡ 3 mod 4 impossible); OPEN |
| 9 | none for j ≤ 10⁵ | odd ⇒ i = 0 (PROVED); OPEN |

## Audit 269 placement

| Finding | Tag | Bucket |
|---|---|---|
| a₁ = v₃(1 + 2ᵐ); reduction to Q·2ⁱ = 1 + 3ˣ + 3ʸ + 3ᶻ | PROVED | A |
| Clock census; 257 and 65537 outside the core; 1297, 2593, 3889 added | COMPUTER-ASSISTED | D |
| Q mod 3⁵ independent of a₁ on 3-power gaps | PROVED | A |
| Main fold, 3-power tail and lifts: no weight-4 solution with i ≥ 10 | COMPUTER-ASSISTED | D |
| **wt₃ = 4 ⟺ {40, 768, 1056, 2304}, all (i, j)** | **COMPUTER-ASSISTED** | **D** |
| Exact gaps m ≤ 1000, all i | COMPUTER-ASSISTED | D |
| Fold soundness (anchors, planted large-i, lifter control) | COMPUTER-ASSISTED | control |
| Weight-6 pins | PROVED | A |
| Weight 6 empty for i ≤ 300, all j | COMPUTER-ASSISTED | D |
| Weight 6 with i ≥ 301; weights 8, 9 | OPEN | — |
| The 1153 residue gap on the tail (360 of 1,153 residues reached) | MEASURED | C |

## Standing benchmarks after Build 331

- **Two-bit #406:** weights 1–5 and 7 are closed for all exponents, and weight 4 is {40, 768, 1056, 2304}. Weight 6 is empty for i ≤ 300.
- **The fold engine:** 7,760 gap classes in 5 min, and 373,248 tail classes in 12 s.
- **What blocks higher weights** is the size of the 3-power-gap tail times the meet-in-the-middle width, not any ghost.
