# Build 351: the product space "skew ring × real line", and what it can and can't see

Folder: `adelicskew351/` (`scripts/adelicskew351.py`, `raw/`, this file).
Synced from disk first: `skewadic347/`, `skewghosts349/`, `ringdown350/`, `wronskian304/`, `threeswitch335/` (on disk, so I used it), `mahlerz321/` for the champion list, `xray322/UNIVERSAL_SEAM_SPEC.md`, `harness294/`.
All decisions use exact integers or exact fractions. Floats appear only in printed ratios and in the E2 scan, and every E2 argmax is re-checked exactly.

---

## The short version

We bolted the real line onto the skew ring and put every integer n at the point ι(n) = (T(n), n). Five results.

1. **The integers become a proper lattice (PROVED + 0 failures).** The real coordinate alone keeps lattice points at least 1 apart. Every translation x ↦ x + n, carried to the skew side, moves each depth-k cylinder onto another depth-k cylinder. So it keeps uniform 2-adic mass, and M̂ × [0, 1) is a fundamental domain of volume exactly 1. A box Cyl(w) × [A, B] holds exactly the integers of one residue class mod qⁿ. Across 1,000 random boxes on each of the 3/2 and 9/8 rings, I found 0 miscounts. Base 4 (C1) breaks all of this: the integers 1..4096 land in just **2** depth-10 cylinders, about 2,048 each.

2. **Ghost approximation is the product formula and nothing more (PROVED).** The brief's identity is off by one term. The correct pair is 3ⁿx₀ + C_W = 2ⁿxₙ and **3ⁿ(x₀ − gₙ) = 2ⁿ(xₙ − gₙ)**. I checked it on 10 champions for n = 1..100: 0 failures. Every ghost is ≤ 0, so the **real** distance from x₀ to its ghost is never below x₀. Ghosts approximate x₀ only 2-adically. The resulting "≥ 1" inequality holds identically for half-tube survivors, dead integers, eternal odd points of the critical relay, and 5x+1 cycles and runaways: 0 failures in 1,200 cases. A volume or height bound built on it can't tell a survivor from anything else.

3. **The ghosts do converge in the real line, to a point inside (−1, 0], at exponent 0.369.** The real limit is G = −(1/3)Σ ε_t (2/3)ᵗ. The approach rate measured on three champions reaches **0.3716–0.3739** at n = 320, against a predicted log(3/2)/log 3 = **0.3691**. This is the half-tube twin of 304's relay exponent 0.054 = log(9/8)/log 9. It's bigger, but it's still nowhere near what a height barrier needs.

4. **What the product space does separate is volume decay.** The tube's volume over [1, X] is |D_n|·(X − 1)/qⁿ.
   - For the relay it is exactly 4⁻ⁿ(X − 1).
   - For the half tube it is **1.55104·(3/4)ⁿ(X − 1)**. The constant holds to 5 digits from n = 30 to n = 39. Decay is PROVED, because legal half-tube words never contain "11". The rate is MEASURED.
   - For the critical odd relay (C2) the volume is (X − 1)/2 forever, with N = X/2 at every depth. That's the eternal family, and the volume sees it.
   - The integer count tracks the volume very closely. The worst gap over every X ≤ 2²⁰ is **3.6** for the relay and **56** for the half tube. The trivial bound is |D_n|, which reaches 16.7 million and 11.4 million.

5. **The empty cell in this language is a per-box discrepancy question.** The deepest integer survivor in [1, X] sits within ±1 digit of the depth where the relay's volume drops below 1. For the half tube it sits within −8..+8 digits of that depth. Both follow the volume crossover slope (log₄X, and 2.41 per bit). "No positive eternal survivor" is equivalent to: **for each fixed X, Nₙ(X) − Vₙ(X) → 0 as n → ∞**. No uniform discrepancy bound can do the job, because survivors genuinely do outlive the crossover by up to 8 digits.

**Wall break: No.** The product space fixes Wall 3: integers become discrete and countable, and the target's volume collapses. But Wall 4 reappears as the product formula. Every inequality the space can write down about a single integer is satisfied by every integer.

---

## P0. The lattice (`raw/P0.txt`)

### P0.1 Discreteness and the fundamental domain (PROVED)

**Discrete.** For m ≠ m′, the real coordinates differ by |m − m′| ≥ 1. So any box of real width < 1 contains at most one lattice point, whatever its skew side does.

**Translation keeps mass.** Here is the subtle point the brief flagged. Skew addition is non-local (347), so the translation (ξ, y) ↦ (T(T⁻¹ξ + n), y + n) is not "add n digitwise". But it doesn't need to be. T is a prefix bijection: agreement length is preserved, so T is an isometry ℤ₂ → M̂. And x ↦ x + n is an isometry of ℤ₂. So their composite τ_n = T∘(+n)∘T⁻¹ is an isometry of M̂. An isometry of an ultrametric space sends each depth-k ball onto a depth-k ball, so it keeps the uniform mass q⁻ᵏ of every cylinder.

Checked directly. For 200 random (n, k) on each ring, I tested two things:
- the image prefix depends only on the source prefix (two different lifts of each residue gave the same image);
- the q^k cylinders are permuted bijectively.

Failures: **0 and 0** on M_3/2⁺ (k ≤ 12) and on M_9/8 (k ≤ 4).

**Fundamental domain.** Every (ξ, y) has exactly one translate with real part in [0, 1), namely n = ⌊y⌋. Volume = (mass 1) × (length 1) = **1**.

### P0.2 Box counting (PROVED + 0 failures)

T(m)|ₙ = w holds exactly when m ≡ r_w mod qⁿ, where r_w is the unique residue (the flip-lemma bijection). So

  #(ι(ℤ) ∩ Cyl(w) × [A, B]) = #{m ∈ [A, B] : m ≡ r_w mod qⁿ} ∈ {⌊(B − A)/qⁿ⌋, ⌊(B − A)/qⁿ⌋ + 1}.

I tested 1,000 random boxes on each ring, with words of length up to 14 (3/2) or 5 (9/8), half of them drawn from the target alphabet, and widths up to 3qⁿ + 50. Brute-force counts vs the residue-class formula: **0 mismatches**. Counts outside the floor/floor+1 window: **0**. With width < qⁿ, a box holds 0 or 1 integer, as the brief said.

---

## E1. Prefix ghosts in the product space (`raw/E1.txt`)

### E1.1 The identities (PROVED; the brief's version corrected)

On the half-tube ring, x_{t+1} = (3x_t + ε_t)/2. Unroll n steps and write C_W = Σ_t 3^{n−1−t} 2ᵗ ε_t:

  **3ⁿ x₀ + C_W = 2ⁿ xₙ.**

The ghost gₙ is the periodic point of Wⁿ^∞, so 3ⁿ gₙ + C_W = 2ⁿ gₙ, which gives gₙ = −C_W/(3ⁿ − 2ⁿ). Subtract:

  **3ⁿ (x₀ − gₙ) = 2ⁿ (xₙ − gₙ).**

The brief wrote (3ⁿ − 2ⁿ)x₀ + C_W = 2ⁿ xₙ. Its left side actually equals **2ⁿ(xₙ − x₀)**. The 2-adic part of the brief is right as stated:

  |x₀ − gₙ|₂ = 2⁻ⁿ·|xₙ − gₙ|₂ ≤ 2⁻ⁿ.

All four identities, on 10 champions × n = 1..100: **0 failures**. The 10 champions are 4, 53, 149, 8101, 690773, 9547742, 13272845 (the new 24-bit record from 350), 60983717, 396683704 and 5328275054.

### E1.2 Where the ghosts actually go (PROVED)

Divide the ghost formula by 3ⁿ and let n grow:

  gₙ = −(C_W/3ⁿ)/(1 − (2/3)ⁿ) → **G = −(1/3) Σ_t ε_t (2/3)ᵗ**.

Since every tail is < 3/2 on a survivor, G lies in (−1/2, 0], and in (−1, 0] in general.

| x₀ | g₂₀ | g₆₀ | G | x₀ − G |
|---|---|---|---|---|
| 4 | −0.22590706 | −0.22591800 | −0.22591800 | 4.225918 |
| 8101 | −0.40888227 | −0.40876586 | −0.40876586 | 8101.408766 |
| 9547742 | −0.29072239 | −0.29076089 | −0.29076089 | 9547742.290761 |
| 5328275054 | −0.26952936 | −0.26955539 | −0.26955539 | 5328275054.269555 |

Look at the last column next to 321's tube intervals (`raw/E2_champions.txt` there). For all 11 of 321's champions, x₀ − G lands on the real survivor interval to within about (2/3)^depth:

| cell | depth | x₀ − G | 321's survivor interval starts at | gap | (2/3)^depth |
|---|---|---|---|---|---|
| 4 | 12 | 4.225918 | 4.219772 | 6.2e−3 | 7.7e−3 |
| 53 | 25 | 53.3830290 | 53.3829756 | 5.3e−5 | 4.0e−5 |
| 8101 | 39 | 8101.40876586 | 8101.40876567 | 2.0e−7 | 1.4e−7 |
| 690773 | 47 | 690773.3466884728 | 690773.3466884652 | 7.6e−9 | 5.3e−9 |
| 9547742 and deeper | 55–77 | agree to the last printed digit (float limit) | | | |

**x₀ − G is the cell's real survivor, up to the (2/3)^depth wobble from the integer's word changing after it dies.** So the ghosts' real limit is minus the fractional part of the cell's real survivor. This is 349's x(W) + δ(W) = 0 seen from the product space: the 2-adic ghost and the real survivor are the same series read at the two places.

The approximation story is now completely transparent. **2-adically** the ghosts close in on x₀ at 2⁻ⁿ. **Really** they close in on G, which is at distance x₀ + |G| ≥ 1 from x₀. They never approach x₀ in the real line, so a real-approximation bound has nothing to grab.

### E1.3 The approximation exponent toward G (MEASURED against a PROVED rate)

|gₙ − G| shrinks like (2/3)ⁿ. Denominators are ≤ 3ⁿ − 2ⁿ. So μ = log(3/2)/log 3 = **0.36907**.

| champion | n = 10 | 20 | 40 | 80 | 160 | 320 |
|---|---|---|---|---|---|---|
| 690773 | 0.470 | 0.422 | 0.500 | 0.402 | 0.375 | **0.3739** |
| 9547742 | 0.550 | 0.463 | 0.425 | 0.384 | 0.373 | **0.3733** |
| 5328275054 | 0.609 | 0.480 | 0.400 | 0.376 | 0.379 | **0.3716** |

All three settle onto 0.37 from above, with the usual constant-term lag. The relay version, log(9/8)/log 9 = 0.0536, is exactly 304's 0.054. Both numbers sit far below anything a height-barrier tool needs. And as E1.2 shows, they measure approach to the wrong point anyway.

### E1.4 The product formula is the whole inequality (PROVED + 0 failures)

For any rational r = a/b in lowest terms:

  |r|_∞ · |r|₂ · b = |a|·2^{−v₂(a)} = odd part of |a| ≥ 1.

Apply it to r = x₀ − gₙ. The identity P(x₀ − g) = Q(xₙ − g) and the product inequality were checked on:

| family | (x₀, n) pairs | failures | x₀ is its own ghost |
|---|---|---|---|
| half tube (6 champions + 2, 3, 5, 6) | 600 | 0 | 0 |
| C2 critical odd relay (3, 5, 7, 99, 12345) | 300 | 0 | 0 |
| 5x+1 (13, 17, 7, 9, 11) | 300 | 0 | 16 (13 and 17 at multiples of their cycle length 7) |

Nothing in the inequality uses survival. It holds for the dead integers 2, 3, 5, 6, for eternal odd points, and for 5x+1 runaways. **That's Wall 4 in its purest form:** the product space's only single-integer inequality is the product formula, and the product formula is true for every rational there is.

---

## E2. What the product space does separate: tube volume (`raw/E2.txt`, `raw/E2h.txt`)

Vₙ(X) = |D_n|·(X − 1)/qⁿ is the volume of (target cylinders of depth n) × [1, X]. Nₙ(X) = #{1 ≤ m ≤ X : T(m)|ₙ ∈ D|ₙ} is how many lattice points actually sit in it. Since each legal prefix is one residue class, **|Nₙ(X) − Vₙ(X)| ≤ |D_n|** (PROVED, and checked exactly at every argmax).

### E2.1 The 9/8 relay: the lattice is almost exactly the volume

| n | \|D_n\| | Vₙ(2²⁰) | Nₙ(2²⁰) | worst \|N − V\| over X ≤ 2²⁰ |
|---|---|---|---|---|
| 4 | 16 | 4095.996 | 4096 | 3.08 |
| 7 | 128 | 63.9999 | 64 | **3.64** |
| 8 | 256 | 16.0000 | **19** | 3.00 |
| 9 | 512 | 4.0000 | **6** | 2.44 |
| 10 | 1024 | 1.0000 | 1 | 0.76 |
| 11–24 | up to 16.7M | ≤ 0.25 | 0 | ≤ 0.25 |

Up to n = 7 (8⁷ > 2²⁰), every legal class has its share of integers, and N = V rounded. Past that, the tape has run out (350's ringdown), and the counts are a little *above* the volume: 19 vs 16, then 6 vs 4. The deepest survivor in [1, 2²⁰] is m = 794135 at depth 10. The volume crosses 1 at depth 10 too.

### E2.2 The half tube: same story at 2.41 per bit, with an exact count of the tube

Counting S(n) = |D_n| exactly to n = 39 needs a trick. Read a word backward: r ← d + (2/3)r must stay < 3/2. In integers, N_k = d·3^{k−1} + 2N_{k−1}, and the word is legal iff 2N_k < 3ᵏ. This matches the residue census exactly for n ≤ 24.

**S(n) = 2, 3, 5, 8, 12, 18, 27, 40, 60, 90, 134, 201, 302, 452, 678, 1018, …, 11,433,612 (n = 39).**

**S(n)/(3/2)ⁿ = 1.56074, 1.55086, 1.55104, 1.55104** at n = 10, 20, 30, 39.

So the half tube's mass is 1.55104·(3/4)ⁿ to five digits (MEASURED). That it goes to 0 at all is PROVED in one line: a legal word never has "11", because the tail 1 + 2/3 = 5/3 is already ≥ 3/2. Words with no two adjacent ones grow by the golden ratio 1.618 < 2 per digit, so the mass dies at least like (0.809)ⁿ.

| n | \|D_n\| | Vₙ(2²⁰) | Nₙ(2²⁰) | N − V | worst \|N − V\| |
|---|---|---|---|---|---|
| 10 | 90 | 92159.91 | 92160 | +0.09 | 6.1 |
| 20 | 5157 | 5156.995 | 5157 | +0.005 | 39.5 |
| 22 | 11606 | 2901.50 | 2904 | +2.5 | **56.3** |
| 25 | 39168 | 1224.00 | 1195 | −29.0 | 39.2 |
| 30 | 297413 | 290.44 | 284 | −6.4 | 17.4 |
| 35 | 2258491 | 68.92 | 61 | −7.9 | 12.2 |
| 39 | 11433612 | 21.81 | **16** | −5.8 | 8.6 |

The worst gap peaks at 56 near n = 22, right where the tape runs out (2²⁰), then shrinks back toward single digits. It stays far below the trivial bound (11.4M) and even below √|D_n| (3,381 at n = 39). Past the tape, the half tube runs *slightly below* the volume (16 vs 21.8 at n = 39), where the relay ran slightly above it. With counts this small I wouldn't read a law into the sign. The deepest survivor below 2²⁰ is 690773 at 46 legal digits, which is its 321 depth of 47 in 321's counting convention.

### E2.3 Volume crossover vs deepest lattice survivor

n_V is the first depth where Vₙ(X) < 1. n_N is the deepest survivor in [1, X].

| k (X = 2ᵏ) | relay n_V | relay n_N | half n_V | half n_N | half n_N − n_V |
|---|---|---|---|---|---|
| 6 | 3 | 3 | 16 | 24 | +8 |
| 10 | 5 | 5 | 26 | 28 | +2 |
| 15 | 8 | 7 | 38 | 38 | 0 |
| 18 | 9 | 9 | 45~ | 38 | −7 |
| 20 | 10 | 10 | 50~ | 46 | −4 |

(~: n > 39, so n_V uses 1.55104·(3/2)ⁿ, HEURISTIC.)

The relay's deepest survivor sits on the volume line to within one digit all the way to 2²⁰. The half tube's wanders ±8 around 2.41·k. It's a step function, because records arrive in jumps: 24, 28, 38, 46. **The lattice behaves like the volume, record for record.** That's the 350 law (seed count × ringdown killer) in product-space clothing.

### E2.4 The discrepancy form of the empty cell (PROVED equivalence, OPEN content)

A positive eternal survivor m would put a lattice point in every tube, so Nₙ(X) ≥ 1 for all n once X ≥ m, while Vₙ(X) → 0. Conversely, if no m ≤ X is eternal, each m dies at a finite depth and Nₙ(X) = 0 for large n. So:

  **no positive eternal survivor ⟺ for every X, Nₙ(X) − Vₙ(X) → 0 as n → ∞.**

What a volume tool can supply is a uniform bound |N − V| ≤ (something) for all X. The trivial bound is |D_n|. The best conceivable bound, "< 1 − V past the crossover", would force n_N ≤ n_V. That is **false**: the half tube beats its crossover by 8 at X = 2⁶, and the relay at depths 8 and 9 holds 19 and 6 integers against volumes of 16 and 4. So the empty cell needs a per-box statement, "this particular box eventually empties". A uniform discrepancy bound can't give that. This is the Wall 4 shape again: aggregate geometry sees the right volumes and the right record slopes, but not individual integers.

---

## Controls (`raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`)

- **C1 (base 4, 4/2):** m = 1..4096 hit **2** of the 4¹⁰ depth-10 cylinders, 2,048 each. The chart isn't one-to-one, so there is no lattice and no fundamental domain. The P0 checks genuinely depend on coprimality.
- **C2 (critical odd relay):** Nₙ(X) = 50, 500, 5000 at X = 100, 1000, 10000, for n = 1, 10 and 40 alike. Vₙ(X) = (X − 1)/2 never decays. The eternal family shows up as a non-decaying volume, which is exactly what the slivered targets don't have.
- **C3 (negative ghosts):** ι(−5) and ι(−9) lie in C_{8/9} × [−9, −5] (300 digits each, all in {3, 7}). ι(−9/19) (word 100100…) and ι(0) (word 0^∞) lie in Z_{3/2} × (−∞, 0] (300 digits, prefix rule holds). The negative check ι(−1/2), word 1^∞, correctly fails the prefix rule.
- **C4 (5x+1):** 13, 17, 7 and 9 never go below themselves in 500 steps. They satisfy E1.4's identity like everything else, with 16 exact self-ghost hits on the cycles.
- **Harness:** `blindspot_harness.py --selftest` → **SELFTEST PASSED**.

---

## Audit 269 table (Build 351)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | ι(ℤ) discrete with fundamental domain M̂ × [0, 1) of volume 1; translations are isometries of M̂ (mass-preserving); box count = one residue class; ghost identities 3ⁿ(x₀ − g) = 2ⁿ(xₙ − g); real ghost limit G = minus the fractional part of the cell's real survivor (all PROVED, 0 failures) |
| **B** (heights and size) | the adelic product |r|_∞|r|₂·den = odd part ≥ 1 holds for every integer: Wall 4 restated; approximation exponents 0.369 (half tube) and 0.054 (relay) toward the wrong point |
| **C** (statistics) | half-tube mass 1.55104·(3/4)ⁿ (MEASURED to n = 39); decay PROVED via "no 11"; lattice-to-volume gaps ≤ 3.6 (relay) and ≤ 56 (half tube) for X ≤ 2²⁰ |
| **D** (finite window) | S(n) exact to n = 39; deepest survivors below 2²⁰ (794135 relay depth 10; 690773 half-tube depth 46); crossover table k = 4..20 (COMPUTER-ASSISTED) |
| **Closure axis** | C1 kills the lattice; C2 shows a non-decaying volume for the eternal family; C3 places every ghost at real ≤ 0 |
| **Empty cell** | **Still empty.** Now phrased as: for every X, Nₙ(X) − Vₙ(X) → 0. A uniform discrepancy bound can't prove it, because survivors beat the volume crossover by up to 8 digits. |

## Standing benchmarks after 351

| Benchmark | Before | Now |
|---|---|---|
| Integers in the skew ring | dense, blind to size (Wall 3) | **discrete lattice of covolume 1 in M̂ × ℝ** |
| Ghost approximation exponent | 0.054 for the relay (304) | **0.369 for the half tube, measured 0.372; both toward G, not x₀** |
| Ghost real limit | — | **G = −(fractional part of the cell's real survivor)** |
| Half-tube mass | (3/4)ⁿ survival (321) | **S(n) = 1.55104·(3/2)ⁿ to five digits, exact to n = 39** |
| Lattice vs volume | — | **worst gaps 3.6 and 56 vs trivial bounds in the millions** |
| Empty cell, product-space form | — | **for every X, Nₙ(X) − Vₙ(X) → 0 (per-box, not uniform)** |
| Wall break | No | **No** |

## What I'd weld next

- **The constant 1.55104.** S(n)/(3/2)ⁿ settles to four digits by n = 20 and five by n = 30. Find it in closed form. My guess is that the legal words are exactly the greedy {0,1} expansions in base 3/2 of an interval of reals, and 1.551 is that interval's length times a normalizer. If that's right, the half tube is a "base-3/2 numeration" object, and its mass is computable to any depth without enumeration.
- **The sign of N − V past the tape.** The relay runs over the volume (19 vs 16, 6 vs 4) and the half tube under it (16 vs 21.8). Push both to X = 2³⁰ with the 350 state-branching trick (which only touches legal seeds) and see whether the signs persist. A persistent deficit would mean integers are worse than random at staying in the half tube, which is a small but real lever.
- **G as a coordinate.** Every cell carries one real point x₀ − G. Map G(k₀) over all cells k₀ ≤ 2²⁰ and see whether the champions' G values cluster. That would tie the 2-adic side, where the word lives, to the real side, where 321's interval shrinks.
