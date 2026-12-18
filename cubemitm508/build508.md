# Build 508: Lock 5a. The triangular sorted-window join takes the exact free-run ladder from K = 44 to K = 60. K = 44 drops from 140 s to 0.3 s. The slope doesn't budge: log₂ m_K/K sits at 1.96–2.05 all the way out, with a fit of 1.997·K over K = 20..60. The bi-base (9, 8) clamp has two ends, but they describe one set. The 3-adic end is a mirror cube of its own, and it picks the same champion run every time

Folder: `cubemitm508/` (`scripts/`, `raw/`, this file). The relay is the B₃,₂ y-chart from 447/479:

- letter L: y ≡ 3 mod 8 ↦ (9y + 5)/8;
- letter L′: y ≡ 7 mod 8 ↦ (9y + 9)/8;
- a step is *free* when y ≡ 3 mod 4.

m_K is the least positive y with K consecutive free steps, which is the bottom corner of the projected hypercube

> F_K = {(−5 + Σ_(t=0..K−2) ε_t·D_t) mod 2^(3K−1)},  D_t = −4·8^t·9^(−(t+1)).

The lethal control is B32P, (+5, −7). Its L′ letter has the positive fixed point y = 7.

**Read-only deps used:** `aperiodic479/` (the cube law), `freecarry447/` (the ladder to K = 44, the thing to match), `cofactor475/` and `key6milestone500/` (context only), `reposync411/` (name scan), `harness294/` (selftest). Nothing outside `cubemitm508/` was written. C binaries were compiled into `/tmp`, and Python ran as `python3 -I -B`.

| file | what it does |
|---|---|
| `scripts/mitmcube508.c` | The sorted-window join. 192-bit limbs, 4 threads. The high switches go in a stored list sorted by their top 64 bits (at most 2²⁶ entries, about 1.6 GB peak). The low switches are streamed in Gray-code order, and each low sum scans exactly the key window its partner has to land in. Every candidate gets re-checked in full 192-bit arithmetic. |
| `scripts/ladder508.py` | Driver. Feeds the generators to the C engine, then re-checks every returned corner in Python big integers (it's a cube corner of its switch mask, and the integer really free-runs K steps with that letter word). Writes one line per K. |
| `scripts/table508.py` | Ladder table, fit, the over-delivery shadow and the switch statistics (`raw/E1_table.txt`, `raw/E1_table.json`). |
| `scripts/p0e2_508.py` | P0 triangular split identity and E2 bi-base analysis (`raw/P0_split.txt`, `raw/E2.txt`, `raw/p0e2.json`). |
| `scripts/verify508.py` | `raw/verify.txt`. |

---

## The short version

### 1. Your triangular divisibility is exactly right, and it's what makes the join cheap (PROVED + checked)

D_t is 8^t times −4 times a unit, so **2^(3t+2) divides D_t exactly**: the factor is exactly 2^(3t+2), with nothing beyond it. Fix the low H switches and you've frozen the bottom 3H + 2 bits of the corner, L_low = R_H mod 2^(3H+2). You've also fixed a carry U_low = ⌊R_H/2^(3H+2)⌋ into the bits above. The upper switches then act on the shifted word:

> ⌊r/2^(3H+2)⌋ = (U_low + Σ_(t≥H) ε_t·D_t/2^(3H+2)) mod 2^(3(K−1−H)).

One small fix to the queue's version: the width of the upper window is **3(K − 1 − H)** bits, not 3(K − 1 − H) − 3. The total width is 3K − 1, and you take away 3H + 2, which leaves exactly 3(K − 1 − H). I checked the split on **2,652/2,652** random corners per relay (K = 20..36, every H), on both B₃,₂ and B32P (`raw/P0_split.txt`).

### 2. The engine: a top-bit window join instead of branch-and-bound

Here's the mechanical picture. Split the switches into a low half a and a high half b, so r = (a + b) mod 2^n with n = 3K − 1. For r to land below a bound B, the high sum has to sit in the window b ∈ [−a, −a + B) mod 2^n. Now take keys to be the top 64 bits, key(x) = ⌊x/2^(n−64)⌋. That map is monotone, so scanning the key range [key(−a), key(−a + B − 1)] can't miss anything. It does let in a few near-misses, and the full 192-bit re-check throws those away. So the join is **exhaustive by construction**. It's also cheap: one bucket lookup per low sum, and almost no false candidates (2 extra per K in practice).

- **P0 regression:** **25/25** exact agreement with freecarry447's m_K for K = 20..44.
- **K = 44 now takes 0.3 s** (447 took 140 s and 1.09·10⁹ nodes).
- **B32P returns m_K = 7 at every K = 20..36.** The ghost sits at the bottom of its cube, and the join finds it every time.

I didn't need the leaf-shortcut pruning at all. The join beats it outright, so the engine doesn't use it.

### 3. The ladder to K = 60 (COMPUTER-ASSISTED, exact)

| K | m_K | log₂ m_K / K | r₍₂₎/m_K | r₍₃₎/m_K | join wall |
|---|---|---|---|---|---|
| 45 | 2,789,830,818,430,261,461,149,163,031 | 2.026 | 1.125 | 2.07 | 0.5 s |
| 46 | (same) | 1.982 | 7.63 | 7.79 | 0.7 s |
| 47 | 96,474,742,645,004,708,750,749,482,999 | 2.049 | 1.189 | 1.31 | 1.0 s |
| 48 | 201,003,484,155,015,734,313,821,050,619 | 2.028 | 1.125 | 3.55 | 1.3 s |
| 50 | 911,123,454,652,239,510,247,327,973,143 | 1.991 | 1.122 | 1.44 | 2.7 s |
| 52 | 41,250,215,899,347,261,852,298,372,856,027 | 2.020 | 1.125 | 1.29 | 6.0 s |
| 54 | 154,533,117,589,187,436,324,128,294,917,655 | 1.980 | 1.125 | 6.87 | 13 s |
| 56 | 15,258,678,929,503,341,781,538,059,388,576,219 | 2.028 | 1.044 | 1.09 | 34 s |
| 58 | 154,969,264,133,740,684,200,167,546,070,062,615 | 2.016 | 1.248 | 1.33 | 119 s |
| 59 | 205,951,803,767,382,424,279,446,979,989,049,083 | 1.988 | 1.125 | 5.04 | 241 s |
| **60** | **(same as 59) ≈ 2.06·10³⁵** | **1.955** | 11.68 | 24.87 | 492 s |

Every K from 45 to 60 is in `raw/E1_ladder_B32.txt`, along with the full switch word of each record. The join cost doubles with each K. K = 61 would have taken about 16 minutes on top of the 17 minutes already spent, which would break the 22-minute E1 cap, so I stopped it and wrote that in the raw file. **The certified ladder ends at K = 60.**

- **Fit over K = 20..60: log₂ m_K ≈ 1.997·K + 0.00.** 447's fit over K = 10..44 was 2.076·K − 2.75, and the longer reach pulls it onto 2.0 almost exactly.
- **Certified consequence:** every positive y below m₆₁ > 2.06·10³⁵ coasts at most 60 free steps. 447's version reached 3.77·10²⁶.
- **The records keep switching like fair coins.** From K = 45 on, the records switch letters **0.495 times per step**, against 447's 0.48. The longest single run in a record is 13 letters (inside m₅₂). That's a long run, and it costs its record 3 bits per step.

### 4. The over-delivery shadow (PROVED mechanism, 8/9 cases)

Look at r₍₂₎/m_K = 1.1250 in the table. It shows up at K = 45, 48, 52, 54 and 59. Here's what's going on: **r₍₂₎ = step(m_K)**. When a record over-delivers (free-runs K + 1 steps instead of K), its own first image (9·m_K + e)/8 still has K free steps in front of it. So that image is automatically a corner of F_K, and it sits just 9/8 above. This happens on 8 of the 9 over-delivering records. The ninth is K = 36, where the image is r₍₃₎ and an unrelated corner slipped in between. Read loosely, the second-lowest corner is very often just the bottom corner seen one step later. So the "gap above m_K" isn't telling you about the cube's spacing in those rows. It's the relay's own (9/8) stretch.

### 5. E2: the bi-base (9, 8) clamp (PROVED + COMPUTER-ASSISTED)

You asked whether looking at both ends of the run at once can clamp things down. Here's what each end does, and how far the clamp gets.

**The identity and its two ends (PROVED, checked on 830/830 and 821/821 sampled survivors, K ≤ 16).**

> 8^(K−1)·y_(K−1) − 9^(K−1)·y_0 = C_w = Σ_(t=0..K−2) e_t·9^(K−2−t)·8^t.

- C_w mod 9^m only sees the last m letters, because every earlier term carries 9^(≥m).
- C_w mod 8^m only sees the first m letters.

Both checks pass at every m.

**The backward relay is 3-adic and deterministic (PROVED).** Run a step backwards: y ↦ (8y − e)/9. That needs 9 | 8y − e. The two letters land on different residues mod 9, so **every y has at most one integer predecessor**. For B₃,₂, y ≡ 4 mod 9 gives L and y ≡ 0 mod 9 gives L′. Here's the nice part: the predecessor's residue mod 8 is automatically −e mod 8, which is 3 for L and 7 for L′. So the letter is self-consistent, and the backward step is always a free step. **The 2-adic gate disappears when you run backwards.** All that's left is 3-adic integrality.

**The 3-adic mirror cube (PROVED; brute force n ≤ 6).** Call G_n the set of y mod 9^n that have n integer backward steps. It has exactly 2^n classes, and it's a projected cube:

> G_n = {base + Σ ε_t·g_t mod 9^n},  g_t = (e7 − e3)·9^(n−1−t)·8^(t−n).

It's the same triangle as the forward cube, flipped over:
- Forward: switch t is divisible by 2^(3t+2), so the **early** letters write the low 2-adic bits.
- Backward: switch t is divisible by 9^(n−1−t), so the **late** letters write the low 3-adic digits.

The measured 9-adic valuations are 5, 4, 3, 2, 1, 0 for t = 0..5 at n = 6 on B₃,₂. On B32P they're one notch higher, because there e7 − e3 = −12 carries a 3.

**And here's where the clamp stops (PROVED redundancy).** If y_0 passes the 2-adic end (y_0 ∈ F_K), then y_(K−1) = (9^(K−1)·y_0 + C_w)/8^(K−1) is an integer, and it lands in G_(K−1) automatically. Going the other way, if y_(K−1) ∈ G_(K−1) and y_(K−1) ≡ 3 mod 4, the backward walk gives an integer y_0 with K free steps. **So the two ends describe the same set of runs.** Fixing a small y_0 doesn't create an independent 3-adic carry obstruction. The 9-adic residue of y_(K−1) is just the forward run's endpoint, written in base 9.

**What the 3-adic end does show (COMPUTER-ASSISTED, K = 4..17).** Call m′_K the smallest endpoint y_(K−1) over all K-step runs, the 3-adic twin of m_K. It always comes from **the same run** as m_K (14/14 K on B₃,₂, and the B32P ghost run at 7 every time). It also sits at (9/8)^(K−1)·(m_K + 5) to within 0.02%, which is just the ghost-lattice formula y_t + 5 ≈ (9/8)^t·(y_0 + 5). Both ends predict the same slope:
- 2-adic: 2^(K−1) corners mod 2^(3K−1) gives a bottom near 4^K, so 2.0 bits per step on y_0.
- 3-adic: 2^(K−1) corners mod 9^(K−1) gives a bottom near 4.5^K, so 2.17 bits per step on y_(K−1). Take off the (9/8)^K stretch and that's 2.0 again.

The pair counts below (2^(αK), 2^((α+0.17)K)) agree too: with "both ends" imposed, the count equals the y_0-only count at every K and α.

**Reading it.** The bi-base picture is a genuine second pair of glasses. It gives you the backward 3-adic cube, the self-consistent letters, and a fresh triangle. But both ends are looking at the same 2^(K−1) runs. The only constraint the 3-adic end adds is Archimedean: y_0 > 0, so the backward orbit must not fall into the hull [−9, −5] before K steps. That's exactly the positivity that also has to be fed into the forward picture.

---

## Status ledger

| claim | tag |
|---|---|
| 2^(3t+2) divides D_t exactly; triangular split identity with upper width 3(K−1−H) | PROVED; checked 2,652/2,652 × 2 relays |
| Sorted-window join is exhaustive (monotone top-bit key + full 192-bit re-check) | PROVED (construction) |
| Join reproduces 447's m_K for K = 20..44; B32P m_K = 7 for K = 20..36 | COMPUTER-ASSISTED |
| Exact m_K for K = 45..60 (m₆₀ = 205,951,803,767,382,424,279,446,979,989,049,083); every y < m₆₁ coasts ≤ 60 free steps | COMPUTER-ASSISTED |
| log₂ m_K ≈ 1.997·K + 0.00 (K = 20..60) | MEASURED |
| r₍₂₎ = step(m_K) whenever m_K over-delivers (8/9 cases) | PROVED mechanism; COMPUTER-ASSISTED count |
| Records switch 0.495 times per step (K ≥ 45) | MEASURED |
| 8^(K−1)y_(K−1) − 9^(K−1)y_0 = C_w; mod 9^m reads the last m letters, mod 8^m the first m | PROVED; checked |
| Backward step: at most one integer predecessor, letter and freeness automatic | PROVED; checked |
| G_n is a 2^n-class 3-adic projected cube with mirror-triangular generators | PROVED; brute force n ≤ 6 |
| The two ends describe the same run set (no independent 3-adic obstruction) | PROVED |
| m′_K comes from the m_K run; m′_K ≈ (9/8)^(K−1)(m_K + 5) | COMPUTER-ASSISTED (K ≤ 17) |
| A proved floor m_K ≥ 2^(cK) for some c > 0 | OPEN |

---

## Where it breaks, and the next welds

- **The join turns Lock 5a's ladder into a cheap instrument, not a proof.** It's still exponential (about 2^((K−1)/2) work, doubling per K). With 4 cores it ends around K = 61–62 per 30 minutes. If we wanted K = 64 or so, a three-list split would help: two stored lists, each joined on its own top-bit window. That's the next engine upgrade if we want it.
- **The slope is now pinned to 2.00 ± 0.03 over 40 values of K.** That's what fair coins give: 2^(K−1) corners spread over 2^(3K−1). The cube's projection hasn't shown any lumpiness that would push the bottom below 4^K. A proof needs a reason why no subset sum of the D_t can land low, and the bi-base view says the 3-adic end won't supply one on its own.
- **For Build 510:** the join (`/tmp/mitmcube508`, built from `scripts/mitmcube508.c`) is reusable as-is for any window of the cube. Build 510 uses it to aim at the top window, the negative side of the hull.
