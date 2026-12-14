# Build 330: The windowed tube engine is bit-exact and 8× faster. [122224, 122225] is still alive past t = 1,000,000, with its survivors locked in a frozen window 10⁻⁹⁸⁵³ wide. B₅'s holdouts all die (new B₅ record 527,616), and the next B₃,₂ octave tops out at 274,227 with one holdout

Folder: `windowtube330/`
- `scripts/windowtube330.c`: the new engine. It uses lazy q^B windowing, block stepping, OpenMP over families, thread-local ping-pong arenas (no malloc inside a block), checkpoint/resume, and a ghost guard.
- `scripts/ckcompare330.py`: exact state comparison against a 317 checkpoint (as sorted sets of rationals).
- `scripts/pin330.py`: maps the survivor hull of a checkpoint back to ξ exactly.
- `scripts/lastxi330.py`: ξ of the last survivors of a dead cell.
- `scripts/e1table330.py`: the N(t), W(t) table and power-law fits.
- `scripts/sweep330.sh`: the fresh-birth cell sweeper.
- Everything else is in `raw/`.

Loaded from disk: `holdout317/` (`shardedtube317.c`, `build317.md`, `raw/E2_B5_fresh_4096_108253_partial.txt`, and the t = 460,050 checkpoint), `lockstep307/`, `supermart295/`, `harness294/`.

## The short version

1. **The windowing trick is an exact identity, not an approximation (PROVED, P0.1).** At a block start, write each endpoint as x = q^B·H + λ, with H an integer shared by the family. For the next B steps the integer part p^u·q^(B−u)·H stays an integer, so every decision the tube makes (which ninth the fraction sits in, where to cut, which piece is to the left) reads λ alone. New cut edges are born inside the window as (p·⌊λ⌋ + c)/q. The block-end rebase is an exact re-encoding. The proof works for any (p, q, a), and B₃,₂ = (9, 8, 4) and B₅ = (5, 4, 2) are just instances.
2. **The engine matches 317 bit for bit (COMPUTER-ASSISTED, P0.2).**
   - Cell 463 ([4171, 4172]): extinction at **226,797**, peak **4,986**, and **all 226,798 per-step piece counts identical** to 317's. The last survivor's two endpoints are equal as exact 38,670-bit rationals.
   - B₅ [77, 78]: extinction at **5,476**.
   - [122224, 122225]: **6,260** pieces at t = 100,050 and **22,537** at t = 460,050. Then I checked the **whole state**: all 22,537 pieces at t = 460,050 against 317's checkpoint, as exact rationals with up to 78,477-bit numerators. **Zero mismatches.**
   - Block size has no effect: B = 7, 37, 128, 150 and 223 give identical results.
3. **Speed.**
   - On cell 463: 317 runs at 3.9 M piece-steps/s serial; 330 runs at 9.7 M on 1 thread and **32.8 M on 4 threads**, which is **8.4×**.
   - The holdout's first 460,050 steps took **197 s**. 317 needed hours of sharded runs to get there.
4. **E1: [122224, 122225] is alive at t ≥ 1,010,000 (COMPUTER-ASSISTED, exact). The run is still going.**
   - The piece count is growing: N(t) ≈ 0.0097·t^1.11, peak 60,526. W/N, the mean piece length at the current scale, is locked at **0.101 ± 0.001** the whole way.
   - **The new finding is the frozen hull.** The leftmost and rightmost survivors, mapped back to ξ, *stopped moving*. The hull width shrinks in a staircase:

     | t | hull width in ξ |
     |---|---|
     | 100,097 | 10⁻¹¹⁰⁷ |
     | 150,017 to 249,985 | 10⁻²⁴⁵⁶, the same two endpoints |
     | 460,051 to 1,000,065 | **10⁻⁹⁸⁴⁸**, the same two endpoints to 12,000 digits |

   - So **ξ\*\*\* is now known to 9,853 digits** (`raw/E1_xi3_digits.txt`). Survivor sets only shrink, so whenever this cell dies, its last survivor carries these digits (PROVED by monotonicity plus the exact computation). The first 100 are:
     **122224.9734776953839586361108610549969476968323289237506501981220959778471412983168915869183819748550472594**
   - 317's 50 digits match.
5. **E2a: the B₃,₂ octave (262144, 524288] (COMPUTER-ASSISTED).**
   - 29,126 of the 29,127 fresh-birth cells [9k + 4, 9k + 5] are dead.
   - The record ladder past 226,797: **253,186** at [343318, 343319], then **267,463** at [378544, 378545], then **274,227** at [411304, 411305].
   - **One holdout: [454000, 454001].** It is still running at 35+ minutes on one thread, so it outlives every other cell in the octave by a wide margin.
6. **E2b: every B₅ holdout dies, so (4096, 108253] is finished (COMPUTER-ASSISTED).** 317 left five timeouts: its four named holdouts plus [108252, 108253] at the range's edge.

   | cell | extinction | peak | last-survivor ξ (first 30 digits) |
   |---|---|---|---|
   | [30617, 30618] | 218,908 | 14,782 | 30617.2675533940759902954744972 |
   | [74012, 74013] | 305,406 | 27,988 | 74012.5892114268468802139602929 |
   | [106747, 106748] | 397,043 | 12,349 | 106747.843231610174452669432731 |
   | [23692, 23693] | 463,026 | 14,002 | 23692.6357463335542403914652781 |
   | [108252, 108253] | **527,616** | 17,753 | 108252.642333682934135227927238 |

   So **the B₅ tube is empty on [4, 108253], with record 527,616.** That beats B₃,₂'s best finished cell (274,227). The B₅ ladder over (4096, 108253] now reads 172,494 → 463,026 → 527,616.

---

## P0

### P0.1 Lazy q^B windowing invariance (PROVED). Full text: `raw/P0_1_proof.md`.

**Setup.** The map is x ↦ (p/q)x with q = 2^s. The gap is G = (a/p, (a+1)/p) mod 1. 317 stores an endpoint as (X0, tb), with x = p^(J−1)·X0/q^J and J = t − tb + 1.

**Claim.** Fix a block start and B ≥ 1. Write each endpoint of a family as x = q^B·H + λ, with H an integer shared by the family. Then for 0 ≤ u ≤ B:

- (i) x_(t0+u) = p^u·q^(B−u)·H + (p/q)^u·λ, and the first term is an integer.
- (ii) frac(x) = frac(λ_u), and ⌊x⌋ = p^u·q^(B−u)·H + ⌊λ_u⌋.
- (iii) A cut at a gap edge k + c/p (c ∈ {a, a+1}) becomes (pk + c)/q one step later. That equals p^(u+1)·q^(B−u−1)·H + (p⌊λ_u⌋ + c)/q, so the new edge keeps H, and its λ is (p⌊λ_u⌋ + c)/q.
- (iv) Two endpoints of one family are ordered the same way as their λ's.

Every branch in 317's step is a function of these quantities. So the windowed step is 317's step, operation for operation.

**Rebase.** Put T = p^B·H + ⌊λ_L⌋, H' = ⌊T/q^B⌋, R = T mod q^B, λ'_L = R + frac(λ_L) and λ'_R = λ_R − ⌊λ_L⌋ + R. Then q^B·H' + λ' = p^B·H + λ exactly.

**Storage.** λ = M/2^(s·age) with M an integer. One step is M ← p·M, age ← age + 1. An edge's age is 317's J.

### P0.2 Regression (`raw/P0_2_regression.txt`, `raw/P0_2_state460050.txt`)

| test | 317 | 330 | match |
|---|---|---|---|
| [4171, 4172] extinction / peak | 226,797 / 4,986 | 226,797 / 4,986 | ✓ |
| [4171, 4172] per-step N(t), t = 0..226,797 | STEP lines | STEPS file | identical (`cmp`) |
| [4171, 4172] last survivor at t = 226,796 | X0, j | H, M, age | equal as rationals (38,670 bits) |
| B₅ [77, 78] | 5,476 | 5,476 | ✓ |
| [122224, 122225] N(100,050), N(460,050) | 6,260, 22,537 | 6,260, 22,537 | ✓ |
| [122224, 122225] full state at t = 460,050 | 22,537 pieces | 22,537 pieces | **0 mismatches** (sorted exact rationals, up to 78,477 bits) |

The 460,050 state check needs a block boundary at 460,051. 460,050 = 150·3,067, so I reran with B = 150. The B = 128 and B = 150 runs agree on every count.

**Benchmarks:**

| engine | cell 463 wall | piece-steps/s |
|---|---|---|
| 317 serial | 81.0 s | 3.9 M |
| 330, 1 thread | 32.7 s | 9.7 M |
| 330, 4 threads | 9.7 s | 32.8 M |
| 330, 4 threads, holdout 0 → 460,050 | 197 s | 24.5 M |

---

## E1: the holdout [122224, 122225]

**Status: ALIVE at t ≥ 1,010,000.** The run continues in the background (checkpoint every 50,000 steps).

### N(t) and W(t) (`raw/E1_NW_table.txt`)

| t | N(t) | W(t) | W/N |
|---|---|---|---|
| 100,000 | 6,145 | 625.7 | 0.1018 |
| 200,000 | 3,398 | 335.7 | 0.0988 |
| 300,000 | 8,470 | 851.3 | 0.1005 |
| 460,000 | 22,520 | 2,291.8 | 0.1018 |
| 600,000 | 21,335 | 2,166.3 | 0.1015 |
| 800,000 | 45,640 | 4,606.8 | 0.1009 |
| 900,000 | 49,897 | 5,084.6 | 0.1019 |
| 1,000,000 | 40,190 | 4,093.5 | 0.1019 |

**Fits (MEASURED, t ≥ 10⁵).**
- N(t) ≈ 0.0097·t^1.114 and W(t) ≈ 0.00095·t^1.117.
- The rms log-residual is 0.26, so these are swings around a trend, not a clean law. The count dropped to 3,398 at t = 200,000 and then rebounded.

**What W/N = 0.101 says (HEURISTIC).** The mean piece stays the same length at its own scale while the number of pieces grows. Each step stretches pieces by 9/8 and cuts out 1/9 of the line. A piece of length about 0.1 sits around the break-even point, where the stretch and the cuts balance. The cell lives by multiplying pieces, not by growing them.

### The frozen hull (`raw/E1_hull_history.txt`, `raw/E1_xi3_digits.txt`)

Map every survivor endpoint back to ξ = q·x·(q/p)^t. Take the leftmost and the rightmost.

- From t = 460,051 to t = 1,000,065, **both ends are the same two numbers**: identical to 12,000 digits at t = 460k and t = 700k, and the width is still 10⁻⁹⁸⁴⁸ at 1M.
- One piece's own scale at t = 10⁶ would be (8/9)^t ≈ 10⁻⁵¹¹⁵⁰. So the survivors are a **cluster** spread over a fixed window, not one point shrinking to nothing.
- The hull moves only when an outermost family dies: 10⁻¹¹⁰⁷ at 100k, then 10⁻²⁴⁵⁶ from about 150k to 250k, then 10⁻⁹⁸⁴⁸ from somewhere before 460k on.
- So the cell's long life is all happening **inside** a 10⁻⁹⁸⁵³ window. The edges of that window are themselves survivors that keep finding the allowed eighths.

**What this pins (PROVED, by monotonicity plus the exact computation).**
- Any survivor at any later time lies in this window. So if the cell dies, its last-survivor ξ agrees with ξ\*\*\* to 9,853 digits.
- If the cell never dies, every immortal point lies in the window too.

---

## E2

### E2a. B₃,₂ octave (262144, 524288], fresh-birth cells [9k + 4, 9k + 5], k = 29,127..58,253 (`raw/E2_B32_octave_262144_524288.txt`)

- There are 29,127 cells. The cap was 2,000,000 steps.
- 29,126 are dead: median lifetime 40, mean 306.
- **Record jumps past 226,797:** 253,186 at [343318, 343319], 267,463 at [378544, 378545], and **274,227** at [411304, 411305].
- **Holdout: [454000, 454001] (k = 50,444).** It is still running, past 35 minutes on one thread. For scale, the 274,227 record took 165 s.
- Status: **OPEN**. Its result goes in the next report.

### E2b. B₅ holdouts in (5, 4, 2) mode (`raw/E2_B5_holdouts.txt`)

All five of 317's timeouts are dead, with last-survivor ξ to 60 digits in the raw file. **The B₅ tube is empty on [4, 108253]**: COMPUTER-ASSISTED, combined with 317's fresh-birth theorem, which says only cells [5k + 2, 5k + 3] can set records.

---

## Controls (`raw/CTRL.txt`, `raw/CTRL_heavytail.txt`)

| control | result |
|---|---|
| ξ = 0 ghost, cell [0, 1] | **refused loudly**: `GHOST REFUSED … xi = 0, the fixed point of x -> (p/q)x`, exit code 7. Before the guard, the window check aborted at edge age 833, also loud, just not named. |
| [5, 6] B₃,₂ | dies at **33**, for B = 128 and B = 7 |
| block-size independence | B = 7, 37, 128, 150, 223 all give identical extinctions or states |
| B₅ vs B₃,₂ heavy tail | P(T > x) ≈ x^−1.05 for B₃,₂ (octave 2¹⁸–2¹⁹) and x^−1.20 for B₅ ((4096, 108253]), over 10³–10⁵. Both are heavy, and B₃,₂ is heavier. Yet B₅'s finished maximum (527,616) beats B₃,₂'s finished octave maximum (274,227). Tails this heavy are dominated by single cells. |
| B₅,₃, B₃, halving wire | no critical two-branch tube to run, as in 317. B₅,₃'s relay is subcritical (λρ = 1/109). B₃ and the wire have no expanding branch. |

---

## Audit 269 placement

| Finding | Tag | Bucket |
|---|---|---|
| Lazy q^B windowing is an exact identity, any (p, q, a) | PROVED | A |
| windowtube330 = 317 engine (463 per-step, full 460,050 state) | COMPUTER-ASSISTED | D |
| [122224, 122225] alive ≥ 1,010,000 | COMPUTER-ASSISTED | D |
| Survivor hull frozen at 10⁻⁹⁸⁴⁸ from t ≤ 460k to 1M; ξ\*\*\* to 9,853 digits | PROVED + COMPUTER-ASSISTED | D |
| N(t) ~ t^1.11, W/N = 0.101 | MEASURED | C |
| Pieces live at break-even length | HEURISTIC | C |
| B₃,₂ octave (262144, 524288]: record 274,227; 29,126/29,127 dead | COMPUTER-ASSISTED | D |
| [454000, 454001] | OPEN | — |
| B₅ empty on [4, 108253], record 527,616 | COMPUTER-ASSISTED | D |
| Infinite relay / an immortal ξ in the tube | OPEN | empty cell |

## Standing benchmarks after Build 330

- **Engine:** 32.8 M piece-steps/s on 4 cores, 8.4× 317, exact. Resume the holdout with `RESUME=<ck> CKPT=<ck> CKEVERY=50000 windowtube330 9 3 4 122224 122225 TMAX 128 10000`.
- **B₃,₂ tube:**
  - empty on [6, 262144] except [122224, 122225], which is alive at ≥ 1,010,000 with ξ\*\*\* known to 9,853 digits;
  - the octave (262144, 524288] is empty except the holdout [454000, 454001].
- **B₃,₂ record ladder (finished cells):** 11,876 → 226,797 → 253,186 → 267,463 → 274,227.
- **B₅ tube:** empty on [4, 108253]. Record ladder: 5,476 → 8,377 → … → 172,494 → 463,026 → **527,616**.

---

## Addendum (written during Build 332): the record cell died

The background run of [122224, 122225] finished. **The cell is EXTINCT at t = 2,364,280** (last survivor at t = 2,364,279), with peak 60,526 pieces and 6,938 s of wall time. That is the new B₃,₂ tube record, by a factor of about 8.6 over the octave record 274,227 (COMPUTER-ASSISTED, exact engine, same binary as the rest of this build).

- The piece count did not keep growing like t^1.11. It peaked at 60,526 near t = 900k, then decayed in waves: 40,190 at 1.0M, 14,557 at 1.2M, 5,224 at 1.9M, 5,272 at 2.3M, 179 at 2.36M, and 0 at 2,364,280. The full table is `raw/E1_deep_progress_final.txt`.
- The last survivor's two endpoints, mapped back to ξ, agree on at least 12,007 characters (that is the precision I computed to), and they agree with **all 9,854 characters** of the frozen-hull digits at t = 1,000,065 (`raw/E1_xi3_digits.txt`). So the frozen hull was the champion ξ\*\*\* exactly, as read: one point, sliced finer and finer, and it ran out at 2,364,280 steps. The digits are in `raw/E1_lastsurvivor_xi.txt`.
- The holdout [454000, 454001] is still running.
