# Build 334: the 3/2 half tube, residue-sieved and swept to 10¹⁷ (half-open) and 10¹⁶ (closed), plus a full census of periodic phantoms

Folder: `halftube334/` (`scripts/`, `raw/`, this file). Synced from `mahlerz321/` (znumber321.c, champ321.py, tube32_321.py, raw decade files), `xray322/UNIVERSAL_SEAM_SPEC.md` (I6/I7 half tube) and `harness294/`.

The object, by its mechanics: **the 3/2 half tube** is the set of ξ > 0 with {(3/2)ᵗ ξ} ∈ [0, 1/2) for every t ≥ 0. The **closed relaxation** uses [0, 1/2]. As in 321, write ξ = k + δ with k = ⌊ξ⌋ in the unit cell and track kₜ = ⌊(3/2)ᵗ ξ⌋. Inside one cell the live ξ always form one interval (321, PROVED), and kₜ obeys

  k_{t+1} = ⌈3kₜ/2⌉ = (3kₜ + εₜ)/2, εₜ = kₜ mod 2.

The offset interval lives in [A/D, B/D) with D = 2^{t+1} and updates as A' = max(3A − εD, 0), B' = min(3B − εD, D).

---

## The headline, in plain words

1. **The brief's 1,000× unlock is real, and it's much bigger than 1,000×.** Survival to step r depends only on k₀ mod 2^r, and the classes that are still alive are *exactly* the admissible parity words. So the engine walks a tree of about 1.55·(3/2)ʳ live words instead of 10^d cells. 321 needed 320 s for [1, 10¹⁰). This build does [10¹⁵, 10¹⁶) in **226 s** and [10¹⁶, 10¹⁷) in **659 s**. That's 10⁶ to 4·10⁶ times more cells per second. It agrees with 321 **bit for bit** on all 19 overlapping decades: full depth histograms, T_max and champion cells.
2. **Every cell ξ ∈ [1, 10¹⁷) leaves the half-open tube, and every cell in [1, 10¹⁶) leaves the closed one** (COMPUTER-ASSISTED). Decade by decade, the record climbs 77 → 93 → 99 → 106 → 109 → 120 → **137** → 136. The 137-step cell is **k = 9,850,069,454,682,037**. The same cell also holds the closed record, **139**.
3. **S(r) is not "about (3/4)ʳ". It has an exact closed form.** S(r) counts the binary words that stay under the greedy 3/2-digit word of 1, through a renewal recursion. S(r)/(3/2)ʳ → **c = 1.5510451884…**, which is 1/((1−z)·z·D'(z)) at z = 2/3. The brief's "≈16,800 survivors at r = 24" is really **26,111**, and S(28) = 132,186.
4. **Every periodic phantom is the point ξ = 0 in disguise (PROVED).** A periodic parity word W^∞ is realised by a unique 2-adic k(W) = −c_W/(3^L − 2^L) ≤ 0. Its real offset is δ(W) = +c_W/(3^L − 2^L), *exactly the negative of k(W)*. So the "position" k + δ is frozen at 0 while the 2-adic gear spins. The result: **no ξ > 0 ever has an eventually periodic parity word**, in either tube. I checked all 1,228 admissible primitive words with L ≤ 15 exactly.
5. Every lethal control passes. That includes a planted all-survive tube and the critical 3/2 tube, where the same sieve keeps 2ʳ of 2ʳ classes and every eternal odd-relay point. The selftest passes too.

---

## P0. Premise checks

### P0.1 The template lemma (PROVED), with one premise slip

**Claim, corrected form.** For k₀ = 2ʳQ + R with 0 ≤ R < 2ʳ and every 0 ≤ t ≤ r:

  kₜ(2ʳQ + R) = 3ᵗ · 2^{r−t} · Q + kₜ(R).

**Premise slip:** the brief writes 3ᵗQ. That is only true at t = r. For t < r the shift still carries a factor 2^{r−t}. The slip is harmless, because the brief only uses "the first r steps depend only on R", and that part is true.

**Proof.** Induct on t. Write X = 3ᵗ2^{r−t}Q. For t < r, X is even, so kₜ + X has the same parity as kₜ, which means εₜ is the same for both. Then ⌈3(kₜ + X)/2⌉ = 3X/2 + ⌈3kₜ/2⌉, and 3X/2 = 3^{t+1}2^{r−t−1}Q. ∎

**Offsets.** A and B change only through ε and D = 2^{t+1}, and ε₀…ε_{r−1} are the same for the whole class. So [Aₜ, Bₜ) for t ≤ r is a function of R alone.

**The closed tube.** A point branch is born when ε = 1 and A = 0. Both triggers are R-determined, and so is the branch that's born. So the whole branch set at every t ≤ r is a function of R, in both tubes. ∎

**The bonus fact that makes the sieve exact.** At level r the two children R and R + 2ʳ have k_r differing by 3ʳ, which is odd, so ε_r is opposite. The map from R mod 2ʳ to its parity word ε₀…ε_{r−1} is therefore a **bijection** onto {0,1}ʳ. That makes S(r), the number of live classes, equal to the number of **admissible words**: the words whose offset interval never empties.

In the coordinate u = 2δ, the offset map is the greedy base-3/2 digit machine: ε = 1 iff u ≥ 2/3, and then u ↦ (3/2)u − ε. So **a cell survives forever iff the 2-adic parity word of its integer orbit equals the greedy 3/2-digit expansion of its own real offset.** Equivalently, every tail sum Σ_s ε_{t+s}(2/3)^s stays below 3/2 (at most 3/2 for closed). Two digit machines, one real and one 2-adic, have to agree forever. That race is what everything below measures.

### P0.2 The engine and the cross-check (COMPUTER-ASSISTED)

`scripts/sievedz334.c` is a depth-first walk over residue classes:
- `u128` for k, A, B, with D implicit; OpenMP on 4 cores; the frontier is split at depth 14.
- The child template is k ↦ k + c·3ᵗ, which is the lemma applied one bit at a time.
- Once 2ᵗ ≥ K1, a class holds a single cell, and the engine steps that cell exactly.
- **Overflow guard:** if k > (2¹²⁸ − 1)/3 − 2, the cell is flagged, printed as `OVF k0` and *not counted*. It goes to the big-integer fallback `scripts/champ334.py`, which uses the identical rules with no size cap.
- A dead class adds its member count to the histogram. The champion is the least member at the deepest depth.

**Cross-check** (`raw/P0_2_crosscheck.txt`, script `scripts/p02_334.sh`): all **19 of 19** decade runs MATCH znumber321 exactly. That covers half-open decades 1–10 and closed decades 1–9, and compares full depth histograms, T_max and least champion. This includes **75 at 396,683,704** and **77 at 5,328,275,054**.

**`raw/P0_sieve_counts.txt`:** S(r)/2ʳ against c·(3/4)ʳ for r ≤ 24. The ratio is 1.000020 at r = 24. **Premise slip:** 99.844% of classes are dead at r = 24, not 99.90%, so 26,111 survive, not about 16,800.

**The fresh-birth skip was not used.** I swept every cell, so T_max and the histograms are exact for all k₀ and not only for fresh births. The tree sieve alone was far past the target.

---

## E1. The sweep

### E1.1 Decade records (COMPUTER-ASSISTED; `raw/E1_c{c}_d{d}.txt`, anatomy in `raw/E1_anatomy_c*.txt`, `raw/E1_d16_ovf_fallback.txt`)

**Half-open [0, 1/2):**

| decade | T_max | least champion | offset of the last live point (ξ − k) | 1-density | fatal tail | wall |
|---|---|---|---|---|---|---|
| [10⁹, 10¹⁰) (321) | 77 | 5,328,275,054 | — | — | — | — |
| [10¹⁰, 10¹¹) | 93 | 27,255,143,437 | 0.474850867284219 | 0.2174 | …100001010001 | 0.7 s |
| [10¹¹, 10¹²) | 99 | 704,731,028,141 | 0.481191967882732 | 0.2143 | …000010001011 | 0.9 s |
| [10¹², 10¹³) | 106 | 8,255,931,584,461 | 0.433110739352923 | 0.2095 | …000100101001 | 2.8 s |
| [10¹³, 10¹⁴) | 109 | 62,715,017,180,782 | 0.266766630194367 | 0.2130 | …000001001011 | 11 s |
| [10¹⁴, 10¹⁵) | 120 | 119,619,616,250,377 | 0.499293606943819 | 0.2437 | …010010001011 | 45 s |
| [10¹⁵, 10¹⁶) | **137** | **9,850,069,454,682,037** | 0.397714215287930 | 0.2132 | …010100000101 | 226 s |

| [10¹⁶, 10¹⁷) | **136** | **14,775,104,182,023,056** | 0.096571322931895 | 0.2074 | 659 s |

**Decade 17.** At this size, u128 runs out at about step 116–122. So 120 cells overflowed and all 120 went to the exact fallback (`raw/E1_d17_ovf_fallback.txt`). They span T = 121 to 136. Two cells tie at 136: 14,775,104,182,023,056 and 56,950,096,741,513,141. The best in-engine cell was 17,576,092,288,943,598 at T = 124. **The decade-17 record (136) is below decade 16's 137.** That's the clearest sign the 137 was a lucky straggler, and that records follow a noisy geometric tail, not a clean staircase.

The full parity words (up to 137 bits) and exact surviving intervals are in the anatomy files. The surviving interval at the last live step is about (2/3)^T wide, between 10⁻¹⁷ and 10⁻²³.

**Decade 16 needed the fallback.** Five cells survived past the point where k exceeds 2¹²⁸/3, about step 122 at this size. The C engine flagged all five and counted none of them. Exact big-integer stepping gave:

| k₀ | T |
|---|---|
| 9,850,069,454,682,037 | **137** |
| 4,473,844,327,117,093 | 130 |
| 6,710,766,490,675,640 | 129 |
| 7,084,676,151,633,232 | 128 |
| 7,811,596,572,863,821 | 126 |

The deepest cell the C engine itself finished was 2,779,969,811,218,384 at T = 121. The flag-and-fallback design matters here: a silent wrap would have miscounted exactly the five cells that matter most.

**Closed [0, 1/2]:**

| decade | T_max | least champion | last live point (ξ − k) | 1-density | wall |
|---|---|---|---|---|---|
| [10¹⁰, 10¹¹) | 95 | 27,255,143,437 | 0.474850867284219 | 0.2340 | 1.1 s |
| [10¹¹, 10¹²) | 101 | 704,731,028,141 | 0.481191967882732 | 0.2300 | 2.0 s |
| [10¹², 10¹³) | 107 | 7,452,165,648,805 | 0.401505014410682 | 0.2170 | 7.9 s |
| [10¹³, 10¹⁴) | 111 | 62,715,017,180,782 | 0.266766630194367 | 0.2182 | 32 s |
| [10¹⁴, 10¹⁵) | 124 | 119,619,616,250,377 | 0.499293606943819 | 0.2602 | 126 s |

| [10¹⁵, 10¹⁶) | **139** | **9,850,069,454,682,037** | 0.397714215287930 | 0.2246 | 487 s |

Closed decade 16: 7 cells overflowed u128, and all went to exact fallback (`raw/E1_d16_closed_ovf_fallback.txt`). They gave T = 139, 134, 131, 130, 129, 125, 125. The best in-engine cell was 2,084,743,314,412,548 at 124. The same cell holds both records: 137 half-open and 139 closed.

**What the closed tube buys.** Every closed record is a **point branch**: a single exact ξ that touches the closed edge {·} = 1/2 at some step and rides it for a few more steps. That's why the surviving interval has width 0, and why the closed record sits 1 to 4 steps above the half-open record in the same cell. The 10¹⁴ decade's earlier run with TCAP 122 reported 122 plus 2 overflows. With TCAP 124 it reports 124 and no overflow, so the true closed value is 124. A point branch's tail sum over the finite word can exceed 3/2 (2.31 here) because the edge point is born on a 1 that the half-open tube forbids. It is still a legal closed survivor, checked exactly.

**Growth (MEASURED).** From 10⁹ to 10¹⁷ the half-open record grows by +59 steps over 8 decades, about +7.4 per decade. A pure (3/4)ᵗ survival law predicts log(10)/log(4/3) ≈ 8.0 per decade. The 137 is a lucky jump of +17, and decade 17 then falls back to 136. The histograms say why it isn't alarming: the counts at depth t decay by ×0.75 per step all the way down (`hist` lines). In decade 16 the tail is 5, 5 at t = 120, 121, and then 5 cells spread over 126–137. That's the expected straggle of a geometric tail with only a handful of members.

**Anatomy: what a champion looks like.**
- *Two digit machines racing.* A random 2-adic integer has 1-density 1/2. A real offset's greedy 3/2 expansion has 1-density about 0.20 (`MEASURED`: 0.2015 on the top edge word, 0.19–0.20 on random u). A cell survives exactly while its 2-adic word happens to look like a sparse real expansion.
- *Champion densities run 0.21–0.26*, between the two. They are pulled up by the fatal tail, which is always a burst of 1s close together. The suffixes …1011, …1001, …0101 are the cheapest ways to push a tail sum over 3/2 from where a champion sits.
- *Where the last live point sits (MEASURED).* The decade champions' last live offsets are 0.475, 0.481, 0.433, 0.267, 0.499 and 0.398. The decade-16 stragglers sit at 0.085, 0.133, 0.422 and 0.460. There's no clean clustering: a long survivor can end its run anywhere in [0, 1/2).

### E1.2 The S(r) spectrum (PROVED form, COMPUTER-ASSISTED check; `raw/E1_2_spectrum.txt`, `scripts/spectrum334.py`)

Direct tree counts for r ≤ 28:

| r | S_open(r) | S_open/(3/2)ʳ | S_closed(r) | S_closed/(3/2)ʳ |
|---|---|---|---|---|
| 8 | 40 | 1.560738 | 85 | 3.316568 |
| 16 | 1,018 | 1.549843 | 2,268 | 3.452891 |
| 24 | 26,111 | 1.551077 | 58,225 | 3.458751 |
| 28 | 132,186 | **1.551066** | 294,801 | 3.459184 |

The closed ratio is still climbing slowly at r = 28 (3.4592); I don't have a closed form for it yet.

**Why there's a clean constant (PROVED).** Let d₁d₂d₃… be the greedy 3/2 digits of 1, the "edge word": 1010000010010010100000…. The counting rule is that a word is admissible iff every suffix stays strictly under the edge word in dictionary order (the edge word is the most 1-heavy word whose tail sums never reach 3/2, so it's the ceiling every tail has to stay under). Cut an admissible word at the first place it falls under the edge, and you get a renewal recursion:

  N(n) = 1 + Σ_{j ≤ n, d_j = 1} N(n − j).

Its generating function has its pole at the root of Σ d_j z^j = 1. That root is z = 2/3, because the edge word *is* the expansion of 1 = Σ d_j (2/3)^j. So N(n) ~ c·(3/2)ⁿ with

  **c = 1 / ((1 − z) · z · D'(z)) at z = 2/3 = 1.5510451884…**

**COMPUTER-ASSISTED:**
- S_open(r) = N(r) exactly for every r ≤ 28.
- N(r)/(3/2)ʳ = 1.5510451884 at r = 100, 200 and 400, matching the closed form to 10 digits.

**Your Markov question, answered.** S(r+1)/S(r) does converge to 3/2, but it never sits still. It wobbles 1.4999 ↔ 1.5001 with the edge word's 1s, because each 1 in d at position j adds a delayed copy of the tree. The interval widths do carry memory, and that memory is *exactly* the edge word. It's a fully deterministic correction with no randomness left over.

---

## E2. Ghosts and periodic phantoms (`raw/E2_ghosts.txt`, `scripts/ghosts334.py`, `scripts/ghostsum334.py`)

### E2.1 Negative integer cycles (PROVED)

- k = 0 maps to 0, with word 0^∞.
- k = −1 maps to ⌈−3/2⌉ = −1, with word 1^∞. Its tail sum is 3 > 3/2, so it dies at step 2 in either tube.
- For k ≤ −2, |k| ↦ ⌊3|k|/2⌋ ≥ |k| + 1, so the orbit runs off to −∞.

The only negative cycles are therefore **{0} and {−1}**. The brief's sample −2 → −3 → −4 → −6 → −9 is one of those runaways. **MEASURED:** the negative cells k₀ ∈ [−200,000, −1] all die, and the longest lasts T = 44, at k₀ = −171,170.

### E2.2 Periodic words of period L ≤ 15 (COMPUTER-ASSISTED)

There are **1,228** admissible primitive periodic words with L ≤ 15 in each tube. The counts by L are 1, 0, 3, 4, 5, 6, 14, 16, 36, 50, 77, 120, 195, 266, 435. For each word I computed the unique 2-adic fixed point

  k(W) = −c_W/(3^L − 2^L), c_W = Σ_{s<L} ε_s 3^{L−1−s} 2^s,

checked it by stepping it 2-adically through W, and found:
- **every k(W) ≤ 0, and in fact k(W) ∈ (−1/2, 0]** (this is forced: E2.3 shows k(W) = −δ(W), and δ lives in [0, 1/2));
- **the only integer realiser is W = 0** (k = 0).

Examples: (100)^∞ gives −9/19, (1000)^∞ gives −27/65, and (1001000)^∞ gives −945/2059. The word 10100 is not admissible.

### E2.3 The phantom theorem (PROVED)

**Theorem.** No ξ > 0 in either tube has an eventually periodic parity word.

**Proof, integer side.**
1. ε_t is the parity of k_t, and the map k ↦ (parity word) is a bijection from the 2-adic integers to {0,1}^ℕ. This is the bijection from P0.1, run to infinite depth.
2. So W^∞ is realised by exactly one 2-adic k̂. Stepping k̂ through one period gives the affine relation k̂_L = (3^L k̂ + c_W)/2^L. Since W^∞ is periodic, k̂_L realises W^∞ too, and uniqueness forces k̂_L = k̂. That gives k̂ = −c_W/(3^L − 2^L) ≤ 0, with equality only for W = 0.
3. Now take a real survivor with k₀ ≥ 1. Then k_{t+1} ≥ 3k_t/2 > k_t, so every k_t ≥ 1. If its word were eventually periodic from step m on, then k_m would be a positive integer realising a periodic word. That is impossible by step 2, unless W = 0. But W = 0 would need k_m even forever, and k_{t+1} = 3k_t/2 for all t ≥ m would force 2^∞ | k_m.
4. The cell k₀ = 0 (ξ ∈ (0,1)) has word 0^∞ only while (3/2)ᵗξ < 1/2. That fails at finite t unless ξ = 0 (see C3). ∎

**Proof, real side: the new piece this build adds.** Put ξ_t = k_t + δ_t. One step gives k' = (3k + ε)/2 and δ' = (3/2)δ − ε/2. Add them: **ξ_{t+1} = (3/2) ξ_t exactly**, because the ε's cancel. A periodic word makes both gears periodic: k̂ is periodic by step 2 above, and δ is periodic because the greedy digits *are* W^∞. Then ξ_L = ξ₀ and ξ_L = (3/2)^L ξ₀ together force **ξ₀ = 0**. Concretely, δ(W) = c_W/(3^L − 2^L) = −k(W). `scripts/ghostsum334.py` checks k(W) + δ(W) = 0 exactly for all 1,228 words.

**What it says, in shop language.** Every periodic phantom is the origin seen through a 2-adic lens. The integer gear and the fractional gear turn in lockstep, in opposite directions, and the axle never moves. To get a real point that actually travels (ξ > 0), the two gears must drift apart, and that drift is what makes the word aperiodic.

**What it does *not* say about rational ξ (CONDITIONAL / scope note).** A rational ξ = p/q does not have a periodic parity word in general: k_t = ⌊p·3ᵗ/(q·2ᵗ)⌋ is not 2-adically periodic. So the theorem says **nothing** about rational ξ. It kills periodic *words*, not rational *points*. Rational survivors are still ruled out only up to the sweep bounds (and, in C5, every p/q with q ≤ 60 and ξ < 40 dies within 12 steps). A clean statement about all rational points would need a separate argument.

---

## Controls (`raw/CTRL.txt`, `scripts/ctrl334.py`, plus `raw/SELFTEST.txt`)

All of these are exact: Fractions or big integers.

| control | what it tests | result |
|---|---|---|
| **C2: critical 3/2 tube** {(3/2)ᵗx} ∈ [0, 1/3] ∪ [2/3, 1] | A generic residue sieve with the same template mechanics but a two-piece retained set must not kill true eternal points. | **PASS.** It keeps **2ʳ of 2ʳ** classes for r = 1..10, which is the "2 of 2 sliver" picture from 321. All 15 cells holding x = ξ(u₀)/4 for odd u₀ in 3..31 stay alive to t = 60. |
| **C6: planted all-survive tube** [0, 1) | The sieve must not kill anything when nothing should die. | **PASS:** S(r) = 2ʳ for r ≤ 8. |
| **C6b: independent re-derivation** | The generic sieve, which works straight from the definition and not the k-recursion, on the half tube. | It reproduces S_open = 1, 2, 3, 5, 8, 12, 18, 27, 40, 60, 90 and S_closed = 1, 2, 4, 7, 12, 21, 35, 55, 85, 130, 197, **identical** to the tree engine. (The first version over-counted closed classes by one degenerate point at x₀ = R + 1, which belongs to the next cell. I fixed that and noted it in the script.) |
| **C3: near-zero cell** ξ ∈ (0, 1) | The cell stays at k = 0 until (3/2)ᵗξ ≥ 1/2, then lands in [1/2, 3/4) and dies. | **PROVED:** T = ⌈log_{3/2}(1/(2ξ))⌉, matched exactly on 40 samples down to ξ ≈ 10⁻⁴⁰ (T = 224). Survival is unbounded as ξ → 0, but only logarithmically. The C engine's cell 0 is never declared dead: it is flagged as overflow, not counted, which is the right refusal. |
| **C4: closed ≥ half-open** | Cell by cell, the closed tube can only add survival. | **PASS:** 22,000 cells (every k₀ ≤ 20,000 plus 2,000 random cells of 12–15 digits), 0 violations. T_closed − T_open ranges from 1 to 14, most often 1. |
| **C5: rational ξ** | Every p/q with q ≤ 60 and 0 < ξ < 40, using the direct definition. | All 44,079 leave. The longest is T = 12, at ξ = 211/50. This agrees with the theorem but is *not implied* by it (see E2.3). |
| **C1: bit-for-bit vs 321** | | 19 of 19 MATCH (P0.2). |
| **selftest** | `harness294/blindspot_harness.py --selftest` | **SELFTEST PASSED** |

---

## Audit 269 table

| Result | Tag | Bucket | Moves the wall? |
|---|---|---|---|
| Template lemma kₜ(2ʳQ + R) = 3ᵗ2^{r−t}Q + kₜ(R); branch set depends on R only (both tubes) | PROVED | A | No: it's a speed tool |
| Residue class ↔ parity word bijection; S(r) = admissible words | PROVED | A | No |
| S(r) renewal recursion; c = 1.5510451884 closed form | COMPUTER-ASSISTED (recursion equals the direct tree count for every r ≤ 28) + exact analysis of the recursion (constant, checked to r = 400) | A | No |
| sievedz334 = znumber321 on 19 decades | COMPUTER-ASSISTED | D | No |
| Half-open tube empty on [1, 10¹⁷); decade records 93, 99, 106, 109, 120, 137, 136 | COMPUTER-ASSISTED (u128 + big-int fallback for 5 + 120 cells) | D | No: finite range |
| Closed tube empty on [1, 10¹⁶); records 95, 101, 107, 111, 124, 139 | COMPUTER-ASSISTED | D | No |
| Record growth ≈ +7 to +8 per decade, matching the (3/4)ᵗ law | MEASURED + HEURISTIC | C | No |
| Negative cycles only {0}, {−1} | PROVED | A | No |
| 1,228 periodic words L ≤ 15: all k(W) ∈ (−1/2, 0], only W = 0 is an integer | COMPUTER-ASSISTED | A | No |
| **No ξ > 0 has an eventually periodic word; every phantom is ξ = 0** | **PROVED** | A | No: it removes a class of candidates, not the tube |
| Rational ξ | OPEN beyond the swept ranges (theorem is silent) | — | — |
| Half tube empty for all ξ > 0 | OPEN | — | — |
| **Empty cell** | — | — | **Still empty** |

## Standing benchmarks (half tube, updated)

| statement | status |
|---|---|
| 3/2 half tube, half-open, no survivor in [1, 10¹⁰) | closed (321) |
| **… in [1, 10¹⁶)**, record 137 at 9,850,069,454,682,037 | **closed (334)** |
| **… in [1, 10¹⁷)**, overall record still 137 (decade 17's best is 136) | **closed (334)** |
| 3/2 half tube, closed, no survivor in [1, 10⁹) | closed (321) |
| **… in [1, 10¹⁵)**, record 124 at 119,619,616,250,377 | **closed (334)** |
| **… in [1, 10¹⁶)**, record 139 at 9,850,069,454,682,037 | **closed (334)** |
| S(r) ~ c(3/2)ʳ, c = 1.5510451884 | **closed (334)** |
| no positive eventually periodic parity word | **closed (334)** |
| critical 3/2 tube has an eternal point above every bound | closed (321), re-checked as C2 |
| half tube empty for all ξ > 0 | OPEN |

---

## Where this leaves the half tube

The brief framed this as a speed push. The speed is there: a million times faster per cell, and six more decades. But the interesting part is what the speed exposed.

**The tube is a race between two digit machines.**
- One is the 2-adic parity of ⌊(3/2)ᵗξ⌋, which behaves like a fair coin.
- The other is the greedy 3/2 expansion of the offset, which can only afford about one 1 in five.
- A cell lives exactly as long as the coin happens to match the sparse expansion.

Three results fall out of that picture:
1. The survival odds per step come out as exactly 3/4, through the renewal constant.
2. Records crawl up about 8 steps per decade.
3. The only way to make the two machines agree *forever by design*, a periodic word, collapses the real point to 0.

**What a full emptiness proof would need.** It has to show that a non-periodic coin can't track a 1-in-5 expansion forever. That's the same kind of statement as "the 2-adic and real expansions of one number can't both be special". The periodic theorem is the first rung of it, and it works because periodicity lets the ε's cancel in ξ_{t+1} = (3/2)ξ_t. A natural next rung:
- Take the identity k_t + δ_t = (3/2)ᵗξ₀ and ask what happens when the word is *nearly* periodic (period L with sparse defects).
- The δ-gear is pinned in [0, 1/2), so k_t must equal (3/2)ᵗξ₀ − δ_t with δ_t bounded.
- That forces k_t to track a real geometric sequence to within 1/2, while its parity word is constrained to look like a sparse expansion.
- That squeezes the 2-adic side very hard, and could be the lever.

**Engine notes for the next build.** The u128 window covers ξ·(3/2)^T < 1.1·10³⁸. At 10¹⁷ that's T ≲ 116, so deep cells there spill to the Python fallback. A u192 or two-limb k would push the clean window to 10²⁰ and beyond. The spill is 5 cells in decade 16 and 120 in decade 17, and the fallback does all 120 in 2.4 s, so it's still cheap. Each decade costs u128 about 5.7 steps of headroom (log base 3/2 of 10), and there are 10 times more cells. So the spill should grow by up to about 10·(4/3)^5.7 ≈ 50× per decade (HEURISTIC; observed 5 → 120, about 24×). Past 10¹⁸ a wider integer becomes worth it.
