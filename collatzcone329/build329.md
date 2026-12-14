# Build 329: The excursion cone on 3x+1 itself. Every x₀ ≥ 2 of binary weight ≤ 11 drops below itself within 1010 steps, and the closed-form saddle is 28.33 per weight level

Folder: `collatzcone329/`.
- `scripts/scan329.c` is the self-contained first-passage scanner: a mod-2²⁶ sieve plus 128-bit iteration, using OpenMP.
- `scripts/collatz329.c` is the 3x+1 cone engine. It uses:
  - the exact integer cone table;
  - the two-child 0/1 rule;
  - Build 328's fast-forward at the weight cap, run on 64 bits with an exact multi-limb fallback;
  - depth-48 sharding.
- `scripts/collatzcone329.py` is the companion, with six modes:
  - WINDOW: the floor-versus-pure gap scan;
  - SADDLE: closed forms to 20 digits;
  - BRUTE: an independent Python tree;
  - DEEP: exact re-verification of the record seeds;
  - TABLE;
  - CTRL.
- `scripts/mkbrief329.py` patches the master brief and syncs the challenge.
- All output is in `raw/`:
  - P0.txt, P0_1_scan_2p38.txt, P0_2_window.txt, P0_2_saddle.txt;
  - E1_K8 … E1_K11.txt, E1_brute_K7.txt, Xcheck_K10_D48.txt;
  - E1_table.txt, E1_deep_K10.txt, E1_deep_K11.txt;
  - CTRL.txt, E2_selftests.txt.

Loaded from disk first:
- `excursion303/build303.md`, for the equivalence and its proof;
- `tightcone316/build316.md`, for the floor-to-pure-cone gap argument and the saddle method;
- `fastcone328/build328.md`, for the fast-forward;
- `physpart327/build327.md`.

Nothing outside the archive is used. The 2³⁸ scan is this build's own.

The map throughout is T(x) = x/2 for even x (letter D: one bit, U unchanged) and T(x) = (3x+1)/2 for odd x (letter U: one bit, U + 1).

---

## The short version

**1. Your two-child law is right, and it's as clean as you said (PROVED).**
- An m-step parity word W is carried by exactly one residue r_W mod 2^m, and T^m(r_W + 2^m·b) = z_m + 3^U·b.
- 3^U is odd, so the D child reads b = z_m mod 2 and the U child reads b = 1 − (z_m mod 2).
- **At every node, one child is free and the other costs exactly one bit.** No coin, no average: Σ over children of x^Δw = 1 + x, identically.
- Only *which* child is free depends on z_m, and the free child is always the integer r_W itself stepping forward under T.

**2. The 2³⁸ scan is done, self-contained (COMPUTER-ASSISTED).**
- Every 2 ≤ x₀ < 2³⁸ drops strictly below x₀.
- The longest first passage is **τ_max(2³⁸) = 547 steps, at x₀ = 12,235,060,455**.
- Method:
  - A mod-2²⁶ sieve removes 98.45% of residue classes, each with a proved first-drop step ≤ 26.
  - The 1,037,374 surviving classes are iterated exactly in 128-bit integers, 4,096 starts each.
  - The run takes 124 s on 4 cores.
- The same engine at 2²⁴ matches a plain no-sieve brute force exactly (τ_max = 287 at 13,421,671).

**3. The weight equivalence is PROVED, given the scan.** e_min(m) → ∞ ⟺ every positive integer's T-orbit reaches 1.
- Here e_min is taken on the 2³⁸-floor cone.
- That cone equals the pure cone 3^(U_t) ≥ 2^t for every word shorter than **301,994 steps** (PROVED from the one-sided gap of log₂3). The brief said "past 500,000"; the first place where the two cones part is t = 301,994, u = 190,537. That is still 300 times deeper than anything this build touches.
- **One sharp point the brief skipped:** the *pure* cone cannot see cycles. A positive cycle has 3^u < 2^t over one lap, so it falls out of the pure cone at the end of its first lap. The floor-perturbed cone keeps it. That is why the equivalence lives on the floor cone and needs the scan: the scan excludes cycles below 2³⁸, and the cone does the rest.

**4. The closed-form saddle (PROVED algebra, HEURISTIC as a growth law).**
- θ* = ln(ln 2/ln(3/2))/ln 3 = **0.48807713209**
- μ* = 2^(−θ*) + (3/2)^θ* = **1.93181310647**
- x* = 2/μ* − 1 = **0.03529683762**
- **1/x\* = 28.3311499669 per weight level**

The brief's digits (θ* ≈ 0.48795, μ* ≈ 1.93193, 1/x* ≈ 28.381) are slightly off; the formulas are right. The second saddle is **c_e\* = 0.0056131 bits per step**, about 178 steps per unit of weight.

**5. The cone, exhausted to weight 11 (COMPUTER-ASSISTED).**

| K | nodes with w = K | nodes ≤ K | growth | Emax(K) | record seed (one-bit positions) |
|---|---|---|---|---|---|
| 1 | 1 | 2 | 2.0 | 1 | |
| 2 | 2 | 4 | 2.0 | 3 | |
| 3 | 5 | 9 | 2.25 | 6 | |
| 4 | 103 | 112 | 12.4 | **58** | 27 = {0, 1, 3, 4} |
| 5 | 1,786 | 1,898 | 16.9 | 136 | 2³⁹ + 27 |
| 6 | 31,207 | 33,105 | 17.4 | 213 | {0, 1, 3, 4, 45, 49} |
| 7 | 585,311 | 618,416 | 18.7 | 364 | {0, 1, 2, 6, 39, 47, 98} (71 + three far bits) |
| 8 | 11,713,071 | 12,331,487 | 19.9 | 551 | … + bit 339 |
| 9 | 246,588,062 | 258,919,549 | 21.0 | 633 | … + bit 440 |
| 10 | 5,416,545,520 | 5,675,465,069 | 21.9 | 817 | {…, 339, 530, 592} |
| **11** | **123,033,578,677** | **128,709,043,746** | **22.7** | **1009** | {0, 1, 2, 6, 39, 47, 98, 339, 501, 509, 518} |

- **First all-ℕ sparse-weight drop theorem on 3x+1 (COMPUTER-ASSISTED).** *Every positive integer x₀ ≥ 2 with binary weight S₂(x₀) ≤ 11, of any bit length whatever, drops strictly below x₀ under T within max(547, 1009 + 1) = 1010 steps.*
- That extends your hand checks at weights 1 and 2 to all of weights ≤ 11.

---

## P0. Premise checks (`raw/P0.txt`)

### P0.1 The 2³⁸ first-passage scan (COMPUTER-ASSISTED, self-contained)

**The sieve (PROVED logic).** For a residue r mod 2^k, the first k parity steps are fixed for every x ≡ r, and T^t(x) = (3^(u_t)·x + c_t)/2^t with c_t ≥ 0.
- **Not yet dropped.** If 3^(u_s) ≥ 2^s for all s < t, then T^s(x) ≥ x for those s, so x has not dropped yet.
- **Drops at step t.** At the first t with 3^(u_t) < 2^t, T^t(x) < x holds for every x > c_t/(2^t − 3^(u_t)).
- **Small members.** The largest such threshold over all classes mod 2²⁶ is 24, so the scanner simply iterates every x < 2²⁶ directly.
- **Survivors.** Classes with 3^(u_t) ≥ 2^t for every t ≤ 26 (1,037,374 of them, 1.546%) are scanned. Each x = r + j·2²⁶ starts from T²⁶(x) = 3^(u₂₆)·j + T²⁶(r) and is iterated in unsigned 128-bit arithmetic, with an overflow guard, until it falls below x.

**Result** (`raw/P0_1_scan_2p38.txt`):
- every 2 ≤ x₀ < 2³⁸ drops;
- none hit the 10⁵-step cap;
- no overflow;
- **τ_max(2³⁸) = 547 at x₀ = 12,235,060,455**;
- in the direct range x₀ < 2²⁶ the maximum is 376 (x₀ = 63,728,127).

**Cross-check.** The same program at 2²⁴ against a no-sieve brute-force loop over all of [2, 2²⁴): both give τ_max = 287 at 13,421,671.

**What it gives.** By strong induction, every x₀ < 2³⁸ reaches 1: each drops to something smaller, and 1 → 2 → 1. So a smallest counterexample must be ≥ 2³⁸.

### P0.2a The floor cone equals the pure cone below 301,994 steps (PROVED)

**The floor cone.** For y ≥ Y₀ = 2³⁸, a U step multiplies y by (3y+1)/(2y) ≤ (3/2)·(1 + 1/(3Y₀)), and a D step multiplies it by exactly ½. The floor cone E_(Y₀) keeps a word iff every prefix (t, u) has u·(log₂3 + δ) − t ≥ 0, where δ = log₂(1 + 1/(3·2³⁸)) = 1.7495·10⁻¹² bits.

**Where it can differ from the pure cone.** A prefix is in E_(Y₀) but not in the pure cone exactly when 0 < t − u·log₂3 ≤ u·δ. For a given t the closest u is ⌊t/log₂3⌋, which leaves the one-sided gap g(t) = t − ⌊t/log₂3⌋·log₂3.

Scanning t at 60-digit precision (`raw/P0_2_window.txt`), the record small gaps are:

| t | u | g(t) |
|---|---|---|
| 24,727 | 15,601 | 2.62·10⁻⁵ |
| 75,235 | 47,468 | 1.58·10⁻⁵ |
| 125,743 | 79,335 | 5.29·10⁻⁶ |
| **301,994** | 190,537 | 9.31·10⁻⁸ |

At t = 301,994 the gap is 9.31·10⁻⁸, which is ≤ u·δ = 3.33·10⁻⁷. That is the first step where the two cones differ. **For every word shorter than 301,994 steps, E_(2³⁸) = pure cone, node for node.** ∎

The brief's "> 500,000" was a slip. It doesn't matter here: Emax(11) = 1009.

### P0.2b The weight equivalence (PROVED, both directions, given P0.1)

Define e_min(m) as the least S₂(r_W) over words of length m in E_(2³⁸).

**(⇐) If e_min(m) → ∞, then 3x+1 holds.**
1. Suppose some positive integer's orbit never reaches 1. Then there is a smallest such x₀.
2. x₀ never drops below itself, because anything it dropped to would reach 1 by minimality.
3. By P0.1, x₀ ≥ 2³⁸. So every iterate is ≥ x₀ ≥ 2³⁸, every U step's ratio is ≤ (3/2)(1 + 1/(3Y₀)), and the floor-cone slope sums bound log₂(y_t/x₀) ≥ 0 from above.
4. So every prefix of x₀'s word is in E_(2³⁸), with residue x₀ mod 2^t, whose weight is ≤ S₂(x₀).
5. So e_min stays ≤ S₂(x₀) forever, a contradiction.

This covers divergent orbits and nontrivial cycles alike: the minimal point of a cycle never drops below itself.

**(⇒) If 3x+1 holds, then e_min(m) → ∞.**
1. Suppose instead the weight-≤ w subtree is infinite. Each node has two children and every level is finite, so there is an infinite branch.
2. Its weight is bounded, so only finitely many blocks are 1. The residues freeze at one integer N, whose true parity word is the branch.
3. N ≠ 0, because 0's word D^∞ dies at the first step. So N's orbit reaches 1 and then cycles (UD)^∞.
4. That costs log₂(3/2)(1 + 1/(3Y₀)) − 1 ≈ −0.415 bits per lap, so the slope sums go to −∞ and the branch leaves the cone. Contradiction. ∎

**Why the floor is essential (PROVED, and the 5x+1 control shows it).**
- On a positive cycle of length t with u odd steps, 2^t = 3^u·Π(1 + 1/(3y)) > 3^u. So the cycle's word leaves the *pure* cone at the end of each lap. A pure-cone equivalence would be blind to cycles.
- In the floor cone with Y₀ ≤ min(cycle), each true ratio is ≤ its floor bound. The lap's product is exactly 1, so the slope sums stay ≥ 0 and the cycle is an infinite path of bounded weight.
- That is exactly what 5x+1 shows: 13 and 17 are cycles (5^3/2^7 = 0.977 < 1), dropped by the pure cone but kept by any floor ≤ 13.
- On 3x+1 the scan to 2³⁸ is what rules such cycles out below the floor. Above the floor the cone handles them automatically.

### P0.2c The saddle (PROVED algebra; HEURISTIC as the asymptotic growth law)

**The generating function.** Weight each node by x^w and tilt by 2^(θ·log-height). A node's two children contribute x^(b_D)·2^(−θ) + x^(1−b_D)·(3/2)^θ. Averaged over a fair parity bit, that gives Ψ(x, θ) = ((1+x)/2)·(2^(−θ) + (3/2)^θ).

The weight factor 1 + x is exact at every node; only the pairing with the slope uses the parity heuristic. So the cone part and the weight part separate.

**The first saddle.**
- The derivative vanishes where 3^θ = ln 2/ln(3/2), so θ* = ln(ln 2/ln(3/2))/ln 3.
- Then μ* = 2^(−θ*) + (3/2)^θ*.
- The tree grows like (1/x*)^K with ((1+x*)/2)·μ* = 1.

`raw/P0_2_saddle.txt`, to 20 digits:

| constant | value |
|---|---|
| θ* | 0.48807713209387167661 |
| μ* | 1.9318131064668754472 |
| x* | 0.035296837621022603177 |
| **1/x\*** | **28.331149966942236114** |

**The second saddle, for the cheapest deep excursions.**
- Depth-m nodes with weight ≈ c·m number about [G(x)/x^c]^m, with G(x) = (1+x)μ*/2, minimized at c = x/(1+x).
- Setting the exponent to 0 gives x_e = 0.0056448 and **c_e\* = 0.0056131 bits per step**.
- So Emax(K) ≈ 178·K in the long run (HEURISTIC).

---

## E1. The 3x+1 cone, weight by weight

### E1.1 Engine checks (COMPUTER-ASSISTED)

- **Independent Python tree** (`BRUTE 7`): per-weight counts, Emax and the full e_min(m) table are identical to the C engine at every weight ≤ 7 (618,416 nodes).
- **Fast-forward off against on:** identical at K = 7.
- **Shard depth 14 against 48:** identical at K = 10, and depth 48 balances 4 cores (18.4 s against 33.3 s).
- **Cone test:** exact integer table ⌊U·log₂3⌋; no rounding, no ambiguity, no capped nodes at any K.
- **K = 11 run:** 128.7 billion nodes in 392 s (328 M nodes/s).
  - The fast-forward carries most of it: 117.8 billion of the nodes are orbit-walk steps, from 5.2 billion walks.
  - Walks here average about 22 steps, against 1.2 on B₃,₂, because a single 1-bit can steer a 3x+1 orbit a long way.

### E1.2 The table, against the saddles

| K | nodes ≤ K | growth | Emax(K) | K/Emax | Emax step |
|---|---|---|---|---|---|
| 4 | 112 | 12.44 | 58 | 0.0690 | 52 |
| 5 | 1,898 | 16.95 | 136 | 0.0368 | 78 |
| 6 | 33,105 | 17.44 | 213 | 0.0282 | 77 |
| 7 | 618,416 | 18.68 | 364 | 0.0192 | 151 |
| 8 | 12,331,487 | 19.94 | 551 | 0.0145 | 187 |
| 9 | 258,919,549 | 21.00 | 633 | 0.0142 | 82 |
| 10 | 5,675,465,069 | 21.92 | 817 | 0.0122 | 184 |
| 11 | 128,709,043,746 | 22.68 | 1009 | 0.0109 | 192 |

**Reading it.**
- Growth climbs by about 1 per level (16.9, 17.4, 18.7, 19.9, 21.0, 21.9, 22.7) toward the saddle 28.33 from below, like B₃,₂'s did toward 3.55.
- K/Emax falls toward c_e* = 0.0056 (now 0.0109). The Emax steps average about 125 over K = 4…11, and the last three average about 150, heading for the saddle's 178 per weight unit.
- Your guess that small K would start "much smaller than 28" was right: the tree starts at 2× per level, jumps to 12× at weight 4, and has been climbing since. That is why K = 11 was reachable at all: the tree holds 1.3·10¹¹ nodes, about 70,000 times fewer than 28.33¹¹ ≈ 9·10¹⁵.

**The exact e_min(m) table** (`raw/E1_table.txt`): e_min(m) = 4 for 7 ≤ m ≤ 58, 5 up to 136, 6 up to 213, 7 up to 364, 8 up to 551, 9 up to 633, 10 up to 817, 11 up to 1009, and ≥ 12 from m = 1010 on.

### E1.3 The record seeds: one far bit at a time (MEASURED)

The deepest weight-K seed at each level grows by adding single far-away 1-bits to a small core:
- **K = 4:** 27 = 11011₂, whose 58-step climb is the weight-4 record (it drops at step 59).
- **K = 5, 6:** 27 plus one or two far bits (2³⁹ + 27 at K = 5).
- **K ≥ 7:** the core switches to 71 = 1000111₂, and the bits at 39, 47 and 98 are kept. Then 339 joins at K = 8, then 440 at K = 9.
- **K = 10:** keeps everything up to 339 and puts its last two bits at 530 and 592.
- **K = 11:** {0, 1, 2, 6, 39, 47, 98, 339, 501, 509, 518}, 519 bits, depth 1009.

Each far bit sits roughly where the previous seed's orbit is about to leave the cone. It is a steering bit that hands the orbit a fresh boost: the 3x+1 version of Build 300's steered seam.

Every record seed was re-verified in exact Python big integers (`raw/E1_deep_K10.txt`, `raw/E1_deep_K11.txt`):
- the true parity at every prefix;
- 3^(U_t) ≥ 2^t and T^t(r_W) ≥ r_W at all 1009 prefixes;
- no child inside the cone at weight ≤ 11;
- the integer itself drops at step 1010, exactly one step past the cone.

### E1.4 The theorem (COMPUTER-ASSISTED)

**All-ℕ sparse-weight drop theorem on 3x+1.** *Every x₀ ≥ 2 with S₂(x₀) ≤ 11 drops strictly below x₀ under T within 1010 steps.* For S₂ ≤ 10 the bound is 818 steps; for S₂ ≤ 4 it is 547 steps, because then the 2³⁸ scan's bound is the larger one.

**Proof chain.**
1. If x₀ < 2³⁸, it drops within τ_max = 547 steps (P0.1).
2. If x₀ ≥ 2³⁸ and it has not dropped within m steps, then all iterates are ≥ x₀ ≥ 2³⁸. So its length-m prefix is in E_(2³⁸) (P0.2b), which for m < 301,994 is the pure cone (P0.2a), with weight ≤ S₂(x₀) ≤ 11. So m ≤ Emax(11) = 1009.

Your hand cases fit:
- S₂ = 1 drops in 1 step;
- 2^a + 1 drops in 2 steps for a ≥ 2;
- 3 takes 4 steps.

---

## Controls (`raw/CTRL.txt`)

| control | what it must show | result |
|---|---|---|
| **5x+1 positive cycles 13, 17** | the scan analogue must fail; the floor cone must keep the cycles | Scan of 2 ≤ x₀ < 2000: 346 starts never drop. 5, 13 and 17 enter a cycle without dropping, and 343 grow past 3000 bits (7, 9, 21, …). Both cycles have 5³/2⁷ = 0.977, so the pure cone drops them at step 7, but the floor cone at Y₀ ≤ 13 keeps them as infinite paths of weight 3 and 2. **The floor is load-bearing.** |
| **3x+1 negative cycles −1, −5, −17** | 2-adic ghosts: in the pure cone forever, invisible to finite weight | Ratios 3/2, 9/8 and 2187/2048 per lap (> 1), so their words stay in the cone for all 60 steps checked. But the depth-m residues have weight m, m − 1 and m − 1 (19 or 20 at m = 20, up to 59 or 60 at m = 60), so they never sit in a bounded-weight subtree. |
| **Rational ghosts 76/5, 251/13** | cycles with 2^t − 3^u = 5 and 13; periodic 2-adic expansion | 76/5 runs DDUUU (t = 5, u = 3) and 251/13 runs UUUDUUDD (t = 8, u = 5). From the cycle minimum, each leaves the pure cone exactly at the end of its first lap (steps 5 and 8): the "cycles leave the pure cone" fact, made exact. Their expansions are periodic, so they have infinite weight and never appear as nodes. |
| **B₃** (accelerated 3x+1) | same cone | Its words are the U-blocks of T-words, so the tree here covers it. |
| **Halving wire** | empty tree | The root's only child needs 3⁰ ≥ 2¹: false. The tree is the root. |
| **Engine controls** | identical trees | Python = C to K = 7; fast-forward on = off; shard depth 14 = 48 |

---

## E2. Master brief and challenge (`raw/E2_selftests.txt`)

- **`harness294/MASTER_BRIEF_278_329.md`** (372 lines, the 52-build campaign) was written by `scripts/mkbrief329.py` from 278_327. It adds:
  - the Build 328 and 329 bullets;
  - the full-excursion row: B₃,₂ weight ≤ 27 ⇒ 101 returns; 3x+1 equivalence; S₂ ≤ 11 ⇒ 1010 steps; saddle 28.33;
  - the convergence-scan row (the 3x+1 scan to 2³⁸);
  - catalog entries **53** (a zero-cost tail is the seed's own orbit) and **54** (on 3x+1 the coin is a theorem, and the pure cone is blind to cycles, so the floor is load-bearing);
  - directory rows for 328 and 329;
  - tally lines and the closing paragraph.
- It supersedes 278_327, which stays on disk unchanged.
- **`BLINDSPOT_CHALLENGE.md` resynced to Build 329.** Rung 4's "finite levels" line now carries B₃,₂ weight ≤ 27 ⇒ 101 returns (328) and the 3x+1 equivalence with the S₂ ≤ 11 ⇒ 1010-step theorem (329). The pre-sync copy is `harness294/raw/BLINDSPOT_CHALLENGE_pre329.md`.
- **Self-tests:**
  - `blindspot_harness.py --selftest` → **SELFTEST PASSED**;
  - `universal_seam.py --verify` → **VERIFY PASSED: 30 of 30 checks**.

---

## Verdict

### The 2³⁸ scan
Every 2 ≤ x₀ < 2³⁸ drops below itself, with τ_max(2³⁸) = 547 at 12,235,060,455 (COMPUTER-ASSISTED, self-contained, cross-checked against brute force at 2²⁴). The 2³⁸-floor cone equals the pure cone for every word shorter than 301,994 steps (PROVED). e_min(m) → ∞ ⟺ the 3x+1 conjecture (PROVED given the scan).

### The 3x+1 excursion table against the 28.3311 saddle

| K | 8 | 9 | 10 | 11 |
|---|---|---|---|---|
| nodes ≤ K | 1.23·10⁷ | 2.59·10⁸ | 5.68·10⁹ | 1.29·10¹¹ |
| growth (→ 28.33) | 19.94 | 21.00 | 21.92 | 22.68 |
| Emax | 551 | 633 | 817 | 1009 |
| K/Emax (→ 0.0056) | 0.0145 | 0.0142 | 0.0122 | 0.0109 |

### Audit 269 placement

| finding | status | Audit 269 class | breaks the wall? |
|---|---|---|---|
| Two-child 0/1 law on T (one free child, one 1-bit child, every node) | PROVED | A (digit-level, local) | No |
| Every 2 ≤ x₀ < 2³⁸ drops; τ_max = 547 | COMPUTER-ASSISTED | D (finite window) | No |
| E_(2³⁸) = pure cone below 301,994 steps | PROVED | B (sizes: one-sided gap of log₂3) | No |
| e_min → ∞ ⟺ 3x+1 (given the scan) | PROVED (reformulation) | — (it *is* the empty cell, re-metered on the real map) | No |
| The pure cone is blind to cycles; the floor is load-bearing | PROVED | A | No |
| Closed-form saddle 1/x* = 28.3311, c_e* = 0.0056131 | PROVED algebra / HEURISTIC law | C | No |
| Cone exhausted to K = 11 (1.29·10¹¹ nodes, Emax = 1009) | COMPUTER-ASSISTED | D | No |
| S₂(x₀) ≤ 11 ⇒ drop within 1010 steps, every x₀ ≥ 2 | COMPUTER-ASSISTED | D | No |
| Record seeds grow by far steering bits (27 → 71 core) | MEASURED | C | No |
| Growth 16.9 → 22.7 climbing toward 28.33 | MEASURED / HEURISTIC | C | No |

### Standing benchmarks after 52 builds

| benchmark | standing | status |
|---|---|---|
| **3x+1 sparse-weight drop (new)** | **S₂(x₀) ≤ 11 ⇒ drop within 1010 steps, every x₀ ≥ 2** | COMPUTER-ASSISTED |
| **3x+1 first-passage scan (new, self-contained)** | every 2 ≤ x₀ < 2³⁸; τ_max = 547 | COMPUTER-ASSISTED |
| **3x+1 weight equivalence (new)** | e_min → ∞ ⟺ 3x+1 | PROVED given the scan |
| B₃,₂ all-ℕ sparse-seed drop | S₂ ≤ 27 ⇒ drop within 101 returns (328) | COMPUTER-ASSISTED |
| Relay partition function | exact one-step Gibbs law, uniform warm coin, bounded-horizon steps dead (327) | PROVED / MEASURED |
| Rung 3a | 0.925936 per trit (301); CONDITIONAL 0.8491 (326) | PROVED / CONDITIONAL |
| #406 | weight ≥ 18 (325), co-weight ≤ D − 9 (324), R = 4 down to one ghost (324) | COMPUTER-ASSISTED |
| Base-6 window potentials | dead for every r, W (323) | PROVED |
| **Wall break** | **No.** The empty cell is still empty, now metered on 3x+1 directly. | — |

---

## What this says

On 3x+1 itself, the weight meter is as clean as it can be. Every node has one free child and one child that costs a bit, so the only randomness left is *which* child is free, and that is the orbit's own parity. The tree grows like 28 per weight level (we're at 22.7 and climbing), and it pays for depth with far-away steering bits, just as B₃,₂'s seam did.

Pushing to weight 11 already covers integers of any size: a 10¹⁰⁰⁰-bit number with eleven 1-bits drops below itself within 1010 steps. But each level costs about 23× the last, and e_min → ∞ is the conjecture itself, so this ladder doesn't end by climbing it. What's new is that the ladder is now on the real map, with its own self-contained floor, and a lethal control (5x+1) shows the floor is doing real work.
