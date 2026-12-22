# Build 588: the half tube's mirror twin empties to −10¹⁶, a decade-19 slice empties too, and the staircase density gets finite-horizon certificates

**Short version.** Three things got welded together this time.

1. **The negative half tube is built from scratch and empties.** Does any ξ ≤ −1 keep frac((3/2)ᵗξ) in [0, ½) forever? I worked out that the negative tube is the positive one **with the carry bit flipped in the window rule only**. That is a five-edit switch on 360's exact engine. An independent cell-by-cell Fraction walk agrees with it on every cell K = 1..2000 in both tubes. Then it swept every ξ ∈ [−10¹⁶, −1): **0 overflow, every cell dies** (COMPUTER-ASSISTED).
2. **A decade-19 slice of the positive tube.** The archive had every ξ ∈ [1, 10¹⁸). I added **[10¹⁸, 1.1·10¹⁸)**: 10¹⁷ more cells, 168,470,999,983 tree nodes, 0 overflow, and every cell dies. The record is **135**, at 1,008,495,948,049,170,581 (COMPUTER-ASSISTED).
3. **The staircase density h(y) = Σ (2/3)ᵗ[y < r_t] gets an exact finite-horizon defect law.** Truncate it at T and the transfer operator misses by exactly (2/3)^(T+1)·([y < r_(T+1)] − (2/3)r_(T+1)). That is PROVED in two lines below and checked at 2,100 + 160 exact points. From it, the corner [1, 9/8) carries **μ(C) = 0.32374745771508…** of the return-map mass, pinned to 8·10⁻¹⁵. Rational orbits hit the corner at 0.317–0.330 over 20,000 steps (MEASURED).

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `halftubedec18_588/`. Read-only deps: `rationaltube360/` (the 192-bit engine and its regression records), `fatwindow532/` (the staircase density), `anchoredshare534/` (context), `reposync411/`, `harness294/`. C ran only in `/tmp/b588_w` and `/tmp/b588_v`. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/sievedz588.c` | 360's engine plus the `TUBE_NEG` switch (five edits, listed in its header and re-derived by the verifier). |
| `scripts/brute588.py` | Independent exact cell walker: Fractions, explicit open and closed ends, any cell, either tube. |
| `scripts/corner588.py` | The staircase density: the defect identity, the corner-mass enclosures, and the orbit frequencies. |
| `scripts/run588.sh` | The exact command lines, with notes on what ran and what didn't. |
| `scripts/verify588.py` | Fresh-code verifier. |
| `raw/E1_neg_d1_16.txt` | The negative tube, decades 1–16. |
| `raw/E2_pos_d19_slice1.txt` | The positive slice [10¹⁸, 1.1·10¹⁸). |
| `raw/P1_corner.txt`, `.json` | The density certificates and the orbit table. |

## 1. The mirror trick (PROVED)

Take ξ = −(K + u) with u ∈ [0, 1), and put y = (3/2)ᵗ(K + u). For negative numbers, frac(−y) ∈ [0, ½) exactly when frac(y) ∈ {0} ∪ (½, 1). So the negative tube is the **upper** tube for the positive point y, closed at the top (frac 0 is the top end of the cell below).

Write the live piece as y ∈ (n + a, n + b] with ½ ≤ a < b ≤ 1, and step it by 3/2.
- **n even.** The image is (3n/2) + (3a/2, 3b/2], which sits inside (¾, 3/2]. Only (½, 1] can catch it, so the new piece is (3a/2, min(3b/2, 1)].
- **n odd.** The image is (3n+1)/2 + (3a/2 − ½, 3b/2 − ½], and the new piece is (max(3a/2 − ½, ½), 3b/2 − ½].

Now mirror the piece: a′ = 1 − b, b′ = 1 − a. The piece becomes half-open [a′, b′) inside [0, ½), and the two rules become:
- **n even:** a′ → max(3a′/2 − ½, 0), b′ → 3b′/2 − ½. That is the positive tube's **odd** rule.
- **n odd:** a′ → 3a′/2, b′ → min(3b′/2, ½). That is the positive tube's **even** rule.

The integer part still moves by k → (3k + e)/2 with the true e = k mod 2.

So the negative tube is the positive engine with **e flipped in the window update and nowhere else**. The cell the engine walks for K is x ∈ (K, K + 1], which is ξ ∈ [−K − 1, −K). The template lemma (k_t = 3ᵗQ + k_t(R)) only uses the integer recurrence, so the residue-class tree is unchanged.

**Check (COMPUTER-ASSISTED).** `brute588.py` knows nothing about mirrors or carries. It steps the actual interval of ξ in exact Fractions and intersects it with ∪[n, n + ½) every step. Its death histogram over cells 1..3000 equals the engine's in both tubes, entry for entry, champion included. The verifier redoes this live for cells 1..2000, with its own copy of the walker. With the switch off, the engine reproduces the archived positive records for decades 1–12.

**The sweep (COMPUTER-ASSISTED).**

| decade d (cells 10^(d−1) .. 10^d − 1) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| negative record | 12 | 26 | 23 | 31 | 40 | 52 | 62 | 59 | 70 | 78 | 90 | 94 | 97 | 110 | 115 | 124 |
| positive record (334/360) | 12 | 25 | 29 | 39 | 38 | 47 | 58 | 60 | 75 | 77 | 93 | 99 | | | | 137 |

Every ξ ∈ [−10¹⁶, −1) leaves the negative tube, with 0 overflow cells. The decade-16 negative champion is cell 6,190,973,126,888,191, at 124 steps. The two tubes grow at the same pace: records climb about 7 per decade on both sides. That's a nice sign that the flip doesn't change the large-scale tree, only which branches carry the record.

## 2. Decade 19, first slice (COMPUTER-ASSISTED)

[10¹⁸, 1.1·10¹⁸): every cell dies, with 0 overflow. The record is **135**, at 1,008,495,948,049,170,581. The histogram sums exactly to 10¹⁷ cells. The death-time law at the top of the histogram is the familiar one: ¼, ⅛, ⅛, ⅛, 3/32 of the cells die at steps 2, 3, 4, 5, 6.

The price was a surprise. This tenth of a decade cost **168 billion nodes**, more than the whole of decade 18 (163 billion). Near 10¹⁸ the residue tree has to go about 60 levels deep before classes split into single integers, and the shared top of the tree dominates. So the **next** slice will be cheaper per cell if it is wider, not narrower. The wall was lifted for this run, which is noted in `run588.sh`.

## 3. The staircase density, finite-horizon (PROVED + COMPUTER-ASSISTED)

Setup from 532: the greedy remainders r₀ = 3/2, g_t = [r_t ≥ 1], r_(t+1) = (3/2)(r_t − g_t), and h(y) = Σ (2/3)ᵗ[y < r_t], which is invariant for F(r) = (3/2)(r − g(r)). Truncate it: h_T = Σ_(t≤T).

**Defect law (PROVED).** Let P be the transfer operator, (Pf)(y) = (2/3)[f(2y/3) + [y < ¾]·f(1 + 2y/3)]. A single step pushes through as P s_c = (2/3)(g(c) + s_(F(c))), where s_c = [y < c]. Apply that term by term:

P h_T = Σ_(t≤T) (2/3)^(t+1) s_(r_(t+1)) + Σ_(t≤T) g_t (2/3)^(t+1).

The tail formula r₀ = Σ_(t≤T) g_t(2/3)ᵗ + (2/3)^(T+1) r_(T+1) turns the second sum into 1 − (2/3)^(T+2) r_(T+1). The 1 is the t = 0 term s_(3/2) of h_T. So

**P h_T − h_T = (2/3)^(T+1) · ( [y < r_(T+1)] − (2/3)·r_(T+1) ).**

The miss is a single step function of height at most (2/3)^(T+1), sitting at the next staircase corner r_(T+1). It is checked exactly at 2,100 points (`corner588.py`) and at 160 fresh points by the verifier's own code. Both have 0 failures.

**Corner mass (PROVED enclosures).** ∫_a^b h_T = Σ_(t≤T) (2/3)ᵗ (clip(r_t, a, b) − a), and the dropped tail is at most (b − a)·3(2/3)^(T+1). So for C = [1, 9/8) as a share of the return region [1, 3/2):

| T | μ(C) enclosure | width |
|---|---|---|
| 20 | [0.3235770, 0.3238751] | 3.0·10⁻⁴ |
| 40 | [0.32374741, 0.32374750] | 9.0·10⁻⁸ |
| 80 | [0.323747457715081, 0.323747457715089] | 8.1·10⁻¹⁵ |

The return rate, meaning the share of all h-mass on [1, 3/2), is in [0.199447020625123, 0.199447020625127].

**Corner typicality (MEASURED).** Eight exact rational orbits of F were run for 20,000 steps each, with denominators 3⁴⁰, 5³⁰, 7²⁵ and 10³⁰ + 7.
- Return rates came out at 0.197–0.202, against the predicted 0.19945.
- Corner frequencies came out at 0.3174–0.3305, against μ(C) = 0.32375. The offsets are ±0.007 at 20,000 steps, which is the size you'd expect from about 4,000 returns (√(pq/n) ≈ 0.0074).

The greedy orbit itself (r₀ = 3/2) is not typical in the short run: it has 5 corner hits in 17 returns, about 0.29.

So the density's predictions hold where they can be tested. A real **certified** finite-horizon typicality bound (for all orbits outside a small set) is OPEN. It would need a spectral gap for P, and the defect law above is the first brick for that.

## Tags

| claim | tag |
|---|---|
| The negative tube equals the positive engine with the window carry flipped | PROVED (and brute-checked on 2 × 3000 cells) |
| Every ξ ∈ [−10¹⁶, −1) leaves the negative half tube | COMPUTER-ASSISTED |
| Every ξ ∈ [10¹⁸, 1.1·10¹⁸) leaves the half tube; record 135 | COMPUTER-ASSISTED |
| Negative decade 17 onward; the rest of positive decade 19 | OPEN (priced: about 20 min for negative decade 17) |
| P h_T − h_T = (2/3)^(T+1)([y < r_(T+1)] − (2/3)r_(T+1)) | PROVED |
| μ([1, 9/8)) = 0.32374745771508(1..9) | PROVED (exact rational enclosure) |
| Rational orbits hit the corner at the predicted rate | MEASURED |
| Certified typicality for all but a small set of orbits | OPEN |
| Any 6/7 claim | none made |
