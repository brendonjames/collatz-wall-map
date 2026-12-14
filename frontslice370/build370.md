# Build 370: the lookahead slicer. s_min on B₃,₂ now runs past m = 78, the table needs a clock as well as a residue, and the warm constant at ρ_c *is* Build 332's tree overcount

Folder: `frontslice370/` (`scripts/`, `raw/`, this file).

**Scripts:**

| Script | What it does |
|---|---|
| `frontslice370.c` | The frontier slicer. Four machines (B₃,₂, B32P, B₅,₂, B₅), depth-indexed lookahead tables T_L[d], exact final collapse, OpenMP over a depth-16 frontier, cheaper child first, witness rebuilt digit by digit. |
| `p0phase370.py` | The first probe that showed the brief's table is missing a clock. |
| `ctrl370.py` | P0.1 proof checks (table against exact integer brute force; the depth dependence and its period), the −5 / −9 ghosts. |
| `verify370.py` | Re-runs every witness on the real relay in Python big integers, with 319's ping-pong run law. |
| `fit370.py` | The front-lag fits. |
| `e2_370.py` | The warm deficit ledger (four machines plus the ghost) and the critical decay at ρ_f, with an independent-coin comparison tree. |
| `mkbrief370.py` | Builds `harness294/MASTER_BRIEF_278_370.md` and resyncs `BLINDSPOT_CHALLENGE.md`. |

**Raw (`raw/`):** `P0_regress_B32_1_78.txt`, `P0_regress_B5_1_98.txt`, `P0_timing.txt`, `P0_Lsweep.txt`, `E1_push_B32.txt`, `E1_push_B5.txt`, `E1_verify.txt`, `E1_fits.txt`, `E2_warm_ledger.txt` / `.json`, `E2_critical.txt`, `CTRL370.txt`, `CTRL_B32P.txt`, `harness.txt`.

**Synced from disk:** `gibbsfreeze340/` (`build340.md`, `N_B32.json`, `N_B5.json`, the five full histograms, `E1_frontier_fit.txt`), `pingpongtree319/` (`build319.md`, `macrotree319.c`, `macrotreeB5.c`, every `tree_K*.txt` and `B5_K*.txt`, `verifydeep319.py`), `physpart327/build327.md` (the machine definitions in its scanner), and `harness294/MASTER_BRIEF_278_367.md` (the latest brief on disk; the brief named 278_339).

**Words.** "The ρ-weighted measure" for the weighted word count, "freezing point" for ρ_f, "front lag" for s_min(m) − c_step·m, "{0,1}-digit set" as always.

---

## The short version

1. **The brief's lookahead table is exact only once you give it a clock (PROVED).** The cheapest L-step continuation of a relay state depends on z mod 8^L **and on the depth d mod 8^(L−1)**, because the appended digit is multiplied by 9^d. A depth-blind table is wrong on 4044 of 4096 residues at L = 4. With the depth added, the table is exact, admissible, and collapses the last L levels in one load, exactly as you said. One 8-step table costs 16 MB and 0.05 s.

2. **The slicer reproduces 319 to the bit and beats it 5× on the hard proofs (COMPUTER-ASSISTED).** It gets s_min(1..78) on B₃,₂ (78/78) and s_min(1..98) on B₅ (98/98) with 0 mismatches. On 4 cores, **m = 79, K = 49 is UNSAT in 169 s against 319's 904 s**, m = 78, K = 47 in 57 s, and the SAT side is almost free (1.9 s at K = 48).

3. **New exact front values (COMPUTER-ASSISTED, every witness re-run in big integers).**
   - **B₃,₂: s_min(79) = s_min(80) = s_min(81) = 50, s_min(82) = 51, s_min(83..85) = 52, s_min(86) = 53.** So a weight of ≤ 52 buys at most 85 relay steps, and s_min(m) ≥ 53 for every m ≥ 86.
   - **B₅: s_min(99..103) = 27, s_min(104..106) = 28, s_min(107..110) = 29.**

4. **The tree under a weight cap is all trunk (MEASURED).** Collapsing the last 10 levels instead of the last 5 saves 285 nodes out of 233 million. And 32 KB tables beat 16 MB ones on the wall clock, because every node of the deep table is a cache miss. The 8-step table you designed is exact and correct, but the 5-step table is the one that wins.

5. **The longer lever arm doesn't settle log-lag against a faster line (MEASURED).** Over the whole range, the log lag still fits better (RSS 20.2 vs 24.6 on B₃,₂; 16.6 vs 24.3 on B₅). But as an out-of-sample test the two machines split. The 8 new B₃,₂ values sit 0.3–1 bit *above* 340's log curve, so the free line 0.5505·m predicts them better (RSS 1.47 vs 2.31). The 12 new B₅ values favour the log curve (1.08 vs 1.93). Honest call: OPEN, with B₃,₂ leaning slightly fast.

6. **The warm constant at ρ_c is Build 332's tree overcount, read from the other side (MEASURED to 4 digits).** On B₃,₂, C(ρ_c) = 0.24448 and 1/4.090 = 0.24450. On B₅, 0.27656 against 1/3.613 = 0.27678.

7. **The warm constant is a six-level object on B₃,₂ (PROVED first level + COMPUTER-ASSISTED ledger).** The forced root coin alone gives C^(1) = 4ρ²/(1+ρ)², about 41% of the deficit on every machine. The first 6 levels give 98.8% at ρ = ½, with a period-2 ringing that settles by L = 9. B₅ and B₅,₃ overshoot early and hand some back.

8. **At the freezing point the real tree decays faster than an independent-coin tree.** The real tree goes like about m^(−1.1) on B₃,₂ (MEASURED on exact intervals to m = 41). The coin tree goes like about m^(−0.6), drifting to the m^(−1/2) law (HEURISTIC simulation). Neither −½ nor −3/2 fits the real tree; it sits near −1.

9. **Controls all pass.** B32P gives s_min = 3 flat to m = 190 in 0.04 s. The −5/−9 ghosts sit at the top weight 3m − 1. B₅,₂ gives 0.16061 and B₅,₃ gives 0.29716. **SELFTEST PASSED** and **VERIFY PASSED 45/45**. `MASTER_BRIEF_278_370.md` is written and `BLINDSPOT_CHALLENGE.md` is resynced.

---

## P0. Premise checks

### P0.1 The lookahead table is exact, but it needs a clock (PROVED, with a correction)

**The setup.** A depth-d node of 319's tree carries an exact integer state z_d (root z₀ = 0). Its child for letter e ∈ {L, L′} appends the octal digit t = (target_e − z_d) mod 8, with target 3 for L and 7 for L′, at weight cost S₂(t). The new state is

  z_(d+1) = (9·(z_d + t·9^d) + off_e) / 8,  off_L = 5, off_L′ = 9.

**The brief's claim** was that the cheapest L-step continuation depends only on z_d mod 8^L. **That's not quite right, and the reason is the 9^d.** The digit gets multiplied by 9^d before it's added, so the low bits of the child depend on 9^d mod 8^L, which changes with d.

**The corrected statement (PROVED).** Write T_r[d](x) for the minimum extra weight over all 2^r continuations of r steps from depth d. Then:
1. T_r[d] depends only on x = z_d mod 8^r. *Induction on r:* the digit t reads only z_d mod 8. The child's residue u mod 8^(r−1) equals ((9·(x + t·(9^d mod 8^r)) + off) mod 8^r) >> 3, so it is determined by x and by the depth d. The recursion is T_r[d](x) = min over e of [S₂(t_e) + T_(r−1)[d+1](u_e mod 8^(r−1))].
2. The dependence on d is real, and it has period 8^(r−1) in d, because 9 has order 8^(r−1) mod 8^r.
3. **Admissible pruning.** If m − d ≥ L and w + T_L[d](z_d mod 8^L) > K, no depth-m descendant has weight ≤ K: every such descendant passes through one of the 2^L continuations, and weight never drops.
4. **Exact collapse.** If m − d = r ≤ L, the minimum weight over all depth-m descendants is exactly w + T_r[d](z_d mod 8^r). So a search for "is there a depth-m node of weight ≤ K" only has to walk to depth m − L. Your "read that second half again" is correct as stated, once the table carries the depth.

**Checks (`raw/CTRL370.txt`, COMPUTER-ASSISTED):**
- Depth-indexed tables against exact big-integer brute force from random z of size up to 16·9^d, random d < 80: 0 mismatches in 1800 trials each for L = 1…4, and 0 in 360 for L = 5.
- Most residues care about the clock. For L = 2, 48 of 64 residues change cost with d. For L = 3 it's 484 of 512, and for L = 4 it's 4044 of 4096. For example, x = 0 costs 2 bits at depth 1 but 4 bits at depth 8 (L = 2), and 2 bits at depth 73 but 7 bits at depth 479 (L = 4).
- The period 8^(L−1) checks exactly for L = 2, 3, 4.
- A depth-blind table (the minimum over all d) is still admissible, but it's weak. The mean exact cost is 2.87 bits at L = 3 and 3.65 at L = 4. The mean depth-blind floor is 1.46 and 1.48. Forgetting the clock throws away more than half the pruning.
- The machine-specific tables are built the same way on B₅ (digits mod 4, clock 5^d), B₅,₂ (clock 25^d) and the ghost B32P (offset −7).

**Cost.** One depth-indexed table for L = 8 is 16 MB and takes 0.05 s. The whole stack for m = 63 takes 3 s on one core. That's cheap.

### P0.2 The engine, the regression and the speed

**What the slicer does.** It runs a depth-first search to depth m − L only. At every node it prunes with w + T_L[d] > K, and at depth m − L it answers exactly from the table. It tries the cheaper child first and stops at the first witness. Then it rebuilds the last L digits greedily from the exact residue costs and prints the whole witness.

**The surprise in the speed (MEASURED, `raw/P0_Lsweep.txt`).** Deeper tables prune more nodes, but they lose on the wall clock. The test was m = 63, K = 40 (UNSAT), on one core:

| L (prune table) | table per depth | nodes visited | wall |
|---|---|---|---|
| 4 | 4 KB | 332,014,615 | 7.4 s |
| **5** | **32 KB** | **233,350,360** | **5.9 s** |
| 6 | 256 KB | 165,107,936 | 10.4 s |
| 7 | 2 MB | 117,588,012 | 20.6 s |
| 8 | 16 MB | 84,138,527 | 24.0 s |
| 5, plus an 8-step second tier near the budget | | 84,139,459 | 18.3 s |

There's one table per depth. With 16 MB tables, every node is a cache miss into a different gigabyte-sized stack, and the memory latency eats the pruning. At 32 KB per depth the whole stack sits in L2, and the engine runs about 40 million nodes per second per core.

**The final collapse barely matters, and that's a finding about the tree.** Holding L = 5 for pruning and raising only the exact-collapse table at depth m − L_F:

| L_F | 5 | 8 | 9 | 10 |
|---|---|---|---|---|
| nodes | 233,350,360 | 233,350,332 | 233,350,266 | 233,350,075 |

Collapsing the last 10 levels instead of the last 5 saves 285 nodes out of 233 million. **Under a weight cap, the tree is all trunk and no crown.** Almost every node sits at shallow depth, at a weight close to K, with too little budget left to get anywhere. The lookahead pays exactly where it bites the top weight shells. That's why the 5-step table, applied at every depth, is the winner.

**Regression (COMPUTER-ASSISTED, `raw/P0_regress_*.txt`).**
- **B₃,₂: s_min(1) … s_min(78) reproduces 319's `tree_K49` line exactly: 78 of 78, 0 mismatches.** One core, 12.7 min, scanning m upward from K = 0.
- **B₅: s_min(1) … s_min(98) reproduces 319's `B5_K26` line exactly: 98 of 98, 0 mismatches.** One core, 79 s, with 4-digit tables (L = 8, 64 KB per depth, the B₅ optimum).
- Every witness re-runs on the real relay in Python big integers (`verify370.py`): run length ≥ m, S₂(X) = K, and the ping-pong run law (run length = ⌊v/3⌋, v ≡ 2 mod 3 on every handing-off run) holds on all of them. Result (`raw/E1_verify.txt`): **B₃,₂ 86 of 86 witnesses OK, B₅ 110 of 110 OK, 0 failures.**

**Timing against 319 (4 cores, `raw/P0_timing.txt`):**

| test | slicer | nodes | 319 (whole tree to K) |
|---|---|---|---|
| m = 78, K = 47 (UNSAT) | **57 s** | 9.58·10⁹ | 295 s (3.87·10¹⁰ nodes) |
| m = 78, K = 48 (SAT) | **1.9 s** | 3.2·10⁸ | 505 s |
| m = 79, K = 49 (UNSAT) | **169 s** | 2.77·10¹⁰ | 904 s (1.12·10¹¹ nodes) |

That's 5.3× on the hard UNSAT proof. A SAT answer is almost free, because the cheapest child goes first and the search stops at the first witness. One engineering note: the first 4-core run was slower than one core, because the per-thread node counters shared a cache line. Padding them fixed it.

---

## E1. Pushing the front

### E1.1 B₃,₂ past m = 78 (COMPUTER-ASSISTED, `raw/E1_push_B32.txt`)

Scanning m upward from K = 50 on 4 cores, 85 min in all (the brief budgeted 30; I let it run to the next whole step of the front):

| m | K tested | answer | nodes | wall |
|---|---|---|---|---|
| 79 | 49 | UNSAT | 2.77·10¹⁰ | 169 s |
| 79 | 50 | **SAT → s_min(79) = 50** | 9.3·10⁸ | 5.7 s |
| 80 | 50 | **SAT → 50** | 9.2·10⁸ | 5.7 s |
| 81 | 50 | **SAT → 50** | 3.79·10¹⁰ | 228 s |
| 82 | 50 | UNSAT | 4.72·10¹⁰ | 285 s |
| 82 | 51 | **SAT → 51** | 6.45·10¹⁰ | 393 s |
| 83 | 51 | UNSAT | 8.03·10¹⁰ | 500 s |
| 83 | 52 | **SAT → 52** | 2.7·10⁹ | 17 s |
| 84 | 52 | **SAT → 52** | 2.7·10⁹ | 16 s |
| 85 | 52 | **SAT → 52** (found late) | 1.10·10¹¹ | 1217 s* |
| 86 | 52 | UNSAT | 1.37·10¹¹ | 1368 s* |
| 86 | 53 | **SAT → 53** | 4.5·10⁹ | 30 s |

\* shared the cores with the B₅ run.

**So s_min(79..86) = 50, 50, 50, 51, 52, 52, 52, 53.** In 319's language, M(49) = 78, M(50) = 81, M(51) = 82, M(52) = 85, and M(53) ≥ 86. Because s_min never decreases, each UNSAT line proves the bound for every larger m: **s_min(m) ≥ 53 for all m ≥ 86.**

The witnesses (`raw/E1_verify.txt`) are 233–246-bit integers. Each runs its relay for exactly m steps (or one more) and has binary weight exactly K. Each obeys 319's ping-pong law: run length ⌊v/3⌋, and v ≡ 2 mod 3 at every handoff. The witnesses the search finds first come from two old families. At m = 79, 80, 83, 84 and 86 they share a 26-digit prefix (3 7 3 3 1 5 4 0 5 1 0 0 2 1 0 0 7 0 1 0 2 0 0 0 4 1) with the slicer's m = 71–78 witnesses. At m = 81, 82 and 85 they share the prefix 7 2 0 3 1 6 2 2 5 1 0 4 … with its m = 66, 67 and 69 witnesses. **The front keeps being carried by extensions of the same two words, not by new ones.** That is a statement about the first witness found with the cheaper child tried first. Other words of the same weight may exist; the slicer stops at one.

The cost of one more bit of K is ×1.7 in nodes, matching the tree's growth ratio 1.7024 from 319. The next proof (K = 53 UNSAT) would take about 40 minutes on 4 cores.

### E1.2 B₅ past m = 98 (COMPUTER-ASSISTED, `raw/E1_push_B5.txt`)

Same engine with 4-digit tables (L = 8). B₅ ran on 2 threads beside B₃,₂, starting from K = 26:

- **s_min(99..103) = 27, s_min(104..106) = 28, s_min(107..110) = 29.**
- The UNSAT proofs were K = 26 at m = 99 (1.33·10⁹ nodes, 76 s), K = 27 at m = 104 (3.2·10⁹, 174 s) and K = 28 at m = 107 (7.7·10⁹, 389 s).
- On B₅ each extra bit costs about ×2.3, so K = 29 UNSAT is about 15 min and K = 30 about 35 min.
- I stopped at m = 110, a 12% longer lever arm, not the 25% the brief hoped for. The B₅ front gets 1 bit per about 4.5 steps, so m = 125 would need K = 32 proofs, about 3 hours here.

All 110 witnesses re-run on the real B₅ map (y ≡ 3 mod 4 ↦ (5y + 1)/4, y ≡ 1 mod 4 ↦ (5y + 3)/4) with the right length and weight.

### E1.3 The front-lag fits on the longer lever arm (MEASURED, `raw/E1_fits.txt`)

Three models: (A) s_min − c_step·m = a·ln m + b; (B) a free line a·m + b; (C) the no-coupling log lag with the slope fixed at (3/2)/ln(1/ρ_f) (0.963 on B₃,₂, 0.718 on B₅).

| machine, window | A: log lag | B: free line | C: fixed log slope |
|---|---|---|---|
| B₃,₂, m = 10..86 | 1.230 ln m + 2.49, RSS **20.2** | 0.5514 m + 5.66, RSS 24.6 | RSS 21.9 |
| B₃,₂, m = 50..86 | 2.05 ln m − 1.06, RSS 9.7 | 0.5526 m + 5.48, RSS 9.7 | RSS 10.8 |
| B₅, m = 10..110 | 1.160 ln m − 0.49, RSS **16.6** | 0.2427 m + 2.72, RSS 24.3 | RSS 24.1 |
| B₅, m = 50..110 | 1.18 ln m − 0.63, RSS 6.8 | 0.2356 m + 3.27, RSS 6.6 | RSS 7.5 |

**The out-of-sample test is the sharp part.** I fit on the old range only (m ≤ 78 or ≤ 98) and predicted the new values:

| | log-lag fit, RSS on new points | free-line fit, RSS on new points |
|---|---|---|
| B₃,₂, m = 79..86 (8 values) | 2.31 | **1.47** |
| B₅, m = 99..110 (12 values) | **1.08** | 1.93 |

340's own curve 0.521857m + 1.15 ln m + 2.75 predicts 49.0, 49.5, 50.1, 50.6, 51.2, 51.7, 52.2, 52.8 for m = 79..86. The truth is 50, 50, 50, 51, 52, 52, 52, 53, so it runs 0.3–1 bit low at first and catches up by m = 85–86.

**Reading (MEASURED).** Over the whole range the log lag is still the better two-parameter description on both machines. On the last 30–40 values of each machine the two models are indistinguishable (RSS 9.7 vs 9.7, 6.8 vs 6.6). The new B₃,₂ points lean fast, and the new B₅ points lean log. The front is an integer staircase, and one-bit jumps are the same size as the difference between the models out here. **Telling 0.5219m + O(ln m) from about 0.55m would need roughly m ≈ 150, where the two differ by about 4 bits.** That's K ≈ 85, out of reach for any tree that is exponential in K. OPEN.

---

## E2. The warm constants and the freezing point

### E2.1 The warm deficit ledger (COMPUTER-ASSISTED from 340's exact full histograms, `raw/E2_warm_ledger.txt`)

C^(L)(ρ) := Z_L(ρ)/G(ρ)^L, where G = 2·((1+ρ)/2)^b is the coin model's growth per step. That's (1+ρ)³/4 for the 3-bit machines, (1+ρ)²/2 for B₅ and (1+ρ)⁴/8 for B₅,₃. All the numbers are exact sums over full histograms: m ≤ 30 (B₃,₂), 32 (B₅), 26 (B₅,₂), 20 (B₅,₃), 28 (B32P).

**The first level has a closed form (PROVED).** The root's state is z = 0, so its coin is forced.
- On B₃,₂ the root's digits are 3 and 7, at weights 2 and 3. So Z₁ = ρ²(1+ρ) and **C^(1) = 4ρ²/(1+ρ)²**. That's 0.4444 at ρ = ½, which matches the table.
- On B₅ the root's digits are 3 and 1, at weights 2 and 1, so **C^(1) = 2ρ/(1+ρ)**, which is 0.6667 at ρ = ½.
- One forced coin already accounts for about 41% of the whole deficit on every machine (in ln C). That share is 0.414 on B₃,₂, 0.404 on B₅, 0.443 on B₅,₂ and 0.431 on B₅,₃ at ρ = ½.

**At ρ = ½:**

| machine | C^(L) for L = 1 … 8 | final | share of ln C_final by L = 1…6 | first L with the two-level average within 1% |
|---|---|---|---|---|
| B₃,₂ | 0.444 0.263 0.234 0.173 0.180 0.145 0.153 0.138 | 0.14122 (m = 30) | 0.41 0.68 0.74 0.90 0.88 **0.99** | 9 |
| B₅ | 0.667 0.444 0.428 0.359 0.333 0.322 0.357 0.364 | 0.36660 (m = 32) | 0.40 0.81 0.85 1.02 1.10 1.13 | 18 |
| B₅,₂ | 0.444 0.395 0.410 0.272 0.369 0.323 0.228 0.212 | 0.16061 (m = 26) | 0.44 0.51 0.49 0.71 0.55 0.62 | 11 |
| B₅,₃ | 0.593 0.351 0.278 0.292 0.245 0.262 0.299 0.306 | 0.29716 (m = 20) | 0.43 0.86 1.06 1.01 1.16 1.10 | 16 |

**The answer to "how many steps make 99%?"** On B₃,₂ at ρ = ½, the first 6 levels carry 98.8% of the deficit in ln C. But the sequence rings with period 2: it reaches 0.988 at L = 6, falls to 0.958 at L = 7, and overshoots to 1.022 at L = 9. The two-level average settles inside 1% from L = 9 on.
- So the warm constant is a **six-level object on B₃,₂**: one forced coin (41%), then five more levels of a coin that hasn't mixed yet.
- On B₅ and B₅,₃ the first levels **overshoot**: B₅ reaches 1.13× the final ln C at L = 6, then comes back from above. The early tree on those machines is *thinner* than the final ratio says, and levels 7–18 hand some of it back.
- B₅,₂ is the slow one: half the deficit at L = 1, and nothing much until L = 7–12. Its 25ᵈ clock takes longer to mix mod 8.

**At ρ = ρ_c, where G = 1 (the brief's direct test):**

| machine | ρ_c | C at the last exact level | Build 332's tree overcount, inverted |
|---|---|---|---|
| B₃,₂ | 2^(2/3) − 1 = 0.587401 | **0.24448** (m = 30) | 1/4.090 = **0.24450** |
| B₅ | √2 − 1 = 0.414214 | **0.27656** (m = 32) | 1/3.613 = **0.27678** |
| B₅,₂ | 0.587401 | 0.27512 (m = 26) | — |
| B₅,₃ | 2^(3/4) − 1 = 0.681793 | 0.61883 (m = 20) | — |

**They agree to 4 digits on B₃,₂ and 3 digits on B₅ (MEASURED, a strong numerical identity).** At ρ_c the coin model's expected word count at each weight is exactly the weighted count with G = 1. So 332's "the tree has 4.09× fewer words than the coin" and 340's warm constant are the same number seen from two sides. The overcount isn't a separate mystery. It's the carry deficit at the one temperature where the coin model's growth is exactly 1. I haven't written a proof that the two limits coincide in general; it is MEASURED to 4 digits.

**The planted ghost B32P is the control (PASS).** Its C^(L) *grows* without bound at every ρ < 0.7: 51 at ρ = ½ and m = 28, and 6.6·10⁶ at ρ = 0.26. The ghost word y = 7 keeps Z ≥ ρ³ while G^m → 0, exactly as it should. At ρ = 0.8, where G > 1, it settles near 0.887, so a ghost is visible only on the cold side of ρ_c. The real machines never grow.

### E2.2 The critical decay at the freezing point (`raw/E2_critical.txt`)

**The real tree (COMPUTER-ASSISTED intervals, MEASURED fit).** I used 340's exact spectrum N_m(w) (w ≤ 49 on B₃,₂, w ≤ 26 on B₅), with the truncation interval [Z^(≤K), Z^(≤K) + missing·ρ^(K+1)]. It stays tight (relative width < 10⁻³) to m = 41 on B₃,₂ and m = 38 on B₅.

| machine, ρ_f | Z_m/G^m at m = 10, 20, 30, 40 | power fit |
|---|---|---|
| B₃,₂, 0.2105839 | 2.77e−3, 6.72e−4, 5.18e−4, 4.18e−4 | m^(−1.14) over 15…41; m^(−1.06) over 25…41; two-point 20 → 40: m^(−0.68) |
| B₅, 0.1236307 | 3.84e−2, 7.65e−3, 5.22e−3, (4.4e−3 at 35) | m^(−1.48) over 15…38; m^(−1.34) over 20…38 |

The staircase is rough, because s_min jumps by whole bits, so the fitted exponent depends on the window. 340's "m^(−0.7)" was a two-point read from 20 to 40. The least-squares exponent over the whole tight window is about −1.1 on B₃,₂ and −1.3 to −1.5 on B₅.

**The independent-coin tree (HEURISTIC simulation).** Every node gets a fresh uniform coin, and the two children's weights are S₂(c) and S₂(c) + 1. The law of Z_m comes from Z_m = ρ^S·(Z′ + ρZ″) with S ~ Bin(b − 1, ½), run as a pool of 2·10⁶ samples to m = 200. The exact mean is 1 at every m, but the typical value (exp of the mean log) decays:

| | m = 15 | 45 | 100 | 200 | exponent over 15…45 | 60…200 |
|---|---|---|---|---|---|---|
| B₃,₂ coin tree | 9.4e−2 | 4.8e−2 | 2.8e−2 | 1.9e−2 | **−0.61** | −0.60 |
| B₅ coin tree | 1.1e−1 | 5.7e−2 | 4.6e−2 | 3.2e−2 | −0.60 | −0.41 |

So the no-coupling critical tree sits near **m^(−1/2)**, the slow "typical value at the critical point" law, and **not** m^(−3/2). It drifts toward −½ from above at large m (B₅ is already at −0.4 by m = 200; the pool's own sampling noise is visible in its mean, which wanders between 0.45 and 1.5).

**Verdict (MEASURED).** The real tree decays **faster** than the independent-coin tree at the freezing point: about m^(−1.1) against m^(−0.6) on B₃,₂. The extra decay is the same carry thinning near the front that 340 found at ρ = ¼, and it shows up as the front's log lag. Neither the pure −½ nor the absorbing-front −3/2 fits the real tree cleanly on this range. It sits between them, closer to −1.

---

## Controls

| control | what it must do | result |
|---|---|---|
| s_min(1..78) on B₃,₂ | match 319 to the bit | 78/78 ✓ |
| s_min(1..98) on B₅ | match 319 to the bit | 98/98 ✓ |
| Planted positive ghost B32P | s_min(m) = 3 flat, found at once | s_min(1) = 2 and **s_min(m) = 3 for every m = 2…190**, all 190 in **0.04 s**. Witness y = 7 (digits 7, 0, 0, …) ✓ |
| Negative ghosts −5, −9 | sit at weight 3m − 1, the top of the tree | the all-L and all-L′ words are 8^m − 5 and 8^m − 9, weight 3m − 1, for m = 2…60; they're the only two words of weight 3m − 1 in the full histograms m = 2…30 ✓ |
| Table against brute force | exact | 0 mismatches (P0.1) ✓ |
| Depth-blind table | must be shown to fail as an exact table | 48/64, 484/512, 4044/4096 residues change with the clock ✓ |
| B₅,₂ warm constant | 340's 0.1606 | 0.16061 ✓ |
| B₅,₃ warm constant | 340's 0.297 | 0.29716 ✓ |
| Witness re-run | every witness on the real map | 86/86 (B₃,₂) and 110/110 (B₅) re-run OK ✓ |
| `blindspot_harness.py --selftest` | pass | **SELFTEST PASSED** ✓ |
| `universal_seam.py --verify` | pass | **VERIFY PASSED: 45 of 45 checks** in 2.45 s ✓ |

**The lethal-control reading.** The slicer finds B32P's eternal ghost in one byte-load per level and never confuses it with a front. The B₅ push uses the same engine, and B₅ has positive cycles of its own. Nothing in s_min can tell 3x+1-type from 5x+1-type behaviour, so none of the new frontier values is progress on the empty cell. They sharpen a meter.

---

## Audit 269 placement

| Result | Tag | Bucket | Window | Moves the empty cell? |
|---|---|---|---|---|
| T_r[d] depends on (z mod 8^r, d mod 8^(r−1)); admissible prune and exact collapse | PROVED | A | all z, all d | No |
| The brief's depth-free table is not exact | PROVED (explicit residues) | A | — | No |
| Regression 78/78 (B₃,₂), 98/98 (B₅) | COMPUTER-ASSISTED | D | m ≤ 78, ≤ 98 | No |
| 5-step tables beat 8-step tables on the wall clock; collapse depth is irrelevant | MEASURED | meta | this machine | No |
| B₃,₂: s_min(79..86) = 50, 50, 50, 51, 52, 52, 52, 53; s_min(m) ≥ 53 for m ≥ 86 | COMPUTER-ASSISTED | D | finite | No |
| B₅: s_min(99..110) = 27 ×5, 28 ×3, 29 ×4 | COMPUTER-ASSISTED | D | finite | No |
| Log-lag vs linear on the longer arm | MEASURED | C | m ≤ 86 / 110 | No |
| C^(1) = 4ρ²/(1+ρ)² (B₃,₂), 2ρ/(1+ρ) (B₅) | PROVED | A | — | No |
| Six levels carry 99% of ln C on B₃,₂ at ρ = ½; period-2 ringing; B₅ overshoots | COMPUTER-ASSISTED | C | m ≤ 30 / 32 | No |
| Warm constant at ρ_c = inverse of 332's overcount (0.24448 vs 0.24450; 0.27656 vs 0.27678) | MEASURED | C | m ≤ 30 / 32 | No |
| Real critical decay ≈ m^(−1.1) (B₃,₂), coin tree ≈ m^(−0.6) → −½ | MEASURED / HEURISTIC | C | m ≤ 41 / 200 | No |
| B32P flat at 3; −5/−9 at 3m − 1 | PROVED + COMPUTER-ASSISTED | control | m ≤ 190 | No |

**Status ledger.**
- PROVED: the clocked lookahead lemma; C^(1) closed forms; the ghost weights.
- COMPUTER-ASSISTED: regression, every new s_min value, the warm ledger to the exact histogram depth, the intervals at ρ_f.
- MEASURED: the speed findings, the fits, the ρ_c identity.
- HEURISTIC: the independent-coin critical exponent (pool simulation).
- OPEN: a proof that the warm constant at ρ_c equals the tree overcount in general; whether the front lag is ln m or a slightly faster slope.

**The empty cell is still empty.** This build sharpens the front meter and explains the warm constants. It doesn't touch the forward statement about an aperiodic orbit.

---

## Where this points

1. **The slicer is the right tool for the next K only if the trunk gets cut.** All the cost is in shallow nodes near the weight cap. A bound that sees further than 5 steps *cheaply* would pay off far more than a deeper table. One option is a two-level bound: the 5-step table plus a precomputed floor on the 5 steps after that, maximised over the residues the first block can reach. That is still exact and admissible, and it might give the ×1.7-per-bit search one or two more bits.

2. **The ρ_c identity wants a proof.** At G = 1 the weighted count is a pure word count, and 332's overcount is a ratio of word counts. Writing both as the same limit of a ratio of exact sums should be a short argument. Then the six-level ledger becomes a six-level *formula* for the overcount.

3. **The front-lag question is out of reach by trees.** The two models separate by about 4 bits only near m = 150. A cheaper probe is the *second* lightest word, or the number of words within 2 bits of the front. Those counts are exactly where 340 found the carry factor living, and the slicer can count them in the same pass.
