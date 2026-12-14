# Build 378: full degree for every t and every odd multiplier, and how 3x+1 swallows its carry waves

Folder: `waveabsorb378/` (`scripts/`, `raw/`, this file).

**Synced from disk:** `skewcarry348/build348.md`, `skewadic347/build347.md`, `walshcoin305/build305.md` and `harness294/MASTER_BRIEF_278_376.md` (the newest brief).
- From 348: the top-monomial criterion (the coefficient of b₀⋯b_{t−1} in ε_t is N_t mod 2), the degree table to t = 24, the open question, and the wave-death numbers (51% / 0.7%).
- From 347: the flip lemma.

**Scripts**

| File | What it does |
|---|---|
| `degree378.py` | N_t by direct truth tables (t ≤ 20), F_t by exact progression counting (t ≤ 240), periods, and the m = 3 closed form. |
| `merge378.py`, `merge378deep.py` | Universal polynomial merges: the exact 2-adic measure μ_r(m, u) for r ≤ 20 (u = 0…4) and r ≤ 26 (u = 0). |
| `wave378.py` | The coalescence census: high, bottom and locked merges on 3x+1, 5x+1 and 7x+1, for dense and sparse seeds, at B = 16…256 bits, with 10,000 seeds per row. |
| `ctrl378.py` | Degree parity and wave death on the eight control maps. |

**Raw:** `P0.txt`, `E1_census.txt`, `E2.txt`, `E2_deep.txt`, `CTRL.txt`, `CTRL_harness_selftest.txt`.

**Words.**
- T_m(x) = x/2 for even x and (mx + 1)/2 for odd x, with m odd. So m = 3 is 3x+1, m = 5 is 5x+1, and m = 1 is the ceiling halving wire ⌈x/2⌉.
- ε_t(x) = T_m^t(x) mod 2 is the t-th skew digit.
- N_t = #{0 ≤ x < 2ᵗ : T_m^t(x) odd}. By 348, deg ε_t = t ⟺ N_t is odd.

---

## The short version

1. **348's open puzzle is closed: deg ε_t = t for every t ≥ 2 and every odd m, and also at t = 1 exactly when m ≡ 1 mod 4 (PROVED).**
   - Your reduction N_t ≡ F_t (mod 2) is correct. Here F_t counts the u < 2^(t−1) for which ⌊(mu + (m+1)/2)/2^(t−1)⌋ is odd.
   - Your hand count for m = 3 is correct too.
   - The proof for *all* m is one more line. The pairing u ↔ 2^(t−1) − 1 − u sends y to m·2^(t−1) + 1 − y. Every pair has quotients of equal parity, except the single pair whose remainders are 0 and 1. So F_t is odd.
   - **So the top monomial never blinks off, for any odd m.** The blinking you expected at m ≥ 7 doesn't exist. I checked 22 multipliers up to 127 and t ≤ 240, and N_t ≡ F_t (mod 2) held in all 160 direct truth-table checks (t ≤ 20, m ≤ 15).
   - 348's question asked for an involution with one fixed point. What turned up is an involution with **one odd pair**.

2. **Wave tails, settled (PROVED).**
   - The wave ε(x) ⊕ ε(y) is eventually 0^∞ ⟺ the two orbits merge (T^s x = T^s y for some s). That holds on any of these maps, because the chart is one-to-one on ℤ₂.
   - On 3x+1, if x reaches {1, 2}, then y reaches {1, 2} ⟺ the wave tail is 0^∞ or 1^∞. 1^∞ means the two orbits are locked out of phase on 1 ↔ 2.

3. **3x+1 swallows perturbations at altitude, and more so the bigger the number (MEASURED).** Add 1 to a random B-bit x:

   | B | 16 | 32 | 64 | 128 | 256 |
   |---|---|---|---|---|---|
   | high merge (above 2) | 45.8% | 53.4% | 61.0% | 67.8% | **74.3%** |
   | median lag | 5 | 6 | 8 | 10 | 15 |

   The rest splits evenly: merging at the bottom (12.7% at 256 bits) and locking out of phase (13.0%). **Bottom and lock come out equal at every size.** Once two orbits reach the 1 ↔ 2 cycle unmerged, their phase is a fair coin.

   **5x+1 merges 0.8–0.9% of the time at every size, and 7x+1 about 11%.** Their merges all happen in the first ~20 steps, and after that the orbits run off.

4. **Universal merges: 3x+1 absorbs 42% of all 2-adic perturbations by +1 within 26 steps, identically in n (COMPUTER-ASSISTED).** A class y mod 2ʳ merges universally when T^r(2ʳn + y + m^u) = T^r(2ʳn + y) as polynomials in n. The exact measures at r = 26 (u = 0):
   - **3x+1: 0.42092**, still climbing like a power law in r;
   - **5x+1: 0.00528**;
   - **7x+1: 0.10785**, saturating.

   Larger perturbations 3^u are absorbed less often: 40%, 17%, 10%, 5.5% and 2.3% at r = 20 for u = 0…4. The smallest identities are T³(8n + 4) = T³(8n + 5) = 3n + 2 on 3x+1, T¹¹(2048n + 909) = T¹¹(2048n + 910) = 625n + 278 on 5x+1, and T⁴(16n + 8) = T⁴(16n + 9) = 7n + 4 on 7x+1.

5. **Degree still can't tell 3 from 5; absorption can.** Every odd m has full degree, including m = 1, the plain ceiling wire. But in the carry-wave picture, 3x+1 merges about 100 times as often as 5x+1, both 2-adically (0.42 against 0.0053) and on real integers.

---

## P0. The top monomial for every t and every odd m

### P0.1 The reduction (PROVED; it is your argument, checked)

Split 0 ≤ x < 2ᵗ by its lowest bit.
- **Even x = 2u.** T_m(2u) = u, so these x contribute exactly N_{t−1}.
- **Odd x = 2u + 1.** T_m(x) = y(u) = mu + c, with c = (m + 1)/2. Write L = 2^(t−1) and y = qL + r with 0 ≤ r < L.
  - The template lemma gives T_m^(t−1)(r + qL) = T_m^(t−1)(r) + q·m^(U_{t−1}(r)). With m odd, the parity flips exactly when q is odd.
  - As u runs over [0, L), r runs over [0, L) bijectively, because m is odd.
  - So modulo 2 these x contribute N_{t−1} + F_t, where F_t = #{u < L : q(u) odd}.
- **Adding the two halves:** N_t ≡ 2N_{t−1} + F_t ≡ **F_t (mod 2)**.

### P0.2 The pairing theorem (PROVED)

**Theorem.** For every odd m ≥ 1 and every t ≥ 2, F_t is odd. Hence N_t is odd and deg ε_t = t.

*Proof.*
- Since t ≥ 2, L = 2^(t−1) is even, so u ↔ L − 1 − u pairs up [0, L) with no fixed point.
- **The pair sum is constant:** y(u) + y(L − 1 − u) = m(L − 1) + 2c = mL + 1.
- **Generic pairs match in parity.** Let y = qL + r.
  - If 2 ≤ r ≤ L − 1, then mL + 1 − y = (m − q − 1)L + (L + 1 − r), with L + 1 − r ∈ [2, L − 1].
  - So the partner's quotient is m − q − 1, which has the same parity as q, because m − 1 is even.
  - Such a pair adds 0 or 2 to F_t.
- **One pair is mismatched.**
  - If r = 0, the partner is (m − q)L + 1, with quotient m − q, which has the opposite parity to q.
  - If r = 1, the partner is (m − q)L, again with the opposite parity.
  - Because y mod L is a bijection of u, exactly one u has r = 0 and exactly one has r = 1. They are each other's partners.
- **So exactly one pair adds 1, and F_t is odd.** ∎

**t = 1.** N₁ = [T_m(1) is odd] = [(m + 1)/2 is odd], so deg ε₁ = 1 ⟺ m ≡ 1 (mod 4). That is why 3x+1 starts at t = 2 and 5x+1 at t = 1.

**The two involutions side by side.** On the 3/2⁺ ring (348), the complement pairs the 2ᵗ inputs with no mismatched pair, so the top coefficient is 0 and the degree is t − 1. On T_m the pairing lives one level down, on the odd half, and has exactly one mismatched pair, so the top coefficient is 1. Same shape, opposite answer.

### P0.3 Checks (COMPUTER-ASSISTED; `raw/P0.txt`)

- **Direct truth tables for t = 1…20 and m ∈ {1, 3, 5, 7, 9, 11, 13, 15}.** N_t mod 2 matches F_t mod 2 in **160 of 160** cases. N_t is odd at every t ≥ 2. At t = 1 it is odd exactly for m ≡ 1 mod 4.
- **F_t mod 2 for t ≤ 240 and 22 multipliers** (1 … 33, 63, 65, 127). It is 1 at every t ≥ 2 in every case, a period of 1. The periods ord_m(2) that the brief expected (2, 4, 3, 6, 10, …) never show up.
- **The m = 3 closed form.** F_t = ⌊(2^(t−1) + 1)/3⌋ for odd t and ⌊(2^(t−1) + 2)/3⌋ for even t, for 2 ≤ t < 200. That's the sequence 1, 1, 3, 5, 11, 21, 43, 85, …, all odd, exactly your count of z ≡ 2 mod 3 in [2^(t−1), 2ᵗ).
- **m = 5:** F_t = 1, 1, 1, 3, 7, 13, 25, 51, 103, 205, …, odd from t = 1.

**What this means.** Full F₂ degree is universal across the whole (mx + 1)/2 family, including m = 1, which has no multiplication at all. So 348's lesson is now a theorem: degree is a property of the halving-with-rounding, not of the multiplier.

---

## E1. Carry waves: tails and coalescence

### E1.1 The tail equivalence (PROVED)

Let w_t = ε_t(x) ⊕ ε_t(y).
- **0^∞ ⟺ merge.** If T^s x = T^s y, every later digit agrees. Conversely, if the digits agree from s on, then T^s x and T^s y have the same skew string. The chart is a bijection of ℤ₂ (347), so the two are equal. This holds for every T_m.
- **1^∞ on 3x+1.**
  - Define c on ℤ₂ by "T(c(z)) is the complement of T(z)". Complementing commutes with the shift, so c commutes with the map.
  - Also c(1) = 2, since 1 ↦ 1010… and 2 ↦ 0101….
  - So if x reaches {1, 2} and the wave tail is 1^∞, then y's orbit is c of x's orbit, and it lands on c(1) = 2 or c(2) = 1.
  - Conversely, two orbits on the cycle 1 ↔ 2 either coincide or alternate opposite, which gives 0^∞ or 1^∞.
  - **Statement:** given that x reaches {1, 2}, y reaches {1, 2} ⟺ the wave tail is 0^∞ or 1^∞.

**Where a merge can happen (PROVED).** T_m(a) = T_m(b) with a ≠ b needs a = 2v even and b = (2v − 1)/m odd. So every merge value v is ≡ (m + 1)/2 mod m. Just before merging, the even orbit is exactly m times the odd one, plus 1: a = m·b + 1.

### E1.2 The census (MEASURED; `raw/E1_census.txt`)

Setup: 10,000 seeds per row, y = x + 2ᵏ.
- *Dense* seeds are uniform B-bit numbers. *Sparse* seeds have the top bit plus 7 random 1-bits.
- **HIGH** means the first common value is above 2.
- **BOTTOM** means the orbits meet first at 1 or 2.
- **LOCK** means both reach {1, 2} out of phase.
- **Caps:** 12B steps for 3x+1, and 6B for 5x+1 and 7x+1, beyond which the orbits are OPEN.

**3x+1, dense seeds:**

| B | k | HIGH | median lag (s − k) | BOTTOM | LOCK |
|---|---|---|---|---|---|
| 16 | 0 | 45.8% | 5 | 27.2% | 26.9% |
| 32 | 0 | 53.4% | 6 | 23.8% | 22.7% |
| 64 | 0 | 61.0% | 8 | 19.5% | 19.6% |
| 128 | 0 | 67.8% | 10 | 16.6% | 15.6% |
| 256 | 0 | **74.3%** | 15 | 12.7% | 13.0% |
| 16 | 8 | 11.1% | 25 | 42.4% | 46.4% |
| 64 | 8 | 36.3% | 72 | 31.7% | 32.0% |
| 256 | 8 | **59.8%** | 165 | 19.8% | 20.4% |

**Three readings.**
- **High-altitude coalescence grows with size.** The non-merged share 1 − HIGH falls 0.54 → 0.47 → 0.39 → 0.32 → 0.26, about ×0.82 per doubling of B, roughly B^(−0.28). If that trend holds, a perturbation of a large number is absorbed with probability tending to 1 (HEURISTIC extrapolation). The reason is time: a B-bit orbit takes about 4.8B steps to come down, and every step is another chance to merge.
- **BOTTOM = LOCK, at every B and k, to within sampling noise.** Two unmerged orbits arriving at 1 ↔ 2 pick their relative phase like a fair coin.
- **A perturbation in bit k pays about k steps first.** T^k(x + 2ᵏ) = T^k(x) + 3^(U_k) by the flip lemma, so the wave can't die before step k + 1. The median lags at k = 8 (25 to 165 steps) are dominated by waiting for a merge window after that.

**Sparse seeds** behave differently at k = 0, because their low bits are mostly 0. HIGH is 49% at 16 bits but only 34% at 256 bits, with median lag 273. The long run of zeros at the bottom delays the meeting.

**5x+1 and 7x+1:**

| map | dense, k = 0, B = 16 … 256 | dense, k = 8 | median lag |
|---|---|---|---|
| 5x+1 | 0.77%, 0.92%, 0.89%, 0.89%, 0.80% | 0.07–0.15% | about 20 |
| 7x+1 | 11.1%, 10.8%, 11.3%, 10.9%, 10.7% | 0.05–0.10% | 4 |

These rates are flat in B. Every merge happens in the first few dozen steps, at the 2-adic level (E2), and never later: the orbits grow, and nothing pulls them back together.

---

## E2. Universal polynomial merges (COMPUTER-ASSISTED; `raw/E2.txt`, `raw/E2_deep.txt`)

**The criterion (PROVED).** By the template lemma, T^r(2ʳn + z) = m^(U_r(z))·n + T^r(z) for every integer z ≥ 0, even when z ≥ 2ʳ. So T^r(2ʳn + y + d) ≡ T^r(2ʳn + y) identically in n ⟺ T^r(y) = T^r(y + d) and U_r(y) = U_r(y + d). A merge at depth r persists at every deeper r, so μ_r (the fraction of y mod 2ʳ that has merged) only grows.

**The measures, d = m^u:**

| m | u = 0 | u = 1 | u = 2 | u = 3 | u = 4 |
|---|---|---|---|---|---|
| 3 (r = 20) | **0.4021** | 0.1672 | 0.1030 | 0.0548 | 0.0226 |
| 5 (r = 20) | 0.0038 | 0.0121 | 0.0018 | 0.0002 | 0.0000 |
| 7 (r = 20) | 0.1068 | 0.0096 | 0.0003 | 0.0000 | 0.0000 |

**The deep tail at u = 0, r = 20 … 26:**
- **3x+1:** 0.40211, 0.40566, 0.40902, 0.41220, 0.41524, 0.41814, **0.42092**. The increments go 0.00355 → 0.00278 and fall like r^(−1.15). Extrapolating that fit gives a limit near 0.9, so full absorption (μ_∞ = 1) is consistent with the data, but I can't distinguish 0.9 from 1 here (HEURISTIC).
- **5x+1:** 0.00383 → **0.00528**, creeping up by about 0.0002 per level.
- **7x+1:** 0.10679 → **0.10785**, increments shrinking about ×0.85 per level, so it saturates near 0.108.

**The first identities at each depth:**

| m | u | first depth | identity |
|---|---|---|---|
| 3 | 0 | 3 | T³(8n + 4) = T³(8n + 5) = 3n + 2 |
| 3 | 1 | 6 | T⁶(64n + 10) = T⁶(64n + 13) = 9n + 2 |
| 3 | 2 | 7 | T⁷(128n + 104) = T⁷(128n + 113) = 9n + 8 |
| 5 | 0 | 11 | T¹¹(2048n + 909) = T¹¹(2048n + 910) = 625n + 278 |
| 5 | 1 | 8 | T⁸(256n + 230) = T⁸(256n + 235) = 25n + 23 |
| 7 | 0 | 4 | T⁴(16n + 8) = T⁴(16n + 9) = 7n + 4 |

**Your question, answered.** Yes: 3x+1 absorbs a positive 2-adic measure of +3^u perturbations at every scale, identically in n. That measure is 40% for +1 at r = 20 and still rising. 5x+1 absorbs almost nothing, 0.4–0.5%, and 7x+1 sits in between at about 11% and then stops.

The census and the 2-adic measure agree at the small end: 5x+1 merges 0.8% on real seeds and 7x+1 about 11%. On 3x+1 the real-seed HIGH rate (74% at 256 bits) runs ahead of μ₂₆ = 0.42. That's because a 256-bit orbit lives for about 1,200 steps, far deeper than r = 26.

**Value merges with different slopes are rare accidents.** At r = 20 there are 19 to 27 classes per u on 3x+1 where T^r(y) = T^r(y + d) for the smallest representative but U_r differs. Those identities fail for every other n, so they are not universal.

---

## Controls (`raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`)

Columns: N_t mod 2 for t = 1…16, and waves dead within 64 steps (x < 2¹⁶, y = x + 1).

| control | expected | N_t mod 2 | waves dead |
|---|---|---|---|
| C1 4/2 (x ↦ 2x) | degree 0, no merging | 0000000000000000 | **0%** |
| floor wire ⌊x/2⌋ | degree 1, 100% death | 0000000000000000 (ε_t = b_t) | **100%** |
| ceiling wire ⌈x/2⌉ (m = 1) | degree t | 1111111111111111 | 65,535 of 65,536 (x = 0: 0 and 1 are both fixed) |
| 3/2⁺ ⌈3x/2⌉ | degree t − 1, 0% death | 0000000000000000 | **0%** (one-to-one) |
| 3x+1 | degree t (t ≥ 2) | 0111111111111111 | **50.77%** (348: 51%) |
| 5x+1 | degree t | 1111111111111111 | **0.69%** (348: 0.7%) |
| 7x+1 | degree t (t ≥ 2), no blinking | 0111111111111111 | 10.79% |
| 9x+1 | degree t, no blinking | 1111111111111111 | 0.22% |
| `blindspot_harness.py --selftest` | pass | | **SELFTEST PASSED** |

---

## Status ledger

| Result | Tag |
|---|---|
| N_t ≡ F_t (mod 2) for every odd m and t ≥ 1 | **PROVED** |
| F_t odd for every odd m and t ≥ 2 (pairing with one mismatched pair) | **PROVED** |
| deg ε_t = t for all t ≥ 2 on every T_m; at t = 1 iff m ≡ 1 mod 4 | **PROVED** |
| No blinking of the top monomial for any odd m | **PROVED**; checked for 22 multipliers to t = 240 |
| m = 3 closed form of F_t | **PROVED** (your count), checked t < 200 |
| Wave tail 0^∞ ⟺ merge; given x reaches {1, 2}: y does ⟺ tail ∈ {0^∞, 1^∞} | **PROVED** |
| Merge points: a = 2v, b = (2v − 1)/m, v ≡ (m + 1)/2 mod m, a = mb + 1 | **PROVED** |
| 3x+1 HIGH merge share 45.8% → 74.3% for B = 16 → 256; BOTTOM = LOCK | **MEASURED** |
| 5x+1 ≈ 0.8–0.9%, 7x+1 ≈ 11%, flat in B | **MEASURED** |
| Universal-merge criterion (equal T^r and equal U_r) | **PROVED** |
| μ₂₆(3, 0) = 0.42092, μ₂₆(5, 0) = 0.00528, μ₂₆(7, 0) = 0.10785 | **COMPUTER-ASSISTED** |
| μ_∞(3, 0) near 0.9 or 1 | **HEURISTIC** |
| Whether every pair x, x + 1 on 3x+1 eventually merges or locks | **OPEN** (it contains the whole 3x+1 question) |

## Audit 269 table (Build 378)

| Bucket | What landed there |
|---|---|
| **A** (local / meta) | The all-t, all-m degree theorem by pairing; the wave-tail equivalence; the merge-point form a = mb + 1; the universal-merge criterion (PROVED). |
| **B** (heights and size) | none new |
| **C** (statistics) | Coalescence census: HIGH share rising with B on 3x+1, BOTTOM = LOCK coin, flat sub-1% merging on 5x+1 (MEASURED). |
| **D** (finite window) | Exact 2-adic merge measures to r = 26; first identities per (m, u) (COMPUTER-ASSISTED). |
| **Closure axis** | 4/2 degree 0, floor wire degree 1 with full death, ceiling wire full degree, 3/2⁺ degree t − 1 with no death. |
| **Empty cell** | **Still empty.** Degree is now proved blind to the multiplier. Absorption separates 3 from 5 sharply (42% against 0.5% 2-adically), but "every perturbation is eventually absorbed or locked" is the 3x+1 question in another form. |

## Standing benchmarks after 378

| Benchmark | Before | Now |
|---|---|---|
| F₂ degree of skew digits | t on 3x+1 / 5x+1, checked to t = 24 (348) | **PROVED for all t ≥ 2 and every odd m** |
| Wave death | 51% (3x+1) / 0.7% (5x+1) at x < 2¹⁶ | HIGH merges **74%** at 256 bits on 3x+1; 5x+1 flat at < 1% |
| 2-adic absorption of +1 | — | **μ₂₆ = 0.421 (3x+1), 0.0053 (5x+1), 0.108 (7x+1)** |
| Wall break | No | **No** |

## What I'd weld next

- **The absorption limit.** Push μ_r(3, 0) with a tree walk rather than full arrays. A class that has merged needs no more refinement, so only the live ~58% has to be followed. That reaches r ≈ 40 cheaply and should settle whether μ_∞ = 1.
- **The ratio walk.** Before a merge the even orbit is exactly m·(odd orbit) + 1. Track the exact integer x_t − m·y_t along unmerged pairs. On 3x+1 it should hit 1 often, and on 5x+1 almost never. That would turn the 42% against 0.5% contrast into a statement about one integer sequence.
- **The phase coin.** BOTTOM = LOCK to within noise at every size. The phase is the parity of the difference in stopping times between x and x + 2ᵏ, so this is a clean claim about stopping-time parity worth testing on its own.
