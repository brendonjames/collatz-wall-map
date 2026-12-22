# Build 560: difference automaton (Lock 5a)

**Short version: the K = 76..77 horizon from Build 555 is closed, with a bonus rung, and the universal ceiling jumps by three steps in one shell.**

- m_76 = 40678626095601186589256987226355162186771011095 ≈ 2^154.83.
- m_77 = m_78 = 46815790096987760337188395144690787746364352759 ≈ 2^155.04. One start does both: it free-runs exactly 78 steps.
- m_79 > 2^158.
- The universal ceiling max_(1 ≤ y < 8^52) freerun(y) = **78**, up from 75 at e = 51. That is the biggest single-shell jump in the table.
- So R_max(52) = **26**, up from 24, with zero slack against R_oct.

All of that is COMPUTER-ASSISTED, from one K0 = 68 run of the W-chart join over y < 2^158 (about 45 minutes on 4 cores). Every returned corner was re-checked in big integers. The [0, 2^154) slice reproduces Build 555's 243 / 59 / 4 counts exactly.

On the structural side (Stage A, all PROVED, all audited with zero exceptions):

- The nearest integer k_t from Build 555 is nothing but the first difference W_(t+1) − W_t.
- Survival is a 2-state transducer on (k, ε).
- Inside a block of L equal letters, k carries exactly 3(L−1) factors of 2.
- Consecutive blocks are chained by the jump law 9^(L_i) q_i ± 1 = q_(i+1)·8^(L_(i+1)).

Survival is a chain of 2-adic checks at 3-bit granularity.

No 6/7 claim. Every number comes from `diffautomaton560/raw/`. The verifier gives **29 PASS, 0 FAIL** (`raw/verify.txt`).

---

## Stage A: what k_t really is

### A1. Nearest integer = first difference (PROVED)

The W-chart: y = 4W − 5. A step survives iff W ≡ 0 or 7 mod 8, with letter ε = [W ≡ 7] and 8W' = 9W + ε.

Build 555 found that the nearest integer k_t to β(9/8)^t obeys 8k_(t+1) − 9k_t ∈ {−1, 0, 1}. Here is the whole story in one line:

  k_t = (W_t + ε_t)/8 = floor((W_t + 1)/8) = W_(t+1) − W_t, and W_t = 8k_t − ε_t.

To see why, unroll 8W_(t+1) = 9W_t + ε_t backwards from a horizon n. That gives (8/9)^(n−t) W_n = W_t + θ_t, with θ_t = (1/9) Σ_(j ≥ t) ε_j (8/9)^(j−t) ∈ [0, 1). So X_t = (W_t + θ_t)/8 sits within 1/8 of k_t.

The verifier checks this in exact Fractions on 200 orbits, every step. Stage A audited it at the β-arc midpoint on all 74 records plus 2,000 random starts.

**The climb.** From 8k_(t+1) = 9k_t + s_t we get k_(t+1) − k_t = (k_t + s_t)/8 ≥ 0. It is strictly positive once k_t ≥ 2. Only two flat steps (k = 1, s = −1) appear across all record orbits.

**Ghosts.** All three sit at k = 0 for ever:

- y = −5 → W = 0.
- y = −9 → W = −1.
- y = 7 on B32P → W = 3.

### A2. The 2-state transducer (PROVED)

W_(t+1) = W_t + k_t and W_t ≡ −ε_t mod 8, so step t+1 survives iff k_t − ε_t ≡ 0 or 7 mod 8:

| state ε | k mod 8 | move |
|---|---|---|
| 0 | 0 | hold: k → 9k/8, stay 0 |
| 0 | 7 | switch: k → (9k+1)/8, go to 1 |
| 1 | 0 | hold: k → 9k/8, stay 1 |
| 1 | 1 | switch: k → (9k−1)/8, go to 0 |
| any | anything else | **halt** |

The third residue of {0, 1, 7} is the illegal double switch. This is the W-chart in new coordinates, nothing more and nothing less. But in these coordinates you can see the machinery.

It was audited step by step on the 74 records plus 200,000 random starts below 2^82: 19,361 surviving steps plus every death step, **0 mismatches**. The verifier rebuilds it from the bare rule "k − ε ≡ 0 or 7" and runs 7,201 more transitions with 0 mismatches. Every death lands on an illegal residue.

### A3. The block valuation law and the jump law (PROVED)

Inside a block of L equal letters, every step holds (s = 0). So k multiplies by exactly 9/8 each time, and every k before the last must be ≡ 0 mod 8. At the exit, the switch forces k ≡ 7 (0-block) or 1 (1-block). Since 9 ≡ 1 mod 8:

  **v2(k_t) = 3(L − 1) exactly, and k_t / 8^(L−1) ≡ 7 (block of 0s) or 1 (block of 1s) mod 8.**

So a block of L zeros needs k_t ≥ 7·8^(L−1), and a block of L ones needs k_t ≥ 8^(L−1). Long blocks can only happen late, once β(9/8)^t is past 8^(L−1).

Write q_i = k at the start of block i, divided by 8^(L_i − 1), and s_i = +1 after a 0-block, −1 after a 1-block. Then:

  **9^(L_i) q_i + s_i = q_(i+1) · 8^(L_(i+1)).**

The next block length is read off the 2-adic valuation of 9^L q ± 1, and it must be a multiple of 3. The remaining bits of the odd part, two of the four classes mod 8, decide life or death.

An orbit dies exactly when:

- some 9^L q ± 1 has a valuation that is not a multiple of 3, or
- its odd part lands in the wrong class mod 8 (3, 5, or the same letter again).

**Audit:** the valuation law held on 1,363 closed blocks and the jump law on 1,289 jumps, across every record orbit K = 2..75, with 0 exceptions. The verifier re-derives both with a fresh block splitter.

| block length | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| count | 739 | 293 | 165 | 89 | 35 | 24 | 8 | 1 | 1 | 4 | 2 | 2 |

The longest closed 0-block is 11 and the longest closed 1-block is 13.

Here are the block words of the new records (a = block of 0s, b = block of 1s; the last block is cut by the death):

- m_76 (2^154.83): `1b 1a 3b 1a 4b 1a 2b 6a 1b 1a 2b 2a 5b 1a 1b 2a 3b 1a 1b 1a 1b 2a 1b 1a 2b 4a 1b 1a 6b 5a 5b 6a`
- m_78 (2^155.04): `2b 1a 5b 5a 1b 1a 1b 1a 1b 2a 1b 1a 1b 1a 4b 1a 2b 3a 4b 1a 1b 1a 2b 3a 1b 2a 4b 4a 1b 4a 1b 1a 1b 1a 4b 1a 3b 3a`
- The other 78-step start (2^157.10) carries a **10a** block late in its run. That is the kind of long block the valuation law says can only appear once k is past 7·8^9.

Long-survivor words are dense in 1-blocks and 2-blocks. Every long block costs 3 bits of k per extra letter, and the orbit has to have grown into that budget first.

### A4. The difference tower (PROVED)

8W_(t+1) − 9W_t = ε_t is linear with constant coefficients. Taking r-th differences gives 8D^r_(t+1) − 9D^r_t = Δ^r ε_t. This was checked for r = 0..5 on every record orbit (15,722 equations).

Δ^r ε ranges over [−2^(r−1), 2^(r−1)], so going up the tower trades letters for ever bigger kicks. Only r = 1, the k-level, is a 3-symbol law. That is why the transducer lives there.

## Stage B: the K0 = 68 push to y < 2^158 (COMPUTER-ASSISTED)

### The run

I used the Build 555 join engine (`circlearc555/scripts/mitm555.c`, compiled in /tmp) with K0 = 68, n = 201 bits and window W < 2^156, so y < 2^158. The driver is `scripts/ladder560.py`. It took 2,719 s of wall time at about 9.5 GB of RAM.

- **4,191,508 corners** came back. Each one was re-checked in big integers:
  - it is the cube corner of its mask;
  - the branchless W-step runs 67 steps reading exactly that mask;
  - y = 4W − 5 free-runs at least 68.
- **0 re-check failures.** The ghost W = 0 was listed and skipped.

Free-run histogram:

| free run | 68 | 69 | 70 | 71 | 72 | 73 | 74 | 75 | 76 | 77 | 78 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| starts below 2^158 | 3,143,699 | 785,892 | 196,349 | 49,104 | 12,292 | 3,139 | 789 | 187 | 44 | 10 | 2 |

Each rung down is almost exactly a factor of 4. That is one-in-four survival per step, right on schedule.

### Cross-check against Build 555

- The [0, 2^154) slice gives free run ≥ 73: **243**, ≥ 74: **59**, ≥ 75: **4**. That is exactly Build 555's counts.
- The four ≥ 75 starts below 2^154 sit at 2^150.77, 2^153.29, 2^153.56 and 2^153.97, all at exactly 75, as before.
- m_70 .. m_75 re-derived from the window equal the archive records.

### The new records (COMPUTER-ASSISTED)

| K | m_K | log2 | free run | starts in window with fr ≥ K |
|---|---|---|---|---|
| 76 | 40678626095601186589256987226355162186771011095 | 154.833 | 76 | 56 |
| 77 | 46815790096987760337188395144690787746364352759 | 155.036 | 78 | 12 |
| 78 | 46815790096987760337188395144690787746364352759 | 155.036 | 78 | 2 |
| 79 | none below 2^158 | > 158 | | 0 |

Each was re-verified in big integers four ways:

- the y chart: free run 76 or 78;
- the W chart: 1 + 75 or 1 + 77 passed tests;
- the cube: the mask sums to W mod 8^67;
- the transducer alone: started from (k_0, ε_0) and never fed W again, it gives 1 + 75 or 1 + 77.

All four agree on every one of the 261,916 corners with free run ≥ 70.

m_77 and m_78 are the same start. One number at 2^155.04 jumps two rungs at once, just as m_73 = m_74 did at 2^148.36 in Build 555. The ladder keeps doing this: a long flat stretch, then a start that overshoots by two.

The ladder tail in log2 m_K:

| K | 60 | 61 | 62 | 63 | 64 | 65 | 66 | 67..69 | 70 | 71..72 | 73..74 | 75 | 76 | 77..78 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| log2 m_K | 117.31 | 121.95 | 122.59 | 124.94 | 128.79 | 129.10 | 129.64 | 135.18 | 140.65 | 142.60 | 148.36 | 150.77 | 154.83 | 155.04 |

At the top, log2 m_K / K = 1.988. The 2-bits-per-rung trend holds through K = 78.

### The universal ceiling through e = 52 (COMPUTER-ASSISTED, exact)

max_(1 ≤ y < 8^e) freerun(y) = max{K : m_K < 8^e}. The record ladder re-derives every archived entry e = 1..51. The new entry is exact because 8^52 = 2^156 sits inside the exhaustive window:

| e | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 | 51 | 52 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ceiling | 60 | 62 | 63 | 64 | 66 | 66 | 69 | 70 | 72 | 72 | 74 | 75 | **78** |

The full table, e = 1..52, is in `raw/B.json`. The e = 52 entry agrees three ways: the record ladder, the window maximum, and the stored value.

### The paid-injection support R_max(52) (COMPUTER-ASSISTED, exact)

- R_oct(52) = max{K − 52 : m_K < 8^52} = 78 − 52 = **26**, and the record m_78 sits inside the shell [8^51, 8^52).
- So R_max(52) = R_oct(52) = **26** with zero slack.
- A direct shell search confirms it. The window is exhaustive for free run ≥ 68 on [2^153, 2^156), and its maximum there is 78.

Free-run histogram inside the e = 52 shell:

| free run | 70 | 71 | 72 | 73 | 74 | 75 | 76 | 77 | 78 |
|---|---|---|---|---|---|---|---|---|---|
| starts in [2^153, 2^156) | 42,918 | 10,759 | 2,658 | 644 | 171 | 40 | 8 | 3 | 1 |

The R_max tail now reads 50 → 24, 51 → 24, **52 → 26**. Build 554's fit, R_max(e) < e/2 + 3.134, gives 29.13 at e = 52, so 26 sits comfortably under it. The measured excess R_max − e/2 is exactly 0 here, against 2.5 at its worst for e ≤ 49 (MEASURED).

## Controls

- **C1 (4/2) and 5x+1:** the harness selftest passes.
- **C2 (TWIN98):** its first differences hit all 8 residues mod 8, not just {0, 1, 7}. The transducer has no state for them, because TWIN98 keeps the whole circle. Rejected.
- **C3 (ghosts):**
  - −5 (W = 0) and −9 (W = −1) on B32, and 7 (W = 3) on B32P, are all fixed points with k = 0.
  - The ladder never counts them: W < 2 is skipped, and 7 is not a B32 fixed point.
- **C4, B32P full:** the ghost 7 free-runs for ever (cap of 4,000 reached), so no finite ceiling or ladder exists. Rejected.
- **C4, B32P ghost-stripped / halo-stripped:** I removed starts ≡ 7 mod 512 (the ghost and its 3-digit octal halo). Even so, the B32 transducer misreads the B32P free run on 5,585 of 19,852 random starts. The law is specific to the relay. Rejected.
- **C4, B52:** first differences break 8k_(t+1) − 9k_t ∈ {−1, 0, 1}. With multiplier 25 the climb is not a 9/8 arc. Rejected.

## What this buys toward the locks

Lock 5a is now a statement about a very small machine. It has two states, three legal residues, and block lengths read off 2-adic valuations in steps of 3. Eternal survival means an infinite chain 9^(L_i) q_i ± 1 = q_(i+1)·8^(L_(i+1)), where every odd part q_(i+1) lands in the right class mod 8.

Each link is roughly a 2-adic coincidence of size 8^(−L) × (1/2) (HEURISTIC). Nothing here proves that the chain has to break (OPEN). But the problem is now "can this specific integer recursion run for ever", with no circle, no tree and no tilt left in it.

The numbers say the ladder keeps its 2-bits-per-rung schedule through K = 78, and the double jumps (73 = 74 and 77 = 78) are part of the rhythm, not anomalies.

## Next weld

The jump law is a map on (q, L, letter). Run it forward as a random-looking 2-adic map and measure the survival per block, not per step. The per-step one-in-four should come out as a per-block law with a clean geometric tail in L.

If that tail is exactly the valuation-multiple-of-3 probability times the right-class probability, then the "energy leak" per block is a fixed constant. That would be the cleanest picture of why eternal survival should cost infinite energy.

## Files

- `scripts/p560a.py`: Stage A. Output: `raw/A.txt`, `raw/A.json`, `raw/records.json` (m_2..m_75).
- `scripts/ladder560.py`: the K0 = 68 driver (calls the 555 engine compiled in /tmp, re-checks every corner).
- `scripts/p560b.py`: Stage B. Output: `raw/B.txt`, `raw/B.json` (new records, ceiling e = 1..52, R_oct and R_max at e = 52).
- `scripts/verify560.py`: verifier. Output: `raw/verify.txt`.
- `raw/big68_deep72.json.gz`: the window's header plus every corner with free run ≥ 72 (16,463 of them). The full ≥ 70 list (46 MB) was used for B.txt and then left in /tmp scratch, which was deleted.
- `raw/exitgate.txt`: exit gate.
