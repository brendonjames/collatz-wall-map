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
