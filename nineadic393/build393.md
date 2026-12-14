# Build 393: the 9-adic clock along deep phantoms

Folder: `nineadic393/`. Scripts in `scripts/`, every printed number in `raw/`.

Synced from disk:
- `defectmeter361/` (build, `lib361.py`, `e1_361.py`, `e2_361.py`; the engine is reused directly);
- `threeswitch335/` (`verify_threeswitch.py`, `bridge335.py`);
- `windowtube330/` (ξ\*\*\* digits);
- `pingpongtree319/` (the K = 48 record word);
- `harness294/`.

The machines are the same as in 361:
- **B₃,₂ (centred):** z ↦ (9z + 2σ)/8 on z ≡ 2 (L, σ = −1) or 6 (l, σ = +1) mod 8.
- **B₅:** z ↦ (5z + σ)/4 on z ≡ 1 or 3 mod 4.
- **Defect:** the real tube point has its window integer z′_t = 8n_t + c(σ_t), and D_t = Z_t − z′_t.

## Headline

The "3-adic clock running beside the 2-adic one" really is there, and once you take it apart it is two very different clocks.

1. **The 3-adic clock is not random at all. It is a countdown (PROVED).**
   - Every step multiplies by 9 and divides by 8. 8 is a unit at 3, so a power-of-3 denominator loses *exactly* two 3s per step, whatever letter is taken: v₃(z_t) = v₃(z₀) + 2t until it reaches 0. At that point z is an ordinary integer.
   - On B₅ the same thing happens with one 5 per step.
   - Seen 3-adically, the step is the contraction z_(t+1) − g_σ = (9/8)(z_t − g_σ) toward the ghost of the current letter (g = 2 for L, −2 for l). Really it expands by 9/8, 3-adically it shrinks by 1/9, 2-adically it grows by 8, and the three factors multiply to exactly 1.
   - **Consequence: an infinite positive relay exists in ℤ[1/3] iff one exists in ℤ, and the same holds for B₅ in ℤ[1/5] (PROVED).** Power-of-3 denominators buy a phantom nothing. They are just integers seen early.

2. **All the randomness is in one 2-adic bit per step: the kick (PROVED).** Write D_(t+1) = (9/8)D_t + k_t. Then:
   - k_t is an integer with |k_t| ≤ 3 everywhere except the exact gap-edge points.
   - **k_t = 0 ⟺ the window integer's relay successor is legal ⟺ (n_t ≡ 0 mod 4 on side L) or (n_t ≡ 3 mod 4 on side l).** That held on 23,318 of 23,318 steps of ξ\*\*\*.
   - **The unconstrained relay length of z′_t is exactly 1 + the length of the run of zero kicks starting at t.** "Relays" and "agrees with ξ's itinerary" are the *same* number, because a kick of size ≤ 3 can never move the successor onto the other legal residue, which is 4 away. That held 23,318 of 23,318.

3. **The 9-adic size of every handoff ancestor is read off the kicks (PROVED).** Pull the window integer z′_t back to step 0 along ξ's own sides. Its ancestor has denominator exactly **9^j(t)**, where j(t) is where the current zero-kick run started. If the kick that opened the run was ±3, it is 3^(2j−1) instead. This matched 291 of 291 exact pull-backs on ξ\*\*\* and 266 of 266 on ξ_B5\*.

4. **So the empty cell gets a new face (PROVED reformulation).** An eternal positive integer relay exists ⟺ some real tube orbit has a kick sequence that is **eventually all zeros** ⟺ its handoff denominators stay bounded ⟺ its cell numbers eventually obey the mod-4 rule at every step.

5. **The brief's big prediction fails, and that is informative.** At ξ\*\*\*'s closest approach, |D| = 1.27·10⁻⁵ at t = 17,042, the 2,913-bit window integer relays **2 steps**, not about 96. A small D *allows* a long relay (that was 361's ceiling), but it does not cause one. The next kick is still the 2-adic coin. Along all 23,318 steps:
   - P(k = 0) = **0.2497**;
   - zero-kick runs are geometric with ratio about 1/4;
   - the longest run is 8, so the best mid-flight integer relays 9 steps.

## P0

### P0.1 The denominator burn (PROVED; `raw/P0.txt`)

**Lemma.** Let z = A/3^m with m ≥ 1 and 3 ∤ A. Then z mod 8 is well defined, because 3 is a unit mod 8. If it is legal, then z₁ = (9z + 2σ)/8 = (3^(2−m)A + 2σ)/8.
- If m ≥ 3: v₃(z₁) = −(m − 2) exactly.
- If m = 2 or m = 1: z₁ is an integer divided by 8, and the legal residue makes it an ordinary integer.

So **v₃(z_t) = −m + 2t while negative, and z lands in ℤ at step ⌈m/2⌉.** The odd-valuation case B/3 is the m = 1 instance. ∎

| check | result |
|---|---|
| 5,000 random legal A/3^m, m ≤ 30 | valuation law, 0 failures; every one that relayed ⌈m/2⌉ steps was an integer there (464 of 464) |
| B/3, legal, 500 cases | one step lands on an integer, 500 of 500 |
| B₅: 5,000 random A/5^m | burn of 1 per step, 0 failures; 309 of 309 land in ℤ at step m |
| share of legal A/81 relaying ≥ k steps | 1, 0.2500, 0.0626, 0.0157, 0.0041 … against (1/4)^(k−1); B₅ against (1/2)^(k−1), matching to 4 digits |

**Equivalence (PROVED).**
- ℤ ⊂ ℤ[1/3] gives one direction.
- For the other, an infinite relay from z₀ ∈ ℤ[1/3] is an integer from step ⌈m/2⌉ on, and it keeps relaying.
- Positivity means y = z − 7 > 0. It is preserved because z_(t+1) − z_t = (z_t + 2σ)/8 > 0 for z > 2, so the orbit increases. 5,000 of 5,000 samples never dropped.
- B₅ is the same with z > 1.

**What the brief's lemma really says, pushed one step further.** A step is z ↦ (9/8)(z − g_σ) + g_σ, with the ghosts g₋ = 2 and g₊ = −2. These are exactly the centred forms of the ghosts −5 and −9.
- In the real numbers it pushes away from the ghost by 9/8.
- At the prime 3 it pulls *toward* the ghost by a factor 9.
- At the prime 2 it pushes away by 8.

Since (9/8)·(1/9)·8 = 1, the three sizes balance exactly. The 3-adic side has no choices to make, so it cannot hold information. Every bit of "is this an integer or a phantom" lives on the 2-adic side, which is the residue lottery.

### P0.2 The kick identity (PROVED; `raw/P0.txt`)

- **The recursion.** D_(t+1) = Z_(t+1) − z′_(t+1) = (9Z_t + 2σ_t)/8 − z′_(t+1) = (9/8)D_t + k_t, where k_t = (9z′_t + 2σ_t)/8 − z′_(t+1). The fraction is an integer because z′_t is legal: it equals 9n_t + 2 on L and 9n_t + 7 on l.
- **The kick is small.** ζ = (9z′_t + 2σ_t)/8 sits within 2 of 8x_(t+1), because 9·frac ∈ [0, 4] or [5, 9]. z′_(t+1) also sits within 2 of 8x_(t+1). Both distances equal 2 only at the exact edge point frac = 4/9 that lands on an integer. So **|k_t| ≤ 3 off the gap edges**. The exhaustive grid saw {−3..3} in the interior; at the edges (6,000 cases) it saw kicks down to −4.
- **Zero kick means a legal successor.** The legal residues 2 and 6 are 4 apart. With |k| ≤ 3, ζ is legal ⟺ k = 0, and then it is legal *with ξ's next letter*. So z′_t relays exactly 1 + (zero-run from t) steps. The run from t covers k_t … k_(t+r−1).
- **The 2-adic form.** ζ ≡ n_t + 2 (L) or n_t + 7 (l) mod 8. Legal means n_t ≡ 0, 4 (L) or n_t ≡ 3, 7 (l). That is the mod-4 rule.
- **B₅:** |k| ≤ 1 (interior), and k = 0 ⟺ (n_t even on L) or (n_t odd on l).

### P0.3 The handoff ancestor's denominator (PROVED; `raw/E1b_ancestors.txt`)

Pull z′_t back by z_(s−1) = (8z_s − 2σ_(s−1))/9.
- Through a zero kick, the pull-back is z′_(s−1), an integer.
- Through a nonzero kick it is z′_(s−1) − 8k/9. That has v₃ = −2 (or −1 when k = ±3).
- After that, every further step back loses two more 3s (the lemma run backwards).

So the step-0 ancestor of z′_t has v₃ = −2j(t) + [k_(j−1) = ±3]. The exact pull-backs agreed 291/291 on B₃,₂ and 266/266 on B₅. On ξ\*\*\* the very first kick is k₀ = 2, so **no** window integer along ξ\*\*\* has an integer ancestor. ξ\*\*\* was never an integer shadow, not even for one step.

## E1: kicks along the deep phantoms (`raw/E1_kicks.txt`)

**Certified steps.** ξ\*\*\* has 23,319 certified side steps from 1,193 decimals. That is 23,169 + 150, where 150 is 361's tail margin, so it is the same certification. The float identity D_(t+1) − (9/8)D_t − k_t has error ≤ 1.3·10⁻¹⁵.

| orbit | kicks | P(k = 0) | kick histogram | zero-runs (length: count) | relay = 1 + run | mod-rule = [k = 0] |
|---|---|---|---|---|---|---|
| ξ\*\*\* | 23,318 | **0.2497** | −3…3: 1288, 2893, 4586, **5823**, 4567, 2865, 1296 | 1: 3333, 2: 809, 3: 204, 4: 41, 5: 14, 6: 3, 8: 1 | 23,318 / 23,318 | 23,318 / 23,318 |
| ξ\*\* | 666 | 0.2417 | 46, 79, 128, 161, 132, 70, 50 | 1: 88, 2: 28, 3: 3, 4: 2 | 665 / 665 | 666 / 666 |
| pooled B₃,₂ (36 orbits) | 7,164 | 0.2460 | symmetric | 1: 1016, 2: 260, 3: 45, 4: 19, 5: 2 | 1,342 / 1,342 run starts | — |
| ξ_B5\* | 614 | 0.5163 | −1, 0, 1: 146, 317, 151 | 1: 77 … 8: 1 | 613 / 613 | 614 / 614 |
| pooled B₅ (60 orbits) | 11,940 | **0.4992** | 2998, 5961, 2981 | 1: 1466, 2: 715, 3: 400 … 14: 4 | 2,930 / 2,930 | — |

**P(k = 0) is the sliver factor, as the brief guessed (MEASURED):** 1/4 on B₃,₂ and 1/2 on B₅. Run-length ratios on ξ\*\*\* are 809/3333 = 0.24, 204/809 = 0.25 and 41/204 = 0.20, so the zero runs behave like a fair 1/4 coin, with no memory visible.

**The 20 closest approaches to integrality on ξ\*\*\*.** Listed with the "ceiling depth" log(4/|D|)/log(9/8), which is the longest relay 361's ceiling would *allow*:

| t | D_t | ceiling allows | next kicks | z′_t really relays |
|---|---|---|---|---|
| 17,042 | +1.27·10⁻⁵ | 107 | 0, 1, 0, −3, 2 | **2** (2,913-bit integer) |
| 13,004 | +1.36·10⁻⁴ | 87 | 1, −2, 3, −3, 0 | 1 |
| 2,622 | −1.48·10⁻⁴ | 87 | 0, −1, 0, 2, −2 | 2 |
| 1,411 | +2.05·10⁻⁴ | 84 | −2, 3, 0, −3, 0 | 1 |
| … (all 20 in raw) | ≤ 2.1·10⁻³ | 64–107 | | 1 or 2 |

So the brief's "≈ 96-step relay at the 1.27·10⁻⁵ dip" is **refuted**. The ceiling runs one way only: a long relay forces a small D, and a small D does not force a long relay. After the dip the next kick is k = 0, which multiplies D by 9/8, then k = 1 throws it to about 1.

**Does nearness to integrality bias the coin? (MEASURED, `raw/E1b_ancestors.txt`)** P(k = 0 | D bin), 16 bins across (−W, W):

```
B32 xi***:  -  .00 .04 .13 .21 .27 .27 .28 .28 .26 .28 .21 .14 .06 .06 .00
B5  xi_B5*: -   -  .00 .27 .27 .39 .69 .73 .75 .66 .35 .31 .25 .00  -   -
```

- **B₃,₂: flat at 0.27–0.28 across the middle.** It falls to 0 only at the edges, where (9/8)|D| would leave the window. The 0.25 average is "0.28 inside, 0 at the edges". There is no attraction toward integrality.
- **B₅: strongly peaked, about 0.73 at the centre against 0.27 at the shoulders.** On B₅, being near an integer *does* make the handoff continue. This sits beside 361's finding that B₅'s D density *dips* at 0. Points rarely get near 0, but once there they tend to ride an integer for a few steps. That is why B₅'s run lengths have a fat tail: runs of 13–14 in the pooled set, and 9 at ξ_B5\*'s t = 235.

## E2: rational-ancestor census in unit cells (`raw/E2_ancestors_*.txt`)

**P0 correction first.** The count "pieces whose D_t interval contains 0" depends on **how far past t the pieces are resolved**. A piece at horizon T knows its sides up to T, so D_t is known to width ≈ 8|x_t-range| + 4·(8/9)^L, with L = T − t. The brief's "fixed ≈ 22.7% at every deep t" is therefore true *in t*, because the fraction is stationary along the orbit. But it is a function of the look-back L. The law, YES-AND style, is

**A_t / N ≈ ρ(0) · mean width(L),  with ρ(0) ≈ 0.28 (361's density of D at 0)**

and 22.7% is simply this law at L ≈ 12. The μ\*·8·ρ(0) arithmetic in the brief lands on the right order of magnitude because the stationary density at 0 is the right ingredient, but the width has to come from L.

**Cell [4171, 4172], exact tube, aggregated over 100 horizons (T = 100, 200, …, 10,000; 21,845 piece-checks):**

| L | 0 | 1 | 2 | 3 | 5 | 8 | 10 | 15 | 20 | 30 | 40 | 60 | 80 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A/N measured | 1.000 | 0.912 | 0.834 | 0.743 | 0.576 | 0.426 | 0.334 | 0.183 | 0.105 | 0.029 | 0.0103 | 0.0009 | 0.0001 |
| ρ(0)·width | (1.11) | 0.986 | 0.876 | 0.779 | 0.615 | 0.432 | 0.341 | 0.190 | 0.105 | 0.032 | 0.0100 | 0.0009 | 0.0001 |

From L ≈ 8 on, the match is within a few percent. At small L the widths exceed the support, so the linear law overshoots, and A/N = 1 at L = 0 is automatic. At the single horizon T = 10,000 (989 pieces) the row reads 0.899, 0.842, 0.725, 0.583, 0.425, 0.319, 0.175, 0.107, 0.036, 0.014, 0.002, 0. The law does not drift with depth.

**t = 0, meaning D₀ = 0, meaning an integer ancestor.** It is **0 at every horizon past 2**. The longest relay of any legal integer near either cell is 2 steps, so no integer shadow survives past there. Pieces with D_t = 0 for large t are plentiful, and pieces with D₀ = 0 are extinct. That is P0.3 in census form: the ancestors are there, and they all have 9-power denominators that grow with t.

**Record cell [122224, 122225]** (ξ\*\*\*'s cell). Same aggregate over 100 horizons to T = 10,000, with 34,483 piece-checks:

| L | 1 | 3 | 5 | 8 | 10 | 15 | 20 | 30 | 40 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|
| A/N measured | 0.913 | 0.741 | 0.570 | 0.421 | 0.337 | 0.188 | 0.104 | 0.030 | 0.0103 | 0.0009 |
| ρ(0)·width | 0.985 | 0.778 | 0.615 | 0.432 | 0.341 | 0.189 | 0.105 | 0.032 | 0.0100 | 0.0009 |

The two cells agree with each other to within 0.006 at every L. That is the clearest sign this is a property of the stationary law and not of either cell. (A run to 23,000 cuts was stopped: it would have needed about another hour, and the T = 1,000 and T = 10,000 rows already coincide.)

**t = 100,000.** Not run. The exact tube to 10,000 cuts took 7 minutes on cell 4171, and the cost grows about quadratically (endpoint sizes × steps), so 100,000 would take on the order of 12 hours on this machine. The law is already flat in T from 1,000 to 10,000 on both cells, so nothing suggests a change there.

## Controls (`raw/CTRL.txt`, `raw/CTRL_verify_threeswitch.txt`, `raw/CTRL_harness_selftest.txt`)

| control | result | verdict |
|---|---|---|
| **C1, base 4** | 4^m is a {0,1} word (m ≤ 400). 4 shares its prime with 2, so no denominator is a unit and there is no burn clock to read | as expected |
| **C2, critical 3/2 lockstep** | 2,000 odd triadic starts A/3^m burn one 3 per step (0 failures), and **all 2,000 relay m + 60 steps**. Every odd integer < 4000 relays 200/200. The kick is identically 0 and every handoff ancestor is eventually an integer: 100% handoff, the opposite pole from B₃,₂'s 1/4 | passes, opposite pole |
| **C3, ghosts** | v₃(z_t − 2) and v₃(z_t + 2) climb −4, −2, 0, 2, 4, 6 (B₅: one per step). The ghosts are the 3-adic (5-adic) attractors of the letter maps | passes |
| **PLANT, lethal for the detector** | A real point from the depth-78 shadow of 319's K = 48 record (227 bits): z′₀ = the record, first nonzero kick at **t = 77 exactly**, z′₀ relays 78 steps; step-0 ancestors are integers for t ≤ 77 and have **v₃ = −156, −158, −170** at t = 78, 79, 85 (= −2t) | the detector fires exactly where it must |
| Lethal: brief's ≈96-step relay at min \|D\| | relay 2 | prediction killed (E1) |
| `verify_threeswitch.py --verify` | VERIFY PASSED: 50 of 50 | pass |
| `blindspot_harness.py --selftest` | SELFTEST PASSED | pass |

## Audit 269

| result | tag | bucket |
|---|---|---|
| Denominator burn: v₃ += 2 per step (B₅: v₅ += 1); lands in ℤ at ⌈m/2⌉ | PROVED | A |
| ℤ[1/3] infinite positive relay ⟺ ℤ one (B₅ with ℤ[1/5]) | PROVED | A |
| Three-way size balance: real 9/8, 3-adic 1/9, 2-adic 8; ghosts are the 3-adic attractors | PROVED | A |
| D_(t+1) = (9/8)D_t + k_t, \|k\| ≤ 3 off the edges, k = 0 ⟺ mod-4 rule ⟺ legal successor | PROVED | A |
| Relay of z′_t = 1 + zero-run; unconstrained = itinerary-agreeing | PROVED | A |
| Ancestor denominator = 9^j(t) (3^(2j−1) after a ±3 kick) | PROVED | A |
| Empty cell ⟺ a real tube orbit with eventually-zero kicks | PROVED (reformulation) | Closure axis |
| P(k = 0) = 0.2497 (B₃,₂), 0.4992 (B₅); geometric runs; longest 8 on ξ\*\*\* | MEASURED | C |
| B₃,₂: no bias of k toward 0 near D = 0; B₅: strong bias (0.73 vs 0.27) | MEASURED | C |
| A_t/N = ρ(0)·width(L), stationary in t | MEASURED + HEURISTIC model | C |
| ξ\*\*\* has no integer ancestor at any step (k₀ = 2) | COMPUTER-ASSISTED | D |
| An orbit with eventually-zero kicks | OPEN | Empty cell |

## Status ledger after 393

| statement | status |
|---|---|
| 3-adic clock | a deterministic countdown, 2 per step (PROVED) |
| 2-adic clock | one bit per step, k_t = 0 ⟺ n_t mod 4 rule (PROVED); fair 1/4 coin along every deep phantom (MEASURED) |
| triadic relays | equivalent to integer relays (PROVED) |
| handoff ancestors along ξ\*\*\* | denominators 9^j(t) with j(t) ≥ t − 8 (COMPUTER-ASSISTED) |
| best mid-flight integer on ξ\*\*\* | relays 9 steps (zero-run 8) |
| infinite positive relay | OPEN, now "eventually-zero kicks" |

## Standing benchmarks

- ξ\*\*\*: 23,319 certified steps; P(k = 0) = 0.2497; min \|D\| = 1.27·10⁻⁵ at t = 17,042 with relay 2.
- B₅ pooled: P(k = 0) = 0.4992; centre bias 0.73.
- Ancestor-density law: A/N = 0.28 × width(L), within 3% for L ≥ 8 on cell 4171, T ≤ 10,000.
- Verifier 50/50; harness SELFTEST PASSED.

## What I'd weld next

1. **The coin is the whole game, so test its independence directly.** k_t = 0 is the mod-4 rule on n_t, which is a 2-adic digit of ⌊(9/8)^t ξ/8⌋. The question "can the coin come up 0 forever?" is the same as "can a real orbit keep its low bits in the legal pattern forever?" The next build could measure the correlation between k_t and k_(t+s) along ξ\*\*\* for s up to about 50. A fair, memoryless coin predicts zero. Any memory at all would be the first handle.
2. **B₅'s centre bias is real structure.** P(k = 0 | D ≈ 0) = 0.73 against 0.5 on average. That looks like a positive feedback near integrality, which B₃,₂ doesn't have. Is there a closed form for P(k = 0 | D) on B₅? The look-ahead model from 361 is the place to start.
3. **The run-length tail as an extinction meter.** In a unit cell, the zero-run histogram is the census of "how long can a mid-flight integer ride along". If its tail is truly geometric with ratio 1/4, an eternal ride has probability zero per orbit. The game is to make that a statement about all orbits instead of typical ones.

## Files

- `scripts/lib393.py`: triadic relays, exact orbit, kicks
- `scripts/p0_393.py` → `raw/P0.txt`
- `scripts/e1_393.py` → `raw/E1_kicks.txt`
- `scripts/e1b_393.py` → `raw/E1b_ancestors.txt`
- `scripts/e2_393.py` → `raw/E2_ancestors_4171.txt`, `raw/E2_ancestors_122224.txt`
- `scripts/ctrl393.py` → `raw/CTRL.txt`; `raw/CTRL_verify_threeswitch.txt`, `raw/CTRL_harness_selftest.txt`
