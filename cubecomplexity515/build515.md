# Build 515: Lock 5a. The three-place product is exactly 1, and your compression lemma is a theorem, but only past a wall at δ* = 1 − log 8 / log 9 ≈ 0.0536. Your entropy-gate count is right on the nose: a start below 2^(cM) has about (2 − c)M bits of gate it can't pay for, the exact counts track 2^((c−2)M) from c = 1.8 to 2.2, and every gate really does cost 2 bits until the supply runs out. Structured words (balanced, substitution, folding, pair-parity) are no harder to start than coin flips; their least corners sit right on the order-statistic forecast

Folder: `cubecomplexity515/` (`scripts/`, `raw/`, this file). P0 and the word sweep were first drafted under the old queue's number 513 and moved here unchanged when the queue was renumbered. Nothing was written into `hullseries511/`, `occupancylock512/` or `key61arena513/`.

The relay is B₃,₂ in the y-chart: letter L, y ≡ 3 mod 8 ↦ (9y + 5)/8; letter L′, y ≡ 7 mod 8 ↦ (9y + 9)/8; a step is free when y ≡ 3 mod 4. The switch letter ε_t is 1 on an L′ step. The lethal control is B32P, (+5, −7), with its positive ghost 7.

**Read-only deps used:** `cubemitm508/` (record ladder K = 20..60), `hullseries511/` (records K = 61, 62, and the series chart N = 9(y₀ + 5)/4), `hypercarry510/` and `key61arena513/` (context), `reposync411/` (name scan), `harness294/` (selftest). Nothing outside `cubecomplexity515/` was written. Python ran as `python3 -I -B`.

| file | what it does |
|---|---|
| `scripts/compress515.py` | P0 three-place table and least-denominator windows; E1 entropy-gate counts and gate pass rates; E1b block-repeat census; E2 family sweep (`raw/P0.txt`, `raw/E1.txt`, `raw/E1b_blocks.txt`, `raw/E2.txt`, `raw/all.json`). About 4 minutes. |
| `scripts/verify515.py` | `raw/verify.txt`, with fresh replays, a brute-force recount of one E1 cell, and a brute-force check of the window rule. |

---

## The short version

### 1. P0: the three-place balance (PROVED, and it's exactly 1, not 9)

Take the prefix sum φ_M = Σ_(t<M) ε_t (8/9)^t. As a fraction it's A_M / 9^(M−1), with A_M = Σ ε_t 8^t 9^(M−1−t), an integer. Measure it three ways:

- **Real size of the tail you cut off:** at most Σ_(t≥M) (8/9)^t = 9·(8/9)^M.
- **2-adic size of φ_M + N:** a start that free-runs F steps has A_M + N·9^(M−1) ≡ 0 mod 8^M for every M ≤ F − 1. That makes the 2-adic size at most 8^(−M).
- **3-adic size of φ_M:** the denominator is 9^(M−1), so at most 9^(M−1).

Multiply: 9·(8/9)^M · 8^(−M) · 9^(M−1) = **1 exactly.** Your version had 9 because it used 9^K for the denominator, but the last term only needs 9^(M−1). Here's the mechanical reason it balances. Each step, the real place shrinks by 8/9, the 2-adic place shrinks by 1/8, and the 3-adic place grows by 9. That's (8/9)·(1/8)·9 = 1 per step, so the product never moves.

**On all 43 records K = 20..62 (COMPUTER-ASSISTED):** log₂(product) ≤ 0 every time. It's exactly 0 when the 2-adic agreement is exactly 3M bits and A_M has no factor of 3. It goes negative (−1, −3.17, −4.17) when a record happens to overshoot the 2-adic agreement by a bit or two or when A_M picks up a 3. Nothing is ever above 1. The balance is tight, and it's a theorem, not a measurement.

### 2. P0: the denominator-compression lemma (PROVED for δ > δ*, and δ* is a real wall)

Here's the statement made mechanical. Suppose an infinite word ε has an eternal start with series value −N (N ≥ 18 on B₃,₂), and suppose at depth M you have a fraction P/Q (Q odd) that:

1. agrees with −N 2-adically to 8^M, so P + NQ ≡ 0 mod 8^M; and
2. sits within 9·(8/9)^M of the real series, which lives in [0, 9].

**Proof.** Two cases.

- If P + NQ = 0, then P/Q = −N ≤ −18. But condition 2 puts P/Q within 9·(8/9)^M of something in [0, 9]. Once 9·(8/9)^M < 18, which is every M ≥ 1, that's impossible.
- If P + NQ ≠ 0, it's a nonzero multiple of 8^M, so |P + NQ| ≥ 8^M. Condition 2 also gives |P| ≤ Q·(9 + 9·(8/9)^M) ≤ 18Q. So 8^M ≤ |P + NQ| ≤ Q·(N + 18), which means **Q ≥ 8^M / (N + 18).**

Now say Q ≤ 9^((1−δ)M). Then 9^((1−δ)M) ≥ 8^M / (N + 18). Take logs: (1 − δ)·log 9 ≥ log 8 − log(N + 18)/M. With N fixed and M → ∞, this needs **δ ≤ 1 − log 8 / log 9 = 0.053605.** So:

> **For any δ > δ* = 1 − log 8 / log 9, a word whose prefixes keep admitting odd denominators Q ≤ 9^((1−δ)M) with both agreements cannot be an eternal positive run.** (PROVED)

**Where it breaks.** For δ ≤ δ*, the argument gives nothing, and that's a real wall, not lost slack. The plain prefix sums have Q = 9^(M−1), so δ is essentially 0 for every word. An eternal word is allowed anything between 9^((1−δ*)M) and 9^M. The lemma only says it can't compress denominators by more than 5.36% in the exponent. That's the same budget as the product formula: 8 against 9 per step.

**What the records actually do (COMPUTER-ASSISTED, exact).** For each record m_K, I took the deepest M it supports (M = F − 1) and found the fraction P/Q with the **least possible denominator** satisfying both conditions. Writing P = −NQ + j·8^M, the two conditions together say j/Q has to land in a tiny window around x = (N + φ_M)/8^M of half-width 9(8/9)^M / 8^M. The least denominator in a window is found by the continued-fraction descent (`simplest()` in the script). The verifier checks it against brute force on 200 small free words (M = 3..7).

| K | 20 | 22 | 30 | 40 | 50 | 60 | 62 |
|---|---|---|---|---|---|---|---|
| least Q | 2^28.6 | 2^24.0 | 2^45.9 | 2^60.0 | 2^74.5 | 2^91.3 | 2^94.8 |
| log₉ Q / M | 0.476 | **0.345** | 0.499 | 0.485 | 0.480 | 0.488 | 0.491 |

So the records' best denominators really **are** compressed, to about 9^(M/2), which means δ ≈ 0.5. That's ten times past δ*. They get away with it because they aren't eternal. N isn't fixed: a record has N ≈ 4^K, and the floor Q ≥ 8^M/(N + 18) drops to about 2^M. The least Q lands at 9^(M/2) ≈ 3^M, which is exactly where a two-sided window of that width first catches a fraction. It's the generic answer for any number, and the records are generic.

- The odd one out is **K = 22** (also the record for K = 23). Its least denominator is just 2^24.0, δ = 0.66, and Q·N/8^M = 9 on the nose. That's the record whose word opens with a 6-letter block repeated three times (Build 511's tightest periodic shadow). A periodic block is a geometric series, and a geometric series has a short denominator. **The compression lemma and the anti-periodic-shadow theorem are looking at the same thing**: periodic structure is denominator compression.
- 32 of the 43 least denominators are odd. The even ones would need the next fraction in the window, but the size picture doesn't change.

**Lethal control (B32P).** In the B32P series chart, the ghost 7 has N = −9, so −N = 9 sits exactly at the real end of the all-L′ series. P/Q = 9/1 agrees 2-adically **perfectly** and lands within 9(8/9)^M of the real prefix at every M = 1..60. That's Q = 1, so δ = 1, the most compressed possible, and the lemma says nothing. The first case of the proof (P + NQ = 0 means P/Q = −N is negative) is exactly the step that dies, because −N is positive. **Same single fuel as Builds 511 and 512: the sign of N.**

### 3. E1: the entropy-gate count (PROVED skeleton, COMPUTER-ASSISTED counts)

Here's your deficit argument with the pieces separated into what's a theorem and what's a count.

**The pinning (PROVED).** The starts that free-run m steps form exactly 2^(m−1) residue classes mod 2^(3m−1), one per switch word of length m − 1. Each class has exactly 2 representatives in [0, 8^m), because 8^m = 2·2^(3m−1), and none of them is 0. So **exactly 2^m integers below 8^m free-run m steps.** That is Build 510's zero-tail count, met with equality. (The verifier checks the count for m = 8..14 on both machines.) Below 8^m, a start is one specific integer, not a class. Whatever it does after step m is fully determined.

**The gates (COUNTED).** Each further free step is a 2-bit condition: the image has to be 3 mod 4. If those conditions behave like fair coins on the 2^m pinned integers, the number that survive j more steps is about 2^m·4^(−j). That hits 1 at j ≈ m/2. So the deepest pinned start gets about 1.5m free steps from about 3m bits: **2 bits per free step.** For a start below 2^(cM) to free-run M steps, its pinned prefix has about cM/3 letters of entropy, and the remaining (1 − c/3)M gates cost 2(1 − c/3)M bits. The deficit is (2 − c)M bits, positive exactly when c < 2. That's the slope 2.000.

**Does the gate pass rate really equal 4^(−j)?** Here's 4^j·G(m, j), where G is the surviving fraction after j more gates (`raw/E1.txt`):

| 4^j·G(m, j) | j = 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| B₃,₂, m = 12 | 1.01 | 1.00 | 1.12 | 1.56 | 2.25 | 3.00 | 4.00 | **0** |
| B₃,₂, m = 14 | 1.00 | 1.00 | 0.98 | 0.97 | 1.12 | 1.25 | 2.00 | **0** |
| **B32P, m = 14** | 1.00 | 1.01 | 1.00 | 1.02 | 1.06 | 2.00 | 3.00 | **4.00, then 16, 64, …** |

- **On B₃,₂ every gate costs exactly 2 bits** (ratio 1.00 ± 0.03) while there are still hundreds of survivors. Near the end it's small-number noise, and then the supply runs out. **No start below 8^m ever gets past 1.5m + 2 free steps** (verifier, m = 8..14).
- **On B32P the gates stop working.** The ghost 7 is below every 8^m and passes every gate forever, so G(m, j) bottoms out at 1/2^m and 4^j·G grows like 4^j. That's the lethal control failing for the right reason.

**The exact counts (COMPUTER-ASSISTED).** N(M, c) = #{y < 2^(cM) : y free-runs ≥ M}, computed exactly by lifting letter by letter until the residue modulus passes 2^(cM) and then running each candidate integer out:

| M | c = 1.5 | 1.8 | 1.9 | **2.0** | 2.1 | 2.2 |
|---|---|---|---|---|---|---|
| forecast 2^((c−2)M) at M = 20 | 0.001 | 0.06 | 0.25 | **1** | 4 | 16 |
| M = 14 | 0 | 2 | 2 | **2** | 3 | 8 |
| M = 18 | 0 | 2 | 3 | **3** | 3 | 14 |
| M = 20 | 0 | 0 | 0 | **1** | 5 | 17 |
| M = 22 | 0 | 0 | 0 | **1** | 4 | 17 |
| M = 24 | 0 | 0 | 0 | **1** | 3 | 21 |
| M = 26 | 0 | 0 | 0 | **0** | 5 | 30 |

- **Below c = 1.5, nothing, ever** (M = 12..26). At c = 1.8 and 1.9 there are a couple of early survivors and then none from M = 20 on.
- **At c = 2.0 the count sits at 0 to 3 at every M.** That's the knife edge: the forecast is exactly 1.
- **At c = 2.2 the count tracks 2^(0.2M) within a factor of 2.1** (8 vs 8, 17 vs 16, 21 vs 32, 30 vs 32).

> **Status of the entropy-gate deficit theorem.** The pinning (exactly 2^m candidates below 8^m) is PROVED. "Each gate costs 2 bits" is MEASURED (ratio 1.00 ± 0.03 while survivors are plentiful), and the counts are COMPUTER-ASSISTED. The step that would make it a theorem is a *proof* that the gates don't conspire on the pinned integers. That's Lock 5a's open sentence, now in its most concrete form: **2^m explicit integers, and the claim that at most about 2^m·4^(−j) of them pass j more 2-bit gates.**

### 4. E1b: block repeats in the records (MEASURED)

Build 511 already measured the records' subword complexity p(L) for L = 1..8 (coin-like up to L = 4, slightly low after). This adds the two block-repeat measures. Max power is the longest factor of the form u^k with fractional k, scored as length/period. Phrase count is the number of new phrases when you cut the word greedily into never-seen-before pieces (fewer means more compressible).

- **Phrase count:** records minus coins = **+0.09 phrases** on average across K = 20..62. No compressibility at all.
- **Max power:** records minus coins = **+0.52**. Every record contains at least a cube, but so does nearly every fair-coin word of that length. The usual maximum is a single-letter run of 4 to 6. The one real outlier is again K = 22/23, with period 6 repeated to length 20 (power 3.33).

So the block-repeat picture matches Build 511's subword counts. The records are coin flips with a mild taste for long runs, and nothing else.

### 5. E2: do low-complexity words make small corners? (MEASURED; the answer is a clean "no difference")

For each word ε of length K − 1 there's exactly one corner r(ε): the least y₀ whose first K − 1 letters are ε and whose K-th step is free. It's a residue mod 2^(3K−1). I built two structured families and a control:

- **balanced words** ε_t = ⌊(t+1)θ + ρ⌋ − ⌊tθ + ρ⌋ with random slope θ and offset ρ (5,000 draws, 3,963 distinct);
- **substitution, folding and pair-parity words**: windows of the fixed points of 0→01, 1→10; 0→01, 1→00; 0→01, 1→0; 0→001, 1→10, plus the paper-folding word (letter t is 1 when the odd part of t + 1 is 3 mod 4) and the pair-parity word (letter t is the parity of the number of 11-blocks in t's binary digits), at random offsets, half of them letter-flipped (5,000 draws, 1,520 distinct);
- **control**: 10,000 fair-coin words.

| family | K = 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|
| balanced (3,963), min log₂ r / K | 2.262 | 2.527 | 2.706 | 2.769 | 2.793 |
| substitution / folding / pair-parity (1,520) | 2.455 | 2.679 | 2.725 | 2.773 | 2.780 |
| all structured (5,462) | 2.262 | 2.527 | 2.706 | 2.769 | 2.780 |
| forecast for 5,462 random corners | 2.329 | 2.553 | 2.665 | 2.732 | 2.776 |
| fair coins (10,000) | 2.262 | 2.533 | 2.652 | 2.720 | 2.745 |
| forecast for 10,000 random corners | 2.286 | 2.524 | 2.643 | 2.714 | 2.762 |
| the true records m_K | 1.980 | 1.997 | 2.025 | 1.990 | 1.955 |

The forecast is plain counting: n corners spread uniformly in [0, 2^(3K−1)) put the least one near 2^(3K−1−log₂ n). **Both structured families sit on their forecast to within 0.12 bits per step, and so does the coin control.** So yes, structured words pay about 2.8 bits per step at K = 60, as your hunch said, but only because there are just a few thousand of them. A low-complexity family has about K² members instead of 2^K, so the order statistic can't reach down to 2.0. **Structure neither helps nor hurts the corner, per word.** The 2.0 slope of the true records is pure counting over all 2^(K−1) words.

The honest reading for the hull lemma: low complexity doesn't make a word expensive. It just makes it rare. Any proof that says "every infinite word is expensive" has to work word by word, and on a per-word basis structured and random words look identical.

---

## Status ledger

| claim | tag |
|---|---|
| Three-place product 9(8/9)^M · 8^(−M) · 9^(M−1) = 1; actual product ≤ 1 on all 43 records | PROVED; COMPUTER-ASSISTED check |
| Compression lemma: δ > δ* = 1 − log 8/log 9 rules out an eternal positive run | PROVED |
| Lemma gives nothing for δ ≤ δ* (plain prefix sums already sit at δ ≈ 0) | PROVED (it's the exact threshold of the argument) |
| Records' least denominators ≈ 9^(0.49 M) (δ ≈ 0.5), paid for by N ≈ 4^K | COMPUTER-ASSISTED, exact |
| K = 22 record: least Q = 2^24, Q·N/8^M = 9, from its repeated 6-block | COMPUTER-ASSISTED |
| B32P: N = −9, Q = 1 works at every depth, lemma dies at the sign of N | PROVED + checked |
| Exactly 2^m starts below 8^m free-run m steps (2 per corner class) | PROVED + checked m = 8..14 |
| Gate pass rate 4^(−j) per extra free step on the pinned starts (ratio 1.00 ± 0.03 while survivors are plentiful); B32P's ghost breaks it | MEASURED |
| N(M, c) = 0 for c ≤ 1.5, M = 12..26; c = 2.0 holds 0–3; c = 2.2 tracks 2^(0.2M) within 2.1× | COMPUTER-ASSISTED, exact |
| Entropy-gate deficit theorem (no conspiracy among the gates) | OPEN: the pinning is proved, the gate independence is not |
| Record phrase counts and max powers match fair coins (+0.09, +0.52) | MEASURED |
| Balanced, substitution, folding and pair-parity words' least corners match the order-statistic forecast within 0.12 bits/step | MEASURED |
| "Low-complexity aperiodic words never make small corners" as a per-word theorem | OPEN, and E2 says it's false in spirit: they're per-word identical to coins |

---

## Where it breaks, and the next welds

- **The lemma's wall is the 8-vs-9 gap, again.** δ* = 1 − log_9 8 is the same 5.4% that shows up as the 0.0566 in Build 511's shadow length bound (0.0566 = log₈ 9 − 1, the same gap read from the other side). Every one of these arguments gets exactly one budget: 9 against 8 per step. It isn't a coincidence. It's the product formula.
- **Weld for next time: use the lemma backwards as an N-meter.** For a word of depth M, the least admissible denominator Q_min(M) gives N ≥ 8^M/Q_min − 18. On the records, Q_min ≈ 9^(M/2) gives N ≳ 2^(1.42 M), weaker than the true 2^(2M). If a structural bound on Q_min for *every* word of a given depth could be proved, the lemma would become a floor on m_K. Right now the generic window answer is 9^(M/2), and that's the number to beat.
- **E2 closes a door honestly.** Chasing special word families won't find the hull lemma, because the corner of a word doesn't care about its complexity. The next attack has to be a per-word argument that treats ε as arbitrary, which is what Builds 511/512 are already doing, and E1 says exactly what that per-word argument has to show: that the 2-bit gates don't conspire on the 2^m pinned integers.
