# Build 464: halfk23full_464, the full K = 23 half-tube certificate and where 1.4802 lives

**Read-only deps:** `halfk24_438/`, `sparsehalf387/`, `halfsteer388/`, `reposync411/`, `harness294/`. Nothing outside this folder was written.

## The short version

1. **H_max(23) = 258 is now closed for 100% of N.** Every odd integer whose launch k₀ has at most 23 one-bits dies in at most 258 steps, and exactly one integer of weight 23 reaches 258. That integer is 438's witness: the weight-22 champion plus bit 252. All 4255 weight-8 root tasks finished in 931.5 s of wall time against a 1050 s deadline. That includes the 3333 tasks that 438 had to skip, which ran first. **Tag: COMPUTER-ASSISTED (exact arithmetic, every interval fast path backed by an exact fallback).**
2. **Every newborn cell state sits on one chain.** Start at x = 1/2 and take letter 1 whenever it is legal: 1/2, 1/4, 3/8, 1/16, 3/32, 9/64, … . Every birth state seen up to weight 19 lies on that chain, out of 573,484,043 births at weight 19 alone, with 0 off-chain. The chain's digits are exactly the greedy word g from 430/463. Three builds just got welded together.
3. **The open-cell constant has a closed form.** C(1/2) = 3/M, where M = Σ (i+1)·a_i·(2/3)^(i+1) over the chain digits a_i. That gives 1.55104518844769809173988505683. It matches the long-standing c_open to all 29 printed digits. 438's depth-50 truncation, 1.5510451964, sat 8·10⁻⁹ high, exactly as 438 itself recorded.
4. **The 1.4802 is a birth-count number, not a room-mix number.** A newborn lands on chain room j with share (1/3)(2/3)^j. Averaging C over that law gives exactly 1. So the room mix contributes a factor of 1 in the limit, and the surplus over the naive count lives in *how many* births there are. That refines 438's reading.

## P0: the "34 rooms" question

The spec asked two things: build the transition rules among 438's 34 birth states, and find out whether the set of reachable birth states is finite or just concentrates on a few rooms.

**Answer: it is infinite but exponentially concentrated, and it is a single line, not a matrix.**

The rooms per weight keep creeping up: 34 at weight 14, then 38, 38, 43, 46, 48 at weight 19. The denominators run 2¹ through 2⁴⁰, one new power of two per chain step. So the room set never closes (MEASURED: growth through weight 19, and the chain digits are not eventually periodic over the first 400 digits checked).

The concentration is clean, though. The share of births in room j tends to (1/3)(2/3)^j. At weight 19 the worst relative deviation over j ≤ 8 is 5.75·10⁻⁴, down from 1.68·10⁻² at weight 13 and 2.39·10⁻³ at weight 16. The top 34 rooms hold 0.999999 of all births (MEASURED).

Why one chain? Here is the mechanical picture. A birth happens on the move where the cell is as full as it can be, at the top x = 1/2. From there the newborn's cell state is forced: it is whatever the "take 1 whenever legal" walk gives after j steps. That is exactly the greedy rule that built g in 430. The first 400 digits of the chain equal g's prefix, and the verifier checks this. **Tag: the on-chain law is COMPUTER-ASSISTED (0 exceptions in every birth at weight ≤ 19). The mechanism above is HEURISTIC; it is not written up as a full proof here.**

### The renewal closed form

On the chain, the count of length-n words from x = 1/2 obeys a renewal recursion:

  f_n = 1 + Σ_i a_i · f_(n−1−i)

Here a_i are the chain digits. This equals the direct word count N_n(1/2) for every n ≤ 60 (COMPUTER-ASSISTED). Weighting by (2/3)^n, the digits satisfy Σ a_i (2/3)^(i+1) = 1. That holds to 1 − 2.8·10⁻⁷¹ over 400 terms, and the tail is below 3·(2/3)^400. Standard renewal bookkeeping then gives the limit f_n·(2/3)^n → 3/M.

- M = 1.93417962438762388467530137587 (tail < 3·10⁻⁶⁸)
- **C(1/2) = 3/M = 1.55104518844769809173988505683**
- Check: f₆₀·(2/3)⁶⁰ = 1.5510451886, already within 2·10⁻¹⁰.

**Tags:** the renewal identity on the chain is COMPUTER-ASSISTED for n ≤ 60, and the limit formula follows from it as a PROVED renewal step, given the digit sum equals 1. The equality with c_open to 29 digits is COMPUTER-ASSISTED. That the two are literally the same constant is CONDITIONAL: it is the natural reading, but no symbolic identity is given.

The children of the chain inherit scaled constants. C(1/4) = C(1/2)/2 = 0.7755226 exactly, which is 438's "pure coins give c_open/2" observation, now explained. Further down the chain you get C(3/8) = 1.163284, C(1/16) = 0.1938806, and so on.

### Where the 1.4802 lives

- Exact ratios R(K) = nodes(K)/(4·3^(K−1)) for K = 19…23 are 1.4802260910, 1.4802099004, 1.4802209538, 1.4802198148, 1.4802150719. K = 23 comes straight from this build's complete run.
- The birth-transfer predictor P(K₀) at K₀ = 18 gives 1.480238.
- **Estimate: 1.48022 ± 1·10⁻⁵ (MEASURED).** The ratios are still wobbling at the 10⁻⁵ level, with no clean monotone tail to extrapolate.
- Mean of C over births by weight: 0.99976 at weight 13, 1.00007 at weight 16, 0.99998 at weight 19. With the share law, Σ_j (1/3)(2/3)^j·C(g_j) = C(1/2)·M/3 = 1 exactly. So in the limit the room mix multiplies the birth count by exactly 1, and **the 1.4802 is the birth rate itself** (MEASURED for the numbers, PROVED for the "mean C = 1" identity given the share law).

That is a sharper statement than 438's "the surplus is which rooms the newborns land in". The rooms average out to neutral. It is the number of newborns per generation that carries the 1.48.

## E1 / E2: closing H_max(23)

### The decision: speed up the walk, skip the pruning bound

The spec offered two routes:

- (a) a rigorous upper bound U(r) on how many extra steps r future one-bits can buy, used to prune;
- (b) make the leaf walk fast enough to just enumerate everything.

I took (b). The pruning bound is still a good idea for K = 24 and beyond. But for K = 23 the brute route closed with about 2 minutes to spare, and it gives the *exact* histogram rather than just a ceiling. That is a stronger certificate.

### The engine (`scripts/k23fast464.c`)

- **Exact layer.** The cell top is X = (B/D)·2³⁰⁰, and k is kept mod 2³²⁰. Both are 5-limb fixed-width integers. Every step is exact integer arithmetic; there are no floats in the exact layer.
- **Certified fast layer (`leaf_fast`).** The leaf walk uses a u64 k and an outward-rounded u128 interval for X. Each comparison "3X > 1?" is decided only if the whole interval lies on one side. If the interval straddles the threshold, or k could overflow, it falls back to the exact walk.
- **Two-level fast path (`fast_two`).** Each weight-(K−1) integer and all of its leaves go through the interval walker together, with the same fallback rule.
- **Fallbacks used:** 1859 leaf-level and 21009 two-level. All of them were resolved exactly.
- **Thread-local counters.** The first build used shared counters and took 97 s on the K = 20 regression because of cache-line fighting. Making the counters thread-local brought it to 34 s.
- **Scheduling.** The 3333 tasks that 438 skipped ran first, so a timeout would still have left the most valuable partial certificate.

### Results (`raw/E2_K23_full.txt`)

```
K 23 split 8 tasks 4255 completed 4255 priority(438-skipped) 3333 priority_completed 3333 deadline 1050 wall 931.5
w22: ints 20644845327  nodes 61934488325  H 253   (identical to 387)
w23: ints 61934488325  nodes 185802869624 H 258
champ 0 2 4 5 24 37 61 70 75 90 93 106 115 121 126 159 164 179 201 211 215 221 252
```

- All 61,934,488,325 weight-23 integers were walked. The depth histogram ends at 258 with exactly one integer there.
- An independent Python walk of the champion gives T = 258. Dropping bit 252 gives T = 253, the weight-22 record.
- **H_max(23) = 258, complete, exact. Tag: COMPUTER-ASSISTED.** This upgrades 438's 21.7%-partial result.

## Controls

- **Regression (E1):** at K = 20 the new engine reproduces 387's ints, nodes, H and least champion for every w ≤ 20 (`raw/E1_regress_K20.txt`). At K = 23, every w ≤ 22 again matches 387.
- **Brute-force cross-check:** a plain Python enumeration for K ≤ 9 equals the engine table.
- **Lethal control:** drop the cap B ≤ D, so a cell is allowed to overfill. The walk then changes T on the champion or on small integers, and the verifier sees it. So the cap is load-bearing, and the checks would catch a wrong cell rule.
- **Weld check:** the chain digits equal the prefix of 463's g.
- **Census check:** the birth census reproduces 387's node counts for w ≤ 18 and 438's 34 rooms at weight 14.

`scripts/verify464.py` gives **13/13 PASS** (`raw/verify.txt`). The harness selftest **PASSED** (`raw/harness.txt`).

One fix during verification. The first version of the C(1/2) check compared against 438's depth-50 value at a tolerance of 10⁻⁹ and failed, because that value was a truncation that sat 8·10⁻⁹ high. The check now compares against the full c_open at 10⁻²⁵ and passes.

## Claim ledger

| Claim | Tag |
|---|---|
| H_max(23) = 258 over all N with weight ≤ 23, exactly one integer at 258 | COMPUTER-ASSISTED |
| Weight-23 integers = 61,934,488,325, nodes = 185,802,869,624 | COMPUTER-ASSISTED |
| Every birth state (weight ≤ 19) lies on the greedy chain from 1/2; chain = g | COMPUTER-ASSISTED |
| Why births land on the chain | HEURISTIC |
| Room set is infinite (one new room per chain step) | MEASURED |
| Birth share in room j → (1/3)(2/3)^j | MEASURED (deviation 5.75·10⁻⁴ at w = 19) |
| Renewal recursion f_n = 1 + Σ a_i f_(n−1−i) on the chain | COMPUTER-ASSISTED (n ≤ 60) |
| C(1/2) = 3/M given the recursion and Σ a_i(2/3)^(i+1) = 1 | PROVED |
| 3/M = c_open to 29 digits | COMPUTER-ASSISTED |
| 3/M and c_open are the same constant | CONDITIONAL |
| Mean C over the share law = 1 exactly | PROVED (given the share law) |
| Prefactor ≈ 1.48022 ± 1·10⁻⁵ | MEASURED |
| A pruning bound U(r) would close K = 24 | OPEN (not needed for K = 23) |

## Where to push next

- **K = 24.** Its leaf count is about 3× K = 23's, so brute force alone would take about 45 min. That is where the U(r) pruning route earns its keep. Pruning by "depth so far + best case for the remaining bits ≤ 258 + slack" should cut most of the tree.
- **Prove the on-chain law.** The mechanism is clear enough that a short induction on "a birth starts at a full cell" looks within reach.
- **Pin 1.4802 harder.** We now know the room mix is neutral, so the target is the birth rate alone. That is a one-dimensional renewal question along the chain. It is a much smaller object than 34 rooms.
