# Build 383: the half-tube volume constant, the post-tape discrepancy, and where the ghost limits sit

Folder: `discrepancy383/` (`scripts/`, `raw/`, this file). Synced from `adelicskew351/` (lattice, N_n vs V_n, the G series), `halftube334/` (`spectrum334.py`, the renewal recursion), `ringdown350/`, `mahlerz321/`, 380's sieve engine (334's tree, with candidate output) and `harness294/`.

All counts are exact integers. V_n is an exact rational. c_open is bracketed with exact rationals.

---

## The short version

1. **The three half-tube counts are one count, and c_open is now certified to 80 digits (PROVED + COMPUTER-ASSISTED).**
   - 351's backward count, 334's residue-class count and 334's renewal recursion all count the same words. The proof is two small lemmas about the greedy 3/2 digits of 1 (P0.1).
   - Checked for n = 1 … 39: **0 differences**. The tree count runs to 26; the backward and renewal counts run to 39, where S(39) = 11,433,612.
   - **c_open = 1.551045188447698091739885056832742063833069618117885821088258637380452…**, certified to 80 digits after the point. The bracket comes from the exact partial sum of D′(2/3) plus an exact geometric tail bound, and its width is 4·10⁻⁸².
   - The next correction decays like (0.7327)ⁿ, from the second zero of 1 − D(x) at |x| ≈ 0.910.

2. **The post-tape sign is not persistent. It runs in long streaks across B and flips (COMPUTER-ASSISTED to X = 2⁴⁸).**
   - I computed exact N_n(2ᴮ) and V_n(2ᴮ) for every B = 12 … 48 and every n up to extinction (330 million survivors at B = 48, n = B + 1).
   - Mean Z over the post-tape depths, by B:
     - **+0.4 to +1.6 for B = 12–18;**
     - **−0.5 to −1.6 for B = 19–32** (351's 2²⁰ deficit sits inside this stretch);
     - about 0 for B = 33–46;
     - **+1.0 and +1.6 at B = 47–48.**
   - Per depth r, the signs split almost evenly, e.g. 19 vs 18 at r = 1. The only steady lean is the very deep tail (r ≥ 31, V ≈ 5–60), which runs 9–15% under the volume. That's the same deficit as 381's record undershoot.

3. **The half tube is over-dispersed because survivors come in chains, but less than independent chains would give (MEASURED).**
   - Survivors chain as m → ⌈3m/2⌉. The chains average length 2, with cluster index D = Σsize²/Σsize = **3.00** (geometric chains).
   - E[Z²] climbs with B: **1.30 (B = 12–24), 1.93 (25–34), 2.54 (35–48)**, heading toward D = 3. Small boxes are more regular than independent clusters, and the gap closes as the box grows.
   - The 9/8 relay is much noisier: E[Z²] = 4.84, mean Z = +0.48, running *over* the volume as 351 saw.
   - The B₅ relay is near-unit-dispersion (E[Z²] ≈ 1; measured 1.23, mean −0.02). Its first post-tape step is exact: **N_{B+1} = 2^(B−1) − 1 for every B = 10 … 30**.

4. **The ghost limit −G is exactly uniform on [0, 1/2) for tape survivors, and that's PROVED by the renewal (PROVED + MEASURED).**
   - On all integers, −G has the symmetric (2/3)-coin law on [0, 1], mean 0.50000.
   - On the 29,414 (B = 26) and 148,748 (B = 30) tape survivors, every one of 10 bins holds 0.100, and the mean is 0.2500.
   - The reason: among admissible words, those whose value lies below x number about c·x·(3/2)ⁿ. Run the renewal with x's own greedy digits and the sum telescopes to x. So survivors' offsets are spread exactly like length.
   - It is *not* the step density of the greedy map I predicted first. That density lives in the middle of words, and −G reads the front.
   - The very deepest cells lean a little toward 1/2: top-50 per octave 0.521 ± 0.008, top-5 0.565 ± 0.026. The deep survivors as a group (1,115 cells with T ≥ 60 below 2³⁴) are uniform. I'd call the lean suggestive, not established.

**Wall break: No.** The volume constant is closed, the discrepancy has no persistent sign, and the ghost limit of a survivor is just a uniform random offset. Nothing here singles out an eternal cell.

---

## P0. One count, three faces (`raw/P0.txt`, `raw/back39.txt`, `scripts/copen383.py`, `scripts/backcount383.c`)

### P0.1 The equivalence (PROVED)

**Setting.** Write z = 2/3. A word w of length n is *admissible* when every tail of w0^∞ has Σ w_{t+s}(2/3)^s < 3/2. Equivalently, every tail has value v(·) := Σ_{j≥1} w_{t+j−1} z^j < 1. Let d₁d₂d₃… be the greedy digits of 1: take d_j = 1 exactly when the running sum plus z^j is ≤ 1. The remainders r_j stay in [0, 1) for j ≥ 1, and v(σʲd) = r_j.

**Lemma A (below the edge ⇒ value < 1).** Suppose u ends in zeros and every tail of u is lexicographically below d. Then v(u) < 1.
- Proof, by induction on the number of 1s. If u = 0^∞, v = 0.
- Otherwise u and d first differ at some j with u_j = 0 and d_j = 1, since d has infinitely many 1s and u doesn't. The rest u′ is a tail of u, so v(u′) < 1 by induction.
- Then v(u) = Σ_{i<j} d_i z^i + z^j·v(u′) < Σ_{i≤j} d_i z^i ≤ 1. ∎

**Lemma B (above the edge ⇒ value > 1).** If u >_lex d, then v(u) > 1.
- At the first difference, u_j = 1 and d_j = 0. Greedy refused the 1 there, so Σ_{i<j} d_i z^i + z^j > 1, and v(u) is at least that. ∎

So **admissible ⇔ every tail of w0^∞ is lexicographically below d**. The edge word itself qualifies too, since every tail of d has value r_j < 1, so by B no tail is above d, and it can't equal d.

**The renewal.** Compare an admissible w with d.
- Either w is the n-prefix of d. That's admissible, because its tails sit below the tails of d.
- Or w first drops below d at some j ≤ n with d_j = 1 and w_j = 0, and then continues with *any* admissible word of length n − j. The tails starting at or before j are below the corresponding tails of d, which are below d.

That gives **N(n) = 1 + Σ_{j≤n, d_j=1} N(n − j)**.

**The residue side.** By 334's template lemma, a class R mod 2ⁿ keeps a non-empty half-open interval after n steps exactly when its length-n parity word passes the prefix rule. The class ↔ word map is a bijection. So **S_open(n) = S(n) = N(n)** for every n. ∎

**COMPUTER-ASSISTED cross-check.** I computed the three counts independently:
- the renewal in exact integers;
- 351's backward walk in C (N_k = d·3^(k−1) + 2N_{k−1}, legal iff 2N_k < 3^k), to n = 39;
- 334's own Python tree, which walks classes with exact template constants, to n = 26.

**0 differences.** Sample values: S = 2, 3, 5, 8, 12, 18, 27, 40, 60, 90, 134, 201 (n = 1 … 12); S(27) = 88,123; S(39) = 11,433,612.

### P0.2 c_open to 80 digits (PROVED form, COMPUTER-ASSISTED digits)

The renewal's generating function is F(x) = 1/((1 − x)(1 − D(x))), with D(x) = Σ d_j x^j.
- D has 0/1 coefficients, so |D(x)| ≤ D(|x|).
- On |x| = 2/3 the only point with |D| = 1 is x = 2/3, because d₁ = 1 makes the gcd of the exponents 1.
- So 2/3 is the unique dominant pole, simple because D′(2/3) > 0, and N(n) = c·(3/2)ⁿ(1 + o(1)) with **c = 1/((1 − z)·z·D′(z))** at z = 2/3.

Certification (`scripts/copen383.py`):
- The digits d₁ … d₄₈₀ are computed with exact rational remainders. The identity Σ_{j≤J} d_j z^j = 1 − z^J r_J holds exactly, which checks the digits.
- The partial sum of D′(2/3) is exact. The tail is bounded by Σ_{j>J} j z^(j−1) = ((J+1)z^J(1−z) + z^(J+1))/(1−z)², which is 4.3·10⁻⁸² at J = 480.

| quantity | certified value |
|---|---|
| D′(2/3) | 2.90126943658143582701295206380224554423278876011910045376855821626791… |
| **c_open** | **1.5510451884476980917398850568327420638330696181178858210882586373804522…** |

The two ends of the bracket agree to **80 digits after the point**.

As a sanity check, N(n)/(3/2)ⁿ matches c to 7, 15, 19 and 25 digits after the point at n = 50, 100, 150 and 200. The error shrinks by about 0.733 per step. That matches the ratio (2/3)/0.9099 to the next zero of 1 − D, at modulus 0.910.

The greedy digits of 1 start 1010000010010010100000000010000001000010000001001001010000…; there are about 0.2 ones per digit.

---

## E1. The post-tape discrepancy (`raw/half_disc.json`, `raw/relay9.txt`, `raw/relay5.txt`, `raw/E1_analysis.txt`, `raw/E1_perB.txt`, `raw/E1_halfclust.txt`)

### E1.1 Engines (COMPUTER-ASSISTED)

- **Half tube.** N_n(2ᴮ) = #{1 ≤ m ≤ 2ᴮ : the first n letters are admissible} = #{m ≤ 2ᴮ : T_cell(m) ≥ n + 1}. I ran 380's sieve octave by octave up to **B = 48** (2.8·10¹⁴ integers, 38 s) and accumulated. It reproduces 351 exactly at 2²⁰: N₂₅ = 1195, N₃₀ = 284, V₃₀ = 290.44. There was no overflow.
- **Relays.** `scripts/relaydisc383.c` branches 350's transducer over all legal tapes (2ᴮ of them) and rings each tank down, for every B in one pass. N_n(q^B) counts tapes legal for n digits. I checked it against a brute-force walk over every m ≤ q^B: 10 of 10 cases match (relay B = 3 … 6, B₅ B = 3 … 8). Runs: 9/8 relay to **B = 30 octal digits (X = 2⁹⁰)**, B₅ to **B = 30 (X = 2⁶⁰)**, about 2 s each.
- V_n(X) = |D_n|·(X − 1)/qⁿ, exact. Z = (N − V)/√V. I only used cells with V ≥ 5.

For n ≤ B every class has its full share, and N − V = S(n)/2ⁿ (tiny). Everything interesting is post-tape, n = B + r.

### E1.2 The sign question (MEASURED)

Mean Z over r = 1 … 35, by B (half tube):

| B | 12–18 | 19–25 | 26–30 | 31–34 | 35–41 | 42–46 | 47 | 48 |
|---|---|---|---|---|---|---|---|---|
| mean Z | +0.4 … +1.6 | −0.5 … −0.9 | **−1.2 … −1.6** | −0.5 … 0 | +0.2 … +0.3 | −0.4 … 0 | +0.99 | +1.61 |

**The sign comes in streaks and flips.** It is positive for B ≤ 18, negative from 19 to 32, and positive again at 47–48. The streaks exist because the boxes are nested: N_n(2ᴮ) includes everything below 2^(B−1). A lucky deep family raises a whole run of B together.

351's "16 vs 21.8" at 2²⁰ was a reading from the middle of the long negative streak.

Per depth r, pooled over B:
- r = 1: 19 above, 18 below. r = 10: 18 vs 19. r = 20: 13 vs 18.
- Mean Z per r stays between −0.3 and +0.14 for r ≤ 30.
- The only consistent lean is the deep tail, **r = 31–35**: mean Z of −0.5 to −0.9, 15–16 of 20 cells below the volume, and counts 9–15% under V. That's the record zone: V is 5–60 there, and these are the last few survivors in each box. It's the same deficit 381 found in the half-tube records (2.2 steps under the independent prediction, about half of it from chains). In steps, a 12% count deficit is ln(0.88)/ln(4/3) ≈ −0.45 steps.

**Answer:** the post-tape sign is **not** a persistent bias. It's a slow random walk in B with mean ≈ 0 (pooled over 1,099 cells: mean Z −0.17). The deep record zone runs ~10% short, and chains of relatives explain much of that.

### E1.3 The spread, and the chains (MEASURED)

Half-tube survivors chain up: if m survives n + 1 steps, its child ⌈3m/2⌉ survives n. I grouped the survivors in every box B = 14 … 34 and every depth r = 1 … 30 into chains (`scripts/halfclust383.py`, 541 cells):

- There are almost exactly N/2 chains. At B = 34, r = 1: 1,129,354 survivors in 564,634 chains.
- The cluster index is D = Σ size²/Σ size = **3.00**, which is what geometric chain lengths with continuation 1/2 give. It drops a little in the deep tail (2.5–2.9).
- If chains were independent, the count would have variance D·V, so E[Z²] ≈ 3.

| B window | cells | mean Z | E[Z²] |
|---|---|---|---|
| 12–24 | 270 | +0.01 | **1.30** |
| 25–34 | 339 | −0.87 | **1.93** |
| 35–48 | 490 | +0.22 | **2.54** |
| same 541 cells as the chain census | 541 | | 1.48 (vs D = 2.80) |

So the half tube **is** over-dispersed, and the chains are why. But small boxes are steadier than independent chains: the integers fill the residue classes more evenly than random draws would. The excess grows toward D = 3 as the boxes get bigger. Part of 351's question is now answered: the over-dispersed variance is the chain structure k → ⌈3k/2⌉, and the shortfall below D is lattice regularity that fades with B (MEASURED; that it fades all the way to 3 is HEURISTIC).

### E1.4 The relays (MEASURED)

| relay | B range | cells | mean Z | E[Z²] | r = 1 |
|---|---|---|---|---|---|
| 9/8 (X = 8ᴮ) | 10–30 | 171 | **+0.48** | **4.84** | 12 above, 9 below |
| B₅ 5/4 (X = 4ᴮ) | 10–30 | 351 | −0.02 | 1.23 | **N − V = −1 + 2^(−B−1) at every B** |

- **The 9/8 relay runs over its volume and is very noisy.** Its chain rule is exact: the digits of T(m) are the digits of m shifted. But a legal survivor's child is legal with probability only 1/4, so chains are short, and they can't explain an E[Z²] of 4.8. The excess comes from the tank residues themselves. After the tape ends, the tank values C_B mod 8 are not spread like random numbers. Cause: OPEN.
- **B₅ is the opposite: almost perfectly regular at the first step.** Exactly 2^(B−1) − 1 of the 2ᴮ legal tapes leave an odd tank, at every B from 10 to 30 (COMPUTER-ASSISTED; a proof is OPEN). After that, it settles to near-unit dispersion (E[Z²] ≈ 1).

So the three targets give three different second-moment pictures: regular-then-chained (half tube), over-dispersed (relay) and near-unit-dispersion (B₅). None of them shows a persistent sign that grows with B.

---

## E2. Where −G sits (`raw/E2.txt`, `raw/E2_top.txt`, `scripts/ghostG383.py`, `scripts/ghosttop383.py`)

−G(k₀) = (1/3)Σ ε_t(2/3)ᵗ is computed exactly to 60 steps, with a tail of at most (2/3)⁶⁰ ≈ 2.7·10⁻¹¹. That never moved a value across a bin edge: 0 ambiguous cases.

### E2.1 All integers (COMPUTER-ASSISTED)

For all k₀ ∈ [1, 2¹⁸] the mean is **0.50000**, exactly half lie below 1/2, and the 20-bin histogram on [0, 1] is symmetric:

0.010 0.022 0.032 0.042 0.048 0.058 0.061 0.072 0.078 0.078 | 0.078 0.078 0.072 0.061 0.058 0.048 0.042 0.032 0.022 0.010

That's the (2/3)-coin series, exactly as the brief said. [1, 2¹⁸] hits every 18-letter word once, so this is the true law up to a (2/3)¹⁸ blur.

### E2.2 Tape survivors: exactly uniform on [0, 1/2) (PROVED + MEASURED)

| group | n | mean −G | 10 bins on [0, 1/2) |
|---|---|---|---|
| B = 26 tape survivors | 29,414 | **0.2500** | 0.100 0.100 0.100 0.100 0.100 0.100 0.101 0.100 0.100 0.100 |
| B = 30 tape survivors | 148,748 | **0.2499** | 0.100 in every bin |
| deep survivors m ≤ 2³⁴, T ≥ 60 | 1,115 | 0.2478 | 0.091 0.095 0.112 0.111 0.112 0.100 0.090 0.094 0.099 0.095 (χ² ≈ 7.8 on 9 dof vs uniform) |
| deeper, T ≥ 66 | 193 | 0.2541 | noisy, consistent with uniform |

**Why uniform (PROVED).** −G = δ, the real offset of the cell's surviving point, and u = 2δ ∈ [0, 1) is read off the word as Σ ε_t z^(t+1). Ask how many admissible length-n words have value below x. Run the renewal with x's own greedy digits e(x) instead of d:

  N_x(n) = 1 + Σ_{j: e_j(x)=1} N(n − j) ≈ c·(3/2)ⁿ·Σ_j e_j(x) z^j = **c·(3/2)ⁿ·x**.

So the fraction of admissible words with value below x tends to x. **The offsets of survivors are spread exactly like length on [0, 1/2).** Tape survivors at B are a uniform sample of admissible words of length B + 1, because integers hit every residue class equally. So their −G is uniform up to an O((2/3)^B) blur, and that's what the 0.100s show.

**What I predicted first, and why it was wrong.** I expected the step density of the greedy 3/2 map, Σ_j (2/3)ʲ·[u < r_j]: 0.155 falling to 0.053 across the bins. That density is what the *middle* of a long admissible word sees, where there are constraints from both sides. −G reads the *front* of the word, which only feels constraints from the right, and the front is flat. The data rejects the step density at total variation 0.166 and accepts the flat law.

### E2.3 Champions and the very deepest cells (MEASURED, weak)

Here a percentile is −G/(1/2), which is uniform if nothing is special.

| group | n | mean percentile | uniform sd | quintile counts |
|---|---|---|---|---|
| top-50 per octave, B = 16–40 | 1,250 | **0.521** | 0.008 | 224 240 247 253 286 |
| top-5 per octave | 125 | **0.565** | 0.026 | 14 23 30 24 34 |
| octave champions | 25 | 0.585 | 0.058 | 1 6 8 2 8 |
| decade + octave champions (20 named cells) | 20 | 0.668 | 0.065 | — |

The named champions:

| k₀ | −G |
|---|---|
| 4 | 0.2259 |
| 53 | 0.3830 |
| 149 | 0.3696 |
| 8101 | 0.4088 |
| 690773 | 0.3467 |
| 9547742 | 0.2908 |
| 13272845 | 0.4627 |
| 396683704 | 0.1327 |
| 5328275054 | 0.2696 |
| 27255143437 | **0.4749** |
| 704731028141 | **0.4812** |
| 119619616250377 | **0.4993** |
| 9850069454682037 | 0.3977 |
| 14775104182023056 | 0.0966 |

The very deepest cells lean toward the upper edge δ → 1/2. That's a cell whose surviving point sits just under the half-open edge, with a word that starts like the edge word d. The lean is 2.5–2.6 nominal sd for the top-50 and top-5. But those lists are full of parent-child pairs (E1.3), so the real sd is about √3 bigger, which leaves roughly 1.5 sd. Meanwhile the 1,115 deep survivors with T ≥ 60 show no lean at all. **Suggestive, not established (OPEN).** If it's real, it says records prefer to start on the edge word, and that's testable on the 10¹⁶–10¹⁷ decade lists.

So, to the brief's question of where −G concentrates on deep survivors: **nowhere.** It's flat on [0, 1/2), PROVED for tape survivors and MEASURED for deep ones, with at most a faint upper-edge lean among the very top records.

---

## Controls (`raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`, `scripts/ctrl383.py`)

| control | expected | got |
|---|---|---|
| C1 4/2 | lattice collapse | m = 1 … 4096 land in **2** depth-10 cylinders, 2,048 each |
| C2 critical odd 3/2 relay | V = (X − 1)/2 forever, \|N − V\| ≤ 1 | **max \|N − V\| = 1/2** for X = 10², 10³, 10⁴, 10⁵ and n = 1, 5, 10, 20, 40: the eternal family fills its volume exactly |
| C3 ghosts | legal forever, real ≤ 0 | relay −5 and −9: 400 digits all in {3, 7}. Half tube −9/19 (word 100100…): legal for 300 letters, **−G = 9/19 and x₀ − G = 0 to 10⁻⁵³**, so the ghost's eternal candidate is exactly 0 (334's phantom law). 0 is legal with x₀ − G = 0. −1/2 (word 1^∞) is refused. |
| B₅ relay | comparison | near-unit-dispersion (E[Z²] = 1.23); first post-tape step exactly 2^(B−1) − 1 |
| relay engine vs brute force | match | 10 of 10 (B ≤ 6 relay, B ≤ 8 B₅) |
| three counts | equal | 0 differences, n ≤ 39 |
| harness | pass | SELFTEST PASSED |

## Status ledger

| claim | tag |
|---|---|
| Admissible ⇔ all tails below the edge word; S = S_open = N for every n | PROVED (cross-check: 0 differences to n = 39) |
| c_open = 1/((1−z)zD′(z)) at z = 2/3, simple dominant pole | PROVED |
| c_open to 80 digits | COMPUTER-ASSISTED (exact rational bracket) |
| Next correction rate 0.733ⁿ (zero of 1 − D at 0.910) | MEASURED (numerical root + observed decay) |
| Exact N_n, V_n: half tube to 2⁴⁸, relays to 8³⁰ and 4³⁰ | COMPUTER-ASSISTED |
| Post-tape sign is streaky, not persistent | MEASURED |
| Deep-tail deficit (~10%, r ≥ 31) | MEASURED; ties to 381's record undershoot (HEURISTIC) |
| Half-tube chains: cluster index 3.00; E[Z²] 1.3 → 1.9 → 2.5 | MEASURED |
| Relay over-dispersion (E[Z²] 4.8) | MEASURED; cause OPEN |
| B₅ first post-tape step N = 2^(B−1) − 1 | COMPUTER-ASSISTED (B = 10 … 30); proof OPEN |
| Survivors' offsets are uniform: N_x(n)/N(n) → x | PROVED |
| −G uniform on [0, 1/2) for tape survivors | PROVED + MEASURED (0.100 per bin) |
| Upper-edge lean of the very top records | OPEN (≈ 1.5 sd after clustering) |

## Audit 269 table (Build 383)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | the edge-word lemmas and the renewal; S = S_open = N; c_open's pole formula; the length law N_x(n)/N(n) → x (all PROVED) |
| **B** (heights and size) | nothing new |
| **C** (statistics) | streaky discrepancy sign; deep-tail ~10% deficit; chain index 3.00 and E[Z²] climbing toward it; relay E[Z²] 4.8; B₅ near-unit-dispersion; uniform −G; weak edge lean of top records (MEASURED) |
| **D** (finite window) | c_open to 80 digits; exact grids for the half tube (B ≤ 48) and both relays (B ≤ 30); three-way count agreement to n = 39 (COMPUTER-ASSISTED) |
| **Closure axis** | C1 collapse; C2 exact volume with \|N − V\| ≤ 1/2; C3 ghost candidates exactly 0 |
| **Empty cell** | **Still empty.** N_n − V_n has no persistent sign through 2⁴⁸. Survivors' ghost limits are uniform offsets. The cell would need one box that never empties, and every box so far empties on schedule. |

## Standing benchmarks after 383

| Benchmark | Before | Now |
|---|---|---|
| c_open | 1.5510451884 (334, 10 digits) | **80 certified digits**; three counts proved equal |
| Half-tube discrepancy | X = 2²⁰ (351) | **X = 2⁴⁸**, sign streaky, deep tail −10% |
| Relay discrepancy | X = 2²⁰ | **X = 8³⁰ = 2⁹⁰** (9/8), **4³⁰** (B₅) |
| Variance law | — | half tube: chains D = 3, E[Z²] 1.3 → 2.5; relay 4.8; B₅ 1.2 |
| Ghost limit −G on survivors | unknown | **uniform on [0, 1/2) (PROVED)** |
| Wall break | No | **No** |

## What I'd weld next

1. **The B₅ "minus one".** Exactly one tape short of half leaves an odd tank, at every B. There's a hidden exact balance in the B₅ transducer. Find the one tape that breaks it, and see if the relay has a matching identity.
2. **The relay's over-dispersion.** Measure the tank residue law C_B mod 8ᵏ directly. If the tanks are lumpier than random by a fixed factor, that factor should equal E[Z²] ≈ 4.8.
3. **The edge lean.** Pull the top-200 cells of decades 10¹⁴–10¹⁷ from 334's runs and test whether −G leans toward 1/2 with enough cells to beat the clustering.
4. **Uniform offsets as a tool.** Since survivors' offsets are exactly uniform, the half tube is "integers drawn uniformly from the real survivor set". A per-box statement could start from that: count how many integers a union of shrinking real intervals can hold.

## Files

| file | what it does |
|---|---|
| `scripts/copen383.py` | the three counts, the certified c_open bracket, the convergence check |
| `scripts/backcount383.c` | 351's backward count in C, to n = 39 |
| `scripts/halfdisc383.py` | exact N_n(2ᴮ), V_n(2ᴮ) for the half tube via 380's sieve |
| `scripts/relaydisc383.c` | exact N_n(q^B) for the 9/8 and B₅ relays |
| `scripts/discan383.py` | Z grids, means, spreads, sign counts |
| `scripts/halfclust383.py` | survivor chains and the cluster index |
| `scripts/ghostG383.py` | −G for bulk, tape survivors, deep survivors, champions |
| `scripts/ghosttop383.py` | −G on the top-50 per octave |
| `scripts/ctrl383.py` | C1, C2, C3 |
| `raw/` | P0.txt, back39.txt, half_disc.json, relay9.txt, relay5.txt, E1_analysis.txt, E1_perB.txt, E1_halfclust.txt, E2.txt, E2_top.txt, CTRL.txt, CTRL_harness_selftest.txt |
