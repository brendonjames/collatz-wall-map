# Build 293: Weight against relay length. The equivalence, the weight-capped tree to K = 44, and the tube side by side

**Bottom line.**

1. **Your equivalence is right in both directions (P0.1, PROVED).** s_min(m) → ∞ if and only if no positive integer of B₃,₂ runs an infinite stretch of long steps (an infinite {L, L′} relay). The forward direction is your three-line argument.
   - **Forward.** A fixed integer of bit length B has r_(W[1..m]) = y₀ for every m > B/3, so its weight would be a constant ceiling on s_min.
   - **Backward.** Use the prefix-closed tree of words with S₂(r_W) ≤ K. If it has nodes at every depth, then at the root one of the two subtrees is infinite. Step into it and repeat, which gives an infinite path. The 2-adic limit of that path has ≤ K one-bits in every truncation, so it's a genuine positive integer running the word forever.
   - Your compactness worry, that the top bit drifts to infinity, can't happen. That's exactly because weights along a path only grow from the bottom up.

   **Honest size of it.** It's a clean, true reformulation, not a shortcut: s_min → ∞ *is* the infinite-relay question wearing a weight meter. What it buys is a way to attack the problem **level by level in weight**, and every level that closes is a theorem about infinitely many integers at once.

2. **The tree is exhausted to K = 44: 7.84 billion nodes, every one with exact arithmetic (E1, COMPUTER-ASSISTED).**
   - **New theorem (COMPUTER-ASSISTED):** *every positive integer with at most 44 one-bits, of any size at all, takes at most 70 long steps in a row.* No such integer has an infinite relay. Build 285's s_min(40) = 27 had implicitly covered weight ≤ 26 with a cap of 37 steps.
   - **s_min(m) is now exact for m = 1…70:** s_min(70) = 44, and the per-step cost is 0.629, still falling.
   - The deepest node is a 194-bit integer of weight 44. It runs exactly 70 long steps, and I re-ran it.
   - An independent Python exhaustion matches the C engine node for node up to K = 22.

3. **Your (1+x)³/4 law nails the tree size (E1, PROVED identity, HEURISTIC model, MEASURED agreement).** The ratio |T≤K| / |T≤K−1| is **1.702 at every K from 33 to 44**, and the per-weight node counts grow at 1.702–1.703. The model predicts 1/(4^(1/3) − 1) = 1.7024.
   - The coin the model assumes, c = (3 − z_m) mod 4, is uniform to ±0.001 over the tree (0.2505 / 0.2490 / 0.2510 / 0.2494).
   - The same model gives the asymptotic price **0.5219 bits per long step** (M(K) ≈ 1.916K). The measured M(K)/K is still climbing: 1.30 at K = 20, 1.55 at K = 40, 1.59 at K = 44.

4. **Tube versus weight on the same blocks (E2, COMPUTER-ASSISTED).** On every block u ∈ [A, 2A] from 64 to 8192, the integers stop within 2–6 long steps. The 2-adic cap M(weight) predicts at most 5–13. The real tube on the same blocks lives for hundreds to about 11,870 steps.
   - **The two filters cover different ground.** The tube is a statement about *real* ξ in a bounded size range (any weight). The weight tree is a statement about integers of bounded weight (any size).
   - Together they cover every integer that is either small (u ≤ 4096) or sparse (≤ 44 ones). The empty cell lives in **large and dense**.

5. **Zero deserts are forced overruns, and they stay short (E3, PROVED meaning, MEASURED sizes).** A run of L zero octal digits starting at column j means the integer r_(W_j) < 8ʲ ran L steps past its own free zone on no new bits.
   - Inside T≤44 the longest desert is **L = 16** (starting at j = 44 and j = 46). L(j)/j peaks at 0.727 on small j and drops to 0.36 at j = 44.
   - Exhaustively over y < 2²², the longest run past the free zone is +3.3 steps.

6. **There is no unconditional growing floor on s_min (E3).** Monotonicity is PROVED: s_min(m) ≥ s_min(m−1). Any unbounded lower bound, at any rate, is equivalent to the empty-cell statement (item 1). So the honest PROVED floor is still s_min(m) ≥ 2. Everything above that is the tree.

**Standing wall: unchanged. No wall break.** New benchmark: **weight ≤ 44 ⇒ at most 70 long steps (any size)**, with s_min exact to m = 70.

---

Folder: `tubeweld293/`.
- `scripts/smintree293.c`, the exact tree exhauster: 13 limbs of 64 bits, so z_m stays exact to m = 250. Run as `smintree293 K`; K = 44 takes 7.8 minutes. Output goes to `raw/tree_K*.txt`.
- `scripts/tubeweld293.py`, modes `P0 | E1 | E2 | E3 | CTRL`.
- `raw/`: `P0.txt`, `E1.txt`, `E2.txt`, `E3.txt`, `CTRL.txt`, and `tree_K2.txt` … `tree_K44.txt`.

---

## P0. Premise checks

| # | Claim | Verdict |
|---|---|---|
| P0.1a | y runs a word W of m long steps iff y ≡ r_W mod 8ᵐ | **Confirmed.** Brute force for m ≤ 5: each of the 2ᵐ words is run by exactly one residue below 8ᵐ. |
| P0.1b | (⇒) s_min → ∞ means no infinite relay; r_W ≠ 0 | **PROVED.** r_W ≡ 3 or 7 mod 8. |
| P0.1c | (⇐) bounded s_min gives an infinite relay of a genuine integer | **PROVED.** The prefix tree argument from item 1, written out from scratch. A 2-adic number whose truncations all have ≤ K ones has ≤ K ones, so it is an integer. |
| P0.1d | Child rule R^m(r_W + 8ᵐb) = z_m + 9ᵐb, with 9ᵐ ≡ 1 mod 8 | **PROVED**, and asserted on 3,000 random words with m < 25. |
| P0.1e | b(L′) = b(L) ⊕ 4; min child cost S₂((3 − z) mod 4); a free child exists iff r_W itself continues | **PROVED**, asserted for every z mod 8. |
| P0.1f | The m = 1 table: 3 → 59, 27; 7 → 23, 55, with weights 5, 4, 4, 5 | **Confirmed.** So every integer of weight ≤ 3, of any size, takes at most 1 long step. |
| P0.1g | "Build 285 already proved: weight ≤ 26 can't run 40 steps" | **Correct.** That is s_min(40) = 27, and it holds for all sizes. Now superseded by weight ≤ 44 ⇒ ≤ 70 steps. |
| P0.2 | E[Σ x^Δw] = (1+x)³/4 | **PROVED** (polynomial identity). The root is x* = 0.587401, giving growth 1.7024ᴷ. |
| P0.2' | "1.702³⁰ ≈ 8.2 · 10⁶ nodes at K = 30" | **Close.** The actual count is 4,565,367: same rate, smaller constant. |
| P0.2'' | M(10) = 10 | **Confirmed exactly.** |

---

## E1. The exhausted tree

Here is |T≤K|, the number of words of any length with S₂(r_W) ≤ K, and M(K), the longest such word. M(K) is also the longest long-step run of any integer of weight ≤ K. No branch ever reached the depth cap.

| K | nodes | M(K) | K | nodes | M(K) |
|---|---|---|---|---|---|
| 4 | 6 | 3 | 30 | 4,565,367 | 43 |
| 8 | 38 | 7 | 34 | 38,336,975 | 52 |
| 10 | 108 | 10 | 38 | 321,971,011 | 57 |
| 12 | 314 | 13 | 40 | 933,170,896 | 62 |
| 16 | 2,593 | 19 | 42 | 2,704,611,523 | 67 |
| 20 | 22,338 | 26 | 43 | 4,604,363,839 | 69 |
| 26 | 542,591 | 37 | **44** | **7,838,675,264** | **70** |

**Exact s_min(m), m = 1…70.** This agrees with Build 285 at every tabulated m ≤ 40.

```
m  1-20: 2 4 4 6 6 8 8 9 10 10 11 11 12 13 14 14 15 16 16 17
m 21-40: 17 18 18 19 20 20 21 22 22 22 23 23 24 25 26 26 26 27 27 27
m 41-60: 29 30 30 31 31 32 32 32 32 33 33 34 35 35 36 36 37 39 39 39
m 61-70: 39 40 41 41 41 41 42 43 43 44
```

- **Per-step cost:** 0.675 at m = 40, 0.660 at 50, 0.650 at 60 and 0.629 at 70. It's sliding toward the model's 0.522 at a log-sized lag, which is MEASURED, with the model HEURISTIC.
- **Plateaus:** at most 4 steps long on this range (for example 32 at m = 46–49, 41 at m = 63–66). So s_min rises at least once every 5 steps for m ≤ 70. That is COMPUTER-ASSISTED in range only.

**The 1.702 law.** The node ratio is 1.702 at every K from 33 to 44. Node counts by exact weight run 3, 14, 129, 1,079, 9,264, 77,363, 649,326, 5,458,509, 45,841,682, 385,034,815 and 3,234,311,425 for w = 4, 8, …, 44, and the step ratio per weight is 1.702–1.703.

That's the cleanest model-to-reality match in the run so far. On this tree, the 2-adic coin really does look like a fair 4-sided die at every node. It is the same "mixing" that made Build 289's tube look random-phase, but here there's no lattice leak.

**What K = 44 means.** Any integer with ≤ 44 ones takes ≤ 70 long steps in a row, whatever its size. That's an infinite family closed, but by weight, which is a finite description: Bucket D. Pushing K higher costs a factor 1.702 per level. K = 50 would be about 190 billion nodes, roughly 3 hours on this machine in C.

---

## E2. Real tube vs weight tree, same blocks

Here u = y + 7 ∈ [A, 2A].

- **Integers running at step t** is the count of integers in the block still running long steps at t = 0, 1, 2, ….
- **Tube pieces at step t** is the count of real intervals still alive in the tube.

| Block | Max weight | Weight cap M(w) | Longest real integer run | Integers running at t = 0, 1, 2, … | Tube pieces at t = 0, 5, 10, 15 | Tube extinct |
|---|---|---|---|---|---|---|
| [64, 128] | 6 | 5 | 2 | 16, 4, 0 | 9, 37, 39, 54 | t = 370 |
| [128, 256] | 7 | 5 | 5 (y = 219) | 32, 8, 2, 2, 1, 0 | 17, 66, 103, 114 | 367 |
| [256, 512] | 8 | 7 | 4 | 64, 16, 4, 1, 0 | 33, 146, 201, 245 | > 400 |
| [512, 1024] | 9 | 8 | 3 | 128, 32, 8, 0 | 65, 284, 432, 473 | 11,876 (289) |
| [1024, 2048] | 10 | 10 | 5 (y = 1815) | 256, 64, 16, 4, 2, 0 | 129, 583, 827, 946 | 11,872 (289) |
| [2048, 4096] | 11 | 12 | 5 | 512, 128, 32, 8, 1, 0 | 257, 1134, 1632, 1873 | 11,866 (289) |
| [4096, 8192] | 12 | 13 | 6 (y = 7703) | 1024, 256, 64, 16, 3, 1, 0 | 513, 2293, 3245, 3792 | alive (289) |

**Reading.**
- **The integer population quarters every step**, which is the 2-bits-per-step free-zone price: a long step needs y ≡ 3 mod 4. So it's dead in O(log A) steps.
- **The tube's pieces keep growing for dozens of steps**, because the tube is a set of *reals*. Most of its survivors are non-integer ξ whose 9/8-orbit dodges the window. That's why the tube takes ~11,870 steps to die on blocks where every integer is dead by step 6.

**The joint filter.** Your joint filter (tube interval ∩ residue r_W < 2A) is just the integer column, since an integer's ξ is in the tube exactly while it is relaying. So the joint condition dies exactly when the integers do, at 2–6 steps.

**The empty-cell reading.**
- For any bounded block, either filter is a finite check (Bucket D).
- The tube proves nothing about integers above 4096.
- The weight tree proves nothing about integers with more than 44 ones.
- An infinite relay would have to be **large and dense at the same time**. Its free zone pays for the first B/3 long steps (B = bit length). After that, every further step has to be paid for by the integer's own forced digits, at about 0.52–0.63 bits per step, with no new bits arriving. Whether a dense integer can keep that up forever is precisely the empty cell. Neither filter speaks to it.

---

## E3. Zero deserts and the floor question

**Deserts are forced overruns (PROVED).** Suppose a path has b_j = … = b_(j+L−1) = 0. Then the same integer y* = r_(W_j) < 8ʲ keeps going, so y* runs j + L long steps, which is L past its 3j-bit free zone. In T≤44:

| Column j where the desert starts | 9 | 11 | 20 | 23 | 29–33 | 34–36 | 44 | 46 | 55 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|
| Longest desert L(j) | 6 | 8 | 10 | 12 | 14 | 15 | **16** | **16** | 9 | 8 |

- L(j)/j peaks at 0.727 (j = 11) and falls to about 0.35 at j = 44–46. The tail past j ≈ 50 is cut off by the weight cap, not by the dynamics.
- **Direct census over all y < 2²²:** the longest long-step run by bit length B is 10 steps at B = 20 and 22, against a free zone of B/3 ≈ 6.7–7.3. So the forced overrun is at most about +3.3 steps. That means integers barely get past their own free zone.

**Unconditional floor (honest verdict).**
- PROVED:
  - s_min is non-decreasing;
  - s_min(m) ≥ 2;
  - pure words cost 3m − 1 (Build 285);
  - the equivalence.
- Any proof that s_min is unbounded settles the infinite-relay question. So there's no "elementary" growing floor to find that isn't the whole problem.
- The deserts show *why*. A growing floor would need a bound on how far an integer can overrun its free zone without new bits. That's a pointwise statement about the forced zone: Build 292's post-seam equivalence in another coat.

---

## Lethal-control gauntlet

| Control | Result |
|---|---|
| **3x+1 (consecutive odd steps)** | One letter, so the tree is a single path: r = 2^(m+1) − 1 and s_min = m + 1 → ∞. The equivalence **PROVES** no positive integer has infinitely many consecutive odd steps, which is the known easy fact. The ghost −1 is the infinite-weight limit. |
| **B₃** | Same: one forced letter, weight +1 per step, PROVED by hand. |
| **B₅ (5x+1 relay)** | Two letters, each step fixing 2 bits. The model is E[Σx^Δw] = (1+x)²/2, with min speed 0.2201 bits per step. In range, the least weight running m relay steps (odd y < 2²¹) is 2, 2, 3, 4, then 4 through m = 11, then 5, 5, 7, … — cheap, as the model says. Same critical branching shape. **The equivalence and the tree method apply verbatim**, so they don't separate 3x+1-type from 5x+1-type. Bucket A for the method. |
| **Halving wire** | No long steps. n/a. |
| **−5, −9** | The two pure words L^∞ and L′^∞: infinite paths whose weight grows like 3m − 1. They are exactly what the equivalence allows, because they're not integers. |
| **−1, −17** | They leave the relay. |
| **76/5, 251/13** | Periodic 2-adic expansions with infinite weight. Tree paths with unbounded weight, correctly not integers. |
| **Base 4 / base 5** | No #406 content. n/a. |

---

## Verdict and Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| s_min → ∞ ⟺ no infinite positive relay | PROVED (reformulation) | — | aperiodic | **It *is* the empty cell, re-metered** |
| Child rule, free-child criterion, (1+x)³/4 identity | PROVED | A (tooling) | — | No |
| Weight ≤ 44 ⇒ ≤ 70 long steps, any size; s_min exact to m = 70 | COMPUTER-ASSISTED | D | finite description | No |
| Tree growth 1.702ᴷ; coin uniform ±0.001 | MEASURED vs HEURISTIC model | C | — | No |
| Asymptotic 0.522 bits per step | HEURISTIC | — | — | No |
| Integers die in 2–6 steps on every block ≤ 8192; the tube lives about 11,870 | COMPUTER-ASSISTED | D | — | No |
| Deserts are forced overruns; L ≤ 16 in T≤44; overrun ≤ +3.3 below 2²² | PROVED (meaning) / MEASURED | D | — | No |
| Any growing floor on s_min | OPEN (equivalent to the empty cell) | — | aperiodic | **Yes** |

### Standing benchmarks

| Benchmark | Before | After Build 293 |
|---|---|---|
| s_min exact range | m ≤ 40 (s_min(40) = 27) | **m ≤ 70 (s_min(70) = 44)** |
| Infinite relays excluded for | weight ≤ 26 (implicit, 285); u ≤ 4096 (tube, 289) | **weight ≤ 44, any size**; u ≤ 4096 |
| B₃,₂ potentials below log y | dead for every F (292) | unchanged |
| #406 floors, loop floor | unchanged | unchanged |
| Wall break | No | **No** |

## Corrections recorded

- **The compactness subtlety is real but harmless.** Weights along a path are monotone because truncation drops high digits, so a bounded-weight infinite path *is* an integer.
- **"8.2 million nodes at K = 30"** has the right rate and the wrong constant (4.6 million).
- **"Joint filter dies faster than either half"**: the joint filter *equals* the integer filter, because integrality is the stronger condition.
