# Build 436: the spine race to t = 200,000, the spine against the edge word, and digits that roll fair dice

Folder: `spinerace436/`. Read-only deps: `ratbase384/`, `closeddrip392/`, `discrepancy383/`, `reposync411/`, `harness294/`. Nothing in 1–414 was written to.

The spine is k₀ = 1, k_{t+1} = ⌈3k_t/2⌉: 1, 2, 3, 5, 8, 12, 18, 27, 41, … Its parity word is ε = 1011000110100110…, and its constant is K(1) = lim k_t(2/3)ᵗ.

## The short version

1. **Still only 1, 2 and 8.** I ran the spine exactly to t = 200,000, where k_t has 116,994 bits. The only powers of 2 are at t = 0, 1 and 4 (COMPUTER-ASSISTED). The same run certifies **K(1) to 35,217 decimals**, all agreeing with 384's 122.
2. **The near misses follow the 1/t law exactly.** Write d_t = frac(t·log₂(3/2) + log₂K), the log-distance above the last power of 2.
   - The record misses have t·d_t between 0.06 and 1.4 above a power of 2, and between 0.07 and 4 below the next one. That's the signature of an even spread mod 1.
   - The share of t with z_t or more zeros right after the top bit is **log₂(1 + 2^(−z))** to 4–5 digits: 0.58496, 0.32192, 0.08745, 0.00564 vs 0.58496, 0.32193, 0.08746, 0.00562.
   - The best miss above is 18 zeros (t = 140,083), and the best below is 18 ones (t = 28,881). A hit at t = 200,000 would need 116,993 zeros.
   - The expected number of further hits is 3.7·10⁻⁴ after t = 20 and 3·10⁻¹⁸ after t = 100 (HEURISTIC).
3. **K is outside the half tube from step 0, and its word overtakes the edge word at letter 3 (PROVED).** The real gear is δ_t = K(3/2)ᵗ − k_t. It starts at δ₀ = K − 1 = 0.6223 ≥ 1/2. In words, ε = 1011… and the greedy edge g = 1010… first differ at letter 3, where the spine takes the odd step the edge refuses.
4. **No dictionary between the two words.** A sliding-block code from g to ε or from ε to g, with window up to 16 at any offset, predicts nothing on held-out data. ε given a g-window costs 1.000–1.006 bits per letter against a marginal of 1.000, and g given an ε-window is never better than g's own marginal. Lagged correlation stays below 0.006. Finite-window transducers are ruled out to that window; a general one with hidden state isn't (MEASURED).
5. **The surprise: frac(K(3/2)ᵗ) is not uniform. It follows the fair-coin (2/3)-sum law.**
   - δ_t = ½ Σ_{s≥t} ε_s (2/3)^(s+1−t) (PROVED, 384's telescoping), so δ's distribution is fixed by the word's statistics.
   - The word looks like fair coins: pairs 0.2500 ± 0.0013, lags ≤ 0.004. So δ has the tent-shaped coin-sum law: 0.032, 0.073, 0.105, 0.134, 0.156, 0.157, 0.134, 0.105, 0.073, 0.030 in tenths, against Monte Carlo 0.032, 0.074, 0.106, 0.132, 0.156, 0.156, 0.133, 0.106, 0.073, 0.032.
   - A random ξ gives a flat histogram (χ² 8.6 on 9 dof), while the spine's is χ² 303 (C4).
   - **The spine's constant is the one real number whose (3/2)-powers ride the coin-sum law instead of the uniform one** (MEASURED).
6. **The half-tube visits last like half-tube survivors: tail ratio 0.757 ≈ 3/4.**
   - Inside the half tube, δ < 1/3 forces an even step and the orbit stays. Only δ ∈ [1/3, 1/2) can exit (PROVED).
   - The parity at a given δ obeys the exact Bayes reversal of the coin-sum law: **P(ε_t = 1 | δ_t = x) = ρ(1.5x − ½)/(ρ(1.5x − ½) + ρ(1.5x))**. It matches every bin to 0.003: 0.1663 vs 0.1689, 0.3851 vs 0.3857, 0.6136 vs 0.6139, 0.8342 vs 0.8371.
   - That is the same look-ahead law as Build 435's kick, and here it's exact for a coin-driven gear. So it's PROVED for the coin model and MEASURED on the spine.
7. **Digits roll fair dice.** Across 7.69 million internal base-3/2 digits of 2ⁿ (n ≤ 3000):
   - the 0/1/2 shares are 0.33331 / 0.33356 / 0.33313;
   - all nine adjacent pairs are within 0.4% of 1/9;
   - the lag-1..5 correlations are inside 2 sd.
   Along the spine values, the digits read top-down are 2, ε₀, ε₁, …, ε_{t−1} (all 3001 checked). So their law is the parity word's: fair 0/1 with no pair bias (MEASURED).

Checks: `scripts/verify436.py` → 13/13 (`raw/verify.txt`). Harness selftest passed. Lethal controls C1–C4 all passed (`raw/CTRL.txt`).

---

## P0. The race (`scripts/p0_436.py`, `raw/P0.txt`, `raw/K1_digits.txt`, `raw/spine_word.txt`)

**Method.** Exact recursion k ↦ (3k + 1)/2 (odd) or 3k/2 (even), in 2 s. A hit at t needs k_t = 2ⁿ, i.e. all n_t ≈ 0.585t bits after the top one are zero.

**Near misses above a power of 2** (z = zeros after the top bit, d = frac(t·log₂1.5 + log₂K)):

| t | 33 | 339 | 13,280 | 60,748 | 140,083 |
|---|---|---|---|---|---|
| z | 9 | 12 | 15 | 17 | 18 |
| d | 1.78·10⁻³ | 3.02·10⁻⁴ | 2.40·10⁻⁵ | 8.21·10⁻⁶ | 2.92·10⁻⁶ |
| t·d | 0.059 | 0.102 | 0.318 | 0.499 | 0.409 |

**Near misses below the next power** (o = ones after the top bit): records at t = 286 (8), 645 (9), 5,965 (10), 9,955 (11), 11,285 (12), 12,615 (14), **28,881 (18, t·d = 0.066)**.

**Why this is the whole story.**
- The leading bits of k_t are those of K(3/2)ᵗ.
- The log-position t·log₂(3/2) + log₂K mod 1 is a rotation by an irrational step, so it spreads evenly. The measured P(z ≥ j) = log₂(1 + 2^(−j)) to 4–5 digits confirms it.
- An even spread puts the best miss by time T at about 1/T, which is what the t·d column shows.
- A hit needs d < log₂(1 + 2^(−n_t)) ≈ (2/3)ᵗ/(K ln 2): a target shrinking geometrically against a closest approach shrinking like 1/t.
- The expected number of hits after t = T is Σ (2/3)ᵗ/K, which is 0.16 after 5, 0.021 after 10, 3.7·10⁻⁴ after 20 and 3·10⁻¹⁸ after 100.

So 1, 2, 8 used up all the luck in the first five steps (COMPUTER-ASSISTED to 200,000; "never again" HEURISTIC).

**K(1) = 1.622270502884767315956950982899324113066105562313037432185443…** to 35,217 certified decimals, from the bracket [k_T(2/3)^T, (k_T + 1)(2/3)^T] at T = 200,000. C1 rebuilds k_t at t = 1,000, 50,000 and 150,000 from those digits alone.

## E1. The spine against the half-tube edge (`scripts/e1_436.py`, `raw/E1.txt`, `raw/greedy_word.txt`)

g is the greedy expansion of 3/2 in powers of 2/3 (430's convention), computed exactly to 200,000 letters. Its remainders stay in [0, 3/2) at every step (C2), and its 1-density is 0.199.

### E1.1 Where K exits (PROVED)
- Real gear: δ₀ = K − 1 = 0.62227 ≥ 1/2, so K is outside the half tube [0, 1/2) before the first step.
- Word: ε = 101**1**000110…, g = 101**0**000010…, first difference at letter 3.
- The allowed band is exact: k_t even needs δ_t < 2/3, and k_t odd needs δ_t ≥ 1/3, because δ_(t+1) = 1.5δ_t − ε_t/2 must stay in [0, 1). There were 0 violations in 199,860 steps.

### E1.2 The real gear's law (MEASURED)

| tenth of [0, 1) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| spine δ_t | .0319 | .0732 | .1051 | .1339 | .1559 | .1574 | .1338 | .1053 | .0732 | .0303 |
| coin-sum law (Monte Carlo) | .0318 | .0742 | .1057 | .1324 | .1559 | .1562 | .1329 | .1057 | .0734 | .0318 |
| uniform | .1 | .1 | .1 | .1 | .1 | .1 | .1 | .1 | .1 | .1 |

Half of all steps are in the half tube (0.50001), as symmetry says they should be. But the gear spends its time near the middle, not spread evenly.

### E1.3 Half-tube stays (PROVED mechanism, MEASURED rates)

| r | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 16 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| P(stay ≥ r) | 1 | 0.497 | 0.315 | 0.280 | 0.138 | 0.076 | 0.026 | 0.0081 | 0.0028 |

- The tail ratio over r = 6..20 is **0.757**. That's the 3/4 survival of the half tube itself, not the 1/2 of a fair coin.
- Inside, δ < 1/3 forces ε = 0 (an even step), and then δ′ = 1.5δ < 1/2: stay. That's 49.75% of inside steps.
- From δ ∈ [1/3, 1/2), the orbit stays iff ε = 1. That happens 30% of the time there, exactly as the reversal formula below predicts (0.3021 vs 0.3034).
- Long stays drift into the forced zone, which is why their decay settles at 3/4.
- The longest stay to t = 200,000 is 35 steps.

### E1.4 The reversal law (PROVED for a coin-driven gear; MEASURED on the spine)

**The derivation.** δ_t = ε_t/3 + (2/3)·δ_(t+1). If ε_t is a fair coin independent of δ_(t+1) ~ ρ, Bayes gives

  **P(ε_t = 1 | δ_t = x) = ρ(1.5x − ½) / (ρ(1.5x − ½) + ρ(1.5x)).**

| δ bin | [0, 1/3) | [1/3, 0.4) | [0.4, 0.5) | [0.5, 0.6) | [0.6, 2/3) | [2/3, 1) |
|---|---|---|---|---|---|---|
| measured P(ε = 1) | 0 | 0.1663 | 0.3851 | 0.6136 | 0.8342 | 1 |
| reversal formula | 0 | 0.1689 | 0.3857 | 0.6139 | 0.8371 | 1 |

**This is Build 435's look-ahead law, derived.** Here it is exact because the next coin is independent of the future gear. On the B₅ relay it was a good fit but not exact, because the B₅ kicks aren't independent of the future.

### E1.5 No dictionary (MEASURED)

I trained on the first 100,000 letters and scored on the last 100,000 (bits per letter):

| window w | ε given g-window | ε given its own past | g given ε-window | g given its own past | g marginal |
|---|---|---|---|---|---|
| 4 | 1.0000 | 1.0000 | 0.7201 | 0.6167 | 0.7201 |
| 8 | 1.0001 | 1.0019 | 0.7211 | 0.5865 | 0.7201 |
| 12 | 1.0010 | 1.0273 | 0.7458 | 0.5874 | 0.7201 |
| 16 | 1.0063 | 1.0734 | 0.8925 | 0.5952 | 0.7201 |

(Costs above the marginal at large w are overfitting on sparse contexts.)

- **Neither word predicts the other through any window ≤ 16 at any offset.** g has its own structure: its past predicts it at 0.59 bits, the greedy rule's footprint. ε has none: it's a fair coin to every test here.
- The largest lagged correlation over |s| ≤ 50 is 0.0058, against a single-lag 2 sd of 0.0045 and 101 lags tried.
- **There is no finite-window transducer between the edge word and the spine word**, out to w = 16 (MEASURED). A transducer with unbounded state isn't excluded.

## E2. Digits (`scripts/e2_436.py`, `raw/E2.txt`)

**Spine values.** Every k_t for t ≤ 3000 has digits, read from the top, of 2, ε₀, ε₁, …, ε_{t−1}: its own birth certificate (384 PROVED it; 3001/3001 here). So the spine's digit law is the parity word's:
- shares 0/1 = 0.50064/0.49937 over 200,000 letters;
- pairs 00/01/10/11 = 0.24997/0.25066/0.25067/0.24870;
- lag correlations s = 1..10 all within ±0.004 (2 sd 0.0045).

**Powers of 2, n = 1..3000 (7,690,285 internal digits):**

| pair share × 9 | next 0 | next 1 | next 2 |
|---|---|---|---|
| 0 | 1.0006 | 1.0005 | 0.9999 |
| 1 | 1.0000 | 0.9980 | 1.0034 |
| 2 | 1.0004 | 1.0012 | 0.9960 |

- Digit shares are 0.33331 / 0.33356 / 0.33313, within 1.4 sd of 1/3.
- The lag-1, 2, 3 and 5 correlations of digit values are −0.0006, −0.0003, −0.0006 and +0.0003, all inside 2 sd (0.0007).
- The per-power share of 2s has sd 0.0120 against 0.0110 for fair dice.
- The fewest 2s relative to length come at small n (0.216 at n = 58), which is just a short number being lucky.

**2ⁿ's base-3/2 digits are fair three-sided dice, pairs included** (MEASURED).

## Lethal controls (`scripts/ctrl436.py`, `raw/CTRL.txt`: ALL PASS)

| control | what would kill it | result |
|---|---|---|
| C1 | recursion and K disagree | k_t at t = 1,000, 50,000, 150,000 rebuilt from K's 35,217 digits: bracket pinned, 3/3 equal |
| C2 | wrong edge word | greedy remainders in [0, 3/2) for t = 1..199,999 (0 violations); prefix equals 430's g |
| C3 | wrong digit routine | 2ⁿ rebuilt from its digits with integer steps, n ≤ 400: 400/400 |
| C4 | tent law an artefact | random ξ: flat (χ² 8.6); spine δ: χ² 303; planted near miss: z counts 12 zeros correctly |

## Claim ledger

| claim | tag |
|---|---|
| No powers of 2 on the spine except 1, 2, 8 for t ≤ 200,000 | COMPUTER-ASSISTED |
| Expected further hits ~ Σ(2/3)ᵗ/K (3.7·10⁻⁴ after t = 20) | HEURISTIC |
| P(z ≥ j) = log₂(1 + 2^(−j)); record misses t·d = O(1) | MEASURED |
| K(1) to 35,217 decimals | COMPUTER-ASSISTED (exact bracket) |
| K outside the half tube from δ₀ = 0.622; word exceeds g at letter 3 | PROVED |
| Allowed band (even: δ < 2/3; odd: δ ≥ 1/3) | PROVED |
| frac(K(3/2)ᵗ) follows the coin-sum law, not uniform | MEASURED |
| Half-tube stays decay at 0.757 ≈ 3/4 | MEASURED (mechanism PROVED) |
| Reversal law P(ε = 1 \| δ) | PROVED for a coin-driven gear; MEASURED on the spine to 0.003 |
| No sliding-block code between ε and g (w ≤ 16) | MEASURED |
| Base-3/2 digits of 2ⁿ: fair, pairwise independent | MEASURED |

## What I'd weld next

1. **Is the tent law forced?** If ε is "random enough", δ must follow the coin-sum law. The converse would be a real statement: any orbit of the ⌈3k/2⌉ gear whose δ is uniform must have a biased parity word. That's checkable on other seeds k₀.
2. **The reversal law as a universal tool.** It explained 435's B₅ centre bias approximately and the spine exactly. The difference measures how much the kick "knows" about the future, so it's a dependence meter for every relay.
3. **Race other spines.** Seeds k₀ = 3, 5, 7 have their own constants K(k₀). Run the same power-of-2 race and see whether any of them gets lucky after step 5.

## Files

| file | what |
|---|---|
| `scripts/p0_436.py` | exact spine to 200,000; hits, near-miss records, z law, K certification, parity word |
| `scripts/e1_436.py` | edge word g, real-gear law, half-tube stays, reversal law, transducer tests |
| `scripts/e2_436.py` | digit statistics along spine values and powers of 2 |
| `scripts/ctrl436.py`, `scripts/verify436.py` | controls; live re-check |
| `raw/P0.txt`, `raw/K1_digits.txt`, `raw/spine_word.txt`, `raw/greedy_word.txt`, `raw/E1.txt`, `raw/E2.txt`, `raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`, `raw/verify.txt` | outputs |
