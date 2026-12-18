# Build 441 — softtree441: the soft-landing tree and the tie tube

**Harvests Build 397** (`twinbranch397/`). Read-only deps: `twinbranch397/`, `cyclequal396/`, `frobmod366/`, `reposync411/`, `harness294/`.

Scripts:
- `scripts/p0_441.py`: the smooth-seed landing sweep.
- `scripts/e1_441.py`: backward-tree drift pricing.
- `scripts/e2_441.py`: the tie automaton.
- `scripts/tie441.c`: the C sweep for the tie tube.
- `scripts/ctrl441.py`: the lethal controls.
- `scripts/verify441.py`: the verifier.

Raw outputs are in `raw/`.

## The one-line picture

Every landing identity `3^n x0' + B = 2^K` carries an exact receipt. The receipt is the **drift product** `P = 2^K/(3^n x0') = Π (1 + 1/(3x))`, taken over every odd value the orbit visits. A landing is "soft for free" (q > 1 certified without factoring B) exactly when `P < 6r/(6r − 1)`. Here r is the radical of the seed's part coprime to 6.

That turns a number-theory question ("is B's radical small?") into a pure orbit-bookkeeping question: "how much drift did the trip down cost?" Once the problem is in that form, the whole build falls out of the tree.

## P0. Smooth seeds `2^a 3^b`, b ≤ 1500 (`raw/P0_smooth.txt`)

**The 2^a dial is inert (PROVED).** The seed halves a times first, so the triple is the `3^b` triple scaled by `2^a`, and it reduces back to it. Exact check on a ≤ 5, b ≤ 40: True. So the search is really over `3^b`.

**The certified bound (PROVED).** `rad(3^n · B · 2^K) ≤ 6B`, so `q ≥ q_free = K log 2 / log(6B)`. This bound is above 1 iff `6(1 − ρ) < 1` iff `P < 6/5`. On every one of the 1500 seeds, the share with `eps = K − n log₂3 < log₂(6/5)` equals the free share. That is the drift identity in action.

**Census (COMPUTER-ASSISTED, exact integers):**

| b range | free q > 1 | distinct landing pairs | biggest merge class |
|---|---|---|---|
| 1–300 | 259/300 (reproduces 397) | 36 | 66 |
| 301–600 | 184/300 | 10 | 59 |
| 601–900 | 217/300 | 9 | 54 |
| 901–1200 | 169/300 | 7 | 87 |
| 1201–1500 | 271/300 | 6 | 129 |
| **all** | **1100/1500 = 0.733** | **63 (45 free = 0.71)** | |

- Last odd value before the final power of 2: 5 for 1461 seeds, 85 for 35, and 341 for 4.
- Records of the certified bound: `q ≥ 1.049297` at b = 4, (n, K) = (10, 16). This was never beaten up to b = 1500.

**Mediant landings (COMPUTER-ASSISTED + PROVED gate).**
- The only best-upper-approximation pairs hit are (3, 5) at b = 1 and (306, 485) at b = 62..65. Both land through 341.
- (971, 1539) is **not** hit for any b ≤ 1500, and neither is any higher one.

Here is why it is so hard, as exact bookkeeping:
- A landing pair's excess `eps = K − n log₂3` *is* `log₂ P`.
- Every n ≤ 8000 with eps < 0.0015 is a best upper approximation. The full list is 306, 971, 1636, 2301, …, 7621, stepping by 665.
- So a drift product below 1.0015 can land **only** on a mediant pair, and the mediant is chosen by the product.
- The price list:
  - (306, 485) wants P = 1 + 0.001023.
  - (971, 1539) wants P = 1 + 0.000979. The bare final step through 341 already costs 1 + 1/1023 = 1 + 0.000978, which leaves **1.5·10⁻⁶** of drift for the entire rest of the trip down. That is essentially impossible: it would need every other odd value to sit above roughly 2·10⁵.
  - (1636, 2593) onward demands less than 1 + 1/1023. That **rules out the 341 door completely (PROVED)**, so those pairs can only be reached through 5461 → 2^14 or higher doors. Nothing in 1500 seeds used a door above 341.

**Plot twist:** the 397 hunch that the mediant ladder would keep feeding big q's is dead on arrival for 3^b seeds. The ladder's rungs need ever-smaller drift. The 3^b orbits pay about 4.5·10⁻⁵ of "rest" drift even in their best case (b = 62). That beats the 306 price, but it is already 30 times over the 971 budget.

## E1. The backward tree, priced (`raw/E1_tree.txt`)

**The soft subtree (COMPUTER-ASSISTED).**
- Mark every odd y < 10⁶ with `P(y) < 6/5`. That gives 337,204 of 500,000, a share of **0.6744**.
- The share is flat by decade: 0.7240 (below 10³), 0.6778, 0.6742, 0.6744.
- The set is closed toward the root (PROVED): `P(next) = P(y)/(1 + 1/(3y))`.
- The tree's budget arithmetic:
  - through 5 you have 9/8 left;
  - through 85 you have 1.1953 left;
  - through 341 you have 1.1988 left;
  - through 5461 you have 1.19993 left.

**Entry pricing (MEASURED).** An orbit from far above enters the region below 10⁶ at its first odd value y there. Above that line it pays a "bulk" drift: mean 7·10⁻⁷ and max 7·10⁻⁶ for 256-bit seeds. That is negligible, so soft ⇔ `y` is in the soft subtree.

| seed family | soft share | tail-only tree price Σ μ(y)·[y soft] |
|---|---|---|
| 20,000 random odd 256-bit seeds | 0.6694 | 0.6694 |
| `3^b`, b ≤ 1500 | 0.7333 | 0.7333 (only 71 distinct entry points) |
| odd seeds in [5·10⁵, 10⁶) (drift only) | 0.6735 | |

**So the exact tree share of soft landings is about 0.67.** The landing door is a fair coin weighted by the tree, and the 3^b family is just a correlated sample of it. Its 259/300 opening run was a lucky streak of merge classes: 300 seeds collapse to only 36 landing pairs, and the largest class has 66 seeds. Over 1500 seeds it relaxes to 0.733, from just 63 independent pairs.

**The radical tax explains 89/5000 (COMPUTER-ASSISTED).**
- For a general seed the gate tightens to `P < 6r/(6r − 1)`. Any prime ≥ 5 in the seed pulls the budget down to at most 30/29, and the landing step through 5 alone costs 16/15.

| seeds 2..N | drift-only soft (as if r = 1) | free with the radical tax | killed by the tax |
|---|---|---|---|
| N = 5000 | 3501 = 0.702 | **60** (397's 60 free) | 3441 |
| N = 10⁵ | 67,551 = 0.676 | 140 = 0.0014 | 67,411 |

- 397's 89 = 60 free + 29 certified by actual square factors of B.
- **The 259/300 vs 89/5000 gap is the radical tax, not the drift.** Drift-soft orbits are just as common among general seeds (0.68 to 0.70). Powers of 3 simply pay no tax (r = 1).

## E2. The Ξ tie tube (`raw/E2_tie.txt`, `raw/E2_sweep_1e7.txt`, `raw/E2_sweep_1e9.txt`)

The twin map is `f(z) = (9z + d)/8` with `d ≡ −z (mod 8)` and `d ∈ {−3..4}`. The neighbour gap is `e_t = f^t(z0+1) − f^t(z0)`, and the tie Ξ(z0) = Ξ(z0+1) holds iff `e_t ≤ 7` forever.

**Step law (PROVED: an exhaustive check over the 8 residues, because the step depends only on z mod 8).**
- At level e ≤ 7, the gap steps up iff `d(z) ≤ e − 4`, so the step-up probability is e/8.
- Once e ≥ 8 it grows every step and never comes back.
- Control C2b: a mis-centred alphabet {−4..3} breaks the law.

**Survivor count (PROVED).**
- The letters of z0 mod 8^T are in bijection with words of length T. So the number of residues that survive T steps is an exact word count: 1, 8, 64, 512, 4096, 32768, 262144, 2092112, 16595776, ….
- In closed form:

  `P(survive T) = 7(7/8)^T − 21(6/8)^T + 35(5/8)^T − 35(4/8)^T + 21(3/8)^T − 7(2/8)^T + (1/8)^T`.

**Weld of the build: the tie tube is a coupon collector.** That closed form is the chance that T uniform letters have *not yet shown all seven of the letters −3..3*.
- Why: the gap climbs the levels 1→2→…→8 with step-up odds 1/8, 2/8, …, 7/8. A seven-coupon collector in an 8-letter alphabet waits at odds 7/8, 6/8, …, 1/8. The waits are independent geometric times, so the order does not matter, and the two laws are identical.
- Mean escape time = `8(1 + 1/2 + … + 1/7) = 726/35 = 20.742857` (PROVED). Measured over 10⁹ seeds: **20.7428**.

**Sweep (COMPUTER-ASSISTED, `__int128`, 2 min 35 s for 10⁹).**

| range | max escape | record seeds |
|---|---|---|
| [4, 500] | 63 at 93 (397 reproduced) | 4, 12, 93 |
| [4, 10⁷] | **132** at 6,553,749 | … 1831 (78), 41485 (89), 121998 (103), 1758009 (129) |
| [4, 10⁹] | **153** at 268,102,543 | 65709877 (138), 200924014 (149), 268102543 (153) |

- No pair z0 ≥ 4 survived; nothing hit the 500-step cap.
- **Tail check (MEASURED).**
  - Up to t = 80 the measured escape tail matches the exact word law to 3 digits.
  - Deeper, integers survive *less* than the law says: at t = 112 the ratio is 0.86, and at t = 128 it is 0.79.
  - The observed max of 153 is under the independent-draw median prediction of 173.
  - Reading (HEURISTIC): a positive integer below 8^10 has an all-zero 8-adic tail, so its late letters are not free draws. That correlation appears to push integer orbits *out* of the tube faster.
- **Ties that do exist (PROVED):** the 7 neighbour pairs inside the fixed block [−4, 3] all have Ξ = 0. No other z0 in [−10⁵, 3] ties.
- **The 8-adic tie set is huge (PROVED).** Staying at level 1 forever just means never seeing letter −3, which leaves 7^T classes and a dimension of log 7/log 8 ≈ 0.936. The open question is only whether a positive integer's zero-tail expansion can live in it.
- **Status: OPEN** for every z0 ≥ 4, with no tie found up to 10⁹.

## Controls (`raw/CTRL.txt`: 10/10 PASS; `raw/CTRL_harness_selftest.txt`: SELFTEST PASSED)

- **C1a:** `q_free ≤ q` on all 19 fully factorable 3^b landings. **C1b:** 259/300 is reproduced exactly.
- **C2a/b:** the step law holds for the true alphabet and fails for the shifted one. **C2c:** the mean equals 726/35 exactly.
- **C3a/b:** the drift identity is exact on odd seeds up to 3000, and it breaks when the final factor is dropped.
- **C4a:** the C histogram equals the Python histogram on [4, 2·10⁴]. **C4b:** the fixed block gives 7 capped (never-escaping) pairs. **C4c:** the archived 63 at 93 is reproduced.

## Claim tags

| claim | tag |
|---|---|
| 2^a inert; free bound; drift identity | PROVED |
| eps < 0.0015 forces a mediant pair (n ≤ 8000); the 341 door is closed for (1636, 2593)+ | PROVED / COMPUTER-ASSISTED |
| 1100/1500 free; no hit on (971, 1539) for b ≤ 1500 | COMPUTER-ASSISTED |
| soft subtree share 0.6744 below 10⁶ | COMPUTER-ASSISTED |
| entry price 0.669 (random), radical tax 60 / 140 | MEASURED / COMPUTER-ASSISTED |
| tie step law, survivor count, collector closed form, mean 726/35 | PROVED |
| max escape 153 on [4, 10⁹] | COMPUTER-ASSISTED |
| deep-tail deficit of integers vs the law | MEASURED, cause HEURISTIC |
| any tie with z0 ≥ 4 | OPEN |

## Next doors
1. Build a 5461-door hunter: search the backward tree for branches entering 5461 with a rest drift ≤ 0.00087, which is (1636, 2593)'s budget. Then look for a 3-smooth seed above that branch.
2. Explain the integer deficit in the tie tube. Track how the zero 8-adic tail of z0 feeds the late letters, and test whether it gives a provable escape bound like `T_esc(z0) ≤ c·log z0`.
