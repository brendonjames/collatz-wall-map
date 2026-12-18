# Build 531: the three-gap statement by hand, a bigger residue table, and n = 69 pushed to 10

**Folder:** `dip70close_531/` · **Read-only deps:** `dbnsdip490/`, `dbns64close_461/`, `dbns64_442/`, `reposync411/`, `harness294/` · **Verify:** `python3 -I -B dip70close_531/scripts/verify531.py` → `raw/verify.txt`

## The short version

- **P0, the full three-gap statement, is PROVED by hand, multiplicities included.** For N = r q_k + q_{k−1} + s, sort the starting points into three bands. The gap leaving each point in direction σ_k is:
  - δ_k for the first N − q_k points;
  - g = δ_{k−1} − (r−1)δ_k for the next q_k − s;
  - g − δ_k for the last s.

  `gap531.py` checks this point by point on 16,446 (α, N) cases: 0 misses. A band-swap control fails on all 3.1M middle-band points.
- **E1, the dual modulus.** I bolted the queue's odd modulus 146,965 onto the engine. **It never cuts a single node**, because its cost table tops out at 3. What does work is the "push M up" half of 490's door. With **M₁ = 2^14·3^7 = 35,831,808**, 8-unit refutations run about **15× faster** on the same machine: n = 61 takes 9.7 s against 147.8 s with 490's table. The regression at n = 53, 61, 62, 63 and 64 reproduces every archived outcome. (COMPUTER-ASSISTED)
- **E2, n = 69.** **8 units are refuted in 38 s, so w_min(2^69) ≥ 10** (490 had ≥ 9). The 9-unit refutation ran its full 14 minutes, 17.2·10⁹ nodes, and was **CAPPED**. So 69 sits at [10, 11], and **the dip at 70 is still OPEN**. It needs one more refutation, of 9 units at 69.

## P0: every gap, by hand

### Setup

α is irrational in (0, 1). Its partial quotients are a_i, its convergents are p_k/q_k, and the misses are δ_k = |q_kα − p_k|. A step of q_k moves a point by δ_k in direction σ_k = (−1)^k, and the signs alternate. Three facts from the recursion q_{k+1} = a_{k+1}q_k + q_{k−1}:

1. δ_{k−1} = a_{k+1}δ_k + δ_{k+1}, so a_{k+1}δ_k < δ_{k−1} < (a_{k+1} + 1)δ_k.
2. The pairs (q_{k−1}, p_{k−1}) and (q_k, p_k) form a basis of the integer grid ℤ² (determinant ±1).
3. Here's why fact 2 matters. Say the point jα sits at circle distance d from iα, in direction σ_k. Then (j − i)α − n = σ_k·d for some integer n. Write (j − i, n) = x(q_{k−1}, p_{k−1}) + y(q_k, p_k). That gives **d = yδ_k − xδ_{k−1}** and **j − i = xq_{k−1} + yq_k**. This handles the "mod 1" bookkeeping honestly, with no wrap-around cases to worry about.

Write N = r q_k + q_{k−1} + s, with 1 ≤ r ≤ a_{k+1} and 0 ≤ s < q_k. Put g = δ_{k−1} − (r−1)δ_k and w = q_{k−1} + (r−1)q_k.

Every gap on the circle leaves exactly one point in direction σ_k. So listing "the gap leaving iα in direction σ_k" over all i lists every gap exactly once.

### Band A: 0 ≤ i < N − q_k. The gap is δ_k.

The point (i + q_k)α exists and sits δ_k away. Nothing can be closer: suppose some jα had 0 < d < δ_k.

- **x = 0:** then 0 < yδ_k < δ_k, which no integer y satisfies.
- **x ≥ 1:** yδ_k > xδ_{k−1} > x a_{k+1}δ_k, so y ≥ x a_{k+1} + 1. Then j − i ≥ x q_{k+1} + q_k ≥ q_{k+1} + q_k. But N ≤ q_{k+1} + q_k − 1, so j ≥ N.
- **x = −t ≤ −1:** y must be negative, since otherwise d ≥ tδ_{k−1} > δ_k. Also |y|δ_k > tδ_{k−1} − δ_k = (t a_{k+1} − 1)δ_k + tδ_{k+1}, so |y| ≥ t a_{k+1}.
  - If |y| ≥ t a_{k+1} + 1, then i − j ≥ t q_{k+1} + q_k > N.
  - If |y| = t a_{k+1}, then j = i − t q_{k+1}. But i < N − q_k ≤ q_{k+1} − 1, so j < 0.

### Band B: N − q_k ≤ i < r q_k + q_{k−1}. The gap is g.

490 proved this. The q_k-route runs off the end, the point (i − w)α sits exactly g away, and a four-case split on x shows the arc in between is empty.

### Band C: r q_k + q_{k−1} ≤ i < N. The gap is g − δ_k.

This band exists only when s ≥ 1. The point (i − w − q_k)α exists, because i − w − q_k ≥ 0. Its step has x = −1 and y = −r, so d = δ_{k−1} − rδ_k = g − δ_k > 0, using r ≤ a_{k+1}.

Nothing is closer. Suppose 0 < d < δ_{k−1} − rδ_k.

- **x = 0:** y ≥ 1, so j ≥ i + q_k ≥ N.
- **x = −1:** yδ_k + δ_{k−1} < δ_{k−1} − rδ_k forces y ≤ −r − 1. Then i − j ≥ q_{k−1} + (r + 1)q_k = N − s + q_k > i, since s < q_k. So j < 0.
- **x ≥ 1:** j − i ≥ q_{k+1} + q_k > N, exactly as in band A.
- **x = −t ≤ −2:** |y|δ_k > (t−1)δ_{k−1} + rδ_k > ((t−1)a_{k+1} + r)δ_k, so |y| ≥ (t−1)a_{k+1} + r + 1. Then i − j ≥ (t−1)q_{k+1} + q_{k−1} + (r+1)q_k > N > i.

### The statement (PROVED)

The three bands A, B and C split 0..N−1 into consecutive runs of N − q_k, q_k − s and s points. So:

> **Every gap of {iα mod 1 : 0 ≤ i < N} is δ_k, δ_{k−1} − rδ_k or δ_{k−1} − (r−1)δ_k, with multiplicities N − q_k, s and q_k − s.**

As a check, the lengths add up to the whole circle: (N − q_k)δ_k + s(g − δ_k) + (q_k − s)g = 1. That's the classical bookkeeping identity, and here it falls out instead of being assumed.

### Point-by-point check (`raw/P0_gapcheck.txt`)

`gap531.py` takes 11 expansions: all-1s, all-2s, the 1-2 alternation, the start of log₂3 − 1, a 292-spike expansion, and six random ones. It cuts each one to an exact P/Q and runs every N ≤ 1500 by address (k, r, s). For **every point** it compares the actual neighbour distance in direction σ_k with the band's prediction:

- **16,446 cases, 0 mismatches.** (COMPUTER-ASSISTED)
- The lethal control predicts g − δ_k on band B instead. It matches on **0 of 3,138,957** middle-band points.

## E1: two residue tables

`wmin531.c` is 490's 128-bit engine with a second cost table. A node is pruned when cost₁(R mod M₁) > k **or** cost₂(R mod M₂) > k. Both tables are exact BFS minimum counts of non-zero unit residues, so each is a valid lower bound on the number of terms: REFUTED still means exhaustive, and WITNESS still means genuine.

**The odd modulus is dead weight.** Mod 146,965 the powers 2^a3^b hit 924–1396 residues, and every residue is a sum of at most 3 of them. A cost of at most 3 can never exceed k at a node that does any work (k ≥ 3 there). The counters prove it: **cutM2 = 0 on every run** (2.6·10¹⁰ nodes in total).

The reason is structural. The units mod an odd modulus form a group, and 2 and 3 generate a big chunk of it. Three-fold sums of a big chunk cover everything. (MEASURED, with the counting reason HEURISTIC)

**The 2-3-smooth modulus is not dead weight.** Mod 2^A3^B the units collapse onto few residues, because 2^a ≡ 0 once a ≥ A. So the cost table has room to reach 5:

| table | residues | cost histogram (0/1/2/3/4/5) |
|---|---|---|
| 2^10·3^5 (490) | | max cost 4 |
| 2^12·3^6 | 408 | 1 / 408 / 53,178 / 1,494,158 / 1,438,239 / – |
| **2^14·3^7** | 503–647 | 1 / 647 / 137,799 / 8,191,693 / **27,441,906 / 59,762** (n = 69) |

At 2^14·3^7, 77% of residues cost 4 or more. So most k = 3 nodes die by lookup instead of looping over the units. Head to head, on the same box:

| run | 490 table (2^10·3^5) | 2^14·3^7 |
|---|---|---|
| n = 61, 8 units | REFUTED, 727M nodes, **147.8 s** | REFUTED, 719M nodes, **9.7 s** |
| n = 62, 7 units | 4.8 s | 0.4 s |

**Regression (`raw/E1_regression.txt`), 0 false prunes:**

| n | 53 | 61 | 62 | 63 | 64 |
|---|---|---|---|---|---|
| fewer units refuted | 7 | 8 (9.7 s) | 7 | 8 (10.1 s) | 8 (36.4 s) |
| witness | 8 | 9 | 8 (10.4 s) | 9 | 9 |
| archived (442/461/490) | same | same | same | same | same |

All 5 witnesses re-sum to 2ⁿ in big integers. 461 needed 117–243 s for the 8-unit refutations at 61–64.

**Lethal control.** Raise every non-zero M₁ cost by 1, a deliberately unsound table. The engine then "refutes" 8 units at n = 53, where a witness exists. The real table does not.

## E2: n = 69 (`raw/E2_n69.txt`)

| units | result |
|---|---|
| 8 | **REFUTED**, 1.38·10⁹ nodes, 38.2 s |
| 9 | CAPPED at 840 s, 17.2·10⁹ nodes |

- **w_min(2^69) ≥ 10** (COMPUTER-ASSISTED), up from 490's ≥ 9. With 490's 10-unit witness, 69 ∈ [10, 11].
- w_min(2^70) ≤ 10, from 490's 9-unit witness (re-summed by verify).
- **Dip at 70: OPEN.** It needs the 9-unit refutation at 69 to finish.

**Price.** The 8-unit run at 69 visited 1.38·10⁹ nodes. Each extra unit has multiplied the tree by about 40–50× in every run so far, which suggests 6·10¹⁰ to 7·10¹⁰ nodes at 9 units. At the measured 20M nodes/s on 4 threads, that's about **1 hour** with this table, against several core-hours with 490's. The 14-minute window covered roughly a quarter of it.

The run needs restart-safe checkpoints: save the finished first terms, since the first-term loop is already split across threads. Then it can be spread over a few sessions. (HEURISTIC estimate)

## Claims

| Claim | Tag |
|---|---|
| Three gap lengths with multiplicities N − q_k, s, q_k − s, by bands A/B/C | PROVED |
| Point-by-point check, 16,446 cases; band-swap control dies | COMPUTER-ASSISTED |
| Odd modulus 146,965 cuts 0 nodes (cost ≤ 3) | COMPUTER-ASSISTED |
| 2^14·3^7 table: 0 false prunes at n = 53, 61–64; about 15× faster | COMPUTER-ASSISTED / MEASURED |
| w_min(2^69) ≥ 10 | COMPUTER-ASSISTED |
| w_min(2^69) = 11, so 70 is a second certified dip | OPEN (9 units capped at 840 s) |
| About 1 hour of 4-thread search would settle it | HEURISTIC |

## Files

- `scripts/gap531.py`, `scripts/wmin531.c`, `scripts/verify531.py`
- `raw/P0_gapcheck.txt`, `raw/E1_regression.txt`, `raw/E2_n69.txt`
