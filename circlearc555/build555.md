# Build 555: the circle-arc picture, the homogeneous W-cube, and the free-run ladder pushed to K = 75

Folder: `circlearc555/`. Scripts: `scripts/audit555.py` (Part A, exact Fractions), `scripts/mitm555.c` + `scripts/ladder555.py` (W-chart search engine and driver), `scripts/report555.py` (Part B tables), `scripts/verify555.py`. Raw: `raw/A.txt`, `raw/A.json`, `raw/B.txt`, `raw/B.json`, `raw/big67.jsonl`, `raw/cross.jsonl`, `raw/verify.txt`.

## The short version

- **New records (COMPUTER-ASSISTED, exact).** The least start with free run at least K, for the three new rungs:
  - `m_73 = m_74 = 459439690290667098762624597509785517104979479`, which is about 2^148.36 and free-runs exactly 74 steps.
  - `m_75 = 2438809037556692686299551550812367980874979067`, about 2^150.77, free run 75.
  - Nothing below 2^154 free-runs 76 steps, so `m_76 > 2^154`.
- **Universal ceiling (COMPUTER-ASSISTED, exact).** `max_(1 <= y < 8^e) freerun(y)` is now known for every e = 1..51, which reaches y < 2^153. The last three entries are 72 (e = 49), 74 (e = 50) and 75 (e = 51).
- **Circle-arc equivalence (PROVED, and audited in exact Fractions with 0 mismatches).** A start survives exactly when one real number β keeps every `β (9/8)^t` within 1/9 of an integer. The audit covered all 71 record minimizers K = 2..72 and 200,000 random starts.
- **Alternating law and mod-8 law (PROVED, audited).** Nonzero values of `s_t = 8 k_(t+1) − 9 k_t` alternate in sign, and the nearest integers `k_t` only ever sit at 0, 1 or 7 mod 8.
- **The homogeneous W-cube and its NOT involution (PROVED, checked exhaustively for K ≤ 12).** The branchless step `((W+1)&7) <= 1`, `W + ((W+1)>>3)` was checked on every W in [−4096, 2^20).
- **The new engine matches the archive.** Run in the W-chart, it reproduces every archived record m_20..m_72: 53 values, 0 discrepancies.
- **One correction to the prompt.** For B52 the surviving arc has half-width **1/25**, not 1/17. The 17 is real, but it is the kick size of the letter, not the arc width. Details are under the controls below.

## A. The circle-arc picture

### The chart

Write `y = 4W − 5`, so W is an integer exactly when y = 3 mod 4. One step of the relay, seen in W, is:

- If W = 0 mod 8 (letter ε = 0): `W' = 9W/8`.
- If W = 7 mod 8 (letter ε = 1): `W' = (9W + 1)/8`.
- Any other residue: the free run ends here.

So `8 W' = 9 W + ε`, and the survival test is "W mod 8 is 0 or 7". Passing K − 1 of these tests is the same as free-running at least K steps in the y chart. Each W-test checks both that the current y is 3 or 7 mod 8 and that the next y is 3 mod 4.

### The real lift (PROVED)

Put `θ_t = (1/9) Σ_(s≥0) ε_(t+s) (8/9)^s`, which always lies in [0, 1], and set `X_t = W_t + θ_t`. Then:

- `9 θ_t = ε_t + 8 θ_(t+1)`.
- So `8 X_(t+1) = 8 W_(t+1) + 8 θ_(t+1) = 9 W_t + ε_t + 9 θ_t − ε_t = 9 X_t`.

The integer chart, with its letter-dependent kicks, sits under one perfectly clean real orbit `X_t = 8 β (9/8)^t`, where `β = X_0/8`. All the branching has been pushed into the tail sum θ.

Where does `β (9/8)^t = X_t/8` sit relative to the integers?

- **Letter 0** (W_t = 0 mod 8): the tail starts with a 0, so θ_t ∈ [0, 8/9]. The fractional part of X_t/8 is then θ_t/8 ∈ [0, 1/9].
- **Letter 1** (W_t = 7 mod 8): θ_t ∈ [1/9, 1], so X_t/8 sits at 7/8 + θ_t/8 ∈ [8/9, 1], which is within 1/9 below an integer.
- **Death** (W_t mod 8 ∈ {1..6}): whatever θ_t ∈ [0, 1] is, X_t/8 sits in [1/8, 7/8] mod 1, at distance at least 1/8 > 1/9 from every integer.

That is the whole equivalence. Surviving means the real orbit `β (9/8)^t` stays inside the symmetric arc of half-width 1/9 around 0 mod 1. Dying means it lands in the forbidden 7/9 of the circle, at least 1/8 away.

- **Infinite horizon.** An eternal positive orbit gives an eternal ε word, hence a β with `||β (9/8)^t|| ≤ 1/9` for all t.
  - Equality at 1/9 needs a tail that is eventually all 1s, which is the ghost W = −1.
  - Distance 0 needs a tail that is eventually all 0s, which is the ghost W = 0.
  - So a positive eternal orbit has strict inequality `0 < ||·|| < 1/9`.
  - Conversely, a β that keeps every `β (9/8)^t` strictly inside the arc defines `W_t = ⌊8 β (9/8)^t⌋`. These satisfy the W-chart step with the letter read off the side of the arc, so they form an eternal orbit.
  - W_0 ≥ 2 gives β ≥ 1/4. The records actually have β > 8/9 (K = 2 gives β ≈ 0.944).
  - A positive β can never land exactly on an integer at some time while staying in the arc. Divide out the powers of 8 and you are left with `k' · 9/8` with 8 not dividing k', which is at least 1/8 from every integer.
- **Finite horizon.** Fix the letters ε_0..ε_(K−2) of a start that passes K − 1 tests. The β values that reproduce it form one open interval:

  `( (W_0 + A)/8 , (W_0 + A + (8/9)^(K−1))/8 )`, with `A = (1/9) Σ_(s<K−1) ε_s (8/9)^s`.

  The unknown tail θ_(K−1) ∈ (0, 1) is exactly the free parameter. The interval for K + 1 sits inside the interval for K and is exactly 8/9 as wide.

### The alternating law and the mod-8 law (PROVED)

Write `β (9/8)^t = k_t + δ_t`, where k_t is the nearest integer and `δ_t = (θ_t − ε_t)/8`. Then:

`s_t = 8 k_(t+1) − 9 k_t = 9 δ_t − 8 δ_(t+1) = (9 θ_t − 8 θ_(t+1))/8 − 9 ε_t/8 + ε_(t+1) = ε_(t+1) − ε_t`.

So s_t is in {−1, 0, +1}, its nonzero values alternate in sign (s = +1 at each 0→1 switch and −1 at each 1→0 switch), and every partial sum stays in {−1, 0, 1}.

Since 8 k_(t+1) = 9 k_t + s_t, we get k_t ≡ −s_t mod 8. That gives the three-state transition law:

- k_t ≡ 0 mod 8 means the letter is held (s = 0).
- k_t ≡ 7 mod 8 forces a 0→1 switch (s = +1).
- k_t ≡ 1 mod 8 forces a 1→0 switch (s = −1).

The four sign cases of (δ_t, δ_(t+1)) are all covered by this one line, because δ is written through θ and ε rather than by cases.

### The audit (COMPUTER-ASSISTED, exact Fractions, `raw/A.txt`)

- **B1, records K = 2..72 (71 minimizers).** For each record I built the exact open interval and checked four interior rationals (at 1/2, 1/1000, 999/1000 and 1/3 of the way across).
  - At every t ≤ K−1, each point gives back the true `W_t = ⌊8 β (9/8)^t⌋`, and `0 < ||β (9/8)^t|| < 1/9` holds for t ≤ K−2.
  - Both endpoints fail, as do points a millionth of the width outside them.
  - The alternating law and the mod-8 law hold at every step.
  - Total failures: **0**. In the 20 cases where the record also survives one more test, the nested-interval check (inside, and exactly 8/9 as wide) holds.
- **B2, 200,000 random starts y = 3 mod 4 below 2^82.**
  - The number of passed W-tests is always freerun − 1.
  - Interval probes pass as in B1.
  - At the death step j, `||β (9/8)^j|| ≥ 1/8` holds at three interior points of the interval.
  - Failures: **0**.
  - Run-length histogram (passed tests: count): 0: 149902, 1: 37450, 2: 9509, 3: 2348, 4: 594, 5: 155, 6: 30, 7: 10, 8: 2. That is the expected one-in-four survival per test.
- **B3, β_K statistics (MEASURED).**
  - `||β_K||` peaks at 0.0976 and averages 0.054. It never touches the 1/9 = 0.111 wall.
  - The density of 1-letters in the record words, over K ≥ 20, averages 0.518 and ranges from 0.345 to 0.757. The records do not lean on one letter.
  - `log2 β_K / K` creeps up to 1.91 at K = 72. That is the same roughly-2-bits-per-step growth the ladder has always shown.
  - The interval at K = 72 is 2^−15.07 wide. The simplest rational inside it has denominator 2^8.69, close to the width^(−1/2) = 2^7.53 you expect from a generic interval. I found no special rational structure in the record intervals.

### Controls

- **C1, the ghosts sit at β = 0 (PROVED).**
  - y = −5 is W = 0 with every letter 0, so θ = 0 and X_0 = 0.
  - y = −9 is W = −1 with every letter 1, so θ = 1 and X_0 = −1 + 1 = 0.
  - B32P's fixed point y = 7 is W = 3. On the 7-branch it steps as `8 W' = 9 W − 3`, so its letter is −3 and θ = (1/9) Σ (−3)(8/9)^s = −3, giving X_0 = 3 − 3 = 0.
  - All three are the trivial orbit β = 0, the one place where "inside the arc forever" costs nothing.
- **C2, TWIN98 has no forbidden arc (PROVED + MEASURED).** Every residue z mod 8 has a legal digit d ∈ [−3, 4], so no class ever dies. Over 20,000 random orbits sampled at 12 times each, `β (9/8)^t mod 1` filled all 72 bins of the circle, with max `||·|| = 0.5000`. This is the counterfeit that any bounded-digit linear argument cannot separate from the real relay, and in the circle picture it simply covers the whole circle.
- **C3, B52 and the half-width (PROVED + MEASURED; this corrects the prompt).**
  - Chart: `V = (17y + 5)/4`. This is an integer exactly when y = 3 mod 4.
  - The two branches become `8 V' = 25 V` and `8 V' = 25 V − 17`. Survival is V ≡ ε mod 8. This was checked on every y = 3 mod 4 below 4·10^5.
  - The real lift is `θ = −(17/25) Σ ε_(t+s) (8/25)^s ∈ [−1, 0]`.
  - Letter 0 needs θ ∈ [−8/25, 0], and letter 1 needs 1 + θ ∈ [0, 8/25]. Divided by 8, both give `||β (25/8)^t|| ≤ 1/25`.
  - Measured: across every surviving step of the sampled B52 orbits, the max distance is exactly 0.04000 = 1/25. The verifier separately runs every y < 80,000 with 4+ steps and gets the same max.
  - So the arc is 1/P on both machines (1/9 and 1/25). The 17 = 25 − 8 is the kick in the V-chart and sets θ's range to [−1, 0], but it never becomes the arc width. The prompt's 1/17 did not reproduce.

## A2. The homogeneous W-cube (PROVED + COMPUTER-ASSISTED)

- **The cube.** Unrolling `8 W_(t+1) = 9 W_t + ε_t` for K − 1 steps and reducing mod 8^(K−1) gives:

  `W_0 ≡ Σ_t ε_t g_t (mod 8^(K−1))`, with `g_t = −8^t · 9^(−(t+1))`.

  - Every survivor below 8^(K−1) is one corner of a 2^(K−1) cube with no offset. In the y chart, the −5 sits in the chart, not the cube.
  - The all-0 corner is 0 (the ghost y = −5), and the all-1 corner is 8^(K−1) − 1 (the ghost y = −9).
  - Checked: all 4094 corners for K = 2..12 read back their own mask under the step. For K ≤ 9 the cube equals the full survivor set below 8^(K−1), found by scanning.
- **NOT involution.**
  - `W_0(ε) + W_0(not ε) ≡ Σ g_t = W_0(all 1s) ≡ −1`.
  - Both residues lie in [0, M) with M = 8^(K−1), so their sum lies in [0, 2M − 2] and must equal M − 1.
  - M is a power of two, so this is the same as `(M − 1) xor W_0(ε)`.
  - Checked exhaustively for K ≤ 12, and on 3000 random masks for K = 13..75 (plus 200 more at K = 75 in the verifier).
- **Branchless step.**
  - `(W + 1) & 7 ≤ 1` is exactly "W ≡ 7 or 0 mod 8".
  - When W ≡ 7, `(W + 1) >> 3 = (W + 1)/8` and `W + (W + 1)/8 = (9W + 1)/8`.
  - When W ≡ 0, `(W + 1) >> 3 = W/8`.
  - Checked on every W in [−4096, 2^20). For W ≥ 1 it is checked directly against the B32 step through y = 4W − 5.

## B. Part B: the ladder past K = 72

### The engine

`scripts/mitm555.c` is the archive's 256-bit, 4-limb packed join from `calendarzero544/scripts/mitm544.c`, copied verbatim. The prefetch-ring fix is kept as it is. The only change is the cube width: with the `W` flag it works mod 2^(3K−3) instead of 2^(3K−1), with r0 = 0. That saves 2 bits, and the −5 offset disappears.

The driver `ladder555.py` takes every corner the join returns and re-checks it three ways in Python big integers:

1. It is the cube corner of its switch mask.
2. The branchless W-step runs K − 1 steps and reads exactly that mask.
3. y = 4W − 5 free-runs at least K steps in the y chart.

The corners W < 2^BW are exactly the survivors of K − 1 tests below 2^BW, so the ladder read from them is exact inside the window.

### Cross-check against the archive (COMPUTER-ASSISTED)

Runs K0 = 21, 27, 34, 41, 47, 48, 55, 61, 67, with windows from 2^56 up to 2^154. K = 20 sits below the engine's 58-bit bucket key, so it comes from the full 2^19-corner cube instead. The engine reproduces the archive's exact m_K for **every K = 20..72 (53 values, 0 discrepancies)**.

### The big run: K0 = 67, window y < 2^154

- 1,050,249 corners.
- Table build 74 s, join 1751 s, 4 threads, 9.4 GB.
- The ghost W = 0 is listed, as it must be.

| K | m_K | log2 m_K | free run of m_K | starts below 2^154 with free run ≥ K |
|---|---|---|---|---|
| 67–69 | (archive) | 135.18 | 69 | 1,050,248 / 262,855 / 65,568 |
| 70 | (archive) | 140.65 | 70 | 16,316 |
| 71–72 | (archive) | 142.60 | 72 | 4,095 / 1,012 |
| **73** | `459439690290667098762624597509785517104979479` | **148.36** | 74 | 243 |
| **74** | same start | **148.36** | 74 | 59 |
| **75** | `2438809037556692686299551550812367980874979067` | **150.77** | 75 | 4 |
| 76 | none below 2^154 | > 154 | | 0 |

- The four starts below 2^154 that free-run at least 75 steps are at 2^150.77, 2^153.29, 2^153.56 and 2^153.97. All four stop at exactly 75.
- m_73 lands just above the archive's lower bound m_73 > 2^148, at 2^148.36. The archive's bound was tight to within 0.4 bits.
- The jump from m_72 (2^142.60) to m_73 (2^148.36) is 5.8 bits for one rung. Together with the 5.5-bit jump at K = 70, these big jumps are where the ladder catches up with its 2-bits-per-step trend line. At K = 75, log2 m_K / K = 2.01.
- K = 75 itself (window to 2^156) was not run as a separate K0 = 75 pass. The K0 = 67 run already covers K = 75 completely below 2^154, and a 2^156 window would only add the 2-bit strip [2^154, 2^156) for m_76. I left that out rather than spend another 30+ minutes of the 4 cores (OPEN, easy).

### The universal ceiling table (COMPUTER-ASSISTED, exact)

`max_(1 ≤ y < 8^e) freerun(y) = max{K : m_K < 8^e}`. It is exact for e ≤ 51, because 8^51 = 2^153 sits inside the exhaustive window.

| e | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ceiling | 1 | 3 | 5 | 5 | 7 | 9 | 10 | 11 | 15 | 15 | 19 | 19 | 19 |

| e | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ceiling | 21 | 23 | 24 | 25 | 26 | 28 | 30 | 32 | 33 | 35 | 35 | 37 | 39 |

| e | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 | 39 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ceiling | 39 | 41 | 43 | 44 | 46 | 46 | 49 | 51 | 51 | 55 | 55 | 57 | 58 |

| e | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 | 51 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ceiling | 60 | 62 | 63 | 64 | 66 | 66 | 69 | 70 | 72 | 72 | **74** | **75** |

This extends the archive's ceiling from 2^108 (e = 36) to 2^153. With the octal bijection from Build 554, two more shells of the paid-injection support come for free:

- m_74 ∈ [2^147, 2^150), so `R_max(50) = 24`.
- m_75 ∈ [2^150, 2^153), so `R_max(51) = 24`.

In both, R_max equals R_oct, with zero slack.

## What this buys toward the locks, and what it does not

- The circle picture puts the binary letter gap, the thing a bounded-digit linear argument cannot see, directly into geometry. The real relay keeps a symmetric 2/9 of the circle, while TWIN98 keeps all of it. Any argument that closes the strict wall has to use the arc width 1/9 < 1/8, because that is the only thing separating the two in this picture.
- The alternating law says the nearest-integer sequence k_t is pinned to three residues mod 8 and moves by an almost exact ×9/8. That is a very rigid object, and it is the natural next target. The question is whether `β (9/8)^t` can thread a 2/9 arc for ever. Nothing here answers it (OPEN).
- The ladder grows at about 2 bits per rung through K = 75. The slope-to-support law from Build 554 turns that into R_max(e) ≤ e/2 + O(1) on every computed shell (MEASURED, not PROVED, beyond the window).

## Exit gate

- `scripts/verify555.py`: all PASS (`raw/verify.txt`).
- Name scan: 0 hits on this file.
- Harness selftest: PASSED.
- `/tmp` binaries are deleted at the end of the round. Archive check for builds 1..553: 10,044 files, 0 changes (`raw/exitgate.txt`). Key 7.1 arena 222/222.
