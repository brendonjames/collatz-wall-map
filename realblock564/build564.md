# Build 564: real block pinning and the τ horizon (Lock 5a, Lock 5b)

**Short version: the real block-pinning inequality is PROVED and audited on every record. One real number β fixes every block integer u_i by rounding, and survival is the statement that each rounded integer passes its 2-adic gate: 1,548 closed blocks and 1,469 gates on the 79 records K = 2..80, 0 failures. The multi-block lower bound is PROVED too, but pushing it through the real place breaks it: it telescopes exactly into the single-block floor of its own last block, plus at most 2.57 bits of integer rounding. That's a real negative result, and it says where the 2 bits per step actually live. The bit-desert tree, now in C, reaches weight 42 (2.1 billion nodes on the last level). It re-derives τ_1..67 from scratch and proves that no start of binary weight ≤ 42 free-runs past 67 steps, at any size. The certifier push past d = 86 gave two new rungs: **τ_87 = 54 and τ_88 = 54**, both certified in both directions, and 54 ≤ τ_89 ≤ 55. Because τ never decreases, every d ≥ 87 now has τ_d* ≥ 54, so the all-d floor moves above 53 for the first time.**

No 6/7 claim. Lock 5a is still "slope 2 for all K", and Lock 5b is still the uniform shell law for all d. The verifier gives **30 PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `realblock564/` (`scripts/`, `raw/`, this file).

**Read-only deps used:**
- `diffautomaton560/` and `blockjump561/` (records K = 2..80, the block algebra)
- `circlearc555/` (the real lift)
- `hullseries511/` (the single-run floor)
- `tau86close_516/` (the certifier source, verbatim, and its m = 83..86 logs)
- `freecap8_478/` (the incumbent τ table and the m = 79..86 logs)
- `carrytransducer562/` (the Python prefix tree to weight 28)
- `reposync411/`, `harness294/`, `milestone551/`

Nothing outside `realblock564/` was written. C binaries were compiled into `/tmp` and deleted, Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, and nothing was committed or pushed.

| file | what it does |
|---|---|
| `scripts/p564a.py` | Stage A, exact: pinning and gate audit, B52 arcs, the B-block identity and its telescoping, the record table of floors, window counts. Writes `raw/A.txt`, `raw/A.json`. |
| `scripts/freecap564.c` | 516's certifier, byte for byte (one header line added; the verifier checks this). |
| `scripts/run_tau564.py` | The push driver: SAT(m, K) probes upward from (87, 53), logged to `raw/tau_push.txt`. |
| `scripts/desert564.c` | The bit-desert prefix tree in C: 256-bit exact free runs, 562's cap a_(j+1) ≤ 3F − 1, levels to r = 40. Output: `raw/desert_R40.txt`. |
| `scripts/p564b.py` | Stage B: re-checks every witness word, chains the rungs, reads the tree, re-verifies τ_1..86. Writes `raw/B.txt`, `raw/B.json`. |
| `scripts/verify564.py` | Fresh-code verifier, `raw/verify.txt`. |

---

## Stage A1: real block pinning (PROVED)

Start from the real lift. X_t = W_t + θ_t = 8β(9/8)^t, with θ_t = (1/9)Σ ε_(t+s)(8/9)^s. The nearest integer is k_t, with β(9/8)^t = k_t + δ_t and δ_t = (θ_t − ε_t)/8.
- On a 0-letter, θ_t ∈ [0, 8/9), so δ_t ∈ [0, 1/9).
- On a 1-letter, θ_t ∈ (1/9, 1], so δ_t ∈ (−1/9, 0].
- Both are strict for any survivor of a finite horizon once you choose the tail inside (0, 1).

A block opens at k_(t_i) = q_i·8^(L_i−1) = 8^(L_i−1)(8u_i − s_i). Divide by 8^(L_i):

  **|(u_i − s_i/8) − β(9/8)^(t_i)/8^(L_i)| = |δ|/8^(L_i) < 1/(9·8^(L_i)) ≤ 1/72.**

The window has width 2/(9·8^L) ≤ 1/36, so **at most one integer fits, for any real β**: u_i = round(β(9/8)^(t_i)/8^(L_i) + s_i/8).

It's even one-sided, because δ has a sign:
- a 0-block (s = +1) has the window [x − 1/(9·8^L), x] for u − 1/8;
- a 1-block (s = −1) has the window [x, x + 1/(9·8^L)] for u + 1/8;
- here x = β(9/8)^t/8^L.

Then the rounded integer has to pass 561's gate, 9^(L_i)u_i ≡ s_i(Λ(L_i) + 8^(L_(i+1)−1)) mod 8^(L_(i+1)), which is just the reduced block-jump equation read mod 8^(L').

So here's the clean way to say Lock 5a now: **β is one real number. It picks every u_i by rounding, and survival is a chain of 2-adic membership tests on those rounded integers.**

**Audit:** on all 79 records K = 2..80, with β built exactly from the finite word and a tail of 1/2:
- 1,548 closed blocks satisfy the inequality, the sign, and the rounding formula;
- 1,469 consecutive jumps pass the gate;
- 0 failures.

The largest |deviation|·9·8^L seen is 0.878 (< 1 required). The verifier repeats this at a different tail (1/3).

### The B52 contrast (PROVED, checked)

B52 is (25y + 5)/8 and (25y + 1)/8. In the chart y = 4W − 5 a step survives iff W ≡ 4 (letter 0) or 5 (letter 1) mod 8, with 8W' = 25W − 20 − ε.

Shift to Y = W − 20/17, the real fixed point. Then 8Y' = 25Y − ε. With θ_t = (1/25)Σ ε_(t+s)(8/25)^s ∈ [0, 1/17], the combination X_t = Y_t − θ_t obeys 8X_(t+1) = 25X_t. So survival means β(25/8)^t mod 1 lies in one of two slivers:
- letter 0: [1/2 − 5/34 − 1/425, 1/2 − 5/34], width 1/425;
- letter 1: [5/8 − 5/34 − 1/136, 5/8 − 5/34 − 1/200], width 1/425.

That's 2/425 ≈ 0.0047 of the circle in two separated slivers near 0.351 and 0.472. B₃,₂ has one arc of 2/9 wrapped around an integer. Checked on 3,000 random B52 starts at every step: 7,083 steps, 0 failures. (The prompt's "1/25 arc" was a guess; the exact geometry is these two 1/425 slivers.)

What actually separates the two machines is not the pinning. The pinning window is narrower than 1 on B52 too, so at most one integer fits there as well. **The difference is the real growth.**
- (9/8)^t adds 0.170 bits per step while the 2-adic gates eat 2 bits per step (density 4^(−t)): a gap of 11.8×.
- (25/8)^t adds 1.644 bits per step, so B52's real place nearly keeps pace with its sieve.

On B₃,₂ the real place moves very slowly compared with the sieve, and the 1/(9·8^L) window is where that slowness is stored.

## Stage A2: the multi-block bound, and the place it breaks

**PROVED:** 561's B-block identity, rewritten for blocks i..i+B−1 and the next block i+B:

  q_(i+B)·8^(L_(i+1)+…+L_(i+B)) = 9^(L_i+…+L_(i+B−1))·q_i + s_i·Σ,

where Σ = Σ_(j=1..B) (−1)^(j−1) 9^(L_(i+j)+…+L_(i+B−1)) 8^(L_(i+1)+…+L_(i+j−1)) depends on the lengths alone.
- Since q_(i+B) ≡ −s_(i+B) mod 8, we get q_(i+B) ≥ 7 on a 0-block and ≥ 1 on a 1-block. That gives an exact floor on q_i, and so on k_(t_i) = 8^(L_i−1)q_i.
- Your exponent count is right: the numerator is 8^M, 3 bits per step, and the denominator is 9^(M−L_last), about 3.17 bits per step.
- The identity was re-audited on 6,595 instances (B = 1..5, every start block, every record). All exact.

**The break (PROVED).** To bound W_0 you have to go back through the real place, β ≥ (k_(t_i) − 1/9)(8/9)^(t_i). Then:

  (8/9)^(t_i)·8^(L_i−1)·8^(L_(i+1)+…+L_(i+B))/9^(L_i+…+L_(i+B−1)) = 8^(L_(i+B)−1)·(8/9)^(t_(i+B)), exactly,

because t_(i+B) = t_i + L_i + … + L_(i+B−1). **The B-block floor, transported to W_0, IS the single-block floor of block i+B.** The cluster never beats its own last block. The real growth already "sees" every block at that block's own time. The only surplus is integrality: q_i has to be a positive integer in its class mod 8, and rounding up into the class added at most **2.57 bits** on any record (it helped on 59 of 79).

On alternating stretches it's even clearer. With all L = 1, Σ = (9^B − (−8)^B)/17 in closed form (checked B = 1..59). The floor is q_(i+B)(8/9)^B − O(1), and it **decays** along the stretch. The prompt hoped the cluster bound would strictly dominate 511 on 1b 1a 1b… stretches. It doesn't, and this is why: a run of switches costs nothing in size, only the 4^(−1) per step in density.

**Record table** (log2 W_0 against the floors):

| K | log2 W_0 | 511 run floor | class floor | multi-block | slack |
|---|---|---|---|---|---|
| 20 | 37.60 | 9.79 | 9.79 | 10.64 | 26.96 |
| 38 | 73.54 | 27.00 | 27.00 | 27.00 | 46.54 |
| 56 | 111.56 | 14.77 | 14.77 | 14.82 | 96.73 |
| 76 | 152.83 | 15.79 | 18.60 | 18.63 | 134.20 |
| 80 | 158.53 | 24.00 | 24.00 | 24.00 | 134.53 |

- Every floor sits below the truth (checked on all 79).
- The class floor (q ≥ 7 on 0-blocks) beats 511's 4× on 50 of 79 records, worth +0.81 bits. On 1-blocks it is worse, because 511's extra 4× comes from the free step after the run.
- The mean slack is 63.85 bits.

**What that table really says:** every one of these floors is a one-block floor in disguise. The records pay about 2 bits per step (log2 m_K ≈ 2K), and that cost comes from the *chain* of gates, not from any single block.

## Stage A3: joint real × 2-adic window thinning (exact counts, MEASURED statistics)

The survivors of t tests are exactly 2^t residues mod 8^t (density 4^(−t)). A β window [b0, b0 + Δ) is the W_0 window [8b0, 8b0 + 8Δ). I counted survivors in 400 random windows of length N, much shorter than the period 8^t:

| t | window | predicted N·4^(−t) | mean count | variance/mean |
|---|---|---|---|---|
| 12 | 2^26 | 4 | 4.07 | 0.91 |
| 16 | 2^38 | 64 | 64.06 | 0.84 |
| 18 | 2^42 | 64 | 63.94 | 0.44 |
| 18 | 2^51 | 32,768 | 32,767.72 | 0.002 |

The mean follows N·4^(−t) at every scale I tried. The spread is *tighter* than independent random points would give (variance/mean below 1): the corners are more evenly spaced than random, which is the lattice structure of the cube showing through.

**The extreme window is the record itself.** If the real position and the 2-adic class were independent, the first survivor of K tests would sit near 4^K. The values of log2 m_K − 2K wander in [−2.7, +2.8] for K = 4..80, and the least-squares slope against K for K ≥ 20 is **+0.0053 bits per step**. The records thin at exactly the 4^(−t) rate, to the precision the ladder can show (MEASURED, not a theorem: that slope being 0 for every K *is* Lock 5a).

## Stage B1: the τ horizon past d = 86 (COMPUTER-ASSISTED)

The certifier is 516's, byte for byte. It is the same exact branch-and-bound on the B₃,₂ relay tree, with the same k ≤ 5 lookahead tables, the same settings (coarse k = 6 table off, as in 516's runs), and 5-limb integers that stay exact to m = 106.

The driver probes SAT(m, K) upward, starting from (87, 53):
- "found yes" means a path of weight ≤ K survives m steps, so τ_m ≤ K;
- "found no" means the search ran to the end with no such path, so τ_m ≥ K + 1.

Monotonicity (a prefix of a survivor is a survivor) chains the rungs. The run had 4 threads and a 3,900 s wall (`raw/tau_push.txt`):

| run | result | nodes | wall |
|---|---|---|---|
| (87, 53) | **no path**, exhaustive: τ_87 ≥ 54 | 234,257,569,526 | 1,842 s |
| (87, 54) | path of weight 54: τ_87 ≤ 54 | 14,329,324,625 | 93 s |
| (88, 54) | path of weight 54: τ_88 ≤ 54 | 206,240,607,275 | 1,279 s |
| (89, 54) | stopped at the wall after 686 s, no certificate | | |
| (89, 55) | path of weight 55 (one extra probe after the wall): τ_89 ≤ 55 | 24,513,547,275 | 153 s |

Chaining them:
- **τ_87 = 54**: no path at 53, witness at 54.
- **τ_88 = 54**: τ_88 ≥ τ_87 = 54, witness at 54.
- **54 ≤ τ_89 ≤ 55**.

Every witness word was re-run in big integers by `p564b.py` and again by the verifier. Each obeys the coin rule at every digit, has the stated weight, and its input T = Σ t_d 8^d free-runs at least m steps.

**The floor moved.** The (87, 53) run is one exhaustive search, but through monotonicity it speaks for every larger d: **τ_d* ≥ 54 for every d ≥ 87.** The archive's unconditional floor was 53, from τ_86. This is the first time it has gone up since 516.

Two small things the words show:
- The τ_87 witness is exactly 516's τ_86 champion with one more digit, a 2 (one bit), appended.
- The τ_88 witness comes from the other family, the one that starts 7 2 0 3 1 6 2 2 5 1 0 4, like 478/516's m = 81..85 witnesses.

So two families of cheap survivors are trading the lead, as they did around m = 81..86.

**Where it stops.** The prompt aimed at d = 87..100+. That was never going to fit in one slice. The (87, 53) refutation alone took 31 minutes and 2.3·10^11 nodes, about 1.7× the node count of 516's (86, 52). Each new exhaustive rung costs roughly that factor again. Closing τ_89 means either the (89, 54) refutation, which the wall cut off after 11 minutes, or a weight-54 witness.

## Stage B2: the bit-desert tree in C, to weight 42 (COMPUTER-ASSISTED, exact)

Same tree as Build 562:
- level r is binary weight 2 + r;
- a node T with last bit a and free run F has the children T + 2^(b+2) for a < b ≤ 3F − 1;
- free runs are computed exactly on 256-bit integers, and the overflow flag never fired.

It took 670 s on 2 threads.

- Levels 0..26 equal 562's Python tree exactly: node counts, M(r), D_max(r), and the smallest start reaching M(r).
- Every level's smallest start was re-checked in Python (weight and free run).

| r | weight | nodes | M(r) = D_max(r) |
|---|---|---|---|
| 26 | 28 | 1,226,427 | 40 |
| 30 | 32 | 10,320,448 | 49 |
| 34 | 36 | 86,619,383 | 56 |
| 37 | 39 | 427,392,297 | 61 |
| 38 | 40 | 727,648,886 | 62 |
| 39 | 41 | 1,238,788,451 | 66 |
| 40 | 42 | 2,109,044,724 | 67 |

Growth is ×1.702 per level, flat to three decimals from r = 24 to 40.

**ALL-d statement (PROVED lemma + this exact tree):** no positive start of binary weight ≤ 42 free-runs more than 67 steps, at any size. So τ_d* ≥ 43 for every d > 67, up from weight 28 / depth 40 in 562.

Weight per depth at the top is 0.627, against τ_86/86 = 0.616, so the two certifiers are converging on the same slope. As 562 predicted, the tree floor is still below the certifier's 53. Matching 53 at d = 86 would take about 10 more levels at ×1.70, roughly 4·10^11 nodes on the last level.

## Stage B3: re-verifying the archived τ_1..86

1. **Independent Python branch-and-bound** over the whole relay tree, m = 1..18: equals the table.
2. **The C desert tree** (a different algorithm, with no lookahead tables and no search budget) gives τ_d* exactly for d = 1..67, and equals the table on every one. It also gives τ_68 ≥ 43, the lower half of τ_68 = 43.
3. **Archived certifier lines** (478: m = 79..86; 516: m = 83..86): all 8 lines are consistent. Every witness word was re-run in big integers (coin rule, weight, free run ≥ m). Every UNSAT agrees with the table.
4. The table is non-decreasing, as monotonicity requires.

**0 discrepancies.** τ_1..67 are re-derived from scratch here. τ_68..86 still rest on 478/516's exhaustive certifier runs. Their witnesses are re-checked, but their UNSATs were not re-run: each takes minutes to an hour, and the CPU went to the push.

## Honest tag table

| claim | status |
|---|---|
| block pinning \|(u − s/8) − β(9/8)^t/8^L\| < 1/(9·8^L), one integer per window, the gate on it | PROVED + audited on 1,548 blocks |
| B52 survival = two 1/425 slivers of β(25/8)^t mod 1 | PROVED + checked |
| B-block identity, class floor, alternating closed form | PROVED |
| multi-block floor telescopes to the last block's single-block floor (+ integrality rounding) | PROVED |
| window counts follow N·4^(−t); record slope +0.0053 bits/step | MEASURED |
| τ_87 = τ_88 = 54, 54 ≤ τ_89 ≤ 55, τ_d* ≥ 54 for every d ≥ 87 | COMPUTER-ASSISTED (exhaustive certifier + re-checked witnesses) |
| weight ≤ 42 never free-runs past 67 steps; τ_d* ≥ 43 for d > 67 | PROVED lemma + COMPUTER-ASSISTED tree |
| τ_1..67 re-derived independently; τ_68..86 witnesses re-checked | COMPUTER-ASSISTED |
| Lock 5a (slope 2 for all K), Lock 5b (uniform shell law) | OPEN |

## Next weld

Stage A2's break points straight at the target. **Size floors are exhausted.** Every block floor is the same floor seen at a different time. What's left is the *density* of the chain: one real β, rounding to u_1, u_2, …, and each rounded integer landing in a gate class of measure 8^(−L').

Lock 5a at referee strength amounts to this: the rounding of a slowly growing real orbit (0.17 bits per step) can't keep hitting 2-adic classes that thin at 2 bits per step for longer than about 2K bits of start. The window counts and the +0.0053 slope say that's how it behaves. The proof needs a discrepancy statement for the sequence β(9/8)^t against the gate classes, and the block-pinning window, which is one-sided and of width 1/(9·8^L), is the exact place to state it.
