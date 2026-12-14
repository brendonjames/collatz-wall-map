# Build 380: the eternal-candidate ladder T*(k₀) across 16 decades, how far it trails the cell depth, the anatomy of the champions, and what rational offsets can and cannot do

Folder `etastar380/`. All arithmetic is exact integer or rational arithmetic. T* is decided by an integer bracket with no floating point; the cell sieve is Build 334's engine, unchanged, plus a candidate printout; every overflow cell goes to the big-integer path.

| File | What it does |
|---|---|
| `scripts/tstar380.py` | The exact library: parity word, **T\*(k₀)** by the adaptive integer bracket, and **T_cell(k₀)** by the prefix rule (321/349 convention). Modes `records` (349's nine cells) and `brute`. |
| `scripts/small380.c` | Every cell of a range: T_cell by 334's interval engine, T\* by a 60-letter integer window with an undecided → big-integer fallback. Prints the T\*, T_cell and gap histograms, the joint table, per-decade champions, and violations of T\* ≤ T_cell − 2. 10⁹ cells in a few minutes. |
| `scripts/sieve380.c` | 334's `sievedz334.c` engine, untouched, plus one feature: every cell with T_cell ≥ THR is printed as a candidate. Dying classes with several members are enumerated. |
| `scripts/ladder380.py` | The pruned decade ladder. It runs the sieve, computes T\* exactly for every candidate and every overflow cell, and lowers THR until the exactness rule holds. |
| `scripts/e1an380.py` | Survival laws, the gap law, the independence test, decade slopes. |
| `scripts/anatomy380.py` | Ghost-stitching decomposition: champions against the deep-cell population and a shuffled-gap control. |
| `scripts/ratsweep380.c`, `scripts/ratthm380.py` | The B ≤ 500 rational census and the exact denominator law with the ghost-locked rationals. |
| `scripts/ctrl380.py` | Controls. |
| `raw/` | `E1_small_1e7.txt`, `E1_small_1e9.txt`, `ladder.json`, `ladder_14_16.log`, `raw_champs334.txt`, `E1_analysis.txt`, `E2_anatomy.txt`, `E2_rational_B500.txt`, `E2_rational_theorem.txt`, `CTRL.txt`, `CTRL_harness_selftest.txt` |

Notation, as in 349:
- k_{t+1} = ⌈3k_t/2⌉ and ε_t = k_t mod 2.
- The tail is τ_t = Σ_s ε_{t+s}(2/3)^s.
- The cell's eternal candidate is η\*(k₀) = k₀ + τ₀/3.
- **T\*(k₀)** is the first t with τ_t ≥ 3/2, the step at which η\* leaves.
- **T_cell(k₀)** is 321's depth: the first length T whose zero-padded prefix ε₀ … ε_{T−1} 0^∞ has a tail ≥ 3/2.

---

## The short version

1. **The inequality is true, and it is sharper than the brief's version: T\*(k₀) ≤ T_cell(k₀) − 2 for every k₀ ≥ 1 (PROVED).**
   - A tail of a finite prefix can only cross 3/2 if it contains at least two 1s, because 1 alone is not enough. So the first crossing sits at least two letters before the end of the prefix.
   - The full infinite tail is strictly heavier than any zero-padded one, so η\* has already died by then.
   - Zero violations in **10⁹ cells**, and the smallest gap, 2, really occurs (38.6% of all cells, and 12% of deep ones).
   - Open and closed T\* coincide except on an exact tie τ_t = 3/2, which the resolver never met.

2. **The exact T\* ladder over [1, 10¹⁶) (COMPUTER-ASSISTED).**

   | decade | T\*_max | champion | its T_cell | | decade | T\*_max | champion | its T_cell |
   |---|---|---|---|---|---|---|---|---|
   | 1 | 4 | 5 | 6 | | 9 | 73 | 396,683,704 | 75 |
   | 2 | 11 | 53 | 25 | | 10 | 72 | 3,097,089,134 | 76 |
   | 3 | 27 | 149 | 29 | | 11 | 86 | 27,255,143,437 | 93 |
   | 4 | 34 | 8,101 | 39 | | 12 | 95 | 704,731,028,141 | 99 |
   | 5 | 33 | 12,152 | 38 | | 13 | 97 | 8,255,931,584,461 | 106 |
   | 6 | 41 | 690,773 | 47 | | 14 | 103 | 71,693,398,403,512 | 105 |
   | 7 | 56 | 9,547,742 | 58 | | 15 | 116 | 119,619,616,250,377 | 120 |
   | 8 | 55 | **13,272,845** | 59 | | 16 | **126** | **9,850,069,454,682,037** | 137 |

   - The pruned ladder agrees with a full brute force over every cell of [1, 10⁹) at all nine overlapping decades.
   - 334's 137-step champion has **T\* = 126**. That is still the decade-16 record, but its eternal candidate trails by 11.
   - 350's 24-bit champion 13,272,845 *is* the decade-8 T\* champion, even though 60,983,717 beats it on cell depth.
   - In 12 of 16 decades the T\* champion and the cell champion are the same integer.
   - Bonus: one of decade 17's two 136-step cells, 56,950,096,741,513,141, has **T\* = 131**. So decade 17's T\* record is at least 131.

3. **The ladder climbs 8.000 steps per decade (d = 6 … 16), against log 10/log(4/3) = 8.004 (MEASURED).** The cell ladder over the same span reads 8.45, pulled up by the lucky 137. So T\* runs on exactly the same (3/4)ᵗ engine as the cells, and it is *smoother*.

4. **Survival law: P(T\* > t) = 0.4208·(3/4)ᵗ against P(T_cell > t) = 1.5510·(3/4)ᵗ (MEASURED on 10⁹ cells).** The second constant is 334's exact c = 1.5510452, reproduced to five digits. The ratio is **c\*/c_open = 0.2713**.
   - The mechanism: on deep cells the gap Δ = T_cell − T\* has a *stationary* law, the same for T_cell = 10 … 63 (mean 5.27, share at Δ = 2 about 12.4%).
   - Then P(T\* > t) = Σ_j P(Δ = j)·P(T_cell > t + j), so c\*/c_open = E[(3/4)^Δ] = **0.2707**, against **0.2714** measured.
   - The same number predicts how far the T\* records trail the cell records: log(c_open/c\*)/log(4/3) = **4.54 steps**. The 14 decade champions trail by 4.79 on average.

5. **The gap law has a stepped shape (MEASURED).** Among deep cells:
   - Δ = 2 … 8 carries 93% of the mass, with a bump at 5 (21%);
   - Δ = 9 … 11 carries 6%, and Δ = 13, 14 carries 0.6%;
   - **Δ = 12 and Δ = 15 never occur in 10⁹ cells.**
   - E[Δ] = 5.2 for deep cells, which is "2–6 behind" as you guessed. The tiers point to a block structure in how far back a heavy future can reach. That mechanism is OPEN.

6. **Champions are not ghost surfers (MEASURED).** Champion parity words, cut as 1 0^{g₁} 1 0^{g₂} …, look like ordinary deep admissible words:
   - Periodic-ghost stretches cover 8.9% of a champion against 12.7% for the deep-cell population.
   - The longest ghost run averages 6.4 letters against 7.3.
   - Both have the same *negative* lag-1 gap correlation (−0.115 and −0.120, against −0.028 when the gaps are shuffled). This is the "a short gap must be paid for by a desert" rule.
   - Heavy gap pairs (g_i + g_{i+1} ≤ 4) appear 14% of the time against 19% shuffled.
   - So the picture is a renewal-like gap sequence with one-step compensation, not a relay between ghosts.

7. **Rationals: the denominator story is simpler than the brief thought, and the brief's bound is false (PROVED).**
   - For η = A/B with B = 2^a 3^b Q, the denominator of (3/2)ᵗη is exactly **2^{a + max(0, t − v₂(A))} · 3^{max(0, b − t)} · Q**. That is 1,400,000 exact checks and 0 failures.
   - So the "parity lock", where the offset keeps an odd denominator, lasts **exactly v₂(A) steps**, which is finite for every A ≠ 0. After that the 2-part grows by one every step.
   - The brief's "the lock breaks within ⌊Q/2⌋ + 1 steps" is **false**. η = k₀ + 9/19 with k₀ ≡ −9/19 mod 2^N rides the (100) ghost and survives **N + 1 steps for every N**: 65 steps at N = 64, with denominator 19 throughout. The (1000) ghost does the same with denominator 65.
   - So a fixed denominator does not bound a rational's life. Whether some rational is eternal stays **OPEN**.

8. **The B ≤ 500 rational census: 761,083,884 rationals in [1, 10⁴) (COMPUTER-ASSISTED).** The brief's estimate was 1.5 × 10⁸.
   - Survival halves exactly every step, so rationals behave like single points, not cells.
   - The record is **28 steps at 6871/46 = 149.369565…**. That is a small-denominator approximation of the surviving point of 321's cell 149 (149.3695699…, depth 29).
   - The rest of the top list are approximations to the surviving points of deep cells: 53, 336, 504, 756, 7828, 8101 and so on. **Rational records are approximations to deep-cell survivors.**

---

## P0. Premises

### P0.1 T\* ≤ T_cell − 2, and the exact resolver (PROVED)

**Lemma.** For k₀ ≥ 1 the word ε has no all-zero future and no all-one future: k_t ≥ 1 grows without bound, and 1^∞ belongs to k = −1. So 0 < τ_n < 3 for every n.

**Theorem 1.** T\*(k₀) ≤ T_cell(k₀) − 2.
*Proof.*
- Let T = T_cell. By definition, the prefix ε₀ … ε_{T−1} has some tail r_t = Σ_{s=0}^{T−1−t} ε_{t+s}(2/3)^s ≥ 3/2, while every tail of the shorter prefix of length T − 1 is below 3/2.
- So that tail uses the last letter, which means ε_{T−1} = 1.
- The one-letter tail r_{T−1} = 1 is below 3/2, so t ≤ T − 2.
- The infinite tail is τ_t = r_t + (2/3)^{T−t}·τ_T > r_t ≥ 3/2. So η\* is out at step t, and T\* ≤ t ≤ T − 2.
- The closed tube can only make T_cell larger (334, C4), so the inequality holds there too. ∎

The gap 2 is attained; it is the most common single value. So the bound is sharp.

**The resolver (PROVED, no floating point).** With a lookahead of n letters, write L_t = Σ_{s=t}^{n−1} ε_s(2/3)^{s−t}. By the lemma, L_t < τ_t < L_t + 3(2/3)^{n−t}. With R_t = L_t·3^{n−1−t} an integer:
- **dead at t** if 2R_t ≥ 3^{n−t};
- **alive at t** if 2R_t + 2^{n−t+1} ≤ 3^{n−t};
- otherwise **undecided**, and the lookahead doubles.

The first t marked dead is T\*, provided every earlier t is marked alive. Half-open and closed differ only if τ_t = 3/2 exactly, which no bracket can ever settle. It never happened: on 2,000 cells and on every champion, the two agree. The decade champions needed a lookahead of 96 or 192 letters. The C engine uses a fixed 60-letter window and hands anything undecided to Python; that happened 0 times in 10⁹ cells.

**Checks (COMPUTER-ASSISTED, `raw/E1_small_1e9.txt`, `tstar380.py records`):**
- All nine of 349's record cells reproduce: T\* = 2, 11, 27, 34, 41, 56, 55, 73, 71, and T_cell = 12, 25, 29, 39, 47, 58, 60, 75, 77.
- The C engine matches the Python brute force on every cell of [1, 2·10⁴): identical T\* and gap histograms.
- The full C sweep of [1, 10⁹) gives **0 violations** of T\* ≤ T_cell − 2 and 0 fallbacks.

### P0.2 Premise corrections

| Brief | Exact |
|---|---|
| T\* ≤ T_cell | **T\* ≤ T_cell − 2**, sharp |
| "the sieve prunes 99.9999% and runs 10¹⁴ in under 2 minutes" | The pruning is real, but it saves *T\* evaluations*, not tree walking. The sieve still walks 334's whole tree. The walk takes 0.4 s (d = 11), 4.3 s (d = 13), 16 s (d = 14), 63 s (d = 15) and 234 s (d = 16). Across all 16 decades only **4,072 cells** needed a T\* evaluation, out of 10¹⁶. |
| "T_cell,max 8.0 steps per decade" | T\*_max: 8.000; T_cell,max: 8.45 over d = 6 … 16 (the 137 straggler) |
| rational census "≈ 1.5 × 10⁸" | **761,083,884** rationals in lowest terms with B ≤ 500 and 1 ≤ η < 10⁴ |
| "the parity lock breaks within ⌊Q/2⌋ + 1 steps" | **false**: lock length = v₂(A), unbounded at fixed Q (E2.2) |
| 349 Theorem 2's finiteness lever should carry over | it can't. Theorem 2 needs a bounded *real* orbit with a fixed odd denominator. Here the real orbit (3/2)ᵗη is unbounded, and the bounded piece, the offset δ_t ∈ [0, 1/2), has a 2-power denominator that grows without bound. There are infinitely many places to go, so there is no pigeonhole. |

---

## E1. The T\* ladder and its survival law

### E1.1 Histogram on [1, 10⁷) and [1, 10⁹) (COMPUTER-ASSISTED; `raw/E1_small_1e7.txt`, `raw/E1_small_1e9.txt`, `raw/E1_analysis.txt`)

| t | P(T\* > t) | P(T_cell > t) | P(T\* > t)/(3/4)ᵗ | P(T_cell > t)/(3/4)ᵗ | ratio |
|---|---|---|---|---|---|
| 0 | 0.5000 | 1 | 0.500 | 1.000 | 0.500 |
| 8 | 4.209e−2 | 1.563e−1 | 0.4204 | 1.5607 | 0.2694 |
| 16 | 4.216e−3 | 1.553e−2 | 0.4207 | 1.5498 | 0.2714 |
| 24 | 4.222e−4 | 1.556e−3 | 0.4208 | 1.5511 | 0.2713 |
| 32 | 4.215e−5 | 1.556e−4 | 0.4196 | 1.5485 | 0.2710 |
| 40 | 4.130e−6 | 1.558e−5 | 0.4107 | 1.5493 | 0.2651 |

- Free-slope fits over t = 15 … 45 give a decay of 0.74881 per step for T\* and 0.74989 for T_cell, against 3/4.
- **Half of all cells have T\* = 0.** Their candidate is already outside at t = 0. Starting "11" (τ₀ ≥ 5/3) is enough, and 25% of cells start that way.
- Beyond t ≈ 40 the counts are a few thousand and the ratio wobbles. That is sampling noise in the far tail.

### E1.2 The gap Δ = T_cell − T\* (MEASURED, with a PROVED floor)

| | Δ = 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | ≥ 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all cells | .3855 | .1889 | .1418 | .1569 | .0501 | .0418 | .0259 | .0032 | .0027 | .0023 | **0** | .0004 | .0003 | **0** | tiny |
| deep (T_cell ≥ 10) | .1224 | .1513 | .1269 | .2133 | .0985 | .1234 | .0976 | .0174 | .0233 | .0193 | **0** | .0035 | .0024 | **0** | .0007 |

**Stationarity.**

| T_cell band | 2–5 | 6–9 | 10–14 | 15–19 | 20–29 | 30–39 | 40–49 | 50–63 |
|---|---|---|---|---|---|---|---|---|
| mean Δ | 2.81 | 4.72 | 5.19 | 5.24 | 5.27 | 5.27 | 5.28 | 5.32 |
| share Δ = 2 | .541 | .128 | .122 | .124 | .124 | .124 | .123 | .116 |

Once a cell is 10 or more steps deep, the gap law stops depending on depth.

**Why E[Δ] = O(1), mechanically (HEURISTIC, and backed by the exact constant).**
- At T_cell the zero-padded tail first crosses 3/2. T\* is earlier only if some earlier tail, already within a small margin of 3/2, gets pushed over by the *future* beyond its own prefix.
- That push is worth at most 3·(2/3)^{distance}, so looking back j steps needs a tail within about 3(2/3)^j of the threshold. That is a chance that shrinks geometrically in j.
- So Δ has an exponentially light tail, and a stationary law once the prefix is long enough to forget its start.
- **The check that this is the whole story** is the constant: if Δ is independent of T_cell, then c\*/c_open = E[(3/4)^Δ]. The deep law gives 0.2707, against 0.2714 measured.

**The record lag.** Records in a decade of N cells sit near log(cN)/log(4/3). So the T\* record should trail the cell record by log(c_open/c\*)/log(4/3) = **4.54 steps**. On the 14 champions (d = 3 … 16) the lags are 2, 5, 5, 6, 2, 4, 2, 4, 7, 4, 9, 2, 4, 11: mean **4.79** (MEASURED).

**The stepped shape.** Δ = 12 and 15 never appear, and the mass comes in tiers {2 … 8}, {9 … 11}, {13, 14}, {16 …}. That says the reach-back happens in blocks. A plausible block is the three-letter "100" pattern, whose own tail 27/19 = 1.421 sits just under 3/2. I have not proved the tier rule; it is OPEN.

### E1.3 The pruned ladder (COMPUTER-ASSISTED; `raw/ladder.json`, `raw/ladder_14_16.log`)

**Exactness rule.**
- The sieve prints every cell with T_cell ≥ THR, plus every cell it cannot finish in 128 bits.
- Python computes T\* exactly for all of them.
- If the best T\* found is ≥ THR − 2, no unseen cell can beat or tie it, because T\* ≤ T_cell − 2 < THR − 2.
- The starting threshold 7.7d − 14 was always low enough; no decade needed a rerun.
- Decade 16 had 5 overflow cells, all resolved exactly in Python.

The table is in the short version. Next to each T\* champion:

| decade | cell champion (T_cell) | its T\* | T\* champion | gap Δ of T\* champion |
|---|---|---|---|---|
| 8 | 60,983,717 (60) | 55 (tie) | **13,272,845** (59) | 4 |
| 10 | 5,328,275,054 (77) | 71 | **3,097,089,134** (76) | 4 |
| 14 | 62,715,017,180,782 (109) | 102 | **71,693,398,403,512** (105) | 2 |
| 16 | 9,850,069,454,682,037 (137) | **126** | same | 11 |
| 17 (partial) | 14,775,104,182,023,056 (136) | 125 | ≥ 131 at 56,950,096,741,513,141 (136) | 5 |

In decade 8 the T\* value 55 is shared by four cells; 13,272,845 is the least. Both of decade 17's 136-step cells come from 334's fallback list. I did not sweep decade 17 here, so 131 is a lower bound for that decade's T\* record.

**Slopes (d = 6 … 16): T\*_max climbs 8.000 steps per decade, and T_cell,max 8.445.** The free-choice prediction is log(10)/log(4/3) = 8.004. The T\* ladder is the cleaner staircase of the two: it has no 137-type outlier, because a lucky straggler cell usually has a heavy future too, and Δ = 11 at the 137 cell is exactly that.

---

## E2. Anatomy and rationals

### E2.1 Ghost stitching (MEASURED; `raw/E2_anatomy.txt`)

- **The words.** Every champion word, up to its admissible length T_cell − 1, is split into gaps g_i, the zero-runs between consecutive 1s.
- **The champion set:** 12 distinct deep words (T_cell ≥ 61). These are all T\* and cell champions from d = 9 on, plus 334's 137 and 136 cells and 321's deep records.
- **The population:** all **1,482** cells with T_cell ≥ THR from decades 11 … 14. By 334's class–word bijection this is a near-uniform sample of admissible prefixes.
- **The control:** the same population with each word's gaps shuffled.

| statistic | champions | deep population | population, gaps shuffled |
|---|---|---|---|
| gaps counted | 253 | 24,630 | 24,630 |
| 1-density | 0.211 | 0.207 | 0.215 |
| share g = 1 / 2 / 3 / 4 | .158 / .245 / .166 / .123 | .117 / .268 / .185 / .113 | same law |
| mean gap | 3.83 | 3.88 | 3.88 |
| letters inside periodic-ghost stretches (≥ 3 repeats of (100), (1000), (10⁴) … (10⁷), (1001000), (10010000)) | **8.9%** | **12.7%** | 10.6% |
| longest ghost stretch (mean letters) | 6.4 | 7.3 | 6.5 |
| lag-1 gap correlation | **−0.115** | **−0.120** | −0.028 |
| heavy pairs g_i + g_{i+1} ≤ 4 | 14.1% | 14.4% | 18.9% |

**Reading.**
- Champions do **not** surf a ghost. They spend *less* of their length in periodic stretches than typical deep words.
- What every deep word has, champions included, is a one-step compensation: a short gap is followed by a long one. That shows up as a negative correlation that shuffling destroys, and as 25% fewer heavy pairs than the shuffled control. This is exactly 349's "101 needs a 00000 desert after it" rule, now measured as a statistic.
- So the answer to the brief's either-or is the second option: **a renewal-like gap sequence conditioned against heavy clusters.** It is not the B₃,₂ ping-pong of 310, where the relay hands off between two fixed ghosts.
- For example, 334's 137-step cell has gaps 4, 1, 7, 3, 2, 2, 1, 5, 2, 3, 2, 3, 1, 6, 4, 4, 2, 1, 9, 4, 7, 1, 14, 4, 3, 5, 1, 5. Its longest ghost stretch is 14 letters of (1001000), and every one of its six 1-gaps is followed by a gap of at least 5.
- 350's 13,272,845 contains no ghost stretch at all.
- 349's accounting explains why: copying a ghost costs one bit per step, while free choice costs 0.415. The best words are the ones that never commit to a ghost.

### E2.2 Rational offsets: the exact denominator law (PROVED; `raw/E2_rational_theorem.txt`)

**Theorem 2.** Let η = A/B in lowest terms, with B = 2^a 3^b Q and gcd(Q, 6) = 1. Then

  **denominator of (3/2)ᵗη = 2^{a + max(0, t − v₂(A))} · 3^{max(0, b − t)} · Q.**

*Proof.* (3/2)ᵗη = 3ᵗA/(2ᵗB). The odd part of the numerator is coprime to Q and to 2, so nothing cancels except powers of 3 against 3^b, which takes min(t, b) of them, and powers of 2 in A against 2ᵗ, which takes min(t, v₂(A)) of them. ∎

The offset δ_t = (3/2)ᵗη − k_t has the same denominator, because k_t is an integer. Checked exactly on 1,400,000 (η, t) pairs with 0 failures.

**What this means for the brief's dichotomy.**
- (i) **Bounded offset denominator forever is impossible for any η ≠ 0, because v₂(A) is finite.** This is the brief's "parity lock" exactly: the lock lasts as long as 2ᵗ divides A.
- (ii) After the lock breaks, the 2-part of the offset's denominator grows by exactly one each step. Both are PROVED, and simpler than the u_t bookkeeping suggested.
- (iii) **The "≤ ⌊Q/2⌋ + 1 steps" bound is false (PROVED).**
  - Take η = k₀ + 9/19 with k₀ ≡ −9/19 mod 2^N. Then A = 19k₀ + 9 ≡ 0 mod 2^N.
  - For t ≤ N the fractional part of (3/2)ᵗη walks the ghost's offsets 9/19 → 4/19 → 6/19 → 9/19 → …, all below 1/2.
  - So η survives at least N steps, with denominator 19 the whole time. Computed: 9, 17, 27, 33, 45, 50, 57, **65** steps at N = 8, 16, …, 64.
  - The (1000) ghost gives the same with 27/65: 66 steps at N = 64.

**What it does *not* settle.** A bounded-denominator argument cannot rule out an eternal rational, because no rational has a bounded denominator along the tube. And the ghost-locked family shows that rationals with a fixed odd part can live arbitrarily long. **Whether any rational η > 0 is eternal is OPEN.** It is the same question as whether some cell's η\*(k₀) is rational *and* eternal.

### E2.3 The B ≤ 500 census (COMPUTER-ASSISTED; `raw/E2_rational_B500.txt`)

761,083,884 rationals A/B in lowest terms, 1 ≤ B ≤ 500, 1 ≤ η < 10⁴, run exactly.

| steps survived | 0 | 1 | 2 | 3 | 4 | 5 | 10 | 15 | 20 | 25 | 28 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| count | 380,541,942 | 190,277,312 | 95,136,543 | 47,566,860 | 23,782,494 | 11,890,394 | 373,166 | 11,420 | 463 | 14 | **1** |

- **Each step halves the count.** That is a single point's law (a 1/2 chance to land in [0, 1/2) each step), not a cell's (3/4)ᵗ. So the record over 7.6 × 10⁸ points should sit near log₂(7.6 × 10⁸) ≈ 29.5, and it is 28.
- **The champions are rational approximations to deep-cell survivors:**
  - 6871/46 = 149.36957 (28 steps) sits next to 321's cell 149 survivor, 149.3695699 (depth 29);
  - 2509/47 = 53.38298 sits next to cell 53's 53.3829756;
  - 2398017/296 and 3507910/433 sit next to cell 8101's 8101.40877;
  - 61839/184, 78307/233 and 140146/417 are three denominators hitting the same deep cell near 336.0815.
  
  A rational lives exactly as long as it stays inside its cell's shrinking live interval, so the long-lived rationals are those that approximate a long-lived interval well.
- **The integer column (B = 1)** maxes at 14 steps, at η = 8192 = 2¹³: frac((3/2)ᵗ2¹³) = 0 for t ≤ 13. This is the v₂(A) lock in its purest form.
- **B = 2 never survives step 0**, because frac = 1/2 exactly.
- 349's B ≤ 40 result (15 steps at 2838/19) is reproduced by the same engine.

---

## Controls (`raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`)

| Control | Must show | Result |
|---|---|---|
| **C2, critical 3/2 relay** (tube {(3/2)ᵗx} ∈ [0, 1/3] ∪ [2/3, 1]) | the eternal relay points x = ξ(u₀)/4 really are eternal, certified by the same bracket logic | **48 of 48** odd u₀ = 3 … 99 certified inside for every t ≤ 500. ξ is truncated at 1,600 terms with an exact error bound, and each step is checked as a bracket. 0 failures. |
| Ghosts −9/19 = (100)^∞ and −27/65 = (1000)^∞ | x(W) + δ(W) = 0 | δ(100) = 9/19 and δ(1000) = 27/65, so both sums are **exactly 0** |
| Ghost shadows k₀ = x(W) mod 2^N | follow the ghost, then die | (100): T\* = 9, 27, 42, 57 against T_cell = 17, 34, 50, 65 at N = 16, 32, 48, 64. The (100) tail 27/19 = 1.421 is only 0.079 below 3/2, so the future past N tips η\* over about 7 steps early. (1000): T\* = 16, 28, 58, 64. |
| k₀ = 0 | refuse (trivial eternal point, all-zero word) | **refused** with an assertion |
| T\* ≤ T_cell − 2 | 0 violations | **0 in 10⁹ cells** (C engine) and 0 in [1, 2·10⁴) (Python) |
| Brute vs pruned | identical champions | d = 1 … 9: **9 of 9 identical** (T\*_max and least champion) |
| Open vs closed T\* | equal unless exact tie | 0 differences on 2,000 cells and all champions |
| C engine vs Python | identical histograms | identical T\* and gap histograms on [1, 2·10⁴) |
| `blindspot_harness.py --selftest` | pass | **SELFTEST PASSED** |

## Status ledger

| Result | Tag |
|---|---|
| T\*(k₀) ≤ T_cell(k₀) − 2 for all k₀ ≥ 1, sharp | **PROVED** |
| Exact bracket resolver L_t < τ_t < L_t + 3(2/3)^{n−t}; open = closed except on exact ties | **PROVED** |
| Exact T\* ladder for every decade d = 1 … 16; brute-force identical for d ≤ 9 | **COMPUTER-ASSISTED** |
| T\*(9,850,069,454,682,037) = 126; T\*(56,950,096,741,513,141) = 131 | **COMPUTER-ASSISTED** |
| P(T\* > t) = 0.4208·(3/4)ᵗ; c\*/c_open = 0.2713 | **MEASURED** (10⁹ cells) |
| Deep gap law stationary; c\*/c_open = E[(3/4)^Δ] (0.2707 against 0.2714); record lag 4.54 (4.79 observed) | **MEASURED** + **HEURISTIC** model |
| Δ never 12 or 15 in 10⁹ cells; tiered gap law | **MEASURED**; mechanism **OPEN** |
| T\* ladder slope 8.000 steps per decade | **MEASURED** |
| Champions are not ghost surfers; one-step gap compensation (lag-1 correlation −0.12) | **MEASURED** |
| Denominator law for (3/2)ᵗ(A/B); lock length = v₂(A) | **PROVED** |
| No uniform-in-Q bound on rational life (ghost-locked family) | **PROVED** |
| Rationals survive like points, (1/2)ᵗ; records approximate deep-cell survivors | **MEASURED** |
| A rational eternal point | **OPEN** |
| An eternal point above 1 at all | **OPEN** |

## Audit 269 table (Build 380)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | T\* ≤ T_cell − 2; the exact bracket resolver; the rational denominator law and lock length v₂(A); the ghost-locked rationals (all PROVED) |
| **B** (heights and size) | none new. The rational analysis shows where Theorem 2's finiteness lever stops: denominators grow, so there is no pigeonhole. |
| **C** (statistics) | P(T\* > t) = 0.4208(3/4)ᵗ; the stationary gap law and E[(3/4)^Δ] = c\*/c_open; record lag 4.5; gap compensation in champion words; point-like (1/2)ᵗ survival of rationals (MEASURED) |
| **D** (finite window) | the exact T\* ladder for d = 1 … 16; T\* = 126 on the 137 cell; 0 violations in 10⁹ cells; 761 M rationals (COMPUTER-ASSISTED) |
| **Closure axis** | C2: the same bracket certifies 48 true eternal relay points; ghosts sum to 0; k₀ = 0 refused |
| **Empty cell** | **Still empty.** The eternal candidate of every cell in [1, 10¹⁶) dies, at most 126 steps in. It trails the cell depth by a stationary O(1) gap and climbs the same (3/4)ᵗ staircase, 8 steps per decade. Nothing in the T\* data hints at a cell whose candidate escapes. |

## Standing benchmarks after 380

| Benchmark | Before | Now |
|---|---|---|
| Eternal-candidate deaths | 9 record cells (349) | **every cell to 10⁹ (histogram) and the exact champion of every decade to 10¹⁶** |
| Longest-lived eternal candidate | 73 (k₀ = 396,683,704) | **126 (k₀ = 9,850,069,454,682,037)**; ≥ 131 in decade 17 |
| T\* vs T_cell | T\* ≤ T_cell (observed) | **T\* ≤ T_cell − 2 (PROVED), mean gap 5.2 on deep cells, record lag 4.5** |
| Rational record | 15 steps (B ≤ 40) | **28 steps (6871/46, B ≤ 500)**; unbounded at fixed Q via ghost locking (PROVED) |
| Wall break | No | **No** |

## What I'd weld next

- **The tier rule.** Δ skips 12 and 15 across 10⁹ cells. If the reach-back comes in three-letter blocks tied to the (100) tail 27/19, there should be a short exact proof of which Δ can occur. That would also give the stationary law in closed form, and with it c\* = c_open·E[(3/4)^Δ] as an identity rather than a measurement.
- **Decade 17 in full.** A cell from 334's fallback list already has T\* = 131. A full decade-17 sweep is about 11 minutes of sieve walking plus the overflow fallback. It would show whether the T\* ladder keeps its clean 8-per-decade line where the cell ladder dipped.
- **Rational η\*.** The open rational question is exactly "is some η\*(k₀) rational?" For that, τ₀ = 3δ\* would have to be rational. With the denominator law, a rational η\* would force a v₂-lock on the tail sums. That looks like a lever worth trying.
