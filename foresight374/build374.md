# Build 374: two-bit foresight finds the true weight-11 and weight-12 champions blind, lifts the steering slope from 136 to 151 steps per bit, and the tiered walk is exact but only 1.2× faster

Folder: `foresight374/`. Synced from `collatzjump345/` (jump engine, beam, certificate checker, archived census runs), `collatzcone329/`, `twoshell344/` (B₃,₂ census to weight 28), `fastcone328/` (B₃,₂ letters), `harness294/`.

Scripts:
- `walk128_374.c`: the 345 engine with a JUMP4 tier (12 → 4 → 1) and a 127-bit walk entry from the two low limbs.
- `regress374.sh`: node-for-node regression against 345's archived runs.
- `p0_374.py`: P0.1 checks.
- `fscore374.c` + `foresight374.py`: the two-bit foresight beam, with the scorer in C behind ctypes.
- `burst374.py`: three-bit bursts.
- `b32steer374.py`: B₃,₂ far-bit steering, exact Python.
- `verifyb32_374.py`: B₃,₂ certificates.
- `ctrl374.py`: controls.
- `anab374.py`: slopes, floors, wall slack.

The 3x+1 certificates are produced by 345's own `verify345.py`, unchanged.

## The short version

1. **Two-bit foresight recovers the true champions blind (COMPUTER-ASSISTED).** From {27, 71} alone, with no seed, the foresight beam (W = 64, full windows) finds **Emax(11) = 1009** with exactly the census champion {0, 1, 2, 6, 39, 47, 98, 339, **501, 509, 518**}. It then finds **Emax(12) = 1241** with {…, 950}, and it takes 5 seconds. The one-bit beam stalls at 944 / 1054.
   - Foresight did it the way you guessed, through runners-up. At K = 9 the beam still held {…, 339, 501}: life 595, foresight score 684, a runner-up next to the K = 9 champion {…, 339, 440} at 633. At K = 9 → 10, foresight ranked {…, 501, 509} by its child {…, 518} = 1009, even though its own life is only 607, and kept it.
   - The three-bit burst from the K = 8 champion finds {501, 509, 518} → 1009 directly when the window is 120 steps, but not at 60. Bit 501 lands 50 steps before the parent's death, and its partners need room after it.
2. **The steering slope rises from 136 to 151 steps per bit, not to 178 (MEASURED, every champion certified).**

   | run | slope (K ≥ 50) | L(100) | L(150) |
   |---|---|---|---|
   | 345 one-bit, W = 256 | 138.8 | 13,156 | 20,174 |
   | foresight, W = 64, windows 250 | 147.2 | 14,163 | — |
   | **foresight, W = 256, windows 250** | **151.5** | **14,535** | **22,153** |

   That's about +15 steps per bit, a third of the gap to the saddle's 178. Wider windows (500) didn't help (144.4). So myopia was a real part of the gap, but not all of it.
3. **New certified floors (COMPUTER-ASSISTED):**
   - **Emax(13) ≥ 1321**, **Emax(14) ≥ 1428**, **Emax(15) ≥ 1603**;
   - Emax(20) ≥ 2355, Emax(50) ≥ 7046, Emax(100) ≥ 14,535, Emax(150) ≥ 22,153, Emax(151) ≥ 22,259.

   Every champion from K = 5 to 151 drops at exactly L + 1 and has x ≥ 2³⁸ (`ALL OK` in every certificate file).
4. **Champions do not hug the wall (MEASURED).** The slack at death, U·log₂3 − L, is spread like a uniform number in [0, 1): mean 0.542, median 0.545, and 4.8% below 0.05 over 147 champions. The K = 12 champion's 0.026 was a one-off. (PROVED: the failing step is always even, so the slack at death always lies in [0, 1).)
5. **The tiered walk is exact (PROVED + exhaustive checks), but the speed gain is modest (MEASURED).**
   - The JUMP4 guard has 0 violations over every offset pattern.
   - The tiered walk equals single steps on 200,000 random cone states.
   - K = 1..11 match 345/329 node for node (0 differing lines), with the tier on or off and with 63-bit or 127-bit entry.
   - **Single steps fall 3.2×** (3.2·10¹⁰ → 1.0·10¹⁰ at K = 11), and **big-integer walks fall 13×** (3.7·10⁸ → 2.8·10⁷).
   - Wall time at K = 10 goes from 9.3 s to **7.8 s (1.2×)**, best of 3 on an otherwise idle box, and K = 11 from 212.9 s to **166.2 s (1.28×; 605 → 774 M nodes/s)**.
   - The walks were never the whole cost. The per-node tree work and the jump bookkeeping now dominate.
6. **B₃,₂ steering rediscovers the exact weight-28 champion depth (COMPUTER-ASSISTED).**
   - With the two-bit beam at W = 256 (or the one-bit beam at W = 1024), far-bit steering from weight 6 hits **Emax(28) = 105** exactly, with a certified x ≥ 2³², and hits 18 of the 23 exact census values for K = 6..28.
   - Out to K = 80 the slope is **4.72 returns per bit** against the saddle's 5.44, i.e. 87% of the saddle. 3x+1 foresight reaches 151.5/178.15 = 85%: the same fraction.

The empty cell is still empty. Floors are lower bounds on Emax; they don't make anything drop.

---

## P0. The tiered walk

### P0.1 The JUMP4 tier (PROVED; checks in `raw/P0_374.txt`)

**Lemma (affine 4-jump).** T⁴(16q + r) = 3^(u₄(r))·q + T⁴(r) for every integer q, with r's four letters. The proof is 345's induction with 12 replaced by 4. Checked on all 16 residues × 64 random 300-bit q: 0 failures.

**Guard.** REQ4[r] = max over s = 1..4 of (s − FL[u_s(r)]). If FL[U] − t ≥ REQ4[r], all four steps stay in the cone, by superadditivity of the floor: FL[U + u_s] ≥ FL[U] + FL[u_s] ≥ t + s. That is 345's Lemma 3 verbatim.

The table (T⁴(r), u₄, REQ4):

| r | T⁴(r) | u₄ | REQ4 |
|---|---|---|---|
| 0 | 0 | 0 | 4 |
| 1 | 1 | 2 | 1 |
| 2 | 2 | 2 | 2 |
| 3 | 2 | 2 | 1 |
| 4 | 1 | 1 | 3 |
| 5 | 1 | 1 | 3 |
| 6 | 4 | 2 | 1 |
| 7 | 13 | 3 | 0 |
| 8 | 2 | 1 | 3 |
| 9 | 17 | 3 | 1 |
| 10 | 2 | 1 | 3 |
| 11 | 20 | 3 | 0 |
| 12 | 8 | 2 | 2 |
| 13 | 8 | 2 | 2 |
| 14 | 26 | 3 | 1 |
| 15 | 80 | 4 | 0 |

So REQ4 ≤ 4, as you said.

**Exhaustive check.** The guard depends on U only through the offsets FL[U + k] − FL[U], k = 0..4, and there are 5 such patterns over all U < 12,095. Across every pattern, r and slack: **185 guarded jumps, 0 violations**. There were 135 refusals, of which 20 (14.8%) would have been safe; those fall back to single steps.

**The tier and the wide entry.**
- (c) The tiered walk (12 if v ≥ 13 and its guard holds, else 4 if v ≥ 5 and its guard holds, else 1) gives the same (t, U, letters) as single steps on **200,000 random cone states**, with z 400 bits and a 127-bit window: 0 mismatches. 32,614 of them ran out of bits, 167,090 hit the wall.
- (d) The child's low 127 bits computed from the parent's two low limbs, (l₀ + 2⁶⁴l₁ + [b]·(3^U mod 2¹²⁸)), then one step, equal the full-precision child on 100,000 random parents up to 640 bits: 0 failures. Odd multiplier, added constant and exact halving all commute with reduction mod 2¹²⁸, losing one bit per step.

### P0.2 Regression and speed (`raw/E0_regress_K1_11.txt`, `raw/E0_tier_onoff.txt`, `raw/E0_speed.txt`)

**Node for node.** K = 1..10 against 345's archived per-K runs, and K = 11 against `E0_K11_final_engine.txt` (128,709,043,746 nodes, Emax 1009): **0 differing W, M or deepest lines at every K**. At K = 8, 9, 10, all four combinations (tier on/off × entry 63/127 bits) are also identical.

**Walk-iteration breakdown at K = 11:**

| | 345 | 374 |
|---|---|---|
| 12-jumps | 9.05·10⁹ | 7.06·10⁹ (+ 3.3·10⁸ in big walks) |
| 4-jumps | — | 5.60·10⁹ (+ 4.1·10⁷) |
| single steps | 3.22·10¹⁰ | **1.01·10¹⁰** (+ 6.1·10⁷) |
| big-integer walks | 3.70·10⁸ (7.1% of walks) | **2.79·10⁷ (0.54%)** |

The brief hoped for under 0.0001% big walks. That doesn't happen: 127 bits run out after about 120 steps, and the long walks are exactly the ones that matter. The replays now cost about 1% of walk steps, so I left the "continue forward" fix unbuilt. It would save at most that.

**Speed (3 threads, same box, best of 3 at K = 10):**

| engine | K = 10 wall | rate | K = 11 wall | rate |
|---|---|---|---|---|
| 345 (rerun here) | 9.3 s | 611 M/s | 212.9 s | 605 M/s |
| 374, tier off, 127-bit entry | 9.3 s | 609 M/s | — | — |
| 374, tier on, 63-bit entry | 8.6 s | 658 M/s | — | — |
| 374, both off | 9.9 s | 572 M/s | — | — |
| **374, tier on, 127-bit entry** | **7.8 s** | **731 M/s** | **166.2 s** | **774 M/s** |

The two fixes only help together, and the total is 1.2–1.3×. Single steps were 3/4 of walk *iterations*, but iterations weren't 3/4 of the *time*: each node still pays its own tree bookkeeping. K = 13 is still about a day of compute.

---

## E1. Foresight steering on 3x+1

### E1.1 The scorer (`fscore374.c`)

345's restart identity does all the work: T^b(x + 2^b) = T^b(x) + 3^(U_b).
- For a beam member x, Python records the exact orbit once and keeps the low 768 bits and U at the last few hundred times.
- For every b₁ in the window, C restarts x′ = x + 2^(b₁) from that snapshot plus 3^U, walks it to death (life L₁), and records its own snapshots.
- For every b₂ in [L₁ − w₂, L₁], it restarts x″ = x′ + 2^(b₂) from x′'s snapshot, which is the restart identity on x′'s orbit, and walks to L₂.
- The score is S(x′) = max L₂. The beam keeps the W best x′ by (S, L₁).

Every walk consumes one bit per step from 768, and any walk that runs out is redone exactly in Python. Over all the runs there was **one** such fallback.

**Controls on the scorer:**
- In one-bit mode (w₂ = −1) at W = 64 it reproduces 345's `beam_far64.txt` **line for line**: same lives, same bits, same pool sizes.
- At W = 256 with a 250-step window it reproduces `beam_far256.txt` exactly through K = 106. It parts ways at K = 107, where 345's full window found a landing spot more than 250 steps before the parent's death that the 250-window can't see.

### E1.2 Blind recovery of 1009 and 1241 (`raw/beam_f64full.txt`, certified in `raw/VERIFY_f64full.txt`)

| K | true Emax | 345 one-bit, W = 64 | **foresight, W = 64, full windows** | bits added |
|---|---|---|---|---|
| 8 | 551 | 551 | 551 | 339 |
| 9 | 633 | 633 | 633 | 440 (the beam also keeps 501) |
| 10 | 817 | 817 | 817 | 530, 592 |
| 11 | 1009 | 944 | **1009** | **501, 509, 518** |
| 12 | 1241 | 1054 | **1241** | 950 |
| 13 | ? | 1180 | **1321** | 1203 |
| 14 | ? | 1275 | **1428** (lookahead) | 1179, 1217 |

The K = 11 champion is exactly the census word. The route: at K = 8 → 9 the state {…, 339, 501} (life 595, foresight score 684) survives in the beam as a runner-up; the K = 9 champion is {…, 440} at 633. At K = 9 → 10 foresight ranks {…, 501, 509}, whose own life is only 607, by its child {…, 518} = 1009, and keeps it. So the three-bit coordinated move is found by width (keeping 501 alive) plus one bit of foresight (seeing 518 behind 509).

**Three-bit bursts** (`raw/E1_burst3.txt`), from each true champion, with every b₁, b₂, b₃ in a window of w steps before the current death:

| start | w = 60, best +3 | w = 120, best +3 |
|---|---|---|
| K = 8 (551) | 844 at K = 11 | **1009 at K = 11, {501, 509, 518}** |
| K = 9 (633) | 931 | 947 |
| K = 10 (817) | 1057 | 1058 |
| K = 11 (1009) | 1418 at K = 14 | 1428 |
| K = 12 (1241) | 1558 at K = 15 | 1583 |

The K = 11 champion's first bit sits 50 steps before the K = 8 parent's death. Its partners need room after it, so the 60-step window misses and the 120-step window finds it. The K = 9 and K = 10 champions are dead ends for three-bit extensions (931–1058 < 1009–1241): the champion lineage runs through non-champion parents.

### E1.3 High-altitude slope (`raw/beam_f256w250.txt`, `raw/beam_f64w250.txt`, `raw/beam_f64w500.txt`, `raw/beam_g256ctrl.txt`; certificates `raw/VERIFY_*`)

| run | slope, K ≥ 50 (steps/bit) | 1/slope | L(13, 14, 15) | L(50) | L(100) | L(150) |
|---|---|---|---|---|---|---|
| 345 one-bit, W = 64 | 131.2 | 0.00762 | 1180, 1275, 1412 | 6016 | 12,787 | 19,149 |
| 345 one-bit, W = 256 | 138.8 | 0.00721 | 1199, 1401, 1470 | 6312 | 13,156 | 20,174 |
| one-bit, W = 256, window 250 (control) | 138.4 | 0.00723 | same as 345 | 6312 | 13,156 | 20,124 |
| foresight W = 64, windows 250 | 147.2 | 0.00680 | 1321, 1428, 1603 | 6764 | 14,163 | — |
| foresight W = 64, windows 500 | 144.4 | 0.00693 | 1321, 1428, 1603 | 6981 | 14,191 | — |
| **foresight W = 256, windows 250** | **151.5** | **0.00660** | **1321, 1428, 1603** | **7046** | **14,535** | **22,153** |
| saddle | 178.15 | 0.0056131 | | | | |

**Reading it.**
- Foresight adds about 13 steps per bit at equal width (W = 256: 138.8 → 151.5), and width adds about 4 (W = 64 → 256), the same as 345 saw for the one-bit beam.
- Wider windows don't help: 500 is slightly worse than 250 at W = 64. More candidates of the same shape just crowd the beam.
- The overall K/L at K = 150 is 0.00677, against c_e* = 0.0056131.
- So the brief's either/or comes out "both". Myopia was real and worth a third of the gap. The rest is not cured by one more bit of foresight or more width, and nothing here points to a hard carry barrier either. It looks like a slowly closing search gap, not a wall (HEURISTIC).

**Why foresight helps only so much (HEURISTIC, from 345's best-of-N picture).** Each new bit is worth about ln N/Λ steps with Λ = 0.034688, where N is the number of useful landing spots. Two-bit foresight squares the effective N for the pair, which is worth at most ln N/Λ more spread over two bits, i.e. half a bit's worth per bit. With N in the low hundreds that is tens of steps per bit at most. The +13 measured fits. Closing to 178 needs the beam to keep the right *runner-up* lineages alive for many levels, not just look one level further.

### E1.4 Wall slack (`raw/ANA374.txt`)

**PROVED:** a walk always dies on an even step. An odd step adds log₂3 > 1 to the floor and 1 to the time, so it can't cross. Death means L + 1 > FL[U], so the slack U·log₂3 − L is in [0, 1).

**MEASURED, over the 147 best champions K = 5..151:** mean 0.542, median 0.545, 4.8% below 0.05, 19.7% below 0.25. That is a uniform spread. The champions do **not** cluster on convergents of log₂3. The K = 12 champion's 0.026 and the K = 14 champion's 0.051 are the only two below 0.06 among K ≤ 20. Steering on {U·log₂3} directly would be steering on noise.

---

## E2. Floors and the B₃,₂ comparison

### E2.1 3x+1 floors (COMPUTER-ASSISTED; `raw/BEST_floors.txt`, all certified)

**Emax(13) ≥ 1321, Emax(14) ≥ 1428, Emax(15) ≥ 1603**, Emax(16) ≥ 1705, Emax(17) ≥ 1957, Emax(18) ≥ 2017, Emax(19) ≥ 2215, Emax(20) ≥ 2355, Emax(30) ≥ 3899, Emax(50) ≥ 7046, Emax(100) ≥ 14,535, Emax(150) ≥ 22,153.

Each comes with an explicit x, S₂(x) = K, x ≥ 2³⁸, which stays at or above itself for L steps and drops at exactly L + 1. So the all-ℕ drop bound at weight K can never be below L + 1. For comparison with the census's per-level increments (184, 192, 232 at K = 10, 11, 12), the floors climb by 80, 107 and 175 at K = 13, 14, 15. If the census is run at K = 13 one day, these are the numbers to beat.

### E2.2 B₃,₂ far-bit steering (`raw/B32_ANA.txt`, certificates `raw/VERIFY_b32beam_*.txt`)

Same mechanics on B₃,₂:
- **The letters.** H: y/2; S: (3y+1)/4; L: (9y+5)/8; l: (9y+9)/8.
- **The cone.** 3^U ≥ 2^Kb after each return.
- **The restart identity.** It holds because each letter reads exactly the bits it consumes, so R^(t*)(x + 2^b) = R^(t*)(x) + 3^(U_(t*))·2^(b − Kb_(t*)) at the last t* with Kb_(t*) ≤ b.

I proved that and checked it by the certificates. The beam is seeded with the W longest-lived x < 2¹⁶ of weight 6.

| K | 6–16 | 17 | 23 | 24 | 25 | 26 | 27 | **28** |
|---|---|---|---|---|---|---|---|---|
| true Emax (344) | 5 … 49 | 55 | 79 | 87 | 94 | 95 | 100 | **105** |
| one-bit W = 64 | all exact | 52 | 76 | 85 | 87 | 88 | 90 | 93 |
| two-bit W = 256 | all exact | **55** | 77 | 85 | 87 | 93 | 96 | **105** |
| one-bit W = 1024 | all exact | **55** | 77 | 85 | 87 | 93 | 96 | **105** |

- Both wide runs hit 18 of 23 exact values. At K = 28 they hit the census maximum exactly, with an x ≥ 2³² that drops at return 106. That's an independent constructive confirmation of 344's sharp bound.
- **Slope over K = 30..80:** 4.58 (one-bit W = 64), 4.47 (one-bit W = 256), **4.72** (two-bit W = 256, and one-bit W = 1024), against the second saddle 1/0.18383 = **5.44 returns per bit**. That's 87% of the saddle, against 85% for 3x+1 foresight.
- On B₃,₂, width did as much as foresight. Lives are short (100–350 returns) and the beams are small (pool 500–12,000), so W = 1024 already covers most of the useful landing spots.

---

## Controls (`raw/CTRL374.txt`, plus the regression files)

| control | result |
|---|---|
| 5x+1 jump identities (12-step on 4096 × 4 q, 4-step on 16 × 16 q) | 0 failures |
| 5x+1 cycles 13, 17, pure cone, tiered vs single | both die at step 7 (life 6), words UUUDDD and UUDDUD, **agree** |
| 5x+1 every 1 ≤ x < 20,000, cap 3000 | 0 disagreements; x = 7 hits the cap (divergent, as it must) |
| 3x+1 every 1 ≤ x < 200,000 | 0 disagreements; longest life 134 (x = 35,655) |
| negative cycles −1, −5, −17 (2-adic, 400 bits) | ride the cone until the bits run out, both ways, words equal; residue weight m, m − 1: infinite weight |
| ghosts 76/5, 251/13, 19/5 | lives 0, 7, 4 both ways; weights ≈ m/2 |
| B₃ odd-to-odd | 0 mismatches over odd x < 40,001 |
| halving wire | root-only tree, guards never fire |
| tier on/off × entry 63/127, K = 8, 9, 10 | 0 differing lines |
| equality with 345/329, K = 1..11 | 0 differing lines |
| one-bit scorer vs 345's beam (W = 64) | line for line |
| every new champion, 3x+1 (K = 5..151) and B₃,₂ (K = 6..80) | exact big-integer certificate, **ALL OK**, drop at exactly L + 1 |
| `blindspot_harness.py --selftest` | SELFTEST PASSED |

---

## Audit 269 placement

| bucket | what landed |
|---|---|
| **A** | JUMP4 guard lemma (PROVED, exhaustive); 127-bit entry exactness (PROVED); death-on-even-step and slack ∈ [0, 1) (PROVED); B₃,₂ restart identity (PROVED) |
| **C** | foresight slope 151.5 vs greedy 138.8 vs saddle 178.15 (MEASURED); B₃,₂ slope 4.72 vs 5.44 (MEASURED); uniform wall slack (MEASURED); best-of-N account of the foresight gain (HEURISTIC) |
| **D** | blind recovery of the exact Emax(11), Emax(12) champions; floors Emax(13..15) ≥ 1321, 1428, 1603 and Emax(K) ≥ L(K) to K = 151; B₃,₂ beam hits Emax(28) = 105 exactly (COMPUTER-ASSISTED) |
| **Empty cell** | **Still empty.** |

## Status ledger and benchmarks

| benchmark | before | now |
|---|---|---|
| 3x+1 sparse drop (all ℕ) | S₂ ≤ 12 ⇒ ≤ 1242 steps, sharp (345) | unchanged |
| Emax lower bounds, 3x+1 | L(13) ≥ 1180 … L(150) ≥ 20,174 (345) | **L(13) ≥ 1321, L(14) ≥ 1428, L(15) ≥ 1603 … L(150) ≥ 22,153, L(151) ≥ 22,259** |
| constructive slope | 136.4 steps/bit | **151.5 steps/bit** (saddle 178.15) |
| census engine | 0.62·10⁹ nodes/s (3 cores) | **0.77·10⁹ nodes/s at K = 11**, exact to K = 11 |
| B₃,₂ constructive | none | Emax(28) = 105 rediscovered; slope 4.72 returns/bit (saddle 5.44) |
| wall break | No | **No** |

## Where this points

1. **Keep lineages, not states.** The K = 11 champion came through a K = 9 state that was not the K = 9 champion. Foresight rescues lineages one level ahead. A beam that scores each state by the best descendant found *so far* (back-propagating record lives up the tree) would keep promising lineages alive for many levels at no extra walking cost. That's the cheapest next push toward 178.
2. **K = 13 on the census needs a different engine, not a faster walk.** The walk is now only a minority of the cost. The floor 1321 is the target to beat.
3. **The wall-slack idea is dead.** Champions die with slack spread uniformly in [0, 1), so there is nothing to steer on there.
