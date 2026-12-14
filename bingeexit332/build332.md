# Build 332: A binge doesn't always pay weight, at any depth. Two binges buy only a fixed weight discount. And the record tube cell finally died at 2,364,280 steps

Folder: `bingeexit332/`

**Scripts** (all in `scripts/`):
- `consts332.py`: interval-certified constants.
- `polym332.c`: exact P_m(u) and P_m(u, v) polynomials.
- `p02_332.py`: engine check.
- `ratios332.py`, `cm332.py`, `obstacle332.py`: the E1 analysis.
- `exitweight332.c`: binge-exit census.
- `exitcheck332.py`: independent brute-force check of that census.
- `exitsum332.py`: summariser.
- `twobinge332.py` and `twobinge332.c`: two-binge letter tree.
- `verify_m2_332.py`: re-runs every witness on the real map.
- `ctrl332.py`: controls.
- `mkbrief332.py`: master-brief patcher.

**Raw output:** everything is in `raw/`.

**Loaded from disk before starting:**
- `pingpongtree319/`: the tree files `tree_K*.txt`, `B5_K*.txt`, `E2_B5_tables.txt` and `build319.md`;
- `clockchain310/`;
- `cantor89_315/`: Z_m;
- `tightcone316/`;
- `nonhomog292/`: the arbitrary-F potential kill and its drain seeds;
- `harness294/`.

The machines, so we're all looking at the same thing:

| machine | halving | short step | long steps | known cycles |
|---|---|---|---|---|
| **B₃,₂** | H y/2 | S (3y+1)/4 on y ≡ 1 mod 4 | L (9y+5)/8 on y ≡ 3 mod 8; L′ (9y+9)/8 on y ≡ 7 mod 8 | {1}, {7, 9} |
| **B₅** | H | none | L (5y+1)/4 on y ≡ 3 mod 4; L′ (5y+3)/4 on y ≡ 1 mod 4 | {1, 2}, {31, 39, 49, 62}, {37, 47, 59, 74}, {61, 77, 97, 122} |

A **binge** is a maximal run of long steps. Its **exit** is what you get after you leave the run and drain:
- B₃,₂: take the short step if the value is 1 mod 4, then halve down to odd.
- B₅: halve down to odd.

The quantity Δw = S₂(y_next) − S₂(X) compares binary weight at the exit with binary weight at the entry.

---

## The short version

1. **Your binge-exit hunch is half right, and the half that's wrong is the interesting part.**
   - On average, a binge does push weight up. Mean w_out/w_in climbs steadily with binge depth: from 0.75 at depth 1 to about 1.6 at depth 40 and about 2.2 at depth 57 (B₃,₂, K = 40).
   - **But at every weight level I can reach, there are binges of every depth up to about 1.1·K (B₃,₂) or 2·K (B₅) that exit with Δw ≤ 0 (COMPUTER-ASSISTED, exhaustive).**
     - On B₃,₂ at K = 40, the deepest is a 44-step binge entering at weight 40 and leaving at weight 39.
     - On B₅ at K = 24, it's 48 steps.
   - So "a binge always pays weight" is false at every scale, not just at small numbers.
   - What *is* true is that these bad exits get rarer geometrically with K. Their share of all exits falls like about 0.933^K on B₃,₂ and 0.81^K on B₅ (MEASURED).
2. **Two binges don't change the slope. They buy a fixed discount (COMPUTER-ASSISTED to K = 20 on B₃,₂ and K = 14 on B₅, every witness re-run on the real map).**
   - **M₂(K) ≈ M₁(K + 5) on B₃,₂ and M₁(K + 2.5) on B₅.** In words: allowing a second binge is worth about 5 (or 2.5) free bits of weight, and that's all.
   - The B₃,₂ trick behind it is cute. Spend 2 bits on a 1-step first binge (X ≡ 3 mod 8). That drops the orbit onto the fixed point 1 of the short step. Then about 8 short or halving letters there multiply the high bits by powers of 3, and the second binge runs from the result.
3. **The coin-model constants are certified, and the brief's c_step had a slip in the 4th decimal (P0.1).**
   - c_step(B₃,₂) = **0.521856994228185823**, not 0.52191058.
   - The real tree count sits a fixed factor of about 4.09 (B₃,₂) or 3.61 (B₅) **below** the coin model.
   - There's **no period-3 wobble** to find: the complex poles sit at |u| = 2.26, far outside the growth pole.
4. **The obstacle to bounding C_m has an exact shape (E1.2, PROVED identity).**
   - The one-step factor C_{m+1}/C_m is an average of a fixed digit function against the weighted residue law π_m of the image's low bits.
   - π_m goes uniform quickly. So the whole deficit is paid in the first few steps, where π_m is forced.
   - A positive eternal relay would plant a permanent atom in π_m. That's the same ghost-phase wall as Build 315, seen from the residue side.
5. **News from Build 330's background run: [122224, 122225] is EXTINCT at t = 2,364,280.**
   - That's the new B₃,₂ tube record, about 8.6× the octave record.
   - The last survivor agrees with all 9,854 frozen-hull digits of ξ\*\*\*. The frozen window really was one point.

---

## P0. Premise checks

### P0.1 Constants (`raw/P0_1_constants.txt`, PROVED closed forms + interval-certified digits)

Here's the coin model I'm certifying, built from scratch.

- **The node rule.** Every node of the relay tree on a (p, 2^d) machine has two children. Their next digits differ in exactly one bit, so one child costs j bits and the other j + 1, with j a fair binomial over d − 1 bits. Which child is the cheap one is a fair coin.
- **The weight sums.**
  - Per child: g(u) = ((1 + u)/2)^d.
  - Per node: G(u) = 2g(u) = (1 + u)^d / 2^(d−1).
- **The three constants that fall out:**
  - **growth pole:** G(u_c) = 1, so u_c = 2^((d−1)/d) − 1 and λ = 1/u_c;
  - **step price:** c_step = max over 0 < u < u_c of log G(u) / log u. This maximum has the closed form d·H₂⁻¹((d − 1)/d), where H₂ is the binary entropy. The reason is that the maximiser is where the "cost per step" line is tangent to the binomial's entropy curve;
  - **handoff price:** the letter-state matrix is M(u, v) = g(u)·[[1, v], [v, 1]], where v marks a letter switch. Summing words with exactly h handoffs over all depths gives 2(g/(1 − g))^(h+1). So c_hand = max of log(g/(1 − g)) / log u, with saddle equations log(g/(1 − g)) = c·log u and c = d·u / ((1 + u)(1 − g)).

Every root was bracketed by bisection with each sign decided by an interval evaluation at 40 digits:

| | B₃,₂ (d = 3) | B₅ (d = 2) | B₅,₃ (d = 4) |
|---|---|---|---|
| λ | 1.7024143839193152681 | 1 + √2 = 2.4142135623730950488 | 1.4667212021806433501 |
| c_step | **0.52185699422818582261** | 0.22005572887671910252 | 0.85800697943931500284 |
| saddle u* | 0.210583890 | 0.12363068 | — |
| c_hand | 0.81541415169248531006 (u_h = 0.256836289) | 0.37202114592018640368 (u_h = 0.143169658) | 1.2763017773517643934 |
| steps per handoff | 1.330 | 1.485 | 1.254 |

**Premise slip:** the brief's c_step = 0.52191058 for B₃,₂ is off in the 4th decimal. The certified value is 0.521857. B₃,₂'s c_hand reproduces Build 319's 0.8154.

### P0.2 y_m against direct simulation (`raw/P0_2_engine_check.txt`, COMPUTER-ASSISTED)

- The tree engine's image y_m matches direct simulation on every node of T_{≤12}:
  - 313 non-root nodes on B₃,₂;
  - 31,558 on B₅.
- It also matches on every record seed in Build 319's `tree_K44–49` and `B5_K20–26`. There were zero mismatches.
- The new census engine reproduces Build 319's node counts exactly at every K I ran. One example is **933,170,896 nodes at K = 40 on B₃,₂**, along with M(40) = 62 and M(K) on B₅ for K = 10 to 24.

---

## E1. The count and the partition function

### E1.1 N(K) ratios against λ (`raw/E1_1_ratios.txt`, MEASURED)

- N(K)/N(K−1) settles onto λ = 1.70241 from K ≈ 23 on. Build 319's ratios cross λ **once**, between K = 47 and 48. They don't oscillate across it.
- The normalised count N(K)·u_c^K → **0.533792** (B₃,₂) and **0.806556** (B₅). The coin model's constants are 2.1832 and 2.9142.
- So **the coin model overcounts by a fixed ×4.090 (B₃,₂) and ×3.613 (B₅)**. Its exponent is exactly right, but it misses a constant fraction of the tree.

**Your period-3 wobble.** I tested residues K mod 2, 3 and 4. Every class mean of the residual is about 1e-4, with no class separated from the others.
- The reason: the nearest complex poles of the generating function are at |u| = 2.26 on B₃,₂, against the growth pole at 0.587. At K = 49 they contribute about 2e-29.
- On B₅ the second pole is real, at u = −2.414, and contributes about 1e-20.
- The early zig-zag you can see for K ≤ 12 is small-number noise from the first few digits, not a pole.

### E1.2 The exact polynomials and C_m (`raw/E1_2_Cm.txt`, COMPUTER-ASSISTED)

**What I computed.** `polym332.c` enumerates all 2^m words with exact 128-bit images:
- P_m(u) = Σ u^(weight) for m ≤ 24;
- P_m(u, v) with handoffs marked for m ≤ 20.

Then C_m(u) = P_m(u) / G(u)^m measures how far the real tree falls short of the coin.

**B₃,₂:**
- **C_m(1/2) → 0.14145**. Exactly, P₂₄(1/2) = 1415128575756675657 / 590295810358705651712.
- C_m(u_c) → 0.2443 and C_m(3/4) → 0.4884.
- C_m(u*) and C_m(1/4) are still decreasing at m = 24 (0.00076 and 0.0031). Below the saddle the sum is dominated by the cheapest words, and those keep getting relatively rarer.

**B₅:**
- C_m(1/2) → 0.3669, C_m(u_c) → 0.2777, C_m(3/4) → 0.6594.
- At small u, C_m is non-monotone over m = 5..12. That's the s_min = 4 plateau: twelve steps all reachable at weight 4.

**Against Build 315's Z_m:** the brief's comparison holds. Z₁ = 0.375, and the ratio is 0.1440 at m = 10 and 0.1408 at m = 20, the same numbers that C_m(1/2) traces.

### The obstacle, in exact form (`raw/E1_2_obstacle.txt`, PROVED identity + MEASURED)

**The identity.** Write π_m(a) for the u-weighted law of z_m mod B (the image's low digit, weighted by u^(weight so far)). Then exactly:

  **C_{m+1}/C_m = Σ_a π_m(a)·φ(a) / G,**  with φ(a) = u^S₂((t_L − a) mod B) + u^S₂((t_L′ − a) mod B).

The proof is one line. The next digit is forced to be (target − a) mod B, as in the tree rule.

**What the numbers show.**
- If π_m were uniform, the average of φ would be exactly G, and the one-step factor would be 1.
- Measured: **π_m goes uniform fast** (spread below 0.003 by m = 23), and the factor → 1.
- So the deficit (C_∞ ≈ 0.14 at u = 1/2) is paid **entirely in the first handful of steps**, where π_m is forced: π₁ sits on residues 1 and 4 only.

**Why a bound is hard.** To *bound* C_m away from 0 or ∞, you need the low bits of the image to mix in a summable way under the weight tilt. A positive eternal relay is a single point whose residue sequence never mixes. It would plant a permanent atom in π_m.

This is Build 315's ghost-phase wall again, now seen from inside the residue law instead of the partition function.

---

## E2.1 The binge-exit census (`raw/E2_1_exit_B32.txt`, `raw/E2_1_exit_B5.txt`, `raw/E2_1_summary.txt`; COMPUTER-ASSISTED, exhaustive)

**What it does.** `exitweight332.c` walks the whole weight-capped relay tree, with 512-bit integers and OpenMP over a frontier. A node W at depth m is **terminal** when its least residue X = r_W runs *exactly* m long steps. For each terminal node it records Δw = S₂(y_next) − S₂(X), by depth.

**How I checked it.** `exitcheck332.py` rebuilds every X from its digits and runs the real map on it, with no tree recursion at all. The depth tables and Δw histograms are **identical**:
- B₃,₂ at K = 12;
- B₅ at K = 10.

**Per-K summary:**

| machine | K | nodes | terminal binges | share with Δw ≤ 0 | min Δw | deepest binge | deepest with Δw ≤ 0 | mean w_out/w_in |
|---|---|---|---|---|---|---|---|---|
| B₃,₂ | 12 | 314 | 227 | 0.608 | −6 | 13 | 12 | 0.99 |
| B₃,₂ | 20 | 22,338 | 16,626 | 0.298 | −14 | 26 | 20 | 1.18 |
| B₃,₂ | 28 | 1,573,126 | 1,179,553 | 0.160 | −18 | 40 | 31 | 1.25 |
| B₃,₂ | 32 | 13,231,358 | 9,920,826 | 0.120 | −23 | 49 | 36 | 1.28 |
| B₃,₂ | 36 | 111,100,402 | 83,326,314 | 0.0905 | −23 | 56 | 40 | 1.30 |
| B₃,₂ | **40** | **933,170,896** | 699,867,074 | **0.0687** | −25 | 62 | **44** | 1.31 |
| B₅ | 10 | 5,424 | 2,769 | 0.150 | −7 | 29 | 19 | 1.65 |
| B₅ | 16 | 1,074,554 | 536,708 | 0.0349 | −11 | 56 | 33 | 1.77 |
| B₅ | 22 | 212,670,100 | 106,337,233 | 0.0096 | −15 | 81 | 44 | 1.84 |
| B₅ | **24** | **1,239,527,746** | 619,762,428 | **0.0063** | −15 | 89 | **48** | 1.85 |

The brief asked for K ≤ 36 and K ≤ 22. The engine was fast enough (about 3 minutes for the biggest run) that I went to K = 40 and K = 24.

### What the depth profile looks like (B₃,₂, K = 40)

| depth m | binges | min Δw | mean w_out/w_in | Δw ≤ 0 |
|---|---|---|---|---|
| 5 | 24 | −7 | 0.73 | 22 |
| 10 | 734 | −14 | 0.89 | 548 |
| 18 | 195,411 | **−25** | 0.97 | 125,209 |
| 22 | 2,783,819 | −23 | 1.00 | 1,569,917 |
| 27 | 29,990,302 | −21 | 1.12 | 6,672,935 |
| 32 | 64,636,700 | −17 | 1.29 | 1,373,341 |
| 37 | 35,538,771 | −12 | 1.47 | 20,939 |
| 40 | 14,351,995 | −6 | 1.58 | 717 |
| 42 | 6,421,572 | −5 | 1.65 | 45 |
| 44 | 2,493,835 | −1 | 1.72 | **6** |
| 45 | 1,476,869 | +1 | 1.76 | 0 |
| 58 | 138 | +34 | 2.25 | 0 |

### Reading it

**1. On average your hunch holds.**
- The mean exit ratio crosses 1 at depth about 22. Past that, the deeper the binge, the more weight comes out than went in.
- The reason is size. A depth-m binge leaves a number about 9^m·X/8^m ≈ 3.17m bits long, and its bits look random, so it carries about 1.585m ones.
- The entry X is a sparse 3m-bit residue capped at weight K.

**2. But the bad exits never go away. They just thin out.**
- At every K, Δw ≤ 0 exits exist at every depth up to about **1.1·K on B₃,₂** (12, 15, 20, 26, 31, 36, 40, 44 for K = 12, 16, …, 40) and about **2·K on B₅** (48 at K = 24).
- That reach grows linearly in K, so no depth threshold works for all X.
- **A random-bits check (HEURISTIC).** Treat the exit as 3.17m random bits and ask for ≤ 40 ones. At K = 40 that predicts 265, 16 and 0.7 bad exits at depths 40, 42 and 44. Observed: 717, 45 and 6.
  - The steepness is right.
  - The constant is off by about 3×, and the reason is that the final short step and halvings shave a couple of bits.
  - So the bad exits are simply the lower tail of a random exit weight. Nothing structured is hiding in them.

**3. The most negative exits are ghost drains, and the controls pin their slope.**
- The min Δw of −25 at depth 18 is the tree's version of Build 292's drain seeds 2^N·u − 5. The entry carries three ones per step from the −5 tail, and the exit is a random-looking 9^m·u.
- That gives **Δw/depth → log₂(9)/2 − 3 = −1.415**. Control C3 measures −1.41 out to depth 160, for both ghosts −5 and −9.
- They live at m ≈ w/3, deep inside the capped tree.

**4. The cycles sit exactly where they must.**
- B₅'s three positive cycles each go through **one depth-3 binge with Δw = 0**: 31 → 31, 37 → 37, 61 → 61.
- B₃,₂'s {7, 9} is a depth-1 binge 7 → 7 with Δw = 0.
- All of them are nodes of the census tree: 31, 37 and 61 are below 4³; 7 is below 8.
- This is the lethal control for the hunch. **Any theorem of the form "Δw > 0 for every binge" would also forbid B₅'s cycles, and they exist.** So a weight-ratchet across single binges can't be a proof on B₅, and nothing structural separates B₃,₂ from B₅ here.

**5. The B₃,₂ / B₅ split is in the rates, not the sign.**

| | Δw ≤ 0 share per extra bit of K | deepest bad binge | mean exit ratio |
|---|---|---|---|
| B₃,₂ | 0.933 | ≈ 1.1·K | 1.31 at K = 40 |
| B₅ | 0.81 | ≈ 2·K | 1.85 at K = 24 |

- B₅ has more depth per bit (its tree is wider, λ = 2.414), so its bad binges reach deeper. But each one is rarer, because each B₅ step makes 2.32 random bits against 1 to 2 bits of entry cost.
- B₃,₂ has fewer and shallower bad binges, but they die off more slowly.
- Neither rate separates the machine that has positive cycles (B₅) from the one that, as far as anyone has seen, doesn't (B₃,₂).

---

## E2.2 Two-binge reach (`raw/E2_2_M2_*.txt`, `raw/E2_2_verify.txt`; COMPUTER-ASSISTED)

### The engine

`twobinge332.py`, with a C port `twobinge332.c` that is node-for-node identical, works on the **full letter alphabet**: H, S, L, L′ for B₃,₂; H, L, L′ for B₅. A word w has:
- a least residue r;
- an image Y = f_w(r);
- a multiplier A = 3^(#S)·9^(#L) (or 5^(#L) on B₅).

**Appending a letter** of width k′ and target residue e:
- the new digit is t₀ = (e − Y)·A⁻¹ mod 2^k′;
- the new residue is r′ = r + 2^k·t₀;
- weight adds exactly S₂(t₀).

A⁻¹ mod 8 is just A mod 8, because 9 ≡ 1 and 3·3 ≡ 1 mod 8.

**The rules:**
- binge 1 opens at the root, as in Build 319's M(K);
- then a gap of non-long letters, at most G of them;
- then binge 2;
- a third binge is cut.

M₁ is the best one-binge count, M₂ the best with up to two.

**Checks:**
- **M₁ reproduces Build 319's M(K) at every K**, 2 to 20 on B₃,₂ and 2 to 14 on B₅.
- **Every M₂ witness, run on the real map, gives at least the claimed count** (32 of 32 OK; the real count equals the claim in every case).
- The gap cap doesn't matter once K ≥ 6:
  - B₃,₂: G = 8 and G = 12 agree on every K from 6 to 18;
  - B₅: G = 8 and G = 16 agree everywhere.
  - At K = 3–5, G = 12 gains one step.

### The table

| K | B₃,₂ M₁ | B₃,₂ M₂ | gain | | B₅ M₁ | B₅ M₂ | gain |
|---|---|---|---|---|---|---|---|
| 6 | 5 | 9 | 4 | | 15 | 20 | 5 |
| 8 | 7 | 13 | 6 | | 25 | 30 | 5 |
| 10 | 10 | 18 | 8 | | 29 | 41 | 12 |
| 12 | 13 | 22 | 9 | | 37 | 49 | 12 |
| 14 | 16 | 24 | 8 | | 48 | 57 | 9 |
| 16 | 19 | 29 | 10 | | | | |
| 18 | 23 | 31 | 8 | | | | |
| 20 | 26 | 34 | 8 | | | | |

### Reading it

**The gain doesn't grow.** It hovers at 8–10 steps on B₃,₂ and 5–13 on B₅. Better: **read M₂ back on the M₁ curve.**
- B₃,₂:
  - M₂(20) = 34 = M₁(25);
  - M₂(14) = 24 = M₁(19);
  - M₂(12) = 22 sits between M₁(17) and M₁(18);
  - so **M₂(K) ≈ M₁(K + 5)**.
- B₅:
  - M₂(14) = 57 sits between M₁(16) and M₁(17);
  - M₂(12) = 49 ≈ M₁(14);
  - so **M₂(K) ≈ M₁(K + 2.5)**.

A second binge is a fixed coupon of a few bits, not a change of slope (MEASURED).

**The B₃,₂ mechanism.** The witnesses all look the same: binges [1, d] with 8 gap letters. For example, at K = 20: X = 5704739972269972393690463733251, binges [1, 33].
1. X ≡ 3 mod 8 takes one L step to 4 + (high part).
2. Two halvings land on 1 + (high part).
3. The short step S fixes 1 and multiplies the high part by 3 each time.
4. So the gap is a free 3^j multiplier on the seed's high bits. The second binge then needs 3^j·t, not t, to hit its residue target. Having about 8 choices of j is worth about 5 bits.

**The B₅ mechanism is different.** B₅'s fixed point 1 is itself a binge (1 → 2 → 1). So there's no free multiplier, and the witnesses are two honest binges, about 12 + 45, separated by a single H.

**What it says about your two-binge idea.** Chaining binges doesn't compound. The second binge can't inherit "momentum" from the first, because the exit scrambles the low bits (that's exactly the uniform π_m of E1.2). It only gets one more cheap residue hit.

---

## Controls (`raw/CTRL.txt`)

| control | what it shows | verdict |
|---|---|---|
| **B₅ positive cycles** 31, 37, 61 | each goes through one depth-3 binge with Δw = 0, and they're census nodes | lethal for any "Δw > 0 always" claim; the census sees them |
| **5x+1 cycles 13 and 17** | 13: one depth-3 binge, Δw = 0. 17: 17 → 27 with Δw = +2, then 27 → 17 with Δw = −2, summing to 0 | per-binge sign is not fixed; only the cycle sum is |
| **Ghost drains** 2^N·u − 5 and 2^N·u − 9 on B₃,₂ | depth exactly N/3, Δw/depth → −1.41 (N up to 480) | the census's most negative exits, at m ≈ w/3 |
| **3x+1 spine** 2^m − 1 → 3^m − 1 | Δw = S₂(odd(3^m − 1)) − m, so Δw/m → log₂3/2 − 1 = −0.2075 (measured −0.22 at m = 640) | the cleanest one-binge weight loss there is: linear, forever |
| **Halving wire** 2^k | B₃,₂: never a census node. B₅: lands on {1, 2}, a depth-1 binge with Δw = 0 | trivial cycle handled correctly |
| **B₅,₃ long relay** (base 16, P = 125) | to K = 20: 2,516 nodes, deepest binge 18, Δw ≤ 0 share 0.005, deepest bad binge depth 8 | the subcritical relay: bad exits die fastest here, because each step costs about a bit |
| **Build 292's slow seed 16151** | first binge: depth 5, Δw = −1. Binge sequence (5, −1), (7, −4), (1, −3), (1, +1), (2, −2), (1, 0), (1, −1) until it drops | a converging orbit whose binges mostly *lose* weight: Δw isn't a progress meter even on orbits that obviously converge |

The last row deserves a beat. 16151 is the slowest-dropping small seed from Build 292, and it converges. Yet six of its seven binges have Δw ≤ 0. Binge-exit weight is just not the quantity that tracks convergence. Size does that, and size is what Build 292 showed you can't replace with any function of weight-like tanks.

---

## Housekeeping

- **MASTER_BRIEF patched to 331:** `harness294/MASTER_BRIEF_278_331.md`, written by `scripts/mkbrief332.py`. It covers the 54-build campaign 278–331 and adds:
  - Builds 330 and 331 to the story;
  - lessons 55 (a frozen window is a point) and 56 (pin one exponent, fold the gap);
  - the directory rows and Audit-bucket lines.

  All earlier briefs are kept unchanged.
- **Selftest:** `python3 -I blindspot_harness.py --selftest` → **SELFTEST PASSED** (`raw/SELFTEST.txt`).
- **Build 330 follow-up:**
  - **[122224, 122225] is EXTINCT at t = 2,364,280**, after peaking at 60,526 pieces near t = 900k and decaying in waves.
  - The last survivor's ξ matches all 9,854 frozen-hull digits and agrees with itself to at least 12,007 characters.
  - I added an addendum to `windowtube330/build330.md`, with `raw/E1_deep_progress_final.txt` and `raw/E1_lastsurvivor_xi.txt`.
  - The holdout [454000, 454001] is still running.

---

## Audit 269 table

| Result | Tag | Bucket | Moves the wall? |
|---|---|---|---|
| Coin constants λ, c_step, c_hand for B₃,₂, B₅, B₅,₃, 15+ digits; c_step slip caught | PROVED (closed forms) + interval-certified | C | No |
| Tree overcount ×4.090 / ×3.613; no period-3 wobble (poles at \|u\| = 2.26) | MEASURED | C | No |
| C_{m+1}/C_m = ⟨π_m, φ⟩/G exact identity; π_m → uniform; deficit paid in the first steps | PROVED identity + MEASURED | A | No: the bound needs mixing that a ghost-phase atom would break |
| Binge-exit census to K = 40 (B₃,₂) and K = 24 (B₅), node counts equal to 319 | COMPUTER-ASSISTED | D | No |
| Δw ≤ 0 binges exist at every depth up to about 1.1K (B₃,₂) and 2K (B₅); share decays like 0.933^K and 0.81^K | MEASURED | C | No: no uniform weight ratchet |
| Bad exits match the random-tail prediction within about 3× | HEURISTIC | C | No |
| M₂(K) ≈ M₁(K + 5) on B₃,₂ and M₁(K + 2.5) on B₅; gap cap saturated; witnesses verified | COMPUTER-ASSISTED + MEASURED | D | No |
| Ghost-drain slope −1.415 per step; 3x+1 spine slope −0.2075 | HEURISTIC (random-bits count) + MEASURED | Closure | No |
| [122224, 122225] extinct at 2,364,280; ξ\*\*\* confirmed to 9,854 digits | COMPUTER-ASSISTED | D | No (new tube record) |
| **Empty cell** | — | — | **Still empty** |

## Standing benchmarks (unchanged unless marked)

- B₃,₂ weight tree to K = 49, M(49) = 78 (319). Exit census to K = 40 is **new** (332).
- B₅ tree to K = 26, M(26) = 98 (319). Exit census to K = 24 is **new** (332).
- Every y₀ ≥ 10 of weight ≤ 27 drops within 101 B₃,₂ returns (328).
- 3x+1: every x₀ < 2³⁸ drops; weight ≤ 11 drops within 1010 steps (329).
- Tube record, B₃,₂: **2,364,280 at [122224, 122225]** (**new**, 330's run). B₅: 527,616 (330).
- Two-bit ternary weight 4: closed for all (i, j), values {40, 768, 1056, 2304} (331).

## Where this leaves your binge-exit idea

Think of a binge as a pump. Weight goes in sparse, and comes out as a dense random-looking number about 1.585 bits per step long. On average the pump adds weight, and the deeper it runs the more it adds. That part of your picture is real, and the census shows it cleanly.

What breaks the ratchet is that the pump's output is *random*, not *large*. Its weight has a lower tail. At every scale the tree is big enough to find an entry whose exit lands in that tail. The cycles are the proof that this must happen: a cycle is a closed loop of binges whose Δw sums to zero, and B₅ has three of them.

A second binge doesn't escape this either. It just gets one more cheap draw.

If you want to keep pushing this direction, the object to aim at isn't Δw of one binge. It's the **joint law of (depth, Δw) along a whole orbit**. A positive eternal orbit is an infinite sequence of binges whose Δw's never let the weight run away. Since the bad tail thins like 0.933^K, that would be a very special sequence. Saying "very special" sharply is the same ghost-phase wall as E1.2's atom.
