# Build 341: Folding 2ⁿ onto 3^L − 1 drops its digit sum by 2 per carry, and that one fact kills every deep tail up to weight 38, and squeezes every low-weight counterexample into 2⁸'s residue class mod 2.2·10²¹

Folder: `cyclotail341/`.
- `scripts/lib341.py` holds the helpers: cyclotomic factorization of 3^L − 1, orders, digit sums.
- `scripts/p0_341.py` proves and checks the lemma, the tail divisibility and the factorizations.
- `scripts/e1_341.py` builds a tail table for one L; `scripts/depth341.py` sweeps W(L, k) over depths and builds the joint 54 + 72 table.
- `scripts/nodemap341.py` maps all 4096 depth-13 classes at L = 72.
- `scripts/class8_341.py` and `scripts/anchor341.py` chase 2⁸'s class through L = 54 and 108.
- `scripts/ctrl341.py` runs the controls.

Raw output (`raw/`): `P0.txt`, `P0_factorizations.json`, `E1_L*_k*.json`, `E1_L18_36.txt`, `E1_L54_72.txt`, `E1_depth.txt`, `E1_joint_54_72.json`, `E2_nodemap72.{txt,json}`, `E2_class8.txt`, `E2_anchor_chase.txt` and `CTRL.txt`.

**Synced from disk:** `weight16_325/` (build, engine), `cosetsieve311/raw/P0_catalog.json`, `closure297/`, and `harness294/` (MASTER_BRIEF_278_339 is now the latest).

Everything here is exact integer arithmetic. The lemma is PROVED; each table is a finite exact computation (COMPUTER-ASSISTED) that anyone can re-run in seconds to minutes.

---

## The short version

1. **Your carry-drop lemma is true, and the proof really is three lines (PROVED).** Take N = a sum of w powers of 3 (repeats allowed) and X ≡ N mod 3^L − 1, with X in [1, 3^L − 1]. Then **S₃(X) ≤ w and S₃(X) ≡ w mod 2.** It was checked on 10,000 random multisets and exhaustively on 24,490 small ones, with 0 failures.

   So for **every** n, S₃(2ⁿ mod 3^L − 1) ≤ S₃(2ⁿ). For 2ⁿ ∈ 𝒞₃, S₃(2ⁿ) is its weight.

2. **Your counts are right: 14 classes at L = 18, 182 at L = 36, and the 189 = 27·7 coupling between 757 and 530713 is real.** The floors are:

   | L | deep-tail classes | **W_tail(L)** = least S₃ | needs |
   |---|---|---|---|
   | 18 | 14 | **16** | 2·3³ \| n |
   | 36 | 182 | **24** | 2·3⁶ \| n |
   | 54 | 109,060 | **30** | 2·3⁵ \| n |
   | 72 | 66,430 | **40** | 2·3¹² \| n |

   **Universal Empty-Tail Theorem (PROVED lemma + COMPUTER-ASSISTED table).** For every 2ⁿ ∈ 𝒞₃ with n ≥ 5 and 2·3¹¹ | n, wt₃(2ⁿ) ≥ 40. With only 2·3⁶ | n, wt₃ ≥ 36 (48.4 million classes at L = 72). With 2·3³ | n, wt₃ ≥ 28 (L = 54).

   So the tail leaves (j, [j]) (where v₃(n) = j − 1) are **empty for every weight ≤ 34 once j ≥ 7, and every weight ≤ 38 once j ≥ 12.** That covers Build 325's weight-16 tail and Build 338's weight-18 tail with no meet-in-the-middle tables at all, and it covers weights 20 through 38 in the same stroke.

3. **One honest correction about "757 alone".** At L = 18, the modulus 3¹⁸ − 1 (757 plus the base primes 7, 13, 19, 37, 2³), the floor is **exactly 16**. So the fold through 3¹⁸ − 1 *by itself* does **not** kill weight 16: two of the 14 classes reach S₃ = 16. The kill needs 3³⁶ − 1, both 757 and 530713, and the floor there is 24. In 325 the base also pinned exponent positions mod 36, which knows more than a digit sum, so "757 alone kills" was true for that pipeline. But the pencil-and-paper reason is the full 3³⁶ − 1 fold. HEURISTIC stays on the single-prime phrasing; the tail closure itself is now PROVED.

4. **The yes-and: the same fold maps the whole tree, not just the tail (COMPUTER-ASSISTED).** Every n ≥ 5 sits in one of 2·3¹² classes. Only 4096 of them have low 13 trits in {0, 1}, and only those can be in 𝒞₃. For each, I bounded the weight by wt(low part) + S₃((2ⁿ − low part) mod 3⁷² − 1) over all 66,430 sub-classes:

   - **4094 of 4096 classes force weight ≥ 40.**
   - The class of 2² forces ≥ 38 (n = 2 itself escapes through the 2-part).
   - **The class of 2⁸ is the only one that allows low weight**, and only at its own sub-class n ≡ 8 mod 70,607,251,260. Every other sub-class of it needs ≥ 46.

   Then I chased that one class through 3⁵⁴ − 1 (1558 lifts) and 3¹⁰⁸ − 1 (20,418,561 lifts). Every lift except the one containing n = 8 needs weight ≥ 36 and ≥ 48 respectively.

   **Theorem (COMPUTER-ASSISTED).** If 2ⁿ ∈ 𝒞₃ with n > 8 and wt₃(2ⁿ) ≤ 34, then **n ≡ 8 (mod 2,246,166,211,421,844,227,880)**, so n > 2.2·10²¹.

   A low-weight counterexample has to agree with 2⁸ in every cyclotomic coordinate up to 3¹⁰⁸ − 1. The fold can never kill that class outright, because 2⁸ itself is a genuine member. But every new L multiplies its modulus.

5. **Controls all pass.**
   - 4 of 4 planted c ≠ 1 tails survive the table (minimum S₃ 14–16 ≤ 16).
   - 2⁰ sits in every 3-adic tail class but escapes through the 2-part, so the theorem needs n ≥ 5.
   - 2² and 2⁸ are shallow classes.
   - The floor is sharp: the L = 36 minimizer folds from 24 distinct powers of 3.
   - Base 4 gives floor 1 at every depth.
   - The relaxed anchors 2²⁰, 2²⁴, 2²⁶, 2³⁶ obey the lemma and have v₃(n) ≤ 2.
   - SELFTEST PASSED.

---

## P0. Premise checks (`raw/P0.txt`)

### P0.1 The cyclic carry-drop lemma (PROVED)

1. Mod M = 3^L − 1 we have 3^e ≡ 3^(e mod L). So N ≡ Σ_(i<L) c_i·3^i with c_i ≥ 0 and Σ c_i = w. A digit 2 in N counts as two copies.
2. While some c_i ≥ 3, trade three copies of 3^i for one copy of 3^((i+1) mod L). The value mod M doesn't change, because 3·3^(L−1) = 3^L ≡ 1, and Σ c_i drops by exactly 2.
3. The process stops, leaving digits in {0, 1, 2}: an integer Y in [0, M] with Y ≡ N and S₃(Y) = w − 2·(number of carries). Y = 0 is impossible for N > 0, because the digit total stays ≥ 1. If M | N then Y = M = 22…2, which is the chosen representative. So X = Y. ∎

| check | cases | failures |
|---|---|---|
| random multisets, L ∈ {2…72}, w ≤ 60, repeats allowed | 10,000 | 0 |
| exhaustive, L = 2…4, w = 1…6, exponents < 3L | 24,490 | 0 |

**Corollary (PROVED).** For every n ≥ 1, S₃(2ⁿ mod 3^L − 1) ≤ S₃(2ⁿ) with equal parity. For 2ⁿ ∈ 𝒞₃ the right side is wt₃(2ⁿ). Every weight is even, since S₃(x) ≡ x mod 2.

### P0.2 Tail divisibility (PROVED + checked)

2 is a primitive root mod 9, hence mod every 3^k, so ord_(3^k)(2) = 2·3^(k−1).
- **(m, []):** 2ⁿ ≡ 1 mod 3^(m+1) ⟺ 2·3^m | n.
- **(j, [j]):** 2ⁿ ≡ 1 + 3^j mod 3^(j+1) ⟹ 2·3^(j−1) | n and **v₃(n) = j − 1 exactly**. Checked for j = 2…11: the least solutions are 2·3^(j−1), with 0 violations.
- **n mod 4 is not forced.** With n = 2·3^(j−1)·t, odd t gives 2 mod 4 and even t gives 0 mod 4. The tables keep both. This is a small correction to 325's "n ≡ 0 mod 4·3²⁰", which was a property of the classes that survived its base, not of the tail itself.

### P0.2 Factorizations (each cyclotomic piece factored; the product re-multiplied to 3^L − 1 exactly)

| L | 3^L − 1 | ord of 2 mod the odd part |
|---|---|---|
| 18 | 2³·7·13·19·37·757 | 756 = 2²·3³·7 |
| 36 | 2⁴·5·7·13·19·37·73·757·530713 | 265,356 = 2²·3⁶·91 |
| 54 | 2³·7·13·19·37·109·433·757·8209·19441·19927 | 53,003,160 = 2³·3⁵·27265 |
| 72 | 2⁵·5·7·13·19·37·41·73·757·6481·530713·282429005041 | 70,607,251,260 = 2²·3¹²·33215 |
| 108 | 2⁴·5·7·13·19·37·73·109·433·757·8209·19441·19927·530713·150094634909578633 | 30,769,400,156,463,619,560 = 2³·3¹⁸·9927650005 |

**The coupling.** ord₇₅₇(2) = 756 and ord₅₃₀₇₁₃(2) = 66339, so gcd = 189 = 27·7. Through n mod 7 the 7·13 = 91-coset and the 7-coset are linked, and that's exactly how the L = 36 count comes out at 265356/1458 = **182**, as you predicted.

## E1. The tail tables (`raw/E1_*`)

### Level L = 18: the 14 integers

The candidates are n ≡ 0 mod 54 (n ≥ 3), giving 14 classes mod 756. Their S₃ histogram is {16: 2, 18: 5, 20: 1, 22: 1, 24: 4, 28: 1}. The two minimizers are:
- n ≡ 1350: X = 202001201001122020 (base 3), S₃ = 16;
- n ≡ 1458: X = 210212211010110100, S₃ = 16.

**So 3¹⁸ − 1 alone proves the tail has weight ≥ 16, and no more.** Every row is in `raw/E1_L18_k3.json`.

### Level L = 36: 182 integers, floor 24

The histogram runs {24: 1, 26: 5, 28: 8, 30: 14, 32: 21, 34: 27, 36: 29, …, 52: 1}. The mean is 36, which is your "average digit sum is L". The single minimizer is n ≡ 422820 mod 265356, with X = 201100220001002220000011020102200000.

**Weights 16, 18, 20 and 22 die on the deep tail in one 182-row table.**

### Levels 54 and 72

| L | classes | floor | histogram low end |
|---|---|---|---|
| 54 (k = 5) | 109,060 | 30 | 30: 7, 32: 14, 34: 43, 36: 162 |
| 72 (k = 12) | 66,430 | **40** | 40: 1, 42: 1, 44: 1, 46: 4, 48: 13 |

Both run in under a second. Joint 54 + 72 at k = 12 gives 40, so L = 54 adds nothing on top of L = 72 at that depth. 3³⁶ − 1 and 3¹⁸ − 1 are implied by 72, since folding twice only lowers S₃.

**L = 108** would have 3.97·10¹⁰ deep-tail classes, too many to list. It's used below only as a lift.

### The depth sweep W(L, k) (`raw/E1_depth.txt`)

| L \ k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 18 | 4 | 4 | 12 | 16 | | | | | | |
| 36 | 4 | 4 | 12 | 18 | 18 | 24 | 24 | | | |
| 54 | 4 | 4 | 12 | **28** | 28 | 30 | | | | |
| 72 | | | | | | | **36** | 38 | 38 | **40** |

The class counts at L = 72 are 48.4M (k = 6), 5.4M (k = 8), 598k (k = 10) and 66k (k = 12).

The floors at k ≤ 2 are pinned by real powers: S₃(2⁴) = 4 (a shallow class), and 2¹⁸ = 12 at k = 2. That's the carry-drop stopping exactly where small powers of 2 live.

### The Universal Empty-Tail Theorem

For n ≥ 5 (so the 2-part of 2ⁿ mod 3^L − 1 vanishes) and 2ⁿ ∈ 𝒞₃:

| 3-adic depth | weight floor | source |
|---|---|---|
| 2·3³ \| n (j ≥ 4) | ≥ 28 | L = 54 |
| 2·3⁶ \| n (j ≥ 7) | ≥ 36 | L = 72 |
| 2·3¹¹ \| n (j ≥ 12) | ≥ 40 | L = 72 |

So the #406 tail leaf (j, [j]) is empty for every weight w ≤ W − 2 at those j. The same holds for (m, []) with m = k. That's the pencil-and-paper tail fold 325 asked for: one table per L, for all weights below its floor at once.

## E2. Where the carry-drop stops, and the full node map

### Anchors (`raw/CTRL.txt`)

| n | wt₃(2ⁿ) | S₃ mod 3³⁶ − 1 | v₃(n) | status |
|---|---|---|---|---|
| 0 | 1 | 1 | ∞ | in every tail class 3-adically, but 1 ≢ 0 mod 2⁴, so it escapes through the 2-part (needs n ≥ 5) |
| 2 | 2 | 2 | 0 | shallow, and n < 5 |
| 8 | 4 | 4 | 0 | shallow class, genuine |
| 20, 24, 26, 36 | 14, 10, 14, 18 | equal | 0, 1, 0, 2 | relaxed anchors; the lemma holds with equality; none is deep |

The carry-drop never kills a true anchor. Anchors sit at small v₃(n), where the floor is genuinely 4–18.

### The depth-13 node map at L = 72 (`raw/E2_nodemap72.*`, 59 s on 3 workers)

Every n lies in one class c mod 2·3¹² = ord_(3¹³)(2). 2ⁿ ∈ 𝒞₃ needs K_c = 2^c mod 3¹³ to have 0/1 digits. Exactly **4096** classes qualify, one for every 13-trit 0/1 unit. On a class, 2ⁿ − K_c = 3¹³·(rest), with rest of weight w − wt(K_c), so

  w ≥ B(c) := wt(K_c) + min over 66,430 sub-classes of S₃((2ⁿ − K_c) mod 3⁷² − 1).

| B(c) | 4 | 38 | 40 | 42 | 44 | 46 | 48 | 50 | 52 | 54 | 56 | 58 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| classes | 1 (c = 8) | 1 (c = 2) | 4 | 29 | 126 | 367 | 907 | 1322 | 946 | 345 | 43 | 5 |

Inside the two exceptional classes (`raw/E2_class8.txt`):
- **c = 8:** the bound 4 occurs only at n ≡ 8 mod 70,607,251,260. The next sub-class needs 46.
- **c = 2:** 38 occurs only at n ≡ 2 mod ord₇₂; the next needs 48.

### Chasing 2⁸'s class (`raw/E2_anchor_chase.txt`)

| step | lifts checked | best lift other than n = 8's | new modulus |
|---|---|---|---|
| through 3⁵⁴ − 1 | 1,558 | S₃ ≥ 36 | 110,006,097,463,080 |
| through 3¹⁰⁸ − 1 | 20,418,561 (1m47s) | S₃ ≥ 48 | 2,246,166,211,421,844,227,880 |

**Theorem (PROVED lemma + COMPUTER-ASSISTED, exact).** Let 2ⁿ ∈ 𝒞₃ with n ≥ 5. Then:
- n ≢ 8 mod 70,607,251,260 ⟹ wt₃ ≥ 38 (and ≥ 40 unless n ≡ 2 mod that number);
- n ≡ 8 mod 70,607,251,260 but not mod 110,006,097,463,080 ⟹ wt₃ ≥ 36;
- n ≡ 8 mod 110,006,097,463,080 but not mod 2,246,166,211,421,844,227,880 ⟹ wt₃ ≥ 48.

**So every counterexample (n > 8) with wt₃ ≤ 34 has n ≡ 8 mod 2.246·10²¹, hence n > 2.2·10²¹.** Combined with 338 (wt₃ ≥ 20), the open weights 20–34 are confined to one residue class, the shadow of 2⁸.

## Lethal controls (`raw/CTRL.txt`)

| Control | Result |
|---|---|
| Planted c ≠ 1 tails (c·2ⁿ ≡ weight-16 Y, n in the deep class), 2 at L = 36 and 2 at L = 72 | table minima 16, 14, 16, 16, all ≤ 16: **4/4 alive**. PASS |
| True small solutions n = 0, 2, 8 | 0 escapes through the 2-part; 2 and 8 are shallow; the lemma holds with equality. PASS |
| Floor sharpness (L = 36) | the minimizer X* is the fold of 24 *distinct* powers of 3 (exponents listed), wt₃(N) = 24 and N ≡ X*: the fold can't say more on that class. PASS |
| Base 4 commensurable | S₄(4^m mod 4^L − 1) = 1 for every m < 300 and L = 6, 12, 18: floor 1, no information. The base-3 floor needs 2 and 3 to be multiplicatively independent. PASS |
| Relaxed anchors 2²⁰, 2²⁴, 2²⁶, 2³⁶ | lemma holds (equality); v₃ ≤ 2. PASS |
| `blindspot_harness.py --selftest` | SELFTEST PASSED |

## Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| Cyclic carry-drop lemma | PROVED | A (digit-level) | — | No |
| Tail divisibility v₃(n) = j − 1 | PROVED | A | — | No |
| W_tail = 16, 24, 30, 40 (L = 18, 36, 54, 72); depth sweep | COMPUTER-ASSISTED (exact tables) | D | finite description | No |
| Universal Empty-Tail Theorem (j ≥ 7 ⇒ wt ≥ 36; j ≥ 12 ⇒ wt ≥ 40) | PROVED + COMPUTER-ASSISTED | D | all n in a 3-adic class | No |
| "757 alone kills the tail" | 3¹⁸ − 1 fold alone gives exactly 16, not > 16: the pencil kill is 3³⁶ − 1 (HEURISTIC remains for the single-prime phrasing) | — | — | No |
| Node map: 4094/4096 classes ⇒ wt ≥ 40 | COMPUTER-ASSISTED | D | finite description | No |
| wt₃ ≤ 34 ⇒ n ≡ 8 mod 2.246·10²¹ | COMPUTER-ASSISTED | D | anchor class | No (the class contains 2⁸) |

## Updated #406 benchmarks

- Weight floor wt₃ ≥ 20 (338), now with a structural clamp: **weights 20–34 force n ≡ 8 mod 2.246·10²¹.**
- Deep tails (v₃(n) ≥ 6) need wt₃ ≥ 36, for all n, from a single 48.4M-class table.
- Co-weight ≤ D − 10 and R ≥ 5 are unchanged.

## Where this points

1. **Keep lifting 2⁸'s class.** Each new L whose 2-clock adds fresh primes multiplies the modulus by a large factor, and so far the non-8 lifts sit at 36–48. If that pattern holds for an infinite chain of L's (HEURISTIC), then a counterexample of weight ≤ 34 would have to be ≡ 8 modulo arbitrarily large numbers. That's just n = 8. Proving that requires a reason why the non-8 lifts stay heavy: a genuinely new statement about how 2ⁿ's cyclotomic coordinates spread out.
2. **Close weights 20–34 outright with a non-fold lens.** On the single class n ≡ 8 mod 2.2·10²¹, a 2-adic lens or 325's exact-position base has only one residue to fight, which makes it a very small job.
3. **The co-weight side has a mirror.** (3^D − 1)/2 − 2ⁿ (the all-ones D-trit number minus 2ⁿ) has digits in {0, 1} too, with weight equal to the co-weight, so the same fold bounds the number of zero-trits. Expect the same 4096-class map to clamp co-weight.
