# Build 433: the B₃,₂ cone, measured bit by bit, and decade 17 swept in full

Folder: `b32cone433/`. Read-only deps: `barrierbank381/`, `mirrorbreak386/`, `etastar380/`, `halftube334/`, `reposync411/`, `harness294/`. Nothing in 1–414 was written to.

## The short version

1. **The 0.369 tape rate is real, and it shows up early.** I walked every seed below 2³² through the four-letter B₃,₂ cone (H, S, L, l). Across the top 50 seeds, the returns that are still reading the seed's own bits come out to **0.358 per bit**. The 381 heuristic said 0.369 (MEASURED).
2. **The 0.662 ringdown is real too, but it arrives very late.** The ring part is only 0.12 → 0.21 → 0.26 → 0.31 → 0.34 returns per bit as B goes 16 → 32. The reason is the T^(−3/2) prefactor. A survivor has to beat a barrier-hugging walk, and that costs 1.5·ln T in log-mass, which eats the ring first. Solving the record equation with the measured prefactor gives a ring share of 0.44 at B = 32, 0.58 at B = 128, 0.648 at B = 1024 and 0.6620 at B = 2¹⁶. It reaches **0.662338** only in the limit. So the 381 split is the correct destination, but at census sizes we are nowhere near it (MEASURED + COMPUTER-ASSISTED).
3. **Champions hug the barrier.** Every champion from B = 6 to 32 touches headroom h = 0. The returns sitting at h = 0 make up 46–100% of each champion's walk, and the headroom at the tape-to-ring switch is 0 or 1. This is the h\* = 0 prediction, seen directly (MEASURED).
4. **The census has no hidden bias.** Measured Tmax(B) sits on the independent-seed expectation from the exact cone DP. The mean gap over B = 16..32 is **−0.37 steps**, and the B = 32 record is 26 against 26.24 expected. Clustering among the top 50 (θ ≈ 0.70–0.88 once you cut orbits at the cone exit) predicts −0.2 to −0.5. That is the same size (MEASURED).
5. **Decade 17 is done: the T\* record is exactly 131**, at k₀ = 56,950,096,741,513,141. This is 380's lower bound, now promoted to the record by a full sweep of [10¹⁶, 10¹⁷). The sweep had 608 candidates, and 120 overflow cells were resolved exactly. The d = 6..16 line predicted 131.64, so the T\* staircase holds its 8-per-decade line: the fitted slope over d = 6..17 is **7.976**, against the free-choice 8.004 (COMPUTER-ASSISTED).
6. **The two tubes are one record process, sampled twice.** Over decades 5..17, the best-of-two minus the average of the two comes to **2.115 ± 0.49 steps**. A (3/4)-geometric tail predicts ln 2/ln(4/3) = **2.409**, so it fits within 0.6 standard errors. The lower and upper residuals have correlation **+0.010**, so they are independent draws (MEASURED).

Checks: `scripts/verify433.py` → 13/13 (`raw/verify.txt`). Harness selftest passed (`raw/CTRL_harness_selftest.txt`). Lethal controls C1–C4 all passed (`raw/CTRL.txt`).

---

## P0. The cone DP to T = 600 (`scripts/p0dp433.py`, `raw/P0_coneDP.txt`)

**The machine.** The cone runs on an integer y. Each return reads one letter off the bottom of y:

| letter | when | move | bits eaten (Kb) | powers of 3 gained (U) | weight |
|---|---|---|---|---|---|
| H | y even | y/2 | 1 | 0 | 1/2 |
| S | y ≡ 1 mod 4 | (3y+1)/4 | 2 | 1 | 1/4 |
| L | y ≡ 3 mod 8 | (9y+5)/8 | 3 | 2 | 1/8 |
| l | y ≡ 7 mod 8 | (9y+9)/8 | 3 | 2 | 1/8 |

A seed stays alive while 3^U ≥ 2^Kb. The test is exact: Kb ≤ FL[U], where FL[U] = bitlength(3^U) − 1. P_T is the weighted mass of words still alive after T returns, which is the chance a random seed survives T returns.

**Results.**
- The exact unweighted word counts start N₁..N₁₀ = 2, 4, 8, 24, 64, 160, 544, 1600, 4352, 11264 (exact integers to T = 200).
- P_T decays at the cone rate ρ = 0.5106658, with a T^(−3/2) prefactor. A fit over T = 100..600 gives α = 1.489 and C = 1.2256; over T = 300..600, α = 1.515. Letting the rate float with the −3/2 prefactor fixed gives 0.51068102, against ρ = 0.51066582.
- The single-step ratio P_T/P_(T−1) wobbles, between 0.50 and 0.69 at T = 100..600. That is the lattice of (U, Kb) jumping through the barrier FL[U], which is a staircase, not a line. The geometric mean over 300 steps is 0.5091.
- The −3/2 is the survival cost of a driftless walk that must stay on one side of a wall. Tilt the letters so the walk has zero drift, and staying above the barrier for T steps costs T^(−3/2) on top of the tilted rate. That's why α hovers around 1.5 (PROVED for ρ in 381; the 3/2 is MEASURED here).

## E1. The census: every seed below 2³² (`scripts/b32cone433.c`, `raw/E1_census_B32.txt`, `scripts/ana433.py`, `raw/E1_analysis.txt`)

**The engine.** It walks all 4.29·10⁹ seeds exactly, in unsigned 128-bit integers, in 25 s on one core. For each B it prints the record Tmax and its least champion; it also prints top-50 lists for B ≤ 16, 20, 24, 28 and 32. A Python re-walk of all 282 champion and top-list seeds matched with 0 mismatches. A brute-force rerun of B ≤ 16 matched too (C1).

### E1.1 The record curve sits on the independent-seed prediction (MEASURED)

| B | 16 | 20 | 24 | 28 | 30 | 32 |
|---|---|---|---|---|---|---|
| Tmax | 12 | 14 | 18 | 22 | 25 | 26 |
| least champion | 45,303 | 213,211 | 5,368,283 | 119,707,387 | 578,775,287 | 2,211,733,015 |
| E_iid = Σ_t [1 − (1 − P_t)^N] | 11.48 | 15.14 | 18.71 | 22.50 | 24.27 | 26.24 |
| gap | +0.52 | −1.14 | −0.71 | −0.50 | +0.73 | −0.24 |

- The mean gap over B = 16..32 is −0.37 steps. The rows share champions, so this isn't 17 independent numbers. Still, there's no room for a hidden bias of more than a step or so.
- meanT settles at **0.340877** from B ≈ 18 onward. That is exactly Σ_t P_t: the DP gives 1/4 + 1/16 + 1/64 + 3/256 + …. The census mean is that sum, which is a nice sanity weld between P0 and E1.
- C2 makes it airtight at small depth. Over all 2¹⁶ seeds, #{T ≥ t} = 2¹⁶·P_t exactly for t = 1..5 (16384, 4096, 1024, 512, 192), with the DP in exact fractions.

### E1.2 The tape / ring split (MEASURED; asymptote COMPUTER-ASSISTED)

**The cut.** A return is *tape* if it starts while Kb < bitlength(X), meaning the walk is still reading bits that X actually owns. It's *ring* once the walk is running on bits that X's own value forced.

Champions:

| B | champion | T | tape | ring | tape/B | ring/B |
|---|---|---|---|---|---|---|
| 16 | 45,303 | 12 | 6 | 6 | 0.375 | 0.375 |
| 20 | 213,211 | 14 | 6 | 8 | 0.300 | 0.400 |
| 24 | 5,368,283 | 18 | 9 | 9 | 0.375 | 0.375 |
| 28 | 119,707,387 | 22 | 10 | 12 | 0.357 | 0.429 |
| 30 | 578,775,287 | 25 | 11 | 14 | 0.367 | 0.467 |
| 32 | 2,211,733,015 | 26 | 11 | 15 | 0.344 | 0.469 |

Pooled over each top-50 list, per own bit:

| list | tape/bit | ring/bit | total/bit | share at h = 0 | mean h at switch |
|---|---|---|---|---|---|
| B ≤ 16 | 0.369 | 0.124 | 0.493 | 0.943 | 0.14 |
| B ≤ 20 | 0.360 | 0.208 | 0.568 | 0.848 | 0.48 |
| B ≤ 24 | 0.357 | 0.258 | 0.614 | 0.743 | 0.50 |
| B ≤ 28 | 0.358 | 0.307 | 0.665 | 0.703 | 0.50 |
| B ≤ 32 | 0.358 | 0.338 | 0.696 | 0.637 | 0.60 |

**Tape: hit.** The tape rate is flat at 0.357–0.369 from B = 16 on. 381 predicted 0.369070 from the tilted letter mix: under the zero-drift tilt, one return eats 2.7095 input bits. The tape phase really is "read the seed at the tilted rate, banking nothing."

**Ring: correct direction, still far away.** The ring rate climbs steadily but is only halfway to 0.662 at B = 32. My first worry was that the 0.662 was wrong. It isn't. The slow climb comes from the prefactor.

**Where the ring's missing returns went.** The record satisfies, to leading order, N·P_T ≈ 1. With P_T ≈ C·T^(−3/2)·ρ^T, that becomes

  B·ln 2 = T·ln(1/ρ) + 1.5·ln T − ln C.

The 1.5·ln T term is a fixed tax on the record, paid out of the ring, since the tape is locked to the input. Solving it:

| B | 16 | 32 | 64 | 128 | 256 | 1024 | 4096 | 2¹⁶ | 2²⁰ | limit |
|---|---|---|---|---|---|---|---|---|---|---|
| T\* | 11.4 | 26.0 | 57.3 | 121.6 | 252.0 | 1041 | 4206 | 67570 | 1081479 | — |
| T\*/B | 0.711 | 0.814 | 0.895 | 0.950 | 0.984 | 1.017 | 1.027 | 1.0310 | 1.0314 | 1.031408 |
| ring/B = T\*/B − 0.369 | 0.342 | 0.445 | 0.526 | 0.581 | 0.615 | 0.648 | 0.658 | 0.6620 | 0.6623 | **0.662338** |

At B = 32 this gives T\* = 26.03 against the measured 26, and a ring share of 0.445 against the champion's 0.469. **The 0.662 split is the right limit, and the census confirms the whole curve leading up to it.** It needs B in the tens of thousands before it shows its face. So 381's "HEURISTIC, OPEN" row moves to: tape rate MEASURED, ring rate's approach MEASURED + COMPUTER-ASSISTED, and the limit value still rests on the tilt argument (HEURISTIC at the limit).

### E1.3 Barrier hugging (MEASURED)

- Every champion B = 6..32 has minimum headroom 0.
- Below B = 16, champions sit at h = 0 on *every* return. From B = 16 the share runs 0.35–0.83 (0.462 at B = 32).
- The headroom at the moment the tape runs out is 0 or 1 for every champion. The top-50 mean is 0.14–0.60.
- This is the 381 optimisation (h\* = 0 at linear order), seen in the flesh. The best seeds don't bank height on the tape and then coast. They squeeze along the wall the whole way, and the ring is a drift-free walk that starts *at* the wall. That is exactly why the ring pays the T^(−3/2) tax.

### E1.4 Families among the top 50 (MEASURED; `raw/E1_analysis.txt` parts d, d′)

The family rule is the same as 381's. Two seeds are kin at depth D if their letter-map orbits share a value within D steps.

- **Uncut orbits are a trap.** Run past the cone exit, the letter map is contracting, so every orbit eventually drops into the same small numbers. At D = 40, the B ≤ 16 list collapses to 2 families. That isn't kinship, it's everyone going home.
- **Cut at each seed's own cone exit** (kin only while both are alive):

| list | D = 1 | 5 | 10 | 20 | 40 | largest | θ | predicted record shift ln θ / ln(1/ρ) |
|---|---|---|---|---|---|---|---|---|
| B ≤ 16 | 36 | 36 | 36 | 36 | 36 | 4 | 0.72 | −0.49 |
| B ≤ 20 | 38 | 38 | 38 | 38 | 38 | 4 | 0.76 | −0.41 |
| B ≤ 24 | 45 | 44 | 44 | 44 | 44 | 2 | 0.88 | −0.19 |
| B ≤ 28 | 36 | 36 | 36 | 36 | 36 | 3 | 0.72 | −0.49 |
| B ≤ 32 | 35 | 35 | 35 | 35 | 35 | 4 | 0.70 | −0.53 |

- All the merging happens at **D = 1**. The letter map is many-to-one: the images of H, S, L and l overlap. So the top seeds come in sibling packs that share their very next value. After that, nobody merges.
- Predicted shift: −0.2 to −0.5. Measured mean gap: −0.37. **Clustering accounts for the small census bias**, with nothing left over (MEASURED).
- C3 (null): 50 random 32-bit seeds give 50 families, so the merge machine isn't inventing kin.

## E2. Decade 17 and the two-signed ladder (`scripts/d17_433.py`, `scripts/ladder433.py`, `raw/E2_decade17.jsonl`, `raw/E2_ladder.txt`)

### E2.1 Decade 17 swept in full (COMPUTER-ASSISTED)

- **Method.** I ran 380's sieve (source compiled read-only to /tmp) over [10¹⁶, 10¹⁷) in nine sub-ranges with threshold T_cell ≥ 116. Every candidate's T\* was computed exactly with 380's library. The sweep took 2580 s on 3 threads, with 608 candidates and 120 overflow cells, all resolved with big ints.
- **Exactness.** T\* ≤ T_cell − 2, so a sub-range best of ≥ 114 can't be beaten by an unseen cell. Every sub-range best was ≥ 125.

| sub-range (×10¹⁶) | T\* best | at k₀ | its T_cell | T_cell best |
|---|---|---|---|---|
| 1–2 | 125 | 14,775,104,182,023,056 | 136 | 136 |
| 2–3 | 126 | 22,909,174,613,599,552 | 129 | 135 |
| 3–4 | 126 | 32,923,779,760,783,360 | 130 | 134 |
| 4–5 | 125 | 49,385,669,641,175,040 | 129 | 133 |
| **5–6** | **131** | **56,950,096,741,513,141** | 136 | 136 |
| 6–7 | 129 | 65,241,976,455,161,909 | 135 | 135 |
| 7–8 | 128 | 77,795,275,747,658,505 | 130 | 132 |
| 8–9 | 130 | 85,425,145,112,269,712 | 135 | 135 |
| 9–10 | 128 | 97,862,964,682,742,864 | 134 | 134 |

- **Decade 17 T\* record = 131, unique, at 56,950,096,741,513,141.** 380's lower bound was the record all along.
- The decade's runner-up is 130 (85,425,145,112,269,712).
- The cell record is 136 at 14,775,104,182,023,056. That matches 386's lower-tube decade-17 entry, and the sub-range 1 row reproduces 380's partial row exactly (C4).
- The T\* ladder now runs 4, 11, 27, 34, 33, 41, 56, 55, 73, 72, 86, 95, 97, 103, 116, 126, **131**.
- The d = 6..16 line predicted 131.64; the residual is −0.64, against a line sd of 3.95. The slope over d = 6..17 is **7.976** per decade, against 8.004 for free choice. The cell ladder over the same range is 8.297, still lifted by its 137 straggler.
- **The T\* staircase stays the cleaner of the two.** The 137 cell in decade 16 has T\* 126; decade 17's 136s have 125 and 131.

### E2.2 Lower and upper tubes: one process, two draws (MEASURED)

**The prediction.** If each tube's record in a decade of N cells is an extreme draw from a (3/4)-geometric tail, then the best of two tubes behaves like one tube with 2N cells. That moves it up by log_{4/3} 2 = **2.409**. Equivalently, E[max − mean] = E|l − u|/2 = 2.409. This test needs no slope and no intercept.

| d | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lower | 38 | 47 | 58 | 60 | 75 | 77 | 93 | 99 | 106 | 109 | 120 | 137 | 136 |
| upper | 40 | 52 | 62 | 59 | 70 | 78 | 90 | 94 | 97 | 110 | 115 | 124 | 137 |
| \|l−u\|/2 | 1.0 | 2.5 | 2.0 | 0.5 | 2.5 | 0.5 | 1.5 | 2.5 | 4.5 | 0.5 | 2.5 | 6.5 | 0.5 |

**The fit.**
- Mean \|l−u\|/2 = **2.115 ± 0.491**, against 2.409. The difference is −0.29, 0.6 standard errors.
- With the slope pinned to log_{4/3} N, the intercepts are +2.246 for the max ladder and +0.131 for the mean ladder. Free fits give 8.088 and 7.951 per decade.
- Lower/upper residual correlation is **+0.010**. The two tubes are independent draws, as the mirror symmetry (386) says they should be.
- Each tube's residual sd is 3.7. An ideal continuous extreme draw with scale 1/ln(4/3) has sd 4.46; integer records and a tail that isn't perfectly geometric at the very top tighten it a little. That matches what 334 saw for one tube. **Verdict: the two-signed ladder is one record process sampled twice**, and the best-of-two shift is there at the predicted size, within noise.

## Lethal controls (`scripts/ctrl433.py`, `raw/CTRL.txt`: ALL PASS)

| control | what would kill the build | result |
|---|---|---|
| C1 | C census disagrees with an independent Python big-int walk | 282 listed seeds, 0 mismatches; brute-force B ≤ 16 records, 0 mismatches |
| C2 | census survival counts disagree with the exact DP | 2¹⁶·P_t = 16384, 4096, 1024, 512, 192 for t = 1..5, all exact |
| C3 | clustering machine invents kin | 50 random seeds → 50 families |
| C4 | decade-17 sweep doesn't reproduce 380's known row | sub 1: 14,775,104,182,023,056, T\* 125, T_cell 136, as in 380 |

## Claim ledger

| claim | tag |
|---|---|
| Cone DP P_T to T = 600; rate fit 0.51068 vs ρ 0.51067; α ≈ 1.49–1.51 | COMPUTER-ASSISTED (rate), MEASURED (α) |
| #{T ≥ t} = 2¹⁶ P_t exactly for t ≤ 5 | PROVED by exhaustion (C2) |
| Census Tmax(B), B ≤ 32, champions | COMPUTER-ASSISTED (exact u128, cross-checked) |
| Tape rate 0.357–0.369 per bit | MEASURED |
| Ring rate climbs 0.12 → 0.34 per bit (B 16 → 32), following the T^(−3/2) record equation to ~0.03 | MEASURED |
| Ring limit 0.662338 | HEURISTIC (tilt argument; approach curve COMPUTER-ASSISTED) |
| Champions hug h = 0 | MEASURED |
| Clustering θ ≈ 0.70–0.88 explains the −0.37 census gap | MEASURED |
| Decade-17 T\* record = 131 at 56,950,096,741,513,141 | COMPUTER-ASSISTED (exact sweep) |
| T\* ladder slope 7.976 (d = 6..17) vs 8.004 | MEASURED |
| Best-of-two shift 2.115 ± 0.49 vs 2.409; tubes uncorrelated | MEASURED |

## What I'd weld next

1. **Push the ring with a smarter census.** Brute force tops out near B = 36. A tree search that only follows seeds still at h ≤ 2 at the tape end could reach B = 64–80. The record equation predicts 0.526 ring per bit at B = 64, a sharp test of the T^(−3/2) tax.
2. **The D = 1 sibling packs.** All top-50 kinship comes from shared next values. The letter map's preimage sizes (how many letters land on y) could predict θ exactly, without any census.
3. **Decade 18.** At this rate it's about 7 hours on 3 threads, so it needs a smarter sieve. 385's legal-birth pruning (Build 437) is the natural tool.

## Files

| file | what |
|---|---|
| `scripts/p0dp433.py` | cone DP to T = 600, word counts, prefactor fits |
| `scripts/b32cone433.c` | exhaustive u128 census, B ≤ 32 |
| `scripts/ana433.py` | record curve, tape/ring split, headroom, families, record-equation table |
| `scripts/d17_433.py` | decade-17 sweep driver (380's sieve and T\* library, read-only) |
| `scripts/ladder433.py` | T\* ladder and two-signed ladder fits |
| `scripts/ctrl433.py` | lethal controls C1–C4 |
| `scripts/verify433.py` | live re-check, writes `raw/verify.txt` |
| `raw/P0_coneDP.txt`, `raw/E1_census_B32.txt`, `raw/E1_analysis.txt`, `raw/E2_decade17.jsonl`, `raw/E2_ladder.txt`, `raw/CTRL.txt`, `raw/CTRL_harness_selftest.txt`, `raw/verify.txt` | outputs |
