# Build 573: do survivors push each other apart?

**Short version: two ways to look at it, and they give different answers. In the 2-adic picture, repulsion is exact and PROVED: two starts whose switch words agree on exactly r leading switches differ by exactly 8^r times an odd number, so v_2(W − W′) = 3r. That is a hard floor |W − W′| ≥ 8^r on any two distinct survivors that share r switches. On the corner cube C_n itself (all 2^n residues that pass n tests, on a circle of length 8^n) there is real, measured repulsion. Enumerating every corner up to n = 28, the smallest gap is always 1, between the two ghosts W = −1 and W = 0. Leave that pair out and the next gap g2(n) sits about 2^7 to 2^10 times above (for n ≥ 16) what 2^n independent random points would give (about 2^n). Even better, g2 grows at about 1.18 bits per extra test, which matches log2(9/4) = 1.17, the cost of the 2/9 arc law. Then the actual integers. Among the real starts with long free runs (up to 2^167), the closest pairs look like independent random points: the minimum gap is within a factor of 2–3 of the random-point prediction at most K. So the cube's repulsion doesn't survive the trip to actual integers in any measurable way.**

No 6/7 claim. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `pairblock573/`. Read-only deps: `blockjump561/`, `mitm82_570/`, `mitm84_571/` (the deep start lists), `realblock564/` (the arc pinning), `reposync411/`, `harness294/`. Nothing outside this folder was written. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, C ran only in `/tmp/b573_w`, and nothing was committed.

| file | what it does |
|---|---|
| `scripts/mingap573.c` | Enumerates every corner of C_n (Gray order, one add per corner), sorts and reports the smallest and second-smallest circular gaps with endpoints. Exact for n ≤ 40. |
| `scripts/p573.py` | The valuation law, cube gap table, arc law, deep-start gaps. Writes `raw/A.txt`, `raw/A.json`. |
| `scripts/verify573.py` | Fresh-code verifier: Python enumeration to n = 14, 3,000 random valuation pairs, deep gaps recomputed. |
| `raw/mingap_B32.txt` | Engine output n = 2..28. n = 29 was killed for memory (8 GB array plus the sort): OPEN. |

---

## A1. The 2-adic floor (PROVED)

Write a corner as W = Σ ε_j g_j mod 8^n with g_j = −8^j · 9^(−(j+1)). Each g_j has 2-adic valuation exactly 3j, since 9 is a unit. Two words that agree on switches 0..r−1 and differ at switch r have difference (ε_r − ε′_r) g_r + (terms of valuation ≥ 3(r+1)). The first term has valuation exactly 3r and the rest are higher, so **v_2(W − W′) = 3r exactly.** Two distinct survivors that share r switches are congruent mod 8^r and never mod 8^(r+1), so as integers they are at least 8^r apart.

The verifier checked this on 3,000 random pairs with n < 40 using its own code.

## A2. The cube gap table (COMPUTER-ASSISTED)

The smallest gap is 1 at every n = 2..28, and it is always the ghost pair: W = 8^n − 1 (that is, −1: y = −9) next to W = 0 (y = −5). Those are adjacent integers. They are the two eternal negative orbits, sitting side by side on the circle.

Leaving them out, the second gap g2(n):

| n | 4 | 8 | 12 | 16 | 20 | 24 | 26 | 28 |
|---|---|---|---|---|---|---|---|---|
| g2 | 56 | 3,192 | 96,136 | 10,664,833 | 183,284,679 | 5,970,504,767 | 106,539,632,008 | 106,539,632,008 |
| log2(g2) − n | +1.8 | +3.6 | +4.6 | +7.4 | +7.5 | +8.5 | +10.6 | +8.6 |

For 2^n independent random points on a circle of length 8^n, the smallest gap would be about 8^n / (2^n)² = 2^n, which is log2(g2) − n ≈ 0. **From n = 16 on, the cube is 2^7 to 2^10 more spread out than random.** That's real repulsion.

The growth rate is the fun part. From n = 10 (g2 = 41,983 ≈ 2^15.36) to n = 28 (2^36.63), g2 grows by 21.3 bits over 18 steps: **1.18 bits per test.** The real-place arc law (A3) says the difference of two survivors must keep ‖Δ·(9/8)^t‖ < 2/9 at every step, and that costs log2(9/4) = **1.17** bits per step. I don't have a proof that the two numbers are linked (HEURISTIC), but a match to two decimals is too good to ignore.

g2 also moves in plateaus: the same pair stays the closest for several n (399 at n = 5..7, and 106,539,632,008 at n = 26..28). A tight pair survives adding switches until a new tight pair is born.

## A3. The arc law (PROVED)

From 564's pinning, β(9/8)^t = k_t + δ_t with |δ_t| < 1/9 at each survived step. So for two survivors the difference Δ satisfies ‖Δ(9/8)^t‖ < 2/9 at every step. That doesn't bound |Δ| from below by itself. A small Δ satisfies it trivially. But it is the real-place half of the repulsion story.

## A4. Actual starts (COMPUTER-ASSISTED, with a MEASURED comparison)

For K = 74..82 the start set is exhaustive below 2^167 (the 571 window). For K = 72, 73 it is the 561 window, below 2^161.

| K | starts | min gap | min gap / (window / N²) | shared switches r of the closest pair |
|---|---|---|---|---|
| 72 | 130,946 | 1.06·10^38 | 2.5 | 1 |
| 74 | 524,208 | 8.89·10^37 | 0.52 | 1 |
| 76 | 32,798 | 7.13·10^40 | 1.6 | 2 |
| 78 | 2,045 | 8.16·10^40 | 0.007 | 0 |
| 80 | 100 | 5.60·10^45 | 1.2 | 4 |
| 82 | 4 | 3.68·10^48 | | 2 |

The last column compares the closest pair with the random-point prediction (window length / N²). Mostly it sits at 0.5–2.5, which is what independent random points do. K = 78 is the outlier. Its closest pair is the same pair that is closest at K = 77, two starts that both run 78 steps, only 8.2·10^40 apart. For random points that happens about 0.7% of the time. Every closest pair obeys the valuation law: v_2(gap) = 3r on the nose.

## Where it broke

The 2^9-fold spread of the cube is a residue-level fact on a circle of length 8^n. The actual starts live far below 8^K in size: y < 2^167, while 8^74 = 2^222. So they see only a thin slice of the circle, and inside a thin slice the spread doesn't show. To turn cube repulsion into a statement about integers you'd need the cube's spread to persist at scale 2^167 out of 2^222. These numbers say it doesn't, measurably.

## Honest tag table

| claim | status |
|---|---|
| v_2(W − W′) = 3r for words sharing exactly r switches | PROVED |
| ghost pair is the unique minimum gap of C_n, n = 2..28 | COMPUTER-ASSISTED |
| second gap g2(n) table, n = 2..28 | COMPUTER-ASSISTED |
| g2 grows at about 1.18 bits per test, matching the 2/9 arc cost | MEASURED + HEURISTIC link |
| ‖Δ(9/8)^t‖ < 2/9 for differences of survivors | PROVED |
| deep-start gaps look like independent random points | MEASURED |
| n = 29 and up | OPEN (memory) |
| 6/7 | not claimed |
