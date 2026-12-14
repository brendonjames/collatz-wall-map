# Build 303: The excursion tree on B₃,₂ (from binges to full excursions)

Folder: `excursion303/`
- `scripts/exctree303.c`: the C exhauster, with exact multi-limb arithmetic and a fixed-point cone.
- `scripts/excursion303.py`: modes P0, XCHECK, BRUTE, CTRL.
- `raw/`: P0.txt, XCHECK.txt, tree_K14.txt, tree_K23.txt, BRUTE_22.txt, CTRL.txt.

The campaign synthesis is `harness294/MASTER_BRIEF_278_303.md`.

## The short version

Build 293's weight tree only followed unbroken climbs: runs of L and L′ with nothing in between. Real orbits don't have to climb that way. They can climb, stumble on one S or H, refuel and climb again. This build follows **every** way of staying above the start.

The new tree has four children per node (H, S, L, L′). Each letter is paid for with a unique block of 1, 2, 3 or 3 address bits. A branch survives as long as its running sum of worst-case log-slopes stays ≥ 0.

1. **The equivalence is PROVED in both directions.** The minimum weight e_min(m) needed to stay in that cone for m returns goes to ∞ **if and only if** every B₃,₂ orbit in ℕ ends at {1} or the cycle {7, 9}. That makes the whole convergence question on B₃,₂ a single monotone weight count.
2. **New theorem (COMPUTER-ASSISTED):** every integer y₀ ≥ 64 with at most **23** one-bits, at any size at all, falls strictly below itself within **85 returns**.
   - The tree is exhausted to weight 23: 6.36·10⁹ nodes in 661 s of C.
   - It matches an independent Python build with exact fractions node for node up to weight 14.
   - A brute-force check of every y₀ in [64, 2²²) shows no violations. The bound is tight up to weight 8.
3. **Full excursions are much cheaper than binges.** Each extra one-bit buys about 3.65 returns, against 1.59 long steps per bit in the binge tree. Equivalently, the price is 0.27 bits per return at m = 84, against 0.63 at m = 70 for binges.
   - The tree grows about 3.5× per weight level, against 1.70.
   - Stumbling is cheap: an H costs a new 1-bit only half the time, and the cone lets you spend banked surplus.
4. **The controls behave.**
   - The ghosts −5 and −9 are infinite cone paths, but they have infinite weight, so the meter can't be fooled by them. That is the opposite of the dense meters of Build 300, which the ghosts flattened.
   - B₅,₂ hides a 134-step positive cycle through 5 (maximum 1,072,610). Its cone leaks only 0.039 bits per lap, so even its weight-2 tree runs past depth 40, where B₃,₂'s stops at depth 1.
   - Any map with a positive cycle sitting entirely at or above 64 can never close this tree (PROVED, one line).

**Wall status: unchanged.** "e_min → ∞" *is* the empty cell, re-metered by weight. Every level that closes is a theorem about infinitely many integers, and no level closes the problem.

---

## P0. Premise checks (`raw/P0.txt`)

### P0.1 The four-child variable-radix law (PROVED, asserted on 5000 random words, m ≤ 25)

**Setup.** Write the word W = w₁…w_m. Each letter consumes this many address bits:
- H: 1
- S: 2
- L: 3
- L′: 3

Let K be the total number of bits consumed, and U the number of factors of 3, where S adds 1 and L or L′ adds 2.

**Induction.** By induction on m, there is one residue r_W ∈ [0, 2^K) with the following properties:
- y runs W exactly when y ≡ r_W mod 2^K.
- R^m(r_W + 2^K·t) = z + 3^U·t, where z = R^m(r_W).

The induction step works like this. The next letter is read from z + 3^U·b mod 2, 4 or 8. Because 3^U is odd, b ↦ z + 3^U·b is a bijection on b mod 2^d. So each letter has exactly one block:
- b_H = z mod 2
- b_S = (1 − z)·3^(−U) mod 4
- b_L = (3 − z)·3^(−U) mod 8
- b_L′ = b_L ⊕ 4, because 4·(odd) ≡ 4 mod 8.

The child residue is r_W + 2^K·b, so the weight adds S₂(b) exactly.

The four blocks partition the extensions in shares 1/2 + 1/4 + 1/8 + 1/8 = 1. Every assertion passed on all 5000 words. That includes the converse: residues other than r_W fail to run W.

### P0.2 Perturbed slopes at y ≥ 64 (PROVED)

For y ≥ 64:

| letter | ratio bound | exact form | slope (bits per return) |
|---|---|---|---|
| H | R(y)/y = 1/2 | 1/2 | −1 |
| S | 3/4 + 1/(4y) ≤ 193/256 | 193/256 | −0.407543 |
| L | 9/8 + 5/(8y) ≤ 581/512 | 581/512 | +0.182394 |
| L′ | 9/8 + 9/(8y) ≤ 585/512 | 585/512 | +0.192293 |

The bounds were checked exactly against every y in [64, 4096). The mean slope is −0.555 bits per return, matching the brief.

### P0.2 The equivalence (PROVED, both directions)

Define:
- **The cone 𝓔₆₄** is the set of words in which every nonempty prefix has slope sum ≥ 0.
- **e_min(m)** is the least S₂(r_W) over words in the cone of length m.

Facts:
- The first letter must be L or L′, so r_W ≥ 3 at every node.
- The tree is prefix-closed and weight never decreases along a path, so e_min is non-decreasing.

**(⇒) If e_min(m) → ∞, every orbit ends at {1} or {7, 9}.**
1. Suppose some y₀ ≥ 64 never drops below itself, so y_t ≥ y₀ ≥ 64 for every t.
2. Then each step multiplies y by at most the letter's ratio bound, so log₂(y_t/y₀) ≤ (sum of slopes so far). That sum must therefore stay ≥ 0, and y₀'s word lies in the cone forever.
3. Its prefix residues are y₀ mod 2^(K_t). Their weight is ≤ S₂(y₀), so e_min(t) ≤ S₂(y₀) for every t. That is a contradiction.
4. So every y₀ ≥ 64 drops below itself.
5. A smallest non-convergent start would have to be ≥ 64 (all 63 starts below 64 reach {1} or {7, 9}, checked). It would then drop to a smaller start, which converges by minimality, so it converges too. That is a contradiction.

**(⇐) If every orbit ends at {1} or {7, 9}, then e_min(m) → ∞.**
1. Suppose instead the weight-≤ w subtree is infinite.
2. Each node has four children, so the subtree has an infinite path.
3. Along that path the weight is bounded, so only finitely many blocks are nonzero. The residues r_W therefore freeze at one integer y₀, whose true word is the path.
4. But y₀ converges, so its word ends in either:
   - S^∞, with slope sum −0.4075 per step, or
   - (L′S)^∞, with slope sum −0.215 per lap.
5. Either way the prefix sums go to −∞ and the word leaves the cone. That is a contradiction.
6. So every weight-capped subtree is finite, and e_min(m) → ∞.

**What this changes.** In Build 293 the equivalence was about infinite *relays*. Here it is about *full convergence*. The price is a tree that branches four ways instead of two.

The brief's first draft allowed a "slack Δ" in the cone. It isn't needed: the perturbed slopes absorb the additive constants, so Δ = 0 works exactly as the brief later suspected.

---

## E1. Exhausting 𝓔₆₄ by weight (`exctree303.c`)

**Engine.** Each node stores (m, U, z, w, two fixed-point cone sums):
- z is exact, using 24 limbs of 64 bits.
- Each slope is stored at scale 2⁴⁴ as both its floor and its floor + 1. A branch is pruned only when the upper sum goes negative. If a branch's two sums straddle 0, it is kept (a superset, so the bounds stay sound) and counted.
- There were **0 ambiguous nodes** and **0 depth-capped nodes** at any K.

**Cross-check (`raw/XCHECK.txt`).** An independent Python build with exact Fraction products agrees on node counts and E_max for every K ≤ 14.

| weight K | nodes of weight K | nodes ≤ K | **E_max(K)** | growth |
|---|---|---|---|---|
| 2 | 1 | 2 | 1 | |
| 4 | 3 | 6 | 3 | |
| 6 | 6 | 16 | 5 | |
| 8 | 61 | 100 | 11 | |
| 10 | 681 | 995 | 24 | |
| 12 | 7,010 | 10,234 | 30 | |
| 14 | 74,064 | 107,137 | 45 | |
| 16 | 812,332 | 1,164,082 | 52 | |
| 18 | 9,187,703 | 13,070,092 | 59 | |
| 20 | 107,750,766 | 152,149,685 | 73 | ×3.43 |
| 21 | 373,152,495 | 525,302,180 | 75 | ×3.45 |
| 22 | 1,298,546,550 | 1,823,848,730 | 80 | ×3.47 |
| 23 | 4,533,261,828 | 6,357,110,558 | **84** | ×3.49 |

Every K from 0 to 23 is in `raw/tree_K23.txt`.

**Exact e_min(m), m = 1…84 (excerpt):**

| m | 1 | 2 | 4 | 6 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 76 | 84 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_min | 2 | 4 | 5 | 7 | 8 | 9 | 12 | 14 | 16 | 19 | 20 | 22 | 23 |
| e_min/m | 2 | 2 | 1.25 | 1.17 | 0.80 | 0.45 | 0.40 | 0.35 | 0.32 | 0.32 | 0.29 | 0.29 | 0.27 |

The longest plateaus are 9 returns long: weight 9 at m = 12…20 and weight 14 at m = 37…45. Above m = 45, the weight rises at least once every 7 returns.

**Deepest weight-23 excursion:**

`lLlllSLlLlHLlLLlSlLLLllLLHlLllLLHLllLLSLLlSLLllLLLLLHSLSlllLHSLllSLlSSSLLllHlLlLSSLS`

Here l = L′. It is 84 returns long and stumbles 6 times on H and 14 times on S.

### E1.2 The theorem it buys (COMPUTER-ASSISTED)

**Every integer y₀ ≥ 64 with S₂(y₀) ≤ 23, of any bit length, drops strictly below y₀ within E_max(23) + 1 = 85 returns.**

Proof: while y_t ≥ y₀, the prefix of y₀'s word stays in the cone, and its residue is the low bits of y₀, with weight ≤ 23. It is therefore a node of the exhausted tree, so the prefix has length ≤ 84.

Compared with Build 293 (weight ≤ 44 ⇒ at most 70 *consecutive long steps*): that statement bounded one kind of climb. This one bounds the whole first excursion above the start, with every kind of stumble allowed.

### E1.3 Brute-force sanity (`raw/BRUTE_22.txt`, MEASURED)

I checked every y₀ in [64, 2²²): **0 violations** of "first drop ≤ E_max(S₂(y₀)) + 1".

The bound is attained exactly at weights 5, 6, 7 and 8:

| weight | worst seed | returns to drop |
|---|---|---|
| 5 | 535 | 5 |
| 6 | 219 | 6 |
| 7 | 32987 | 9 |
| 8 | 136727 | 12 |

At higher weights the small seeds are far from the bound. For example, weight 14 needs 15 returns against a bound of 46. The deep excursions need long seeds.

### E1.4 Binge price vs excursion price

| meter | build | per-step price at the frontier | tree growth per weight |
|---|---|---|---|
| s_min(m): unbroken L/L′ climbs | 293 | 44/70 = 0.63 bits per long step | 1.702 |
| **e_min(m): full excursions above y₀** | **303** | **23/84 = 0.27 bits per return** | **≈ 3.5, still rising** |

Every pure binge is also an excursion, so e_min(m) ≤ s_min(m) always holds.

The gap is the point of the build: *stumbling is cheap*.
- An H step adds a 1-bit only when z is odd. Half the time it is free.
- An S step costs 0 to 2 bits.
- The cone lets a climber bank surplus from L′ steps (+0.19 each) and spend it on an S (−0.41).

**HEURISTIC.** If e_min(m)/m settles at a positive constant c_e, the post-seam picture of Build 299 would predict a seed of about m/c_e bits needing about m returns. The measured c_e is still falling (0.35 at m = 40, 0.27 at m = 84). Whether it has a positive limit is exactly the empty-cell question, and I don't claim a value.

---

## Controls (`raw/CTRL.txt`)

| control | what happens | verdict |
|---|---|---|
| **Ghosts −5, −9** (negative fixed points of L, L′) | L^∞ and L′^∞ are infinite cone paths (+0.18 and +0.19 per step). But −5 and −9 have infinitely many 1-bits (−5 mod 2⁶⁰ has weight 59), so they never enter a weight-capped tree. | **PROVED: the weight meter is ghost-proof.** This is the exact reverse of Build 300, where ghosts flattened every dense-side meter. |
| **Rational ghosts** (76/5, 251/13) | They are periodic 2-adic expansions with infinite weight, so they are excluded the same way. | PROVED (same argument) |
| **B₅,₂** (H; (5y+3)/4; (25y+5)/8; (25y+1)/8) | The perturbed slopes are −1, +0.335, +1.648, +1.645. Weight 2 already reaches the depth cap of 40 (B₃,₂ at weight 2: depth 1). The reason is a **positive 134-cycle through 5, with maximum 1,072,610**. Its perturbed cone leaks only −0.039 bits per lap, so it hugs the cone for a long time. Mean drift is −0.0086, matching Build 299. | MEASURED. The meter correctly refuses to certify fast for a near-critical map with a big cycle. |
| **Any map with a positive cycle sitting entirely at or above 64** | A cycle's true ratios multiply to 1. Above 64 the perturbed ratios dominate them, so the cycle is an infinite cone path of bounded weight. The tree can never close. | PROVED (one line). This is the lethal control the equivalence must pass, and it does. |
| **Halving wire** (y ↦ y/2 only) | The cone dies at the first step, and the tree is just the root. | trivial |
| **B₃ / 3x+1 consecutive odd steps** | This is Build 293's single-path tree. Nothing new. | — |
| **5x+1** | It has positive cycles (13 → 33 → 83 → 208 → …), so the analogous tree is infinite at bounded weight, as the lemma above requires. | PROVED (by the cycle lemma, whenever the cycle's values sit at or above 64) |
| **Base 4/5 controls** | These are #406 controls with no B₃,₂ analogue. Not applicable. | — |

---

## E2. Campaign synthesis

`harness294/MASTER_BRIEF_278_303.md` is written and verified against disk:
- It updates every row of the benchmark table from 300, and adds the Rung 3a result of 301, the run-count axis of 302 and the excursion theorem of 303.
- It extends the barrier catalog to 28 entries and refreshes the Audit tally.
- It indexes folders 278–303.

`BLINDSPOT_CHALLENGE.md` has a new 302/303 line:
- the run-count floor R ≥ 3;
- the congruence-sieve ghost wall;
- the excursion theorem, as a do-not-resubmit item: "weight-capped excursion trees are closed to weight 23; e_min → ∞ is the empty cell".

---

## Verdict

1. **Full-convergence weight equivalence (PROVED, both directions):** e_min(m) → ∞ ⟺ every B₃,₂ orbit in ℕ ends at {1} or {7, 9}.
2. **Sparse-seed first-drop theorem (COMPUTER-ASSISTED):** every y₀ ≥ 64 with S₂(y₀) ≤ 23 drops below itself within 85 returns, at any size.
3. **Excursions cost 0.27 bits per return** at m = 84, against 0.63 per step for binges. The tree grows about 3.5× per weight level against 1.70.

### Audit 269 placement

| finding | status | bucket | closure axis | touches empty cell? |
|---|---|---|---|---|
| four-child extension law | PROVED | A | 2-adic address | no |
| perturbed slopes at y ≥ 64 | PROVED | B (size) | real place | no |
| e_min → ∞ ⟺ full convergence | PROVED (reformulation) | — | aperiodic | **It *is* the empty cell, re-metered** |
| weight ≤ 23 ⇒ drop within 85 returns | COMPUTER-ASSISTED | D | finite description | no |
| e_min(m) exact for m ≤ 84; tree growth ≈ 3.5 | COMPUTER-ASSISTED | D | finite | no |
| brute check on [64, 2²²) | MEASURED | D | finite | no |
| ghost-proofness of the weight meter | PROVED | A | 2-adic weight | no (it explains why this meter, unlike 300's, stays honest) |
| cycle lemma (positive cycle at or above 64 ⇒ tree never closes) | PROVED | closure axis | periodic | no |
| B₅,₂ 134-cycle, slow leak | MEASURED | C (control) | periodic | no |
| positive limit of e_min/m | OPEN / HEURISTIC | C | aperiodic | **yes** |

### Standing benchmarks after 303

- **Excursion meter:** e_min(84) = 23, and weight ≤ 23 ⇒ drop within 85 returns, at any size. *New.*
- **Binge meter:** s_min(70) = 44. Unchanged.
- **#406 floors:**
  - weight ≥ 14
  - co-weight ≤ D − 6
  - A_Q ≥ 13 on counterexamples
  - runs ≥ 3 (302)
  - no C₃ power with 8 < n ≤ 10¹⁰
- **Rung 3a rate:** 0.925936 per trit (301).
- **Post-seam window:** c* = 1.0314 (299).
- **Wall break:** no.
