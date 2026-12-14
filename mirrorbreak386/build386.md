# Build 386: breaking the mirror, and the upper half tube to 10¹⁷

Folder: `mirrorbreak386/` (`scripts/`, `raw/`, this file). Synced from `skewgalois354/`, `threeswitch335/`, `halftube334/` (engine and champions), `coinmix343/`, `pingpongtree319/` (the K = 44..48 seeds) and `harness294/`. Everything is exact. The sieve is u128 C with a big-integer fallback for every flagged cell.

---

## The short version

1. **The upper tube is the lower tube's exact twin, and now we have its full ladder to 10¹⁷.** The flip δ ↦ 1 − δ, ε ↦ 1 − ε carries the step δ′ = (3/2)δ − ε/2 to itself. So it matches every word of the lower tube with a word of the upper tube, for all four endpoint conventions (PROVED). The word counts agree for r = 0..24 with 0 mismatches, ending at 26,111 at r = 24, which is 334's number.
   - I added a mirror switch to 334's engine (`upperz386.c`). It walks positive m but scores the negative cell k₀ = −1 − m. Decades 1–15 took **40 seconds** in total; decade 16 took 115 s and decade 17 took 474 s.
   - −2,747,123 checks out at cell depth 62, which is 354's 61 legal digits.

2. **Both signs top out at exactly 137 below 10¹⁷.** The lower tube's 137 is at 9,850,069,454,682,037. The upper tube's is at **m = 79,699,774,322,057,803 (k₀ = −79,699,774,322,057,804)**. It is a lone straggler: it came out of the 83 overflow cells of decade 17 and sits 4 above the next-best cell, at 133.
   - Decade by decade, the upper side wins 7, the lower side wins 9, and one is tied.
   - Least-squares slopes over d = 5..17 are 7.57 (upper) and 8.34 (lower) steps per decade. Their average, 7.95, sits right on the 8.00 that a (3/4)ᵗ survival law predicts.
   - No sign is better at this game.

3. **The mirror anatomy is exact.** Upper champions' words are 1-heavy (density 0.80 on average from decade 6 on, range 0.68–0.82). They contain **no "00" anywhere**, and they die on 0-bursts (…00, …0110, …1010), which are the bit-complements of the lower tube's fatal tails.

4. **Ξ is mirror-odd (PROVED), and something sharper falls out: Ξ = 0 on every periodic point.** All 8,190 relay periodic points, all 8,190 B₅ ones and all 8,190 odd-relay ones have shadow exactly 0. The reason is (9/8)ᴸ Ξ = Ξ. So **any eternal relay with Ξ ≠ 0 must run off to infinity**, and every integer y ≥ 0 has Ξ > 0. On integers, Ξ reads the sign at step 0 with zero errors: 50,000 of 50,000 positive relays have Ξ > 0, and 49,996 of 49,996 below −14 have Ξ < 0.

5. **The weight surprise is real, but it isn't about sign. It's about the residue class.**
   - The K = 48 champion X outweighs its mirror −14 − X by 2¹³⁷ at the seam (m* = 76), and μ_odd(X, m) > 1/3 from m = 24 on, about a third of the way to the seam. YES.
   - ACTUALLY: the **negative** twin X − 8⁷⁹ has the same residue mod 8⁷⁹. So it relays exactly the same 78 steps and has the *same* μ_odd and the same 2¹³⁷ tilt at every m ≤ 79.
   - The tilt sees "light residue", and light residues come in both signs. The sign only enters at the seam. In the |y| < 2³⁰ census, the mean μ_odd at the relay depth is identical for the two signs (−0.2708 vs −0.2708 at m = 6). Only after the seam does it split, to +0.03 vs −0.30.
   - So Ξ reads sign and no word, while the weight reads the word and no sign. That's the coupling, stated exactly.

**Premise fixes.**
- 354's "388 four-step relays" counts relays of **at least** 4 steps. 291 relay exactly 4.
- The K = 48 champion's relay (78 steps) outlasts its seam (76) by two steps. K = 46 outlasts its seam by six.
- The brief's 2¹³¹ is 2¹³⁷ at the seam and 2¹⁴³ at the end of the relay.

---

## P0. Mirror proofs (`raw/P0.txt`, `scripts/p0_386.py`)

### P0.1a The shadow is mirror-odd, and zero on every cycle (PROVED)

Shift to the ghost midpoint, z = y + 7. The relay becomes z′ = (9z + 2σ)/8, with σ = −1 for e = 5 and +1 for e = 9. The shadow is Ξ = z₀ + τ₀ with τ₀ = Σ (8/9)^(s+1) σ_s/4, and it obeys (9/8)ᵗ Ξ = z_t + τ_t (335).

- **Odd.** M(y) = −14 − y sends z ↦ −z, and it swaps the residue classes z ≡ 2 and z ≡ 6 mod 8, so σ ↦ −σ at every step. Then τ₀ ↦ −τ₀, and so Ξ ↦ −Ξ. ∎ The same argument works on B₅ (z = y + 2, mirror −4 − y) and on the odd relay (z = u, mirror −u).
- **Zero on cycles.** On a period-L point, z_L + τ_L = z₀ + τ₀ (same point, same future word). So (9/8)ᴸ Ξ = Ξ, which forces Ξ = 0. ∎ An eventually periodic point picks up a factor (8/9)ᵗ and is also 0.
- **Consequence.** If an eternal relay has Ξ ≠ 0, then z_t = (9/8)ᵗ Ξ − τ_t with |τ_t| ≤ 2, so |z_t| → ∞, and it can't cycle. A positive integer y has Ξ ≥ y + 7 − 2 > 0, so **any eternal positive relay would be divergent, never periodic**. The shadow proves that in one line.

**Checks.**
- 8,190 periodic points per ring (L ≤ 12), exact rationals: the mirror maps r_W ↦ r_flip(W) and Ξ ↦ −Ξ with 0 failures, and Ξ = 0 on 8,190 of 8,190 (B₃,₂, B₅ and the odd relay).
- Every integer in [−200000, 200000] with a nonempty relay: the finite-depth shadow along its whole relay is exactly odd under the mirror, with 0 failures (B₃,₂ 100,000 integers, B₅ 200,000). Signs: **all 50,000 positive relays have Ξ_m > 0, and all 49,996 relays below −14 have Ξ_m < 0.**

### P0.1b S_upper(r) = S_lower(r), every endpoint convention (PROVED + exact counts)

Under δ ↦ 1 − δ and ε ↦ 1 − ε:

  1 − δ′ = 1 − (3/2)δ + ε/2 = (3/2)(1 − δ) − (1 − ε)/2,

using 1 − 3/2 + 1/2 = 0. So the step is carried to itself, and the tubes pair up as [0, 1/2) ↔ (1/2, 1], (0, 1/2) ↔ (1/2, 1), [0, 1/2] ↔ [1/2, 1] and (0, 1/2] ↔ [1/2, 1). The residue-to-word map is a bijection (334's lemma). So the number of classes mod 2ʳ alive after r steps is the same on both sides, word for word. ∎

Exact Fraction count over all words, all 8 tubes, r = 0..24: identical columns 1, 2, 3, 5, 8, 12, 18, 27, 40, 60, …, 17408, **26111**. That matches 334's S_open(24) = 26,111 and gives c_upper = c_open = 1.5510451884… Open, half-open and closed agree at the word level too.

One footnote: 334's *engine* closed count (4, 7, 12 at r = 2, 3, 4) is larger, because it also counts point branches. Those are points that hop to the neighbouring cell at δ = 1/2. That count mirrors as well: its births sit at δ = 0 on one side and δ = 1 on the other. But the word-track count is the one the flip proves.

---

## E1. The upper tube to 10¹⁷ (`raw/E1_upper_d*.txt`, `raw/E1_anatomy.txt`, `raw/E1_d17_ovf_fallback.txt`)

**Engine (`scripts/upperz386.c`).** It is 334's residue-tree sieve with one switch. Since ⌈3k/2⌉ commutes with k ↦ −1 − k, the negative orbit is k_t = −1 − m_t. So the engine steps m normally but feeds the interval the flipped parity 1 − (m_t mod 2). The template lemma (children differ by 3ᵗ, so their parities are opposite) applies to m unchanged.

**Validation.**
- m ∈ [1, 99999]: the full histogram matches a plain big-int run on the negative integers directly, bin for bin, and the champion 40081 matches.
- With the switch off, the same binary reproduces the 321/334 lower ladder in all 15 decades: 15 of 15 Tmax and champions match (`raw/E1_lower_d*.txt`).
- Decade 17 flagged 83 cells as u128 overflows. Every one was stepped with exact big ints: T from 121 to 137, and exactly one cell at 137.

| d (m ∈ [10^(d−1), 10^d)) | upper Tmax | least champion m (k₀ = −1 − m) | 1-density of m's word | lower Tmax | winner |
|---|---|---|---|---|---|
| 1 | 12 | 7 | 0.727 | 12 | tie |
| 2 | 26 | 31 | 0.720 | 25 | upper |
| 3 | 23 | 107 | 0.682 | 29 | lower |
| 4 | 31 | 3,250 | 0.733 | 39 | lower |
| 5 | 40 | 40,081 | 0.744 | 38 | upper |
| 6 | 52 | 796,747 | 0.804 | 47 | upper |
| 7 | **62** | **2,747,122** (k₀ = −2,747,123) | 0.787 | 58 | upper |
| 8 | 59 | 22,108,321 | 0.776 | 60 | lower |
| 9 | 70 | 938,821,009 | 0.797 | 75 | lower |
| 10 | 78 | 1,444,101,738 | 0.818 | 77 | upper |
| 11 | 90 | 11,594,441,674 | 0.809 | 93 | lower |
| 12 | 94 | 521,039,458,986 | 0.817 | 99 | lower |
| 13 | 97 | 6,634,524,549,298 | 0.813 | 106 | lower |
| 14 | 110 | 71,509,897,448,950 | 0.762 | 109 | upper |
| 15 | 115 | 439,517,084,040,081 | 0.798 | 120 | lower |
| 16 | 124 | 6,190,973,126,888,191 | 0.805 | **137** | lower |
| 17 | **137** | **79,699,774,322,057,803** | 0.802 | 136 | upper |

Wall times: decades 1–15 in 40 s, decade 16 in 115 s, decade 17 in 474 s (4 cores).

**Tally.** The upper side wins 7, the lower side wins 9, and 1 is a tie. Both maxima below 10¹⁷ are 137. Slopes over d = 5..17: 7.566 (upper) and 8.335 (lower) steps per decade. Neither side is systematically ahead. The lower side's slope is inflated by its early 137 straggler, and the upper side has its own 137 straggler one decade later. Both are what a geometric tail with a handful of members does (334's histogram argument works on both sides).

**Anatomy (MEASURED, PROVED where stated).**
- **No "00" in any upper champion word, in any decade** (PROVED necessary). Two 0s in a row put the tail sum at 0 + (2/3)·0 + … ≤ (4/9)·3 = 4/3 < 3/2, which is the complement of the lower tube's "11 forbidden" (1 + 2/3 = 5/3 > 3/2).
- The 1-density is 0.80 on average for d ≥ 6, the exact complement of the lower champions' 0.21–0.24.
- **Fatal tails, including the killing step:** …1010, …0100, …1100, …0110. Complemented, these are …0101, …1011, …0011, …1001, the 1-bursts that kill lower champions (334: …1011, …1001, …0101). **Every upper champion dies on a 0-burst**, most of them on a final "00".
- Surviving offsets of m at the last alive step sit anywhere in (1/2, 1]. The decade-16 champion hugs the top edge (0.9866), and the decade-14 one hugs the bottom (0.5021). These mirror the lower champions' offsets near 0 and near 1/2.

---

## E2. Mirror-odd separation (`raw/E2.txt`, `scripts/e2_386.py`)

### E2.1 The weight identity (PROVED)

(−14 − y) mod 8ᵐ = 8ᵐ − 1 − ((y + 13) mod 8ᵐ). So

  **S₂(My, m) = 3m − S₂(y + 13, m),  ΔS₂ = S₂(y, m) + S₂(y + 13, m) − 3m.**

Checked on 20,000 random (y, m): 0 failures. This is 343's κ formula with κ(y) = 3 + S₂(y) − S₂(y + 13).

- **Pre-seam (8ᵐ ≤ y):** the two weights are two ordinary residues, and ΔS₂ has mean ≈ 0.
- **Post-seam:** S₂(y, m) + S₂(y + 13, m) freezes and ΔS₂ falls by 3 per octal digit forever.
- **μ_odd(y, m) → +1 for y ≥ 0 and −1 for y ≤ −1** (PROVED: the positive residue freezes, while the negative one grows by 3 bits per step). The ghosts −5 and −9 go to −1.

μ_odd is only *asymptotically* odd: μ(y) + μ(My) = 2(S₂(y + 13) − S₂(y))/(3m).

### E2.2 The 388 pairs

All 388 positive y ∈ [1, 99986] relaying ≥ 4 steps pair exactly with 388 negative ones.

| | ΔS₂ < 0 (y lighter) | ΔS₂ = 0 | ΔS₂ > 0 | mean μ_odd, y / My |
|---|---|---|---|---|
| m = 4 (372 pairs with y ≥ 8⁴, fully pre-seam) | 25.5% | 49.7% | 24.7% | −0.372 / −0.375 |
| m = m*(y) + 2 (post-seam) | **99.7%** | 0.3% | **0%** | +0.091 / −0.483 |

Pre-seam the distribution is symmetric, {−3: 24, −2: 48, −1: 23, 0: 185, 1: 23, 2: 46, 3: 23}. Two octal digits past the seam, it's one-sided.

### E2.3 Every relay of depth ≥ m with |y| < 2³⁰

| m | integers (+ / below −14) | mean μ_odd at m, + / − | at m = 12 (post-seam), + / − |
|---|---|---|---|
| 6 | 262,144 / 262,142 | −0.2708 / −0.2708 | +0.031 / −0.302 |
| 8 | 16,384 / 16,382 | −0.2070 / −0.2069 | +0.029 / −0.305 |
| 10 | 1,024 / 1,022 | −0.1664 / −0.1649 | +0.028 / −0.304 |
| 11 | 290 / 290 | −0.0635 / −0.2326 | +0.025 / −0.297 |
| 12 | 77 / 77 | +0.0346 / −0.2994 | same |

**Reading.** While 8ᵐ < 2³⁰ the two signs are indistinguishable to four decimals, because the relay classes mod 8ᵐ hold the same number of integers of each sign. At m = 11, 12 the window passes the seam and the split appears. Relay residues are 1-heavy (the class 3 or 7 mod 8 costs 2.5 bits per digit on average), which is why μ_odd is negative pre-seam for both signs.

### E2.4 The champions, their mirrors, and their negative twins

| seed | bits / weight | relay | seam m* | μ_odd > 1/3 from m = (m/m*) | tilt 2^(S₂(MX) − S₂(X)) at m* | at relay end |
|---|---|---|---|---|---|---|
| K = 44 | 208 / 44 | 70 | 70 | 21 (0.30) | 2¹²⁴ | 2¹²⁴ |
| K = 45 | 207 / 45 | 72 | 69 | 21 (0.30) | 2¹¹⁹ | 2¹²⁸ |
| K = 46 | 207 / 46 | 75 | 69 | 24 (0.35) | 2¹²⁰ | 2¹³⁸ |
| K = 48 | 227 / 48 | 78 | 76 | 24 (0.32) | **2¹³⁷** | 2¹⁴³ |

**YES:** record relays break the weight symmetry about a third of the way to the seam, by a factor of 2¹²⁰ to 2¹⁴³. That's the same story as 319's weight bound, where light residues buy long relays.

**ACTUALLY (the lethal twin):** take tw = X − 8^(L+1). It has the same residue mod 8^(L+1), so:
- **it relays exactly L steps too** (78 for K = 48);
- S₂(tw, m) = S₂(X, m) and μ_odd(tw, m) = μ_odd(X, m) for every m ≤ L + 1, so its tilt over the mirror is just as big;
- its weight only jumps once m passes its own seam (12 extra bits at m = 83), and it ends at μ_odd = −0.19 by m = 156.

The shadow, meanwhile, separates the two at once: Ξ_L(X) = +1.11·10⁶⁸, while Ξ_L(tw) = −2.21·10⁷¹ (and Ξ_L(MX) = −1.11·10⁶⁸ exactly).

**So the two mirror-odd quantities split the job between them, and neither does both halves:**

| | sees the sign | sees the 2-adic word |
|---|---|---|
| Ξ (real shadow) | at step 0, exactly | only through τ, which is bounded by ±2 |
| ΔS₂, μ_odd (2-adic weight) | only after the seam | yes, digit by digit |

A positive eternal relay would have to satisfy both at once: Ξ > 0 (so divergent, by P0.1a), and an infinite word whose residues are light enough to keep relaying past the seam forever. The post-seam steps are the only place where the two readers talk. X spends 2 of its 78 steps there, and K = 46 spends 6 of 75.

### E2.5 The 3x+1 / 3x−1 dictionary (PROVED + checked)

T_(3x−1)(x) = −T_(3x+1)(−x) with the shortcut maps (0 failures on [−10⁵, 10⁵]). Cycles found from every start in [−20000, 20000]:

| 3x+1 | 3x−1 (negated) |
|---|---|
| {0} | {0} |
| {1, 2} | {−1, −2} |
| {−1} | **{1}** |
| {−5, −7, −10} | **{5, 7, 10}** |
| {−17, …, −136} (length 11) | **{17, …, 136}** (length 11) |

Negation maps one list onto the other exactly. So any argument that is blind to sign has to work for 3x−1 as well, which means it has to allow the positive cycles {5, 7, 10} and {17, …}. Such an argument dies on 3x−1's positive side before it can say anything about 3x+1's. The same holds for 5x±1 (C4).

---

## Controls (`raw/CTRL.txt`, `scripts/ctrl386.py`)

| Control | Expected | Got |
|---|---|---|
| C1 4/2: ⌈4k/2⌉ = 2k | the flip fails, because 2(−1 − k) = −2 − 2k ≠ −1 − 2k | 0 of 4001 words flip (3/2: 4001 of 4001) |
| C2 odd relay, mirror −u | both signs live forever, and Ξ still reads the sign | 2000/2000 and 2000/2000 live 200 steps; Ξ(1) = 0, Ξ(3) = +3.2445, Ξ(−3) = −3.2445; Ξ odd on all odd \|u\| < 400 |
| C3 ghosts | −5 ↔ −9, 0 ↔ −1, −9/19 ↔ −10/19 | words 5^∞ ↔ 9^∞, 0^∞ ↔ 1^∞, (100)^∞ ↔ (011)^∞, exact complement |
| C4 5x+1 cycles 13, 17 vs 5x−1 | negated cycles | {13, 33, 83, 208, 104, 52, 26} ↔ the negatives; {17, 43, 108, 54, 27, 68, 34} likewise; conjugacy 0 failures |
| C5 harness | pass | SELFTEST PASSED |

C2 is the lethal one for this build's theme. A perfectly sign-reading, mirror-odd quantity can sit on a system where **both** signs survive forever. So reading the sign is not the same as deciding survival.

---

## Status ledger

| Claim | Tag |
|---|---|
| Ξ(My) = −Ξ(y) on B₃,₂, B₅ and the odd relay | PROVED; 0 failures (24,570 periodic points, 300,000 integers) |
| Ξ = 0 on every (eventually) periodic relay point; Ξ ≠ 0 ⇒ divergent | PROVED |
| Ξ_m > 0 on every positive relay, < 0 below −14 | PROVED (Ξ ∈ (y + 5, y + 9)) + 100k checked |
| S_upper(r) = S_lower(r), all four endpoint pairings | PROVED; word counts equal to r = 24 (26,111) |
| Upper-tube / negative-k ladder, decades 1–17 | COMPUTER-ASSISTED (engine validated against big ints and 334) |
| Both sides max 137 below 10¹⁷; wins 7–9–1; slopes 7.57 / 8.34 | COMPUTER-ASSISTED / MEASURED |
| No "00" in upper words; fatal 0-bursts; density 0.80 | PROVED (00 rule) / MEASURED |
| S₂(My, m) = 3m − S₂(y + 13, m); μ_odd → ±1 by sign | PROVED |
| Pre-seam weight statistics are sign-blind (equal means to 4 decimals) | MEASURED |
| Record relays break weight symmetry at m ≈ 0.3 m* | MEASURED (4 champions) |
| Negative twin X − 8^(L+1) relays the same L steps with identical weights | PROVED (same residue) + checked |
| 3x−1 cycles = negated 3x+1 cycles; same for 5x±1 | PROVED + checked |
| Any route from "sign-reading" to "survival" | OPEN; C2 shows that reading the sign alone is not enough |

## Audit 269 table (Build 386)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | Ξ oddness and Ξ = 0 on cycles; the flip bijection of tubes; the weight identity; the twin lemma; the 3x±1 and 5x±1 dictionaries (PROVED) |
| **B** (heights and size) | Ξ ≠ 0 forces divergence like (9/8)ᵗ\|Ξ\|. A positive eternal relay must be unbounded, which is the size side of the question, now stated through the shadow |
| **C** (statistics) | the pre-seam weight symmetry (equal means), the 99.7% post-seam split, champion tilts 2¹²⁰–2¹⁴³ (MEASURED) |
| **D** (finite window) | upper ladder 17 decades; 83 overflow cells resolved exactly; ±200,000 shadow checks; \|y\| < 2³⁰ census (COMPUTER-ASSISTED) |
| **Closure axis** | C1 4/2 kills the flip; C2 keeps both signs alive; ghosts swap exactly |
| **Empty cell** | **Still empty, still two-sided.** The upper tube's 137 matches the lower's 137. Reading the sign (Ξ) and reading the word (weight) are now separated exactly. A positive eternal relay is equivalent to a divergent Ξ > 0 orbit whose word stays legal past every seam, and nothing here rules that out. |

## Standing benchmarks after 386

| Benchmark | Before | Now |
|---|---|---|
| Upper / negative half tube | record 61 (legal digits), \|k\| < 2²⁶ | **17 decades; record 137 at k₀ = −79,699,774,322,057,804** |
| Lower vs upper | 1027 vs 976 at depth ≥ 40 (354) | **wins 9–7–1; both max 137 < 10¹⁷** |
| Shadow on cycles | ghosts shadow 0 (335) | **every periodic point shadows 0** |
| Weight tilt of the 78-step champion | guessed 2¹³¹ | **2¹³⁷ at the seam, 2¹⁴³ at the end, shared by its negative twin** |
| Engine speed (decades 1–15) | — | 40 s, 4 cores |

## What I'd weld next

1. **A two-signed record process.** Each decade now has two independent draws (lower and upper). Under the geometric-tail picture, the best of two adds about log 2/log(4/3) ≈ 2.4 steps to the expected record. Fit the combined |k| ladder against that prediction, out to d = 17, using the data already on disk. If it fits, the two tubes really are one record process sampled twice.
2. **Post-seam steps as the meeting point.** Classify long positive relays by how many steps they run past their own seam (X: 2, K = 46: 6). Those steps are decided by the 0^∞ tail, which is pure Archimedean information. Measure the distribution of post-seam overrun across the 319 trees. This is the only window where the shadow and the word interact, so it's where a positivity argument would have to live.
3. **Defect tracking on the twin.** Run 335's defect D_t along X and along X − 8⁷⁹ side by side. They share the word for 78 steps, but their shadows differ by about 2·10⁷¹. Watching where D_t forces the twin's shadow off the integer track should show exactly how the real place "knows" the sign before the 2-adic place does.

## Files

| file | what it does |
|---|---|
| `scripts/p0_386.py` | Ξ oddness and zero-on-cycles (3 rings), integer sign check, tube word counts for 8 endpoint conventions |
| `scripts/upperz386.c` | the 334 engine with a mirror switch (MIR = 1: negative cells / upper tube) |
| `scripts/sweep386.sh`, `scripts/sweep386b.sh` | decade sweeps (upper 1–15; lower 1–15 rerun; upper 16–17) |
| `scripts/anatomy386.py` | overflow fallback, ladder comparison and slopes, champion anatomy |
| `scripts/e2_386.py` | weight identity, 388 pairs, \|y\| < 2³⁰ census, champions vs mirrors vs twins, 3x±1 dictionary |
| `scripts/ctrl386.py` | controls C1–C5 |
| `raw/` | P0.txt, E1_upper_d1..17.txt (+ _ovf), E1_lower_d1..15.txt, E1_anatomy.txt, E1_d17_ovf_fallback.txt, E2.txt, CTRL.txt |
