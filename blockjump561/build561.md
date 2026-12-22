# Build 561: block jump (Lock 5a)

**Short version: Build 560's "next weld" is done. The block-jump law, rewritten in u_i = (q_i + s_i)/8, is a clean 2-adic map, and it has an exact survival law: a closed block of length L costs exactly 8^(−L), so 6/7 of survivors die at every switch, and block lengths are independent from switch to switch.** All of that is PROVED and audited on every record orbit K = 2..78 with zero exceptions.

Three of the prompt's formulas needed fixing on the way. Each fix is small and PROVED:

- The valuation lock has a third case.
- The B-block unrolled identity had its powers of 8 shifted.
- u_i = 0 happens a few more times than expected, always at the very start of an orbit.

Every eventually periodic block pattern is ruled out for positive orbits (PROVED). The long search to y < 2^161 is in Stage B below.

No 6/7 claim. The verifier gives **26 PASS, 0 FAIL** (`raw/verify.txt`).

---

## Stage A: the reduced block-jump map

### A1. Λ(L) and the reduced equation (PROVED)

Λ(L) = (9^L − 1)/8 = 1 + 9 + … + 9^(L−1).

- **Mod 8:** every 9^j is 1, so Λ(L) ≡ L mod 8.
- **Valuation:** (1 + 8)^L − 1 = 8L + C(L,2)·64 + …, and every later term has strictly more factors of 2. So v2(Λ(L)) = v2(L) exactly. Checked for L ≤ 4096.

Build 560's closed blocks all have q_i ≡ −s_i mod 8, so u_i = (q_i + s_i)/8 is an integer. Substitute q_i = 8u_i − s_i and q_(i+1) = 8u_(i+1) + s_i into 9^(L_i) q_i + s_i = q_(i+1) 8^(L_(i+1)) and divide by 8:

  **9^(L_i) u_i − s_i Λ(L_i) = 8^(L_(i+1) − 1) (8u_(i+1) + s_i).**

A bonus fell out: the left side is exactly the k-value that opens block i+1. So N_i = 9^L u − sΛ(L) is the next block's starting k, and the reduced equation is just the valuation law read one block later.

Audited on all 77 record orbits K = 2..78: 1,468 closed blocks and 1,391 consecutive jumps, 0 exceptions.

**u_i = 0.** u_i = 0 exactly when q_i = 1 and s_i = −1, which is a block of ones opening at k = 8^(L−1). The prompt expected that only at a length-1 flat entry. The records show it 5 times:

- (K, block, L, k) = (2, 0, 1, 1), (3, 0, 1, 1), (4, 1, 2, 8), (5, 1, 2, 8), (7, 1, 4, 512).
- It always happens in block 0 or 1 of a short record.
- The block after it has u' = (Λ(L) + 8^(L'−1))/8^(L') > 0, so it never happens twice running.
- Past the first two blocks, every record has u ≥ 1 (MEASURED).

### A2. The gate, the lock, and the 1/7 law (PROVED)

**Mod-8 gate.** Reduce mod 8 with 9 ≡ 1 and Λ ≡ L:

- Next block has length 1 ⟺ u_i ≡ s_i(L_i + 1) mod 8. Then u' = (N − s)/8.
- Next length ≥ 2 ⟺ u_i ≡ s_i L_i mod 8, **and** v2(N) = 3(L' − 1), **and** N/8^(L'−1) ≡ s mod 8.
- The other 6 of the 8 classes die on the first step of the next block.

Audited: 758 length-1 jumps and 633 longer jumps, all correct.

**Valuation lock, corrected.** If L' ≥ 2 then v2(9^L u − sΛ) = 3(L' − 1). When v2(u) ≠ v2(L), the valuation of the difference is min(v2 u, v2 L), which gives three cases:

| case | conclusion |
|---|---|
| v2(L) < 3(L'−1) | v2(u) = v2(L) exactly |
| v2(L) > 3(L'−1) | v2(u) = 3(L'−1) exactly |
| v2(L) = 3(L'−1) | v2(u) ≥ v2(L) |

The prompt's version folded the middle case into the first. The middle case needs v2(L) ≥ 4, so L ≥ 16. For every L ≤ 7 the first case holds, and the gate alone already forces it. All 633 longer record jumps are in the first case, and all agree.

**Per-block measure.** Fix (L, s). "The next block has length exactly L'" is one congruence: 9^L u − sΛ ≡ s·8^(L'−1) mod 8^(L'). Since 9^L is a unit, it picks out **one residue class of u mod 8^(L')**, with 2-adic measure **8^(−L')**.

- **The 1/7 law:** the classes are disjoint, so P(the next block closes) = Σ_(L'≥1) 8^(−L') = **1/7**. Of the survivors entering a switch, **6/7 die.**
  - Of those, 6/8 die on the very first step (the gate).
  - The rest die mid-block, when a valuation is not a multiple of 3 or the odd part lands in the wrong class.
- **Independence:** on the class u ≡ c mod 8^(L'), writing u = c + 8^(L')v gives u' = u'(c) + 9^L v, which is uniform again. So block lengths are **i.i.d.** with P(L' = l) = 8^(−l), and a chain of blocks with lengths l_1..l_B has measure 8^(−(l_1+…+l_B)) = 8^(−steps).
  - Exact count: over all u mod 8^4, every L ≤ 8 and both signs give exactly 8^(4−L') residues for each L'.
  - The verifier re-checks that the next u' sweeps every residue mod 64 once.
- **Bit accounting:** 8^(−L) = 4^(−L)·2^(−L).
  - The 4^(−L) is the usual one-in-four survival per step.
  - The 2^(−L) pays for naming this block's letters.
  - Summing 8^(−K) over all 2^K letter words of length K gives exactly 4^(−K), the archive's rate.
  - Per closed block: E[L | closed] = 8/7 steps, at a price of log2 7 ≈ 2.81 bits.

**What the records do (MEASURED).** Conditioned on surviving K steps, every word has the same measure 8^(−K), so the surviving word is uniform among all compositions of K. Interior block lengths should then look like fair-coin runs, P(l) = 2^(−l), and **not** like the unconditioned 7·8^(−l) law (0.875, 0.109, …).

On 1,391 interior record blocks:

| l | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| records | 0.545 | 0.205 | 0.124 | 0.069 | 0.030 | 0.017 |
| 2^(−l) | 0.500 | 0.250 | 0.125 | 0.062 | 0.031 | 0.016 |

The records look like coin flips because survival conditioning turns the 1/7 law into a uniform word. That matches the archive's old finding that record corners sit exactly where fair coins put them.

The distribution of u mod 8 is lopsided toward 2 and 6, as the gate predicts: with L = 1 dominant, u ≡ s(L+1) = ±2 or sL = ±1. Counts: {0: 6, 1: 182, 2: 309, 3: 184, 4: 135, 5: 141, 6: 332, 7: 174}.

### A3. The B-block unrolled identity, corrected (PROVED)

  **q_(B+1) · 8^(L_2 + … + L_(B+1)) = 9^(L_1 + … + L_B) q_1 + s_1 Σ_(i=1..B) (−1)^(i−1) 9^(L_(i+1) + … + L_B) 8^(L_2 + … + L_i).**

At B = 1 this is the jump law itself. The prompt's 8^(L_1+…+L_i) and 8^(L_1+…+L_(B+1)) fail already at B = 1. Checked on 7,258 chains (B = 1..6) in the records.

### A4. Eventually periodic block patterns carry no positive orbit (PROVED)

Suppose that from some block on the lengths repeat with period p (take p even so the signs repeat too). Over one period the reduced map composes to u ↦ (9^M u + c)/8^M with M = ΣL, and its fixed point f is rational.

Since u_(i+np) − f = (9/8)^(Mn)(u_i − f), the integer D(u_i − f) (D the denominator of f) is divisible by 8^(Mn) for every n, so it is 0. Hence u repeats exactly at every period.

But k climbs strictly once k ≥ 2, so q at the same phase strictly grows and u can't repeat. The only way out is k ≤ 1 for ever, which is bounded W: the ghosts.

So **no eventually periodic block pattern, including eventually constant L, carries an eternal positive orbit.** As an illustration, the 544 period-2 and period-4 patterns with lengths ≤ 4 have fixed points in [−1/8, 1/8], none of them zero and none an integer. The periodic orbits live only in the 2-adics.

### A5. Controls

- **B32P:** 8W' = 9W − 3ε, surviving on W ≡ 0 or 3. The B32 block valuation law fails on **18,403 of 18,403** closed B32P blocks. These were sampled from the B32P cube (= −3 × the B32 cube) and lifted to positive starts. The ghost W = 3 sits at k = 0 in a 1-block that never closes. Ghost-stripped and halo-stripped B32P orbits are still B32P orbits, so the same failure applies to them.
- **TWIN98:** 3 is a positive fixed point, so k = 0 for ever, no block ever closes, and the map never runs.
- **B52:** passes the 2-adic algebra. Λ_25(L) ≡ 3L mod 8, v2 is still v2(L), and the 1/7 count survives because 25 is a unit. What separates B52 is the real place: its growth is 25/8 per step and its first differences break 8k' − 9k ∈ {−1, 0, 1}. The 2-adic block map alone can't tell B52 from B32, which is a useful warning.
- **C1 (4/2) and 5x+1:** the harness selftest passes.
- **C3:** −5 and −9 are fixed.

## Stage B: the K0 = 69 push to y < 2^161 (COMPUTER-ASSISTED)

### The run

The RAM check came first. A full K0 = 69 table is still the 2^30-entry high half, about 9.5 GB, same as K0 = 68. The low half just doubles to 2^38, so time doubles, not memory. The real risk was the hit buffer: I expected about 8.4 million corners, right at the old 2^23 = 8,388,608 limit.

So `mitm561.c` is the 555 engine verbatim except for the buffer, raised to 2^24. That was the right call: the run returned **8,390,443 corners**, 1,835 more than the old buffer could hold. It took 4,713 s (79 min) on 4 cores.

- Window: W < 2^159, so y < 2^161. That covers e = 53 (8^53 = 2^159) with room to spare.
- 0 driver re-check failures. The ghost W = 0 was listed and skipped.

| free run | 69 | 70 | 71 | 72 | 73 | 74 | 75 | 76 | 77 | 78 | 79 | 80 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| starts below 2^161 | 6,293,853 | 1,572,828 | 392,815 | 98,234 | 24,585 | 6,050 | 1,566 | 387 | 91 | 22 | 8 | 3 |

Each rung down is a factor of 4 almost exactly, to the top. That is one-in-four per step, which is the 1/7-per-block law summed over words.

### Four-way re-check

All 130,946 corners with free run ≥ 72 were re-verified in big integers four ways:

- the y chart;
- the cube corner of the mask;
- the W chart;
- **the block chart.** This one uses only block arithmetic: multiply k by (9/8)^h inside a block, then open the next block at k' = 9^L u − sΛ(L) by the reduced equation.

The block chart and the W chart agree on every corner. The y chart is always exactly one step longer, because the first y step is free.

### Cross-check against Build 560 (bit for bit)

On [0, 2^158) the 16,463 corners with free run ≥ 72 are **exactly** Build 560's 16,463 starts, the same integers. Bin by bin that is 12,292 / 3,139 / 789 / 187 / 44 / 10 / 2 for free run 72..78, and m_72..m_78 re-derive unchanged.

### New records

| K | m_K | log2 | free run | window starts with fr ≥ K |
|---|---|---|---|---|
| **79** | 570406097452873351190171963131646762931478509563 | 158.643 | 79 | 11 |
| **80** | 2106999183731452544743782705174244712667483734007 | 160.528 | 80 | 3 |
| 81 | none below 2^161 | > 161 | | 0 |

Both were re-verified directly. The ladder tail, as log2 m_K, is:

  70: 140.65, 71–72: 142.60, 73–74: 148.36, 75: 150.77, 76: 154.83, 77–78: 155.04, **79: 158.64, 80: 160.53**.

At the top, log2 m_K / K = **2.007**. After the double jump at 77 = 78, the ladder paid it back with two single rungs of 3.6 and 1.9 bits. It's right back on the 2-bits-per-rung line.

### C(53) and R_max(53)

- **C(53) = 79** (y < 2^159). That comes two ways, from the record ladder and from the window maximum. Entries e = 1..52 re-derive unchanged.
- **R_oct(53) = 79 − 53 = 26.** m_79 sits inside the shell [8^52, 8^53).
- A direct shell search on [2^156, 2^159) gives a maximum free run of 79, so **R_max(53) = 26**, with zero slack. The window is exhaustive for free run ≥ 69.
- The R_max tail now reads 50 → 24, 51 → 24, 52 → 26, **53 → 26**.

Free runs inside the e = 53 shell (≥ 72): 21,522 / 5,450 / 1,335 / 331 / 72 / 16 / 2 / 1 for 72..79.

## What this buys toward the locks

The block map is a 2-adic machine with an exact, memoryless survival law: per block, 1/7 live, with length l at probability 8^(−l). In that picture every block-length sequence has exactly one 2-adic orbit, the eternal orbits form a fractal dust of measure zero, and the periodic ones sit in (−1/8, 1/8), on the wrong side of the integers.

Lock 5a asks whether that dust contains a positive integer, and at the referee's strength whether the first time it fails is at height 4^K. The 2-adic side is now completely understood. Everything left is the real place: k_t ≈ β(9/8)^t has to keep threading the gate classes.

B52 passing the 2-adic algebra is a warning: whatever closes Lock 5a for B32 has to use something B52 doesn't share, and the obvious candidate is the 9/8 real-place growth.

## Next weld

Couple the block map to the real place. With u_i known 2-adically to 3(L'+1) bits per block, the real size of u_i (about β(9/8)^(t_i)/8^(L_i)) fixes its top bits. Survival for B blocks means the low bits of an integer of size (9/8)^t land in a set of measure 7^(−B).

The concrete test is to count, for each t, how many integers in the real window [β(9/8)^t, β(9/8)^t + 1) have u-residues in the surviving 2-adic class. That is the place where 4^K could become a theorem.

## Files

- `scripts/p561a.py`: Stage A. Output: `raw/A.txt`, `raw/A.json`.
- `scripts/mitm561.c`: circlearc555's join engine, verbatim except for a hit buffer of 2^24. Compiled and run in /tmp.
- `scripts/ladder561.py`: driver, a copy of 560's with a configurable deep threshold.
- `scripts/p561b.py`: Stage B, including the 4-way re-check with the block chart. Output: `raw/B.txt`, `raw/B.json`.
- `scripts/verify561.py`: verifier. Output: `raw/verify.txt`.
- `raw/big69_deep72.json.gz`: the window header plus every corner with free run ≥ 72.
- `raw/exitgate.txt`: exit gate.
