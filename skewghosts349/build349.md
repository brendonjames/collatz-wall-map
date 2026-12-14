# Build 349: the periodic ghosts of the skew rings, and why the half tube's eternal candidate isn't where the records live

Folder: `skewghosts349/`.
- `scripts/skewghosts349.py` holds one general engine, `PrefixRing`. A prefix ring is a list of branches x ≡ r (mod 2^a) ↦ (p·x + e)/2^a whose residue classes tile ℤ₂. That covers every map in this build, including the full B₃,₂ and B₅ maps, whose letters have different lengths. The script has four modes: P0, E1, E2 and CTRL.
- Raw output (`raw/`): `P0.txt`, `E1.txt`, `E2.txt`, `CTRL.txt`, `CTRL_harness_selftest.txt`.

**Synced from disk:**
- `skewadic347/` and `skewcarry348/`;
- `mahlerz321/build321.md` and `raw/E2_champions.txt`, for the record cells and their printed survivor intervals;
- `walshcoin305/build305.md`, for the relay ghosts and the [−9, −5] window;
- `clockchain310/build310.md`, for the ping-pong law and the [−9, −5] fixed points of run schedules;
- `supermart295/build295.md`, for the full B₅ map and its 4-cycles and the full B₃,₂ map with cycles {1} and {7, 9};
- `harness294/`.

**The full maps, as run:**
- **B₃,₂:** H: y/2 on y ≡ 0 (2); S: (3y + 1)/4 on y ≡ 1 (4); L: (9y + 5)/8 on y ≡ 3 (8); L′: (9y + 9)/8 on y ≡ 7 (8).
- **B₅:** H: y/2; A: (5y + 1)/4 on y ≡ 3 (4); B: (5y + 3)/4 on y ≡ 1 (4).

**Words.**
- A *periodic word* W has a *periodic point* x(W) ∈ ℤ₂, the unique 2-adic number whose string is W^∞.
- K is the number of bits W consumes, and P is the product of its slopes' numerators. A word is *net-contracting* when 2^K > P.
- A *cell* of the half tube is [k₀, k₀ + 1), and its *depth* is Build 321's number: the last step at which some point of the cell is still inside.

---

## The short version

1. **Periodic ⟹ rational, in every ring (PROVED).** One lap of W composes to 2^K·x = P·x + N, and 2^K − P is odd, so x(W) = N/(2^K − P) is the only solution in ℤ₂. Checked on about 57,000 necklaces across 7 rings, every one returning to itself.

   **But the converse is false, so the brief's equivalence needs fixing (PROVED).** In plain ℤ₂ every rational has an eventually periodic digit string. In a skew ring it doesn't: 1, 2, 7, 1/3 and 5/7 all have aperiodic strings in the 3/2 ceiling ring, because their orbits run off to infinity. The right statement is: **a rational has an eventually periodic string ⟺ its orbit stays bounded on the real line ⟺ its orbit never leaves the hull [−e_max/(p − q), 0].** A rational with odd denominator keeps that denominator forever, so a bounded orbit has only finitely many places to go.

2. **The sign law (PROVED, 0 exceptions on all necklaces checked).** With every offset e ≥ 0, N ≥ 0, so **sign x(W) = sign(2^K − P)**. Positive periodic points come exactly from net-contracting words.
   - **Constant-slope rings** are never net-contracting. Every periodic point sits in **[−1, 0]** (3/2), **[−9, 0]** (9/8 relay ring) or **[−3, 0]** (5/4), and the computed extremes hit those ends exactly.
   - **Relay targets**: C_{8/9} periodic points fill [−9, −5] (226 words) and C_{4/5} fill [−3, −1] (2,538). That is 305's and 310's window as a two-line corollary.
   - **Cones**: all 4,253 net-expanding 3x+1 necklaces with L ≤ 18 give negative points. The only integers among them are −1, −5 and −17.
   - **Full maps** (all necklaces to 18 bits): every positive cycle is net-contracting.
     - B₃,₂: {1} (2² − 3 = 1) and {7, 9} (2⁵ − 27 = 5).
     - B₅: {1, 2} and the three 4-cycles, all with 2⁷ − 125 = 3.
     - 3x+1: {1, 2} only.
     - 5x+1: {1, 2, 3, 4, 8}, {13, …} and {17, …}.

3. **The all-periodic half-tube theorem is true (PROVED). But its real content is small, and the C2 control shows why.** No positive integer has an eventually periodic string in the 3/2 ceiling ring. Your sign argument works. There's an even shorter one: k ↦ ⌈3k/2⌉ is strictly increasing for k ≥ 1, so the orbit never repeats, and since the chart is one-to-one, the string never repeats either. The trouble is that the same reasoning holds in the critical 3/2 odd relay, where *every* odd integer survives forever. Ruling out periodic survivors says nothing about aperiodic ones.

4. **"At most one point per cell" is right (PROVED). The formula is η\*(k₀) = k₀ + (1/3)·Σ ε_t(k₀)·(2/3)ᵗ.** It is the only possible eternal survivor of the cell, and it survives ⟺ every tail of k₀'s own string is below 3/2.

   **The correction, from checking it on 321's records: η\* is not where the long-lived points are (COMPUTER-ASSISTED).** For k₀ = 4, η\* = 4.2259 dies at step 2, while the cell lives to depth 12 at 4.2198. Across all nine records, η\* dies at 2, 11, 27, 34, 41, 56, 55, 73, 71, against cell depths 12, 25, 29, 39, 47, 58, 60, 75, 77. The cell depth is a *prefix* property: the tails of (ε₀ … ε_{T−1}) followed by zeros. That rule reproduces **all nine of 321's depths and all nine printed left endpoints to 15 digits**.

5. **Every ghost's real shadow is exactly 0 (PROVED).** For each periodic word, the 2-adic point x(W) and the real offset δ(W) = (1/3)·Σ ε_t(2/3)ᵗ satisfy **x(W) + δ(W) = 0**. Here is why: x_{t+1} = (3x_t + ε_t)/2 and δ_{t+1} = (3δ_t − ε_t)/2, so their sum just multiplies by 3/2 each step, and a periodic sum must be 0. For example, (100)^∞ = −9/19 and δ(100) = +9/19. So the "real ghost" η = x + δ that the brief asked about is 0 for every word, and all 69 catalogued words confirm it.

6. **The catalog (COMPUTER-ASSISTED).** The half tube has 1, 0, 1, 1, 1, 1, 2, 2, 4, 5, 7, 10, 15, 19, 29, **40** primitive periodic words at L = 1…16. The strict and closed versions agree at every L here. The number of periodic points at L = 16 is 661, and (1/L)·log₂ of that is **0.5855**, against log₂(3/2) = 0.5850. The entropy is log₂(3/2), the same 3/2-per-digit growth 347 found from prefixes.

7. **Ghost shadows buy about 1 step per bit. Random records buy 2.4 (COMPUTER-ASSISTED + PROVED reason).**
   - From N = 12 on, the integers k₀ = (−9/19 mod 2^N) follow (100) for N to N + 4 digits and reach cell depth N + 1 to N + 7.
   - Over all 33 ghost rotations with L ≤ 7 and N = 10…60, the mean is 1.1–1.7 steps per bit.
   - 321's records run at 2.32–2.63 steps per bit once k₀ > 10⁵. The prediction log(2)/log(4/3) = **2.409** comes from the (3/4)ᵗ survival law.
   - Copying a ghost spends one bit per step. Choosing freely among 2^N integers spends only log₂(4/3) = 0.415 bits per step. **Following a ghost is the worst way to spend bits.** That matches your 3.3 vs 8.0 steps-per-decade picture exactly.

---

## P0. Premises (`raw/P0.txt`)

### P0.1 Periodic words, rationals and signs

**Theorem 1 (periodic ⟹ rational).** In any prefix ring with odd slopes, the periodic word W has exactly one point x(W) ∈ ℤ₂, namely x(W) = N_W/(2^K − P_W).
*Proof.*
- Composing the branches of W gives 2^K·x_L = P·x₀ + N, with N built letter by letter: N ← p·N + e·2^K, P ← p·P, K ← K + a.
- W^∞ means x_L = x₀. That gives (2^K − P)·x₀ = N, and 2^K − P is odd, so this has exactly one solution in ℤ₂.
- By the bijection of 347 (the chart is one-to-one), that solution *is* the point with string W^∞. ∎

Eventually periodic strings UW^∞ then give rationals too, by running the |U| prefix steps backwards. Rational numbers are closed under the inverse affine maps.

**Theorem 2 (the converse, corrected).** For a constant-slope ring with p > q, a rational x ∈ ℤ₂ ∩ ℚ has an eventually periodic string ⟺ its real orbit is bounded ⟺ the orbit never leaves [−e_max/(p − q), 0].
*Proof.*
- **Bounded ⟹ eventually periodic.** Write x = a/b with b odd. Every iterate has denominator dividing b, so a bounded orbit takes only finitely many values. It repeats, and by the chart's injectivity so does the string.
- **Eventually periodic ⟹ bounded.** A periodic orbit is finite.
- **Where bounded orbits live.** Above 0, (px + e)/q ≥ (p/q)·x, so the orbit climbs without bound. Below −e_max/(p − q), (px + e)/q − x = ((p − q)x + e)/q < 0, so it falls without bound. A bounded orbit therefore never leaves the hull. (Being inside the hull once isn't enough: on 3/2, x = −0.9 with even 2-adic parity goes to −1.35 and is gone.) ∎

Checks on the 3/2 ceiling ring:
- 1, 2, 7, 1/3, 5/7 and −2 run off to infinity, so their strings are aperiodic.
- −1/3 stays in the hull and lands on −1 after one step.
- −9/19 and −27/65 are periodic with periods 3 and 4.

**So the brief's "eventually periodic ⟺ rational" holds in plain ℤ₂ but not in skew rings.** There, the positive integers are exactly the rationals whose strings never repeat.

**Theorem 3 (sign law).** If every offset e ≥ 0, then N_W ≥ 0, so sign x(W) = sign(2^K − P), and x(W) = 0 only for the all-zero-offset word.

Checked on every primitive necklace up to 16 bits (14 for the 9/8 ring) in seven rings. Each row lists the necklace count, then how many periodic points are positive / negative / zero. The point check (does x(W) really return to itself along W?) and the sign law both had 0 failures in every ring.

| ring | necklaces | positive / negative / zero |
|---|---|---|
| 3/2 ceiling | 8,800 | 0 / 8,799 / 1 |
| 9/8 relay ring | 1,212 | 0 / 1,211 / 1 |
| 5/4 | 11,464 | 0 / 11,463 / 1 |
| 3x+1 | 8,800 | 7,551 / 1,248 / 1 |
| 5x+1 | 8,800 | 2,488 / 6,311 / 1 |
| full B₃,₂ | 8,800 | 8,761 / 38 / 1 |
| full B₅ | 8,800 | 7,976 / 823 / 1 |

Hull check (constant slope): the periodic points span exactly [−1, 0], [−9, 0] and [−3, 0], against predicted −e_max/(p − q) = −1/1, −9/1, −3/1.

### P0.2 One candidate per cell, and where the records really live

**The reduction (re-derived, PROVED).** Write a point of cell k₀ as η = k₀ + δ. While η stays in the half tube, the integer parts follow k_{t+1} = ⌈3k_t/2⌉, and the offsets follow

  δ_{t+1} = (3δ_t − ε_t)/2,  with ε_t = k_t mod 2,  and survival ⟺ δ_t ∈ [0, 1/2).

Running this backwards, δ_t = (2δ_{t+1} + ε_t)/3, so after T surviving steps

  δ₀ = Σ_{s<T} ε_s·2ˢ/3^(s+1) + (2/3)ᵀ·δ_T.

**Theorem 4 (at most one eternal point per cell).**
- An eternal survivor must have δ₀ = δ\* := (1/3)·Σ_{t≥0} ε_t(2/3)ᵗ, where ε is the string of k₀ under ⌈3k/2⌉. That's the brief's (1/2)·Σ ε_t(2/3)^(t+1), written differently.
- η\* = k₀ + δ\* is eternal ⟺ every tail (1/3)·Σ_s ε_{t+s}(2/3)ˢ is below 1/2, which means every tail sum is below 3/2.

*Proof.* The second term above is at most (1/2)(2/3)ᵀ → 0. ∎

**What the records actually do (COMPUTER-ASSISTED).** A point that survives exactly T steps has δ_T in [0, 1/2) but is free after that. So the cell's depth is governed by **the prefix rule**: the largest T for which every tail of (ε₀ … ε_{T−1})0^∞ is below 3/2. That's δ_T = 0, the most forgiving choice. Its left endpoint is k₀ + Σ_{s<T} ε_s·2ˢ/3^(s+1).

| k₀ | 321 depth | prefix-rule depth | left endpoint (formula) | 321 printed | η\* dies at its own step |
|---|---|---|---|---|---|
| 4 | 12 | **12** | 4.219772279519269 | 4.219772279519269 | **2** |
| 53 | 25 | **25** | 53.382975563868747 | 53.382975563868747 | 11 |
| 149 | 29 | **29** | 149.369569923544475 | same | 27 |
| 8,101 | 39 | **39** | 8101.408765666416912 | same | 34 |
| 690,773 | 47 | **47** | 690773.346688465215266 | same | 41 |
| 9,547,742 | 58 | **58** | 9547742.290760887786746 | same | 56 |
| 60,983,717 | 60 | **60** | 60983717.404376856982708 | same | 55 |
| 396,683,704 | 75 | **75** | 396683704.132673382759094 | same | 73 |
| 5,328,275,054 | 77 | **77** | 5328275054.269555091857910 | same | 71 |

**So the eternal candidate η\* is a different point from the record piece, and it always dies first.** The infinite tails are at least as heavy as the zero-padded ones, so η\*'s own death step is always ≤ the cell depth. At k₀ = 4 the gap is enormous: η\* = 4.2259 leaves at step 2, while 4.2198… lives 12 steps.

This sharpens the problem nicely:

> **The half tube has an eternal point above 1 ⟺ some k₀ ≥ 1 has every tail of its own ⌈3k/2⌉ parity string below 3/2.**

That's one sequence per integer, with no real-number freedom left at all.

**Rational η (MEASURED).** Every A/B ∈ [1, 200] with B ≤ 40, run exactly: the longest life is **15 steps** (η = 2838/19). Small rationals do worse than integers' best cells (321: depth 25 already at k₀ = 53). I have no proof that a rational can never be eternal; that is OPEN.

---

## E1. The half-tube ghost catalog (`raw/E1.txt`)

### E1.1 Primitive periodic words with every tail ≤ 3/2, L ≤ 16

All words up to L = 8 (each listed by its least rotation). For each one, x(W) = −C_W/(3^L − 2^L) with C_W = Σ 3^(L−1−j)·2ʲ·ε_j, and δ(W) = tail₀/3:

| L | W | max tail | x(W) | δ(W) | x + δ |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | 0 |
| 3 | 001 | 27/19 = 1.42105 | −4/19 | 4/19 | **0** |
| 4 | 0001 | 81/65 = 1.24615 | −8/65 | 8/65 | **0** |
| 5 | 00001 | 243/211 = 1.15166 | −16/211 | 16/211 | **0** |
| 6 | 000001 | 729/665 = 1.09624 | −32/665 | 32/665 | **0** |
| 7 | 0000001 | 1.06217 | −64/2059 | 64/2059 | **0** |
| 7 | 0001001 | 2835/2059 = 1.37688 | −280/2059 | 280/2059 | **0** |
| 8 | 00000001 | 1.04060 | −128/6305 | 128/6305 | **0** |
| 8 | 00001001 | 1701/1261 = 1.34893 | −112/1261 | 112/1261 | **0** |

The brief's examples are rotations of these: −9/19 is (100)^∞ and −27/65 is (1000)^∞. The brief's (10)^∞ = −3/5 is a real periodic point of the ring, but it is **not** in the half tube: its tail is 9/5 > 3/2. The pattern "11" is forbidden, and so is "101" repeated. Every admissible word is sparse.

**Theorem 5 (x + δ = 0, PROVED).** Put s_t = x_t + δ_t. Then s_{t+1} = ((3x_t + ε_t) + (3δ_t − ε_t))/2 = (3/2)·s_t. A periodic s must be 0.

Checked exactly on all 69 words in the L ≤ 14 catalog and all 138 in the L ≤ 16 catalog: 0 failures.

The brief also asked whether −9/19 has a real floor of −1. Right instinct: x(W) is a 2-adic integer but not an ordinary integer, so it never *is* a cell. The only periodic word whose point is an ordinary integer is 0^∞, the trivial cell at η = 0. That is the 2-adic version of "the only real ghost is 0".

**Counts and entropy:**

| L | primitive words (strict = closed) | periodic points | (1/L)·log₂ |
|---|---|---|---|
| 4 | 1 | 5 | 0.5805 |
| 8 | 2 | 21 | 0.5490 |
| 12 | 10 | 134 | 0.5888 |
| 14 | 19 | 281 | 0.5810 |
| 15 | 29 | 444 | 0.5863 |
| 16 | **40** | **661** | **0.5855** |

The target is log₂(3/2) = 0.5850. Growth ratios at L = 12…16 run 1.72, 1.46, 1.43, 1.58, 1.49, and they average to 3/2. **The entropy of the half-tube subshift is log₂(3/2)** (COMPUTER-ASSISTED trend, agreeing with 347's exact prefix count).

### E1.2 Integer shadows of the ghosts

For each ghost x(W), take k₀ = x(W) mod 2^N, the integer that copies W for N digits, and look up its cell depth (321's rule).

**−9/19 = (100)^∞, every N = 4…64:**

| N | k₀ bits | follows (100) for | cell depth |
|---|---|---|---|
| 12 | 11 | 13 | 14 |
| 20 | 19 | 20 | 22 |
| 32 | 32 | 32 | 34 |
| 40 | 40 | 44 | 47 |
| 52 | 52 | 52 | 53 |
| 60 | 58 | 62 | 65 |
| 64 | 63 | 64 | 65 |

The shadow follows the ghost for at least its N copied digits, sometimes a few more by luck. Then it lives 1–7 more steps on random digits. **Cell depth ≈ N + 3, about 1.0 step per bit (3.3 per decade).** At N = 32 (k₀ ≈ 2.5·10⁹) the shadow reaches 34. The 321 record at about the same size (5.3·10⁹) reaches 77.

**All 33 ghost rotations with L ≤ 7, at N = 10, 20, …, 60:** the mean is 1.12 to 1.67 steps per bit. The best are (10000)^∞ at 1.67 and (000010)^∞ at 1.55. The higher ones are inflated by their N = 10 value. At N = 60 every ghost sits in 61–73.

**The records:** 2.42 (690,773), 2.50, 2.32, 2.63, 2.38 (5.3·10⁹) steps per bit. The prediction is **log(2)/log(4/3) = 2.409**.

**Why (PROVED as an accounting identity, HEURISTIC for the random tail).**
- By the bijection, the first N digits of k₀ < 2^N can be *anything*, and the 2^N integers realise each N-digit prefix exactly once. Later digits behave like coin flips.
- A random prefix survives T steps with probability about c·(3/4)ᵀ. So the best of 2^N survives about N·log 2/log(4/3) = 2.41·N steps.
- A ghost shadow spends its N bits copying one fixed admissible word. That is one particular prefix of length N, not the best prefix of length 2.41·N. Then it gets O(1) extra.
- **A ghost is a single string, and a single string costs one bit per digit. Freedom costs only log₂(4/3) = 0.415 bits per digit.**

That's the 3/2 twin of 300's 2^(3m+2) − 9 against 319's aperiodic records, just as you guessed.

---

## E2. The cross-system ghost atlas (`raw/E2.txt`)

### E2.1 Periodic points inside each target

| target | ring | primitive words checked | range of x(W) | positive | integers |
|---|---|---|---|---|---|
| half tube Z̄ (L ≤ 14) | 3/2 ceiling | 69 | least rotations [−4/19, 0]; all rotations in [−1/2, 0], because δ = −x ≤ 1/2 | 0 | 0 only |
| relay C_{8/9} (L ≤ 10) | 9/8 relay | 226 | **[−9, −5]** | 0 | −9, −5 |
| relay C_{4/5} (L ≤ 14) | 5/4 | 2,538 | **[−3, −1]** | 0 | −3, −1 |
| pure cone (L ≤ 18) | 3x+1 | 4,253 | [−3767/139, −1] | 0 | −17, −5, −1 |
| pure cone (L ≤ 18) | 5x+1 | 22,636 | [−77357/12589, −1/3] | 0 | −1 |

**Why the cones give only negative points.** The cone isn't shift-invariant, so which periodic words belong to it? A word belongs if *some rotation* stays in the cone. Every net-expanding word (3^U > 2^L) has such a rotation: start just after the lowest point of the walk U·log 3 − t·log 2. The code found that rotation explicitly for every one of them. Net-expanding means 2^K − P < 0, so the sign law makes x(W) < 0.

**So no periodic point of any target here is positive (PROVED), in any of the five rings.** The 5x+1 positive cycles 13 and 17 are net-contracting (2⁷ > 5³), so they leave the cone at step 7 (348, 329).

### E2.2 Cycle census of the full maps (every primitive necklace with K ≤ 18 bits)

| map | net-contracting words | positive integer cycles | 2^K − P | negative integer cycles |
|---|---|---|---|---|
| 3x+1 | 26,789 of 31,042 | {1, 2} | 1 | {−1}, {−5, −7, −10}, the 11-cycle through −17 |
| 5x+1 | 8,406 of 31,042 | {1, 2, 3, 4, 8}; {13, 26, 33, 52, 83, 104, 208}; {17, 27, 34, 43, 54, 68, 108} | 7; 3; 3 | {−1, −2} |
| **full B₃,₂** | 30,963 of 31,042 | **{1}** (word S); **{7, 9}** (word SL′) | 1; 5 | {−5} (L), {−9} (L′) |
| **full B₅** | 28,763 of 31,042 | {1, 2}; **{31, 39, 49, 62}**; **{37, 47, 59, 74}**; **{61, 77, 97, 122}** | 3; 3; 3; 3 | {−1} (A), {−3} (B) |
| 3/2 ceiling ring | 0 | none | — | {−1} (and 0) |
| 9/8 relay ring | 0 | none | — | −2, −3, −4, −5, −6, −7, −9 (and 0) |
| 5/4 ring | 0 | none | — | −1, −2, −3 (and 0) |

**Every positive cycle in every map is net-contracting, and every relay-only cycle is negative.** This is exactly the brief's picture.
- The full B₃,₂ map gets its positive cycles {1} and {7, 9} from the S letter (slope 3/4). The pure relay letters L and L′ (slope 9/8) can only make −5, −9 and the rationals between them.
- B₅'s three 4-cycles are each three 5/4-steps and one halving, with 2⁷ − 5³ = 3, the same tiny denominator as 5x+1's 13 and 17.

---

## Controls (`raw/CTRL.txt`)

| control | what it must show | result |
|---|---|---|
| **C1** base-4 control x ↦ 2x | without a one-to-one chart, "periodic ⟹ rational" breaks | every x has string b₀ 0 0 0 …, eventually periodic. That includes irrational 2-adic integers like Σ 2^(n²). Theorem 1 needs the bijection |
| **C2** critical 3/2 odd relay, fixed points ±1 | sign law holds, yet positive survivors abound | u = +1 (w = 0, string 0^∞) and u = −1 (w = −1, string 1^∞) are the fixed points. **All 9,999 odd u in [3, 20000] are still relaying after 60 steps**, each with an aperiodic string. Periodic classification can't empty a target |
| **B₅ 4-cycles** (295) | positive, net-contracting | run from 31, 37 and 61 the words are AABH, BAAH and BBBH, all with 2⁷ − 125 = 3 and x(W) = the start, exact |
| **5x+1** 13, 17 | positive, net-contracting | UUUDDDD and UUDDUDD, 2⁷ − 125 = 3, N = 39 and 51 |
| full B₃,₂ {1}, {7, 9} | positive, net-contracting | S: 2² − 3 = 1; L′S: 2⁵ − 27 = 5; x(W) = 1 and 7 exactly |
| rational ghosts 76/5, 251/13, 19/5 | positive rationals from net-contracting words | DDUUU, UUUDUUDD, UUUDD; denominators 5, 13, 5; x(W) equals the start in every case |
| `blindspot_harness.py --selftest` | pass | **SELFTEST PASSED** |

**C2 is the lethal row.** The sign law and the periodic-survivor theorem hold word for word in the critical 3/2 odd relay, which is the 3/2 ceiling ring itself, as 347 showed. Yet every odd integer is an eternal survivor there. So "no periodic survivor is positive" can never be the reason a target is empty. The reason has to be slivering, 2 kept out of 8, which C2 doesn't have.

## Audit 269 table (Build 349)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | periodic ⟹ rational in every prefix ring; corrected converse (rational ∧ bounded orbit); sign law sign x(W) = sign(2^K − P); hulls [−e_max/(p − q), 0]; x(W) + δ(W) = 0; at most one eternal point per cell with explicit δ\*; positive integers never have eventually periodic strings in growing rings (all PROVED) |
| **B** (heights and size) | the only positive cycles anywhere have tiny 2^K − P (1, 3, 5, 7); nothing new proved about how small 2^K − 3^U can be |
| **C** (statistics) | half-tube entropy log₂(3/2) from periodic counts (0.5855 at L = 16); ghost shadows 1.1–1.7 steps per bit vs records 2.41 = log 2/log(4/3) (COMPUTER-ASSISTED + HEURISTIC) |
| **D** (finite window) | catalog of half-tube periodic words to L = 16; cycle census of seven maps to 18 bits; 321's nine records re-derived from the prefix rule; rational η with B ≤ 40 die within 15 steps (COMPUTER-ASSISTED) |
| **Closure axis** | every periodic point in every target is ≤ 0: relay [−9, −5], [−3, −1], cones negative, half tube [−1/2, 0]; C1 and C2 controls |
| **Empty cell** | **Still empty.** Periodic survivors are all non-positive, but positive survivors would be aperiodic, and C2 shows aperiodic positive survivors exist when there's no slivering. The half-tube question is now exactly: does some k₀ ≥ 1 keep every tail of its own string below 3/2? |

## Standing benchmarks after 349

| Benchmark | Before | Now |
|---|---|---|
| Periodic points ↔ rationals in skew rings | assumed equivalent | **periodic ⟹ rational (PROVED); converse needs a bounded orbit (PROVED)** |
| Sign of ghosts | [−9, −5] for relays (305, 310) | **one sign law for every prefix ring; all targets' periodic points ≤ 0** |
| Half-tube eternal candidates | an interval per cell (321) | **one explicit candidate η\*(k₀) per cell; records sit elsewhere (prefix rule, 9 of 9 exact)** |
| Half-tube entropy | (3/4)ᵗ survival (321), 3/2 prefix growth (347) | **log₂(3/2) from periodic points** |
| Ghost shadow price | — | **≈ 1 step per bit vs 2.41 for free records** |
| Wall break | No | **No** |

## What I'd weld next

- **The η\* question as its own object.** The eternal candidate η\*(k₀) dies at its own first heavy tail. The record of η\* death steps over k₀ ≤ X is a different ladder from 321's cell depths, and it's the one that would have to go to infinity. Run it to 10⁹ and compare the two growth rates. If η\*'s ladder grows at 2.41 steps per bit like the cells, that's one law. If it grows slower, the gap is a new statistic.
- **Rational η.** Small rationals die within 15 steps. A proof that no rational is eternal would remove one more class. A rational η's offsets have bounded denominators along the orbit, which looks like the same finiteness lever as Theorem 2.
- **Ghost stitching.** Records spend bits better than ghosts do. Do the best records look like *pieces* of ghosts glued at handoffs, the way 310's relays alternate between −5 and −9? Decompose the 321 record words into runs of admissible periodic words and count the handoffs.
