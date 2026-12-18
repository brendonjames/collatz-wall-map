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
