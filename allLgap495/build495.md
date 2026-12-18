# Build 495: the swap-gap d₀ ≥ 3 by size on 45–80% of all slices forever, exactly on every slice to L = 5000, and no new cycles to L = 50

**Folder:** `allLgap495/`. **Read-only deps:** `swapgap466/` (the d = 2 reduction and the yardstick), `swapwalk428/`, `divgap379/`, `reposync411/`, `harness294/`.

## Scripts

| script | what it does |
|---|---|
| `scripts/d2scan495.py` | every floor/ceil slice 9 ≤ L ≤ LMAX: the size lemma first, then an exact residue-hash test on the close strip (O(U + L) per slice) |
| `scripts/mitm495.c` | E2 engine: meet-in-the-middle over the two halves of the parity word, exact 128-bit residues mod \|D\| |
| `scripts/cycles495.py` | E2 driver: runs the engine (or the same split in pure Python), rebuilds every hit in big integers, re-runs the map, names the cycle and its minimal period |
| `scripts/verify495.py` | 12 checks, including a lethal control |

## Headlines

1. **The size lemma is PROVED and covers a fixed share of all slices for every L.**
   - Suppose |D| = |2^L − m^U| > m^(U−1) + 2^(L−2). Then every candidate m^a ± 2^b, with 1 ≤ a ≤ U − 1 and 1 ≤ b ≤ L − 2, satisfies 0 < |m^a ± 2^b| < |D|.
   - So |D| divides none of them, and d₀ ≥ 3 on that slice with no computation.
   - The share of slices it covers is **45.2% for 3x+1, 71.5% for 5x+1 and 79.5% for 7x+1**, and stays put as L grows.

   The queue hoped for 90%+. The honest number for 3x+1 is 45%, because half its slices are close collisions in the size sense.
2. **The close strip is closed exactly out to L = 5000 (COMPUTER-ASSISTED).**
   - Hash the residues ±2^b mod |D| and walk m^a mod |D|. That costs O(U + L) per slice, not O(U·L).
   - It clears all 9,984 floor/ceil slices with 9 ≤ L ≤ 5000 for each of m = 3, 5 and 7, with **zero candidates**.
   - Compute time was 38 s, 20 s and 13 s.

   So d₀ ≥ 3 holds on every floor/ceil slice up to L = 5000, extending 466's L ≤ 65 by a factor of 77.
3. **E2: exact cycle scan, L = 3..50, both ring sides, 3x+1 and 5x+1 (COMPUTER-ASSISTED).**
   - Every word on every floor/ceil slice with D | N(w) was found by meet-in-the-middle and rebuilt exactly.
   - **The only cycles are the known small ones and their repeats:**
     - for 3x+1: 1 (period 2), −5 (period 3) and −17 (period 11);
     - for 5x+1: 1 (period 5), 13 and 17 (period 7), and −1 (period 2).
   - **No primitive cycle with 12 ≤ L ≤ 50.**
   - **The "found" column next to 466's yardstick is 0 at every L = 35..42**, against a cumulative calibrated expectation of 1.046 for 3x+1 positive at L ≤ 40. Seeing 0 was a 35% event under independence, and it happened.

## P0. The size lemma (PROVED)

**Setup (466).** A swap-distance-2 collision on slice (L, U), with D = 2^L − m^U, forces |D| | 3 or |D| | (m^a + s·2^b) with s = ±1, 1 ≤ a ≤ U − 1 and 1 ≤ b ≤ L − 2.

**The lemma.**
- m is odd and a ≥ 1, so m^a is odd. 2^b is even, so m^a + s·2^b is odd and in particular **not 0**.
- Its size is at most m^(U−1) + 2^(L−2).
- So if |D| > m^(U−1) + 2^(L−2), the candidate is a nonzero integer smaller than |D| in absolute value, and **|D| cannot divide it**. For L ≥ 9 we also have |D| > 3, so the "|D| | 3" branch is dead too. ∎

**Where it applies.** Write r = m^U/2^L.
- On a floor slice (r < 1), the lemma needs 2^L − m^U > m^U/m + 2^L/4, which is **r < (3/4)/(1 + 1/m)**.
- On a ceil slice (r > 1), it needs m^U − 2^L > m^U/m + 2^L/4, which is **r > (5/4)/(1 − 1/m)**.

log₂r runs evenly across its range as L grows, so the predicted shares are:

| m | floor share | ceil share | predicted total | measured to L = 5000 |
|---|---|---|---|---|
| 3 | 0.476 | 0.428 | **0.452** | 0.452 |
| 5 | 0.708 | 0.723 | **0.715** | 0.715 |
| 7 | 0.778 | 0.812 | **0.795** | 0.795 |

The bigger m, the more slices the lemma eats. 3x+1 is the hardest case, which matches 466's picture that 3x+1 is the "rich" ring.

**The close strip.** On the other 55% (for m = 3), size alone can't decide. The candidate can be k·|D| for small k. `d2scan495.py` stores every ±2^b mod |D| in a hash and walks m^a mod |D|, a ≤ U − 1, looking it up. One pass per slice, exact big integers. **Result (`raw/E1_d2_m{3,5,7}_L5000.txt`): no candidate on any slice, 9 ≤ L ≤ 5000, for m = 3, 5 and 7.**

**The lethal control.** The same residue test does fire where 466 found algebra candidates. On (8, 5), |D| = 13 divides several m^a ± 2^b. So the test is live, and the silence above is real.

**What is still OPEN.** A proof for the close strip at every L. The obstruction looks arithmetic: m^a ≡ ∓2^b (mod D) with both exponents one step short of (U, L). The size lemma turns half the problem into a one-liner for all L, and the computer has the rest to L = 5000.

## E2. Cycles on the slices (`raw/E2_cycles_m3_L3_50.txt`, `raw/E2_cycles_m5_L3_50.txt`)

**Method.**
- A parity word with ones at k₁ < … < k_U is a cycle pattern exactly when D | N(w) = Σ_j m^(U−j)·2^(k_j). The cycle start is then x₀ = N(w)/D: positive on floor slices, negative on ceil slices.
- Split the positions at H = L/2. Building a half from the bottom up, each new top one maps S ↦ m·S + 2^p, so N = m^(u₂)·S_low + S_high.
- Sort the low residues and look up −S_high. That is one hash join per split u₁ + u₂ = U.
- The C engine and the pure-Python split agree on every 3x+1 slice L = 3..24 (`verify495.py`).
- Every hit is rebuilt in Python big integers and run through the map for L steps. Its minimal period and the smallest |value| on its orbit name the cycle.

**Results, every floor/ceil slice for L = 3..50.**

| map | cycles seen (smallest member, period) | where they show up | primitive cycles with L ≥ 12 |
|---|---|---|---|
| 3x+1 | (1, 2), (−5, 3), (−17, 11) | repeats at L = 4, 6 / 3, 6, 9, …, 27 / 11, 22, 33, 44 | **0** |
| 5x+1 | (1, 5), (13, 7), (17, 7), (−1, 2) | repeats at L = 5, 10, …, 30 / 7, 14, …, 49 / 4, 6, …, 14 | **0** |

**The found column for 466's yardstick.** On 3x+1, L = 35..42, all 16 slices (8 positive, 8 negative) have zero words with D | N(w). So **0 primitive cycles**, against 466's calibrated expectation of 0.178 added over L = 35..40 on the positive side, and 1.046 cumulative from L = 1. The positive side to L = 50 is empty too: the trivial cycle's repeats sit at U = L/2, never on a floor slice past L = 4.

**Reading it (HEURISTIC).** The yardstick said "about one cycle's worth of chance by L = 40." The exact scan says none came, which matches every other look so far. The yardstick grows by about 0.025 per L, so pushing the scan to L = 60 would add roughly 0.25 more expectation. The engine is limited by memory (C(30, 15) ≈ 1.5·10⁸ residues per half at L = 60), not by arithmetic. Splitting each half once more would get there.

## Verification

`python3 -I -B scripts/verify495.py` gives **12/12 PASS** (`raw/verify.txt`). The checks:
- the size lemma on 3,000 random instances, and the nonzero argument;
- the three L = 5000 scans with zero candidates and shares matching the prediction;
- a rerun to L = 1200;
- the lethal control on (8, 5);
- C equals pure Python on L ≤ 24;
- every cycle found is a known one, and each re-runs to itself;
- 0 primitive cycles on all 16 slices of L = 35..42.

The harness selftest is in `raw/harness.txt` and the name scan in `raw/namescan.txt`.

## Claim ledger

| claim | tag |
|---|---|
| size lemma: \|D\| > m^(U−1) + 2^(L−2) ⇒ no d = 2 collision on that slice | PROVED |
| the lemma covers 45.2% / 71.5% / 79.5% of floor/ceil slices (m = 3 / 5 / 7) | MEASURED to L = 5000, matching the predicted shares |
| d₀ ≥ 3 on every floor/ceil slice with 9 ≤ L ≤ 5000, m = 3, 5, 7 | COMPUTER-ASSISTED (exact residues) |
| d₀ ≥ 3 for all L | OPEN (half PROVED by size for all L; the close strip is computer-checked to 5000) |
| no primitive cycles on floor/ceil slices 12 ≤ L ≤ 50 of 3x+1 and 5x+1, either sign | COMPUTER-ASSISTED |
| found = 0 at L = 35..42 against the calibrated 1.046 (L ≤ 40) | COMPUTER-ASSISTED + HEURISTIC (the expectation) |

## Next doors

1. **A second size layer for the strip.** On the strip, any hit must equal k·|D| with |k| ≤ (m^(U−1) + 2^(L−2))/|D|. For each small k, m^a ± 2^b = k·D is a two-term exponential equation with a fixed right side. Equations like that can be handled by looking at them mod small powers of 2 and m, which may close the strip for good.
2. **Push the cycle scan to L = 60** with a four-way split.
