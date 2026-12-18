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
