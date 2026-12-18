# Write-ups for builds 475–504, in order

Each build's own report (`buildNNN.md`), copied verbatim from its folder. Builds 500–504 are the Build-500 milestone: Key 6.0, the 40-entry atlas, the seam preprint v2, the clean gate to 502 and the loot box.

## Contents

- Build 475: `cofactor475/`
- Build 476: `horizonfree476/`
- Build 477: `rho4shot477/`
- Build 478: `freecap8_478/`
- Build 479: `aperiodic479/`
- Build 480: `seamcheck480/`
- Build 481: `r5clash481/`
- Build 482: `fast108_482/`
- Build 483: `ray16_483/`
- Build 484: `coweight12leaves_484/`
- Build 485: `twobit10board_485/`
- Build 486: `sixbit480_486/`
- Build 487: `nafpoly487/`
- Build 488: `alldoverlap488/`
- Build 489: `highcoset489/`
- Build 490: `dbnsdip490/`
- Build 491: `door971_491/`
- Build 492: `greedyrise492/`
- Build 493: `halfk24prune_493/`
- Build 494: `openpiece494/`
- Build 495: `allLgap495/`
- Build 496: `reson98_496/`
- Build 497: `streambeam497/`
- Build 498: `kinlattice498/`
- Build 499: `exactgrid499/`
- Build 500: `key6milestone500/`
- Build 501: `hundreds501/`
- Build 502: `seampaper_v2_502/`
- Build 503: `cleangate503/`
- Build 504: `lootbox504/`


---

# Build 475: Lock 5a. The "switch refund" turns out to be two different things, and both are exact now. The 2-adic one is pure bookkeeping (every word costs exactly 3K − 1 bits, and each switch recycles one stop bit). The size one lives in a fair 3-bit digit coin that doesn't care about switches at all. And the cheap-looking (+5, +17) relay was a mirage: pushed to K = 46 its ladder sits on slope 2.08, the same as B₃,₂

Folder: `cofactor475/` (`scripts/`, `raw/`, this file). The relay family is 448's: letter L is y ≡ 3 mod 8 ↦ (9y + e₃)/8, letter L′ is y ≡ 7 mod 8 ↦ (9y + e₇)/8, a step is free when y ≡ 3 mod 4. B₃,₂ is (+5, +9). The "cheapest (++) relay" from 448 is (+5, +17), gap 12. F_K is the set of classes mod 2^(3K−1) that survive K free steps, and m_K is its least positive element.

**Read-only deps used:** `freecarry447/` (its K ≤ 44 ladder and engine design), `signalign448/` (the relay grid and the 1.66 data point), `key5arena450/` (context only), `reposync411/`, `harness294/`. Nothing outside `cofactor475/` was written.

| file | what it does |
|---|---|
| `scripts/cofactor475.c` | `tree`: walks the whole F_k tree to K = 23 for any (e₃, e₇) and logs, per level, the child digits, digit pairs, zero-digit statistics (unconditioned, after a zero, at a switch, at a stay), the terminal zero-streak histogram and the max refund. `ladder`: the 447 branch-and-bound with the offsets as parameters, OpenMP on 4 threads. |
| `scripts/p0e1_475.py` | The exact checks (class formula, word bijection, sibling law, refund bracket, switch cofactor law on every ladder record) and the pooled coin statistics. Writes `raw/P0_E1.txt`, `raw/P0_E1.json`. |
| `scripts/verify475.py` | `raw/verify.txt`. |

---

## The short version

1. **Every word is exactly one class, with a closed form (PROVED).** Write the first K − 1 letters as a word w and compose those steps: 8^(K−1)·y_(K−1) = 9^(K−1)·y₀ + C_w. The only extra condition is y_(K−1) ≡ 3 mod 4. So

   > r_w = 9^−(K−1) · (3·8^(K−1) − C_w) mod 2^(3K−1),

   and w ↦ r_w is a bijection between the 2^(K−1) words and the 2^(K−1) classes of F_K. Checked exactly: 16,382/16,382 classes on each relay, K = 2..14.

2. **The sibling law (PROVED).** Each class at level k has exactly two children, r + a·2^(3k−1), one per letter, and their digits always differ by **δ = (e₇ − e₃)/4 mod 8**. Here's why in one line: bumping a by 1 moves y_(k−1) by 4·9^(k−1) ≡ 4 mod 32, and the two letters' targets for y_(k−1) mod 32 sit (e₃ − e₇)·9⁻¹ apart. Since 9 ≡ 1 mod 8, the gap in digits is −δ. B₃,₂ has δ = 1, so siblings are neighbours (0,1), (1,2), …, (7,0). The gap-12 relay has δ = 3, so they are (0,3), (0,5), (1,4), …. Checked on all nine (++) relays of the 448 grid.

3. **The 2-adic refund is bookkeeping, and it's exact (PROVED).** Inside a run of ℓ steps on a letter with offset e, y + e = 4·8^ℓ·u with u **odd** (the run stops because u is odd, and the next step is free because of the 4). At the switch to offset e′:

   > **v₂(9^ℓ·u + (e′ − e)/4) = 3·(length of the next run).**

   That's the queue's "9^a·u + 1" (on B₃,₂ the shift is ±1; on the gap-12 relay it's ±3). Going into the final, cut-off run you only get ≥ 3ℓ − 2. All 498 switches inside the 447 records (K ≤ 44) and all 556 switches inside the new gap-12 records (K ≤ 46) obey it.

   Now the bill. Naively a run costs 3 bits per step plus 1 stop bit (u odd), so s runs would cost 3K + s bits. But u odd plus an odd shift makes 9^ℓ·u + (e′ − e)/4 even **automatically**, so the stop bit of one run pays the first zero of the next run's valuation. Every switch recycles exactly one bit, and the total is exactly 3K − 1 for **every** word. That's 447's "each switch refunds about one bit", pinned down: it isn't "about" one bit, it's exactly one, and it buys nothing. Every word costs the same.

4. **The size refund lives in a fair digit coin (PROVED bracket, MEASURED coin).** Since r_w = 3 + Σ a_k·2^(3k−1), a word's size is set by how many of its last digits are zero. If the last s digits are zero then 2^(3j−4) ≤ r_w < 2^(3j−1) with j = K − s (checked on all 16,382 classes per relay). So the Archimedean refund 3K − 1 − log₂ r_w is three bits per terminal zero digit, give or take three.

   And the coin is flat. Pooled over every node at levels 8..22 (half a million parents on each relay):

   | relay | P(zero child) | P(zero child \| parent digit was zero) | P(zero \| switch) | P(zero \| stay) |
   |---|---|---|---|---|
   | B₃,₂ (+5, +9) | 0.24995 | **0.24983** (z = −0.29) | 0.125 | 0.125 |
   | gap 12 (+5, +17) | 0.24997 | **0.24988** (z = −0.20) | 0.125 | 0.125 |

   **Consecutive refunds don't conspire.** A zero after a zero comes at exactly the fair rate. A switch doesn't make a zero more likely than a stay does. The terminal zero-streak histogram is geometric with ratio 1/8 per child, to the counting noise (K = 23 on B₃,₂: 3,670,142 / 458,706 / 57,306 / 7,152 / 880 …).

5. **That coin is the slope 2, counted (MEASURED).** A zero streak of length s ending at level K needs a node at level K − s (2^(K−s−1) of them) and s zero children in a row (1/4 each, since one of the two siblings is a zero with probability 2/8). The expected number is 2^(K−1−3s), which hits 1 at s ≈ K/3. Three bits back per zero is about K bits back in total, so log₂ m_K ≈ (3K − 1) − K = 2K. Here's the same thing said simply: 2^(K−1) classes scattered over 2^(3K−1) slots put the lowest one near 2^(2K). The measured max refund 3K − 1 − log₂ m_K is right on that: 24.0 bits at K = 23 on B₃,₂ and 22.5 on gap 12.

6. **The (+5, +17) "slope 1.66" was one lucky record (COMPUTER-ASSISTED, exact to K = 46).** m₁₇ = m₁₈ = m₁₉ = m₂₀ = 9,511,589,199, a single deep record with an 8-long zero streak, and 448 happened to read the slope at K = 20. Here's the ladder pushed on:

   | K | 17 | 20 | 25 | 30 | 35 | 40 | 45 | **46** |
   |---|---|---|---|---|---|---|---|---|
   | m_K | 9.51·10⁹ | 9.51·10⁹ | 2.20·10¹⁴ | 2.86·10¹⁸ | 1.03·10²¹ | 6.83·10²³ | 1.006·10²⁷ | **7.44·10²⁷** |
   | log₂ m_K / K | 1.95 | **1.66** | 1.91 | 2.04 | 2.00 | 1.98 | 1.99 | **2.01** |

   - m₄₆ = 7,439,548,849,147,363,896,397,768,091. It over-delivers: it actually free-runs 47 steps.
   - The fit over K = 10..46 is **log₂ m_K ≈ 2.079·K − 2.78**. B₃,₂'s fit over 10..44 in 447 was 2.076·K − 2.75. They're the same machine as far as the ladder can tell.
   - So the answer to "near 2.0 or a lower constant c > 0?" is **2.0**. The gap ±12 bought no discount at all. That's exactly what the sibling law predicts: whatever δ is, one sibling in four is a zero, so the zero coin and the counting are the same on every (++) relay.

---

## P0 details (`raw/P0_E1.txt`)

- **Class formula.** I recomputed C_w from scratch for every word (C_w = Σ e_t·9^(K−2−t)·8^t) and compared it with the tree. All 16,382 classes matched on each relay.
- **Bijection.** Each level has exactly 2^(K−1) distinct words, and siblings always carry different letters at the newly pinned step. So the F_K tree **is** the binary word tree. A consequence worth writing down is that run lengths over all of F_K are exactly geometric(½), just by counting words. 447's "record minimisers have geometric(½) runs" therefore says the minimiser is a typical word, not a special one. The records switch 0.53 times per step on both relays (0.527 and 0.534).
- **Refund bracket.** j = K − s where s is the terminal zero streak. It's tight both ways on every class.

## E1 details (`raw/E1_tree_59.txt`, `raw/E1_tree_517.txt`)

The exact maximum total refund over all 2^(K−1) words, 3K − 1 − log₂ m_K:

| K | 14 | 16 | 18 | 19 | 20 | 21 | 22 | 23 |
|---|---|---|---|---|---|---|---|---|
| B₃,₂ | 16.6 | 15.3 | 21.3 | 24.3 | 19.4 | 20.8 | 21.0 | 24.0 |
| gap 12 | 15.2 | 21.2 | 19.9 | 22.9 | **25.9** | 21.0 | 22.4 | 22.5 |

It wanders around K with a sawtooth. A record that runs far past its own level keeps scoring +3 per level until a deeper class undercuts it. That's what the gap-12 relay's 25.9 at K = 20 is: the 9.5·10⁹ record riding its streak.

The digit histograms show one more small thing. On B₃,₂ the digit marginals are mirror-symmetric, count(a) ≈ count(7 − a), because the sibling pairs are (a, a + 1). On gap 12 they pair (a, a + 3) instead, and the symmetry is a ↔ 7 − a again. Neither is exact at every level (k = 15 on B₃,₂: 4,096 / 4,088 / 4,099 / 4,100 / 4,100 / 4,099 / 4,089 / 4,097), so I'm calling flatness MEASURED, not PROVED.

## Lethal control (`raw/CTRL_tree_B32P.txt`)

B32P = (+5, −7) has the positive ghost y = 7 running free forever. The pooled zero-after-zero rate there is **still 0.2498**. The bulk of the tree is just as fair, and one ghost path is invisible in a pooled average. What does see it is the maximum refund: m_K = 7 for every K ≥ 3, so the max refund climbs by **exactly 3 bits every level** (50.2 bits at K = 18, against 24 at K = 23 on the honest relays). So the right statistic for Lock 5a is the extreme value, not the average. That's the lesson I'm carrying into 479.

## E2 details (`raw/E2_ladder_517.txt`)

Same engine as 447 with the offsets passed in. K = 45 took 216 s and 2.06·10⁹ nodes. K = 46 took 289 s and 2.72·10⁹ nodes. K = 47 hit the 840 s start deadline, so **the certified gap-12 ladder ends at K = 46**, two rungs past B₃,₂'s 44. Every record was re-run in exact Python integers, and a brute force over y < 2^21 agrees with every K it reaches.

## Verifier (`raw/verify.txt`)

It checks the sibling law on all nine (++) relays, |F_K| = 2^(K−1), the gap-12 ladder (≥ 36, exact re-runs, monotone, brute force), the tree minima against both ladders, the fitted slope, the m₂₀ = m₁₇ outlier, the P0 file, the 3σ coin tests, and the lethal control both ways. Plus the harness and name scan.

## Status ledger

| Statement | Tag |
|---|---|
| r_w = 9^−(K−1)(3·8^(K−1) − C_w) mod 2^(3K−1); words ↔ classes is a bijection | **PROVED** (+ checked K ≤ 14) |
| Sibling digits differ by (e₇ − e₃)/4 mod 8, one per letter | **PROVED** (+ 9 relays) |
| Switch cofactor law v₂(9^ℓ·u + (e′ − e)/4) = 3ℓ′; every word costs exactly 3K − 1 bits, one stop bit recycled per switch | **PROVED** (+ 1,054 record switches) |
| Refund bracket: 2^(3j−4) ≤ r_w < 2^(3j−1), j = K − terminal zero streak | **PROVED** |
| Zero digit is a fair 1/8-per-child coin, blind to switches and to the previous digit | MEASURED (z = −0.29, −0.20) |
| m_K on (+5, +17) exact to K = 46; fit 2.079·K − 2.78 | COMPUTER-ASSISTED / MEASURED |
| log₂ m_K / K → 2 on every (++) relay | HEURISTIC (counting model) |
| m_K → ∞ | OPEN |

## What I'd weld next

1. **Make the digit coin provable on average.** The zero digit at a child is fixed by three bits of the parent's orbit value y_(k−1) mod 32. If those bits are equidistributed across a level (exactly, or with a bounded error), the counting in item 5 becomes a theorem about the average number of deep zero streaks. That's a 479 job.
2. **Use the extreme-value statistic, not the pooled one.** The B32P control shows a ghost hides in averages but screams in the max refund. Key 6.0 should test the maximum refund growth (3 bits per level means a ghost) as its Lock 5a light.

---

# Build 476: Lock 5b. Holding the subtree height fixed does exactly what we wanted to the ghost: B32P's block factor stops depending on depth and is set by the height H alone, climbing toward 1 as H grows (0.15, 0.51, 0.78, 0.83 for H = 8, 12, 16, 18). But it uncovers a second artifact on the honest machines. With H fixed, B₃,₂'s worst node keeps getting worse as depth adds more nodes to be unlucky. At short heights it even beats the ghost. So the clean separator isn't "how big is the worst Q". It's "does Q keep climbing when you give the node more room below it"

Folder: `horizonfree476/` (`scripts/`, `raw/`, this file). Machines, coin rule, tilt and the depth-28 trees are exactly 445's (B₃,₂ = `B32`, B₅,₂ = `B52`, positive-ghost control `B32P`; coin c = (3 − z) mod 4, children t = c and c + 4, tilt ρ^popcount(t)).

**Read-only deps used:** `masssplit445/` (its depth-28 Q_k tables and root masses, as cross-checks), `key3golden415/` (context only), `reposync411/`, `harness294/`. Nothing outside `horizonfree476/` was written.

| file | what it does |
|---|---|
| `scripts/tree476.c` | One pass over each 2²⁹-node tree (about 11 s, 4 cores). Every node carries its mass Z_h for every height h it has below it, plus the squared-share sums A_j at the heights the block factors need. Logs max Q_k(v; H) per depth for k ∈ {6, 8}, H ∈ {8, 10, 12, 16, 18}, both tilts, overall and binned by node mass. Logs the split-ratio ranges for the transfer bound, keyed by (cheap-run length, coin, children's coins, height). |
| `scripts/ana476.py` | Tables (`raw/E1.txt`), the run-conditioned transfer bound (`raw/E2.txt`), `raw/ana.json`. |
| `scripts/verify476.py` | `raw/verify.txt`. |

---

## The short version

1. **The sliding block factor (definition, PROVED bookkeeping).** Give every node v the same height H below it, so its leaves sit at depth d + H no matter where v is:

   > Q_k(v; H) = Σ over the 2^k descendants u, k levels down, of (ρ^(S_u − S_v) · Z_(H−k)(u) / Z_H(v))².

   The block bound telescopes exactly as in 445, because the shares inside the block are all measured against the same fixed floor. Setting H = 28 − d gives back 445's numbers, and it does: 60/60 slices match 445 to the last digit, root masses included.

2. **The ghost is flat in depth now (COMPUTER-ASSISTED, depth-28 trees).** On B32P with H fixed, the worst Q_k(v; H) hardly moves with depth. Every (k, H) with H ≥ 12 has a spread under 22% across all depths. What sets its size is H:

   | B32P, ρ = ½, depth 8 | H = 8 | 10 | 12 | 16 | 18 |
   |---|---|---|---|---|---|
   | Q₆ | 0.40 | 0.55 | 0.69 | 0.85 | **0.89** |
   | Q₈ | 0.15 | 0.35 | 0.51 | 0.78 | **0.83** |

   Here's why it climbs. The ghost path has tilt weight exactly 1 forever (cheap coin, popcount 0, at every step), while the rest of the tree's mass decays: B₃,₂'s whole root mass at height 28 is only 0.0012 at ρ = ½. Give the ghost node more height and its own path's share of the block's mass goes to 1, and Q goes with it. So **445's "0.97 → 0.17 at deep d" really was the horizon**, and it's gone.

   The queue's thresholds: at H = 18, ρ = ½, B32P stays ≥ 0.85 at every depth for k = 6 (0.88–0.92). For k = 8 it sits at 0.81–0.86, so not quite 0.85 everywhere. An 8-level block just needs a taller H than 18 to saturate.

3. **The honest machines drift with depth instead (COMPUTER-ASSISTED, and it's the important part).** On B₃,₂ with H held fixed, the worst node at depth d keeps getting worse as d grows:

   | B₃,₂, k = 8, H = 12, ρ = ½ | d = 0–4 | 6 | 8 | 10 | 12 | 14 | **16** |
   |---|---|---|---|---|---|---|---|
   | max_v Q₈(v; 12) | 0.02–0.05 | 0.31 | 0.21 | 0.32 | 0.33 | 0.39 | **0.45** |

   This isn't a horizon effect, since the height is fixed. It's an extreme-value effect: at depth d you're maxing over 2^d nodes, and more nodes means more lopsided ones. The heavy-node version (only nodes carrying at least 10⁻⁶ of the root mass) gives the same numbers, so these aren't featherweights. Here's the punchline: **at short heights the honest machine beats the ghost.** At k = 6, H = 8, depth 20, B₃,₂'s worst node scores 0.64 and B32P's scores 0.44.

   The queue's "B₃,₂ strictly bounded away from 1" holds on everything I can reach. At H = 18, k = 8 it's < 0.55 at ρ = ½ (max 0.502) and < 0.25 at 4/7 (max 0.223), at every depth 0..10. But I can't promise it stays there for deep d at fixed H, because the drift is still going up at the last depth I can see.

4. **So the separator is the H-direction (MEASURED).** Read the tables the other way: fix the depth and grow H.

   | depth 10, ρ = ½, Q₆ | H = 8 | 10 | 12 | 16 | 18 |
   |---|---|---|---|---|---|
   | B₃,₂ | 0.39 | 0.63 | 0.59 | 0.58 | 0.62 |
   | B₅,₂ | 0.47 | 0.51 | 0.48 | 0.50 | 0.50 |
   | B32P | 0.37 | 0.53 | 0.71 | 0.85 | **0.89** |

   The honest machines saturate by H ≈ 10 and sit there. The ghost keeps climbing because its weight-1 path keeps paying. A lopsided honest node is lopsided for a while (a long free run), then the run ends and its subtree evens out. A ghost node is lopsided forever. That's the Lock 5b light I'd wire into Key 6.0: **watch ∂Q/∂H, not Q**.

5. **The run-conditioned transfer bound (COMPUTER-ASSISTED, valid on the depth-28 tree).** I gave every node a state (r, c): r is the run of cheap coins just before it (capped at 7) and c is its own coin. For each (state, children's coins, height) I recorded the full range of the split a = ρ^p₀·Z(left)/Z(node) over every node in the tree. Then

   > B_j(s, h) = max over recorded (s, c_L, c_R) and a ∈ {a_min, a_max} of a²·B_(j−1)(left state, h−1) + (1 − a)²·B_(j−1)(right state, h−1),

   which bounds every node's Q_k(v; H) by induction. Convexity in a means the endpoints suffice.

   | B₃,₂, ρ = ½ | exact max | run-conditioned bound | memoryless (product of worst splits) |
   |---|---|---|---|
   | k = 8, H = 18 | 0.502 | **0.752** | 0.905 |
   | k = 8, H = 16 | 0.429 | 0.817 | 0.906 |
   | k = 8, H = 12 | 0.445 | 0.875 | 0.915 |
   | B₃,₂, ρ = 4/7, k = 8, H = 18 | 0.223 | **0.531** | 0.695 |

   The cheap-run state buys a real improvement, from 0.905 to 0.752 (per level 0.965). And it's a genuine contraction below 1. But it's still 1.5–2.5× above the truth, and **it doesn't separate the machines**: at ρ = ½, k = 8, H = 12 the bound is 0.875 on B₃,₂ and 0.779 on B32P. On the ghost it's nearly tight (0.905 vs 0.858 at H = 18) because one path really does carry everything. A max-over-states bound can't see that a cheap run on B₃,₂ must end. That needs a state that remembers how long the run can still go, and that's exactly 478's free-run cap.

---

## E1 details (`raw/E1.txt`)

Full per-depth rows for all three machines, both tilts, k ∈ {6, 8}, H ∈ {8, 10, 12, 16, 18}. Each row also has the heavy-node max and, from the raw file, the length of the cheap-coin chain hanging under the argmax node. The B₃,₂ argmax nodes almost never sit on a cheap chain: the chain length is 0 in most rows. Their lopsidedness comes from mass imbalance further down, not from a free run starting right at the node. On B32P the argmax at shallow depth is the ghost chain itself (chain length 27, 26, 25, … as the depth goes 1, 2, 3, …).

B₅,₂ behaves like B₃,₂: depth drift at fixed H, saturation in H at fixed depth.

## E2 details (`raw/E2.txt`)

30 cases (3 machines × 2 tilts × 5 (k, H) pairs). The transfer bound is ≥ the exact max in all 30 and ≤ the memoryless product in all 30. What it buys over memoryless is small at short H (0.890 vs 0.890 at k = 6, H = 8: the state can't help when the block is the whole height) and grows with H.

## Verifier (`raw/verify.txt`)

It checks the 60 full-horizon slices against 445 and both root masses. An independent Python re-implementation of Q_k(v; H) from scratch matches the C tree on 24 shallow cases. It checks B32P's flatness in depth and its monotone climb in H, B₃,₂'s depth drift and its win over the ghost at H = 8, the queue's thresholds (met at k = 6, and the honest miss at k = 8 recorded as such), and the transfer bound's validity and its improvement over memoryless. Plus the harness and the name scan.

## Status ledger

| Statement | Tag |
|---|---|
| Sliding block factor Q_k(v; H) telescopes; H = 28 − d reproduces 445 exactly | **PROVED** (definition) + COMPUTER-ASSISTED (60/60) |
| B32P: Q_k(·; H) flat in depth, rising with H toward 1 | COMPUTER-ASSISTED (depth 28) + mechanism (weight-1 ghost path) |
| B₃,₂: max Q₈(·; 18) ≤ 0.502 (ρ = ½), ≤ 0.223 (ρ = 4/7) on every depth 0..10 | COMPUTER-ASSISTED |
| B₃,₂: max over nodes at fixed H drifts up with depth (extreme-value effect) | MEASURED |
| Honest machines saturate in H; the ghost doesn't. ∂Q/∂H is the separator | MEASURED |
| Run-conditioned transfer bound: B₃,₂ k = 8, H = 18, ρ = ½ gives Q₈ ≤ 0.752 on the whole tree | COMPUTER-ASSISTED |
| sup over all depths of max_v Q_k(v; H) on B₃,₂ stays < 1 | OPEN |

## What I'd weld next

1. **Give the transfer state a fuel gauge.** Replace "cheap-run length so far" with "how many more free steps this node can still afford" (478's k_max). A state that knows its run must end should stop paying for ghost-length runs on B₃,₂ and close the gap from 0.75 to the true 0.50.
2. **Test ∂Q/∂H as a key light.** Score each node by Q_k(v; H₂)/Q_k(v; H₁) for H₂ > H₁. The ghost's ratio should stay well above 1 at every depth, while the honest machines' ratio hovers near 1 even at their worst nodes.

---

# Build 477: Lock 5b. The ρ⁴ shot bound is real and it does what 445 promised: on B₃,₂ it shrinks by ×0.88 per level, because the squared-tilt ball count grows ×1.30 per level, while on the ghost it sits flat and almost exactly on top of the true shot noise. Cutting off the top four trunk levels removes about two-thirds of the ancestor-pair cross terms. And the resonance calendar holds at age 5 too: period exactly 8⁵, phase sum exactly zero, on all three machines

Folder: `rho4shot477/` (`scripts/`, `raw/`, this file). Kernel, machines, trees and ball units exactly as in `ballcov446` (itself `ancientspec416`'s kernel): the age-j sibling kernel D_j(u) at ancestor phase h = P^d, the net 2·Σ_v w_v²·D_j(u_v)/Z_m(ρ²) over depth-d = m − j ancestors, and the shot term shot² = (2/Z_m(ρ²))²·Σ_v w_v⁴·(D − D̄)².

**Read-only deps used:** `ballcov446/` (its kernel code, its 774-point cross-term data `raw/cov_*.txt` and its calendar `raw/P0_calendar.json`), `masssplit445/` (the ρ⁴ starvation rates, context), `ancientspec416/` (context), `reposync411/`, `harness294/`. Nothing outside `rho4shot477/` was written.

| file | what it does |
|---|---|
| `scripts/cov477.c` | `bound`: Z_n(ρ²) and Z_n(ρ⁴) for n ≤ 24, and max_u \|D_j(u) − D̄_j\| for every (j, d) with j ≤ 6 (446's kernel, verbatim). `cal`: the age-j calendar in **exact integer arithmetic** (weights 2^(3j − S) carried as integers) over the whole phase orbit, OpenMP over phases. Age 5 is 131,072 phases and takes 5.5 minutes per machine. |
| `scripts/ana477.py` | P0 bound vs the exact shot term (`raw/P0.txt`), E1 trunk split (`raw/E1.txt`), `raw/ana.json`. |
| `scripts/calana477.py` | E2 calendar: exact period, exact phase sum, resonant and never-collide phases (`raw/E2_calendar.txt/.json`). |
| `scripts/verify477.py` | `raw/verify.txt`. |

---

## The short version

1. **The ρ⁴ shot bound (PROVED, one line).** Pull the worst kernel deviation out of the shot sum:

   > shot(m, j)² = (2/Z_m(ρ²))²·Σ_v w_v⁴·(D − D̄)² ≤ 4·max_u \|D_j(u) − D̄_j\|²·Z_d(ρ⁴)/Z_m(ρ²)².

   Here's the nicer way to read it. Write N_d = Z_d(ρ²)²/Z_d(ρ⁴) (that's 445's squared-tilt ball count) and g_j = Z_m(ρ²)/Z_d(ρ²) (the last j levels' mass). Then

   > **shot ≤ 2·(max_u \|D − D̄\| / g_j) / √N_d.**

   It's kernel size over the square root of the ball count. Many balls means small shot noise, one fat ball means none of it averages out. It holds at all **774/774** archived (machine, tilt, m, j) points.

2. **It decays on the real machines and not on the ghost (COMPUTER-ASSISTED rates).** Per-level rates over d = 10..20:

   | machine | ρ | Z(ρ²) per level | Z(ρ⁴) per level | ball count N_d per level | bound per level at fixed j |
   |---|---|---|---|---|---|
   | B₃,₂ | ½ | 0.445 | **0.152** | **×1.301** | **×0.877** |
   | B₃,₂ | 4/7 | 0.561 | 0.225 | ×1.398 | ×0.846 |
   | B₅,₂ | ½ | 0.465 | 0.183 | ×1.179 | ×0.921 |
   | B₅,₂ | 4/7 | 0.571 | 0.259 | ×1.262 | ×0.890 |
   | B32P | ½ | 1.0005 | **1.0000** | **×1.001** | ×0.9995 |

   It's 445's ρ⁴ starvation doing exactly the job 446 asked of it. On B₃,₂ the ρ⁴ partition function shrinks much faster than the square of the ρ² one, so the ball count grows and the bound falls. At j = 2 (ρ = ½) it goes 2.80 → 1.48 → 1.32 → 0.58 ball units at m = 12, 16, 20, 24. On B32P both partition functions are pinned by the weight-1 ghost path, the ball count stays at 1, and the bound sits still. It's also **nearly tight** there: median bound/shot 1.03 at j ≤ 2, and at the ghost's worst point (j = 2, m = 21) the bound is 9.8 against a true shot of 9.5. The queue's "O(10) on B32P" is right on the nose.

3. **But it pays a growing price in j (MEASURED, the honest catch).** The prefactor max|D − D̄|/g_j grows with age on B₃,₂ at ρ = ½: 26, 3.8, 9.4, 67, 74, 560 for j = 1..6. So at j ≥ 4 the bound is 20–400× the true shot. The median bound/shot is 4.4 at j ≤ 2 and 20 overall. The worst single cell u is far worse than the ρ⁴-weighted typical cell. The bound decays in m at every fixed j, but it isn't uniform in j. The fix is to replace the max over u by the ρ⁴-weighted distribution of cells. That's the next weld.

4. **Trunk excision (MEASURED, exact split of 446's data).** Give each ancestor pair the depth of its common ancestor x. Pairs whose x sits in the top r₀ levels are the **trunk**: at most 2^(r₀+1) − 1 nodes, a finite exact sum. Everything else is the **deep bulk**. Pooled over 446's m ≥ 16 points, in pooled shot units:

   | machine, ρ | all ages Σ\|cross\| | deep bulk, r₀ = 2 | **r₀ = 4** | r₀ = 6 | trunk at r₀ = 4, signed | worst single point, deep, r₀ = 4 |
   |---|---|---|---|---|---|---|
   | B₃,₂, ½ | 2.70 | 1.46 | **1.00** | 0.77 | +0.98 | **3.41** |
   | B₃,₂, 4/7 | 2.26 | 1.46 | **1.05** | 0.82 | +0.34 | 3.27 |
   | B₅,₂, ½ | 3.37 | 1.88 | **1.14** | 0.55 | +0.05 | 2.79 |
   | B₅,₂, 4/7 | 3.29 | 1.92 | **1.10** | 0.58 | −0.10 | 2.90 |
   | B32P, ½ | 0.05 | 0.05 | 0.05 | 0.05 | 0 | — |

   **Yes, cutting the top four levels crushes the bulk.** That's the ≤ 31-node trunk 446 pointed at. Pooled Σ\|cross\| drops from 2.3–3.4 to 1.0–1.1 shot units, and even the single worst (m, j) point is down to 3.4 at most, from 6.4 before excision. The trunk's own contribution is a short exact sum. On B₃,₂ at ρ = ½ it's +0.98 shot units signed, which is nearly the whole signed cross total of +1.04. So the bump at split ages a ≈ 10–15 really was a handful of near-root nodes.

5. **The age-5 calendar (COMPUTER-ASSISTED, exact integers).** I rewrote the calendar kernel in integer arithmetic so the sums are exact by construction (446 used dyadic doubles). Then I ran ages 2–5 over the full phase orbits.

   | machine | j | orbit | **exact period** | Σ D̄ over one period | resonant phases | never-collide | max D̄/T̄ |
   |---|---|---|---|---|---|---|---|
   | B₃,₂ | 5 | 131,072 | **32,768 = 8⁵** | **0 exactly** | 5,830 = 17.8% | 1,008 | 14.90 |
   | B₅,₂ | 5 | 131,072 | **32,768** | **0** | 6,105 = 18.6% | 1,080 | 8.64 |
   | B32P | 5 | 131,072 | **32,768** | **0** | 5,846 = 17.8% | 770 | 10.37 |

   Ages 2–4 reproduce 446's calendar exactly on all three machines: period, the full resonant phase list, never-collide count and max. So 446's all-j conjecture ("period 8^j, zero phase sum from age 2 on") now stands on j = 2, 3, 4, 5. One new wrinkle is that the resonant share **drops** at age 5 (23.6% → 17.8% on B₃,₂) after holding near 24% at ages 3–4. The max excess is creeping down too (15.8, 15.7, 15.4, 14.9).

---

## P0 details (`raw/P0.txt`)

Per (machine, tilt) the file lists the bound and the exact shot at m = 12, 16, 20, 24 for every j ≤ 6. At age 1 the bound swings with the d ≡ 7 mod 8 resonance (0.24 at m = 12, 6.3 at m = 16 on B₃,₂ at ρ = ½), because max|D − D̄| is a resonant phase's worst cell. The exact shot swings the same way (0.18 and 1.51), so the bound stays within ×4.4 at j = 1.

Both of this build's partition functions were checked against independent exact Fraction trees for n ≤ 12 (to 10⁻¹⁴ relative: the C sums are doubles). Z(ρ²) and D̄ match 446's archived values on all six runs.

## E1 details (`raw/E1.txt`)

All five cut-offs r₀ ∈ {0, 2, 4, 6, 8}, deep and trunk parts, both signed and absolute. The worst-point deep ratio falls steadily as r₀ grows (B₃,₂, ½: 6.4, 5.8, 3.4, 2.6, 2.4), so there's no hidden heavy pair deeper down. On B32P nothing changes with r₀: its cross terms are negligible at every depth, because it's one ball.

## E2 details (`raw/E2_calendar.txt`, `raw/cal_*_j*.txt`)

The exact period test checks every divisor of the orbit length and takes the least one that makes the whole integer sequence (Σ D, Σ T) periodic, so "period 8⁵" also rules out 8⁵/2. The phase sum is an integer sum, so "zero" means zero.

## Verifier (`raw/verify.txt`)

28 checks. The bound at all 774 points. Agreement with 446 (Z, D̄, calendars at ages 2–4). Exact Fraction trees for Z(ρ²) and Z(ρ⁴). The decay rates and the ghost's flat rate, the bound's fall on B₃,₂ and its near-tightness on B32P. The honest looseness at j = 6. The trunk cut (pooled < 1.2 and less than half, worst point ≤ 3.5, monotone in r₀) on both real machines and tilts. B32P's vanishing cross terms. The age-5 periods and zero sums on all three machines. Plus the harness and the name scan.

## Status ledger

| Statement | Tag |
|---|---|
| shot ≤ 2·(max\|D − D̄\|/g_j)/√N_d with N_d = Z_d(ρ²)²/Z_d(ρ⁴) | **PROVED** (+ 774/774 points) |
| N_d grows ×1.30/level (B₃,₂, ½), ×1.18–1.40 on the real machines; flat on B32P | COMPUTER-ASSISTED (d ≤ 24) |
| The bound decays ×0.85–0.92/level at fixed j on the real machines; flat and nearly tight on B32P | COMPUTER-ASSISTED |
| The bound is uniform in j | **NO** (prefactor 26 → 560 over j = 1..6) |
| Trunk excision r₀ = 4: pooled deep Σ\|cross\| ≤ 1.14 shot units, worst point ≤ 3.41 | MEASURED (446's 774 points) |
| Calendar period exactly 8^j and zero phase sum at j = 2, 3, 4, 5 on B₃,₂, B₅,₂, B32P | COMPUTER-ASSISTED (exact integers) |
| Same for every j | CONJECTURE |
| Σ_a \|cross_a\| ≤ C·shot² for all m | OPEN (deep bulk: C ≈ 3.4 at r₀ = 4) |

## What I'd weld next

1. **Swap the max for a ρ⁴-weighted cell distribution.** shot² = Σ_v w_v⁴·(D − D̄)(u_v)² is a ρ⁴-weighted average of the squared kernel. If the ancestors' cells u_v are spread out under ρ⁴ weight the way they are under fair coins, the prefactor becomes the root-mean-square of D − D̄, not its max. That would kill the j-growth.
2. **Freeze the trunk.** The top four levels are 31 nodes. Their contribution can be carried as an exact finite correction in Key 6.0's Lock 5b. Then all that needs bounding is the deep bulk, which sits at about one shot unit.

---

# Build 478: Lock 5a. The zero-run cap splits three ways. Near the root it's a proved size cap. For every input of weight ≤ W it's an exact exhaustive cap that grows like W/3 (16 at W = 46). And for the minimum-weight survivors themselves, scanning all of them rather than one witness per m shows that 449's "never more than 8" was a property of the witnesses it happened to find: two other optimal inputs (m = 58, 59) carry a zero run of 10. The independent certifier also pushes τ_m\* from m = 78 to m = 82 (50, 50, 50, 51), matching the archive; m = 83..86 ran out of the time cap

Folder: `freecap8_478/` (`scripts/`, `raw/`, this file). The tree is 449's B₃,₂ relay tree: a depth-d node has image z (root 0), phase 9^d, coin c = (3 − z) mod 4, children t = c and c + 4 (t is the octal input digit), cost popcount(t), next image step(z + t·9^d). A zero digit is a free step. τ_m\* is the least binary weight of a positive input that survives m steps.

**Read-only deps used:** `carrydebt449/` (definitions, certifier design, its incumbents file, copied into `raw/` as test input), `freecarry447/` (the exact free-run ladder m_k, k ≤ 44), `frontslice370/` (via 449's incumbents list), `reposync411/`, `harness294/`. Nothing outside `freecap8_478/` was written.

| file | what it does |
|---|---|
| `scripts/freecap478.c` | Three modes. `cap W`: walks the **whole** budget-W tree (every node of cost ≤ W; it's finite on this ghost-free relay) and records every zero run that is later followed by a nonzero digit (pre-seam), by start depth. `allsat m K`: enumerates **every** input of cost ≤ K that survives m steps and records its longest pre-seam zero run. `cert`: 449's certifier with 5 limbs (exact to m = 106), an optional coarse k = 6 lookahead, and the runs scheduled by monotonicity. |
| `scripts/run_e1_478.sh` | The E1 run list. |
| `scripts/ana478.py` | Size cap k_size(d), tables, `raw/P0.txt`, `raw/ana.json`. |
| `scripts/verify478.py` | `raw/verify.txt`. |

---

## The short version

1. **The size cap (PROVED).** Track the input's low digits Y_d = y₀ mod 8^d. The image at depth d is exactly

   > 8^d·z_d = 9^d·Y_d + Σ_(i<d) e_i·8^i·9^(d−1−i),  e_i ∈ {5, 9},

   so z_d + 9 ≤ (9/8)^d·(Y_d + 9). That's 448's sandwich, written in the input's own digits. A zero run of k digits starting at depth d means z_d itself free-runs k steps, so z_d ≥ m_k (447's ladder). Put them together with Y_d < 8^d:

   > **k ≤ k_size(d) = max{k : m_k ≤ ⌊(9/8)^d·(8^d + 8)⌋ − 9}.**

   With 447's exact m_k that gives k_size = 1, 3, 5, 5, 8, 9, 10, 15 at d = 1..8, and about 1.5·d after that. It's sharp right at the root. But by d ≈ 20 it allows 32-step runs, so on its own **it can't explain the ≤ 8**. The weight budget barely helps it: with w set bits Y_d is still nearly 8^d.

2. **The exact cap for every input of weight ≤ W (COMPUTER-ASSISTED, exhaustive).** I walked the entire budget-W tree for every W ≤ 46. At W = 46 that's 2.27·10¹⁰ nodes in 215 s. The longest pre-seam zero run anywhere in it:

   | W | 16 | 20 | 24 | 28 | **30** | 34 | 38 | 40 | 42 | 44 | **46** |
   |---|---|---|---|---|---|---|---|---|---|---|---|
   | longest pre-seam zero run | 6 | 6 | 8 | 8 | **11** | 11 | 13 | 14 | 14 | 15 | **16** |
   | budget-tree nodes | 2.6·10³ | 2.2·10⁴ | 1.9·10⁵ | 1.6·10⁶ | 4.6·10⁶ | 3.8·10⁷ | 3.2·10⁸ | 9.3·10⁸ | 2.7·10⁹ | 7.8·10⁹ | 2.3·10¹⁰ |

   So **every positive input of binary weight ≤ 46 has all its pre-seam zero runs ≤ 16**, and ≤ 8 holds up to weight 28. The cap tracks W/3 (premax/W between 0.33 and 0.37 for all W ≥ 30). Here's the counting behind it. The budget tree grows ×1.70 per unit of weight, so it has about 2^(0.77·W) nodes. A k-step zero run needs a free class of F_k, a 2^(−2k) event (447, 475). So the longest one is about log₂(nodes)/2 ≈ 0.38·W. The numbers sit right on that line. Every by-depth cap respects the proved size cap.

3. **The cap on the optimal inputs (COMPUTER-ASSISTED, all of them).** 449 looked at one witness per m. Here I enumerated **every** input of weight τ_m\* that survives m steps, for every m = 35..78, and took the longest pre-seam zero run over all of them:

   | per-m maximum | 5 | 6 | 7 | 8 | 9 | **10** |
   |---|---|---|---|---|---|---|
   | number of m (35..78) | 3 | 11 | 22 | 5 | 1 | **2** |

   The optimum is often unique (25 of the 44 values of m), but not always: m = 58 has **21** optimal inputs and m = 59 has 7. At m = 58 and 59 one of them has a **10-step** zero run starting at depth 43, and at m = 55 one has 9. So the honest statement is "≤ 10 over all optimal inputs, m = 35..78". That's a hair above 449's 8, which was witness-specific. It's still far below the weight-budget cap at the same weight (14–16 at W = 39–46). Survival to depth m is what keeps optimal inputs' runs short, not their weight.

4. **The certifier push (E1).** **τ_m\* certified independently for m = 79..82 (COMPUTER-ASSISTED).** Two tricks, one honest disappointment.
   - **Monotonicity halves the work.** Surviving m′ ≥ m steps implies surviving m. So one UNSAT at the first m of a block of equal τ covers the whole block, and one SAT witness at its last m covers it too. That's 4 runs for m = 79..82 instead of 8.
   - **Results:** UNSAT(79, budget 49) exhausted 2.78·10¹⁰ nodes in 249 s. SAT(81, 50) found a weight-50 witness in 213 s. UNSAT(82, 50) took 4.73·10¹⁰ nodes in 425 s, and SAT(82, 51) took 380 s. So **τ₇₉ = τ₈₀ = τ₈₁ = 50 and τ₈₂ = 51**, exactly frontslice370's values. Both witnesses re-run as positive integers.
   - **The coarse k = 6 lookahead didn't pay.** Taking the min over 16 phases per depth class mod 2^10 is a valid lower bound, but it only cut nodes by 7% (m = 70 test) and lost more than that to cache misses (15.5 s vs 10.3 s). The production runs use the exact k ≤ 5 table.
   - UNSAT(83, 51) would have needed about 12 more minutes at ×1.7 per unit of budget, and it missed the 21-minute start deadline. **This build's independent horizon is m = 82.** frontslice370 still stands alone for m = 83..86, and m = 87, 88 weren't reached.

---

## P0 details (`raw/P0.txt`, `raw/P0_caps.txt`, `raw/P0_allsat.txt`)

**Where the long runs sit in the budget tree.** At W = 46 the longest pre-seam run starting at depth d climbs from 1–3 (d ≤ 8) to 14–16 around d = 29–48, then falls again near the tree's edge (d ≥ 60), where there's no budget left to pay the nonzero digit after the run. The final (post-seam) runs are a different animal: they're just the free-run length of the last image, and they reach 19 at W = 46.

**Why the size cap is right at the root and useless deeper.** At depth 2 the image is at most 98, so a run longer than 3 is impossible (m₄ = 219). At depth 20 the image can be 10¹⁹, and m₃₂ is only 1.9·10¹⁹. Size runs out of steam by d ≈ 10. After that it's the 2-bits-per-step counting that keeps the runs short.

**The lethal control (B32P).** On the ghost relay the budget-6 tree is infinite. An input can reach the ghost 7, sit on it with zero digits for as long as it likes, then pay 1 for a nonzero digit. The Python walker hits its depth-60 guard with a pre-seam run of 58. No cap of any kind exists there, which is exactly what a key should see.

## E1 details (`raw/E1_cert_m79_86.txt`)

| run | budget | verdict | nodes | time |
|---|---|---|---|---|
| m = 79 | 49 | UNSAT (nothing at 49) | 27,816,417,432 | 248.6 s |
| m = 81 | 50 | SAT, weight-50 witness | 24,547,838,476 | 213.3 s |
| m = 82 | 50 | UNSAT | 47,345,242,426 | 425.1 s |
| m = 82 | 51 | SAT, weight-51 witness | 41,857,821,227 | 380.3 s |

Every 449 m ≤ 78 value was already double-certified. With these runs, m = 79..82 are double-certified too.

## Verifier (`raw/verify.txt`)

It checks the budget-tree caps against an independent Python walker (W ≤ 18). It checks the B32P lethal control (an infinite tree, 58-step pre-seam runs at budget 6), the size cap against every by-depth cap, and the W/3 law. It checks that the survivor scan covers m = 35..78 at the archived τ, the max-10 finding, and that each argmax survivor re-runs as a positive integer. It checks every E1 verdict and witness, and the monotone bracketing against frontslice370. Result: **14 PASS, 0 FAIL**. Plus the harness and the name scan.

## Status ledger

| Statement | Tag |
|---|---|
| z_d + 9 ≤ (9/8)^d·(Y_d + 9); a k-run from depth d needs m_k ≤ ⌊(9/8)^d(8^d + 8)⌋ − 9 | **PROVED** |
| Every positive input of weight ≤ W has pre-seam zero runs ≤ premax(W): 8 for W ≤ 28, 11 at W = 30, 16 at W = 46 | COMPUTER-ASSISTED (exhaustive) |
| premax(W) ≈ 0.35·W ≈ log₂(budget-tree size)/2 | MEASURED (+ counting heuristic) |
| Over ALL optimal inputs for m = 35..78, the longest pre-seam zero run is 10 (m = 58, 59) | COMPUTER-ASSISTED (exhaustive) |
| 449's "≤ 8 on the witnesses" | witness-specific (true for the archived witnesses, false for the full optimal sets) |
| τ_m\* for m = 79..82 (50, 50, 50, 51), independent of frontslice370 | COMPUTER-ASSISTED |
| m = 83..86 | frontslice370 only (time cap) |
| A constant cap on zero runs for optimal inputs at every m | OPEN |

## What I'd weld next

1. **Put survival into the cap.** The budget tree lets runs grow like W/3 because it doesn't ask the input to survive. Adding a lookahead "must still reach depth m" cut-off to the `cap` walker would measure the cap on survivors directly, for every weight, not just at the optimum.
2. **A better UNSAT engine is the only road past m = 86.** A coarse k = 6 lookahead bought 7% fewer nodes and lost to cache misses. The budget-K tree is simply ×1.7 per unit of budget. Splitting the search by the image class mod 2^17 at a middle depth (a meet-in-the-middle on budgets) is the next idea worth trying.

---

# Build 479: Spatial discrepancy of F_K. The surviving classes form a squashed cube. The only close pair is the two ghost shadows. Everything else spreads out at the cube's own rate, (8/3)^K

Folder: `aperiodic479/` (`scripts/`, `raw/`, this file). The setup is the relay family y ≡ 3 mod 8 ↦ (9y + e3)/8 (letter L), y ≡ 7 mod 8 ↦ (9y + e7)/8 (letter L′). F_K is the set of 2^(K−1) classes mod 2^(3K−1) whose members survive K free steps. I ran four relays side by side:

- B32 (+5, +9);
- its letter-swapped twin (+5, +1);
- gap12 (+5, +17);
- the ghost control B32P (+5, −7), which has a positive fixed point at 7.

**Read-only deps used:** `freecarry447/` and `signalign448/` (definitions of F_K and the free-run ladder), `reposync411/` (namescan) and `harness294/` (selftest). Nothing outside `aperiodic479/` was written.

| file | what it does |
|---|---|
| `scripts/fkspace479.c` | Builds F_K exactly for K = 2..23 (up to 4.2 million classes, 128-bit). For each K it sorts the classes and writes: the lower tail r_(1..16); the overall min gap; the circular gap; which pair achieves it; the branch level of that pair; the bulk min gap (with the top shadow pair cut out); counts below 2^(2K+c) for c = −2..4; and an initial-run check. Runs in about 4 s per relay. |
| `scripts/cube479.py` | The squashed-cube law and the ghost lattice identity, both done exactly in Python integers (`raw/cube.txt`, `raw/cube.json`). |
| `scripts/ana479.py` | Fits and tables (`raw/E1.txt`, `raw/ana.json`). |
| `scripts/verify479.py` | 24 checks, including an independent Python rebuild of F_K for K ≤ 12 (`raw/verify.txt`: 24 PASS / 0 FAIL). |

---

## The short version

1. **F_K is a projected hypercube (PROVED, and checked on 11/11 K for 4 relays).** Every surviving class is

   > r = r_0 + Σ_(j=1..K−1) ε_j·D_j  mod 2^(3K−1),  ε_j ∈ {0, 1},  D_j = −(e7 − e3)·8^j·9^(−(j+1)).

   Here r_0 is the all-L word's class and ε_j says whether letter j got switched. The reason is that the word's accumulated constant C_w is *linear in its letters*. Switching letter j shifts C_w by (e7 − e3)·(power of 9)·(power of 8). Solving 9^K·u ≡ −C_w then moves u by exactly D_j. That's why the K − 1 binary switches give you a cube, flattened down onto the circle mod 2^(3K−1). One extra fact falls out: the generators sum to −(e7 − e3) mod 8^(K−1). So the "everything switched" corner sits on the other ghost.

2. **The two ghost shadows are the only close pair (COMPUTER-ASSISTED, K = 2..23).** The overall min gap is exactly |e7 − e3| at every K: 4 for B32 and (+5, +1), 12 for gap12. It's always the same pair. Those are the classes of −e3 and −e7, i.e. the integer shadows of the two negative fixed points, sitting near the top of [0, 2^(3K−1)). They're the cube corners "no switches" and "all switches" (see 1). This is the queue's "repel from the negative hull" hunch turned inside out. The negative hull doesn't just repel. It *plants a pair of points right next to each other at the top of the range*, and that's the one place where F_K bunches.

3. **The bulk spreads at the cube rate (MEASURED).** Cut out that top pair and the smallest remaining gap grows like

   | relay | bulk min-gap slope (log₂ per K) | cube prediction log₂(8/3) |
   |---|---|---|
   | B32 | 1.457 | 1.415 |
   | gap12 | 1.438 | 1.415 |

   Not 2 (which would be full Archimedean repulsion of every pair), and not 1. Here's where 8/3 comes from. A difference of two cube points is Σ δ_j·D_j with δ_j ∈ {−1, 0, +1}. There are about 3^(K−1) distinct difference vectors, all landing on a circle of size 2^(3K−1). So the closest one sits near 8^K / 3^K = (8/3)^K. The smallest bulk gap shows up **at least 7 times** at K = 23 (21,792,143,612 for B32, 18,755,680,948 for gap12). That's what you'd expect if gaps are set by *difference vectors*, since one vector serves many pairs.

4. **The lower tail starts near 2^(2K) and is lumpy (MEASURED).** The min element m_K = r_(1) fits log₂ ≈ 1.870·K + 0.33 for B32 and 1.725·K + 2.58 for gap12 (K ≥ 8). That's a bit under the 2K "uniform" guess. The tail's not uniform either. Below 2^(2K+c), for c = −2..4, there are on average:

   | | c = −2 | −1 | 0 | 1 | 2 | 3 | 4 |
   |---|---|---|---|---|---|---|---|
   | B32 | 0.83 | 1.33 | 1.92 | 3.42 | 5.42 | 10.17 | 18.00 |
   | gap12 | 1.00 | 1.33 | 2.25 | 3.33 | 6.17 | 9.67 | 18.58 |
   | uniform | 0.25 | 0.5 | 1 | 2 | 4 | 8 | 16 |

   So the low end is **over-full** by a factor of 2 to 4, and the excess fades as c grows. Mean r_(i)/(i·4^K) climbs from 0.46 at i = 1 to about 0.9 at i = 16 (B32). Read loosely: the cube's projection doesn't spread evenly, and it leaks a little extra mass towards the bottom. It doesn't leak *much*, though. Nothing gets below about 2^(1.7K).

5. **The ghost lattice identity (PROVED; checked on 4094/4094 words per relay, K ≤ 11).** For a K-letter word w, let y\*_w be the rational periodic point (9^K·y\* + C_w = 8^K·y\*). Then every u that follows w satisfies

   > 9^K·u + C_w = 8^K·u_K, so u_K = (9/8)^K·(u − y\*_w) + y\*_w and u ≡ y\*_w mod 8^K.

   Every y\*_w lies in the hull [min(−e), max(−e)] = [−9, −5] for B32. The least such u is exactly the least representative formula the C code uses.

6. **What the lattice identity can and can't do (PROVED, plus an honest gap).** The solutions (u, u_K) form one line of lattice points, (u_0 + 8^K·t, u_K0 + 9^K·t). Positivity of u_K only says u − y\*_w ≥ (8/9)^K·(1 − y\*_w). That's a *shrinking* margin, so the identity alone doesn't keep u away from the hull. The real distance comes from the congruence. y\*_w is a rational with odd denominator 9^K − 8^K, and its 2-adic residue mod 8^K is a scrambled number. The cube law (1) is exactly the statement of *how* it gets scrambled, one letter at a time. So "why is min F_K about 2^(2K)?" gets this answer: 2^(K−1) cube corners land mod 2^(3K−1), they're spread at least as well as a cube allows, and the only corners pinned near the hull are the two ghost shadows, which sit at the **top** of the range (as −e mod 2^(3K−1)), not the bottom.

7. **The initial-run law (congruence PROVED, size factor COMPUTER-ASSISTED, every class K ≤ 23).** Suppose a class's word starts with a run of a equal letters with constant e (a counted up to K − 1). Then r + e ≡ 0 mod 8^a. That's the ghost identity of 5 applied to the constant word, whose periodic point is exactly −e. On top of that, r + e ≥ 4·8^a, and the ratio (r + e)/8^a bottoms out at exactly 4.000. This is the queue's "u ≡ −5 mod 8^a ⇒ u ≥ 8^a − 5", sharpened by a factor of 4. So min(u + 5) over words opening with L, and min(u + 9) over words opening with L′, are both at least 4·8^a.

8. **Letter-swap conjugacy (PROVED, checked every K).** The shift y ↦ y + 4 swaps the residues 3 and 7 mod 8 and sends (e3, e7) to (e7 − 4, e3 − 4). So (+5, +9) and (+5, +1) are the same relay viewed from 4 units over. Their tails differ by exactly +4 at every K. That's why the two rows in `raw/E1.txt` have identical fits.

9. **Lethal control (B32P, (+5, −7)).** Here a positive fixed point exists (y = 7), and every switch-cube statement still holds (1 and 5 pass on B32P too). But:
   - r_(1) = 7 for every K ≥ 3. The ghost lives *inside* [1, ∞), so the floor is gone.
   - The initial-run law fails, as it should.
   - Its smallest bulk gap is identical to gap12's at every K, because both have |e7 − e3| = 12 and generators D_j that agree up to sign. (The full gap multisets do differ, since a different r_0 lands the cube differently mod 2^(3K−1); Build 480 checks this.) The generators depend only on |e7 − e3|, and the ghost's position lives entirely in r_0.

   That's the cleanest possible separation: **spacing = the switch cube, floor = where r_0 sits.** If the setup had a bug that made the floor appear for free, B32P would show it. It doesn't.

---

## Status ledger

| claim | tag |
|---|---|
| F_K = projected cube r_0 + Σ ε_j·D_j, D_j = −(e7 − e3)·8^j·9^(−(j+1)) | PROVED (linearity of C_w in the letters); COMPUTER-ASSISTED check 11/11 K × 4 relays |
| Σ D_j ≡ −(e7 − e3) mod 8^(K−1); −e3 and −e7 classes are both in F_K | PROVED; checked |
| Overall min gap = \|e7 − e3\|, achieved by the two ghost shadows, K = 2..23 | COMPUTER-ASSISTED |
| Bulk min gap ~ 2^(1.46K) (B32), 2^(1.44K) (gap12), against cube count (8/3)^K | MEASURED; the 8/3 count argument is HEURISTIC |
| Smallest bulk gap repeats ≥ 7 times at K = 23 | COMPUTER-ASSISTED |
| m_K ≈ 2^(1.87K) (B32), 2^(1.73K) (gap12) | MEASURED |
| Low tail over-full by 2–4× relative to uniform | MEASURED |
| Ghost lattice identity, u ≡ y\*_w mod 8^K, y\*_w in hull | PROVED; checked 4094/4094 words × 4 relays |
| Lattice positivity alone gives only an (8/9)^K margin | PROVED (one line of algebra) |
| Initial-run law r + e ≡ 0 mod 8^a | PROVED |
| ... and r + e ≥ 4·8^a (ratio min exactly 4) | COMPUTER-ASSISTED (all classes K ≤ 23) |
| Letter-swap conjugacy y ↦ y + 4 | PROVED; checked |
| A proved lower bound min F_K ≥ 2^(cK) for some c > 0 | OPEN |

---

## Where it breaks, and the next welds

- **The thing still missing is a lower bound on the bottom of a projected cube.** We now know F_K exactly, as {r_0 + Σ ε_j·D_j} mod 2^(3K−1), with explicit generators. "How small can a subset sum of the D_j get, mod 2^(3K−1)?" is a clean, finite, purely 2-adic question. A meet-in-the-middle search on the generators (split the K − 1 switches in half, sort both halves, sweep) would hit K ≈ 40 in seconds. Then the slope 1.87 could be tested way past where the full enumeration dies.
- **Each D_j is 8^j times a unit.** So switch j only touches bits ≥ 3j. That's why the low bits of a class are decided by its *first* few letters (the initial-run law is the a-letter version of this). A carry-by-carry argument running up the bits, one letter per octal digit, is the natural route to a proved floor. It's 449's digit tree again, now with the cube's explicit generators.
- **Build 480 takes:** the cube law, the ghost identity, the min-gap = |e7 − e3| fact, the initial-run law and the B32P control as fast checks for `seam55_check.py`.

---

# Build 480: The pre-500 seam checkpoint. Five builds of new parts, one referee, 48/48 green in about a second and a half

Folder: `seamcheck480/` (`scripts/`, `raw/`, this file). This is a consolidation build, not a discovery build. Builds 475–479 each left behind a pile of identities, tables and certificates. Before Key 6.0 gets assembled in Build 500, all of that needs to sit in one place that can be re-run in a second and that *fails loudly* if anything upstream rots. That's what `seam55_check.py` is.

**Read-only deps used:** `cofactor475/`, `horizonfree476/`, `rho4shot477/`, `freecap8_478/`, `aperiodic479/`, `key5arena450/` (re-run under `--full`), `freecarry447/` (the free-run ladder for the size cap), `reposync411/` (namescan), `harness294/` (selftest). Nothing outside `seamcheck480/` was written.

| file | what it does |
|---|---|
| `scripts/seam55_check.py` | The referee. `--verify` runs 37 checks (live + stored). `--full` adds the Key 5.0 arena re-run and namescans on the five reports, for 48. Writes only to stdout. |
| `scripts/verify480.py` | Runs the referee in both modes and scores it per lock. Writes `raw/verify.txt` and `raw/seam55_full.txt`. |

---

## How the referee is built

It has three kinds of check, and I kept them separate on purpose:

- **Live** checks rebuild something from scratch in exact integer arithmetic. They don't trust any file.
- **Stored** checks read a raw file from an earlier build and test a property of it, such as an inequality that has to hold on every row.
- **Lethal** checks feed in a deliberately broken input and require the test to *reject* it. A check that can't fail is decoration, so these make sure the live tests have teeth.

Fast mode takes about 0.1 s of CPU and 1.5 s of wall time. Almost all of the wall time is reads off the network mount.

### Lock S475: word cost, cofactor law, gap-12 ladder (6 checks)

- **Live.** By brute force over every residue, K = 2..6 on all four relays:
  - each K-letter word costs exactly 3K − 1 bits;
  - there are 2^(K−1) classes mod 2^(3K−1);
  - shifting by the modulus keeps them alive;
  - no class is already decided at 3K − 2 bits.
- **Live.** Every one of the 46 gap-12 ladder entries really does free-run ≥ K steps under (+5, +17), and the ladder is monotone. For K ≤ 5 the entries match a brute-force minimum. The top rung, m₄₆ = 7,439,548,849,147,363,896,397,768,091, is replayed step by step. The slope over K ≥ 8, recomputed live, is **2.056**, so the old "1.66" stays dead.
- **Stored.** These hold on every word of 475's tables:
  - the closed form, the sibling-digit law and the branch law;
  - the switch cofactor law on 498 + 556 record switches;
  - the fair zero coin (0.24983, 0.24988).

### Lock S476: sliding-height Q_k (4 checks)

- On all 30 (relay, ρ, k, H) rows, the order **exact max ≤ run-conditioned transfer bound ≤ memoryless product** holds. That's the chain that makes the transfer bound a real bound.
- The B32 horizon numbers are pinned: H = 18, k = 8 gives 0.502 (ρ = ½) and 0.223 (ρ = 4/7).
- **Ghost control:** B32P at k = 8 *rises* from 0.575 to 0.858 as H goes 12 → 18. Q drops on B32 but stays above 0.8 on B32P, and the referee requires exactly that.

### Lock S477: ρ⁴ shot bound, trunk split, calendar (5 checks)

- **Live.** Z_d(ρ²) and Z_d(ρ⁴) on the B32 digit tree are rebuilt for d = 0..9 with exact fractions. They match the C run to 1e−12 relative (Z₁ = 5/64 and 17/4096).
- **Stored.** shot ≤ 2(maxdev/g_j)/√N_d at 774/774 points. The ball count grows ×1.301 per level, so the bound shrinks ×0.877 per level. Ghost B32P stays flat at ×1.001.
- **Stored.** A trunk cut at r₀ = 4 leaves pooled deep Σ|cross| = 1.001 shot units, with the worst point at 3.405.
- **Stored.** The age-j resonance calendar has period 8^j (32768 at age 5), and its phases sum to zero on all three relays.

### Lock S478: pre-seam zero runs and τ_m\* (8 checks)

- **Live.** The proved size cap k_size(d) is recomputed from the exact free-run ladder: 1, 3, 5, 5, 8, 9, 10, 15 at d = 1..8. It agrees with the stored values through d = 30.
- **Live.** The exhaustive budget-tree walk is re-run in pure Python for W = 8..18. It reproduces 478's node counts exactly (38, 108, 314, 876, 2593, 7611) and its caps (2, 2, 3, 4, 6, 6).
- **Stored.** The exhaustive cap is monotone in W. It's ≤ 8 through W = 28 and reaches 16 at W = 46. No by-depth cap ever exceeds the proved size cap.
- **Stored.** Over *all* optimal inputs, m = 35..78, the longest pre-seam zero run is 10 (m = 58, 59).
- **Live.** The SAT witnesses for m = 81 (weight 50) and m = 82 (weight 51) are replayed bit by bit.
- **Stored.** τ₇₉..₈₂ = 50, 50, 50, 51, with every UNSAT leg OK, and it matches the archive incumbents.
- **Honesty check.** The queue asked for an "m = 86 independent τ_m\*". 478 didn't get there: its certifier hit the start deadline before m = 83, and it logged that as a CAP line. The referee asserts **horizon = 82** and asserts that the CAP line is present. So if someone later edits a file to claim 86 without new certificates, this check goes red. m = 83..86 stay OPEN.

### Lock S479: the switch cube and the ghost lattice (7 checks)

- **Live.** F_K equals the projected cube r₀ + Σ ε_j·D_j, K = 2..10, on all four relays, and the generators sum to −(e7 − e3) mod 8^(K−1).
- **Live.** The ghost lattice identity 9^K·u + C_w = 8^K·u_K holds, with u ≡ y\*_w mod 8^K and u_K = (9/8)^K·(u − y\*) + y\*. All 2040 words, K ≤ 8, on four relays; every y\* lies in the hull.
- **Live.** The overall min gap is exactly |e7 − e3|, and it's achieved *only* by the two ghost shadows −e3, −e7 mod 2^(3K−1), K = 3..12.
- **Live.** The initial-run law: r + e ≡ 0 mod 8^a and r + e ≥ 4·8^a.
- **Live.** Letter-swap conjugacy: F_K(+5, +1) = F_K(+5, +9) + 4.
- **Lethal.** On B32P, min F_K = 7 at every K, and its gap multiset is *not* gap12's. Even though the generators match, the ghost moves r₀, and that reshuffles where the cube lands.

  Small correction to 479's write-up, item 9: there I said the B32P *bulk* gaps equal gap12's. They do, in the sense the 479 verifier tested (the smallest bulk gap below the top shadow pair). But the full multisets of gaps differ, because r₀ is different and the cube gets reflected/shifted mod 2^(3K−1). I've worded this check to make the distinction explicit.
- **Stored.** The bulk min-gap slopes 1.457 / 1.457 / 1.438 / 1.438 sit on the cube count log₂(8/3) = 1.415.

### Lock L: lethal mutations (6 checks)

- A cube shifted by 8^(K−1) is rejected as F_K.
- Generators with the wrong 9-power fail the sum identity.
- m₄₆ − 8 and m₄₆ + 2 don't survive 46 gap-12 steps.
- Flipping one bit of the m = 81 witness kills it before step 81.
- The budget walk gives different answers at W = 12 and W = 14.
- A ghost-lattice u off by one breaks the identity.

### Lock A: archive integrity (5 + 6 checks)

- The five per-build verifiers read 16, 17, 28, 14 and 24 PASS, with 0 FAIL.
- Under `--full`:
  - the **Key 5.0 arena re-runs at 55/55**;
  - all five reports namescan clean.

---

## Score

| mode | checks | result |
|---|---|---|
| `seam55_check.py --verify` | 37 | 37/37 |
| `seam55_check.py --verify --full` | 48 | **48/48** |
| `verify480.py` | 12 | 12 PASS / 0 FAIL |

## Status ledger

| item | tag |
|---|---|
| Referee passes 48/48, including live replays of the cube law, the ghost identity, the budget walk, the size cap, Z_d, the ladder and the witnesses | COMPUTER-ASSISTED |
| Lethal mutations are all caught | COMPUTER-ASSISTED |
| Independent τ_m\* horizon is m = 82 (not 86) | COMPUTER-ASSISTED; 83..86 OPEN |
| Everything else inherits its tag from the build it came from (475–479 ledgers) | — |

## What Build 500 gets

`seam55_check.py` is shaped like `key5_arena.py`: same `check()` signature, stdout only, an `R` result list. So Key 6.0's arena can import it read-only and fold the S475–S479 locks in as "Lock 5a/5b upgrades" without re-running anything heavy. Here are the three items I'd flag for the Key 6.0 spec:

1. The τ horizon is **82**, and the spec should say so.
2. The "≤ 8 pre-seam run" from 449 is replaced by **≤ 10 over all optima to m = 78** and **≤ 16 for every input of weight ≤ 46**.
3. 479's cube law is the new lens on F_K. The missing piece, a proved floor on the bottom of the projected cube, is the open lock to name.

---

# Build 481: The blind ray gets hit from the side. The base-3 R = 5 equation is a statement about sparse ternary numbers. Read that way, every a ≡ 0 (mod 1458) up to 2.9 trillion dies, and the 3-adic lens turns out to have no blind ray at all

Folder: `r5clash481/` (`scripts/`, `raw/`, this file). The equation is 420's three-pair ghost:

> 2⁹(2ᵃ − 1) = 3^x₁(3^c₁ − 1) + 3^x₂(3^c₂ − 1) + 3^x₃(3^c₃ − 1),  1458 | a,  c_r ≥ 1.

451 proved that the sub-class a ≡ 0 mod E is blind at every odd lens of every clock E. So no residue sieve built from those lenses can ever finish it. This build attacks it with size and valuation instead, as the queue asked.

**Read-only deps used:** `r5zero451/` (the blindness lemma, clock-18432 lens list), `r5kill420/` (the equation, the 4608 witnesses), `reposync411/`, `harness294/`. `twobit8inhom_455/` was listed but not needed. Nothing outside `r5clash481/` was written.

| file | what it does |
|---|---|
| `scripts/clash481.c` | The E1 kernel. For each a = 1458k it computes two lower bounds on the signed ternary weight of N = 2^(a+9) − 512: a **top window** (the leading 25 ternary digits, from a 128-bit fixed-point log₃2) and a **bottom window** (N mod 3⁴⁰, exact). 4 threads. A debug mode prints the per-k values for cross-checking. |
| `scripts/exact481.py` | Exact big-integer cross-checks, the valuation and size pins, the 3-adic bijection lemma, and the exact density table. |
| `scripts/e2_481.py` | E2: the sub-class/lens table at clock 18432, the counting comparison, the cancellation families, and the old witnesses. |
| `scripts/verify481.py` | `raw/verify.txt` (17/17). |

**Raw:** `E1_clash_k1_2e9.txt` (the full run, 12 wall-minutes, 44 CPU-minutes), `E1_time.txt`, `P0_exact.txt`, `exact.json`, `E2.txt`, `E2.json`, `verify.txt`, `harness.txt`, `namescan.txt`.

---

## The move: stop thinking of the right side as three pairs

Write y_r = x_r + c_r. Then the right side is just

> (3^y₁ + 3^y₂ + 3^y₃) − (3^x₁ + 3^x₂ + 3^x₃),

a signed sum of **six powers of 3**. The left side is N = 2^(a+9) − 512. So the equation says, at minimum:

> **N can be written as a sum of at most six terms ±3^e.**

Call the least number of such terms the *signed ternary weight* w(N). It's easy to compute. Write N in the base-3 system with digits −1, 0, +1 and count the nonzero digits. I checked that this digit count really is the least weight against brute force over every signed sum of powers, for every n < 3⁸ with weight ≤ 6.

A "random" number with D ternary digits has weight about 2D/3. N has about 0.63·a digits. For a ≥ 1458 that's around 600 nonzero digits, and we need six or fewer. So the equation is asking 2^(a+9) − 512 to be *absurdly* sparse in base 3. The question is how to turn "absurdly" into a certificate.

## E1: two windows, each a lower bound (PROVED method, COMPUTER-ASSISTED run)

Any representation with ≤ 6 terms has its terms split by exponent:

- **Top window.** N has n + 1 ternary digits, n = ⌊(a+9)·log₃2⌋. Take the leading T = 25 digits, A = ⌊3^(f + 24)⌋, where f is the fractional part of (a+9)·log₃2. The terms with exponent ≥ n + 1 − 25 add up to an integer A′ within 4 of A. That's because the lower terms (at most 6 of them) and the −512 can only shift the top by a couple of units. So their weight is ≥ min over |δ| ≤ 4 of w(A + δ).
- **Bottom window.** The terms with exponent < 40 must add up to N modulo 3⁴⁰. So their weight is ≥ the least weight of the *residue class* N mod 3⁴⁰. A two-state carry DP computes that, with the carry out the top left free.
- The two windows can't share a term (n + 1 − 25 ≥ 40 for every a ≥ 1458), so **w(N) ≥ top + bottom**. If that's ≥ 7, the a is dead.

The top window is the Archimedean side: it only needs f, i.e. *where 2^(a+9) falls between powers of 3*. The bottom window is the 3-adic side. They're two lenses looking at opposite ends of the same number.

**The run:** every a = 1458·k for k = 1..2,000,000,000, i.e. **every a ≡ 0 mod 1458 with a ≤ 2,916,000,000,000. All killed, 0 survivors.**

| | count |
|---|---|
| killed by the top window alone (leading 25 digits already have weight ≥ 7) | 1,999,960,367 |
| top window too sparse, rescued by the bottom window | 39,633 |
| survivors | **0** |
| least combined lower bound seen | 7 (k = 4747: top window weight exactly 7) |

Here are the top-window weights. The peak is at 16, right where "25 random balanced digits" puts it (2/3 · 25 ≈ 16.7). The far-left tail is the interesting part. **Five** values of a have leading 25 digits of weight only 2. Those are the near-misses where 2^(a+9) lands almost on a power of 3 times a sparse pattern, and the bottom window killed every one of them.

Integrity:
- For k ≤ 400, the C kernel was checked against exact big integers. That covers exact top digits (agree within 1), the exact bottom residue, and the C DP matching an independent Python DP. The *full* exact weight of N is ≥ top + bottom every time, and its least value is 594.
- At k ≈ 10⁶ and at the very end of the range (k = 2·10⁹ − 1400..2·10⁹), the 128-bit top window was replayed against 80-digit mpmath and agrees within 1.

## The 3-adic lens has no blind ray (PROVED, plus an exact table)

Here's the part I like best. It's the exact counterpart of 451's blindness lemma, and it comes out the *other* way.

- **The valuation pin (PROVED).** v₃(2ᵃ − 1) = 1 + v₃(a) for even a, so v₃(N) = 1 + v₃(a) =: s. On the right side, the term 3^x(3^c − 1) has 3-valuation exactly x. If the smallest x is shared by one or two terms, the sum has valuation exactly min x. The reason: two terms with the same x add to 3^x·(3^c + 3^c′ − 2), and that bracket is ≡ 1 mod 3. Only a three-way tie can push it higher. So **min x_r = 1 + v₃(a) unless all three x_r are equal**. Checked exhaustively on small cases. With 729 | a, the smallest x is at least 7.
- **The normalized window (PROVED).** Divide out the valuation: U = N/3^s. Write a = 2·3^(s−1)·m with 3 ∤ m. Then 4^(a/2) = (1 + 3^s·w)^m for a fixed unit w, so U ≡ 512·((1 + 3^s·w)^m − 1)/3^s. As m runs over the units mod 3^t, this hits **every unit class mod 3^t exactly once**. That's because m ↦ (1 + 3^s·w)^m is a bijection onto 1 + 3^s·ℤ₃. Checked exhaustively for s = 2..4, t = 3..5.
- **So the 3-adic lens never goes blind.** An odd lens p with 2-order dividing E sees 2ᵃ ≡ 1 *exactly* on a ≡ 0 mod E, and reads nothing. The 3-adic lens *zooms in*: it skips the 3-adic zeros (how close 2ᵃ is to 1) and reads the next t digits, which are as random as anywhere else. The a ≡ 0 sub-ray that blinds every odd lens looks completely ordinary to it.
- **The density table (COMPUTER-ASSISTED, exact counting DP; recounted by brute force for t ≤ 11).** These are the shares of unit classes mod 3^t whose least weight is ≤ 6. By the bijection, that's exactly the share of a ≡ 0 mod 1458 (any v₃(a)) that the 3^t window *fails* to kill:

  | t | 5 | 10 | 15 | 20 | 25 | 30 | 40 | 50 | 60 |
  |---|---|---|---|---|---|---|---|---|---|
  | surviving share | 1 | 0.35 | 1.7·10⁻² | 3.8·10⁻⁴ | 5.5·10⁻⁶ | 6.1·10⁻⁸ | 4.9·10⁻¹² | 2.7·10⁻¹⁶ | 1.2·10⁻²⁰ |

  So the a's on the ray that could possibly carry a solution have **density zero**: below 10⁻²⁰ already at t = 60, and still falling. That's PROVED as a density statement (the table is an exact count).

## What still isn't killed (OPEN), and why

Density zero isn't "none". An a whose N has a sparse *bottom* 3^t window *and* a sparse *top* window would get through. To rule that out for **all** a you'd need to show that the fractional parts {(a + 9)·log₃2} never land in the tiny set of positions where 3^f starts with a sparse digit pattern, at the same time as the 3-adic tail is sparse.

The top half of that is a quantitative statement about how well (a+9)·log₃2 can approach a "sparse" target. That's a closeness bound on a linear form in log 2 and log 3, and nothing in the shop proves that yet. The weight-2 near-misses in the histogram are exactly the cases where that closeness gets uncomfortably good. So:

| Statement | Tag |
|---|---|
| Equation ⇒ w(2^(a+9) − 512) ≤ 6 | PROVED |
| w = balanced-ternary digit count; window bounds valid and disjoint | PROVED (checked against brute force) |
| Every a ≡ 0 mod 1458 with a ≤ 2.916·10¹² has no solution (any sub-class mod 2304, any x, c) | COMPUTER-ASSISTED |
| v₂(N) = 9, v₃(N) = 1 + v₃(a), min x_r = 1 + v₃(a) unless all x_r tie, size pin 2·3^(M−1) ≤ N < 3^(M+1) | PROVED |
| The 3-adic window has no blind sub-ray (U mod 3^t is a bijection of the units) | PROVED |
| Surviving share of the ray < 1.2·10⁻²⁰ (window t = 60) | PROVED (exact count) |
| Every a ≡ 0 mod 1458 killed | **OPEN** (needs a closeness bound on the top window) |

## E2: the 4-level lens sieve at clock 18432, and why I didn't build it

The queue asked for a lean four-level lifter on the non-blind sub-classes, under 12289, 147457 and mod 8192. I didn't build it. Here's what I did instead, and why.

- **(COMPUTER-ASSISTED)** Of the 16 sub-classes a mod 18432 (a ≡ 0 or 1152 mod 2304), exactly one, a ≡ 0 mod 18432, is blind at every odd lens. The 7 others in the 0-class see a nonzero target at 12289 and 147457. The 8 in the 1152-class also see one at 18433. That confirms 451.
- **Counting.** The tuple space (x_r, c_r mod 18432)³ is about 10^25.6. All 16 lenses together with mod 8192 have product 10^41.4. A purely random sieve would empty every non-blind class. So any survival is *structure*, not volume. The non-blind moduli alone are only 10^13.2 (a ≡ 0 class) or 10^17.4 (a ≡ 1152 class). That leaves 10^8 to 10^12 tuples for the blind lenses to deal with, and at blind lenses the only thing being tested is cancellation.
- **(PROVED; spot-checked on random members)** These free cancellation families all die at the 2-power lens:
  - **telescoping cycles** (3^y₁ − 3^x₁) + (3^y₂ − 3^y₁) + (3^x₁ − 3^y₂) = 0, which pass *every* blind lens (they are 0 everywhere);
  - **cancelling pairs**;
  - **invisible pairs**, c ≡ 0 mod 2304, which vanish at every lens whose 3-order divides 2304.

  The reason is that an invisible pair has 3^c − 1 with 256 | c, so v₂ ≥ 10, while N has v₂ exactly 9. So every survivor of the full 18432 sieve has to be *sporadic*. That's what makes the enumeration so slow: the engine has to wade through 10^12-sized cancellation families to find the sporadic ones.
- 420's two 4608 witnesses, read with the same exponents in all 8 sub-classes of their 2304 class, fail at 12289, 147457 and 8192 every time. That's consistent with 451's full-lift kill.

**Why I stopped there.** The E1 ternary-weight attack does what a finished 18432 sieve would have done for the finite range, and more. It kills every a on the ray up to 2.9·10¹², in **every** sub-class at once, in 12 minutes. A lens sieve can only kill whole residue classes, and it can never touch a ≡ 0 mod E. The 3-adic window *can* see that sub-ray. So the four-level lifter is now strictly a "kill all a in a residue class at once" tool. It's still worth having for the 15 non-blind sub-classes, but it no longer gates progress, so it's logged as **NOT RUN** rather than half-built. The sub-classes a ≡ 0 and a ≡ 1152 mod 2304 stay OPEN *as classes*, but there are no solutions in them below 2.9·10¹².

## Next welds

1. **Fuse the windows for the infinite tail.** The 3-adic bijection gives an explicit list of "dangerous" a for each window size t, as arithmetic progressions with modulus 2·3^(s+t−1). Inside each progression, the top window is a *one-parameter* walk in f, stepping by 2·3^(s+t−1)·log₃2 mod 1. A closeness bound on that one irrational step is the whole remaining problem. That's a much smaller target than the original equation.
2. **Push E1 to 10¹⁴ or beyond.** The kernel does about 4·10⁸ values of a per wall-minute on 4 threads. Going past 2^42 only needs a third limb of log₃2 precision.
3. **Re-use the weight trick everywhere in the #406 board.** Every "sum of a few signed powers of 3 equals a power of 2 minus a constant" equation in Squad II has the same top-and-bottom window attack available.

---

# Build 482: Weight 52 is closed. Every one of the 9,323 open cells is certified, in about 21 minutes of wall time. The win came mostly from understanding the "single bad phase" rather than from the faster kernel

Folder: `fast108_482/` (`scripts/`, `raw/`, this file). This is the #406 weight floor: the cold-engine chain L = 72 → 48 → 54 → 78 → 108 from 405/421/452, at threshold T = 52, over the 9,323 L = 72 cells with bound ≤ 50.

**Read-only deps used:** `floors54_452/` (cell list, chain log for regression), `raykiller405/` (`coldlift405.c`, `cold405.h`: the reference engine, compiled to /tmp unchanged), `floors50_421/` (scope of the statement), `reposync411/`, `harness294/`. Nothing outside `fast108_482/` was written.

| file | what it does |
|---|---|
| `scripts/fastlift482.c`, `scripts/fast482.h` | 405's lift engine with two switchable changes. **FASTS3** is a new base-3 digit sum: hardware 128/64 divides into base-3³⁶ chunks, then three lookups in a 3¹² table. **NORMALFORM** keeps the running power in normal form (y ← montmul(y, g·R) = y·g), which drops one Montgomery multiply per lift. There's also an optional per-input minimum file. |
| `scripts/chain482.py` | The new chain: per residue at L = 48, 54; **class dedup** at L = 78, 108 (below). |
| `scripts/p0_482.py` | P0: the bad-phase mechanism, measured on batch 0, plus the exact parent-level predictor. |
| `scripts/s3test482.c` | Digit-sum regression (2·10⁷ random inputs). |
| `scripts/verify482.py` | `raw/verify.txt` (11/11). It recompiles both engines from source. |

**Raw:**
- `E1_chain482_T52_from0.txt` (parents 0..4439, 605 s);
- `E1_chain482_T52_from4440.txt` (parents 4440..9322, 678 s);
- `E1_summary.json`;
- `P0_phase.txt/json`;
- `P0_batch0_L54_residues.txt`, `P0_batch0_L78_survivors_fullscan.txt` (test inputs);
- `verify.txt`, `harness.txt`, `namescan.txt`.

---

## P0: the "single bad phase" is a property of the parent cell, not of the residue

452 saw that each L = 54 residue has *at most one* bad lift at L = 78. It asked whether that one phase could be predicted. It can, and the reason is simpler than the queue's guesses (cyclotomic sharing, small-power shadows).

1. **The stage-L bound depends on n only through (c, n mod o_L) (PROVED).** That's because 2ⁿ mod 3^L − 1 has period o_L once n is past the 2-part.
2. **The lifts are a complete transversal (PROVED).** A residue n mod Mod lifts to n + k·Mod, k < F = lcm(Mod, o_L)/Mod. Those hit every class mod o_L that is ≡ n mod G, G = gcd(Mod, o_L), each exactly once.
3. **The L = 48/54 refinement is invisible to L = 78 (PROVED, arithmetic).** gcd(Mod₅₄, o₇₈) = gcd(o₇₂, o₇₈) = 1,195,740. So every L = 54 residue of a parent sees **the same 22,607 classes mod o₇₈**, namely the parent's own.

So if a parent has b bad classes mod o₇₈, then *every* one of its residues has exactly b bad lifts. "At most one per residue" really means "each parent has at most one bad class mod o₇₈". On batch 0 that's literal:
- all 2,283 L = 78 survivors are copies of **one** class (c = 997272, n ≡ 17,697,235,806 mod o₇₈), i.e. one value of 2ⁿ mod 3⁷⁸ − 1;
- every one of that parent's 2,283 residues hits it exactly once;
- the other 9 parents have no bad class at all.

That's why 452 saw 2,283 of 2,283 and nothing in between.

**The predictor is exact, not heuristic.** Scan each parent's 22,607 classes once, then glue the bad ones back onto the residues by gluing congruences (two residues that agree on the overlap glue to one residue mod the lcm). On batch 0 that's 10 × 22,607 = 226,070 evaluations instead of 301,193,061, and the glued survivor set equals the full per-residue scan exactly. **The 66-minute L = 78 stage becomes a few seconds for the whole population.**

The same idea works at L = 108, just less dramatically. There G = gcd(NewMod₇₈, o₁₀₈) = 55,756,515,152,520 and F = 551,853. Residues that share (c, n mod G) see identical lifts, so you scan each such class once. Across the whole run, 1,619,014 residues reached L = 108 but only **212,371 distinct classes** had to be scanned. That's a dedup factor of **7.6**.

## E1: the fast kernel (MEASURED) and the full certificate (COMPUTER-ASSISTED)

**Kernel**, on a 400-residue L = 108 benchmark (220 M lifts), user CPU seconds:

| engine | flags | CPU s | vs 452 |
|---|---|---|---|
| 405 engine (as 452 ran it) | -O2 | 31.2 | 1.0× |
| 405 engine | -O3 -march=native | 16.9 | 1.85× |
| + normal-form running power | -O3 -march=native | 13.7 | |
| + fast digit sum | -O3 -march=native | 13.3 | |
| **both** | -O3 -march=native | **9.0** | **3.45×** |

To be straight about it: about half the kernel gain is just compiler flags (wide multiplies). The code changes give 1.87× on top of that. The 3¹²-table digit sum alone is only 1.2× faster than 405's, which was already decent. The queue's hoped-for 5–10× from the digit sum doesn't exist, because the Montgomery multiply costs as much as the digit sum.

**Bit-for-bit regressions** (all exact):
- digit sum vs 405 on 2·10⁷ random 192-bit inputs;
- L = 78 at T = 56 on 13,323 residues: same histogram and same 49,701 survivors;
- L = 108 at T = 70: same histogram and same survivors;
- class-dedup vs per-residue at L = 108, T = 70: identical survivors;
- **all 25 batches of 452's chain log reproduced exactly**: every stage's survivor count and every histogram, by the new chain.

**The run.** All 9,323 parent cells, hardest first, in two capped runs (605 s + 678 s, 4 threads):

| | value |
|---|---|
| parent cells processed | **9,323 of 9,323** |
| certified ≥ 52 | **9,323 of 9,323** (every batch CLEARED) |
| residues reaching L = 108 | 1,619,014 (in 397 batches) |
| L = 108 classes actually scanned | 212,371 (×551,853 lifts = 1.2·10¹¹ evaluations, against 8.9·10¹¹ per residue) |
| lowest L = 108 bound anywhere | **54** (two batches). 452's "never below 56" was a sample effect. 54 still clears 52. |

**Certificate (COMPUTER-ASSISTED):** together with the 21,142 L = 72 cells whose bound is already ≥ 52, **wt₃(2ⁿ) ≥ 52 for every n > 8**. That's the same scope and the same cold engine as 421's ≥ 50 statement. 452 priced this job at about 66 minutes plus 21 hours. It took 21 minutes.

## E2: off-ray co-weight ≤ D − 48 (NOT RUN, OPEN)

I didn't run the L = 72 co-weight sweep to threshold 47, or the 47-straggler test. The E1 result used the build's compute. The class-dedup argument should carry straight over to 421's co-weight lifter, since its stage bounds also depend on n only through n mod o_L. With that, the 115× cost jump 452 measured for D − 48 would shrink by the dedup factor. That's the next job.

## Status ledger

| claim | tag |
|---|---|
| Stage bound depends on (c, n mod o_L); lifts form a transversal of the classes ≡ n mod gcd(Mod, o_L) | PROVED |
| gcd(Mod₅₄, o₇₈) = gcd(o₇₂, o₇₈): L = 78 sees only the parent cell | PROVED (arithmetic) |
| Batch 0: the L = 78 survivors are one class of one parent | COMPUTER-ASSISTED |
| Parent-level scan + gluing = per-residue scan | PROVED (exact replay on batch 0 and at L = 108, T = 70) |
| New engine = 405 engine bit-for-bit; 452's 25 batches reproduced | COMPUTER-ASSISTED |
| **wt₃(2ⁿ) ≥ 52 for every n > 8** | **COMPUTER-ASSISTED** |
| Kernel speedup 3.45× (1.87× from code, the rest from flags); dedup 7.6× at L = 108 | MEASURED |
| Off-ray co-weight ≤ D − 48 | OPEN (not run) |

## Next welds

1. **Weight 54.** The chain at T = 54 needs the 21,142 cells at bound 52 as well. Everything is now dominated by L = 108 class scans, so price it by counting distinct (c, n mod G) classes before running.
2. **Dedup the co-weight lifter** and take D − 48.
3. **Ask the next question about L = 78.** Why does a parent have *at most one* bad class mod o₇₈ out of 22,607? That's still MEASURED, not explained. It now reads as a question about one parent's 22,607 values of 2ⁿ mod 3⁷⁸ − 1, which is much smaller and cleaner.

---

# Build 483: The shadow ray loses 16 and 17 zeros. Dropping two moduli was enough: {72, 84, 96, 108, 120, 144} already has every pairwise gcd ≥ 12, so the one-residue lemma now runs to k = 12

Folder: `ray16_483/` (`scripts/`, `raw/`, this file). This is the #406 2⁸ shadow ray from 399/422/453. The question: can a power 2ⁿ, n > 8, on the ray carry |Z| = 9 + k zeros below its top trit? 453 ruled out everything up to 15. It then showed its pinning lemma expires at k = 7, because two of its eight moduli (78, 90) have gcd 6 with the others.

**Read-only deps used:** `coweight12full_453/` (cone design, the s = 6 candidate counts for regression), `shadowray399/` (ray setup: R, the lens rule), `carryjump371/` (`lib341.factor_3L`), `coweight12_422/` (equation), `reposync411/`, `harness294/`. Nothing outside `ray16_483/` was written. 453's scripts default to writing into their own folder, so I didn't run them. Everything here is re-implemented.

| file | what it does |
|---|---|
| `scripts/families483.py` | Enumerates the reverse-carry families: start from the block {0..e−1}, then repeatedly break one 3^p into three 3^(p−1). Gives counts, the folding check, and the spreads. |
| `scripts/cone483.c` | The key-lock meet-in-the-middle cone in C. It splits A (4 tokens, hashed by sum mod K) against B (s − 4 tokens), with optional in-engine filters on the 2-part and small-coset lenses. |
| `scripts/cone483.py` | Driver: lens and key sets per L, full lens recheck, exact-ray test, comparison with the families. `NOFILTER=1` gives the raw key candidates (for regression). |
| `scripts/raysieve483.py` | The lifted lens sieve at clock 241,920 for k = 7, 8. |
| `scripts/verify483.py` | `raw/verify.txt` (13/13). |

---

## P0: no new factorizations needed. Drop two moduli instead

The queue suggested going up to L ∈ {132, 156, 168, 180} and factoring 3¹³² − 1 and 3¹⁵⁶ − 1. Before paying for that, I looked at what was already on the shelf. Remove 78 and 90 from 453's eight moduli, and what's left is

> {72, 84, 96, 108, 120, 144}:  every pairwise gcd is 12, 24, 36, 48 or 72. **The minimum is 12.** The lcm is 30,240.

All six are shadow-capable (128 ∤ L), and all were already factored for 399. The cone works one modulus at a time anyway. So the only thing 78 and 90 contributed was the *joint* pinning modulus (393,120 against 30,240). And they were exactly what killed the lemma.

**The one-residue lemma, extended (PROVED; checked on every family through k = 12):**
- A family with k upper zeros has e ≤ k, and its tokens spread over at most k − 1 positions.
- Two readings of the same zero under L₁ and L₂ agree mod gcd(L₁, L₂) ≥ 12. If the spread is ≤ 11 < 12, they must be the same residue.
- The shared e is fine for the same reason, since e ≤ 12 < 24 ≤ gcd(2L₁, 2L₂).

So **each zero has one residue mod 30,240 for every k ≤ 12, i.e. |Z| ≤ 21**. At k = 13 a family reaches spread 12 (checked), so the lemma's next expiry is |Z| = 22.

Family counts, k = 2..12: **1, 2, 3, 5, 7, 12, 18, 30, 45, 73, 111.** The first five match 453.

## E1: the cone at s = 7, 8 (COMPUTER-ASSISTED)

453's cone was numpy with a 3 + (s − 3) split. One more zero would have cost about 30× more. The C rewrite splits 4 + (s − 4), with a hash table on the A side. It also checks the 2-part and up to five small-coset lens primes inside the engine, so the weak-key modulus (L = 96: only 34 key bits) doesn't drown the output.

**Regression:** unfiltered at s = 6, the C cone gives **exactly** 453's key-candidate counts on all six shared moduli (886, 14, 66,048, 14, 46, 94,120). Filtered or not, the lens survivors are the 7 families.

| s (\|Z\| ≤) | L = 144 lookups | survivors per L (all six) | off the exact ray | survivors = reverse-carry families | time (all six L) |
|---|---|---|---|---|---|
| 5 (14) | 4.1·10⁴ | 5 | **0** | yes | 3 s |
| 6 (15) | 3.0·10⁶ | 7 | **0** | yes | 8 s |
| 7 (16) | 1.5·10⁸ | 12 | **0** | yes | 7 s |
| 8 (17) | **5.4·10⁹** | 18 | **0** | yes | 81 s |

**Cone, extended (COMPUTER-ASSISTED):** with |Z| ≤ 17 on the R-ray, 2ⁿ ≡ 256 mod 3^L − 1 for all six L. So n ≡ 8 mod M₆ = lcm(R, o_L), a 74-digit modulus, and the folded upper zeros form exactly one of the reverse-carry families, pinned mod 30,240.

## E2: the lifted lens sieve kills every family (COMPUTER-ASSISTED)

This is the same equation as 422/453:

  2⁹(2ᵃ − 1) = 3¹³·(3^E − 1 − 2·Σᵢ 3^{uᵢ}),  a = n − 8 ≥ 1, M₆ | a.

The setup:
- **Pins:** zeros uᵢ ≡ rᵢ mod 30,240, and E ≡ e mod 60,480.
- **Lift:** to the clock 241,920 = 8 · 30,240. That gives 8 lifts per zero and 4 for E: 8.4 M tuples per k = 7 family, 67 M per k = 8 family, **1.31·10⁹ tuples** in total.
- **Lenses:** 2¹⁰ (the left side is exactly 512 there), plus the 31 odd primes below 3·10⁶ that the ray can see. That means the 2-order divides M₆ and the 3-order divides the clock but not 30,240: 257, 449, 641, 1153, ….

**Result: all 12 + 18 families, every lifted tuple dead.** The kill pattern is 453's, unchanged:
- 1024 takes exactly 3/4;
- 257 takes almost everything else;
- 449 mops up about 1/1000;
- 641 finishes a few hundred.

One k = 8 family needed 23041 for its very last tuple. That's the first time anything past 641 has done work on this ray.

**Lethal control (a = 0, target 0, the padded 2⁸ itself):** exactly **one** survivor per family, the exact lift, in all 30 families. The sieve isn't over-killing. The thing that kills is a ≥ 1.

**Verdict (COMPUTER-ASSISTED):** a power 2ⁿ, n > 8, on the 2⁸ shadow ray has **at least 18 zeros below its top trit**. The ray's floor goes 11 → 14 → 16 → **18**.

## Status ledger

| claim | tag |
|---|---|
| {72, 84, 96, 108, 120, 144} shadow-capable, min pairwise gcd 12, lcm 30,240 | PROVED (arithmetic) |
| One residue per zero for k ≤ 12 (\|Z\| ≤ 21); expiry at k = 13 | PROVED (and checked on all families) |
| Reverse-carry family counts 1, 2, 3, 5, 7, 12, 18, 30, 45, 73, 111 | COMPUTER-ASSISTED (exact enumeration) |
| Cone s = 7, 8 on all six moduli: survivors = families, 0 off-ray | COMPUTER-ASSISTED |
| No 2ⁿ (n > 8) on the ray with 16 or 17 zeros, so ≥ 18 zeros | COMPUTER-ASSISTED |
| Factoring 3¹³² − 1, 3¹⁵⁶ − 1 | not needed (not done) |

## Next welds

1. **k = 9, 10 is now just compute.** The lemma holds through k = 12.
   - The cone at s = 9 needs a 4 + 5 split: 2.4·10⁸ B-tokens per e at L = 144. That's about 1.4·10¹¹ lookups, an hour-class C job. A 5 + 4 split with a 5-token hash table of 6·10⁸ entries would be faster but needs about 8 GB.
   - The sieve at k = 9 is 5.4·10⁸ tuples per family over 30 families. That's fine if it's rewritten as a two-lens sum-set count instead of an explicit grid, because 1024 and 257 both read only the exponents mod 256.
2. **Why the kill never changes.** In every family the 1024 lens takes exactly 3/4 and 257 takes all but about 1/250 of the rest. That smells like a proof: the 2-adic lens fixes the 2-part of E − e, and 257's 3-clock is 256. Writing that clash down for general k would kill **every** family at once. Then the cone, not the sieve, becomes the only cost.

---

# Build 484: Profile first, and the profile says no. Sharing side tables can't speed up the co-weight 12 leaves, because the tables cost 4.5 seconds out of a quarter of an hour. The 16-minute sweep finished zero leaves, and I'm pricing the job instead of claiming any

Folder: `coweight12leaves_484/` (`scripts/`, `raw/`, this file). The co-weight 12 leaf tree is the last piece of the global bound wt₃(2ⁿ) ≤ D − 13. 453 closed the tail (first zero j ≥ 23, 432/432 residues). The leaves are the nodes (j, [j]) for j = 1..22 and everything that branches below them.

**Read-only deps used:** `shadowray399/` (`one_co399`, `scoeng399`, the co-weight 11 tree log for regression), `axes324/` (`eng324`, imported through 399), `coweight12full_453/` (tail status), `reposync411/`, `harness294/`. `floors368/` was listed and not needed. 399's driver writes into its own `raw/` through its logger. I never call that logger: `leaves484.py` calls `node()` directly and writes only here.

| file | what it does |
|---|---|
| `scripts/leaves484.py` | SWEEP: top leaves on long-lived workers, so each worker's side-table cache is shared by all its leaves (399's TREE driver restarted a process per node). REG: one node, for regression. |
| `scripts/profile484.py` | Splits one leaf's cost into side tables vs. the per-class base search. |
| `scripts/price484.py` | Counts the n-classes every top leaf has to scan, at co-weight 11 and 12. |
| `scripts/verify484.py` | `raw/verify.txt` (5/5). |

---

## P0: regression (COMPUTER-ASSISTED)

I re-ran 399's co-weight 11 leaf (4, [4]) on the same engine through the new driver. It came out **dead, base 2,062, every row killed by 6481**, identical to 399's archived line. It took 1,186 s here, against 399's 702 s, because it was sharing the machine with the sweep. I skipped the second regression leaf, (1, [1]) at co-weight 11 (24 minutes in 399). I also skipped the planted c ≠ 1 leaf controls: each one is a full leaf run at co-weight 12, and the profile below shows that's 25+ minutes apiece.

## The profile kills the "shared side tables" idea (MEASURED)

One co-weight 12 top leaf, (22, [22]), single process:

| piece | size | time |
|---|---|---|
| n-classes to scan | 64 (the same for **every** leaf j = 1..22, and at co-weight 11 too) | — |
| side table A: 6-multisets of 48 exponents | 22,957,480 | 4.2 s |
| side table B: 5-multisets | 2,598,960 | 0.3 s |
| base search, per class (48 top residues × 2.6 M binary searches into 23 M) | — | **11.3 s** |
| base search, whole leaf | — | **≈ 724 s** |

So the side tables are **under 1%** of a leaf. 399's driver did throw them away after every node, but that was never what made it slow. The wall is the base search: 64 classes × 48 × 2.6·10⁶ lookups. It does a fresh lookup per class because each n-class shifts the target by a different non-additive amount (the 2ⁿ term reduced mod every base prime).

For calibration, co-weight 11 on the same machine runs 7.6 s per class (489 s of search per leaf). 399's co-weight 11 leaves took 1,000–1,200 s in total. Scaling by 11.3/7.6 = 1.49 puts a **co-weight 12 top leaf at about 25–30 single-core minutes**.

## E1: the 16-minute sweep (CAP, no claim)

Three long-lived workers ran the leaves j = 22, 21, …, 4 (about 2.9 GB each), alongside the regression job. **At the 960 s deadline, 0 leaves had finished.** That fits the profile: one leaf is longer than the whole window. Nothing is certified and nothing is claimed. The log is `raw/E1_sweep_s12.log`/`.json`.

So the question "does 6481 still kill every mid-leaf j = 4..22 in one shot at s = 12?" is **unanswered**. At co-weight 11, 6481 alone killed every one of j = 4..14, and j = 15..21 had no base rows at all.

## The price (MEASURED rates, extrapolated)

| job | estimate |
|---|---|
| one top leaf at co-weight 12 | 25–30 core-minutes |
| top leaves j = 4..22 (19 leaves) | **≈ 8–10 core-hours**, about 2.5 h wall on 4 cores (memory 2.9 GB per worker, so 4 workers fit) |
| subtrees under (1, [1]), (2, [2]), (3, [3]) | at co-weight 11 those three subtrees were most of 399's 4.8 h tree (61 nodes). Scaled by 1.5 per node, plus more nodes from the extra zero: **roughly 10–15 core-hours** |

## What would actually make it faster

The search is "for 64 targets t and 48 shifts d, find a + b ≡ t − 3^d (mod M_b)" with A = 23 M and B = 2.6 M. That's 8·10⁹ lookups however you arrange the two sides. Here are three things that *would* change the bill:

1. **A C hash join** in place of numpy's binary search. That's 2–3× on the lookups, with no change to the logic.
2. **Drop classes early with a cheap lens.** Only 64 classes, but if one small prime with a 3-clock dividing 48 can reject whole (class, d) pairs before the big search, the 64 × 48 grid shrinks.
3. **A 3-way split.** A (4 tokens) + B (4) + C (3) with a two-level join, trading memory for a smaller inner table.

None of these were built here.

## Status ledger

| claim | tag |
|---|---|
| New driver reproduces 399's co-weight 11 leaf (4, [4]) exactly | COMPUTER-ASSISTED |
| Side tables < 1% of a co-weight 12 leaf; base search ≈ 724 s per leaf | MEASURED |
| Every top leaf scans 64 classes (co-weight 11 and 12) | COMPUTER-ASSISTED |
| Co-weight 12 top leaves j = 4..22 closed | **OPEN** (0 of 19 finished inside the 16-minute cap) |
| Global wt₃(2ⁿ) ≤ D − 13 | OPEN (waits on the leaf tree; about 20–25 core-hours) |

---

# Build 485: The deep-board hunt comes back empty, and that's a result. Below 10¹² the only primes with 2¹⁰ in their 3-clock and a 2-clock dividing 2⁹·3⁶ are 65537 and 1492993, both already on the board. Every other deep prime needs a ×5 or ×17 clock lift

Folder: `twobit10board_485/` (`scripts/`, `raw/`, this file). This is the two-bit weight-10 board at the fixed-i state period L = 124,416 = 2⁹·3⁵. 454 said the split sieve kills mostly through forced lifts, not by *reading* the free exponent t, because L has already swallowed most of every board prime's 3-clock. To read t again you need primes whose 3-clock has 2¹⁰ or more, while the 2-clock still divides the global clock 2⁹·3⁶.

**Read-only deps used:** `twobit10split_454/` (board and t-periods), `twobit8inhom_455/` (the ×5 lift audit), `twobit8_389/` (the original prime-hunt idea; the hunter here is new), `reposync411/`, `harness294/`. Nothing outside `twobit10board_485/` was written.

| file | what it does |
|---|---|
| `scripts/hunt485.c` | Scans **every** p ≡ 1 mod 1024 below P_max. It keeps p with 2^(2⁹·3⁶·85) ≡ 1, runs deterministic Miller–Rabin, then reports ord_p(2), ord_p(3), v₂(ord_p(3)) and the t-period ord_p(3)/gcd(ord_p(3), 124416). 4 threads; P_max = 10¹² in 32 s. |
| `scripts/verify485.py` | `raw/verify.txt` (5/5). It recomputes every order independently and rescans below 10⁸ in pure Python. |

**Raw:** `P0_hunt_1e12.txt` (all 45 primes that pass the 2-clock test), `P0_hunt_time.txt`, `verify.txt`, `harness.txt`, `namescan.txt`.

---

## P0: the hunt (COMPUTER-ASSISTED, exhaustive below 10¹²)

There's no clever sieve here, just a complete one. 2¹⁰ | ord_p(3) forces p ≡ 1 mod 1024, so the scan visits all 9.8·10⁸ such p below 10¹². The 2-clock condition is one modular power: 2^N ≡ 1 mod p with N = 2⁹·3⁶·5·17, which covers all four clock options at once. 45 primes pass. Sorted by what they need:

| 2-clock divides | primes with 2¹⁰ ∣ ord_p(3) ("deep") | t-period at L = 124,416 |
|---|---|---|
| **2⁹·3⁶ (no lift)** | **65537, 1492993 (and nothing else below 10¹²)** | 128, 6 |
| 2⁹·3⁶·5 | 286721, 921601, 16588801 | 80, 50, 200 |
| 2⁹·3⁶·17 | 350318593, 2439069697, 51251484673 | 2,924; 264,656; 1,853,714 |
| 2⁹·3⁶·85 | 87041, 14100481, 23447531521, 171727482881 | 170, 170, 1,272,110, 335,405,240 |

So **the pure-clock deep board below 10¹² is exactly the two primes 454 already had.** That's why 454's board couldn't read t past 128 or 6. It isn't a search gap. There is nothing else there.

Every genuinely new t-reader needs the global 2-clock lifted by 5 or 17. 455 tried a ×5 lift, and its engine didn't finish a single i = 7 state inside the cap. The ×17 primes have huge t-periods (264,656 and up), so they'd read t almost injectively, but only after a ×17 lift of every clock in the state machine.

**Bonus (COMPUTER-ASSISTED):** the shallow primes also land in `raw/P0_hunt_1e12.txt` with their t-periods. For example, 783361 (t-period 85) and 71285761 (t-period 7,735) need the ×85 lift too.

## E1/E2: the C sorted-merge 4-/5-copy MITM (NOT RUN, OPEN)

The queue asked for a new C join (`mitm485.c`) to replace numpy's 6·10⁷-row cap. It would run on weight 8 at fixed i = 6, 7, 8 and weight 10 at fixed i = 2, 3, 4, 6, 7, 8, 9, with planted 5-copy controls. I didn't build it this session. Two reasons:

1. **P0 changes what it can achieve.** With the pure-clock board fixed at {257, 65537, 1459, 2917, 746497, 5038849, 139969, 18433, 1492993}, a bigger MITM only *enumerates* more ≥ 4-copy splits against lenses that can't see t (periods 1–128). It would mostly confirm survivors. The kills need the ×5/×17 primes, and those need the lifted state machine first.
2. **Budget.** A correct port of 389's split sieve into C with streaming radix buckets is a full build of its own. It has to be done carefully, with bit-for-bit regression against 454's ≤ 4-copy ledger, and that wasn't possible alongside the rest of the campaign.

## Status ledger

| claim | tag |
|---|---|
| Below 10¹², primes with 2¹⁰ ∣ ord_p(3) and ord_p(2) ∣ 2⁹·3⁶ are exactly 65537 and 1492993 | COMPUTER-ASSISTED (exhaustive; orders rechecked independently) |
| New deep primes below 10¹² all need a ×5, ×17 or ×85 clock lift (10 primes, listed) | COMPUTER-ASSISTED |
| Weight 8 fixed i = 6, 7, 8 and weight 10 fixed i = 2..9 strips | OPEN (MITM not run) |

## Next welds

1. **Lift by 17, not 5.** 2439069697 has t-period 264,656 at L = 124,416. One lens like that reads t almost completely. If the state machine can be lifted by 17 once, a single such lens could replace a whole board.
2. **Then build the C join**, with the lifted board compiled in, regressed against 454's ≤ 4-copy ledger.

---

# Build 486: the 480 wheel and the 97 · 414721 · 23041 weld kill all of six-bit stage A, and the a = 0 branch closes completely

**Folder:** `sixbit480_486/`. **Read-only deps:** `sixbitw3_457/` (the 107-cell scout, census, pins), `multibit425/` (the 480 lift, the 97 · 414721 refinement, 23041), `reach65537_456/` (ring reach), `reposync411/`, `harness294/`.

**Scripts:**
- `scripts/sieve486.c`: the welded sieve, one engine for two or three trits and one to five free powers of 2. It runs:
  - each lock alone;
  - the joint clock-32 lock as a meet in the middle on **multisets**;
  - the lift to clock 160 (41) and clock 480 (193);
  - the 27^W cell lift tested at 97 and 414721;
  - the 5^W cell lift tested at 23041.

  It has single, plant and batch modes.
- `scripts/drive486.py`: big-int front end and the four stage A plants.
- `scripts/refine486.py`: greedy prime refiner for whatever states get through 23041.
- `scripts/a0branch486.py`: the whole a = 0 branch, with stages A–D sieved and stage E enumerated.
- `scripts/ghost486.py`: kills the 2-adic ghosts of a genuine solution with deep-2 primes.
- `scripts/stageB486.py`: a ≥ 1, stage B, all 17 slices.
- `scripts/verify486.py`

**Raw:**
- `E1_stageA_step512.txt`, `E1_stageA_step128.txt`, `E1_stageA_full.txt`, `E1_stageA_refine.txt`
- `CTRL_plants_stageA.txt`
- `E2_a0_branch.txt`, `E2_a0_ghosts.txt`
- `E3_stageB_g5_timing.txt`, `E3_stageB.txt`
- `verify.txt`, `harness.txt`, `namescan.txt`

## Short version

The equation is still

  1 + 2^g + 2^h + 2^i + 2^j + 2^k = 3^a + 3^b + 3^c,

which describes a number with six 1-bits and exactly three 1-trits. Build 457 left it with a census of 22 hits, four pins, and a stage A scout that kept **107** of 1,064,960 sampled cells alive. It priced the full stage A at **12 hours**. This build welds the rest of the old engine onto five free terms. Here is what came out:

- **All 107 scout cells die (COMPUTER-ASSISTED).**
  - Lifting to the 480 wheel keeps 90 of them.
  - 97 · 414721 keeps 7.
  - 23041 keeps **0**.
  - The 4× sample (STEP 128, 4,210,688 cells) goes the same way: 421 → 358 → 29 → **0**.
- **The FULL stage A dies, in 158 s instead of 12 h (COMPUTER-ASSISTED).** The ledger:
  - 536,887,296 cells;
  - 228,596,644 past 65537;
  - **33,056** joint;
  - 25,998 at clock 480;
  - **1,572** after 97 · 414721;
  - **3** after 23041. That is one triple seen from its three cells.
  - The prime **241** kills that triple.

  **So for a ≥ 1, every solution has g ≤ 17.**
- **The a = 0 branch is CLOSED completely (COMPUTER-ASSISTED).** Its solutions are exactly the six census values **739, 811, 2191, 2215, 8749 and 4,785,157**, and there is no other a = 0 solution anywhere in ℕ⁸.
  - The proof needed one new trick. The genuine 4,785,157 leaves a **2-adic ghost** in three slices, and no clock-480 prime can see it.
  - Four primes ≡ 1 mod 2²¹, whose 3-clocks carry a 2²¹ or 2²² factor, kill all 384 ghost states.
- **Stage B (a ≥ 1, g ≤ 17, four free bits ≥ 18): also dead (COMPUTER-ASSISTED).** All 17 slices g = 1…17 are swept, 536 M cells each (2.1 G for g ∈ {1, 2}, where the odd-cell pin does not apply), in 21 min total. One stubborn triple in slice g = 10 got through 23041 and needed five more primes (241, 57601, 4801, 55201, 25601). **So for a ≥ 1, every solution now has g ≤ 17 and h ≤ 17.****
- The speed came from **meeting in the middle on multisets**, not on ordered tuples. 457's scout probed 32,768 ordered left halves per cell. This build probes 528 sorted pairs against a hash of 5,984 sorted triples, which is 62× fewer probes for the same completeness.

## E1: welding the 480 wheel and the three refinement primes onto five free terms

### What gets welded, and why each piece costs what it costs

A cell is an odd pair {a ≤ b} mod 2¹⁶, and the 2-adic log mod 2¹⁸ forces c mod 2¹⁶. It is exactly 457's cell. Each later stage reads the same exponents through a different window:

| stage | prime(s) | 2-clock | 3-clock | what has to lift |
|---|---|---|---|---|
| alone | 65537, 257, 5, 17, 41, 193 | 32, 16, 4, 8, 20, 96 | 2¹⁶, 2⁸, 4, 16, 8, 16 | nothing |
| joint 32 | M = 5 · 17 · 257 · 65537 | 32 | 2¹⁶ | nothing; the 5-multiset mod 32 is found by meet in the middle |
| wheel 160 | 41 | 20 | 8 | each free exponent × 5, so 5⁵ = 3,125 per multiset |
| wheel 480 | 193 | 96 | 16 | each free exponent × 3, so 3⁵ = 243 |
| 97 · 414721 | 97, 414721 | 48, 160 | 48, 2⁹ · 27 | **cell** × 27³ = 19,683; the tuple mod 480 is already enough |
| 23041 | 23041 | 480 | 2⁸ · 45 | cell × 5³ = 125 more |

Here is how the arithmetic goes, and why five free terms are harder than four:
- At the wheel, each lift multiplies the tuple count by 3,125 · 243 ≈ 7.6·10⁵, while the two new primes only divide it by 41 · 193 = 7,913. **So the wheel grows the tuple list about 96×.** I measured 1.5 multisets per joint cell becoming about 150 tuples mod 480 per cell.
- The cell lift is where the kill happens. It has 19,683 lifts, each one tested against about 150 tuples, through a ring of size 97 · 414721 ≈ 4.0·10⁷. That gives 19,683 · 150 / 4.0·10⁷ ≈ **0.07 surviving pairs per cell**. The measurement was 1,572 / 25,998 = **0.060**.
- Then 23041 costs 125 lifts against a ring of 23,041, about 0.0054 per pair. The measurement was 3 / 1,881 = 0.0016.

### The scout cells (MEASURED, then COMPUTER-ASSISTED for the sample)

| sample | cells | killed by 65537 | joint 32 | at 480 | after 97 · 414721 | after 23041 |
|---|---|---|---|---|---|---|
| STEP 4096 (457 regression) | 147,456 | 84,880 | **18** | 11 | 0 | 0 |
| STEP 512 (457's 107) | 1,064,960 | 611,752 | **107** | 90 | 7 | **0** |
| STEP 128 (4× sample) | 4,210,688 | 2,417,840 | 421 | 358 | 29 | **0** |
| **full** | **536,887,296** | 308,290,652 | **33,056** | 25,998 | **1,572** | **3** |

The first two rows reproduce 457's archived counts exactly: 84,880 and 611,752 kills, and 18 and 107 joint cells. The 4× sample is 4,210,688 cells, not the 4,259,840 in the queue. With a = 1 + 256t and b ≥ a there are only that many; the queue's number was 4 × 1,064,960, which ignores the triangle.

457 forecast about **54,000** joint survivors for the full stage. The real count is **33,056**. The forecast overshot because the sampled a values (a ≡ 1 mod 1024) sit on the long side of the triangle (b ≥ a). The rate per cell drifts down as a grows.

### The last triple, and prime 241

The three final states are one triple seen from its three cells:

  (a, b, c) ≡ (1450811, 2569793, 3506193) mod 135 · 2¹⁶ = 8,847,360, with free exponents ≡ (45, 154, 233, 303, 444) mod 480.

It passes nine primes. The greedy refiner then picks **241** (2-clock 24, 3-clock 120). Both clocks already divide the known moduli, so nothing needs to lift, and the residues disagree. The triple dies with growth 0.004. `verify486.py` checks this mod 241 again in plain Python.

> **Stage A theorem (COMPUTER-ASSISTED).** If a ≥ 1, then g ≤ 17. No solution has all five free bits ≥ 18.

### Plants and controls

- **4/4 planted five-free-exponent solutions** survive every stage, from the stage-1 locks through 23041, with their own state in the final list (`raw/CTRL_plants_stageA.txt`). The plants span:
  - small ones, such as 3⁵ + 3⁴¹ + 3⁹⁷ − E = 2¹⁸ + 2²⁵ + 2⁷⁰ + 2⁷³ + 2¹⁰¹;
  - huge ones, such as 3¹³¹⁰⁷⁵ + 3⁷ + 3⁹ − E with free exponents up to 77,776 (E has 207,749 bits);
  - both parity patterns (odd count 0 and 3).

  So the weld does not murder real solutions.
- **Lethal control:** plant 4 with E nudged by 2²⁰⁰, in the same cell, dies at the joint lock.
- **Independent pipeline:** `verify486.py` rebuilds the following in plain Python with no C:
  - the multiset meet in the middle;
  - the 160 and 480 lifts;
  - the 27³ refinement at 97 and 414721.

  It gets the same tuple counts (74, 85, 170 …) and the same surviving pair counts on all 7 STEP 512 cells that reach the refinement.

### Why meeting on multisets is fine

Every multiset of five exponents mod 32, once sorted, splits as (its two smallest) + (its three largest). So "some sorted pair plus some sorted triple hits ρ mod M" is implied by any solution. The search is complete, and dedupe after sorting removes double finds. The engine reproduces 457's ordered-tuple counts to the cell (18 and 107), and it does so with 528 probes per cell in place of 32,768.

## E2: the a = 0 branch, closed all the way down

With a = 0, subtract 1 from both sides. That leaves five bits against two trits:

  2^g + 2^h + 2^i + 2^j + 2^k = 3^b + 3^c,  1 ≤ b < c.

**Pins (PROVED):**
- g ∈ {1, 2}. The 2-part of 3^b(1 + 3^(c−b)) is 2 when c − b is even and 4 when it is odd.
- mod 3: each 2^x is ±1, and the right side is 0. Five ±1's summing to 0 mod 3 need #even − #odd = ±3, so **the odd count among all five exponents is 1 or 4.**

**The threshold choice.** The genuine 4,785,157 has bits at 19 and 22. A threshold of 18 would put it inside a sieved stage, where no congruence can ever kill it. So the threshold is **T = 24**:
- the free bits are ≥ 24;
- the 2-adic log runs mod 2²⁴;
- the cells are b mod 2²², about 4.2 million per slice.

| stage | free bits | slices | cells | joint 32 | states after 23041 | wall |
|---|---|---|---|---|---|---|
| A: h ≥ 24 | 4 | 2 | 8.4 M | 0 | 0 | 0.9 s |
| B: h ≤ 23 < i | 3 | 43 | 180 M | 0 | 0 | 3.0 s |
| C: i ≤ 23 < j | 2 | 441 | 1.85 G | 256 | **128** | 26 s |
| D: j ≤ 23 < k | 1 | 1,715 | 7.19 G | 256 | **256** | 113 s |
| E: k ≤ 23 | 0 | exact enumeration of 13,300 numbers | — | — | **6 hits** | instant |

Stage E finds exactly 457's six a = 0 hits: 739, 811, 2191, 2215, 8749 and 4,785,157.

### The ghost of 4,785,157

Every one of the 384 states that got through 23041 sits in one of three slices:
- (2, 10, 16) with two free bits;
- (2, 10, 16, 19) with one free bit;
- (2, 10, 16, 22) with one free bit.

Those are exactly the slices that **contain the genuine solution** 2² + 2¹⁰ + 2¹⁶ + 2¹⁹ + 2²² = 3⁷ + 3¹⁴.

Here is the mechanism, built by hand. In slice (2, 10, 16), the sieve asks for free bits ≥ 24, so it forces c from 3^c ≡ E − 3⁷ (mod 2²⁴), where E = 2² + 2¹⁰ + 2¹⁶. The genuine c = 14 satisfies 3¹⁴ = E − 3⁷ + 2¹⁹ + 2²². So the forced γ agrees with 14 up to the 2¹⁹ error: **γ ≡ 14 mod 2¹⁷**.

Every lock we own reads c through a 3-clock whose 2-part is at most 2¹⁶:
- 65537 reads 2¹⁶;
- 414721 reads 2⁹;
- 23041 reads 2⁸.

So each lock sees γ and 14 as **the same exponent**. Meanwhile the free exponents 19 + 480t and 22 + 480u match the genuine 19 and 22 on every clock-480 prime. The ghost passes everything because, through those windows, it *is* the real solution. More primes of the same kind can never kill it.

The fix is a prime whose 3-clock carries **more 2-power than the ghost agrees to**. Primes p ≡ 1 mod 2²¹ with 2²¹ | ord_p(3) qualify. The search gave 1,137 such primes with p < 2²¹ · 20,000. I took the four cheapest by lift cost:

| prime | 3-clock | 2-clock | cell lift | tuple lift |
|---|---|---|---|---|
| 377,487,361 = 180 · 2²¹ + 1 | 2²¹ · 9 | 2²⁰ · 15 | 1 | 32,768 |
| 754,974,721 | 2²¹ · 90 | 2²¹ · 90 | 1 | ×12 more |
| 155,189,249 | 2²² | 2¹⁹ · 37 | 1 | ×37 |
| 230,686,721 | 2²² · 5 | 2²¹ · 55 | 1 | ×11 |

- 377,487,361 alone kills all 256 one-free-bit ghosts. It also kills 12 of the 128 two-free-bit ghosts; the other 116 have 32,768² / 3.8·10⁸ ≈ 2.8 random survivors each, as expected.
- The next three primes finish the job. **384/384 ghost states are dead** (`raw/E2_a0_ghosts.txt`, 5 s).

> **a = 0 theorem (COMPUTER-ASSISTED).** The only solutions of 1 + (five powers of 2) = 1 + 3^b + 3^c with 1 ≤ b < c are the six census values 739, 811, 2191, 2215, 8749 and 4,785,157.

- **Plants for the two-trit engine:** 2/2 planted four-free-exponent solutions at T = 24 survive with their own state.

## E3: a ≥ 1, stage B

Stage B fixes g ≤ 17, so E = 1 + 2^g, and lets the four free bits h < i < j < k all sit at ≥ 18. The mod 3 pin says that the free odd count n satisfies n + (g mod 2) ∈ {0, 3}. That gives mask {2} for odd g and {0, 3} for even g. For g ≥ 3 the mod 8 pin still forces a, b and c odd, so the cells are the same 536,887,296 odd pairs. For g ∈ {1, 2} the pin does not apply, and the cells are all 2,147,516,416 pairs.

| g | joint 32 | at 480 | after 97 · 414721 | after 23041 |
|---|---|---|---|---|
| 1 | 4,710 | 1,563 | 24 | 0 |
| 2 | 14,487 | 5,142 | 78 | 0 |
| 3–9, 11–17 (14 slices) | 3,240 – 7,634 each | 1,253 – 3,128 | 0 – 45 | 0 |
| **10** | 4,856 | 1,787 | 15 | **3** (one triple) |

The g = 10 triple is (1175041, 7395851, 8156161) mod 8,847,360, with free exponents (12, 13, 15, 17) mod 480. It is a sticky one: it also passes 241, 57601, 4801 and 55201, which are four primes that each had a better than 99% chance to kill it. **25601** (3-clock 25,600, which divides 8,847,360 times 5) finally kills it, with no lift at all (`raw/E3_stageB_refine_g10.txt`). The verifier confirms in plain Python that the triple really does survive 241. The extra primes were needed; this is not a bookkeeping slip.

Wall time: 989 s for g = 3…17 and 255 s for g ∈ {1, 2}.

> **Stage B theorem (COMPUTER-ASSISTED).** If a ≥ 1, then h ≤ 17. Together with stage A: the two lowest free bits g and h are both ≤ 17.

## What is still open, and its price

For a ≥ 1, solutions now need g < h ≤ 17. The remaining slices are:
- **stage C:** g < h ≤ 17, with three free bits ≥ 18. There are 136 slices, at roughly 40 s each, so about 1.5 h on 4 threads.
- **stages D and E:** two free bits and one free bit. There are 680 and 2,380 slices, each cheap, roughly 1 h together.
- **The ghost of 533,637** = 1 + 2² + 2⁷ + 2¹⁰ + 2¹³ + 2¹⁹ = 3² + 3⁷ + 3¹². It sits in slice (2, 7, 10, 13) with one free bit at 19, which is above the threshold of 18. Exactly as in the a = 0 branch, that slice will leave a ghost that agrees with c = 12 mod 2¹⁷. The deep-2 primes above (2¹⁸ | 3-clock is enough here) are the weapon, and `ghost486.py` already does it for one or two free bits.

So **six-bit weight 3 is now two stage-sweeps plus one ghost kill away from closed**, at a price of roughly 2.5 core-hours. That is the next build's job, not this one's.

## Claim ledger

| claim | tag |
|---|---|
| 457's scout counts reproduced exactly (18 and 107 joint cells, 84,880 and 611,752 kills) | COMPUTER-ASSISTED |
| All 107 scout cells and all 421 STEP-128 cells die after 480 + 97 · 414721 + 23041 | COMPUTER-ASSISTED |
| Full stage A: 536,887,296 → 33,056 → 1,572 → 3 → 0 (241); so a ≥ 1 forces g ≤ 17 | COMPUTER-ASSISTED |
| Multiset meet in the middle is complete; 62× fewer probes | PROVED (split argument) + MEASURED |
| a = 0 pins: g ∈ {1, 2}, odd count ∈ {1, 4} | PROVED |
| a = 0 branch closed: exactly 6 solutions in ℕ⁸ | COMPUTER-ASSISTED |
| Ghost mechanism: γ ≡ genuine c mod 2^(low free bit − 2), invisible to any lock with 3-clock 2-part ≤ that | PROVED (2-adic argument) + MEASURED (384 states, 3 slices) |
| 4/4 five-free plants and 2/2 four-free plants survive; lethal nudge dies | COMPUTER-ASSISTED |
| Expected 0.07 pairs per cell at 97 · 414721; 0.060 measured | HEURISTIC + MEASURED |
| Stage B: all 17 slices dead (one g = 10 triple needs 5 more primes, last 25601), so a ≥ 1 forces h ≤ 17 | COMPUTER-ASSISTED |
| a ≥ 1 stages C–E and the 533,637 ghost; six-bit weight 3 closed across ℕ⁹ | OPEN (priced about 2.5 core-hours) |

## Gates

| gate | result |
|---|---|
| `verify486.py` | 18/18 PASS (`raw/verify.txt`) |
| `harness294` selftest | see `raw/harness.txt` |
| namescan on this file | see `raw/namescan.txt` |
| writes outside `sixbit480_486/` | none (scratch binaries in `/tmp`) |

---

# Build 487: the 1,761 and 8,193 polynomials hold for every even n (proved with a carry machine), and the 641 lock cuts the join by 69×

**Folder:** `nafpoly487/`. **Read-only deps:** `reach65537_456/` (the fitted polynomials, the join code, the plants), `multibit425/`, `reposync411/`, `harness294/`.

**Scripts:**
- `scripts/reachauto487.py`: builds the carry automaton, determinises and minimises it, and gives exact path counts.
- `scripts/proof487.py`: turns every 456 polynomial with r ≤ 5 into an all-n statement.
- `scripts/cluster487.py`: the flip-chain hand model for R₃,₁.
- `scripts/jsets487.py`: clock-64 reach sets mod 641, mod 6700417, and jointly.
- `scripts/join487.c`: 456's inside join with the 641 and 6700417 lenses welded on.
- `scripts/verify487.py`

**Raw:**
- `P0_proof_r5.txt` and `.json`
- `P0_cluster_r3.txt`
- `E2_jsets.txt`, `E2_J3_residues.txt`
- `E2_join_K12.txt`, `E2_join_K14.txt`, `E2_plant1_K10.txt`, `E2_plant2_K12.txt`
- `verify.txt`, `harness.txt`, `namescan.txt`

## Short version

- **PROVED (computer-assisted, exact integers, every even n):**
  - R₃,₁(n) = 1 + n(n² − 2n − 4)/2 for every even n ≥ 8. That gives **1,761** at n = 16.
  - R₄,mod3(n) = 1 + n(5n³ − 32n² − 32n + 512)/24 for every even n ≥ 8. That gives **8,193** at n = 16.
  - Both starting points are sharp: at n = 6 the true counts are 63 and 65, while the polynomials give 61 and 63.
- **Bonus:** every one of 456's **30 masked-reach polynomials with r ≤ 5** is proved for all even n from its start. That includes **27,905**, the r = 5 lock 486 just used to kill six-bit stage A. Several rows turn out to hold from n = 2 or 4, earlier than 456 could check.
- **How:** "is v a sum of r powers of 2 mod 2ⁿ + 1 with this many odd exponents?" is answered by a **finite machine reading v's binary digits two at a time**, with the carries as its state.
  - Finite machine means the count obeys a fixed linear recurrence in n.
  - A recurrence of known order that matches a polynomial on that many consecutive n matches it **forever**.
  - The machines are small: 63 states for R₃,₁ and 165 for R₄,mod3.
- **The hand picture (flip chains):** for R₃,₁, the weight-3 residues that one odd exponent can reach are exactly those whose three-term **flip class** contains a one-odd shape. The flip is 2^x + 2^(x+1) ⇄ 2^(x+2) − 2^x. The count is n(n² − 6n + 4)/2, which matches the exact count at every even n from 8 to 30. One flip can set up the next one, which is the chain. Leaving out the chained flips loses exactly n patterns.
- **E2, the 641 lock (MEASURED):**
  - Alone, 641 is an open door: three one-odd powers reach **all 641 residues**.
  - **Jointly with 65537** (one clock-64 wheel feeding both locks), it keeps 16,384 of 42 million residues, a **68.9× cut**.
  - Adding 6700417 (the other factor of 2³² + 1) makes the cut **4.6·10⁸×**.
  - In the real join, the counts go:
    - K = 12: 230,815,080 → **3,362,414** → **0**;
    - K = 14: 14,771,998,052 → **214,426,198** → **48**.
  - 456's K = 16 forecast of 9.5·10¹¹ candidates drops to **about 1.4·10¹⁰** with 641, and to **about 2–3·10³** with 6700417 as well.

## P0 + E1: the proof

### Folding (from 456, kept)

Mod F = 2ⁿ + 1 with n even, 2^(x+n) = −2^x. So a term 2^x is a **signed** power at position x mod n. Its parity is the parity of that position, because n is even. An r-term sum with o odd exponents is a signed-digit word on n cells: the total count of terms is r, and the terms on odd cells number o.

### The carry lemma (PROVED)

> For integers d₀, …, d_{n−1}: Σ dᵢ2ⁱ ≡ 0 (mod 2ⁿ + 1) **iff** there are integers c₀, …, c_{n−1} with d₀ = 2c₀ + c_{n−1} and dᵢ = 2cᵢ − c_{i−1} for i ≥ 1.

**If.** Plug in and telescope:

  Σ dᵢ2ⁱ = Σ cᵢ2^(i+1) − Σ_{i≥1} c_{i−1}2ⁱ + c_{n−1} = c_{n−1}(2ⁿ + 1).

**Only if.** Say Σ dᵢ2ⁱ = k(2ⁿ + 1). Put Sᵢ = Σ_{j≤i} dⱼ2ʲ − k. Then S_{n−1} = k·2ⁿ, so Sᵢ = S_{n−1} − Σ_{j>i} dⱼ2ʲ is divisible by 2^(i+1). Set cᵢ = Sᵢ / 2^(i+1). Then:
- dᵢ2ⁱ = Sᵢ − S_{i−1} gives dᵢ = 2cᵢ − c_{i−1};
- S₀ = d₀ − k gives d₀ = 2c₀ + k;
- c_{n−1} = k.

It is a carry ring with a twist where it closes: the carry leaves position n − 1 and re-enters position 0 with its sign flipped.

**Bounds.** Take dᵢ = (plus terms at i) − (minus terms at i) − bᵢ, where b is the n-bit binary word of the target v ∈ [0, 2ⁿ). Then:
- |dᵢ| ≤ r + 1;
- |k| ≤ r, because |Σ dᵢ2ⁱ| < (r + 1)·2ⁿ;
- cᵢ = (dᵢ + c_{i−1})/2 never leaves [−(r + 1), r + 1].

### The machine

"v is reachable" holds iff some choice of terms and carries closes the ring. Read v's bits two at a time, as an even cell then an odd cell, so the parity is built into the step. The state is (k, carry, terms used so far, odd terms used so far):
- start at carry −k;
- accept when the carry returns to k, exactly r terms are used, and the odd count is allowed by the mask.

All of these are bounded, so this is a **finite nondeterministic machine**.
- Determinise it: 967 subset states for r = 3, 3,758 for r = 4 and 12,481 for r = 5.
- Drop states that can never accept, then minimise. **R₃,₁ needs 63 states and R₄,mod3 needs 165.**

Each residue in [0, 2ⁿ) has exactly one n-bit word, so the count of reachable residues equals the count of accepted words, plus one for the residue 2ⁿ ≡ −1. Negation keeps every mask, so −1 is reachable exactly when 1 is. The machine checks 1's word, and that indicator is eventually constant.

### From the machine to all n (PROVED, computer-assisted)

The accepted-word count is A(m) = s·Mᵐ·acc, where n = 2m and M is the K × K transition count matrix.
- Every M satisfies its own characteristic polynomial, so A obeys a linear recurrence of order K that holds from m = 0.
- A polynomial of degree r in n obeys (x − 1)^(r+1).
- So the difference D(m) = A(m) − (P(2m) − 1) obeys a recurrence of order K + r + 1 with leading coefficient 1.
- If D vanishes on K + r + 1 consecutive m ≥ m₀, the recurrence carries the zero forward forever.

The script computes A(m) exactly with Python integers past that window.

| (r, mask) | minimal states K | window needed | **proved for all even n ≥** | 456 checked from | value at n = 16 |
|---|---|---|---|---|---|
| (3, one odd), R₃,₁ | 63 | 67 | **8** | 8 | **1,761** |
| (3, mod-3 pin: o = 2) | 69 | 73 | 8 | 8 | 1,761 |
| (4, mod-3 pin: o ∈ {1, 4}), R₄,mod3 | 165 | 170 | **8** | 8 | **8,193** |
| (4, any o) | 39 | 44 | 6 | 6 | 13,825 |
| (5, mod-3 pin: o ∈ {0, 3}), the **27,905** of 486 | 453 | 459 | 12 | 12 | 27,905 |
| all 30 rows with r ≤ 5 | 6 – 453 | — | each from its start (2 to 12) | — | `raw/P0_proof_r5.txt` |

**ALL PROVED: True.** No start is later than 456's check point, and several are earlier. For example, (2, o = 1) gives n² + 1 for every even n ≥ 2.

**A labelling note.** For 456's "mod3" mask, the pin comes from 1 + (r − o) − o ≡ 0 (mod 3), so o ≡ 2(r + 1) mod 3. That gives:
- r = 2: o = 0;
- r = 3: o = 2, which has the same count as o = 1 by doubling, the **1,761**;
- r = 4: o ∈ {1, 4}, the **8,193**;
- r = 5: o ∈ {0, 3}, the 457/486 mask.

I first coded "o ≡ 1 mod 3" for every r. The r = 2 row then failed the proof, because the label had meant something else all along. The machine caught it.

**Independent cross-checks (`verify487.py`, 15/15):**
- The carry lemma is tested both ways on 3,000 random vectors.
- The machine counts equal brute-force reach in 103 (r, mask, n) cases.
- A fresh machine is re-proved for both headline rows inside the verifier.

### The hand picture: flip chains (COMPUTER-ASSISTED for n ≤ 30)

Why is it n(n² − 2n − 4)/2? Split by the minimal signed weight w of the residue. Each residue has one cyclic non-adjacent signed form; 456 counted those, and they total exactly F.
- w = 0: 1 (0 = 2^x + 2^x + 2^(x+1+n), with one odd).
- w = 1: all 2n.
- w = 2: all 2n(n − 3).
- **w = 3:** three terms means exactly the minimal shapes. These are tied together by one local move:

  2^x + 2^(x+1) ⇄ 2^(x+2) + 2^(x+n)   (that is, (+,+) adjacent ⇄ (−, ·, +) two apart)

  The left side has exactly one odd exponent. The right side has two of x's parity. So one flip moves o by ±1.

A weight-3 residue is reachable with exactly one odd exponent iff its **flip class** contains a one-odd shape. The count is **n(n² − 6n + 4)/2**, and 1 + 2n + 2n(n − 3) + n(n² − 6n + 4)/2 = R₃,₁(n). This matches at every even n from 8 to 30 (`raw/P0_cluster_r3.txt`).

The chains matter. Take 2¹ + 2³ − 2⁵. Flipping the (3, 5) pair gives 2¹ − 2³ − 2⁴, which has two odd exponents. That flip creates a new opposite-sign pair at (1, 3), and flipping it gives −2¹ − 2² − 2⁴, which has one odd exponent. A model that allows only one flip, straight from the non-adjacent form, comes up exactly **n short** at every n. The largest flip class has size 3, so chains are short, but they are real. The machine proof covers all of this without needing the hand classification to be complete.

## E2: the 641 lock inside the 3-bit weight 4 join

2³² + 1 = 641 · 6700417. Both primes have 2-clock **64**. So the exponents mod 64 drive 65537 (2-clock 32), 641 and 6700417 at once, and 2⁶⁴ ≡ 1 mod N₃ = (2¹⁶ + 1)(2³² + 1).

| set: three powers 2^x, x mod 64, exactly one odd | size | density |
|---|---|---|
| ordered-free multisets | 16,896 | — |
| mod 65537 alone | 1,761 | 2.69·10⁻² |
| mod 641 alone | **641 (all)** | 1 |
| mod 6700417 alone | 15,297 | 2.28·10⁻³ |
| **joint mod 65537 · 641** | 16,384 | 3.90·10⁻⁴, **68.9×** below 65537 alone |
| **joint mod 65537 · 641 · 6700417** | 16,400 | 5.83·10⁻¹¹, **4.6·10⁸×** below |

This is the same lesson as 457 and 486, in a new place. Alone, 641 can't say no to anything. But the wheel that has to satisfy 641 is the **same** wheel that has to satisfy 65537. So jointly the two locks share one key ring, and the 16,896 tuples can only cover a sliver of the 42-million-residue product ring.

**The join (`join487.c`).** It is 456's route B (each left pair probes the 1,761 offsets inside its 2-adic bucket), except that the right pairs in a bucket are counting-sorted by residue mod 65537. That way every 65537 candidate is actually visited and pushed through the next two lenses.

| K | after 65537 (456 regression) | after 641 | cut | after 6700417 | info-law forecast | wall |
|---|---|---|---|---|---|---|
| 10 | 3,614,104 ✓ | 52,596 | 68.7× | — | — | 0.2 s |
| 12 | 230,815,080 ✓ | **3,362,414** | 68.6× | **0** | 0.5 | 3.8 s |
| 14 | 14,771,998,052 ✓ | **214,426,198** | 68.9× | **48** | 32 | 123 s |
| 16 (forecast) | 9.5·10¹¹ | **≈ 1.4·10¹⁰** | 68.9× | **≈ 2–3·10³** | 2,060 | ≈ 35 min, but ≈ 24 GB at this table layout (not run) |

**Notes:**
- The 641 cut matches the density ratio to three digits. The lens behaves like an honest random filter.
- The 48 at K = 14 come as 24 mirrored pairs, (P, Q) and (Q, P), and sit 1.5× above the information-law estimate. They are small-number noise or mild correlation. They are not genuine solutions: free exponents ≥ 16 with a < 2¹⁴ would need exact equality, and these are only residue matches.
- **Controls:** both of 456's planted quadruples pass all three lenses:
  - (5, 8, 41, 100 | 12, 14, 17) at K = 10, where its free exponents clear T = 12;
  - (1001, 2, 3, 998 | 20, 33, 40) at K = 12.

  At K = 12, the first plant fails, correctly, because its free exponent 12 is below T = 14.

**What it buys.** The K = 16 rung of three-bit weight 4 used to promise about 10¹² candidates. Now it promises a few thousand, small enough for the 97 · 414721-style refinement to finish by hand-sized work. The block is memory: 2³⁰ pairs per side at 24 bytes each. Streaming the left side, plus 32-bit residues mod 641 and 6700417 in place of a 64-bit N₃ value, would bring it to about 10 GB. That is the next build's engineering.

## Claim ledger

| claim | tag |
|---|---|
| Carry lemma (negacyclic carry ring) and its bounds | PROVED |
| Reach machine accepts exactly the reachable residues | PROVED (from the lemma) + COMPUTER-ASSISTED cross-check (103 brute-force cases) |
| R₃,₁(n) = 1 + n(n² − 2n − 4)/2 for all even n ≥ 8; R₄,mod3(n) = 1 + n(5n³ − 32n² − 32n + 512)/24 for all even n ≥ 8 | **PROVED (computer-assisted, exact recurrence bound)** |
| All 30 r ≤ 5 rows of 456, including 27,905 | PROVED (computer-assisted) |
| Starts are sharp at n = 6 for both headline rows | COMPUTER-ASSISTED |
| Flip-chain model gives n(n² − 6n + 4)/2 weight-3 hits | COMPUTER-ASSISTED for n = 8…30 (the machine proof is the all-n one) |
| 641 saturated alone; joint 16,384 / 42,009,217; with 6700417, 16,400 / 2.8·10¹⁴ | COMPUTER-ASSISTED |
| Join cuts: 68.6× and 68.9×; 0 and 48 left at K = 12, 14 | MEASURED |
| K = 16 forecast ≈ 1.4·10¹⁰ (641) and ≈ 2–3·10³ (both) | HEURISTIC |
| r = 6 rows; K = 16 three-lens join | OPEN (r = 6 needs about 50k subset states; K = 16 needs the memory rework) |

## Gates

| gate | result |
|---|---|
| `verify487.py` | 15/15 PASS (`raw/verify.txt`) |
| `harness294` selftest | see `raw/harness.txt` |
| namescan | see `raw/namescan.txt` |
| writes outside `nafpoly487/` | none (scratch in `/tmp/v487`) |

---

# Build 488: the window half of the all-d overlap lemma is now a theorem, the period has a twin, and one piece of open ground is left

**Folder:** `alldoverlap488/`. **Read-only deps:** `overlap458/` (the slide lemma, its bases, the eigenvalue bracket, the chain), `allones426/`, `thetaridge403/`, `fibercancel339/`, `reposync411/`, `harness294/`.

**Scripts:**
- `scripts/window488.py`: Piece 1, the uniform window cap for all d.
- `scripts/translate488.py`: the third-period translates of the window.
- `scripts/period488.py`: the landscape of the whole period, for d = 2…8.
- `scripts/verify488.py`

**Raw:**
- `E1_window.txt` and `.json`
- `E2_translates.txt` and `.json`
- `E2_period.txt` and `.json`
- `verify.txt` (10/10), `harness.txt`, `namescan.txt`

## Short version

The target was T_{d+1}[exact d] ≤ λ₊^(d+1) for **every** d. That would drop the global rung-3a rate from 0.897791 to √(λ/4) ≈ 0.89276 for 100% of units. 458 said two pieces were missing. Here is where each one stands now.

- **Piece 1, the window: PROVED for every d ≥ 3 (computer-assisted, rigorous cells).** On θ ∈ [−1, 0]:

  F_{d+1}(θ; defect) ≤ **0.970415 · λ₊^(d+1)** for every d ≥ 7.

  For d = 3…6 there are individual constants, all < 1 (worst: 0.99716 at d = 3).

  The tool turned out to be simpler than projective contraction. One positive test function g with Lg ≤ λ₊g is enough. **Pushing an upper bound through a positive operator can only grow it by λ₊ per level.** So one finite check at d₁ = 7 bounds every deeper level at once.
- **Piece 2, the rest of the period: PARTLY PROVED, the rest OPEN.**
  - **The twin (PROVED):** F_{d+1}(−1 − θ + u·3^d) = F_{d+1}(θ). Every window value shows up again a third of the period away, in exactly the same shape. The sampled "outside" maximum ties the window maximum for that reason alone.
  - **The third-period translates of the window (PROVED, all d ≥ 7):** the cap is ≤ 0.970415 where one copy is unslid (that is the twin's neighbourhood) and ≤ **0.820941** where both copies slide.
  - **Everything else (MEASURED d = 2…8):** the fiber stays ≤ 0.868 of the window sup for d ≥ 4, and ≤ 0.934 at d = 2, 3.
  - **I don't have an all-d proof for the generic part of the period.** I can also show why the obvious tool can't give one: any test function that only remembers one trit of position fails, because the two weights can add up to 2√3 = 3.464 > λ.
- **The chain:**
  - **CONDITIONAL** on the generic part, the global rate drops to √(λ₊/4) = **0.8927645**.
  - Unconditionally nothing moves past 458's line: ℓ(β) ≤ 18 gives 0.892206 on 99.93% of units, and the deep tail still runs at 0.897791.
- **The honest target number.** The provable rate is √(λ₊/4) with λ₊ = 3.18811372, which is **0.89276449**, not 0.892762. The last digits belong to the true eigenvalue, which we can bracket but not equal. 458 flagged this too.

## Piece 1: the window cap

### The setting, rebuilt

- R_d = L^d 1, where L h(x) = a(x)h(x/3) + b(x)h((x − 2)/3), with a = |2cos(πx/3)| and b = |2cos(π(x − 2)/3)|.
- The one-trit defect fiber is F_{d+1}(θ; u) = a R_d(θ/3) + b R_d((θ − 2)/3 − u·3^(d−1)), with u ∈ {1, 2}.
- [−1, 0] maps into itself under both branches.

### The argument (each step PROVED)

1. **Test function.** g is the K = 128,000 piecewise-linear top eigenvector. Bounding Lg/g on every cell gives **Lg ≤ λ₊g with λ₊ = 3.188113720** (and Lg ≥ λ₋g with λ₋ = 3.188071549), matching 458's bracket.
2. **The push.** Put β_d = max over [−1, 0] of R_d/g. L has non-negative weights and keeps the window, so R_{d+1} = L R_d ≤ β_d·Lg ≤ λ₊β_d·g. Hence **β_{d+1} ≤ λ₊·β_d**. An upper bound shaped like g stays shaped like g, and its height grows by at most λ₊ per level.
3. **The slide (458).** For d ≥ d₀ and θ′ ∈ [−1, 0]: R_d(θ′ ± 3^(d−1)) ≤ c_{d₀}·R_d(θ′), with c₇ = 0.734974. The second copy's argument (θ − 2)/3 lies in [−1, −⅔], inside the window. A u-shift of −2·3^(d−1) is a +3^(d−1) shift mod 3^d.
4. **Assemble.** On the window, F_{d+1} ≤ a R_d(θ/3) + c·b R_d((θ − 2)/3) ≤ β_d·[a g(θ/3) + c b g((θ − 2)/3)] ≤ β_d·K_c, where K_c is the rigorous cell max.
5. **All d at once.** For d ≥ d₁ ≥ 7, sup over the window of F_{d+1} ≤ λ₊^(d+1)·κ*, where **κ* = β_{d₁}·K_c / λ₊^(d₁+1)**.

### The numbers (`raw/E1_window.txt`; β_d from 8,192 window cells with interval path products)

| d | β_d / λ₊^d | slide c | K_c / (λ₊ max g) | **κ*** |
|---|---|---|---|---|
| 2 | 1.122899 | 0.837212 | 0.919069 | 1.032 (no cap) |
| 3 | 1.118431 | 0.781408 | 0.891568 | **0.99716** |
| 4 | 1.117337 | 0.756016 | 0.879101 | 0.98225 |
| 5 | 1.117065 | 0.743916 | 0.873170 | 0.97539 |
| 6 | 1.116993 | 0.737960 | 0.870254 | 0.97207 |
| **7** | 1.116970 | 0.734974 | 0.868793 | **0.970415, valid for every d ≥ 7** |
| 13 | 1.116920 | 0.734974 | 0.868793 | 0.970372, valid for every d ≥ 13 |

> **Window theorem (computer-assisted, rigorous).** For every d ≥ 7 and θ ∈ [−1, 0], both defect classes satisfy F_{d+1}(θ) ≤ 0.970415·λ₊^(d+1). For d = 3…6 the same holds with the constants in the table.

It lines up with everything we've seen:
- The constant 0.9704 is 1.1170 × 0.8688: the ridge's overshoot over the eigenvalue, times the slid-eigenfunction ratio κ(c₇).
- 458's certified global caps at d = 16…18 sit at 0.9761–0.9766, measured against the rounded 3.18809. Against λ₊ that is about 0.9704. **The window theorem reproduces the caps to the third digit, for all d.**

**Lethal control:** set c = 1, which is the ridge itself, unslid. The same machine returns 1.117 > 1. It does not cap what it shouldn't.

**Why the oscillation-contraction idea wasn't needed.** I expected to need the log-ratio band of R_d/h to shrink. It does: β_d/λ₊^d creeps down 1.1229 → 1.1169. But the push in step 2 only needs the *upper* side, and any single finite d₁ seeds it. The contraction would only buy the fourth decimal.

## Piece 2: the whole period

### The twin (PROVED)

Two symmetries of the ridge, each checked by induction on the two-branch identity:
- reflection: R_d(−1 − y) = R_d(y), because a and b swap and the branches swap;
- period: R_d(y + 3^d) = R_d(y).

Together they give **F_{d+1}(−1 − θ + u·3^d; u) = F_{d+1}(θ; u)**:
- the a-copy becomes the b-copy, and vice versa;
- the slide −u·3^(d−1) gets absorbed by the +u·3^d.

The verifier checks this to 4·10⁻¹² on 3,000 random points.

This explains the sampled "outside" maximum, for example at θ = −81.535 for d = 4, u = 2. It is the window's twin and ties it exactly. It is not a new peak.

### The third-period translates (PROVED for all d ≥ 7, `raw/E2_translates.txt`)

For w ∈ [−1, 0] and k = ±1: F_{d+1}(w + k·3^d) = a(w)R_d(w/3 + k·3^(d−1)) + b(w)R_d((w − 2)/3 + (k − u)·3^(d−1)).
- The a-copy is always slid.
- The b-copy is slid unless k ≡ u mod 3.

| translate | copies slid | cap / λ₊^(d+1), all d ≥ 7 |
|---|---|---|
| u = 1, k = −1 and u = 2, k = +1 | both | **0.820941** |
| u = 1, k = +1 and u = 2, k = −1 (the twin's third) | one | 0.970415 |

So the whole set "window + 3^d ℤ" and its mirror are capped for every d.

### What's left: the generic part of the period (MEASURED, OPEN)

Here "off" means off the window, the twin, and margins of ¼ around the window and ¾ around the twin's peak.

| d | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| sup off / window, u = 1 | 0.934 | 0.890 | 0.868 | 0.856 | 0.850 | 0.847 | 0.846 |
| at θ | −9.5 | −27.5 | −81.5 | −243.5 | −729.5 | −2187.5 | −6561.5 |
| sup off / window, u = 2 | 0.780 | 0.797 | 0.820 | 0.832 | 0.838 | 0.841 | 0.842 |

For R_d itself, the off-window sup is 0.7319 of the window sup at every d ≥ 5. That is the third-period echo c₃ from 458. The defect's off-window peaks are at −3^d − ½ (u = 1) and +3^d − ½ (u = 2). Those are the *ridge's* third-period echoes. Both families converge toward about 0.844 and leave a margin of about 16%.

**Why I can't close it yet: the one-trit wall.** The natural attack is a test function G on the whole line with LG ≤ λ₊G. Suppose G only remembers x mod 3 (or any fixed window of trits) and treats the next trit as unknown. The condition then needs (a + b)·G_max ≤ λ₊·G at the worst phase. But a + b peaks at **2√3 = 3.464 > λ = 3.188**, at θ ≡ −½ mod 3, so no such G exists. The ridge only grows at λ, and not at 3.464, because a path cannot sit at the peak phase trit after trit: the children of −½ land on −⅙ and −⅚, where a + b is smaller. A proof has to track that correlation between consecutive trits. Concretely, it needs a test function on cells of x mod 3^k, for some k, whose transfer inequality closes below λ₊ for the far-from-window cells. Building it is the next step. Nothing measured suggests it fails: the margin is 16% at every d we have.

**Reformulation, for the next build.** Piece 2 is equivalent to the whole-line eigenfunction P of L (the extension of h off the window) being bounded by its window maximum, away from the window's lattice of translates and twins.

## The chain (CONDITIONAL)

- 458's caps already certify the global sup for d ≤ 18. The window theorem plus the translates cover every d ≥ 19 **on the window lattice**.
- **If** the generic part holds (T_{d+1}[exact d] ≤ λ₊^(d+1) for every d), then each depth group chains at λ₊. The cohort weights fall like (2/λ₊)^d, a convergent geometric sum. So the global rate is √(λ₊/4) = **0.8927645 per trit for 100% of primitive h**, down from 0.897791.
- **Unconditionally:** nothing changes past 458. That is 0.892206 for ℓ(β) ≤ 18 (99.93% of units), with the deep tail at 0.897791.

## Claim ledger

| claim | tag |
|---|---|
| Lg ≤ λ₊g, λ₊ = 3.188113720 (test function, cell-rigorous) | COMPUTER-ASSISTED |
| Push lemma β_{d+1} ≤ λ₊β_d | PROVED |
| **Window cap F_{d+1} ≤ 0.970415·λ₊^(d+1) on [−1, 0] for all d ≥ 7; d = 3…6 individually < 1** | **PROVED (computer-assisted, rigorous cells)** |
| d = 2 not covered by the window argument (κ* = 1.032; covered by 426's direct caps) | COMPUTER-ASSISTED |
| Twin symmetry F(−1 − θ + u3^d) = F(θ); R_d reflection and period | PROVED |
| Third-period translates capped (0.8209 both slid, 0.9704 one) for all d ≥ 7 | PROVED (computer-assisted) |
| Generic part of the period ≤ 0.868 of window sup (d = 4…8) | MEASURED |
| One-trit test functions cannot close piece 2 (2√3 > λ) | PROVED |
| Generic part for all d; global rate 0.8927645 for 100% of units | OPEN / CONDITIONAL |
| Provable target is √(λ₊/4) = 0.89276449, not the 0.892762 of the true λ | PROVED (arithmetic) |

## Gates

| gate | result |
|---|---|
| `verify488.py` | 10/10 PASS (`raw/verify.txt`) |
| `harness294` selftest | see `raw/harness.txt` |
| namescan | see `raw/namescan.txt` |
| writes outside `alldoverlap488/` | none (scratch in `/tmp/v488`) |

---

# Build 489: the whole high half in one FFT. ρ_k is now exact to k = 14, every ℓ¹ grouping still loses, and the eighth moment has room to spare

**Folder:** `highcoset489/`. **Read-only deps:** `kappasum459/` (the low-weight expansion, the conv bound), `growbundle427/`, `groupgram406/` (ρ_k for k ≤ 12, definitions), `reposync411/`, `harness294/`.

**Scripts:**
- `scripts/e1_489.py`: J as a multiplicative correlation on the unit group. It gives exact ρ_k, the RMS, L⁴, L⁶ and L⁸ averages, the spectral bound and the additive-shift bound, all for k = 3…14.
- `scripts/verify489.py`

**Raw:**
- `E1_spectrum.txt` and `.json`
- `verify.txt` (7/7), `harness.txt`, `namescan.txt`

## Short version

- **The trick.** F(x) = ∏_{s=2..k} |1 + e(x/3^s)|² · e(x/3^(k+1)) depends only on x mod 3^(k+1). So J(α) = Σ_{y∈S} F(αy), and the units mod 3^(k+1) form a cyclic group generated by 2. In log coordinates, **J is a correlation of the indicator of S with F**: one FFT of size 2·3^k gives J at *every* α, exactly. Nothing gets expanded, and the high half and the low half are handled together.
- **Exact ρ_k to k = 14 (COMPUTER-ASSISTED).**
  - It reproduces 406 at every k ≤ 12.
  - New values: **ρ₁₃ = 0.111216** and **ρ₁₄ = 0.086561**.
  - The steady fall continues: × 0.84 per k on average, 0.606 → 0.087 over 11 steps. k = 14 takes 13 s.
- **Every triangle-inequality grouping fails (PROVED bounds, but they grow).**
  - The full additive-shift bound keeps the |I| profile along all 4^(k−1) shifts, high half included. It is 459's conv bound extended to every factor. It runs 1.34 → **6.0**.
  - The multiplicative-spectral bound, (1/|U|) Σ_χ |Ŝ(χ)||F̂(χ)|, runs 2.26 → **18.4**.
  - So **no ℓ¹ regrouping of the shifts can prove ρ_k → 0**. The cancellation lives in the phases, between shifts, and any bound that takes absolute values per shift throws it away. That is the clean answer to "can J be written as a short convolution whose spectral peak is < 1": it can be written as one, and its peak is ≫ 1.
- **What the moments say (MEASURED, with one PROVED identity).**
  - **RMS:** |J| ≈ **2^(−(k−1)/2) · 6^(k−1)**, falling × 0.711 per k. That is the diagonal of Σ_α |J|², which is |S| times the exact identity Σ_x ∏ (4cos²)² = 3^k · 6^(k−1) (PROVED: a base-3 sum with digits in [−2, 2] can only vanish if every digit is 0).
  - **L⁴, L⁶, L⁸** fall × 0.730, 0.734 and **0.771** per k (k = 10 → 14).
  - **The route this opens:** max_α |J| ≤ (|U| · mean |J|^(2p))^(1/(2p)), and |U| = 2·3^k costs only 3^(1/(2p)) per k. So **proving mean |J|⁸ ≤ C·θ^(8k)·6^(8(k−1)) with any θ < 3^(−1/8) = 0.872 proves ρ_k → 0.** The data sits at 0.771, a 12% margin. For L⁴ the threshold is 0.760 against 0.730, too thin.
  - Rigorous numerical bounds from the moments at k = 14: 0.797 (p = 2), 0.288 (p = 3), **0.187** (p = 4). These are all above the exact 0.0866, as they must be.
- **E2 (the diagonal FL ≤ C₁φ^j via t-averaging): NOT RUN.** See the end for why, and what it would take.

## E1: one correlation instead of 4^(k−1) shifts

### Setting (406/427/459, unchanged)

- M = 3^(k+1).
- S_{A0} = {(A0 + 3t)⁻¹ mod M : t < 3^(k−1)}, with A0 ∈ {1, 2}.
- |G′_t|² = ∏_{s=2..k} |1 + e(αa_t/3^s)|².
- J(α) = Σ_t |G′_t|² e(αa_t/M).
- ρ_k = max over units α and A0 of |J| / 6^(k−1).

### The correlation (PROVED identity, exact FFT)

Write α = 2^i and y = 2^j. Then J(2^i) = Σ_j 1_S(2^j)·F(2^(i+j)), which is a cyclic correlation of length 2·3^k:

> J = IFFT( conj(FFT 1_S) · FFT F ).

This is the "coset grouping" the queue asked for, taken to its end. Every shift of every factor is grouped at once, because multiplying α by a unit is just a rotation in log coordinates.

### The table (`raw/E1_spectrum.txt`)

| k | ρ_k exact | 406 | RMS | L⁴ | L⁸ | moment bound p = 4 | additive-shift bound | spectral bound |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.606194 | 0.606 | 0.4276 | 0.4592 | 0.4968 | 0.818 | 1.344 | 2.263 |
| 6 | 0.347277 | 0.347 | 0.1539 | 0.1795 | 0.2163 | 0.538 | 1.991 | 4.013 |
| 9 | 0.205260 | 0.205 | 0.0557 | 0.0702 | 0.0970 | 0.364 | 2.971 | 6.945 |
| 12 | 0.119489 | 0.119 | 0.0201 | 0.0269 | 0.0422 | 0.239 | 4.513 | 12.48 |
| **13** | **0.111216** | — | 0.0143 | 0.0199 | 0.0338 | 0.220 | 5.206 | 14.99 |
| **14** | **0.086561** | — | 0.0102 | 0.0143 | 0.0251 | **0.187** | 6.005 | 18.38 |

The argmax α at k = 14 is 7,437,988 (A0 = 1). The zig-zag in ρ_k (0.164 → 0.158 → 0.119 → 0.111 → 0.087) follows h = ⌈(k+1)/2⌉, the same as in 459's even/odd rows.

### Why ℓ¹ grouping can't work, in one line

Both proved bounds are honest upper bounds, and both **grow** (additive × 1.2 per k, spectral × 1.24 per k). They are what you get by putting absolute values on each shift (or each character) and then summing. The true J is 70× smaller than the additive-shift bound at k = 14. So the cancellation is *between* shifts, not *within* them. 459 found the same thing for summation by parts in z, from the other side. The high half has now been tried with frequency grouping, with characters, and with differencing, and it loses all three ways in absolute value.

### The moment route (the yes-and)

- **The diagonal is exact.** In Σ_α |J(α)|² = Σ_{y,y′∈S} Σ_α F(αy)·conj F(αy′), the y = y′ terms give |S|·Σ_α |F(α)|². Over all x mod 3^k, Σ ∏_{s=2..k} (4cos²(πx/3^s))² = 3^k·6^(k−1) **exactly**. Expand each square as 6 + 4e + 4ē + e² + ē². The constant term needs Σ ε_s 3^(k−s) ≡ 0 with every ε_s ∈ [−2, 2]. The lowest non-zero digit can never be divisible by 3, so only the all-zero choice survives. That's why the RMS sits at about (1/√2)^(k−1): the off-diagonal is small (the RMS² over the diagonal is 0.84 at k = 14).
- **The maximum is not the RMS.** At k = 14 the max is 8.5 RMS, and that ratio grows slowly. So the second moment alone can't control the max: |U|^(1/2) costs √3 per k, and √3 · 0.711 = 1.23 > 1.
- **Higher moments shrink that cost.** The maximum is at most (|U| · mean |J|^(2p))^(1/(2p)), with a per-k price of 3^(1/(2p)): 1.316 for p = 2 and **1.147 for p = 4**. Measured per-k decay of L^(2p), k = 10 → 14:

| p | L^(2p) per k | threshold 3^(−1/(2p)) | margin |
|---|---|---|---|
| 1 (RMS) | 0.711 | 0.577 | fails |
| 2 | 0.730 | 0.760 | 4% |
| 3 | 0.734 | 0.833 | 12% |
| 4 | **0.771** | **0.872** | **12%** |

So the next proof target is concrete and combinatorial. **Bound the eighth moment**, a count of 8-tuples in S weighted by the digit-cosine products. Equivalently, show that mean_α |J|⁸ decays at least like 0.87^(8k) relative to the trivial size. The data says 0.77.

## E2: not run

The diagonal question (FL/√2^(k−1) ≤ C₁φ^j by averaging Q_j² over t) needs 459's per-j grouping machinery: ψ^H G ψ and Q_j(φ, μ) per A0 at k = 5…11. That is a rebuild of 427's chunked Gram with a t-resolved output. E1 turned into the higher-value result, so I spent the budget there. **Price:** about 1–2 hours of engineering and under 10 min of compute at k ≤ 11. **Status: OPEN, not attempted.** The question stays exactly as 459 posed it.

## Claim ledger

| claim | tag |
|---|---|
| J = correlation of 1_S with F on the cyclic unit group; exact J for all α by one FFT | PROVED (identity) + COMPUTER-ASSISTED (brute-force check at each argmax, k ≤ 9) |
| ρ_k exact for k = 3…14; ρ₁₃ = 0.111216, ρ₁₄ = 0.086561 | COMPUTER-ASSISTED |
| Additive-shift and spectral bounds are valid and grow with k, so no ℓ¹ grouping proves ρ_k → 0 | PROVED (bounds) + COMPUTER-ASSISTED (growth, k ≤ 14) |
| Σ_x ∏ (4cos²)² = 3^k·6^(k−1) exactly; RMS ≈ 2^(−(k−1)/2) is the diagonal | PROVED (identity) + MEASURED (off-diagonal share) |
| max ≤ (|U|·mean|J|^(2p))^(1/(2p)); L⁸ falls 0.771 per k < 0.872 | PROVED (inequality) + MEASURED (rate) |
| ρ_k → 0 via an eighth-moment bound | OPEN (target stated) |
| Diagonal FL ≤ C₁φ^j (E2) | OPEN, not run |

## Gates

| gate | result |
|---|---|
| `verify489.py` | 7/7 PASS (`raw/verify.txt`) |
| `harness294` selftest | see `raw/harness.txt` |
| namescan | see `raw/namescan.txt` |
| writes outside `highcoset489/` | none |

---

# Build 490: the largest gap gets a hand proof, and the w_min table is bracketed out to n = 84

**Folder:** `dbnsdip490/`. **Read-only deps:** `dbns64close_461/` (engine `wmin461.c`, the gap floor), `dbns64_442/` (`look442.py`), `reposync411/`, `harness294/`.

## Scripts

| script | what it does |
|---|---|
| `scripts/gap490.py` | P0 companion: brute-force gaps of {iα mod 1} in exact integers, against the hand-proved formula, plus a lethal off-by-one control |
| `scripts/wmin490.c` | E1/E2: 461's exact engine widened to 128-bit integers (reaches 2ⁿ − 1 for n ≤ 120); after a CAPPED k it still tries k + 1; the wall clock is checked before every first term as well as inside subtrees |
| `scripts/verify490.py` | re-sums every witness in Python big integers, rebuilds the bracket table `raw/table490.txt`, checks P0's summary, runs lethal controls |

## Headlines

1. **The largest-gap formula is PROVED with no computer step.** For N = r q_k + q_{k−1} + s (1 ≤ r ≤ a_{k+1}, 0 ≤ s < q_k), the biggest gap among 0, α, …, (N − 1)α on the unit circle is exactly δ_{k−1} − (r − 1)δ_k. That was the one measured input in 461's floor, so the floor is now a theorem for every α and N.
2. **A 128-bit engine took the exact search past 64 bits.** It passes regression at n = 53, 62 and 64, and brackets every n = 65..84.
3. **Bracket table (COMPUTER-ASSISTED).** w_min(2ⁿ) ≥ 9 for every n = 65..84, since 7 units are refuted each time. The upper bounds come from explicit witnesses: **10** at 65–68, 70, 72; **11** at 69, 71, 73–76, 78, 80; **12** at 77, 79, 81–84.
4. **The upper-bound curve has four dips: 70, 72, 78 and 80.** Each sits one below both neighbours. Whether they are real dips like 62 depends on the lower bounds at 69, 71, 77 and 79, which this build could not lift. That question is OPEN.
5. **No super-dip turned up.** No n in 65..84 produced a 9-term witness inside a 40 s hunt. That is a hunt, not a refutation, so the question is OPEN.

## P0. The largest gap, proved by hand

**The setup.** Fix an irrational α in (0, 1) and drop the points 0, α, 2α, …, (N − 1)α (mod 1) on a circle of length 1. Run the usual fraction machine on α: partial quotients a₁, a₂, …, best approximations p_k/q_k, and the misses δ_k = |q_k α − p_k|. Three facts carry the whole proof, and each one is two lines of algebra on the recursion q_{k+1} = a_{k+1} q_k + q_{k−1}:

1. **Alternating sides.** q_k α − p_k has sign (−1)^k. So a step of q_k moves a point by δ_k, clockwise for one parity of k and counter-clockwise for the other. Call that direction σ_k.
2. **Shrinking misses.** δ_{k−1} = a_{k+1} δ_k + δ_{k+1}, so δ_{k−1}/δ_k lies strictly between a_{k+1} and a_{k+1} + 1.
3. **Unit determinant.** q_k p_{k−1} − p_k q_{k−1} = ±1. So any integer m can be written as m = x q_{k−1} + y q_k with integers x, y, and the step m moves a point by σ_k (y δ_k − x δ_{k−1}).

**The claim (PROVED).** Write N = r q_k + q_{k−1} + s with 1 ≤ r ≤ a_{k+1} and 0 ≤ s < q_k. (Every N ≥ q₁ + q₀ has exactly one such address.) Then the largest gap among the N points is exactly

  g = δ_{k−1} − (r − 1) δ_k,

and every gap is one of δ_k, δ_{k−1} − r δ_k, δ_{k−1} − (r − 1) δ_k.

**Upper bound: no gap is longer than g.** Stand on the point iα and look in direction σ_k.
- If i + q_k < N, the point (i + q_k)α sits δ_k away in direction σ_k.
- If i − w ≥ 0, where w = q_{k−1} + (r − 1) q_k, the point (i − w)α is there: a step of −w = −q_{k−1} − (r − 1) q_k has x = −1, y = −(r − 1), so it moves by σ_k(δ_{k−1} − (r − 1)δ_k) = σ_k·g.
- Both escape routes fail only if N − q_k ≤ i < w. That interval is empty, because N − q_k − w = s ≥ 0.

So every point has a neighbour within g in direction σ_k, and no gap exceeds g. Since δ_k ≤ g, the bound is g.

**Lower bound: some gap is exactly g.** Take any i with N − q_k ≤ i < r q_k + q_{k−1} (there are q_k − s ≥ 1 such i). We show no point lands strictly inside the arc of length g leaving iα in direction σ_k. A point jα in that arc means j = i + m with 0 ≤ j < N and the displacement σ_k(y δ_k − x δ_{k−1}) strictly between 0 and g in direction σ_k:

  0 < y δ_k − x δ_{k−1} < δ_{k−1} − (r − 1) δ_k.

Walk the four cases for x:
- **x = 0.** Then 0 < y δ_k < g < (a_{k+1}+1)δ_k − (r−1)δ_k, so 1 ≤ y ≤ a_{k+1} − r + 1. But then m = y q_k ≥ q_k, so j ≥ N − q_k + q_k = N. Outside.
- **x = −1.** Then y δ_k + δ_{k−1} < δ_{k−1} − (r−1)δ_k forces y ≤ −r, so m = −q_{k−1} + y q_k ≤ −q_{k−1} − r q_k, and j < r q_k + q_{k−1} − q_{k−1} − r q_k = 0. Outside.
- **x ≥ 1.** Then y δ_k > x δ_{k−1} > x a_{k+1} δ_k, so y ≥ x a_{k+1} + 1, and m = x q_{k−1} + y q_k ≥ x q_{k−1} + (x a_{k+1} + 1) q_k = x q_{k+1} + q_k ≥ q_{k+1} + q_k > N. Outside.
- **x ≤ −2.** Write x = −t with t ≥ 2. Then y δ_k < g − t δ_{k−1} < 0 so y < 0, and |y| δ_k > (t − 1) δ_{k−1} + (r − 1)δ_k > ((t − 1) a_{k+1} + r − 1) δ_k, so |y| ≥ (t − 1) a_{k+1} + r. Then −m = t q_{k−1} + |y| q_k ≥ (t − 1) q_{k+1} + q_{k−1} + r q_k ≥ q_{k+1} + q_{k−1} + r q_k > i, so j < 0. Outside.

So the arc is empty. Its far endpoint is the point (i − w)α, which exists because i − w ≥ N − q_k − w = s ≥ 0. The gap leaving iα in direction σ_k is exactly g.

**The other two lengths (COMPUTER-ASSISTED, not proved here).** The same bookkeeping suggests the other gaps are δ_k (a point with the q_k-route open) and g − δ_k = δ_{k−1} − r δ_k (where the q_k-step and the w-step land on opposite sides of a gap). We did not write that case split out, so the full three-length set stays a brute-force fact: `gap490.py` checks it on 16,447 (α, N) cases with zero misses. The largest-gap formula, which is the only thing 461's floor uses, is PROVED with no computer step.

**What it buys.** 461's floor φ ≥ log₂ m − log₂(a_{k+1} + 2) − 0.136 used the largest gap as a measured input. That input is now a theorem, so the floor is PROVED for every α and every N, not just the ones 461 tabulated.

**Numeric companion (`raw/P0_gapcheck.txt`, COMPUTER-ASSISTED).** `gap490.py` takes 11 expansions: all-2s, all-1s, the 1,2 alternation, the start of log₂3 − 1, a 292-spike expansion, and six random ones with digits 1..9. It cuts each off deep to get an exact rational P/Q and checks every N from 3 up to min(1499, q_{last−2}). That gives **16,447 cases: the largest gap matches δ_{k−1} − (r − 1)δ_k every time, and every gap lands in the three-length set.** The lethal control swaps in the off-by-one formula δ_{k−1} − rδ_k as "the largest gap"; it misses on 497 of 497 tested N.

## E1. Pushing the exact engine past 64 bits

**Why a new engine.** 461's `wmin461.c` stores everything in 64-bit words and clamps N to 2⁶⁴ − 1, so it cannot see n ≥ 65. `wmin490.c` makes these 128-bit:
- the unit list (all 2^a·3^b ≤ 2ⁿ − 1; that is 2,228 units at n = 84);
- the pair-sum hash;
- the remainders.

The bound R ≤ k·u_max is written as a division so it cannot overflow. The search logic is otherwise 461's line for line:
- the first term is split across 4 threads;
- the last two terms come from one hash lookup;
- the last three come from a loop plus a lookup;
- the cost table mod 2¹⁰·3⁵ prunes every node.

So REFUTED means exhaustive and WITNESS means genuine.

**Regression (`raw/E0_regression.txt`).**
- n = 53: 7 units refuted, 8-unit witness, so w = 9 (matches 442).
- n = 62: 7 refuted, 8-unit witness in 35 s, so w = 9 (the old dip, reproduced).
- n = 64: 7 refuted, 8 capped at 30 s, 9-unit witness, so w ≤ 10 (461 proved = 10).

**The scan (`raw/E1_scan_65_84.txt`).** For each n the engine tries k = 7, 8, 9, 10, 11 units for 2ⁿ − 1, with a 40 s cap each, and stops at the first witness. Here w_min = 1 + (units).

| n | 7 units | 8 units | 9 units | 10 units | 11 units | w_min bracket |
|---|---|---|---|---|---|---|
| 65 | REFUTED | capped | witness | | | [9, 10] |
| 66 | REFUTED | capped | witness | | | [9, 10] |
| 67 | REFUTED | capped | witness (6.5 s) | | | [9, 10] |
| 68 | REFUTED | capped | witness | | | [9, 10] |
| 69 | REFUTED | capped | capped (also 270 s in E2) | witness | | [9, 11] |
| 70 | REFUTED | capped | witness (35.6 s) | | | [9, 10] |
| 71 | REFUTED | capped | capped (also 270 s in E2) | witness | | [9, 11] |
| 72 | REFUTED | capped | witness (12.7 s) | | | [9, 10] |
| 73 | REFUTED | capped | capped | witness | | [9, 11] |
| 74 | REFUTED | capped | capped | witness | | [9, 11] |
| 75 | REFUTED | capped | capped | witness (26 s) | | [9, 11] |
| 76 | REFUTED | capped | capped | witness (38 s) | | [9, 11] |
| 77 | REFUTED | capped | capped | capped (also 200 s in E2) | witness | [9, 12] |
| 78 | REFUTED | capped | capped | witness | | [9, 11] |
| 79 | REFUTED | capped | capped | capped | witness | [9, 12] |
| 80 | REFUTED | capped | capped | witness (52 s) | | [9, 11] |
| 81–84 | REFUTED | capped | capped | capped | witness | [9, 12] |

All 23 witnesses (3 regression, 20 scan) are re-summed to exactly 2ⁿ in Python big integers by `verify490.py`. Two of them, the hard-won ones:
- 2⁷⁰ = 1 + 2²⁴3²⁹ + 2⁴⁴3¹³ + 2⁵²3⁵ + 2²⁰3²¹ + 2³⁹3⁹ + 2²³3¹⁷ + 2⁵3²⁶ + 3⁶ + 2·3
- 2⁷² = 1 + 2²⁶3²⁹ + 2⁸3³⁷ + 2·3³⁷ + 2⁵⁴3³ + 2²⁰3¹⁷ + 2³⁶3⁶ + 3²² + 2¹⁰3¹¹ + 2¹⁸3⁵

**Cheap upper bounds for comparison (`raw/E1_look442.txt`).** 442's two-step lookahead decomposer gives w = 12 to 15 on this range. The exact engine beats it by 1 to 4 terms at every n. Greedy and lookahead are no use for finding dips.

**One engine fix, logged.** 461's engine checks the wall clock only once per 2²⁰ nodes inside one first-term subtree. When the subtrees are small, that check never fires, so a run can sail past its cap: n = 80 at 10 units found its witness at 52 s against a 40 s cap. The fix is a clock check before each first term as well. It changes only when CAPPED is declared, never what REFUTED or WITNESS mean. The scan file was produced before the fix; the E2 deep runs used the fixed source shipped here.

## E2. Are the dips real?

**Reading the profile.** 62's dip was "9 between two 10s." The upper-bound curve here has the same shape four times:
- 70 and 72 are 10s between 11s (69, 71, 73);
- 78 and 80 are 11s between 12s (77, 79, 81).

**Deep hunts (`raw/E2_deep_69_71_77.txt`).** The hunts were long caps aimed at closing the brackets from above:
- 69 at 9 units: capped at 270 s (821M nodes);
- 71 at 9 units: capped at 270 s (701M nodes);
- 77 at 10 units: capped at 200 s (436M nodes).

None found a shorter witness, so 69 and 71 stay at ≤ 11 and 77 stays at ≤ 12.

**What would settle it (OPEN, priced).** For 70 to be a real dip, 69 needs a lower bound of 11, which means refuting 9 units at n = 69. The costs:
- 461 needed 157–243 s to refute 8 units at n = 63–64.
- The engine visits about 3M nodes/s. Each extra unit has multiplied the tree by roughly 40–50× in the runs so far.
- So a 9-unit refutation at n = 69 is a several-core-hour job.

That puts it beyond this build's cap. The witness timings carry a hint (HEURISTIC). The 9-unit witnesses that exist came back in 0–36 s, while 69 and 71 came up empty after 270 s. That smells like real 11s at 69 and 71, which would make 70 and 72 genuine dips. It is a smell, not a certificate.

**The 10 → 11 jump.** On upper bounds the last 10 is at n = 72, and from 73 on everything needs at least 11. On upper bounds alone, the steady state moves from 10 to 11 at n = 73, with the stray 11s at 69 and 71 as early warnings. The 11 → 12 move looks like it starts at 77 and settles from 81. Both are statements about the witnesses we found (COMPUTER-ASSISTED upper bounds), not about w_min itself.

## Verification

`python3 -I -B scripts/verify490.py` gives **8/8 PASS** (`raw/verify.txt`):
- the 23 witnesses re-sum to 2ⁿ;
- the regression brackets hold;
- every n = 65..84 is bracketed;
- the super-dip hunt is recorded as empty;
- two lethal controls: a nudged exponent, and a dropped term;
- the P0 companion summary and its off-by-one lethal control.

The harness selftest is in `raw/harness.txt` and the name scan in `raw/namescan.txt`.

## Claim ledger

| claim | tag |
|---|---|
| largest gap of {iα} for N = r q_k + q_{k−1} + s is δ_{k−1} − (r − 1)δ_k | PROVED |
| 461's floor φ ≥ log₂ m − log₂(a_{k+1} + 2) − 0.136 holds for every α and N | PROVED (its one measured input is now this theorem) |
| every gap is one of the three lengths | COMPUTER-ASSISTED (16,447 cases), hand proof not written |
| 128-bit engine regression at 53, 62, 64 | COMPUTER-ASSISTED |
| w_min(2ⁿ) ≥ 9 for n = 65..84 | COMPUTER-ASSISTED (7-unit refutations) |
| upper brackets 10 / 11 / 12 as tabled, 23 witnesses | COMPUTER-ASSISTED (big-integer re-sums) |
| no 9-term witness found for n = 65..84 inside 40 s | MEASURED (hunt, not refutation); super-dip OPEN |
| 70, 72, 78, 80 are real dips | OPEN (needs 9-unit refutations at 69, 71 and 10-unit at 77, 79) |
| the empty 270 s hunts at 69, 71 mean those are true 11s | HEURISTIC |

## Next doors

1. **Refute 9 units at n = 69.** This is the one run that turns 70 into a certified second dip. Spend several core-hours on it, with the first-term split checkpointed to disk so it can resume.
2. **Write out the three-length case split by hand.** The bookkeeping is the same as for the largest gap, with one more case where the q_k-step and the w-step straddle a gap.
3. **A smarter residue table.** Push M from 2¹⁰3⁵ toward 2¹²3⁶, or add a second modulus with 5 or 7 in it. The lower bounds have been stuck at 9 because the residue cost never exceeds 4.

---

# Build 491: nobody lands on (971, 1539), and the age-48 tie hazard is an integer-only effect

**Folder:** `door971_491/`. **Read-only deps:** `door5461_462/` (doors, drift identity, tie-seam sweep), `softtree441/` (landing pairs, the drift product), `reposync411/`, `harness294/`.

## Scripts

| script | what it does |
|---|---|
| `scripts/pow491.py` | exact orbits of 3^b for b = 0..970, every landing pair, plus the exact drift identity at b = 62 |
| `scripts/ladder491.py` | the same walk for b = 0..15600 (gmpy2, 4 processes, 48 s), checked against every rung j = 0..29 of the 306 + 665j ladder |
| `scripts/back491.c` | backward walk of the 341 subtree, keeping only branches whose rest drift stays under the (971, 1539) budget; prunes exactly |
| `scripts/tie491.c` | E2: the tie tube carried in 384-bit arithmetic, driven by a uniformly random 8-adic number (the "pure real") or by integers in [4, 10⁹] |
| `scripts/verify491.py` | 18 checks, including exact Fraction drift products, the bijection lemma, and lethal controls |

## Headlines

1. **No positive integer lands on (971, 1539), and none lands on any later rung of the ladder (PROVED + COMPUTER-ASSISTED).** The proof has two steps:
   - **The gate.** Every rung has 3^N < 2^K < 5·3^N. That forces the seed's part coprime to 6 to be 1, so only seeds 2^a·3^b can land, and only with b < N.
   - **The finite check.** Walking every b up to 15,600 in exact integers finds zero landings on rungs 1–23. Rungs 24 and up have 2^K < 3^N and cannot be landed at all.

   The whole soft-landing ladder has exactly one occupied rung, (306, 485), held by 3⁶²…3⁶⁵ (times any 2^a).
2. **The budget itself is reachable, just never by the right seeds.** The 341 subtree is full of branches whose rest drift fits under (971, 1539)'s 1.5454·10⁻⁶ budget. The smallest is **232789**, which reaches 341 in one step (3·232789 + 1 = 341·2¹¹). These eligible branches have a flat density of **6.6·10⁻⁶ of all odd integers** from 2³⁰ to 2⁴¹. The obstruction is arithmetic, not drift.
3. **E2: the age-48 rise is not in the real numbers (PROVED, then MEASURED at 10⁹).** Feed the tie tube a uniformly random 8-adic number, so that every digit is fresh. The letters are then exactly i.i.d. at every age, and the level-1 hazard sits at 1/8 forever: the measured value is 0.1250 ± 1.5σ out to age 80, and within 2σ to age 119. Feed it integers in [4, 10⁹] and the hazard climbs after the seam, to 0.1271 (+5.6σ) at ages 56–63 and 0.1282 (+5.0σ) at ages 64–71. The deficit 441 found is a property of the integers' tail of zeros, and nothing else.

## P0. The gate: who can land on a mediant at all

A seed x = 2^a·3^b·x′, with x′ coprime to 6, that takes n odd steps and K halvings to reach 1 satisfies

  3^(n+b) · x′ · P = 2^(K−a),  with P = Π (1 + 1/(3y)) over the odd values y on the path, so P > 1.

So its landing pair is (N, K′) = (n + b, K − a), and the excess is eps = K′ − N·log₂3 = log₂(P·x′) > log₂x′.

- Every rung (306 + 665j, 485 + 1054j) with j ≤ 23 has 0 < eps < log₂5. Equivalently 3^N < 2^K < 5·3^N, which `verify491.py` checks as an exact integer inequality for all 24 rungs. Since x′ is coprime to 6, x′ = 1 or x′ ≥ 5, so **x′ = 1 (PROVED)**.
- Rung 24 onward has 2^K < 3^N, so eps < 0, which no landing can have, since P·x′ > 1 (PROVED).
- So a seed on rung j is 2^a·3^b with b < N_j. The 2^a part only halves first and changes nothing (441). That leaves **a finite list of candidates per rung: 3⁰, …, 3^(N_j − 1).**

So the queue's "search smooth seeds 2^a 3^b 5^c / 3^b + small" goes as follows. Any 5 in the seed, or any "+ small" that breaks the pure power of 3, is ruled out by the gate before any search. Only the 3^b column is live, and it is finite.

## E1. Walking the whole column

**b = 0..970 (`raw/E1_pow_b970.txt`, plain Python integers, 0.5 s).**
- There are 54 distinct landing pairs.
- None has N = 971 and none has K = 1539.
- The best soft landing is (306, 485), at b = 62..65 through 341.
- The exact identity 3^306·P = 2^485 holds as a Fraction at b = 62.

**b = 0..15600 (`raw/E1_ladder_b15600.txt`, gmpy2, 48 s on 4 cores).** This covers every candidate for every rung j ≤ 23 (N₂₃ = 15601).

| rung j | pair | eps | landing seeds |
|---|---|---|---|
| 0 | (306, 485) | +1.47·10⁻³ | b = 62, 63, 64, 65, all via door 341 |
| **1** | **(971, 1539)** | +1.41·10⁻³ | **none** |
| 2–20 | (1636, 2593) … (13606, 21565) | +1.35·10⁻³ … +2.15·10⁻⁴ | none (462 already showed these sit in the drift hole) |
| 21–23 | (14271, 22619) … (15601, 24727) | +1.52·10⁻⁴ … +2.6·10⁻⁵ | **none** (462 left these as live through 5461 or 21845) |
| 24+ | | negative | impossible |

Across all 15,601 seeds there are 150 landing pairs, and the only ones with eps < 0.0015 are (0, 0) and (306, 485).

**Theorem (PROVED gate + COMPUTER-ASSISTED walk).** No positive integer lands on any rung j ≥ 1 of the 306 + 665j ladder. 462 had closed rungs 2–20 for the 3^b family through the drift hole. This build closes rung 1 and rungs 21–23 outright, and the gate shows the 3^b family is all there is.

## E1.B. The eligible branches exist: the 341 subtree under budget

The (971, 1539) landing leaves a rest budget, after the 341 fee, of

  log P_target − log(1024/1023) = 1539·ln 2 − 971·ln 3 − ln(1024/1023) = **1.54537·10⁻⁶**.

`back491.c` walks backward from 341. It keeps a branch only while the summed log(1 + 1/(3y)) over its odd values (341 excluded) stays below that budget. Going backward only adds drift, so the pruning is exact. With the ceiling at 10¹⁵ it visits 1.97·10⁹ eligible nodes in 108 s (`raw/E1_back341_1e15.txt`).

- **The smallest eligible branch is 232789** (rest drift 1.4319·10⁻⁶). It enters 341 directly, by 3·232789 + 1 = 341·2¹¹, and leaves 1.13·10⁻⁷ of the budget unused.
  - `verify491.py` confirms this with an exact Fraction drift product.
  - It also checks every odd x in 215001..232787 exactly and finds none eligible. Anything below 215001 fails on its own first factor.
- **Next smallest:** 620771, 931157, 1655389, 2207185, 2483085, … There are 331 eligible branches below 10⁸.
- **Density by dyadic band** (eligible branches per odd integer):

| band | 2²⁴ | 2²⁸ | 2³² | 2³⁶ | 2³⁸ | 2⁴⁰ | 2⁴² | 2⁴⁴ |
|---|---|---|---|---|---|---|---|---|
| density | 6.56e-6 | 6.49e-6 | 6.59e-6 | 6.61e-6 | 6.60e-6 | 6.61e-6 | 6.58e-6 | 6.48e-6 |

The plateau is **6.6·10⁻⁶ (MEASURED)**. From 2⁴⁵ up the 10¹⁵ ceiling starts cutting branches off, so the numbers fall away.

**Reading it.** Compare this with the full 341 subtree, which holds 3.8% of odd integers (462). About 1 branch in 5,700 of the 341 subtree is (971, 1539)-eligible.

A 3^b orbit merges into the main tree within a few dozen merge classes (54 pairs for b ≤ 970). So the expected number of eligible hits for the family is about 54 × 6.6·10⁻⁶ ≈ 4·10⁻⁴ (HEURISTIC). The exact walk says the real count is 0.

**The q_free record question.** A landing on (971, 1539) would have certified q_free > 1 through the drift identity, with the softest receipt possible below (306, 485). The gate plus the walk say that record seed does not exist. The (306, 485) family stays the softest landing any integer ever makes on this ladder.

## E2. The tie tube driven by a pure real

**Setup (same as 462).**
- The twin map is f(z) = (9z + d)/8, with d ≡ −z (mod 8) in {−3, …, 4}.
- The gap is e_t = f^t(z0 + 1) − f^t(z0), starting at 1. Escape is the first t with e_t ≥ 8.
- At level e the gap steps up exactly when d(a_t) ≤ e − 4. At level 1 that means exactly when the letter is −3.

**The lemma (PROVED).**
- f(z) mod 8^k depends only on z mod 8^(k+1): the letter d depends on z mod 8, and 9z + d is an exact multiple of 8.
- So the first T + 1 letters, and the whole tube history to step T, depend only on z0 mod 8^(T+1).
- The map from residues to letter words is a bijection. `verify491.py` checks this exhaustively at T = 3: 4,096 residues give 4,096 distinct words. In general, the step z mod 8^(k+1) → f(z) mod 8^k is 8-to-1 and the letter of z is its low digit.

Now draw z0 as a uniformly random 8-adic number, which is the honest meaning of "a random real" for a map that reads one base-8 digit per step. Then **the letters are i.i.d. uniform on {−3..4} at every step, forever.** The level-e step-up rate is exactly e/8 at every age, whatever the conditioning on survival, because the next letter is independent of everything before it. In a pure real there is no age effect at all.

`tie491.c` carries z0 as a 384-bit residue, which is exact for 127 steps; escapes past step 120 are censored. A matched integer run starts from z0 uniform in [4, 10⁹], with ages counted from the seam m* = ⌈log₈ z0⌉. Each run uses 10⁹ samples and takes 47 s.

**Level-1 hazard by age (MEASURED).** Each cell gives rate and z-score; the law is 0.125.

| age | 0–7 | 24–31 | 40–47 | 48–55 | 56–63 | 64–71 | 72–79 | 80–87 |
|---|---|---|---|---|---|---|---|---|
| pure real (`raw/E2_real_1e9.txt`) | 0.12500 (−0.8) | 0.12497 (−1.5) | 0.12495 (−0.8) | 0.12494 (−0.6) | 0.12492 (−0.4) | 0.12464 (−1.1) | 0.12596 (+1.7) | 0.12687 (+2.0) |
| integers ≤ 10⁹, age from seam (`raw/E2_int_1e9.txt`) | 0.12498 (−1.9) | 0.12500 (−0.1) | 0.12503 (+0.2) | 0.12549 (+2.2) | **0.12708 (+5.6)** | **0.12824 (+5.0)** | 0.12831 (+3.0) | 0.13046 (+2.8) |

Note that the real stream's bins are ages from t = 0, while the integer stream's are ages past the seam. For the real stream the whole run is "before the seam". In the real column, the two +1.7 and +2.0 cells at ages 72–87 are what you expect from 15 bins of noise. The lemma says the true value there is exactly 1/8.

Both streams reproduce the mean escape time 726/35 = 20.742857: 20.74326 for the real stream and 20.74271 for the integers.

**So the answer to 462's question:** the age-48 rise and the 0.79× deep-tail deficit come entirely from the integer boundary, the 0^∞ tail of base-8 digits that a finite seed shows after its seam. They do not come from any finite-θ correlation in the real map. This replaces 462's θ(9/8)^t heuristic with a sharper picture:
- after the seam an integer's letter stream is no longer a fresh digit stream, so the conditional hazard can drift;
- before the seam, and for every pure real, it cannot.

**How this matches 462's 80-bit run.** Integers with a later seam show the same onset by age. Integers and reals agree right up to the seam, and the integers then start to drift about 48 steps after it. The (9/8)^t picture from 462 still explains the timescale (HEURISTIC): the tail of zeros needs a few "digits' worth" of steps before it shows. The lemma explains why the real stream never shows it.

## Verification

`python3 -I -B scripts/verify491.py` gives **18/18 PASS** (`raw/verify.txt`). The checks:
- the gate inequalities for all 24 live rungs and the dead rung 24;
- an independent plain-integer rerun of b ≤ 970;
- the ladder file and a deep spot check at b = 2000;
- the exact drift product of 232789 → 341 → 1, and exact non-eligibility of every odd x below it;
- the backward-walk plateau and the smallest node;
- the bijection lemma, and the residue-dependence lemma;
- the step law;
- both E2 hazard profiles, and both mean escapes.

Lethal controls:
- with the rest budget cut to 1.4·10⁻⁶, 232789 drops out;
- the step law fails for the shifted alphabet {−4..3}.

The harness selftest is in `raw/harness.txt` and the name scan in `raw/namescan.txt`.

## Claim ledger

| claim | tag |
|---|---|
| a landing on rung j ≤ 23 forces the seed to be 2^a·3^b with b < N_j; rungs j ≥ 24 cannot be landed | PROVED |
| no integer lands on (971, 1539) | PROVED + COMPUTER-ASSISTED (b ≤ 970 walked twice) |
| no integer lands on any rung j = 1..23; the ladder's only tenant is 3⁶²…3⁶⁵ on (306, 485) | PROVED + COMPUTER-ASSISTED (b ≤ 15600) |
| smallest (971, 1539)-eligible branch of the 341 subtree is 232789 | COMPUTER-ASSISTED (exact Fractions) |
| eligible-branch density plateau 6.6·10⁻⁶ of odd integers | MEASURED (backward walk to 10¹⁵) |
| expected eligible hits for the 3^b family about 4·10⁻⁴ | HEURISTIC |
| tube history to step T depends only on z0 mod 8^(T+1); letters of a uniform 8-adic number are i.i.d. | PROVED |
| pure-real level-1 hazard is exactly 1/8 at every age | PROVED (lemma); MEASURED at 10⁹ to age 119 |
| integer hazard rises after the seam (+5.6σ at ages 56–63) | MEASURED (reproduces 462 with random sampling) |
| the deficit comes from the integers' tail of zeros, not from the real map | PROVED (real side) + MEASURED (integer side) |

## Next doors

1. **Other ladders.** The gate works for any pair with 3^N < 2^K < 5·3^N. The next family of best upper approximations past 15601 has its own rungs, and each one is again a finite 3^b walk. Walking b to 10⁵ with gmpy2 would take about 2 core-hours and would close every soft pair below N = 10⁵.
2. **Model the tail of zeros.** After the seam, an integer's z_t mod 8^k is a deterministic function of the few nonzero digits. Write the post-seam hazard as an exact average over the finitely many digit patterns at each age. That turns the 462/491 rise from MEASURED into a computed curve.

---

# Build 492: the forbidden set is mostly "two zeros, high remainder", self-feeding is a steady 5.7%, and g can never settle into a loop

**Folder:** `greedyrise492/`. **Read-only deps:** `detour17_463/` (the forbidden list to 199,600, the interval engine, the two-neighbour rule), `gapblock430/`, `closeddrip392/`, `reposync411/`, `harness294/`.

## Scripts

| script | what it does |
|---|---|
| `scripts/g492.py` | the greedy word g of 3/2 in exact integers: r_t = N_t/2^(t+1), N_(t+1) = 3(N_t − g_t·2^(t+1)); 10⁶ letters in 10.5 s, every letter exact |
| `scripts/decomp492.py` | sorts every forbidden gap ≤ 199,600 by mechanism, re-derives the whole forbidden list from the two-neighbour rule (463's interval engine, copied unchanged), and tallies each zero-run class |
| `scripts/ret492.py` | visits of g to I₁₁ (a 1 followed by exactly 11 zeros) and to I₁₄ over 10⁶ letters: return gaps, longest avoidance, block counts |
| `scripts/verify492.py` | regenerates everything in a temp folder and checks it (15 checks, including lethal controls) |

## Headlines

1. **g is never eventually periodic (PROVED, six lines, below).**
   - Every greedy remainder is r_t = N_t/2^(t+1) with N_t **odd**, so all the remainders are different.
   - A periodic tail would make them repeat.
   - The trap words of 463, like (1000)^∞, belong to starting values with an odd denominator. 3/2 has denominator 2, so it can't fall into one.
2. **The forbidden list is re-derived in full, to 199,600 (COMPUTER-ASSISTED).** The two-neighbour rule on exact intervals reproduces all 9,511 forbidden gaps in [2, 199600], with nothing missing and nothing extra. Every interval test is decided at 256 bits. 463 had checked this to 59,000.
3. **The share fed by earlier forbidden gaps is a steady 5.7%, not a takeover (MEASURED).**
   - The seeded regenerations (runs of exactly 11 or 14 zeros) make up 5.6–5.7% of F in every decade from 10³ up.
   - **84% of F is one mechanism:** a 1 at q with r_q ∈ [4/3, 13/9) (exactly two zeros follow), which forbids q + 4.
   - Classes 8, 16 and 26 make up the rest.
4. **A much fatter target for the "infinitely many forbidden gaps" conditional (PROVED reduction).** Infinitely many forbidden gaps follow if g has infinitely many 1s whose remainder lands in [4/3, 13/9). That window is 1/9 wide, about 30 times wider than I₁₁. g hits it about 8,000 times per 2·10⁵ letters.
5. **Visits to I₁₁ look memoryless (MEASURED, 10⁶ exact letters).**
   - 1,978 visits, with a mean return gap of 506 letters.
   - The coefficient of variation is 0.98, against 1 for memoryless returns.
   - The longest avoidance is 3,646 letters. Memoryless returns would give a maximum at least that large with probability 0.77.
   - The new zero-run records are 32 (at q = 385,574) and 37 (at q = 568,277).

## E2 first: g never loops (PROVED)

**Setup.** Start at r₀ = 3/2. Put g_t = 1 when r_t ≥ 1, then update r_(t+1) = (3/2)(r_t − g_t). Every r_t stays in [0, 3/2), and the tail sum gives

  r_t = Σ_(s ≥ t) g_s (2/3)^(s−t).

So r_t is a function of the tail g_t g_(t+1) … alone.

**The proof.**
1. Write r_t = N_t/2^(t+1). Then N₀ = 3 and N_(t+1) = 3·(N_t − g_t·2^(t+1)).
2. N₀ is odd. If N_t is odd, then N_t − g_t·2^(t+1) is odd minus even, which is odd, and three times it is odd. So **every N_t is odd**.
3. So r_t in lowest terms has denominator exactly 2^(t+1). Different t give different denominators, so **no two remainders are equal**.
4. Suppose g were eventually periodic: g_(s+p) = g_s for all s ≥ m. Then the tails at m and m + p are the same word.
5. By the tail formula, r_(m+p) = r_m, which contradicts step 3.
6. So g is not eventually periodic. ∎

**What made it work.** This is the "2-adic clash" the queue asked for, and it is all bookkeeping on the 2s. The start value 3/2 contributes a single 2 in the denominator. Each step adds exactly one more 2, because the ×3 never cancels a 2, and the subtracted letter is always even at that scale.

**Lethal control** (`verify492.py`). Start instead at the fixed point of the word 1000, r = (3/2)⁴/((3/2)⁴ − 1) = 81/65. The greedy word is then exactly (1000)^∞ for 200 letters. The proof does not apply, because 81/65 has an odd denominator and so has no 2-adic growth. That is the precise sense in which the proof "uses something specific about 3/2", as 463's no-go demanded.

**What it does not give.** A non-periodic word can still avoid I₁₁ forever. So the conditional "infinitely many runs of exactly 11" stays OPEN. The lemma kills the periodic traps, the only explicit avoiders 463 found, but not every avoider.

## P0/E1. Where the forbidden gaps come from (`raw/E1_decomp.txt`)

**The rule (463, PROVED).** Let p be a 1 of g, q₁ the previous 1, and L₁ the zeros between them. Then p + 1 is forbidden exactly when offset L₁ + 2 is not in the detour set J(r_(q₁)). There is a second clause when L₁ = 1, but class I₁ is fully covered, so in practice it never fires. Each zero-run class I_L has a covered share:

| L | 1, 3–7, 9, 10, 12, 13, 15, 17–25 | 2 | 8 | 11 | 14 | 16 | 26 |
|---|---|---|---|---|---|---|---|
| covered share | 1 | 1/4 | 0.3086 | 0 | 0 | 0.4630 | 0.5948 |

The partial classes have clean cut points (from the exact interval tree):
- I₂ = [35/27, 13/9) is covered only on [35/27, 4/3). So **a 1 with r_q ∈ [4/3, 13/9) forces the forbidden gap q + 4.**
- I₈ is covered only on [20195/19683, 6758/6561).

**Full re-derivation (COMPUTER-ASSISTED).**
- `decomp492.py` runs the rule on every 1 of g with p + 1 ≤ 199,600.
- It uses the exact interval endpoints and r_(q₁) boxed to 256 bits; zero tests were undecided.
- It predicts **9,511 forbidden gaps, the same set as 463's scan, with nothing missing and nothing extra.**
- So the finite partition (L₁, r_(q₁)) decides F completely on this range. The pair (r_(q₂), r_(q₁)) is never needed, because I₁ is fully covered.

**Mechanisms by decade.** Each row gives seeded / partial / base, with the seeded share.

| range | seeded | partial | base | seeded share |
|---|---|---|---|---|
| [10, 100) | 1 | 4 | 0 | 0.200 |
| [100, 1000) | 5 | 43 | 0 | 0.104 |
| [10³, 10⁴) | 26 | 392 | 0 | 0.062 |
| [10⁴, 10⁵) | 246 | 4,083 | 0 | 0.057 |
| [10⁵, 199,601) | 263 | 4,448 | 0 | 0.056 |
| **all** | **541** | **8,970** | **1 (the gap 1)** | **0.0569** |

**By run class** (runs of exactly L zeros ending at a 1 p with p + 1 ≤ 199,600):

| L₁ | runs | forbidden | rate | uncovered share | mechanism |
|---|---|---|---|---|---|
| 2 | 10,651 | **8,002** | 0.7513 | 0.7500 | partial |
| 8 | 1,358 | 940 | 0.6922 | 0.6914 | partial |
| 11 | 409 | 409 | 1 | 1 | seeded (12 ∈ F) |
| 14 | 132 | 132 | 1 | 1 | seeded (15 ∈ F) |
| 16 | 57 | 28 | 0.491 | 0.537 | partial |
| 26 | 1 | 0 | 0 | 0.405 | partial (one visit, landed covered) |
| all others | 28,192 | 0 | 0 | 0 | fully covered |

**Reading it.**
- **The self-feeding share has a fixed point, and it is small.** The seeded share falls from 20% in the first decade and settles at about 5.6%. It does not climb toward 1. Seeding needs runs of exactly 11 or 14, which are rare (about 1 in 100 and 1 in 300 of the 1s). The forbidden gaps that could seed longer runs (49, 52, 66, …) never get a chance below 2·10⁵, because g's runs top out at 26 there. So the regeneration map is a steady trickle, not the engine.
- **The engine is the two-zero class.** A run of exactly two zeros is the most common run g has (27% of its 1s). Three times out of four, the remainder sits in the uncovered upper part of I₂.
- **The rate matches the share** in every partial class (0.7513 against 3/4, and 0.6922 against 0.6914). That says r_(q₁) spreads evenly across each I_L (MEASURED).

**The fatter conditional (PROVED reduction).** If g has infinitely many 1s with remainder in [4/3, 13/9), then infinitely many integers are forbidden gaps. The window has width 1/9, and the I₁₁ route's window has width 0.0039. g visits the fat window at a rate of 0.04 per letter, against 0.002 for I₁₁. If anyone ever proves a "g keeps coming back" statement for the greedy remainder, this is the window to aim it at.

## E2. Return gaps to I₁₁ (`raw/E2_returns_1e6.txt`)

g is computed exactly to 10⁶ letters: 199,278 ones, density 0.1993. The list's sha256 prefix is recorded, and `verify492.py` regenerates it and re-checks the hash.

| | runs of exactly 11 | runs of exactly 14 |
|---|---|---|
| visits | 1,978 | 619 |
| mean return gap | 505.8 | 1,616.7 |
| median / 90% / 99% | 358 / 1,139 / 2,459 | 1,153 / 3,510 / 6,812 |
| longest avoidance | **3,646** (after q = 5,736) | 9,467 (after q = 620,488) |
| memoryless chance of a maximum this large | 0.77 | 0.83 |
| coefficient of variation | 0.983 | 0.900 |
| visits per 10⁵ letters | 208, 202, 196, 200, 179, 210, 205, 191, 195, 192 | 70, 62, 63, 62, 59, 67, 59, 65, 53, 59 |

**What the table says (MEASURED).**
- Returns to I₁₁ look like a memoryless clock with rate 1/506 per letter. The spread is right, the extremes are right, and the block counts are flat.
- Nothing in 10⁶ letters hints at g learning to dodge I₁₁. Per 1 of g, the visit rate is 0.0099. The plain width ratio |I₁₁|/|[1, 3/2)| is 0.0077, so I₁₁ is visited slightly more often than its width suggests.
- Each visit below 2·10⁵ was checked with an exact interval test that r_q really lies in I₁₁ (410 of 410).

**Zero-run records out to 10⁶.** The records sit at q = 2, 16, 53, 342, 3344, 3772, 13015, 23922, 35449, 61614, 67075, 154354, 171162, **385574 (32)** and **568277 (37)**. They keep growing at about log₁.₅ q, and 463's lifetime law turns each one into a longer detour.

## Verification

`python3 -I -B scripts/verify492.py` gives **15/15 PASS** (`raw/verify.txt`). The checks:
- g against 463's scan, a Fraction-only rebuild, and the 10⁶ hash;
- the odd-numerator lemma to t = 20,000, plus its induction step;
- the byte-for-byte reruns of both scans;
- the exact re-derivation of F;
- the mechanism totals and seeded-class completeness;
- the I₁₁ membership tests.

Lethal controls:
- the 81/65 start gives a periodic word, so the lemma genuinely needs the even denominator;
- calling every two-zero run forbidden would add 2,649 gaps that are in fact reachable.

The harness selftest is in `raw/harness.txt` and the name scan in `raw/namescan.txt`.

## Claim ledger

| claim | tag |
|---|---|
| g (the greedy word of 3/2) is not eventually periodic; all its remainders are distinct | PROVED |
| the two-neighbour rule reproduces F exactly on [2, 199600] | COMPUTER-ASSISTED |
| (L₁, r_(q₁)) alone decides F on this range; the q₂ clause never fires | COMPUTER-ASSISTED (I₁ fully covered: 463 + exact tree) |
| I₂'s uncovered part is exactly [4/3, 13/9); a 1 there forces gap q + 4 | PROVED (exact interval tree) |
| infinitely many forbidden gaps ⇐ infinitely many 1s with r_q ∈ [4/3, 13/9) | PROVED reduction (CONDITIONAL theorem) |
| seeded share of F settles at 5.6–5.7%; 84% of F is the two-zero class | MEASURED (to 199,600) |
| partial-class forbid rates equal the uncovered shares | MEASURED |
| returns to I₁₁ look memoryless; longest avoidance 3,646 in 10⁶ letters | MEASURED |
| g visits I₁₁ (or [4/3, 13/9)) infinitely often | OPEN |

## Next doors

1. **Aim at the fat window.** Show that the greedy remainder at 1-positions can't avoid [4/3, 13/9) forever. A useful first lemma: any 1 whose remainder lies in [1, 4/3) is followed within a bounded number of letters by a 1 in [4/3, 3/2). That is a finite interval-tree computation, like 463's lifetime law. If it closes, the CONDITIONAL becomes PROVED.
2. **Push the decomposition past 2·10⁵.** Extending g is cheap; 10⁶ letters take 10 s. The cost is the forbidden list itself, which comes from 463's detour scan. With the rule now verified exactly, F to 10⁶ can be produced from the rule alone in seconds, and the seeded share watched for drift.

---

# Build 493: the birth law is a one-line closure, local pruning can't be made sound, and 40.9% of weight 24 tops out at 275

**Folder:** `halfk24prune_493/`. **Read-only deps:** `halfk23full_464/` (engine `k23fast464.c`, the birth census), `halfk24_438/` (the lookahead beam and its weight-24 witness), `sparsehalf387/`, `halfsteer388/`, `reposync411/`, `harness294/`.

## Scripts

| script | what it does |
|---|---|
| `scripts/p0birth493.py` | P0: the closure lemma checked exactly on 600 chain points; 464's 860M-birth census checked against the chain; an independent exact tree to weight 11 that predicts every newborn's room before it is born |
| `scripts/post493.py` | E1: exact tree to weight K. It records post-top life, one-bit and s-bit gains, and tests a fitted remaining-bit bound for false prunes |
| `scripts/k24slice493.c` | E2: 464's `k23fast464.c` copied unchanged and run at K = 24, with the champions' stem task first and a 1000 s deadline |
| `scripts/verify493.py` | 14 checks, including lethal controls |

## Headlines

1. **The on-chain birth law is PROVED, and the proof is three lines.**
   - The chain {g_j} is closed under both letters.
   - Every walk starts at g₀ = 1/2.
   - A paid child is its parent's walk with one letter flipped at a chain state.

   So every newborn is on the chain, and the rule even says which room. An independent exact tree to weight 11 predicts all 174,774 paid children's rooms before computing them, with 0 mismatches. 464's 860,234,646 births to weight 19 are all on the chain.
2. **E1: no remaining-bit bound that only looks at (bits left, cell state) can be sound, and the fitted ones fail (COMPUTER-ASSISTED).**
   - From any cell state, letter 0 is always legal, so the state alone allows unbounded life.
   - What actually caps life is the exact k, and the life one more bit can buy keeps growing: the maximum post-top life is 3, 6, 13, 21, …, 43, 48 at weights 1…13.
   - A bound fitted on the weight-10 tree makes **51 false prunes** on the weight-13 tree.

   So the queue's fallback applies: run the exact engine on a priority slice.
3. **E2: the incumbent is 275, and nothing in 40.9% of weight 24 beats it (COMPUTER-ASSISTED).**
   - The beam witness `0 2 4 5 24 37 61 70 75 90 93 106 115 121 126 159 164 179 201 211 213 216 218 222` walks to exactly T = 275. It shares its first 20 bits with the 258 record and then swerves.
   - The exact engine finished 1,818 of 4,255 weight-8 root tasks in 1004 s of wall time, with the champions' stem first. That covers **76,015,797,634 of the 185,802,869,624 weight-24 integers (40.91%)**.
   - The covered maximum is **275, reached by exactly one integer: the beam witness itself.** The next best is 267.
   - So H_max(24) ≥ 275 is certain, and the stem subtree that holds both records is exhausted.

## P0. Why every birth sits on the greedy chain (PROVED)

**The cell.** The bottom is pinned at 0 and the top is x.
- Letter 0 sends x to min(3x, 1)/2.
- Letter 1 is legal only when 3x > 1, and sends x to (3x − 1)/2. Otherwise the walk dies.

The letter at step t is the parity of k_t, and k_(t+1) = (3k_t + letter)/2.

**The chain.** g₀ = 1/2. Write a_j = [3g_j > 1] and g_(j+1) = (3g_j − a_j)/2. That gives 1/2, 1/4, 3/8, 1/16, 3/32, 9/64, 27/128, 81/256, 243/512, 217/1024, …, and the digits a_j are the greedy word of 3/2 (464; see also 492).

**Closure lemma.** From g_j:

| | a_j = 1 (3g_j > 1) | a_j = 0 (3g_j ≤ 1) |
|---|---|---|
| letter 0 | min(3g_j, 1)/2 = 1/2 = **g₀** | 3g_j/2 = **g_(j+1)** |
| letter 1 | (3g_j − 1)/2 = **g_(j+1)** | **death** |

Each entry is one line of algebra from the definitions. `p0birth493.py` checks the table exactly for every j < 600.

**The birth law.**
- Induction on weight: every state that any integer's walk visits is a chain point.
  - **Base:** the walk of 1 starts at g₀, and the closure lemma keeps it on the chain.
  - **Step:** a paid child r + 2^m has the same walk as its parent r up to step m (adding 2^m does not touch any parity before step m). At step m its k is the parent's k_m + 3^m, which has the opposite parity. So the child applies the other letter to the parent's chain state g_j. By the lemma that lands on the chain or kills the child, and every later step stays on the chain. ∎
- **Which room.** If the child's letter is 0, it is born at g₀ when a_j = 1, and at g_(j+1) when a_j = 0. The second case happens exactly when step m was the parent's fatal step. If the child's letter is 1, it is born at g_(j+1) when a_j = 1, and dead when a_j = 0.
- **Lethal control.** The naive reading "a flipped 0 always resets to 1/2" is wrong at the parent's fatal step: from g₁ = 1/4, letter 0 gives 3/8 = g₂. The first version of the prediction script used the naive rule and got 4,811 mismatches at weight 9. With the fatal-step case it gets 0.

**Checks (`raw/P0_birthlaw.txt`).**
- Closure is exact for j ≤ 598. The g_j are all distinct, with denominator exactly 2^(j+1), which is 492's odd-numerator lemma in another coat.
- 464's census: 453 (weight, state) rows and 860,234,646 births at weights 2..19, **0 off-chain**, deepest room 47.
- An independent exact tree to weight 11 predicts the room of all 174,774 paid children, with 0 mismatches. Its room-by-room birth counts equal 464's census at every weight 2..11.

This promotes 464's "on-chain law" from COMPUTER-ASSISTED to PROVED, and promotes its mechanism from HEURISTIC to PROVED. One consequence: 464's renewal identity f_n = 1 + Σ a_i f_(n−1−i) is now a theorem for every n, not just n ≤ 60. Every state is a chain point, and from g₀ the first chain step where letter 1 kills is exactly where the count splits.

## E1. Could a pruning bound close weight 24? (`raw/E1_gain_K11.txt`, `raw/E1_gain_K13.txt`)

**The obstruction (PROVED).** Any bound U(s, x) that depends only on the number of bits left and the cell state must be infinite, because letter 0 is legal from every state and a run of zeros lives forever. The finite life of a real integer comes from its exact k, whose parities eventually produce a fatal 1. A sound bound has to look at k, and the only exact way to do that is to walk the integer, which is the enumeration itself.

**How big the gains get (COMPUTER-ASSISTED, exact tree to weight 13, 1.08M integers).**

| weight w | 1 | 3 | 5 | 7 | 9 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|
| H_max(w) | 4 | 22 | 47 | 74 | 96 | 117 | 127 | 134 |
| max post-top life | 3 | 13 | 17 | 26 | 39 | 38 | 43 | 48 |
| max one-bit gain | 6 | 21 | 26 | 25 | 37 | 42 | 43 | |

Over all nodes of that tree, the best gain from s more bits is 43, 56, 62, 69, 78, 89, 106, 109, 119, 126, 128, 130 for s = 1..12.

**The fitted bound fails.** Take U(s) = the largest s-bit gain seen in the weight-10 tree and apply it to every (node, s) of the weight-13 tree: **51 false prunes**. At weight 11 against weight 8 it is 58. The gains keep climbing with weight. For weight 24 itself, the 275 witness has a post-top life of 52, compared with 5 for the 258 record.

**Verdict.** A sound pruning bound is OPEN, and the route through local bounds is closed. Any sound bound has to carry the exact k of the node, which means doing the walk. The queue's own fallback applies.

## E2. The weight-24 slice (`raw/E2_K24_slice.txt`)

**Incumbent.** 438's lookahead beam (W = 16384, already on disk) has weight 24 at T = 275. `verify493.py` re-walks the witness in exact rationals: T = 275, and every prefix reaches past its next bit, so it is a legal tree member. The 258 record re-walks to 258. A wider W = 65536 beam was not rerun: at W = 16384 the beam took 267 s, and the exact slice below is the stronger use of the time.

**The slice.**
- The engine is 464's exact engine: 5-limb exact state, interval fast paths with exact fallbacks (2,311 leaf-level and 25,587 two-level, all resolved exactly).
- It ran at K = 24, split at weight 8, with the stem task `0 2 4 5 24 37 61 70` (shared by both records) first and a 1000 s start deadline.

| | covered | full tree (464) | share |
|---|---|---|---|
| weight-8 tasks | 1,818 | 4,255 | 42.7% |
| weight-23 integers | 25,338,693,129 | 61,934,488,325 | 40.9% |
| weight-24 integers | 76,015,797,634 | 185,802,869,624 | **40.91%** |
| weight-23 max | 258 (the record) | 258 | |
| weight-24 max | **275**, one integer (the beam witness) | ≥ 275 | |

The top of the weight-24 histogram in the covered part: 256 (3 integers), 257 (1), 259 (1), 260 (4), 262 (1), 267 (1), **275 (1)**. The record stands 8 steps clear of everything else covered.

**Reading it (HEURISTIC).** The 275 witness leaves the 258 record's path at bit 21: it takes 213, 216, 218, 222 where the record takes 215, 221, 252. It wins on post-top life (52 against 5), not on a high last bit. If H_max(24) is bigger than 275, the integer that does it sits in the other 59% of the tree. The covered histogram makes that look unlikely: a single outlier, with the runner-up at 267.

## Verification

`python3 -I -B scripts/verify493.py` gives **14/14 PASS** (`raw/verify.txt`). The checks:
- a byte-for-byte rerun of P0;
- closure;
- the 464 census;
- 0 room mismatches;
- room counts equal the census;
- the exact walks of both witnesses and the prefix legality of the 275 witness;
- the false-prune count;
- post-life growth;
- the slice's completion record, its maximum, and an exact re-walk of the slice's champion.

Lethal controls:
- dropping the cap pushes 1/2 off the chain;
- the naive room rule fails at a fatal step.

The harness selftest is in `raw/harness.txt` and the name scan in `raw/namescan.txt`.

## Claim ledger

| claim | tag |
|---|---|
| closure lemma; every state of every walk is a chain point; every newborn is on the chain, in the room the rule names | PROVED |
| 0 off-chain among 860,234,646 births (w ≤ 19); 0 room mismatches among 174,774 paid children (w ≤ 11) | COMPUTER-ASSISTED |
| 464's renewal identity holds for every n | PROVED (consequence of closure) |
| no bound in (bits left, cell state) alone can be sound | PROVED |
| fitted remaining-bit bounds make false prunes (51 at weight 13) | COMPUTER-ASSISTED |
| a sound pruning bound U(r, k) cheaper than walking | OPEN |
| H_max(24) ≥ 275 (exact witness) | COMPUTER-ASSISTED |
| over 40.91% of weight-24 integers (the champions' stem first), the max is 275, unique; runner-up 267 | COMPUTER-ASSISTED |
| H_max(24) = 275 over all N | OPEN (59% of the tree not run; about 25 more minutes on 4 cores) |

## Next doors

1. **Finish weight 24.** The run prints the SKIPPED tasks, and the remaining 2,437 tasks need about 25 minutes of wall time on 4 cores. Feed the file back as the priority list and it resumes exactly where it stopped.
2. **Prune on the exact k.** The closure lemma suggests one sound idea. Before descending into a node, walk its free path to its death T. Every descendant agrees with that path up to its first added bit, so descendants only gain through post-top life after a bit placed below T. Bounding that by the weight-(w+1) post-life record, carried up from the finished weight-23 data, is a sound recursive bound. Testing whether it cuts enough is the next build.

---

# Build 494: the open count beats q/2 on 5/4, 7/4 and 9/8 (PROVED), and 5/4 and 9/8 keep every word in one piece

**Folder:** `openpiece494/`. **Read-only deps:** `resabovehalf_465/` (the point automaton, the class counter `tube465.py` used as an independent check), `widthphase439/`, `closeddrip392/`, `reposync411/`, `harness294/`.

## Scripts

| script | what it does |
|---|---|
| `scripts/renew494.py` | exact first-return counts to an anchored reference piece [d, d + ℓ), and the renewal certificate Σ f(k)(2/q)^k > 1 |
| `scripts/pieces494.py` | full exact enumeration of the open tube at any width. Per depth: S_open, total live length, pieces per word (max and histogram), max \|U_w\|, half-integer landings of left ends |
| `scripts/verify494.py` | 14 checks: exact certificates, reruns, the relabelling lemma, the one-piece property, agreement with 465's counter, lethal control |

## Headlines

1. **Open growth > q/2, unconditionally (PROVED + COMPUTER-ASSISTED, exact rationals).** The relabelling lemma turns "returns to a reference piece" into a renewal lower bound. The exact certificates:

   | p/q | reference | depth | certificate Σ f(k)(2/q)^k | open growth ≥ | q/2 |
   |---|---|---|---|---|---|
   | 5/4 | full cell [d, d + 1/2) | 14 | 2441/2048 = 1.1919 | **2.0656** | 2 |
   | 7/4 | full cell | 10 | 6549/512 = 12.79 | **3.3428** | 2 |
   | 9/8 | anchored [d, d + 1/16) | 13 | 16949359/16777216 = 1.0103 | **4.00616** | 4 |

   This discharges the condition 465 left open on the growth side.
2. **For p = q + 1 (5/4 and 9/8) every surviving open word's live set is a single interval, at every depth (PROVED).** So route 1's question "how many cells can one word occupy?" has the answer **one**. The bound fails for 7/4, which reaches 6 pieces, and the lethal control confirms it.
3. **Births are at most one per word per step, and right ends can never touch (PROVED for p odd, q even).** With the one-piece lemma and an "every open point has exactly q/2 children" lemma, this gives an unconditional bound:

     S_closed(n)/S_open(n) ≤ 1 + 2n/q  on 5/4 and 9/8 (PROVED).

   The ratio grows at most linearly. Finiteness needs one more input, uniform window growth (see below), so **c_closed/c_open < ∞ stays CONDITIONAL**, now on a much narrower condition.
4. **E2: at w = 5/9 on 3/2, words carry up to three pieces, not two (COMPUTER-ASSISTED to n = 30).** The mix settles at 70.7% one piece, 24.2% two and 5.1% three, which is 1.3437 pieces per word. S_open(30) = 8,972,477 reproduces 465.

## P0. The relabelling lemma and the renewal bound

**The tube.** A live offset δ moves by δ ↦ (pδ − e)/q for a letter e ∈ {0, …, q−1}. It must stay inside one of the open windows [d, d + 1/2), d ∈ ℤ. A word's live set U_w starts at [0, 1/2), and S_open(n) counts the words of length n with U_w nonempty.

**Relabelling lemma (PROVED).** Shift a whole live set by an integer D: δ ↦ δ + D. Then (p(δ + D) − e)/q = (pδ − e′)/q − k, where e′ = (e − pD) mod q and k is an integer. The windows are invariant under integer shifts, so letter e on the shifted set does exactly what letter e′ does on the unshifted set, up to a shift. Induction on length gives a bijection between the surviving words from X + D and those from X. In particular, **from any anchored piece [d, d + ℓ), the tree of surviving continuations is a relabelled copy of the tree from [0, ℓ).** `verify494.py` checks this on 9/8 with ℓ = 1/16 (d = 0..9, depth 6) and on 5/4 with full cells (d = 0..9, depth 9).

**Monotonicity (PROVED).** A bigger live set keeps every continuation a smaller one keeps.

**The renewal bound.** Start from [0, ℓ). Let f(k) be the number of words of length k whose live set contains an anchored piece [d, d + ℓ) for the first time at step k. Concatenating such blocks, each read through the relabelling of the lowest anchored piece found, gives distinct surviving words: decoding a word block by block is deterministic. So

  S_open(n) ≥ C(n),  C(n) = Σ_k f(k) C(n − k),  C(0) = 1.

C grows at the root λ\* of Σ f(k) x^(−k) = 1, and truncating at depth K only lowers λ\*. **Certificate:** Σ_(k ≤ K) f(k)(2/q)^k > 1 implies λ\* > q/2, and that is an exact rational inequality.

**Choosing the reference.** On 9/8 a full cell is a rare target. With ℓ = 1/2 the certificate is only 0.27 at K = 11, and f(k) grows about 3.7× per step, slower than 4, so it would never cross 1. Shrinking the reference to ℓ = 1/16 makes returns frequent, since a cut at a window's left edge makes an anchored piece. The certificate then climbs 0.62, 0.70, 0.77, … and crosses 1 at K = 13, after 194 s and 1.2·10⁸ unfinished words. The scan over ℓ ∈ {1/2, 1/4, 1/8, 1/16, 3/32, 1/32} at K = 7..9 picked 1/16.

**Result (`raw/E1_renew_*.txt`).**
- 5/4: f = 1, 0, 1, 0, 1, 2, 4, 10, 24, 52, 123, 308, 754, 1788. The certificate is 2441/2048, so **λ_open ≥ 2.0656 > 2**.
- 7/4: **λ_open ≥ 3.3428 > 2**, with a large margin.
- 9/8 (ℓ = 1/16): f = 1, 0, 1, 20, 81, 207, 1025, 5439, 20979, 78706, 323096, 1334411, 5345936. The certificate is 16949359/16777216, so **λ_open ≥ 4.00616 > 4**.

The measured growth rates are 2.520, 3.497 and 4.756. The certified bounds sit below them, as they must.

## E1. Route 1: how big is one word's live set?

**One-piece lemma for p = q + 1 (PROVED).**
- Suppose U_w = [a, b) ⊂ [d, d + 1/2) is one interval. Its image under a letter is [A, B) with B − A = (p/q)(b − a) ≤ p/(2q).
- To meet two windows the image must cover a whole gap: A < d′ + 1/2 and B > d′ + 1. That forces (p/q)(b − a) > 1/2, so b − a > q/(2p) and frac(a) < 1/2 − q/(2p). It also forces A ∈ (d′ + 1 − p/(2q), d′ + 1/2).
- But A = (pa − e)/q with frac(a) < 1/2 − q/(2p), so frac(A) lies in ∪_k [k/q, k/q + p/(2q) − 1/2).
  - For 5/4 those are [k/4, k/4 + 1/8), which miss (3/8, 1/2).
  - For 9/8 they are [k/8, k/8 + 1/16), which miss (7/16, 1/2).
- So the image meets at most one window, and the live set stays one interval forever. ∎

The full enumerations agree: max pieces = 1 at every depth, to n = 14 on 5/4 and n = 9 on 9/8 (`raw/E1_pieces_5_4.txt`, `raw/E1_pieces_9_8.txt`). They also confirm the exact identity total live length = (p/2)^n·(1/2) at every depth. 7/4 has p > q + 1 and splits words into up to 6 pieces (1.25 per word on average), which is the lethal control.

**Max |U_w| (MEASURED).** The largest single live set shrinks against the trivial ceiling (p/q)^n/2: on 5/4 the ratio falls 0.134, 0.107, 0.086, 0.069, 0.055, 0.044 at n = 9..14, about ×0.8 per step. So route 1's bound S_open ≥ L_n / max|U_w| beats q/2 numerically too. Proving that decay would mean bounding the largest live set, which is harder than the renewal route, so this build used the renewal as its proof.

## The closed side: what is now PROVED, and what is still conditional

**Right ends never touch (PROVED, p odd and q even).**
- Every right end has the form odd/(2q^j): it starts as d + 1/2, and the image of odd/(2q^j) is (p·odd − 2eq^j)/(2q^(j+1)), whose numerator is again odd.
- For j ≥ 1 such a number is never an integer or a half-integer, and a window cut puts a right end back at d + 1/2.

So closed and open differ only through **left ends landing exactly on a half-integer d′ + 1/2**. There the closed window keeps an isolated point and the open window drops it. A given left end does that for at most one letter. With one piece per word, **births at step t are at most S_open(t − 1)** (PROVED on 5/4 and 9/8).

**Open points have exactly q/2 children (PROVED).** The q candidates (px − e)/q are spaced 1/q apart mod 1. A half-open window of length 1/2 holds exactly q/2 of them, whatever the offset. So any nonempty open word has at least (q/2)^k continuations of length k, which gives S_open(n) ≥ S_open(t − 1)·(q/2)^(n − t + 1). A born point is a half-integer, so it is a non-integer point, and by 465 its closed point tree has exactly (q/2)^m words of length m.

**Putting it together (PROVED on 5/4 and 9/8):**

  S_closed(n) − S_open(n) ≤ Σ_(t=1..n) S_open(t − 1)·(q/2)^(n − t) ≤ Σ_t (2/q)·S_open(n) = (2n/q)·S_open(n).

So **S_closed/S_open ≤ 1 + 2n/q**: the ratio grows at most linearly, never exponentially.

**The last gap (CONDITIONAL).** Making the ratio bounded needs **uniform window growth**: S_open(n) ≥ c·μ^(n−t)·S_open(t) for some μ > q/2 and all t ≤ n. Then the sum above is geometric. The renewal gives μ = λ\* for every word that carries an anchored reference piece, but not for words whose single piece is tiny and unanchored. The data says the ratio has already flattened (465: 1.643 at n = 14 on 5/4, with increment ratios near q/p). A proof needs a lower bound on the share of words carrying an anchored piece at every depth. That is the next door.

## E2. The piece structure at w = 5/9 on 3/2 (`raw/E2_pieces_3_2_w5_9.txt`)

The open tube at w = 5/9 was enumerated exactly to n = 30, which is 8,972,477 words at n = 30 and matches 465's count.

| n | S_open | growth | pieces per word | 1 piece | 2 pieces | 3 pieces |
|---|---|---|---|---|---|---|
| 24 | 415,837 | 1.6686 | 1.3437 | 70.7% | 24.2% | 5.06% |
| 27 | 1,931,635 | 1.6685 | 1.3437 | 70.7% | 24.2% | 5.06% |
| 30 | 8,972,477 | 1.6685 | 1.3437 | 70.7% | 24.2% | 5.06% |

**What it says (COMPUTER-ASSISTED to n = 30; the limit shares are MEASURED).**
- 465 called this "two pieces". It is really **up to three**. A piece of width ≤ 5/9 is stretched by 3/2 to at most 5/6 and can straddle one gap of width 4/9, and two straddling pieces can sit side by side in one word's image.
- The mix locks in within about 20 steps and then does not move in the fourth decimal.
- The largest live set shrinks against (3/2)^n·(5/9) by about 0.67 per step. The live sets stay a dust of at most three short intervals.

This is the state space that a closed-form 5/9 ratio would have to run on: a three-piece automaton rather than 438's single renewal chain. Writing that automaton is OPEN.

## Verification

`python3 -I -B scripts/verify494.py` gives **14/14 PASS** (`raw/verify.txt`). The checks:
- all three certificates recomputed exactly from the raw first-return counts;
- byte-for-byte reruns of 5/4 and 7/4, and of the first 10 levels of the 9/8 run;
- the relabelling lemma on two maps;
- one piece per word and the exact length identity on 5/4 and 9/8;
- open counts equal to 465's independent class counter (5/4 to n = 9, 9/8 to n = 6);
- both E2 checks.

The lethal control is 7/4, where p > q + 1 and words split into several pieces. The harness selftest is in `raw/harness.txt` and the name scan in `raw/namescan.txt`.

## Claim ledger

| claim | tag |
|---|---|
| relabelling lemma; monotonicity; renewal lower bound S_open ≥ C(n) | PROVED |
| open growth ≥ 2.0656 (5/4), ≥ 3.3428 (7/4), ≥ 4.00616 (9/8), so > q/2 on all three | PROVED + COMPUTER-ASSISTED (exact certificates) |
| for p = q + 1 every open word is a single interval | PROVED |
| right ends never touch; births ≤ one per word per step (5/4, 9/8) | PROVED |
| every open point has exactly q/2 children | PROVED |
| S_closed/S_open ≤ 1 + 2n/q on 5/4 and 9/8 | PROVED |
| c_closed/c_open < ∞ on 5/4 and 9/8 | CONDITIONAL (on uniform window growth; growth > q/2 itself is now PROVED) |
| max \|U_w\| decays about 0.8× per step against (p/q)^n/2 on 5/4 | MEASURED |
| at w = 5/9 on 3/2: at most 3 pieces; mix 70.7 / 24.2 / 5.1% | COMPUTER-ASSISTED (n ≤ 30) / MEASURED (limit) |

## Next doors

1. **Uniform window growth.** Show that a fixed share of words at every depth carries an anchored piece of length ≥ 1/16. A one-piece word gets anchored every time its image is cut at a left edge, so this looks like another small renewal. It would turn the linear bound into c_closed/c_open < ∞.
2. **The three-piece automaton for 5/9.** Track (pieces, positions mod the window) as a finite-type state. The stable 70.7 / 24.2 / 5.1 split says the chain mixes fast.

---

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

---

# Build 496: reson98_496, three mirror machines, one free dial each, and the near-integer trigger put on trial

**Read-only deps:** `parkfree467/` (the tank DFS rule and its raw tables, used for regression), `tankdisp435/`, `gapblock430/` (the B₅ map T(4a + r) = 5a + r + 1 and its mirror), `reposync411/`, `harness294/`.

## The short version

1. **7/4 gets its mirror machine, and it is forced (PROVED).** Write the 7/4 map as T(4a + r) = 7a + f(r) with letters r ∈ {1, 3}. Ask it to keep B₅'s two negative fixed points, −3 and −1. That pins f = (4, 6), i.e. T(4a + r) = 7a + r + 3, and then the mirror z ↦ −4 − z comes for free. It commutes with T and swaps the letters. The B₅-style shift f(r) = r + 1 on 7/4 has no letter-swapping mirror at all (checked for every c ≡ 0 mod 4 in [−400, 400]).
2. **One law for all three machines (PROVED, then checked to B = 36).** Every machine here has the same skeleton: a mirror φ(z) = c − z, two negative fixed points that the mirror swaps, generic tapes paired as m ↔ q^B + c − m with tanks C ↔ p^B + c − C, and the two constant tapes as the only edge tapes, with tanks p^B + e. Squeeze that through mod 4 and you get, with h = 2^(B−2):

   | machine | box | (n₀, n₁, n₂, n₃) − h | free channel |
   |---|---|---|---|
   | 9/8 (c = −14) | every B ≥ 2 | (x + 1, −x, −x, x − 1) | (+, −, −, +) |
   | 5/4 (c = −4) | every B ≥ 2 | (y + 1, y, −y, −y − 1) | (+, +, −, −) |
   | 7/4 (c = −4) | B even | (y + 1, y, −y, −y − 1) | (+, +, −, −) |
   | 7/4 (c = −4) | **B odd** | (y + 1, −y − 1, −y, y) | (+, −, −, +) |

   The 7/4 law **flips its shape with the parity of B**, because 7^B ≡ (−1)^B mod 4 decides whether the mirror pairs residues 0↔1, 2↔3 or 0↔3, 1↔2. Each machine and box has exactly **one free dial**. The other two mod-4 channels are pinned by the mirror.
3. **The minus-one law is universal here (PROVED).** All three machines have exactly **2^(B−1) − 1 odd tanks** at every B ≥ 2, not just B₅. The reason is that K = p^B + c is always odd (so every generic pair holds one odd tank), and both edge tanks p^B + e are even.
4. **Yes, and, on the brief's B₅ hunch.** It's right that B₅'s parity channel can only resonate as cancelling prefix splits. But that's true of **every** pinned channel on all three machines, and B₅ still has a free channel, bit 1 of the tank, which can surge globally. Exact counts to B = 36 say it never does. The largest free tilt for B ≥ 11 is |y|/√2^B = 0.12 (B = 14). The cancelling parity splits on B₅ peak at 2.25 coin units (B = 20, prefixes 11 vs 33).
5. **9/8 at B = 25 is still the only global surge on any of the three machines (COMPUTER-ASSISTED, B = 11..36).** Next loudest in a free channel is 7/4 at B = 23 (+0.75·√2^B).
6. **The near-integer trigger does not survive the other two machines (MEASURED).** Rank correlation between the prefix-tilt spread σ_prefix(B) and ‖(p/q)^B‖ runs the *wrong* way on 5/4 (+0.28) and 7/4 (+0.36), and is flat on 9/8 (+0.06). Pooled over 69 boxes it is +0.21, with one-sided p = 0.96. The loudest 5/4 and 7/4 boxes sit near **half-integers**, not integers: (5/4)^22 = 135.525 and (7/4)^28 = 6,383,595.549. The nearest-integer 5/4 box, B = 28 with ‖(5/4)^28‖ = 0.012, is dead quiet (σ = 0.05). What does predict loudness is plain size: on every machine, σ_prefix falls with B (rank −0.58 to −0.63).

Folder: `reson98_496/` (`scripts/`, `raw/`, this file).

---

## P0: the mirror laws, shop version (`scripts/machines496.py`, `scripts/p0_496.py`, `raw/P0_mirror.txt`)

**The machines.** Each one reads the lowest base-q digit d of z (only two letters are legal), drops it, multiplies what's left by p, and adds f(d):

- 9/8: q = 8, letters {3, 7}, f = (4, 9). This is 467's rule.
- 5/4: q = 4, letters {1, 3}, f = (2, 4). This is 430's T(4a + r) = 5a + r + 1.
- 7/4: q = 4, letters {1, 3}, f = (4, 6). This is new: T(4a + r) = 7a + r + 3.

**Why 7/4 must be (4, 6).** A fixed point on letter 1 means 4a + 1 = 7a + f(1). Putting it at −3 (a = −1) gives f(1) = 4. A fixed point on letter 3 at −1 (a = −1) gives f(3) = 6. That's the whole choice.

**The mirror.** For φ(z) = c − z to swap the letters on a q = 4 machine you need c ≡ 0 mod 4. Then c − (4a + r) = 4(c/4 − a − 1) + (4 − r), and asking T(φz) = c − T(z) collapses to one equation:

  f(1) + f(3) = p − c(p − 4)/4.

B₅: 2 + 4 = 5 + 1 ✓ at c = −4. 7/4: 4 + 6 = 7 + 3 ✓ at c = −4. So 7/4 shares B₅'s mirror exactly, and the mirror swaps the two fixed points (−4 − (−3) = −1).

**The pairing** works the same as in 430 and 467:
- **Shift rule.** Adding q^B·j to a start adds p^B·j to the tank.
- **Generic tapes.** A tape with start m ≤ q^B + c − 1 has its mirror tape at start q^B + c − m, with tank p^B + c − C.
- **Edge tapes.** Starts inside (q^B + c, q^B) follow a B-step tape only if they shadow a negative fixed point. On every machine those are exactly the two constant tapes, with tanks p^B + e.

So n_r − n_(K−r) = Σ_e ([r ≡ p^B + e] − [r ≡ e]) mod M, for any modulus M, with K = p^B + c. The mod-4 table above is the M = 4 shadow.

**Checks (all PASS).**
- Commutation and letter swap on every |z| ≤ 20,000.
- Mirror start and mirror tank of every tape, B = 2..14.
- The two edge tapes are exactly the constant tapes.
- The mod-4 law and the general-M law for M = 8, 12, 16, 25, 49 and 81.
- Brute force over every m < q^B (B ≤ 6 for 9/8, B ≤ 9 for 5/4 and 7/4) equals the DFS tape list.
- The odd count is 2^(B−1) − 1 on every machine.

## E1: exact counts and prefix splits to B = 36 (`scripts/tank496.c`, `scripts/e1_496.py`, `raw/E1_*`)

**The engine.** It is 467's DFS with the machine as a parameter. It carries the tank of the minimal start and p^t, forces each next base-q digit of the start from the next letter, and tallies C mod 4 at every depth and per 12-digit prefix. Exact in u128. 2^37 nodes per machine, **230 s each on 4 threads**. On 9/8 it reproduces 467's counts and its full 4,096-prefix table bit for bit for B ≤ 36.

**Three characters of the tank mod 4.** Each prefix gets three tilts:
- par = (+, −, +, −) is the parity of the tank;
- bit1 = (+, +, −, −) is the tank's second bit;
- prod = (+, −, −, +) is their product.

The mirror sends each prefix to its complement (every letter swapped). The **free channel** gives equal tilts on complementary prefixes. The **two pinned channels** give opposite tilts, so globally they cancel except for the two constant prefixes, where the edge tapes sit. This was checked on the whole 4,096-prefix table for every B = 12..36 and every machine, with zero exceptions outside the constant prefixes.

**Free tilts (y_B, or x_B on 9/8), as a fraction of √2^B, selected boxes:**

| B | 14 | 15 | 20 | 22 | 23 | 24 | 25 | 28 | 34 | 35 |
|---|---|---|---|---|---|---|---|---|---|---|
| 9/8 | +0.016 | −0.039 | +0.041 | −0.068 | +0.008 | −0.009 | **+4.257** | +0.040 | −0.002 | −0.006 |
| 5/4 | +0.117 | +0.033 | −0.080 | −0.027 | −0.027 | −0.034 | −0.012 | +0.008 | −0.039 | −0.010 |
| 7/4 | −0.031 | +0.403 | +0.004 | −0.019 | **+0.752** | −0.164 | +0.024 | −0.120 | +0.001 | +0.026 |

**Cancelling (hidden) splits by 2-digit prefix,** where H₂ is the largest |prefix tilt| over the coin scale √2^(B−2):
- **9/8, B = 25:** H₂ = 16.5, and it lives in a **pinned** channel. The bit1 tilt by prefix 33, 37, 73, 77 is −47,852, +29,474, −29,474, +47,854. So the surge doesn't only tilt the free dial; it also drives a huge cancelling split in a channel that can't show globally.
- **9/8, B = 35:** 467's hidden resonance is reproduced in the free channel. Halved, it reads −52,433, +51,255, +51,255, −52,433. Small correction to 467's wording: the two sides are 52,433 and 51,255, not ±52,433. Their difference is exactly 2·x₃₅ = −2,356.
- **5/4 (B₅), parity channel:** the largest cancelling split is 2.25 coin units, at B = 20: −1,148 (prefix 11) vs +1,150 (prefix 33). 4-digit splits peak at 2.02, also at B = 20.
- **7/4, parity channel:** the largest cancelling split is 2.88 coin units, at B = 18 (−736, −654, +654, +738).

**Fine ripples that cancel at coarse scale.** The loudest σ at the 12-digit scale on any machine is **5/4 at B = 22, σ = 5.26 coin units**. Yet its 2-digit split is only 0.12. The tilt there is a fine-grained ripple that washes out after 4,096 → 4 merging. The 9/8 boxes B = 18–20 (σ ≈ 3.5–3.8, H₂ ≈ 0.1) are the same kind of thing, and so is 7/4 at B = 28 (σ = 1.89). B = 25 on 9/8 is the only box that is loud at **every** scale.

## E2: the near-integer trigger on trial (`raw/E2_corr.txt`)

For each machine and each B = 14..36, I took:
- σ_prefix(B): the spread of the free-channel tilt over the 4,096 twelve-digit prefixes, in coin units. I also took the pinned channels, and H₂.
- ‖(p/q)^B‖: the exact distance to the nearest integer, and to the nearest a/k with k ≤ 4.

I then ran Spearman rank correlation against a seeded 20,000-shuffle permutation test, one-sided (a real trigger means *small* distance goes with *big* σ, so negative rho).

| machine | σ_even vs ‖·‖ to ℤ | p (one-sided) | σ_even vs ‖·‖ to a/k | σ_even vs B (size control) |
|---|---|---|---|---|
| 9/8 | +0.059 | 0.61 | −0.141 (p = 0.26) | −0.580 |
| 5/4 | +0.280 | 0.90 | +0.146 (p = 0.75) | −0.623 |
| 7/4 | +0.358 | 0.95 | +0.018 (p = 0.54) | −0.630 |
| pooled (69 boxes) | +0.206 | 0.96 | | |

**Reading.**
- On 9/8, B = 25 is the nearest-integer box (‖·‖ = 0.0026) *and* the global surge. But the next nearest boxes, B = 23 (0.014) and B = 28 (0.056), are quiet (σ = 0.15 and 0.10).
- On 5/4, the nearest-integer box is B = 28, (5/4)^28 with ‖·‖ = 0.012, and it is the quietest kind of box (σ = 0.05, H₂ = 0.09). The loud ones are near half-integers or quarter points: B = 22 at 135.525, B = 16 at 35.527, B = 14 at 22.737, B = 20 at 86.736.
- On 7/4, the nearest-integer box is B = 19 (‖·‖ = 0.061), and it is quiet (σ = 0.10). The loud ones are B = 28 (frac 0.549), B = 17 (0.878) and B = 22 (0.596).
- What every machine agrees on is **size**: loudness falls with B, with medians around 0.5–0.66 for B ≤ 24 and 0.10–0.15 for B ≥ 25.

**Verdict.** As a *law*, "(p/q)^B near an integer triggers the carry tank" has no support beyond the single 9/8 B = 25 event (MEASURED). As a *one-off*, B = 25 is still special: it's loud at every scale, and it's the only global surge in 78 boxes (B = 11..36) over three machines. So the coincidence stays on the books as HEURISTIC with one witness. "Yes, and" for the next swing: the half-integer clustering on 5/4 is four boxes out of 23. It is suggestive, I didn't pre-register it, and it would need its own test.

## Controls

- **Regression:** the 9/8 counts and the 4,096-prefix table for B ≤ 36 equal 467's raw bit for bit.
- **Independent engine:** a Python forced-digit DFS (`machines496.py`) equals the C engine's counts on all three machines for B = 2..14, and its prefix tables for B = 12..14.
- **Brute force:** every m < q^B for small B equals the DFS tape list.
- **Lethal control (no mirror):** the 7/4 map with f = (2, 6) breaks the closed form on 7 out of 7 boxes, B = 6..12. The B₅-style shift f = r + 1 on 7/4 has no letter-swapping mirror.
- **Lethal control (channels):** the complement symmetry of the prefix tilts fails nowhere except the two constant prefixes. A wrong channel assignment would fail everywhere.
- `scripts/verify496.py` gives **13/13 PASS**. The harness selftest is in `raw/harness.txt`.

## Claim ledger

| Claim | Tag |
|---|---|
| 7/4 map T(4a + r) = 7a + r + 3 is forced by the fixed points −3, −1, and has the mirror −4 − z | PROVED (+ checked on \|z\| ≤ 20,000) |
| Mod-4 laws for 9/8, 5/4, 7/4 (7/4 alternates with B parity); general-M mirror law | PROVED (+ every tape B ≤ 14; counts B ≤ 36) |
| Odd-tank count 2^(B−1) − 1 on all three machines | PROVED (+ B ≤ 36) |
| Pinned channels can only resonate as cancelling prefix splits; free channel symmetric on complementary prefixes | PROVED (+ every prefix, B = 12..36) |
| Exact counts and 12-digit prefix tables for all three machines, B ≤ 36 | COMPUTER-ASSISTED |
| 9/8 B = 25 is the only global surge (> √2^B) on any machine, B = 11..36 | COMPUTER-ASSISTED |
| 9/8 B = 25 also drives a 16.5-coin cancelling split in the pinned bit1 channel | COMPUTER-ASSISTED |
| B₅ parity splits peak at 2.25 coin units (B = 20); 7/4 at 2.88 (B = 18) | COMPUTER-ASSISTED |
| σ_prefix does not track ‖(p/q)^B‖ on any machine; it tracks B | MEASURED |
| B = 25's near-integer coincidence as a cause | HEURISTIC (one witness) |
| Loud B₅ boxes cluster near half- and quarter-points | HEURISTIC (post hoc, 4 boxes) |
| A polynomial-time formula for the free tilt | OPEN |

## Files

- `scripts/machines496.py`: the three machines and the exact Python tape engine.
- `scripts/p0_496.py`: the mirror proofs' checks.
- `scripts/tank496.c`: the parametrized u128 counter (`gcc -O3 -fopenmp`).
- `scripts/e1_496.py`: the tilt analysis and the E2 correlation.
- `scripts/verify496.py`: the verifier.
- `raw/P0_mirror.txt`, `raw/E1_m{98,54,74}_counts.txt`, `raw/E1_m{98,54,74}_prefix.bin`, `raw/E1_tilts.txt`, `raw/E1_hidden.txt`, `raw/E2_corr.txt`, `raw/E1_summary.json`, `raw/E1_times.txt`, `raw/verify.txt`, `raw/harness.txt`, `raw/namescan.txt`.

---

# Build 497: streambeam497, a streaming W = 131,072 beam, and the exact B₃,₂ cone census to B = 66

**Read-only deps:** `diversebeam468/` (`cbeam468.c` copied into `scripts/cbeam497.c`, `tree468.c` logic copied into `scripts/tree497.c`, and its raw runs used for regression), `cbeam431/` (`rep1024.txt` replica), `lineage408/` (previous floors), `b32cone433/` (the record equation), `collatzjump345/` (`verify345.py` run read-only with `-I -B`), `reposync411/`, `harness294/`.

## The short version

1. **The streaming beam works, and it's exact (COMPUTER-ASSISTED).**
   - Children are now built parent block by parent block. Every parent's exact state is freed as soon as its last child exists, and parents with no surviving child are freed straight after the cut. The candidate pool is now sized exactly instead of NB·(w1 + 1).
   - At **W = 1024** it reproduces 431 on all 146 levels (L and bits).
   - At **W = 65,536** it reproduces 468's run on all 146 levels.
   - W = 65,536 peak RSS fell from **782 MB to 459 MB**, and the run is faster too: 253 s against 405 s.
   - The brief's 420 MB target is **not met**, but it's close. Why the gap: the pool (8.7M candidates × 17 bytes) and one generation of states now overlap during scoring, and that overlap is the new floor.
2. **W = 131,072 ran to K = 150 in 498 s, and L(150) = 23,379 (COMPUTER-ASSISTED).** That's +115 over W = 65,536. Peak RSS was **852 MB**: under twice the old W = 65,536 figure, but over the 800 MB target (NOT MET by 52 MB, for the same pool-plus-states reason).
3. **79 new floors, K = 42..150, all certified.** `verify345.py` gives **ALL OK** on every one. Gains run from +2 to +276 steps over the best earlier floor at the same K. The new top floor is **Emax(150) ≥ 23,379**.
4. **The late slope stays flat (MEASURED).**

   | W | L(150) | slope K = 50..150 | slope K = 100..150 | slope K = 125..150 |
   |---|---|---|---|---|
   | 32,768 (431) | 23,203 | 160.8 | 161.4 | 159.6 |
   | 65,536 (468) | 23,264 | 160.8 | 162.2 | 161.1 |
   | **131,072** | **23,379** | 161.8 | **160.8** | 161.2 |

   Another doubling, and the late slope didn't move up. It sits at **≈ 161 ± 1**, well under the 178.15 random-bit saddle. So "yes, and": the plateau is real across two doublings. The extra width buys length **in the middle** (+230 over W = 65,536 at K = 75), and that lead then coasts (+183 at K = 100, +114 at K = 125, +115 at K = 150). Width finds better early stems; it doesn't steepen the climb.
5. **The cone census engine is 3.3–3.7× faster, and the exact census now reaches B = 66 (COMPUTER-ASSISTED).** The speed-up came from computing the next block directly instead of searching for it. Also, 128-bit seeds, a finer frontier and an overflow guard. 468's engine already ran on 4 threads, so the brief's "4 threads → 4×" was already spent. The new speed came from the inner loop instead.
   - **Tmax(65) = 57**, same champion as B = 62–64.
   - **Tmax(66) = 61**, a jump of +4, at the 66-bit champion **61,454,877,920,834,717,463** (23 tape + 38 ring returns, ring/B = 0.576).
6. **The T^(−3/2) record equation holds to B = 66 (MEASURED).** Over every exact box B = 33..66, the mean of Tmax − T\* is **−0.05 steps**. B = 66 sits +1.74 above its T\* = 59.26, which is a normal-sized record jump (B = 35, 36 and 49 jumped by +2.1 to +2.5). **B = 67..72 is OPEN and priced.** Nodes grow 1.52× per bit, so B = 68 costs about 27 minutes and B = 72 about 2.4 hours on 4 threads. Monotonicity already gives Tmax(72) ≥ 61, against T\*(72) = 65.24.

Folder: `streambeam497/` (`scripts/`, `raw/`, this file).

---

## P0 + E1: the streaming beam (`scripts/cbeam497.c`, `raw/E1_*.txt`)

**What changed, and what didn't.** Scoring, the (S desc, L1 desc, x asc) order, the quickselect cut, the exact child construction and the output format are all byte-for-byte 468's. Three things changed:

1. **Exact pool size.** A parent offers L − t0 + 1 candidates, not w1 + 1. At W = 131,072 that is 19.2M candidates (326 MB) instead of a 559 MB reservation.
2. **Parent-major child building.** A counting sort groups the surviving children by parent, while their rank slots in the new beam are kept. Parents are processed in blocks of 2,048 on 4 threads, and each block's parent states are freed when the block finishes. A freed 2.8 KB parent state is exactly the size the next child needs, so the allocator recycles it in place.
3. **The record's bits are copied before streaming,** because its parent may be gone by print time.

**Where the memory goes now (W = 131,072, K = 150):**
- the scoring pool, about 326 MB;
- one generation of exact states, about 380 MB (131,072 × about 2.9 KB at 23k bits);
- the 3^u tables, about 67 MB;
- bit lists, about 79 MB.

That adds up to the 852 MB measured. The next cut would be a streaming top-W selection during scoring, with a bounded heap and exact tie handling, so the pool never exists in full. That isn't built here.

**Replicas.**
- W = 1024: 146/146 against `cbeam431/raw/rep1024.txt`.
- W = 65,536: 146/146 against `diversebeam468/raw/E1_W65536_peak_cap0.txt`.

One window walk at W = 131,072 ran out of its 768-bit low window and was redone exactly, which is the designed fallback (`fallbacks 1`).

**Certificates.** `scripts/floors497.py` takes the envelope of every earlier source: 408's, 431's and 468's BEST files, plus every beam run in 431 and 468. The W = 131,072 run beats it at 79 levels, all in `raw/BEST_floors497.txt`. `verify345.py` walks each one exactly. Every prefix stays in the cone, step L + 1 leaves it, and the seed is above 2^38. Result: **ALL OK** (`raw/VERIFY_BEST_floors497.txt`).

**The plateau, read honestly.** Three widths over a 4× range give late slopes of 161.4, 162.2 and 160.8, and the K = 125..150 slopes give 159.6, 161.1 and 161.2. If the slope were still climbing at 431's +2.2 per doubling, W = 131,072 would read about 166. It reads 161. I'd call the carry-correlation plateau at ≈ 161 MEASURED over two doublings. Whether it bends up at W ≥ 2^18 is OPEN. The streaming engine would need about 1.7 GB for that and about 17 minutes, so it's cheap to try next.

## E2: the exact B₃,₂ cone census (`scripts/tree497.c`, `scripts/e2_497.py`, `raw/E2_*`)

**The engine.** This is 468's tape tree with the same letters, cone rule (Kb ≤ FL[U], exact table) and tie-breaks. Four changes:
- **Direct block.** The next block is b = (RES − z)·3^U mod 2^dK, since 3^U is its own inverse mod 8. This replaces a search over b.
- **128-bit seed.** The seed register is unsigned __int128, so B can pass 64.
- **Frontier split.** The split depth D is a parameter. D = 14 gives 1.13M tasks for B ≥ 65.
- **Overflow guard and cap.** Every image is checked < 2^123 before a 9z step. A wall-clock cap is checked only before a task starts, and an optional first-task index lets a capped run be finished later.

**Regression.** For B = 16..60, Tmax, the champion and the **node count** all equal 468's table exactly (45 boxes). The speed-up on the same 4 threads is 3.3–3.7×.

**B = 65** is exact in 464 s: Tmax = 57, still 3,543,219,903,243,461,083.

**B = 66** was run as head plus tail:
- **Head.** The capped run covered 1,058,504 of 1,128,448 frontier tasks in 660 s. The dynamic schedule hands tasks out in increasing order and the cap only stops new tasks, so the skipped set is exactly the tail.
- **Tail.** A second run covered tasks ≥ 1,058,504 in 48 s. Its best was 55.
- **Combined:** Tmax(66) = **61**, champion 61,454,877,920,834,717,463, from 9.6·10¹⁰ nodes.

An independent Python walk takes every reported champion to exactly its Tmax.

| B | 56 | 58 | 60 | 62 | 64 | 65 | **66** |
|---|---|---|---|---|---|---|---|
| Tmax (exact) | 50 | 52 | 52 | 57 | 57 | 57 | **61** |
| T\* (record equation) | 49.36 | 51.33 | 53.31 | 55.29 | 57.28 | 58.27 | 59.26 |
| ring/B | 0.536 | 0.552 | 0.517 | 0.548 | 0.516 | 0.508 | 0.576 |

**Reading.**
- Records come in steps: 52 holds for B = 58–61, 57 holds for B = 62–65, then 61 arrives at B = 66. T\* climbs about 0.99 per bit through the staircase, and the census oscillates around it with a mean gap of −0.05 over B = 33..66.
- The ring share oscillates around the predicted 0.526, from 0.508 to 0.576. The B = 66 champion is the most ring-heavy record yet, with 38 ring returns.
- The tape share at B = 66 is 23/66 = 0.348, close to 433's 0.358 per bit.

**The price of B = 67..72 (OPEN).**

| B | 67 | 68 | 69 | 70 | 71 | 72 |
|---|---|---|---|---|---|---|
| nodes (est.) | 1.5·10¹¹ | 2.2·10¹¹ | 3.4·10¹¹ | 5.1·10¹¹ | 7.8·10¹¹ | 1.2·10¹² |
| time on 4 threads | 18 min | 27 min | 41 min | 63 min | 95 min | 145 min |
| T\* | 60.26 | 61.25 | 62.25 | 63.25 | 64.24 | 65.24 |

The brief's T\*(72) ≈ 65.25 checks out at 65.24. Since Tmax(66) = 61 already sits at T\*(68), the next record test is whether B = 67–69 holds 61 or jumps again. The head-plus-tail trick means B = 67–68 can be done in capped slices across sessions.

## Controls

- **Beam replicas:** 146/146 at W = 1024 (431) and at W = 65,536 (468).
- **Certificates:** `verify345.py` gives ALL OK on all 79 new floors.
- **Census regression:** B = 16..60 equal to 468 in Tmax, champion and node count.
- **Brute force:** every X < 2^20 walked in Python equals tree497 at B = 20 (Tmax 14, champion 213,211).
- **Lethal control:** loosening the cone by one bit (Kb ≤ FL[U] + 1) moves the B = 20 record from 14 to 17, so the census really does see the cone rule.
- **Coverage:** the B = 66 head and tail runs partition the frontier exactly (tasks − skipped = first). No overflow anywhere.
- `scripts/verify497.py` gives **13/13 PASS**. The harness selftest is in `raw/harness.txt`.

## Claim ledger

| Claim | Tag |
|---|---|
| Streaming engine reproduces 431 (W = 1024) and 468 (W = 65,536) exactly | COMPUTER-ASSISTED |
| W = 65,536 in 459 MB (was 782); target < 420 MB | NOT MET (close) |
| W = 131,072 to K = 150 in 498 s, 852 MB; target < 800 MB | NOT MET (52 MB over) |
| Emax(150) ≥ 23,379; 79 new certified floors K = 42..150 | COMPUTER-ASSISTED (certified) |
| Late slope plateau ≈ 161 across W = 32,768 → 131,072 | MEASURED |
| Plateau persists for W ≥ 2^18 | OPEN (cheap next step) |
| Exact Tmax(65) = 57, Tmax(66) = 61 (champion 61,454,877,920,834,717,463) | COMPUTER-ASSISTED (exhaustive) |
| Record equation with the T^(−3/2) tax tracks the census to B = 66 (mean gap −0.05) | MEASURED |
| Tmax(B) for B = 67..72 (≥ 61 by monotonicity; T\*(72) = 65.24) | OPEN, priced |

## Files

- `scripts/cbeam497.c`: the streaming beam (`gcc -O3 -fopenmp -lm`).
- `scripts/floors497.py`: the envelope and new floors.
- `scripts/tree497.c`: the cone census.
- `scripts/e2_497.py`: the census table and the equation.
- `scripts/verify497.py`: the verifier.
- `raw/E1_W1024_replica.txt`, `raw/E1_W65536_stream.txt`, `raw/E1_W131072_peak.txt`, `raw/E1_table.txt`, `raw/BEST_floors497.txt`, `raw/VERIFY_BEST_floors497.txt`, `raw/E2_regress_16_60.txt`, `raw/E2_tree65.txt`, `raw/E2_tree66.txt`, `raw/E2_tree66_tail.txt`, `raw/E2_table.txt`, `raw/verify.txt`, `raw/harness.txt`, `raw/namescan.txt`.

---

# Build 498: kinlattice498, counting kin-wall word pairs, and 15x+1's foliage at matched depth

**Read-only deps:** `beta5proof469/` (the kin-wall identity, A\* = 0.8465, the load-square normalization B(t)), `beta5merge443/` (U(t) for regression), `fixtree434/` (the self-encoding tree and its lines), `reposync411/`, `harness294/`.

## The short version

1. **The wall is solid: no merge can ever happen behind it (PROVED).** 469 measured zero merges behind the kin wall. The reason is that D = I_s − p·I_{s′} − 2^j is **never zero**:
   - p·I_{s′} + 2^j is exactly the I-value of the word s′ with one extra odd letter stuck on at position j.
   - An I-value read with a fixed number of odd letters gives back its odd positions uniquely. Its lowest set bit is the first odd position; peel that term off and repeat.
   - So D = 0 would force s and s′1 to have the same odd positions. One of them has an odd letter at position j and the other doesn't.

   So behind the wall, where |D| < p^k, nothing merges, ever. Machine check: zero coincidences over all word pairs to j = 14, and I is injective to j = 12.
2. **The kin lattice gives a rigorous merge bound you can compute (PROVED inequality, COMPUTER-ASSISTED numbers).**
   - **The bound.** Walk every merging pair back to its most recent common ancestor x. The two words then start with different letters, and the merge test is D ≡ 0 mod p^k with x gone. So
     M_t(k) ≤ Σ_j Σ_a m_{k−a}(t−j) · W\*_{j,a}(p^k),
     where W\* counts word pairs whose first letters differ and that pass the test.
   - **The count.** W and W\* were computed exactly for every j ≤ 18, every a, and every k, for p = 5 and 7. With the exact slot loads m_i(s), the bound is **complete for t ≤ 18**.
   - **Result.** In 469's tail-test units (the load-square count B(t)), the bound comes out to **A_wp(t) = 0.32–0.38 for p = 5** (t = 10..18), with no upward drift. That's **2.2× under A\* = 0.8465**. For p = 7 it's 0.42–0.54, under 1.
   - The bound overcounts the true merges by 1.4–2.0× (p = 5) and 2–3× (p = 7), because a value with several ancestries gets counted once per route.
3. **The uniform word-pair law holds with C = 1 against the admissible count, for p = 5 (MEASURED, j ≤ 18).** Over every (j, a, k), W_{j,a}(p^k) ≤ 1.001 · C(j,a)C(j,a−1)/N_k, where N_k = ord₂(p)·p^(k−1) is the admissible count. Against the raw p^k the constant is 5/4 = p/ord₂(p), which is just the admissible density. For p = 7 the constant is 1.31 against N_k (3.05 against p^k). The maxima sit in thin cells (W ≤ 10). In well-filled cells the ratio averages 0.20 (p = 5) and 0.27 (p = 7), which is the kin wall again.
4. **So lim β₅ = 2 is now CONDITIONAL on a purely combinatorial statement.** The statement is "the word-pair bound stays under 0.8465·B(t) for t ≥ 32". The earlier condition was a statement about a correlation constant. This one is a finite lattice-point count at each t. It's measured at 0.32–0.38 and flat through t = 18. Going from t = 18 to t = 32 needs the W tables to j = 32 and the slot loads to depth 32. That's the honest gap (OPEN, priced below).
5. **15x+1, test (a): the head start is not the cause (MEASURED).** Seed the foliage subtrees at matched depths j = 96..160 only, and the excess stays put:

   | a·P(alive at age a), matched roots | a = 8 | 16 | 32 | 64 | **128** |
   |---|---|---|---|---|---|
   | 3x+1 | 1.60 | 1.68 | 2.40 | 1.99 | 0.96 |
   | 7x+1 | 1.80 | 1.91 | 2.19 | 2.72 | 3.01 |
   | **15x+1** | 2.03 | 3.07 | 3.88 | 4.29 | **5.94** |
   | 31x+1 | 1.93 | 2.40 | 3.74 | 4.26 | 5.02 |

   The mean size of a 15x+1 foliage subtree **grows** with age, from 1.59 at a = 4 to 3.68 at a = 128. 3x+1's shrinks (1.23 → 0.76), and 7x+1's stays flat at about 1.4–1.6. So 15's foliage is genuinely fatter, not just seeded earlier.
6. **Two new structural facts fell out (MEASURED + PROVED).**
   - **Grace periods.** A root that falls off a line can't die for a while. Every m = 3, 7, 15, 31 root alive at age 1 is still alive at age **1, 3, 4, 5** respectively. Bigger m buys a longer guaranteed ride.
   - **The three-generation law (PROVED by enumeration on 256 lifts per state).** The number of splitting great-grandchildren of a splitter is fixed by **(Y mod 16, m^U mod 16)**, for every m. Its fair-coin mean is **exactly 1** in every m^U mod 16 class, including 15's {1, 15} against 7's {1, 7}. Lethal control: (Y mod 8, m^U mod 8) does *not* fix it (4 of 8 states vary for m = 15).
7. **15x+1, test (b): the three-generation carry rule is not the cause either (MEASURED).** Weighting the three-generation law by the measured state shares gives 15x+1 a mean that is *at or below* 7x+1's in every depth band from 160 to 319 (for example 1.0240 against 1.0309 at depths 224–255). The mod-16 separation 469 hoped for is real, but it doesn't help 15. The fair mean is exactly 1 in each class, and the coin loads come out the same.

   **Verdict.** "Head start" and "three-generation carry bias" are both refuted. What's left is correlation *along lineages*: which states a 15x+1 foliage lineage visits in sequence, not the one-node marginals. A per-lineage state chain (the transition table of (Y mod 16, m^U mod 16) from parent to child along surviving paths) is the next tool (OPEN, narrowed again).

Folder: `kinlattice498/` (`scripts/`, `raw/`, this file).

---

## P0: why D is never zero (shop version)

Write a word's odd positions as q₁ < q₂ < … < q_a. Then

  I_s = p^(a−1)·2^(q₁) + p^(a−2)·2^(q₂) + … + 2^(q_a).

- The first term carries the lowest power of 2, and its coefficient p^(a−1) is odd. So the lowest set bit of I_s sits exactly at q₁.
- Subtract that term and you have the same shape with a − 1 terms. Repeat.
- So **given a, I_s determines every odd position.**

Now p·I_{s′} + 2^j, where s′ has a − 1 odd letters, has exactly the same shape with a terms and odd positions q′₁, …, q′_{a−1}, j. If D = 0, the two odd-position lists must agree. But s lives on positions 0..j−1, and the other list ends at j. That's impossible, so D ≠ 0 for every word pair. Since |D| < 2·p^(a−1)·2^j (469), a merge between kin whose wall margin is negative is impossible. ∎

## E1: the word-pair counts and the bound (`scripts/e1_498.py`, `raw/E1_kin_T19_J18.{txt,json}`)

**Slot simulation.** This is 443's dynamics in exact int64 to depth 19, for p = 5 and 7. U(t) matches 443's raw at every t ≤ 19. Each step records m_k(t), the distinct residues in slot k, and M_t(k), the merges at step t → t + 1.

**Word tables.** For j ≤ 18 there are 2^j words, each with its I-value and first letter. For each (j, a, k), W counts the pairs (s, s′) with I_s ≡ p I_{s′} + 2^j mod p^k, using two histograms. W\* restricts to first letters that differ. Cells behind the wall are 0, by P0. Verify cross-checks 280 cells by literally walking a random ancestor x through every word with the slot maps and counting c ≡ p c′ + 1. All 280 agree.

**The bound against reality** (p = 5; B469 is 469's load-square count with m_k = min(C(t,k), N_k)):

| t | 10 | 12 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|
| actual merges M_t | 22 | 72 | 250 | 461 | 847 | 1,586 | 2,925 |
| word-pair bound | 34 | 118 | 419 | 870 | 1,468 | 3,153 | 5,550 |
| B469(t) | 92.8 | 352.4 | 1,208 | 2,297 | 4,270 | 8,909 | 15,619 |
| **bound / B469** | 0.366 | 0.335 | 0.347 | 0.379 | 0.344 | 0.354 | **0.355** |
| actual / B469 (469's "A") | 0.237 | 0.204 | 0.207 | 0.201 | 0.198 | 0.178 | 0.187 |

For p = 7 the bound over B469 runs 0.52, 0.51, 0.43, 0.46, 0.50, 0.43, 0.42 at t = 10, 12, 14, 15, 16, 17, 18.

**Reading.** The bound is a theorem at each t: it needs no probability model, only the exact counts. It sits at about **0.35·B(t)** for p = 5, and it doesn't creep up the way the per-slot load-square ratio does. If that holds from t = 32 on, the 469 tail closes with 2.4× to spare, and lim β₅ = 2 follows.

**The gap, priced (OPEN).** To make t ≥ 32 a theorem you need two things:
- W\*_{j,a}(5^k) for j ≤ 32. That's 2^32 words. It's feasible in C in about an hour with residue histograms per (a, k).
- The slot loads m_i(s) for s ≤ 32, which 443 already has as totals. You'd need the per-slot breakdown.

Beyond any finite t, you'd need an analytic bound on W\* with the wall built in. The measured uniform law W ≤ C(j,a)C(j,a−1)/N_k is the candidate. Plugged in naively, though, it loses the dedup that keeps the real bound at 0.35, because it sums over paths, not values. So the uniform law alone won't close it. What's needed is the word-pair count *and* the dedup, and that is the next theorem to build.

## E2: 15x+1's foliage (`scripts/e2_498.py`, `raw/E2_m{3,7,15,31}.{txt,json}`)

**Engine.** 434's tree in exact gmpy2 integers, to depth 320, for m = 3, 7, 15, 31.
- Line nodes are the residues of 0, 2^k·c and 2^k·d, with c = −1/(2^(j−1) − 1) and d = (2^(j−1) − 1)/(2^j − 1).
- Every other node is labelled by its foliage root.
- Each run takes 9–27 s.

**Matched depth.** Roots born at j = 96..160 (about 16,000 per m) are followed to age 128 or more. 434's early pool (j = 2..N/2) is reproduced alongside, at a·P(128) = 6.47 for 15. The matched pool gives 5.94, so the head start was worth about 8% of the excess, not the excess itself.

**Grace.** Every surviving root's first deaths come at ages 2, 4, 5 and 6 for m = 3, 7, 15, 31. That's a forced shadowing of the line that is about j levels long for m = 2^j − 1 (j ≥ 3). For m = 3 it's only 1 level. The grace inflates early a·P (for 15, the survival share is flat at 0.49 through a = 4). It doesn't explain the late growth, because a critical tree forgets a fixed delay.

**The three-generation law** has these rows (count of splitting great-grandchildren for Y mod 16 = 0, 2, …, 14):
- 3x+1, m^U ≡ 1: 5, 0, 1, 0, 1, 0, 1, 0
- 3x+1, m^U ≡ 3: 1, 3, 2, 0, 1, 1, 0, 0

The full tables are in `raw/E2_m*.txt`. Every class averages exactly 1 under fair coins.

**Weighted by the measured shares, per depth band** (three-generation mean, then measured S(n+3)/S(n)):

| band | 7x+1 law | 7x+1 measured | 15x+1 law | 15x+1 measured |
|---|---|---|---|---|
| 160–191 | 1.0371 | 1.0373 | 1.0360 | 1.0326 |
| 224–255 | 1.0309 | 1.0266 | 1.0240 | 1.0231 |
| 288–319 | 1.0173 | 1.0165 | 1.0158 | 1.0150 |

The law tracks the measured growth to about 0.005 for both machines, so the three-generation picture is *accurate*. It just shows 15 no faster than 7. The excess lives in the foliage specifically (mean subtree size 3.68 against 1.50 at a = 128), while the whole-tree growth is the same. **So 15's surviving lineages must visit favourable states in a correlated order** that one-node shares can't see (HEURISTIC, the next thing to measure).

## Controls

- **U(t) regression:** equals 443 for t ≤ 19, p = 5 and 7.
- **Direct-walk check of W:** 280 cells, 0 mismatches.
- **Injectivity of I:** checked for j ≤ 12.
- **Bound validity:** the word-pair bound ≥ the actual merges at every t ≤ 18, for both p.
- **434 reproduction:** the early pool reproduces 434's a·P climb for 15x+1 (6.47 at a = 128).
- **Lethal control:** the three-generation count is not a function of the mod-8 state.
- `scripts/verify498.py` gives **14/14 PASS**. The harness selftest is in `raw/harness.txt`.

## Claim ledger

| Claim | Tag |
|---|---|
| D = I_s − p I_{s′} − 2^j is never 0; no merge behind the kin wall, ever | PROVED |
| M_t(k) ≤ Σ_j Σ_a m_{k−a}(t−j) W\*_{j,a}(p^k) | PROVED |
| Exact W, W\* for j ≤ 18 (p = 5, 7); bound/B(t) = 0.32–0.38 (p = 5), 0.42–0.54 (p = 7), t = 10..18 | COMPUTER-ASSISTED |
| W ≤ 1.001·C(j,a)C(j,a−1)/N_k (p = 5), 1.31 (p = 7), j ≤ 18 | MEASURED |
| lim β₅ = 2 | CONDITIONAL on bound/B(t) ≤ 0.8465 for t ≥ 32 (measured 0.36, flat) |
| Word-pair bound for t ≥ 32 | OPEN (W\* to j = 32 is about an hour in C; the analytic form also needs dedup) |
| 15x+1 excess survives matched-depth seeding; foliage mean size grows (1.59 → 3.68) | MEASURED |
| Grace periods 1, 3, 4, 5 for m = 3, 7, 15, 31 | MEASURED |
| Three-generation law fixed by (Y mod 16, m^U mod 16), fair mean exactly 1 per class | PROVED (finite enumeration on lifts) |
| Three-generation carry bias doesn't favour 15 over 7 | MEASURED |
| Source of 15x+1's excess: lineage correlations | HEURISTIC; OPEN |

## Files

- `scripts/e1_498.py`: slot simulation, word tables, the bound and the uniform test (`e1_498.py 19 18`, 6 s).
- `scripts/e2_498.py`: the foliage tree, matched survival, grace, mean size, and the three-generation law (`e2_498.py m 320 96 160 raw/E2_mM`).
- `scripts/verify498.py`: the verifier.
- `raw/E1_kin_T19_J18.txt`, `raw/E1_kin_T19_J18.json`, `raw/E2_m{3,7,15,31}.txt`, `raw/E2_m{3,7,15,31}.json`, `raw/verify.txt`, `raw/harness.txt`, `raw/namescan.txt`.

---

# Build 499: exactgrid499, a zero-noise pair operator (built, honestly short of the target), and 19 more decade-18 slices

**Read-only deps:** `pairtrans470/` (the chain's rules, kernel and targets), `d18sieve471/` (`birthsieve471.c` compiled unchanged; `tstar471.py` copied unchanged into `scripts/tstar471_copy.py`), `mirrorbreak386/` (decade champions), `etastar380/` (the all-cells gap law), `pairchain432/`, `reposync411/`, `harness294/`.

## The short version

1. **The deterministic pair operator exists and runs with zero sampling noise, but on the grids I could afford it misses the target by 2–4% (MEASURED; the exact-target version is OPEN).**
   - **The state** is a neighbour pair: (phase of A, length of A, space, length of B). Spaces are kept at their real size below a cutoff; beyond it, only their fractional part is kept, and the integer digit is a fair coin. Every value sits on a grid of step 1/N.
   - **Each step** enumerates every digit with weight 1/q instead of drawing it. It measures 2·kc and 2·G exactly as 432 and 470 do, cuts both pieces, and emits B's sister pairs and the bridge pair. Power iteration renormalises every step.
   - **One closure.** When A is swallowed, its left neighbour is read from the current population of pairs whose right element is A.
   - **Result,** on B₅ in coin mode (target 0.9422 from 470's chain): **0.9035 (N = 16), 0.9205 (N = 24), 0.9172 (N = 32)**. Each run converged to 10⁻⁴, so there's no noise, but the bias moves non-monotonically with N. So the grid, not the idea, is what's off.
   - **B₃,₂** at N = 16 had not settled after 30 steps (factor still swinging by 0.2). The slow 9/8 stretch needs far more steps.
   - **Why it stalls.** With exact spaces up to 16, the state count explodes: 0.3M states by step 7 at N = 24. Even the coin-mode state space saturates at 80k states at N = 32, which costs about 8 s per step in Python.
2. **The weld that the operator does confirm (PROVED, one line).** A pair across a coin space has kc averaging to zero over a uniform phase, because the kernel f(d) = max(0, 1/p − ‖d‖) − 1/p² has mean zero over a period. So every bit of the family factor's deviation from 1 lives in exact-geometry pairs: sisters, re-pairs across swallowed pieces, and short spaces. That's why 470 needed short spaces to carry their integer part. Those pairs are the only ones that can talk.
3. **19 new decade-18 slices, every candidate resolved exactly (COMPUTER-ASSISTED).** There were ten starts at (1.43, 2.30, …, 9.26)·10¹⁷, each of width 10¹⁵, for both tubes, with THR 122. That makes 19 of 20 slices in 17.3 minutes; the budget stopped the last mirror slice.
   - **The best new cell** is m = 404,525,393,048,714,287 in the mirror tube (k₀ = −404,525,393,048,714,288), with **T_cell 134, T\* 131**.
   - In the lower tube the best is T_cell 133 (m = 839,905,077,939,209,536).
   - **No slice reached 138.** The certified decade-18 bounds stay at **T_cell ≥ 137 and T\* ≥ 134** (471's cell, recomputed here). Over 33 slices now, about 1/27 of the decade, the first ≥ 138 half-tube survivor is still out there.
4. **The small-gap filter has data behind it now (MEASURED).**
   - The gap T_cell − T\* on *deep* cells is much bigger than on cells in general. The share at the minimum gap 2 is **0.137 pooled** over 350 deep cells (decade-17 mirror list plus the decade-18 slices), against 380's all-cells **0.386**.
   - Decade champions 12..17 have a mean gap of **6.1**.
   - So T\* records really are T_cell records passed through a rare small-gap coin. That's the direction 471 guessed for its 1.85-vs-2.41 shift.
   - "Yes, and" the catch: a gap law that doesn't depend on depth would only *shift* the T\* tail, not rescale it. The rescaling needs the gap-2 share to change with depth. The hint in the data (0.143 at T_cell ≥ 118, 0.280 at T_cell ≥ 126, but only 25 cells) runs the right way, but it's thin. HEURISTIC, with the test now defined.

Folder: `exactgrid499/` (`scripts/`, `raw/`, this file).

---

## E1: the pair operator (`scripts/op499.py`, `raw/E1_*_coin_N*.{txt,json}`)

**Built from 470's rules, with no draws:**
- **Stretch.** A's phase becomes frac(λ·y + d/q) for each digit d, each with weight 1/q. An exact space stretches by λ. A coin space gets frac(λ·s + d′/q), with q more branches.
- **Measure.** On the stretched, pre-cut pair: KC += 2·kc(λℓ_A, S mod 1, λℓ_B), and KV += 2·G(λℓ_B), with each piece counted once as a right element. The kernel table is 470's (2²⁰ points).
- **Cut.** Closed survivors of each piece, minus the open gaps.
- **Emit.**
  - B's consecutive children give sister pairs with exact spaces.
  - The last child of A plus the first child of B gives the bridge, with an exact space if the old one was exact, turning into a coin once it passes the cutoff.
  - If A has no child, its left neighbour X comes from the pairs whose right element is A, and the bridge is (last child of X, first child of B).
  - A double swallow is dropped. That's 0.3–1% of the weight per step, and it's reported.
- **Power iteration.** Renormalise and repeat. The factor is read as 1 + KC/KV on the converged measure.

| run | N | states | factor (converged) | 470's chain |
|---|---|---|---|---|
| B₅ coin | 16 | 8,312 | 0.9035 | 0.9422 |
| B₅ coin | 24 | 45,737 | 0.9205 | 0.9422 |
| B₅ coin | 32 | 79,614 | 0.9172 | 0.9422 |
| B₃,₂ coin | 16 | 22,462 | not settled (0.85 ± 0.1 over the last 20 of 30 steps) | 0.9166 |
| B₅, spaces exact to 16 | 24, 64 | 0.3M by step 7, 0.2M by step 4 | blew up; stopped | 0.9448 (carry) |

**Reading.**
- The closure (re-pairing across a swallowed A with a neighbour from the matching population) behaves: the dropped weight is under 1%.
- What fails is resolution. A grid of 1/32 can't hold the atoms (3/20 becomes 5/32, 3/16 stays) or the kernel's 1/p tent, and the error doesn't shrink smoothly with N.
- **The price of doing it right (OPEN).** You'd want a vectorised engine, probably C, with lengths kept exact on their rational atom ladder instead of a grid, and only phases gridded at N ≥ 256. Every length is an atom times a power of λ, so that's a countable but sparse set. Then go to 100+ steps for B₃,₂.

So the brief's question, "how close does the deterministic eigenvector come?", has an honest answer for now: within 0.02–0.04 at the resolution a Python engine affords, with no noise and a clear-cut source of bias.

## E2: decade 18 and the gap law (`scripts/e2_499.sh`, `scripts/e2sum_499.py`, `raw/E2_*`)

**Slices.** These used 471's engine unchanged, with THR 122 and EMPTYCUT 1, at 44–58 s per slice. Every CAND and OVF cell was resolved with 471's exact integer-bracket routines.

| start (×10¹⁵) | lower T_cell / T\* | mirror T_cell / T\* |
|---|---|---|
| 143 | 120 / 118 | 123 / 116 |
| 230 | 127 / 124 | 125 / 118 |
| 317 | 126 / 124 | 127 / 123 |
| **404** | 119 / 112 | **134 / 131** |
| 491 | 124 / 121 | 126 / 121 |
| 578 | 120 / 118 | 123 / 119 |
| 665 | 123 / 119 | 133 / 128 |
| 752 | 126 / 121 | 119 / 113 |
| 839 | 133 / 126 | 123 / 116 |
| 926 | 126 / 119 | (budget stop) |

(T\* values below 120 are not certified slice maxima. They are still valid lower bounds.)

**The gap law on deep cells:**

| set | cells | gap 2 | gap 3 | gap ≥ 4 | mean gap |
|---|---|---|---|---|---|
| decade-17 mirror, T_cell ≥ 118 (471's whole list) | 322 | 0.143 | 0.146 | 0.711 | 5.11 |
| same, T_cell ≥ 126 | 25 | 0.280 | 0.120 | 0.600 | 4.44 |
| new decade-18 slices, T_cell ≥ 122 | 28 | 0.071 | 0.143 | 0.786 | 5.36 |
| engine champions, decades 12..17 (386 sweep files, both tubes) | 10 | 0 | 0.20 | 0.80 | 6.10 |
| 380, all cells | — | 0.386 | | | |

(The 386 "champion" lines are the engine's in-budget champions, before overflow cells are resolved. The 137 straggler isn't among them.)

## Controls

- **Kernel:** mean zero over a period (verified numerically).
- **Convergence:** the B₅ operator runs settle to within 5·10⁻³ over their last 5 steps. B₃,₂ is recorded as unsettled, not as a number.
- **Regression:** 471's s = 600 mirror slice still holds the 137/134 cell, recomputed with the copied routines.
- **T\* ≤ T_cell − 2** on all 95 resolved decade-18 cells.
- **Lethal control:** reading the 134-cell with lower-tube letters changes its T_cell.
- `scripts/verify499.py` gives **11/11 PASS**. The harness selftest is in `raw/harness.txt`.

## Claim ledger

| Claim | Tag |
|---|---|
| Coin-space pairs carry zero expected kc (kernel has mean zero) | PROVED |
| Deterministic pair operator (digit enumeration + left-neighbour closure) converges with no noise | COMPUTER-ASSISTED |
| Its B₅ coin-mode factor at N ≤ 32: 0.90–0.92 against 0.9422 | MEASURED (grid bias) |
| Zero-noise operator hitting 0.9071 / 0.9448 | OPEN (priced: exact atom ladder plus a C engine) |
| 19 new decade-18 slices; best new cell 134/131 at m = 404,525,393,048,714,287 (mirror) | COMPUTER-ASSISTED |
| Decade 18: T_cell ≥ 137, T\* ≥ 134 (unchanged) | COMPUTER-ASSISTED |
| Deep cells: gap-2 share 0.137 against 0.386 for all cells | MEASURED |
| Small-gap filter rescales the T\* tail | HEURISTIC (needs a depth-dependent gap law; first hint, 25 cells) |

## Files

- `scripts/op499.py`: the operator (`op499.py NAME p q a N STEPS [SC] OUT`).
- `scripts/e2_499.sh`: the slices.
- `scripts/e2sum_499.py`: exact resolution and the gap law.
- `scripts/tstar471_copy.py`: 471's routines, unchanged.
- `scripts/verify499.py`: the verifier.
- `raw/E1_B5_coin_N{16,24,32}.*`, `raw/E1_B32_coin_N16.*`, `raw/E2_s*_m?.txt`, `raw/E2_s*_m?_ovf.txt`, `raw/E2_log.txt`, `raw/E2_summary.txt`, `raw/verify.txt`, `raw/harness.txt`, `raw/namescan.txt`.

---

# Build 500: Key 6.0. Five hundred builds in, the key gets a new engine and the same score. Strict 5/7, workshop 6/7, one referee, 114/114 in 0.68 s of CPU

Folder: `key6milestone500/` (`scripts/`, `raw/`, `KEY6_SPEC.md`, this file). This is the milestone build. It takes the whole Key lineage, from Key 1.0's "every cylinder is a point" to Key 5.0's sign-quadrant law, and welds Builds 475–479 into the two half-locks. Then it scores every key side by side, honestly.

**Read-only deps used:**

- `key5arena450/`, imported as layer 1. It pulls in `key4synthesis419/` by itself.
- `seamcheck480/`, imported as layer 2.
- `cofactor475/`, `horizonfree476/`, `rho4shot477/`, `freecap8_478/` and `aperiodic479/` (raw files).
- `freecarry447/` (the exact ladder).
- `fast108_482/`, `ray16_483/` and `twobit10board_485/` (side-track flags).
- `reposync411/` and `harness294/`.

Nothing outside `key6milestone500/` was written.

| file | what it does |
|---|---|
| `KEY6_SPEC.md` | The spec sheet: lineage, seven locks, the rebuilt 5a and 5b, the two sharpened open sentences, the scoreboard. |
| `scripts/key6_arena.py` | The Key 6.0 referee. `--verify` gives 114 checks, `--full` gives 122. It writes only to stdout. |
| `scripts/verify500.py` | Runs the arena in both modes, scores it per layer, and runs a lethal control on the arena itself. Writes `raw/verify.txt` and `raw/key6_full.txt`. |
| `raw/key6_fast.txt` | A full transcript of one `--verify` run. |

---

## The short version

1. **The referee is three layers deep and costs under a second (COMPUTER-ASSISTED).**

   | layer | where it comes from | checks |
   |---|---|---|
   | 1 | Key 5.0 arena: Locks 1–4, the Key 4.0/5.0 halves of 5a and 5b, and Lock 6 | 53 |
   | 2 | the 480 seam: S475..S479 and six seam lethals | 36 |
   | 3 | new Key 6.0 checks: 6 on 5a, 9 on 5b, 3 side-track flags, 5 lethals, the scoreboard and the CPU bar | 25 |
   | **total** | | **114/114, 0.68 s CPU** (wall time about 2.2 s, mostly mount reads) |

   `--full` adds the harness selftest, the five per-build verifier files and name scans on both reports, for 122/122. The queue asked for at least 68 checks under 1.5 s. We're at 114 checks and 0.68 s.

2. **Lock 5a now runs on three exact gears (PROVED).**
   - **The lattice identity:** 8^K·y_K = 9^K·y₀ + C_w, replayed on all 254 classes of F_K, K = 2..8.
   - **The switch refund:** v₂(9^ℓ·u + (e′ − e)/4) = 3·(next run). It's checked live on **every switch of every start below 2^16** on B₃,₂, 2,732 of them, plus all 549 switches inside the gap-12 ladder records.
   - **Ghost repulsion:** the shadows of −5 and −9 are the only pair at gap 4 in F_K, and each one solves 9^K·u + C_w = 8^K·u.

   On top of those, the K = 44 floor is replayed live. Its neighbour m₄₄ − 8, in the same letter class, dies before 44 steps.

3. **Lock 5b now runs on the horizon-free factor (PROVED bookkeeping, COMPUTER-ASSISTED tables).**
   - The ghost's block factor climbs with the height H alone (0.15 → 0.83), so 445's apparent contraction was a horizon artifact.
   - The honest B₃,₂ stays at ≤ 0.502 at H = 18 across depths 0..10.
   - The ρ⁴ ball count N_d, rebuilt exactly with fractions, grows ×1.49 per level.
   - The size cap and the exhaustive caps are rebuilt or replayed.
   - τ_m\* has an independent certificate to m = 82, and the archive covers m = 83..86 with a caveat printed next to it.

4. **The score doesn't move, and that's the honest answer.** Key 6.0 is strict 5/7, workshop 6/7, exactly like Key 5.0. Neither open sentence closed:
   - **5a:** there's still no proof against an aperiodic eternal free run.
   - **5b:** at fixed H, the honest machine's worst node *drifts up* with depth (0.03 → 0.45 at H = 12), so no depth-uniform bound is in hand.

   What Key 6.0 buys is that both sentences are now stated in terms of objects we can compute exactly. 5a becomes a chain of 2-adic coincidences priced by a fair 1/4 coin. 5b becomes a tail bound on lopsided nodes that has to beat the 2^d count.

---

## How the arena is wired, and why it imports instead of copying

Key 5.0's arena already imports Key 4.0's arena, so the chain now reads Key 4 → Key 5 → the seam → Key 6. Every layer runs the *original* code from its own build folder, read-only, with bytecode writing off. That's deliberate:

- **Copying rots.** If someone later "fixes" a check in `key5arena450/`, a copied version here would quietly disagree with it. An import means there's one source of truth.
- **A failure upstream is a failure here.** If any file in 445–479 that the arena reads changes, the Key 6 score drops.
- **The CPU is cheap.** Layer 1 costs about 0.56 s, layer 2 about 0.1 s, and layer 3 about 0.02 s, because its live sweeps are small exact loops.

Two small pieces of wiring:

- The Key 4.0 arena has a wall-clock timing check (A37) that the network mount can miss. Key 5.0 already excluded it in favour of a CPU bar, and Key 6.0 does the same (K6-TIME).
- The seam's own `archive()` step, which re-runs the Key 5.0 arena as a subprocess, would double-count layer 1. So the arena calls it only in `--full` mode, with the subprocess part off.

## Layer 3 in detail

### Lock 5a (6 checks)

| id | type | what |
|---|---|---|
| K6-5a-1 | live | lattice identity on all 254 classes of F_K, K = 2..8 |
| K6-5a-2 | live | ghost shadows are the unique gap-4 pair at K = 3, 5, 7, 9; both solve the fixed-word identity exactly |
| K6-5a-3 | live | switch-refund law on all 2,732 switches of every B₃,₂ start below 2^16 |
| K6-5a-4 | live | the same law on the 549 switches of the gap-12 ladder records K = 8..46 |
| K6-5a-5 | live | m₄₄ free-runs ≥ 44 steps, m₄₄ − 8 doesn't, ladder non-decreasing |
| K6-5a-6 | live | ladder slope over K = 8..44 is 2.062 |

When I first wrote the refund law, I wasn't sure the *first* run of a start obeyed "y + e = 4·8^ℓ·u with u odd", since a start isn't the output of a switch. It does, on every start tested. The reason is the same one that makes it work everywhere else: the run stops exactly when the next letter's residue test fails, and that's a statement about the bits of y + e, not about where y came from.

### Lock 5b (9 checks)

| id | type | what |
|---|---|---|
| K6-5b-1 | stored 476 | ghost Q₈ at depth 8 climbs strictly in H: 0.15, 0.35, 0.51, 0.78, 0.83 |
| K6-5b-2 | stored 476 | honest B₃,₂, H = 18, k = 8: max 0.502 (ρ = ½), 0.223 (ρ = 4/7), depths 0..10 |
| K6-5b-3 | stored 476 | the honest catch: fixed H = 12 drift 0.03 → 0.21 → 0.45 (keeps 5b OPEN on purpose) |
| K6-5b-4 | live exact | N_d = Z_d(ρ²)²/Z_d(ρ⁴) grows ×1.49 per level on average, d = 3..9 |
| K6-5b-5 | stored 477 | shot ≤ ρ⁴ bound on all 774 points |
| K6-5b-6 | live | size cap k_max(d) rebuilt from the exact ladder, equal to stored for d = 0..30 |
| K6-5b-7 | stored 478 | exhaustive caps: ≤ 8 to weight 28, 16 at weight 46, cap/W in [0.33, 0.37] |
| K6-5b-8 | stored + live | τ certificates for m = 79..82 replayed (survival and weight) |
| K6-5b-9 | flag | m = 83..86 rests on the archive's certifier only |

K6-5b-3 is a check that *passes when the news is bad*. I put it in on purpose. If somebody later reran 476 and the drift vanished, that would be great news, but it would also mean the archive had changed under us. Either way the referee should notice.

One surprise from K6-5b-4: the per-level growth of N_d is lumpy at small depth (×2.95, ×0.73, ×2.79, ×0.93, ×1.53, ×1.30 for d = 3..9). The ball count actually *drops* at two steps. 477's ×1.30 is a fit over d = 10..20, where it has settled. So the check asks for the geometric mean (×1.49) and for N₉ > N₆ > N₃, not for a step-by-step increase. A step-by-step increase is false at this depth (MEASURED).

### Side-track flags (3 checks)

The weight-52 floor (482), the shadow-ray floor of 18 (483) and the two deep-board primes (485). For 485, both primes are re-checked live: p ≡ 1 mod 1024, 2^(2⁹·3⁶) ≡ 1 mod p, and 2¹⁰ divides the 3-clock. I got that last one wrong on the first pass: I tested "3 is a non-residue", which is a different and stronger condition, and 1492993 fails it, because its 3-clock is 2¹⁰·3⁶ while p − 1 = 2¹¹·3⁶. The right test raises 3 to the odd part of p − 1 times 2⁹.

### Lethals (5 checks)

- **K6-L1:** C_w off by one breaks the lattice identity.
- **K6-L2:** a refund law claiming one extra bit gets rejected on 25 switches below 4096.
- **K6-L3:** feeding the ghost's table into the honest bar (< 0.55) fails it.
- **K6-L4:** deleting the lowest set digit of the m = 82 witness kills it before step 82.
- **K6-L5:** m₄₄ + 8¹⁰ doesn't free-run 44 steps.

`verify500.py` also runs a lethal on the arena itself. A copy with one wrong class count (255 instead of 254) has to exit non-zero at 113/114, and it does.

## The lineage scoreboard

| Key | Locks 1–4 | 5a | 5b | 6 | strict | workshop |
|---|---|---|---|---|---|---|
| 1.0 | 0/4 | 0 | 0 | 0 | 0/7 | 0/7 |
| 2-naive | 1/4 | 0 | 0 | 0 | 1/7 | 1/7 |
| 2D | 3/4 | 0 | 0 | 0 | 3/7 | 3/7 |
| 2.0 | 4/4 | 0 | 0 | 0 | 4/7 | 4/7 |
| 3.0–3.3 | 4/4 | 0 | ½ | 0 | 4/7 | 4.5/7 |
| 3.4 | 4/4 | ½ | 0 | 0 | 4/7 | 4.5/7 |
| 4.0 | 4/4 | ½ | ½ | ½ | 4/7 | 5.5/7 |
| 5.0 | 4/4 | ½ | ½ | 1 | 5/7 | 6/7 |
| **6.0** | 4/4 | ½ | ½ | 1 | **5/7** | **6/7** |

The 3.4 row is my reading (HEURISTIC), since earlier sheets never scored 3.4 on its own. Rows 1.0–2.0 come from the six-lock sheet, with Lock 6 set to 0.

The flat line from 5.0 to 6.0 is what 500 builds of honesty look like. The scoreboard counts *proofs*. Builds 475–479 produced a lot of proofs, but they're proofs of the gears (the identity, the refund, the size cap, the shot bound), not of the two sentences the gears are supposed to drive. I'd rather show a flat line than invent a "¾".

## Claims and tags

| claim | tag |
|---|---|
| 8^K·y_K = 9^K·y₀ + C_w, word ↔ class bijection | PROVED |
| switch refund v₂(9^ℓ·u + (e′ − e)/4) = 3·(next run); every word costs 3K − 1 bits | PROVED (live-checked on 3,281 switches) |
| ghost shadows are the unique gap-\|e₇ − e₃\| pair of F_K | PROVED identity, COMPUTER-ASSISTED K ≤ 23 |
| bulk gaps grow at (8/3)^K | MEASURED |
| m_K exact to K = 44 (B₃,₂), K = 46 (gap 12) | COMPUTER-ASSISTED |
| horizon-free Q_k(v; H): ghost pinned by H, honest ≤ 0.502 at H = 18, d ≤ 10 | COMPUTER-ASSISTED |
| honest depth drift at fixed H | MEASURED |
| ρ⁴ shot bound | PROVED |
| N_d growth ×1.49 per level (d = 3..9), lumpy | COMPUTER-ASSISTED (exact fractions) |
| size cap k_max(d) | PROVED |
| pre-seam caps ≤ 16 for weight ≤ 46 | COMPUTER-ASSISTED |
| τ_m\* to m = 82 independent, 83..86 archive only | COMPUTER-ASSISTED |
| Key 6.0 = strict 5/7, workshop 6/7 | PROVED (as a count of PROVED locks) |
| no aperiodic eternal free run on B₃,₂ | OPEN |
| depth-uniform block factor < 1 | OPEN |
| 3.4 row of the scoreboard | HEURISTIC |

## What I'd try next

1. **5a: price the coincidence chain.** The refund law turns an eternal run into an infinite sequence of exact valuations. Each long valuation costs a fair 1/4 coin flip per zero digit. A "no edge-landing forever" proof would need the coin flips to be *forced* rather than random. So the place to look is whether the cube's generators D_j have a 2-adic independence that forbids infinitely many coincidences.
2. **5b: a tail bound on lopsided nodes.** The drift at fixed H is a max over 2^d nodes. We need a count of nodes with Q ≥ θ that grows more slowly than the contraction the other nodes give. The ρ⁴ ball count is the natural candidate if its age prefactor can be tamed, for example by bounding the *typical* deviation instead of the worst one.
3. **Push τ independent past 82.** This needs the meet-in-the-middle certifier 478 sketched.

---

# Build 501: The 500-build atlas. Forty results in five chapters, every pinned number found in its own build's report, 66/66

Folder: `hundreds501/` (`scripts/`, `raw/`, `ATLAS_1_500.md`, this file). Build 500 asked whether the key had moved. This build asks a different question: if someone walked in cold and wanted the forty results the campaign actually stands on, what would you hand them? The answer is `ATLAS_1_500.md`, plus a checker that won't let it drift from the archive.

**Read-only deps used:**

- `harness294/MASTER_BRIEF_278_474.md`, to choose the entries;
- the build reports of the 46 origin folders the atlas points to, to check them;
- `reposync411/` (namescan).

Nothing outside `hundreds501/` was written.

| file | what it does |
|---|---|
| `ATLAS_1_500.md` | 40 entries in five chapters, each with a statement, a tag, an origin and a reproduction pointer, plus a one-table index. |
| `scripts/atlas_verify501.py` | 66 checks: atlas structure, source cross-checks, live recomputations, lethals, name scan. Writes `raw/verify.txt`. |

---

## The short version

1. **Forty entries, eight per chapter (by construction, checked).**

   | chapter | what's in it |
   |---|---|
   | I. Decoupled no-go walls | Theorems about *tools*: the 8/9 > ½ overlap wall, the 3-adic countdown, product-modulus surjectivity, rational-cycle reduction, dead window potentials, the fiber-sum wall, zero-sector blindness, √288 bundling. |
   | II. Counterfeit-twin gauntlet and the Key ladder | Key 2.0's 4/4 carry tax, Key 2D's 3/4, the post-seam identity, the sign-quadrant law, the periodic-word theorem and m₄₄, the switch refund, the projected switch cube, Key 6.0. |
   | III. Single- and multi-bit #406 | The weight floor 52, co-weight D − 12 / D − 44, shadow ray ≥ 18, the direct scan to 10¹¹, the weight-2/3/4/5-bit identities, run count R ≥ 4. |
   | IV. 3/2 half tube, width resonance, renewal | The half tube to 10¹⁸, c_closed to 70 decimals, H_max(23) = 258, resonance above ½, the 62/27 width-phase law, the renewal law, the 7-coupon tie tube, the tank laws. |
   | V. Rung 3a, swap gap, {2,3} units | 0.897791, the ridge eigenvalue 3.188092634, the swap lemma, d₀ ≥ 3, the n/log log n rate, the gap theorem, w_min to 64 and ≥ 9 to 84, the log oracle C₀ ≥ 13,044.40. |

   Only PROVED and COMPUTER-ASSISTED results made the cut, and the checker enforces it. If someone sneaks a HEURISTIC tag into an entry, a lethal catches it.

2. **Every pinned number lives in two places (COMPUTER-ASSISTED, 46 source checks).** For each entry I chose the constants that would hurt most if they were wrong, from one to four per entry. Examples: m₄₄ to the last digit, c_closed to all 70 decimals, the eigenvalue bracket, the exact solution sets. The checker requires each one to appear *verbatim* both in the atlas and in the origin build's own report. That's 46 report files, so the atlas can't quote a number the archive doesn't hold.

3. **The cheap ones are recomputed live (9 checks).**
   - The weight-2, three-bit, four-bit and five-bit weight-3 identities come back out of a box (exponents < 60) exactly as quoted: {10, 12, 36}, {13, 37, 273}, {39, 85, 325, 2433}, and 20 five-bit values topped by 65637 = 3¹⁰ + 3⁸ + 3³.
   - The valuation law v₂(3^L − 1) = v₂(L) + 2 holds for every even L < 1500.
   - √(λ/4) = 0.892762.
   - m₄₄ really does free-run 44 steps.
   - The (3/4)(1/4)^(k−1) exit law sums to 1.

   The box only *replays* the closed sets. It doesn't prove them, since the proofs are the origin builds' lens and size arguments. What it shows is that the atlas copied them right.

4. **Lethals (4 checks).**
   - m₄₄ off by one isn't found in 447's report.
   - c_closed with a wrong 70th decimal gets rejected.
   - A smuggled HEURISTIC tag gets caught.
   - A box that's too small misses five-bit values.

## How I chose the forty

I went through the master brief's benchmark tables and catalogs (sections 1, 8–10) and kept a result if it passed two tests:

- **It's a door or a foundation.** A no-go that shuts a whole tool family counts. So does an exact constant or set that a later build leans on. A record that's going to be beaten next week doesn't, which is why T\* decade records and beam slopes are out.
- **It's PROVED or COMPUTER-ASSISTED in its own report.** Several favourites didn't make it on this test:
  - the 0.9068 / 0.9071 neighbour-chain match (MEASURED);
  - the 1.66 relay slope (and 475 killed it anyway);
  - the infinitely-many-forbidden-Δ statement (CONDITIONAL).

Then I sorted the survivors into the five chapters the queue named. Two chapters needed judgment calls:

- **II.8 bundles 476, 477 and 500.** On their own, 476 and 477 are halves of a half-lock. What makes them atlas-worthy is that together they're why Key 6.0 can say *exactly* where 5b is stuck.
- **IV.8 bundles 467's mod-4 law with 496's minus-one law** on three machines, because they're one mirror argument.

## A note on builds 1–277

The atlas's executable record starts at 278, because that's where `harness294/` and the per-build folders start. Older results show up only where the 278+ campaign re-proved or re-checked them. For example, the direct scan (III.4) supersedes the old n ≤ 5000 search. I'd rather point every entry at a folder you can open than cite a result whose reproduction I can't hand you.

## Claims and tags

| claim | tag |
|---|---|
| the 40 entries' statements | as tagged in the atlas (each PROVED and/or COMPUTER-ASSISTED in its origin report) |
| every pinned constant appears verbatim in its origin report | COMPUTER-ASSISTED (66/66) |
| the box replays of the weight-3 sets | COMPUTER-ASSISTED (replay only; the closures are the origin builds' proofs) |
| "top forty" is the right forty | HEURISTIC (my selection rule, stated above) |

## What I'd do next

- **An atlas-diff gate.** When a later build moves a constant (say the weight floor to 54), the checker should fail on the stale atlas line, not pass on the old one. Right now it checks presence, not "is this the latest". A small `supersedes` table per entry would fix that.
- **Chapter VI, the walls that are still standing.** The two aperiodic sentences, the Key 6.0 open sentences, base-3 R = 5 and run ≥ 6, two-bit weights 8 and 10, co-weight D − 13. Each one should be stated as sharply as Key 6.0 states 5a and 5b.

---

# Build 502: The seam paper, version 2. Sixteen anchored edits on top of v1, five new numbered statements, two queue claims taken down to their true strength, 17/17

Folder: `seampaper_v2_502/`. Contents:

- `scripts/` and `raw/`;
- `BI_ENDED_CARRY_SEAM_v2.tex` and `BI_ENDED_CARRY_SEAM_v2.md`;
- this file.

This is version 2 of Brendon James Thomson's preprint. The concept DOI is 10.5281/zenodo.25303789, and version 1 is 10.5281/zenodo.25303790. Version 1 was assembled at Build 473 from builds 278–472. Version 2 adds 475–501.

**Read-only deps used:**

- `seampaper473/`: the v1 source, its `texcheck473.py`, and its `md473.py` as the template for `md502.py`;
- `key6milestone500/` and `hundreds501/`;
- the build reports of 476, 478, 482, 483, 486–488, 490, 493–495, 497, 499 and 500, for the number cross-checks;
- `reposync411/` and `harness294/`.

Nothing outside `seampaper_v2_502/` was written.

| file | what it does |
|---|---|
| `scripts/make_v2_502.py` | Builds v2 from the read-only v1 `.tex` by **16 anchored replacements**. Each anchor must occur exactly once, or the script stops. So v2 is provably "v1 plus these edits and nothing else". |
| `scripts/md502.py` | The Markdown edition, through pandoc, with the v2 title block (author credit, both DOIs). |
| `scripts/verify502.py` | 17 checks. Writes `raw/verify.txt` and `raw/texcheck.txt`. |
| `BI_ENDED_CARRY_SEAM_v2.tex` / `.md` | The paper: about 21 pages at 11pt (v1 was 17.4), 8 sections, 19 tagged statements, 8 tables. |

**No PDF.** There's no pdflatex, tectonic, xelatex or lualatex in this container. v1 had the same limit. So the strict structural validator from 473 stands in for compilation, and the verifier checks that no PDF is claimed (V16). The `.tex` uses only `article`, `amsmath`/`amssymb`/`amsthm`, `booktabs`, `longtable`, `array`, `geometry` and `hyperref`, all unchanged from v1, which compiled cleanly where a TeX engine was available.

---

## The short version

1. **v2 = v1 + 16 anchored edits (checked byte for byte, V7).** I didn't retype the paper. `make_v2_502.py` reads v1 and applies the edits one at a time. Each edit is pinned to a unique anchor string, so the verifier can regenerate v2 from v1 and compare bytes. Every one of v1's 21 subsections survives (V8). The edits:

   | edit | where | what |
   |---|---|---|
   | title | title block | "Version 2"; author Brendon James Thomson; concept DOI and v1 DOI; builds 278–501 |
   | abstract ×3 | abstract | the rebuilt half-locks; wt₃ ≥ 52 and the ray ≥ 18; the q/2 open growth and the swap gap to L = 5000 |
   | whatsnew | after the contents | a one-page "What is new in version 2", including a **Corrections** paragraph |
   | key6 | Section 3, new subsection | **Key 6.0**: four new numbered theorems (lattice identity and word bijection, switch refund, horizon-free block factor with the ρ⁴ shot bound, pre-seam size cap), the 5.0/6.0 score table, the two sharpened open sentences |
   | beam | post-seam practice | W = 131,072, L(150) = 23,379, 79 new floors |
   | 406 ×4 | #406 single bit | the weight floor at 52 replaces the OPEN weight-52 row; the 2⁸ ray closed for 11–17 zeros; D − 13 priced (484); new paragraphs on 482 and 483 |
   | multibit | #406 several bits | six-bit a = 0 exact set, a ≥ 1 forcing g, h ≤ 17 (486); the two signed reach polynomials for every even n (487) |
   | tubes ×2 | half tube | H_max(23) = 258; the on-chain birth law; the 275 incumbent on 40.9% of K = 24; the 33 decade-18 slices; a new paragraph on open growth above q/2 (494) |
   | units-swap-rung | {2,3} units | the largest-gap **lemma** (490) with the 65..84 bracket; a new **swap gap** subsection (428, 466, 495); a new **Rung 3a: the ridge window** subsection (458, 488) |
   | appendixA | Appendix A | the v2 gate (MAXBUILD = 502, run from `cleangate503/`, target 1,650+), and both DOIs |

2. **Every new number is in its origin report (V13, V14).** 32 constants across 14 reports, from 9,323 and 2,732 to 4.00616, 0.970415 and 23,379. Each one has to appear verbatim in the origin build's `.md` *and* in the v2 source.

3. **Two queue phrasings are corrected in the paper itself.**
   - **"PROVED c_closed/c_open < ∞ on 5/4, 7/4, 9/8".** 494 didn't prove that. It proved open growth > q/2 on all three tubes and the one-piece lemma on 5/4 and 9/8, which gives S_closed/S_open ≤ 1 + 2n/q. Finiteness still needs uniform window growth. The paper tags it CONDITIONAL, and V15 enforces that.
   - **"m = 1..86 dual-certified τ\*".** The independent re-certification reaches m = 82. For m = 83..86 the archive has one certifier. The paper says so in the Key 6.0 subsection and in the Corrections paragraph.

   The 488 result is stated honestly too. The window half is a theorem, the generic part of the period is OPEN, so 0.897791 stands and 0.8927645 is CONDITIONAL.

4. **Name scan: 0 hits, raw and exempted (V4).** The scanner runs twice: once on the files as they are, and once with the author and DOI lines removed (the queue's exemption). Both are clean. The planted-eponym lethal is still caught (V5).

## The checks

| id | what | result |
|---|---|---|
| V1 | strict structural check (braces, environments, `$`, `\ref`/`\label`, macros) | PASS |
| V2 | length 18–25 pages at 11pt | 21.4 |
| V3 | four lethal mutations of the `.tex` each fail the structural check | 4/4 |
| V4 | name scan, raw and exempted | 0 / 0 |
| V5 | planted eponyms caught | 2 |
| V6 | `.md` = `md502.py` output, byte for byte | PASS |
| V7 | `.tex` = v1 + 16 edits, byte for byte | PASS |
| V8 | all 21 v1 subsections survive | PASS |
| V9 | the five v1 parts + "What is new" + "Key 6.0" | PASS |
| V10 | labels: 5 no-go labels + `thm:lattice`, `thm:refund`, `thm:horizon`, `thm:sizecap`, `lem:gap` | PASS |
| V11 | every one of the 19 statements carries a tag | PASS |
| V12 | author credit and both DOIs on both editions | PASS |
| V13 | 32 new constants in their 14 origin reports | PASS |
| V14 | the same constants quoted in v2 | PASS |
| V15 | the two honesty corrections are in the text | PASS |
| V16 | no TeX engine, so no PDF claimed | PASS |
| V17 | `texcheck473` passes, `raw/texcheck.txt` | PASS |

## Claims and tags

| claim | tag |
|---|---|
| v2 is v1 plus exactly 16 edits | COMPUTER-ASSISTED (byte regeneration) |
| every new number is the origin build's own | COMPUTER-ASSISTED (32/32) |
| v2 compiles | OPEN here (no engine); structural validator PASSED |
| the mathematical content of each new statement | as tagged in the paper, inherited from builds 475–500 |

## What I'd do before uploading v2

1. **Compile it on a machine with TeX** and eyeball the five new statements and the new Key 6.0 score table. The structural check catches what breaks a build, not what looks bad on a page.
2. **Fill in the gate count.** Appendix A gives the v2 gate's *target* (1,650+), because the gate runs in Build 503, after this manuscript. Once 503 posts its number, a one-line edit to Appendix A (a 17th anchored edit) makes it exact.

---

# Build 503: The clean gate reaches 502. 1,864/1,864 live checks across 94 suites, 8,279 archive files re-hashed, 0 bytes and 0 timestamps touched, three fault injections caught. And the old gate couldn't see builds 480–502 at all

Folder: `cleangate503/`. Contents: `scripts/`, `raw/`, this file.

**Read-only deps used:**

- `readonlygate472/`, the gate itself. Its script is the source that `make_gate503.py` edits; it's never changed.
- every folder 416–502 (run live inside the scratch copy);
- `reposync411/` and `harness294/`.

Nothing outside `cleangate503/` was written. The gate's own output went to `/tmp/gate503out` first. It was copied into `raw/gate503/` only *after* the post-gate re-hash of the archive, as the queue asked.

| file | what it does |
|---|---|
| `scripts/make_gate503.py` | Derives `clean_gate503.py` from the read-only `readonlygate472/scripts/clean_gate472.py` by **17 anchored edits**, each marked `G503`. Each anchor must occur the stated number of times, or it stops. |
| `scripts/clean_gate503.py` | The extended gate. Usage: `clean_gate503.py OUTDIR [MAXBUILD]` (default 502). It needs `unshare` and `mount`, so root in this container. |
| `scripts/verify503.py` | 12 checks on the gate's own output. Writes `raw/verify.txt`. |
| `raw/gate503/` | The passing run: `E2_clean_gate.txt` (outer log), `E1_inner_stdout.txt`, `P0_before.tsv` (the 8,279-file pre-gate hash table), and `gate/` (every suite's transcript and `inner.json`). |
| `raw/gate503_run1/` | The first run, which went red, kept on purpose (see below). |
| `raw/gate503_console.txt` | The console of the passing run. |

---

## The short version

1. **PASSED: 1,864/1,864 live checks across 94 suites (COMPUTER-ASSISTED).** Inside a private mount namespace, with a scratch copy of the whole archive bound over the project path, the gate ran:
   - the Volume 4 seven suites (230);
   - all seven key referees, Key 3.0 → Key 6.0 (27 + 30 + 30 + 29 + 37 + 58 + **122**);
   - **every per-build verifier from 416 to 502**: 86 suites (419 has none of its own; the Key 4.0 arena covers it).

   The 474 gate read 1,285/1,285. The queue's target was 1,650+.

2. **The archive didn't move (COMPUTER-ASSISTED).** All 8,279 files were hashed before and after: SHA-256, size and mtime in nanoseconds. The result is **0 changed, 0 new, 0 missing**, and no new `.pyc` anywhere. Inside the copy, the chatty old suites rewrote their usual logs, exactly as in 474, and that's precisely why the copy exists.

3. **Three fault injections, all caught.**
   - **472's two:** a verifier with one tolerance set to 0 goes red (15/16), and a doctored 432 raw file (0.9071 → 0.9171) turns 470's verifier red (13/16).
   - **New for 503:** a doctored **478 certificate** (τ₈₂\* 51 → 52) turns the Key 6.0 referee red (112/114).
   - The comparer self-test catches a one-byte edit and a timestamp-only touch.

4. **The plot twist: run unchanged, the 472 gate would have passed while skipping 23 folders.** Its extended tier picks build folders with the pattern `4[1-7]\d`, which stops at 479. Pass it MAXBUILD = 502 and it accepts the argument, then quietly finds no folder for 480–502. You'd get a green light over a 473-sized archive. The 17 G503 edits widen the pattern, and V9 records why.

## What the 17 edits do

| edit | why |
|---|---|
| folder pattern `4[1-7]\d` → `4\d\d\|50\d` (two places: extended tier and scratch prerequisites) | so 480–502 run at all |
| verifier name `verifyNNN.py` **or** `atlas_verifyNNN.py` | 501's checker is `atlas_verify501.py` |
| count rule: **whichever summary comes last** wins, `a / b` or `N PASS[,] M FAIL` | the 475+ verifiers end in "N PASS, M FAIL" or "TOTAL N PASS M FAIL" (see run 1) |
| Key 6.0 referee joins the core tier, `--verify --full`, 122 | the milestone referee belongs next to Key 5.0's |
| a third fault injection on a 475+ raw file | so the injections reach the new campaign too |
| `/tmp/tree468` rebuilt from `diversebeam468/scripts/tree468.c` if missing | 468's verifier calls a prebuilt binary that the 474 session happened to have |
| an empty `/tmp/cg472/` made by the prerequisite scan is removed afterwards | so 472's own V15 ("scratch root removed") stays true outside the gate |
| scratch root `/tmp/cg503`, own folder excluded from the snapshot, docstring, usage lines, default MAXBUILD 502 | bookkeeping |

The copy marker is deliberately **not** renamed. 472's verifier uses `.cg472_copy_marker` to recognize "I'm inside a gate copy". Renaming it made 472's V15 go red in run 1.

## Run 1: red, and kept

The first run went **NOT PASSED: 1,850/1,947, 7 red suites**, with the archive untouched there too (0/0/0). Every red suite was gate-side, not a real failure:

| red suite | cause |
|---|---|
| Key 6.0 `--full`: 24/122 | the first count rule read the *last per-build line* ("24 PASS, 0 FAIL" from the archive check) instead of the final 122/122 |
| 496: 9/8 | the 472 rule took the "9/8" in a sentence about the 9/8 machine as a score |
| 497, 498: ?/? | "TOTAL 13 PASS 0 FAIL" has no comma, so the first count rule missed it |
| 499: 137/134 | "137 / 134", the decade-18 bounds, read as a score |
| 468: 2/4 | `/tmp/tree468` didn't exist in this session |
| 472: 14/15 | the renamed copy marker hid the "inside a copy" signal from 472's V15 |

All the 475–502 verifiers themselves printed full passes. I fixed the gate, not the verifiers, and the second run is the one that counts. V10 is a lethal for the count rule. On the real 496 transcript the 472 rule returns (9, 8), the new rule returns (13, 13), and on the Key 6.0 transcript the new rule returns (122, 122).

## The checks (verify503: 12/12)

| id | what |
|---|---|
| V1 | verdict line says PASSED |
| V2 | 1,864 = 1,864 ≥ 1,650, every suite green |
| V3 | every per-build verifier 416–502 that exists ran; 86 + 8 = 94 suites |
| V4 | Key 6.0 `--full` 122/122 in the core tier |
| V5 | real tree 8,279 files, 0 changed / 0 new / 0 missing |
| V6 | 0 new `.pyc` |
| V7 | three fault injections + comparer self-test |
| V8 | `clean_gate503.py` = 472 + exactly the 17 edits, regenerated byte for byte |
| V9 | the 472 folder pattern matches none of the 23 folders 480–502 |
| V10 | count-rule lethal on real transcripts |
| V11 | run 1 kept; untouched archive; its 7 reds are all gate-side |
| V12 | the stray empty `/tmp/cg472` is gone |

## Claims and tags

| claim | tag |
|---|---|
| 1,864/1,864 live checks over 94 suites, inside the copy | COMPUTER-ASSISTED |
| the real archive is byte- and timestamp-identical before and after | COMPUTER-ASSISTED |
| the unchanged 472 gate can't see 480–502 | PROVED (its pattern, checked on all 23 folder names) |
| run 1's reds were all gate-side | COMPUTER-ASSISTED (each transcript ends in a full pass) |

## Run it yourself

```
python3 -I -B cleangate503/scripts/clean_gate503.py /tmp/somewhere_outside_the_project 502
```

About 7 minutes on four cores (403 s here: 136 s to hash, 74 s to copy, 184 s of suites, the rest to re-hash and compare). It needs `gcc` with OpenMP, `gmpy2`, and root for `unshare -m`.

---

# Build 504: The loot box. The 278–504 brief, a two-page milestone card, a READY git audit with three chaptered commits printed (not run), a SHA-256 manifest for Zenodo v2, and all thirty write-ups in one file

Folder: `lootbox504/`. Contents:

- `scripts/` and `raw/`;
- `LOOTBOX_504.md` and `WRITEUPS_475_504.md`;
- this file.

**The one authorized file outside it:** `harness294/MASTER_BRIEF_278_504.md`.

**Read-only deps used:**

- every folder 475–503;
- `harness294/MASTER_BRIEF_278_474.md` (carried verbatim);
- `cleangate503/raw/gate503/` (the gate numbers);
- `.gitignore` (read, not edited);
- `reposync411/` and `harness294/`.

No git command was run. Nothing was committed, tagged, pushed or uploaded.

| file | what it does |
|---|---|
| `scripts/brief504.py` | Writes `harness294/MASTER_BRIEF_278_504.md`: a Build 504 note, then the 278–474 brief verbatim (its title line excepted), then section 11 from `raw/sec11_template.md`, with the 503 gate numbers read from `inner.json`. |
| `scripts/audit504.py` | P0, the git-readiness audit of 475–504 (`raw/P0_git_ready_475_504.txt`), the name scan (`raw/P0_namescan.txt`), and the Zenodo v2 SHA-256 manifest (`raw/E3_zenodo_v2_manifest.txt`). |
| `scripts/writeups504.py` | `WRITEUPS_475_504.md`: a header, a contents list, and each `buildNNN.md` verbatim, in order. Same shape as `lootbox474/WRITEUPS_445_474.md`. |
| `scripts/verify504.py` | 13 checks. Writes `raw/verify.txt`. |
| `LOOTBOX_504.md` | The two-page milestone card, in 5 boxes. |

---

## The short version

1. **The brief (E1).** `MASTER_BRIEF_278_504.md` keeps sections 0–10 byte for byte and adds **section 11** for 475–504:
   - 11.1 catalog entries, one per build;
   - 11.2 benchmark upgrades (19 rows);
   - 11.3 the Audit 269 placement;
   - 11.4 the executable state at 504;
   - 11.5 where each build lives.

   The three earlier briefs (278–410, 278–444, 278–474) are unchanged. Their SHA-256 hashes match the 503 gate's pre-run snapshot (V1).

2. **The loot box (E2).** `LOOTBOX_504.md` is about 1,200 words in the five boxes the queue named:
   - new PROVED theorems and closures;
   - the Key 5.0 → 6.0 scoreboard (the score doesn't move; the gears do);
   - the updated #406, half-tube, cone and Rung 3a boards;
   - surprises and plot twists, led by "the old gate was blind past 479";
   - the Zenodo v2 upload checklist and the top 3 post-500 targets.

3. **P0: name scan clean, git audit READY.** Every `.md` and `.tex` in 475–504 (raw/ excluded), plus the new brief, gets 0 eponym hits. The author line and DOIs in `seampaper_v2_502` are clean even without the exemption. The git audit over the 30 folders finds:
   - 0 files above 95 MB;
   - 0 `.pyc`;
   - nothing that would be tracked against `.gitignore`'s intent.

   Ready-to-paste commands for three chaptered commits are printed in `raw/P0_git_ready_475_504.txt`:
   - Arc I: 475–489;
   - Arc II: 490–499;
   - Arc III: 500–504 + the brief.

   `zenodopack475/`, Build 475's staging folder, is listed separately so you can decide whether it belongs in the repo.

4. **The Zenodo v2 manifest.** The SHA-256 of 12 headline files (the v2 `.tex`/`.md`, the v1 `.tex`, `KEY6_SPEC.md`, the Key 6.0 referee, the atlas and its checker, the 503 gate, the new brief, the loot box, the name scanner and the harness), plus all 30 build reports. The header carries concept DOI 10.5281/zenodo.25303789, v1 10.5281/zenodo.25303790, and the author credit. V11 re-hashes every file outside this folder.

5. **The write-ups.** `WRITEUPS_475_504.md` holds all 30 reports verbatim, 475 through this one, checked byte-inclusive and in order (V13).

## The order things were done in

The brief, the audit and the manifest all read the archive, and some of them describe each other. So the order matters:

1. wrote `LOOTBOX_504.md`, this report and the scripts;
2. archived the folder once, so `lootbox504/` exists in the project;
3. wrote the brief, which is the one outside file;
4. ran the audit, name scan and manifest over the archive, which now includes the brief and the loot box;
5. built the write-ups, which include this report;
6. ran `verify504.py`;
7. archived the folder again.

The manifest's hashes of `lootbox504/` files describe step 4. Because they're in this folder, V11 doesn't hold them to the final state. Every other hash is final.

## The checks (verify504: 13/13)

| id | what |
|---|---|
| V1 | the 278–410, 278–444 and 278–474 briefs are byte-identical to the 503 snapshot |
| V2 | the new brief carries the 278–474 brief verbatim before section 11 |
| V3 | section 11 has one catalog entry per build, 475..504 in order |
| V4 | the where-table lists 475..504, and every folder exists |
| V5 | the gate numbers in the brief are the gate's own `inner.json` |
| V6 | the loot box has the five named boxes in order |
| V7 | the loot box is ≤ 1,300 words and quotes 1,864/1,864 |
| V8 | P0 name scan clean, including the new brief |
| V9 | lethal: two planted eponyms are caught |
| V10 | git audit READY, 0 > 95 MB, 0 `.pyc`, no `.git` created |
| V11 | the manifest re-hashes clean and carries both DOIs and the author |
| V12 | lethal: a one-hex-digit change to a manifest line fails |
| V13 | write-ups: 30 reports verbatim, in order |

## Claims and tags

| claim | tag |
|---|---|
| the brief, loot box and write-ups quote only numbers from the build reports and the 503 gate | COMPUTER-ASSISTED (V2–V7, V13) |
| 475–504 is git-ready under the current `.gitignore` | COMPUTER-ASSISTED (audit) |
| nothing was committed, tagged, pushed or uploaded | by construction (no git command is in any script) |

## Campaign close: 475–504 in one paragraph

Thirty builds, one at a time. Here's what they did:

- Rebuilt both half-locks of the seam from exact gears: the refund, the cube, the shot bound and the size cap.
- Closed the #406 weight floor at 52 and pushed the shadow ray to 18.
- Proved a handful of structural lemmas: the largest gap, open growth above q/2, one piece per word, D ≠ 0 behind the kin wall, and the swap gap by size.
- Wrapped everything in a Key 6.0 referee, a 40-entry atlas, a version-2 preprint and a clean gate that now replays **1,864** checks without touching a byte.

The empty cell is exactly where it was. But the two sentences that would close it are now written in terms of objects we can compute exactly, and that's the most honest progress a campaign like this can report.
