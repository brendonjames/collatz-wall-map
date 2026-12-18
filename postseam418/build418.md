# Build 418: Key 4.0a. The post-seam overrun is *exactly* the free run of one integer, the state the relay reaches when the input digits run out. So the ceiling is real. But it's about log₂(y)/2, not log₈. And on every champion, the overrun is a fresh quarter-coin chain (0 to 7 steps, mean 2.5). The exit-born defect is memoryless but not uniform, and the champion and its negative twin split sign exactly at the exit step

Folder: `postseam418/` (`scripts/`, `raw/`, this file). The relay is the B₃,₂ pinned relay in the y-chart (y ≡ 3 mod 8 ↦ (9y + 5)/8, y ≡ 7 mod 8 ↦ (9y + 9)/8), with the TWIN98 chart z = y + 7 for the real-tube objects. n(y₀) is the number of octal digits of y₀. L(y₀) is the number of relay steps survived. The **post-seam overrun** is L − n. (Build 386 calls the seam m\*, and its m\* equals n here: X has n = 76 and L = 78.)

**Read-only dependencies used:** `frontslice370/raw/` (86 champion witnesses), `twinexit401/` (top-20 champions of the 2³⁰ scan, the TWIN98 letter rule, the defect identity), `mirrorbreak386/build386.md` (the seam and the 227-bit champion), `threeswitch335/build335.md` (the real-tube defect D_t), `digitsupply417/raw/E1_free_B32.txt` (the free-run ladder), `reposync411/`, `harness294/`. Not used: `twoshell344` champions. Its objects are cone words in a different chart (3^U ≥ 2^K), not B₃,₂ relay starts. `pingpongtree319` stores only weight tables; its records are the frontslice witnesses already used.

## Scripts

| Script | What it does |
|---|---|
| `postseam418.py` | P0 (identity checks), E1a (107 champions and the exhaustive census below 2²⁴), E1b (exit-defect analysis), E2 (X against its negative twin, 160-digit arithmetic). |
| `exitdefect418.c` | The exit-born defect census over all 4,194,302 seeds z₀ < 2²⁴ (16 s, `__int128` orbits, 400 steps). |
| `verify418.py --verify` | **15/15**. |

**Raw:** `P0.txt`, `E1.txt`, `E1b.txt`, `E1_exitdefect_2p24.txt`, `E2.txt`, `post.json`, `verify.txt`, `harness.txt`, `namescan.txt`.

---

## The short version

1. **The overrun is exactly one free run (PROVED).**
   - Write y₀ = r + 8^d·q. One relay step sends y + 8^d·q to step(y) + 9·8^(d−1)·q: same residue mod 8, same letter. So after d steps, **y_d = z_d + 9^d·⌊y₀/8^d⌋**, with z_d the image of the low digits.
   - Once d ≥ n, the high part is 0 and every remaining input digit is 0. So every further step must be free (y ≡ 3 mod 4). Hence
     > **L(y₀) − n(y₀) = freerun(y_n)**, with no slack, whenever the relay reaches its last digit.
   - This is your "0^∞ vacuum" made exact, and it's sign-aware: the identity only exists for positive y₀ with finitely many digits.
   - Checked on 2,421 random (y₀, d) pairs (0 failures) and on all 107 champions (107/107).

2. **The ceiling (PROVED + COMPUTER-ASSISTED).**
   - y_(t+1) + 9 ≤ (9/8)(y_t + 9) on both letters, so y_n ≤ (9/8)^n(y₀ + 9).
   - Build 417's exact ladder gives freerun(y) ≤ ⌊log₂(y)/1.5⌋ for every y < m₃₅ ≈ 3.4·10²⁰.
   - Together: **L − n ≤ ⌊(n·log₂(9/8) + log₂(y₀ + 9))/1.5⌋**. That's certified while y_n < m₃₅, i.e. for starts up to about 64 bits. Beyond that it's CONDITIONAL on the ladder's slope continuing.
   - Asymptotically (ladder slope 2, HEURISTIC) that's about **0.53·log₂(y₀)**.
   - **Your log₈ hope breaks.** The brief's v₂-based bound assumed a single-letter run. Free runs switch letters, and the switches refill the 2-adic budget (Build 417).
   - **B32P control:** y₀ = 7 has one digit and relays forever. The overrun is infinite, exactly as Lock 5a needs it to fail there.

3. **On real champions the ceiling is loose and the overrun is a fresh coin chain (COMPUTER-ASSISTED / MEASURED).**
   - All 107 champions reach their last digit (86 frontslice witnesses, 20 scan champions, and X).
   - Their overruns run 0 to 7, mean 2.5, against ceilings of 2 to 172.
   - X: n = 76, L = 78, overrun 2 = freerun(y₇₆). The m = 83..86 front witnesses overrun by 4, 3, 4, 4.
   - Exhaustive census of y₀ < 2²⁴: 442 starts reach their last digit. Their overrun shares are **0.742, 0.204, 0.045, 0.009** for k = 0..3, against **(3/4)·4^(−k) = 0.750, 0.188, 0.047, 0.012**.
   - The post-seam state behaves like a fresh random residue. Champions are built by spending weight *before* the seam. After the seam, they get nothing for free beyond the coin flips everyone gets.

4. **The exit-born defect: memoryless, not uniform (MEASURED, 4.19 million seeds).**
   - Following Build 401, the prefix defect is D_t = (8/9)^(T−t)·E_T, so the integer's whole "phantom-ness" is one number E_T at the exit.
   - Its law **depends on the exit residue** z_T mod 8 (mean +0.09 at residue 3, up to +0.48 at residue 4).
   - Given the residue, it is **independent of the exit time T**. All 24 comparisons of T = 2..5 against T = 1 sit below the sampling floor in total variation.
   - It's not uniform on its window: it occupies 84 of 160 bins on [−4, 4], at total variation 0.59 from uniform.
   - **So "equidistributes" breaks, and "forgets the prefix" holds.** The tube point leaves the tube on average 16 steps after the integer exit (3.6% stay 63 or more).

5. **X against its negative twin (E2).**
   - X − 8⁷⁹ has the same residue mod 8⁷⁹. It relays the same 78 steps with the same letters (both die at step 78: X post-seam with overrun 2, the twin pre-seam, since it has 79 digits).
   - Their real-tube defects agree to within **14·(8/9)^(79−t)** at every t < 78: 5·10⁻⁵ at t = 0, 0.44 at t = 77.
   - At the exit step **they split sign: D₇₈(X) = +1.27, D₇₈(twin) = −2.23**.
   - That's where sign meets word: the word is identical, the sign lives entirely in the exit-born defect, and the prefix only sees it shrunk by 8/9 per step backwards.

**Lock 5a verdict.** Lock 5a is a genuine lock. It holds on B₃,₂ (finite overrun, PROVED identity plus a certified ceiling for starts below about 64 bits) and fails on B32P (infinite at y = 7). But it's a *weak* lock. Its ceiling grows like log y, and a long relay only needs n ≈ log₈ y digits pre-seam. So Lock 5a can't stop a hypothetical eternal relay on its own. Such a relay never reaches a seam. All the weight lives pre-seam, which is Lock 5b's job.

---

## P0 (`raw/P0.txt`)

- **P0.1 Digit-feed identity (PROVED).** The relay acts on y + 8^d·q as step(y) + 9·8^(d−1)·q, because the letter only reads y mod 8 and the offset is a multiple of 8. By induction, y_d = z_d + 9^d·⌊y₀/8^d⌋. Past the last digit the input is 0^∞, so each step needs y ≡ 3 mod 4, i.e. a free step. That gives L − n = freerun(y_n) exactly.
- **P0.2 Size bound (PROVED).** (9y + e)/8 + 9 ≤ (9/8)(y + 9) for e ≤ 9. Ceiling: L − n ≤ max{K : m_K ≤ y_n} ≤ ⌊log₂(y_n)/1.5⌋, certified for y_n < m₃₅ (Build 417).
- **P0.3 Control.** On B32P, y₀ = 7 relays 10,000 of 10,000 steps (cap).

## E1a. Champions and census (`raw/E1.txt`)

| source | count | reach last digit | identity holds | overrun range | ceiling range |
|---|---|---|---|---|---|
| frontslice370 witnesses (s_min, m = 1..86) | 86 | 86 | 86 | 0–7 | 2–172 |
| twinexit401 top-20 (2³⁰ scan) | 20 | 20 | 20 | 3–6 | 17–21 |
| X (227 bits) | 1 | ✓ | ✓ | 2 | 159 |

Census below 2²⁴ (4,194,304 seeds ≡ 3 mod 4): 442 reach their last digit. Overrun counts are 328 / 90 / 20 / 4 (k = 0..3).

## E1b. Exit-born defect (`raw/E1b.txt`)

The definition is in `exitdefect418.c`:
- E_T = (1/9)·Σ_(s ≥ T) (8/9)^(s−T)·(d_s − 2σ_s), with d_s the TWIN98 letters and σ_s the tube side of x_s = (z_s + Δ_s)/8;
- Δ_s is computed backward from 400 future letters;
- the sum is truncated at the tube exit G.

Means (and spreads) by exit residue R are flat in T = 1..5 to three decimals:
- R = 0: 0.441–0.447
- R = 1: 0.412–0.413
- R = 3: 0.091–0.093
- R = 4: 0.484–0.485
- R = 5: 0.411–0.416
- R = 7: 0.270–0.275

## E2. Real-tube defect, X against X − 8⁷⁹ (`raw/E2.txt`)

160-digit arithmetic with 1,400 twin steps. D_t follows Build 401's identity D_t = [z_t − (8n_t + 4 + 2σ_t)] + Δ_t − τ_t. The τ tails are truncated at the first gap entry (t = 90 and 89), which affects only terms of size (8/9)^(90−t).

| t | 0 | 24 | 48 | 66 | 72 | 77 | **78 (exit)** |
|---|---|---|---|---|---|---|---|
| D_t(X) | 2.8·10⁻⁵ | 4.7·10⁻⁴ | 7.9·10⁻³ | 0.066 | 0.134 | 0.241 | **+1.271** |
| D_t(twin) | 7.9·10⁻⁵ | 1.3·10⁻³ | 2.3·10⁻² | 0.188 | 0.380 | 0.686 | **−2.229** |

## Controls

| control | result |
|---|---|
| B32P y₀ = 7: infinite overrun | ✓ |
| Identity on 2,421 random (y₀, d) and on 107 champions | 0 failures ✓ |
| Census agrees with the (3/4)·4^(−k) quarter-coin law | ✓ |
| Exit-time independence below sampling floor (24/24) | ✓ |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** ✓ |
| `namescan411.py build418.md` | **NAME SCAN CLEAN** ✓ |
| `verify418.py --verify` | **15/15** ✓ |

## Status ledger

| Statement | Tag |
|---|---|
| y_d = z_d + 9^d⌊y₀/8^d⌋; L − n = freerun(y_n) exactly | PROVED |
| L − n ≤ ⌊(n·log₂(9/8) + log₂(y₀ + 9))/1.5⌋ | PROVED for y_n < m₃₅ (with the 417 ladder); CONDITIONAL beyond |
| L − n ≤ ⌊max v₂/3⌋ (the brief's ceiling) | **REFUTED** (switch runs; Build 417) |
| Overrun ≈ log₂(y₀)/2 asymptotic ceiling | HEURISTIC (ladder slope 2) |
| Champion overruns 0–7; census law (3/4)·4^(−k) | COMPUTER-ASSISTED / MEASURED |
| Exit-born defect equidistributes | **REFUTED** (TV 0.59 to uniform) |
| Exit-born defect is independent of exit time, given exit residue | MEASURED (24/24 below floor) |
| X and its twin share D_t to within 14(8/9)^(79−t) and split sign at the exit | COMPUTER-ASSISTED (160-digit) |
| Lock 5a alone excludes eternal positive relays | **No**: an eternal relay never reaches a seam |

## What I'd weld next

The only way positivity can bite *pre-seam* is through the shadow Ξ > 0 (Build 386: Ξ = 0 on cycles, so an eternal relay with Ξ > 0 diverges) together with the weight of the residue. Lock 5a's clean identity says the vacuum is harmless. So the next attack should couple Ξ's divergence rate (9/8)^t to the digit budget: an eternal positive relay needs about 3 bits per step, forever, and they all have to come from y₀'s fixed, finite expansion. Turn "y₀ has finitely many digits" into a contradiction with "the relay never reaches n". That's the same as M(w) < ∞, Lock 5b.
