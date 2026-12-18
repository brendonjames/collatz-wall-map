# Build 438 — halfk24_438: where the decade champions sit on the weight map, what the 1.4802 is made of, and K = 23

Harvests Builds 387 and 388. Read-only deps: `sparsehalf387/`, `halfsteer388/`, `halftube334/`, `mirrorbreak386/`, `pastfuture385/`, `reposync411/`, `harness294/`.

## What came out of the shop

1. **All 34 decade champions sit far below the sparse-weight line (COMPUTER-ASSISTED).** The 17 lower-tube and 17 mirror-tube champions all have T(core) < 11.949·K. They aren't close: T(core)/K runs 3.0 to 7.3, with a mean near 5. Their odd cores are ordinary coin-flip integers, with 40–60 % of their bits set. Size wins decades, and sparseness never shows up there. The two ladders really are separate machines. The size ladder pays about 8 steps per decade, which is about 2.4 steps per bit of length. The weight ladder pays 11.9 steps per set bit. Every lower core with K ≤ 22 also sits under 387's exact H_max(K) ceiling, as it must.
2. **The 1.4802 is the birth-state mix, and a tiny transfer model gets it to 0.001 (MEASURED).** Run every integer of weight ≤ K₀ exactly, then let everything born after that flip fair coins from its true cell state. The predicted prefactor goes 0.78 (pure coins), 0.61, 0.67, 1.02, 1.38, 1.42, 1.44, 1.46, 1.484, 1.484, **1.4799, 1.4805, 1.4817, 1.4812** for K₀ = 0…13, against 1.4802. Only **34 distinct cell states** ever occur at birth. The whole surplus is which of those few rooms the newborns land in. Bonus anchor: the coin model's count constant for a full cell, C(1/2), *is* c_open = 1.5510452 (C2).
3. **The frozen edge is real (MEASURED).** Below ρ ≈ 0.09, Z_m(ρ) locks onto the sparse frontier. Over every window, the measured rate equals ρ^(slope of s_min over that window) to within 0.002–0.01. That slope is lumpy, between 1/13 and 1/11.4, and averages 1/11.6 over m = 36..187. That's the same number as the exact ladder and the beams, so the ρ^(c\*) law is the frontier, seen through a ρ lens.
4. **K = 23, an 18-minute partial certificate (COMPUTER-ASSISTED, partial).** All 70 stem subtrees plus a fair random 852 more were done: 922 of 4,255 weight-8 roots, 21.7 % of the weight-22 layer, 40.3 G nodes of weight 23. The best weight-23 integer in that covered part lives **258** steps. Its bits are the 253 champion of weight 22 plus bit 252. So **H_max(23) ≥ 258 (certified)**. The beams find the same 258, and equality stays OPEN for the uncovered 78 %.
5. **One-step lookahead is worth exactly a 4× wider beam, no more (MEASURED).** Lookahead at W gives the plain beam's result at 4W: L(150) = 1674, 1702, 1724 for W = 1024, 4096, 16384. At W = 16384 that matches 388's plain W = 65,536 to the step, with the same slope of 11.608. It costs about 4.4× per W. There is no free lunch, and the slope is still crawling toward 11.949.

---

## P0. Odd cores of the 34 champions (`scripts/p0_438.py`, `raw/P0_cores.txt`)

Every even start rides its zeros for free: k₀ = 2^B·u gives T(k₀) = B + T(3^B·u) (387, PROVED). So a champion is really its odd core 3^B·u.

- **Lower side.** K = popcount(core).
- **Upper side (mirror tube, k₀ = −1 − m).** The map k ↦ −1−k commutes with ⌈3k/2⌉ and flips every letter (C1). The core is a negative odd number whose bits end in endless 1s, so its sparse measure is the count of **zero** bits, K = popcount(−1 − core).

| decade | lower k₀ | B | T(core) | K | 11.949K | | upper m | B | T(core) | K | 11.949K |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4 | 2 | 10 | 2 | 24 | | 7 | 3 | 9 | 3 | 36 |
| 4 | 8,101 | 0 | 39 | 9 | 108 | | 3,250 | 0 | 31 | 6 | 72 |
| 7 | 9,547,742 | 1 | 57 | 14 | 167 | | 2,747,122 | 0 | 62 | 13 | 155 |
| 10 | 5,328,275,054 | 1 | 76 | 16 | 191 | | 1,444,101,738 | 0 | 78 | 16 | 191 |
| 13 | 8,255,931,584,461 | 0 | 106 | 26 | 311 | | 6,634,524,549,298 | 0 | 97 | 18 | 215 |
| 15 | 119,619,616,250,377 | 0 | 120 | 22 | 263 | | 439,517,084,040,081 | 1 | 114 | 22 | 263 |
| 16 | 9,850,069,454,682,037 | 0 | 137 | 32 | 382 | | 6,190,973,126,888,191 | 8 | 116 | 28 | 335 |
| 17 | 14,775,104,182,023,056 | 4 | 132 | 25 | 299 | | 79,699,774,322,057,803 | 2 | 135 | 30 | 359 |

(All 34 rows are in the raw file.)

- **34 of 34 sit below the line.**
- T(core)/K: lower 3.86–7.25 (mean 5.08), upper 3.00–5.79 (mean 4.57).
- Even champions: 7 lower (B ≤ 4), 10 upper (B ≤ 8).
- Every lower core with K ≤ 22 obeys T ≤ H_max(K), for example decade 15: K = 22, T = 120 ≤ 253.

**Why so far below.** The saddle line is the price of a *sparse* survivor: about 12 steps per set bit, which only pays off when bits are rare. A decade champion is a dense ~50-bit integer. Its core's set-bit share, 0.40–0.60, is exactly what fair coins give. It lives ~5 steps per set bit because it has ~2.4 steps per bit of *length* to spend, and half its bits are set. To reach the line, a 57-bit number would need about 11 set bits and a 130-step life together. The 387 tree says sparse integers that long-lived exist (K = 11 reaches 117). But they are astronomically rare among all 57-bit integers, so the decade sweep never meets one at the top.

---

## E1a. The 1.4802, built from cell states (`scripts/transfer438.py`, `raw/E1_transfer.txt`)

**The machine.** A node's cell has its bottom pinned at 0 and a relative top x = B/D. Letter 0 sends x → min(3x, 1)/2. Letter 1 is legal iff 3x > 1, and sends x → (3x − 1)/2. Let N_n(x) be the number of legal letter words of length n from x, and C(x) = lim N_n(x)/(3/2)^n. In a fair-coin node tree started at x (the free child's letter is a coin, the paid child's is the other one), the weight generating function is Σ_n ((1+ρ)/2)^n N_n(x). Its ρ^j coefficient tends to 4·C(x)·3^j.

**The approximation A(K₀).** Integers of weight ≤ K₀ follow their true letters, and the DFS over r + 2^a reproduces 387's node counts exactly. Each paid birth of weight K₀ + 1 has an exact cell state x′; from there on, coins. Then

  nodes(K)/(4·3^(K−1)) → P(K₀) = 3^(−K₀)·Σ_births C(x′).

| K₀ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| births | 1 | 2 | 5 | 29 | 120 | 350 | 1,067 | 3,237 | 9,806 | 29,290 | 87,496 | 262,330 | 787,609 | 2,361,434 |
| distinct birth states | 1 | 2 | 4 | 6 | 9 | 13 | 17 | 20 | 23 | 24 | 27 | 29 | 32 | 34 |
| P(K₀) | 0.7755 | 0.6140 | 0.6697 | 1.0246 | 1.3769 | 1.4154 | 1.4438 | 1.4646 | 1.4838 | 1.4843 | **1.4799** | **1.4805** | **1.4817** | **1.4812** |

C(x) is evaluated at depth 46 and at depth 40. They agree to all 6 printed digits on every row.

**Reading it.**
- The pure coin model from the root gives C(1/4) = 0.7755, which is exactly c_open/2.
- The real tree beats it by ~1.91×. The whole gain is decided by where newborns land among a few dozen cell rooms, and it is settled by weights 4–5. That is 388's "hot band" said exactly.
- From K₀ = 10 on, the model sits within ±0.0015 of 387's flat 1.4802 and wobbles like the exact ratios do. So a ~30-state transfer computation carries the constant. A closed form for the 1.4802 would come from those birth-room weights, but this build has none. That stays OPEN.

---

## E1b. Class counts to every depth, and the frozen edge (`scripts/count438.c`, `scripts/frozen438.py`, `raw/E1_Nmw_W18.txt`, `raw/E1_frozen.txt`)

count438 is the 387 engine with one extra tally: N[m][w], the nodes (r, m) of weight w. It ran with w ≤ 18 at every depth up to 202, over 1.15 G nodes in 30 s.
- Σ_m N[m][w] equals 387's nodes(w) for every w checked.
- All 687 (m ≤ 60, w ≤ 18) cells match 388's independent class counts.
- The frontier s_min(m) first hits s = 1…18 at m = 1, 4, 10, 22, 36, 47, 66, 74, 86, 96, 114, 117, 127, 134, 150, 165, 172, 187. That is 387's ladder.

**The frozen-edge test.** The measured rate of Z_m(ρ) over a window is compared with ρ^(slope of s_min over the same window). Windows are only used where the capped top weight carries < 0.4 % of Z at ρ = 1/256.

| window | s_min slope | 1/slope | ρ = 1/256 measured / predicted | ρ = 1/64 | ρ = 1/32 |
|---|---|---|---|---|---|
| 36..74 | 0.0789 | 12.67 | 0.6475 / 0.6455 | 0.7224 / 0.7201 | 0.7632 / 0.7606 |
| 36..114 | 0.0769 | 13.00 | 0.6415 / 0.6528 | 0.7146 / 0.7262 | 0.7551 / 0.7660 |
| 36..150 | 0.0877 | 11.40 | 0.6144 / 0.6148 | 0.6948 / 0.6943 | 0.7397 / 0.7379 |

- So at small ρ the sum is the frontier, staircase and all. The exponent is the frontier's own slope, and over the long run that is 1/11.4 to 1/11.7. That is 387's 11.73 and is on its way to 1/c\* = 11.949.
- Over short windows, 20-step rates swing between 0.684 and 0.783 at ρ = 1/64. That is the frontier jumping a weight level or not, and it is why 388 saw small-ρ rates "still above both predictions".
- Near ρ_f = 0.0913, the measured rate (0.81–0.85) sits between the coin rate (3/4)(1+ρ) and ρ^(c\*), which are nearly equal there.
- At ρ = 1/4 the rate is 0.9424, firmly the coin rate (C4c).

---

## E2a. K = 23 within the cap (`scripts/k23_438.c`, `raw/E2_K23_partial.txt`)

The 387 engine is untouched except for two things:
- **Task order:** the 70 roots that extend the stem {0, 2, 4, 5, 24, 37} first, then a fixed hashed shuffle, so the rest is a fair sample.
- **A start-deadline of 1,020 s:** a task that has started always finishes, so every printed count is exact for the union of finished subtrees.

| | completed | coverage |
|---|---|---|
| weight-8 roots | 922 of 4,255 (all 70 stem roots) | |
| weight-22 nodes | 13,447,555,541 | 21.7 % of 387's 61,934,488,325 |
| weight-23 integers stepped | 13,447,555,541 | |
| weight-23 nodes | 40,342,420,620 | |
| best weight 22 in covered part | 253 = 387's H_max(22) | the true champion is inside |
| **best weight 23 in covered part** | **258** | bits 0 2 4 5 24 37 61 70 75 90 93 106 115 121 126 159 164 179 201 211 215 221 252 |

- **H_max(23) ≥ 258** (certified by this witness, which C3-style re-walks confirm).
- **H_max(23) = 258 is OPEN.** It would take the other ~78 %, about 50 more minutes at this rate.
- The step from 22 to 23 is only +5. The weight-23 champion is the weight-22 champion plus one far bit at 252, one below its death step of 253. That is the tightest possible graft, the same move the beam makes.

## E2b. Lookahead in the beam (`scripts/look438.py`, `scripts/ana438.py`, `raw/E2_look_W*.txt`, `raw/E2_analysis.txt`)

The scoring uses 388's snapshot engine, imported read-only:
- pre-select the top 4W children by T;
- expand each one more level;
- rank by its best child's depth, then its own T.

| W | plain slope (K = 30..150) | plain L(150) | lookahead slope | lookahead L(150) | wall (lookahead) |
|---|---|---|---|---|---|
| 1024 | 11.147 | 1660 | 11.093 | 1674 | 13 s |
| 4096 | 11.130 | 1674 | 11.308 | 1702 | 61 s |
| 16384 | 11.315 | 1702 | **11.608** | **1724** | 267 s |
| (388 plain 65536) | 11.608 | 1724 | | | 270 s |

- Every lookahead beam hits all 22 exact H_max values.
- 132 sampled witnesses (K ≤ 40 plus 60, 90, 120, 150, from each width) were re-walked through the independent big-integer cell walk. All are odd, have exactly K set bits, and have exactly the claimed T.
- The 11.61 → 11.95 gap does not close with lookahead. Lookahead is a width multiplier (×4 for ×4.4 cost). The missing 0.34 steps per bit look like plain finite-population drag, as 388 guessed.

---

## Controls (`scripts/ctrl438.py` → `raw/CTRL.txt`; selftest → `raw/CTRL_harness_selftest.txt`)

| control | result |
|---|---|
| C1 mirror and zero-riding | k ↦ −1−k commutes with ⌈3k/2⌉ and flips letters on 10,001 integers; T(2^B u) = B + T(3^B u) on 2,400 cases of both signs, 0 failures |
| C2 transfer anchor | C(1/2) at n = 50 = 1.5510451964 vs c_open (diff 8·10⁻⁹); the transfer DFS reproduces 387's node counts, w ≤ 9 |
| C3 engines | count438 reproduces nodes(w ≤ 12); class table vs 388: 438/438; k23_438 with no deadline reproduces H_max(w ≤ 12) |
| C4a lethal: wrong snapshot | shifting the child's k by 3^a + 2 breaks the node counts (3, 9, 30, 57, …) ✓ |
| C4b lethal: wrong core | using u instead of 3^B u breaks T(k₀) = B + T(core) on 7 of 7 even champions ✓ |
| C4c lethal: frozen edge must fail in the coin regime | ρ = 1/4: rate 0.9424 vs ρ^(c\*) = 0.8905 ✓ |
| harness294 selftest | SELFTEST PASSED |

## Claim ledger

| claim | tag |
|---|---|
| 34 of 34 champions have T(core) < 11.949·K; lower cores with K ≤ 22 obey 387's H_max | COMPUTER-ASSISTED |
| mirror k ↦ −1−k commutes with the step and flips letters | PROVED (two-line parity check) + C1 |
| transfer prefactor P(K₀) → 1.4802 within 0.0015 for K₀ ≥ 10; 34 birth states | MEASURED |
| C(1/2) = c_open; C(1/4) = c_open/2 | COMPUTER-ASSISTED (numerically, to 8 digits) |
| N[m][w], w ≤ 18, all depths; frontier ladder | COMPUTER-ASSISTED |
| small-ρ rate = ρ^(frontier slope) | MEASURED |
| H_max(23) ≥ 258 | COMPUTER-ASSISTED |
| H_max(23) = 258 | OPEN (21.7 % covered) |
| lookahead ≡ 4× width; slope 11.608 at best | MEASURED |
| closed form for 1.4802 | OPEN |

## Files

| file | what |
|---|---|
| `scripts/p0_438.py` | champion cores → `raw/P0_cores.txt` |
| `scripts/transfer438.py` | the birth-state transfer model → `raw/E1_transfer.txt` |
| `scripts/count438.c`, `scripts/frozen438.py` | N[m][w] and the frozen-edge test → `raw/E1_Nmw_W18.txt`, `raw/E1_frozen.txt` |
| `scripts/k23_438.c` | deadline-capped exact K = 23 → `raw/E2_K23_partial.txt` |
| `scripts/look438.py`, `scripts/ana438.py` | lookahead beam and analysis → `raw/E2_look_W*.txt`, `raw/E2_analysis.txt` |
| `scripts/ctrl438.py`, `scripts/verify438.py` | controls and build gate |
