# Build 318: Two-bit #406 by ternary weight. Weights 3, 5 and 7 are empty for every j, weight 4 is exactly {40, 768, 1056, 2304} whenever i ≤ 300, and the open piece left is genuinely two-variable

Folder: `twobit318/`.
- `scripts/lens318.py`: a new, self-contained lens engine.
- `scripts/twobit318.py`: the P0 census and anchor scan.
- `scripts/real.py`: the weight 3, 5, 7 runs and the weight-4 runs for i ≤ 9.
- `scripts/fixedi.py`: weight 4 for i = 10…300.
- `scripts/plant.py`: planted controls.
- `scripts/mkbrief318.py`: patches the master brief.
- Output is in `raw/`.

Loaded from disk: `mahlerfunc308/build308.md` (the two-bit catalog for j ≤ 100,000 and the weight-2 theorem), `cosetsieve311/` (the cyclotomic prime catalog `raw/P0_catalog.json`: 41 primes with their 3-clock and 2-clock), `runthree313/build313.md`, `spectral309/build309.md` and `holdout317/build317.md`.

## The short version

1. **Your parity split is right, and it's PROVED.**
   - A sum of w powers of 3 has the parity of w. So **odd weight forces i = 0**, and then 1 + 2ʲ = Σ3^(a_r).
   - If 3⁰ were one of the terms, the 1s would cancel and leave 2ʲ = (a multiple of 3), which is impossible. So **every exponent is ≥ 1**, j is odd, and the bottom exponent is pinned: a₁ = 1 + (the number of 3s in j).
   - **Weight 4.** Four powers of 3 add up to 4, 6, 0, 2 or 4 mod 8, according to how many exponents are odd (o = 0…4). So **o ≠ 2 forces i ∈ {1, 2}, and o = 2 forces i ≥ 3.**
2. **The census agrees, and adds a fact you'll like (COMPUTER-ASSISTED, j ≤ 600 directly; j ≤ 100,000 from 308).** There are exactly 9 solutions. **All four weight-4 solutions (40, 768, 1056, 2304) are in the o = 2 class.** Your 2³ + 2⁵ = 40 = 1111₃ is the smallest of them. No solution has odd weight above 1.
3. **Weights 3, 5 and 7 are EMPTY, for every j (COMPUTER-ASSISTED).** The lens engine kills every branch of 1 + 2ʲ = Σ3^(a_r) by 3-adic level 5: 11, 11 and 13 certificates, finished in 0.0 s, 0.4 s and 24 s. The infinite "all exponents above k" tail dies inside the tree too, so no separate fold is needed.
4. **Weight 4 is exactly {40, 768, 1056, 2304} whenever i ≤ 300, for every j (COMPUTER-ASSISTED).**
   - The pinned classes i ∈ {1, 2} are empty.
   - The o = 2 cases with i = 3…9 return exactly 1056 (i = 5) and 768 and 2304 (i = 8); 40 has j = 5, which the direct census covers.
   - Every i from 10 to 300 is empty. That took 6 seconds in total, with at most 14 certificates per i.
5. **Open: weight 4 with i ≥ 301, i.e. both binary exponents large.**
   - **Yes:** your anchor scan comes back clean. No 2ⁱ + 2ʲ with 10 ≤ i < j ≤ 30 is even a sum of ≤ 4 powers of 3 with repeats allowed.
   - **And:** that isn't enough to close it. Four powers of 3 can cancel 2-adically to any depth, so the 2-adic side alone never forces i to stay small.
   - What's left is 2ⁱ(1 + 2ᵐ) = 3ᵃ(1 + 3ˣ + 3ʸ + 3ᶻ). Each side pins only the *other* side's valuation, so this is the archive's first honestly two-variable {2,3} equation.
6. **Controls.**
   - Planted solutions at j = 61, 97, 150, 200 and 333, of weights 3 through 7, all survive to an exact r = 0 leaf.
   - The real runs recover 768, 1056 and 2304 by themselves.
   - Base 4 is the expected lethal control. 4ᵃ + 4ᵇ is two base-4 ones for every a, b, and the engine can't even start there, because its 3-adic pin needs 2 to be a unit and a generator.
7. The master brief for 278–318 is written, and the self-test passes 32/32.

---

## P0 (`raw/P0.txt`)

### P0.1 Census and classification (direct, exact, 0 ≤ i < j ≤ 600)

| i | j | value | base 3 | weight | exponents | o |
|---|---|---|---|---|---|---|
| 0 | 1 | 3 | 10 | 1 | 1 | 1 |
| 0 | 3 | 9 | 100 | 1 | 2 | 0 |
| 1 | 3 | 10 | 101 | 2 | 0, 2 | 0 |
| 2 | 3 | 12 | 110 | 2 | 1, 2 | 1 |
| 2 | 5 | 36 | 1100 | 2 | 2, 3 | 1 |
| 3 | 5 | **40** | 1111 | 4 | 0, 1, 2, 3 | **2** |
| 8 | 9 | **768** | 1001110 | 4 | 1, 2, 3, 6 | **2** |
| 5 | 10 | **1056** | 1110010 | 4 | 1, 4, 5, 6 | **2** |
| 8 | 11 | **2304** | 10011100 | 4 | 2, 3, 4, 7 | **2** |

Asserted on every row: odd weight means i = 0 and smallest exponent ≥ 1, and for weight 4, o = 2 exactly when i ≥ 3. The mod-8 table is in the file: o = 0, 1, 2, 3, 4 give 4, 6, 0, 2, 4 mod 8.

Your hand check is right too. 3ᵃ·40 = 2ⁱ + 2ʲ forces i = 3, and then 5·3ᵃ = 1 + 2^(j−3). Working mod 3, 4 and 8 leaves only a = 0, j = 5.

### P0.2 Anchors with repeats

- **For 10 ≤ i < j ≤ 30, no 2ⁱ + 2ʲ has ternary digit sum ≤ 4. NONE.**
- Among all j ≤ 30, digit sum ≤ 4 happens only for j ≤ 11, plus (6, 15) and (7, 16).

So the shapes a congruence sieve could get stuck on are all small. The real obstruction for i ≥ 301 (§E2) is a different kind of thing.

---

## The lens engine (`scripts/lens318.py`, written from scratch)

The engine excludes solutions of **2ʲ = C + Σ_(r=1..w) 3^(a_r)** for a fixed integer C:
- C = −1 handles odd weights (i = 0);
- C = −2ⁱ handles weight 4 with i fixed.

It walks a tree of 3-adic levels. Leaf (k, E) means "the exponents ≤ k are exactly E". Put T = C + Σ_E 3ᵃ.

- **3-adic pin.** 2ʲ ≡ T mod 3^(k+1). Since 2 generates the units mod 3^(k+1), this fixes j mod 2·3ᵏ, or kills the leaf if 3 | T.
- **2-adic pin.** For j ≥ 6, the free part S = Σ_free 3ˣ must be ≡ −T mod 64. Here 3ˣ mod 64 depends on x mod 16.
- **Pinned primes 7, 19, 73.** Their 2-clocks (3, 18, 9) divide 2·3ᵏ, so 2ʲ is known *exactly* mod them. That gives an exact target for S mod 64·7·19·73. A meet-in-the-middle over multisets of free-exponent residues mod 144 lists every tuple that hits it.
- **Coset primes.** These are the other 15 catalog primes with 3-clock | 144, then 12 more with 3-clock | 432 after lifting each residue x → x + 144v. For those, 2ʲ is only known up to the subgroup generated by 2^gcd(2·3ᵏ, ord). A tuple survives only if (T + S)·2^(−j₀) lies in that subgroup.
- **Relaxation, so every true solution survives.** Distinctness and x > k are dropped. A dead leaf therefore rules out every solution with that bottom pattern.
- Alive leaves split into (k + 1, E) and (k + 1, E ∪ {k + 1}). A leaf with no free exponents is checked directly.

**Controls (`raw/P0_planted.txt`).** For each planted case I set C = 2ʲ − Σ_E 3ᵃ and ran the engine. The planted solution was found every time:

| w | j | planted E | found |
|---|---|---|---|
| 3 | 61 | 3, 25, 29 | ✓ |
| 4 | 97 | 10, 26, 39, 48 | ✓ |
| 5 | 150 | 38, 53, 82, 84, 90 | ✓ |
| 6 | 200 | six exponents | ✓ |
| 7 | 333 | 1, 23, 42, 104, 173, 181, 190 | ✓ |

The real runs also return the true solutions 768 (E = {1, 2, 3, 6}) and 2304 (E = {2, 3, 4, 7}) at i = 8, and 1056 at i = 5.

---

## E1. Odd weights 3, 5, 7 (`raw/E1E2_lens.txt`, `.json`)

| equation | certificates | deepest level | largest base-survivor list | time | solutions with j ≥ 6 |
|---|---|---|---|---|---|
| 1 + 2ʲ = 3 powers | 11 | 5 | 30 | 0.0 s | none |
| 1 + 2ʲ = 5 powers | 11 | 5 | 2,880 | 0.4 s | none |
| 1 + 2ʲ = 7 powers | 13 | 5 | 759,804 | 24 s | none |

The census covers j < 6. Together with weight 1 (PROVED: {3, 9}), this gives:

> **Theorem (COMPUTER-ASSISTED).** For every (i, j) with 0 ≤ i < j, 2ⁱ + 2ʲ has ternary weight 3, 5 or 7 for **no** pair, and weight 1 only for 3 and 9.

**Why the infinite tail dies with no fold.** Take the branch "all exponents above k". For large k its test only sees j mod 2·3^v, where v is the deepest 3-power in a used prime's 2-clock. After that the test stops changing with k. So the branch must die by level ≈ v, and here it died by level 5.

**Why no anchor can block it.** A stuck branch would need 1 + 2ⁿ to equal a sum of fewer powers of 3 of the same odd parity, with n ≥ 6. That is exactly a lower odd weight, and each lower odd weight was already empty.

## E2. Weight 4

| piece | how | result |
|---|---|---|
| o ∈ {0, 1, 3, 4}: i ∈ {1, 2} | C = −2, −4 (one free power) | **empty** (13 and 11 certificates) |
| o = 2, i = 3…9 | C = −2ⁱ | **exactly 1056 (i = 5) and 768, 2304 (i = 8)**; i = 3 gives only 40 (j = 5, from the census) |
| o = 2, i = 10…300 | C = −2ⁱ, each i separately (`raw/E2_fixed_i_10_300.txt`) | **empty for every i**; 6 s total, ≤ 14 certificates each |
| o = 2, i ≥ 301 | — | **OPEN** |

> **Theorem (COMPUTER-ASSISTED).** If 2ⁱ + 2ʲ has ternary weight 4 and i ≤ 300, then it is 40, 768, 1056 or 2304. This holds for every j.

**Why i ≥ 301 stays open (the honest diagnosis).**
- **The 2-adic side never closes it.** Four powers of 3 can cancel 2-adically to any depth. Already mod 8, two odd and two even exponents sum to 0, and lifting works at every level. So "i ≥ 10" doesn't make the 2-adic side impossible, and for every i some exponent patterns have v₂(Σ) = i exactly.
- **The fixed-i runs use the actual value of i.** Their sieve depends on i only through i mod 2·3ᵏ and i mod each prime's 2-clock. So a fold over all i would have to run every class of i mod lcm(2·3^K, 2-clocks).
  - With the small primes alone, that is 120,960·9 ≈ 10⁶ classes. Roughly ten hours in this engine.
  - Whether the small primes even suffice is untested. The big primes have 2-clocks near 10¹⁶, which makes the fold impossible.
- **What's left.** The leftover is 2ⁱ(1 + 2ᵐ) = 3ᵃ(1 + 3ˣ + 3ʸ + 3ᶻ). Splitting off valuations, 1 + 2ᵐ = 3ᵃ·Q and 1 + 3ˣ + 3ʸ + 3ᶻ = 2ⁱ·Q with Q coprime to 6. Each side's valuation is pinned by the other side's unknown, which is the two-variable core.
- **Your "diagonal" idea, in pieces.**
  - **Right:** i = j is excluded by definition, and 2^(i+1) of weight ≤ 4 ends at 2⁸ (Build 280). So no diagonal anchor can sit at i ≥ 10.
  - **But it doesn't close the gap:** a congruence sieve fails here because of a whole 2-adic *family* of near-solutions, not because of one anchor.

---

## E3. Master brief (`harness294/MASTER_BRIEF_278_318.md`)

- Patched from 278–316 by `scripts/mkbrief318.py`. It adds Builds 317 and 318:
  - header bullets;
  - §0(C);
  - the multi-bit, tube and B₅ benchmark rows;
  - barrier items **43** (survivor monotonicity pins a record, from 317) and **44** (parity pins in two-bit #406, from 318);
  - the Audit 269 tally;
  - §5 file rows;
  - status and closing paragraph.
- `blindspot_harness.py --selftest` → **SELFTEST PASSED, 32/32** (`raw/selftest318.txt`).

---

## Verdict

1. **Two-bit #406 by ternary weight, for all j:**

   | weight | solutions | status |
   |---|---|---|
   | 1 | {3, 9} | PROVED |
   | 2 | {10, 12, 36} | j < 10¹⁵³¹ (308) |
   | **3, 5, 7** | **none** | COMPUTER-ASSISTED |
   | **4** | **{40, 768, 1056, 2304} whenever i ≤ 300** | COMPUTER-ASSISTED |

   These are the archive's first all-j weight theorems for a two-power {2,3} problem.
2. **The open core** is weight 4 with both binary exponents ≥ 301, where the equation is honestly two-variable.

### Audit 269 placement

| Finding | Tag | Bucket |
|---|---|---|
| Odd weight ⇒ i = 0, all exponents ≥ 1, a₁ = 1 + v₃(j) | PROVED | A |
| Weight 4: o ≠ 2 ⇒ i ∈ {1, 2}; o = 2 ⇒ i ≥ 3 | PROVED | A |
| Census j ≤ 600 (9 solutions; all weight-4 ones are o = 2) | COMPUTER-ASSISTED | D |
| No S₃ ≤ 4 anchors for 10 ≤ i < j ≤ 30 | COMPUTER-ASSISTED | D |
| Weights 3, 5, 7 empty for all j | COMPUTER-ASSISTED | D |
| Weight 4 = {40, 768, 1056, 2304} for i ≤ 300, all j | COMPUTER-ASSISTED | D |
| Lens engine soundness (planted j up to 333, true solutions recovered) | COMPUTER-ASSISTED | control |
| 2-adic cancellation family blocks a pure congruence closure for i ≥ 301 | PROVED (mod-8 lifting) / diagnosis | A |
| Weight 4, i ≥ 301 | OPEN | — |
| #406 itself (unbounded weight) | OPEN | empty cell |

### Standing benchmarks after Build 318

- **Two-bit #406:**
  - weights 3, 5, 7 are empty for all j;
  - weight 4 is {40, 768, 1056, 2304} for i ≤ 300 at all j;
  - weight 2 is {10, 12, 36} for j < 10¹⁵³¹;
  - census: 9 solutions for j ≤ 10⁵.
- **#406 (one bit):** weight ≥ 16, co-weight ≤ D − 8, R ≥ 4 (unchanged).
- **`MASTER_BRIEF_278_318.md`:** saved and verified.
