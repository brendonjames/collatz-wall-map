# Build 328: Fast-forwarding the zero-cost tails. Same tree node for node, 4.5× faster, and the all-ℕ sparse-seed drop guarantee climbs from weight 25 to weight 27

Folder: `fastcone328/`.
- `scripts/fastcone328.c` is the new cone engine:
  - an exact integer cone test;
  - small-limb big integers;
  - a deterministic fast-forward at w = K, run on the low 64 bits with tracked validity and an exact big-integer fallback;
  - OpenMP sharding at depth 14;
  - `-DGHOST` builds the positive-ghost control.
- `scripts/fastcone328.py` is the exact Python companion, with three modes:
  - BRUTE, an independent tree;
  - DEEP, which re-verifies the deepest seed;
  - TABLE, the growth table.
- All output is in `raw/`:
  - P0.txt, P0_K20_*, P0_K23_*, P0_K18_singlethread.txt, P0_brute_K13.txt, P0_brute_K17.txt;
  - E1_K27.txt, E1_table.txt, E1_deep_verify.txt;
  - CTRL_ghost_K6.txt.

Loaded from disk first:
- `tightcone316/build316.md`, together with its engine `exctree316.c` and its outputs P0_pure_K20, E1_p3_Y32_K23 and E1_p3_Y32_K25;
- `pingpongtree319/build319.md`;
- `physpart327/build327.md`.

---

## The short version

**1. Your reading of the tree is right, and the fast-forward is exact (PROVED, one line each).**
- At a node with weight w = K, a child may add no 1-bits, so its block must be b = 0.
- For any state z exactly one letter has b = 0: H if z is even, S if z ≡ 1 mod 4, L if z ≡ 3 mod 8, L′ if z ≡ 7 mod 8.
- The child's state is then R₃,₂(z), the true map applied to the integer z. So below a weight-K node the tree is a single path: z walking its own orbit until 3^U ≥ 2^K breaks.
- At w = K − 1 every allowed nonzero block has one bit, so 3^U·b is a shift.

**2. The new engine reproduces Build 316 node for node (COMPUTER-ASSISTED, exact integer equality).** Four independent agreements:

| check | weight | nodes ≤ K | Emax(K) | what matched |
|---|---|---|---|---|
| per-weight and per-depth counts, deepest word | K = 20 | 68,299,026 | 69 | identical to 316, diff empty |
| per-weight and per-depth counts, deepest word | K = 23 | 2,430,753,120 | 79 | identical to 316 |
| inside the K = 27 run | K = 25 | 26,746,599,660 | 94 | identical to 316's 12-minute run |
| independent Python big-int tree | K ≤ 17 | 2,038,519 | 55 | identical at every weight |

- The fast-forward-off build of the same engine also gives identical counts at K = 20 and 23.
- **Throughput:**
  - 165 million nodes per second on 4 cores, against 316's 37 million: **4.45× faster**.
  - K = 23 takes 14.8 s (316: 62 s).
  - K = 27 takes 30 minutes for 2.96·10¹¹ nodes.

**3. One correction on where the speed comes from (MEASURED).**
- The w = K nodes really are 69.9% of the tree, and w ∈ {K − 1, K} really is 90.96%.
- But the walks are *short*: on average a weight-K node leads to only 1.20 further walk nodes before the cone breaks. The true orbit drifts down: H costs 1 bit of slack and S costs 0.415, while only L and L′ gain (0.170).
- So the tight loop by itself buys about 20%. The real wins are two things:
  - **Building no big integer at all for a weight-K child.** Its walk runs on z mod 2⁶⁴, losing sh valid bits per step, and falls back to the exact big walk only when validity runs out. That happened 15,810 times in 9.4·10¹⁰ walks.
  - **Small limbs.** z < 2·3^U, so every operation runs on at most 6 limbs instead of 316's fixed 24.

| build at K = 23 | rate (M nodes/s) | gain over 316 |
|---|---|---|
| Build 316 `exctree316.c` | 37 | 1.0× |
| small limbs + exact cone table, no fast-forward | 95 | 2.6× |
| + big-integer fast-forward | 116 | 3.1× |
| + low-word fast-forward (final) | 164 | 4.45× |

**4. E1: the tree to weight 27 (COMPUTER-ASSISTED).**

| K | nodes with w = K | nodes ≤ K | growth \|E≤K\|/\|E≤K−1\| | Emax(K) | K / Emax(K) |
|---|---|---|---|---|---|
| 23 | 1,695,326,631 | 2,430,753,120 | 3.3052 | 79 | 0.2911 |
| 24 | 5,625,566,623 | 8,056,319,743 | 3.3143 | 87 | 0.2759 |
| 25 | 18,690,279,917 | 26,746,599,660 | 3.3200 | 94 | 0.2660 |
| **26** | **62,148,505,714** | **88,895,105,374** | **3.3236** | **95** | **0.2737** |
| **27** | **206,818,664,921** | **295,713,770,295** | **3.3265** | **100** | **0.2700** |

- Zero ambiguous nodes (the cone test is an exact integer table) and zero depth-capped nodes.
- The deepest node eats 271 bits, so it is far inside Build 316's 75,234-bit window, where the 2³² cone *is* the pure cone.

**5. The upgraded all-ℕ sparse-seed drop theorem (COMPUTER-ASSISTED).** *Every positive integer y₀ ≥ 10 with S₂(y₀) ≤ 27, of any bit length, drops strictly below y₀ within 101 B₃,₂ returns.*
- At weight ≤ 26 the bound is 96 returns.
- Build 316's guarantee was weight ≤ 25 within 95 returns.

**6. Weight 28 was not run.**
- At 3.33× growth it is about 9.8·10¹¹ nodes, roughly 100 minutes on these 4 cores, well over the 15-minute budget in the brief.
- The engine needs no changes for it. The command is `fastcone328 28 300 14`.

---

## P0. Premise checks (`raw/P0.txt`)

### P0.1 The fast-forward rule (PROVED)

**One child at w = K.** A node has state z = R^m(r_W) and 3-adic count U, and 3^U is odd. The four letters read blocks b of width 1, 2, 3, 3, fixed by z + 3^U·b landing in the letter's class:
- **H:** b = z mod 2;
- **S:** b = (1 − z)·3^(−U) mod 4;
- **L:** b = (3 − z)·3^(−U) mod 8;
- **L′:** b = (7 − z)·3^(−U) mod 8.

With 3^U mod 8 ∈ {1, 3}, each is its own inverse mod 8. So b = 0 exactly when z is already in that letter's class. The classes "even", "1 mod 4", "3 mod 8" and "7 mod 8" partition the integers, so exactly one letter has b = 0, and its child's state is z + 0 mapped by that letter, which is R₃,₂(z). ∎

**The prefilter.** popcount(b) depends only on z mod 8 and on U's parity, so the engine rejects w + S₂(b) > K before it touches any limb. That is exactly the brief's `inv3U_mod8 = (U & 1) ? 3 : 1`.

**The exact cone.**
- Keep a node iff 3^U ≥ 2^K_bits. The engine tabulates FL[U] = bitlength(3^U) − 1 = ⌊U·log₂3⌋ and tests K_bits ≤ FL[U].
- Equality 3^U = 2^K is impossible for U > 0, so there are no ties.
- No floating point is involved, so there is no ambiguity class at all. Build 316 needed its bracketed slopes and an ambiguity counter; here they are unnecessary.
- The run asserts K_bits ≤ 75,000 at every node. The largest seen is 271.

**The low-word walk is exact.**
- z mod 2⁶⁴ determines (z + 3^U·b) mod 2⁶⁴, which determines R(·) mod 2^(64 − sh).
- Each step needs only z mod 8, and multiplying by 3 or 9 and adding a constant commutes with reduction mod 2^v.
- The walk keeps v ≥ 3 valid bits or gives up. On giving up it counts nothing, rebuilds the child exactly and reruns the walk in big integers.

### P0.2 Node-count identity (COMPUTER-ASSISTED)

These are the four agreements in the table above: K = 20 and K = 23 diffed against 316's raw files, K = 25 inside the new run, and an independent Python tree to K = 17. The Python tree uses only the B₃,₂ map, the block rule and `3**U >= 2**Kb` on Python integers, and shares no code with the C engine. The fast-forward-off build of the engine agrees too.

### P0.3 Throughput (MEASURED)

Rates are total counted nodes (every fast-forwarded node included) per wall second on 4 threads: 165 M/s at K = 27 and 164 M/s at K = 23, against 316's 37 M/s. The brief hoped for "hundreds of millions per second". This build gets 1.65 hundred million, and the table in the short version shows which tricks paid.

---

## E1. The weight-27 tree and the saddles

### E1.1 Growth against the 3.5524 saddle (MEASURED, HEURISTIC limit)

The growth ratio keeps climbing, and it keeps slowing down:

| K | 15 | 17 | 19 | 21 | 23 | 25 | 26 | 27 |
|---|---|---|---|---|---|---|---|---|
| \|E≤K\|/\|E≤K−1\| | 3.107 | 3.170 | 3.223 | 3.272 | 3.305 | 3.320 | 3.324 | 3.327 |
| increment | | +0.032 | +0.026 | +0.024 | +0.017 | +0.006 | +0.004 | +0.003 |

How to read it:
- It approaches Build 316's saddle 1/x* = 3.5524196 from below. The gap is 0.226 at K = 27.
- The increments shrink roughly geometrically (×0.6–0.8 per level at the end). That doesn't fit a 3.552 limit from a pure 1/K correction, which would shrink the gap like 1/K.
- Two readings are open (HEURISTIC):
  - the ratio may approach 3.552 more slowly than any simple fit can tell over this range;
  - the K-dependence may hide a second correction (the cone is curved near its edge, and the saddle model treats it as a straight line).
- Either way, every weight level costs a factor of at least 3.3. That is the point that matters for the wall: closing levels one at a time never reaches all of ℕ.

The shares also look like a stationary profile:
- share(w = K) = 0.6994;
- share(w ∈ {K − 1, K}) = 0.9096.

That is what a geometric weight profile with ratio about 3.33 gives: 1 − 1/3.33 = 0.70.

### E1.2 Emax and K/Emax against the 0.1838 saddle (MEASURED, HEURISTIC limit)

- Emax goes 79, 87, 94, 95, 100 for K = 23…27, so K/Emax runs 0.291, 0.276, 0.266, **0.274**, 0.270.
- Weight 26 added only one level of depth. Emax is a record statistic, and records come in bursts.
- The long-run slide toward c_e* = 0.183828 (Emax ≈ 5.44·K) is still the heuristic. At K = 27 we are at 3.7 returns per weight unit, not 5.4.

### E1.3 The deepest seed, re-verified in exact big integers (`raw/E1_deep_verify.txt`)

Deepest node at weight 27: **depth 100**, word

`LllLLSLlLSLLllLLlLlSLLlLHLLLLlHLLLlSLSlLLlLlLLlLLSlllLlHSlLllHlSLSLlSlSlLLllLSLLSlLLlSlSlllllLHHLLLH`

The Python check rebuilds r_W from the word: 228 bits, weight exactly 27, 271 consumed bits, U = 171. Then:
- At every prefix t = 1…100:
  - the letter is the true B₃,₂ letter of y_t;
  - y_t·2^(K_t) = 3^(U_t)·r_W + C_t exactly;
  - 3^(U_t) ≥ 2^(K_t);
  - R^t(r_W) ≥ r_W.

  All 100 prefixes pass.
- r_W ≥ 2³², so the seed is a real member of the 2³² cone.
- At the end the slack is U·log₂3 − K = 0.0286 bits, and y₁₀₀/r_W = 1.0200. The seed is clinging to the edge.
- Every child of the deepest node that stays at weight ≤ 27 leaves the cone: 0 children inside. So depth 100 really is the end.

### E1.4 The upgraded theorem (COMPUTER-ASSISTED)

**Theorem.** Every y₀ ≥ 10 in ℕ with S₂(y₀) ≤ 27 drops strictly below y₀ within max(27, Emax(27) + 1) = **101** returns of B₃,₂. For S₂(y₀) ≤ 26 the bound is 96.

**Proof chain.** This is Build 316's argument, unchanged:
1. Start from y₀ ≥ 2³² that has not dropped within m returns.
2. Then every y_t ≥ y₀ ≥ 2³², so the word prefix of length m is a node of the 2³² cone.
3. Up to 75,234 bits that cone is the pure cone 3^U ≥ 2^K (PROVED in 316), and it has weight ≤ S₂(y₀). Its depth is therefore ≤ Emax.
4. Below 2³², Build 281's scan gives a drop within 27 returns, except for the cycle points 1, 7 and 9.

It rests on that scan and on this exhaustion.

---

## Controls

| control | expected | result |
|---|---|---|
| **Fast-forward off** (same engine, `noff = 1`) | identical tree | identical counts and deepest word at K = 20 and K = 23 |
| **Independent Python tree** | identical tree | identical per-weight counts and Emax at K ≤ 17 (2,038,519 nodes) |
| **Build 316 engine** | identical tree | identical at K = 20, 23 and 25 |
| **Positive ghost** ((9y − 7)/8 on L′, `-DGHOST`, K = 6, depth cap 120) | the ghost 7 runs L′ forever at weight 3, 9/8 > 1 per step, so the cone never breaks: the tree must hit the cap and must not report a finite Emax | weight 3 reaches the cap (deepest word l¹²⁰); 35,159 capped nodes reported; the fast-forward took 33,244 big-integer fallbacks on the long ghost walks and handled them exactly |
| **Low-word fallback** | must not change counts | 15,810 fallbacks at K = 27; counts still match 316 at K = 25 |
| Negative ghosts −5, −9 | infinite weight, never in the tree | (structural; as in 316) |

The ghost control is the lethal one for this build, because a deterministic fast-forward loop is exactly the place an engine could silently run forever or silently stop early. On the ghost it walks until the depth cap and says so.

---

## Verdict

### Speedup validation
- The fast-forward is PROVED exact.
- Node counts are identical to Build 316 at K = 20, 23 and 25, and to an independent Python tree at K ≤ 17.
- Throughput is 165 M nodes/s, **4.45×** Build 316.

### The extended table against Build 316's two saddles

| K | nodes ≤ K | growth (→ 3.5524?) | Emax | K/Emax (→ 0.1838?) |
|---|---|---|---|---|
| 25 | 26,746,599,660 | 3.3200 | 94 | 0.2660 |
| 26 | 88,895,105,374 | 3.3236 | 95 | 0.2737 |
| 27 | 295,713,770,295 | 3.3265 | 100 | 0.2700 |

### Audit 269 placement

| finding | status | Audit 269 class | breaks the wall? |
|---|---|---|---|
| Fast-forward rule: one zero-block child at w = K, the walk is the true orbit | PROVED | A (digit-level, local) | No |
| Exact integer cone test FL[U] = ⌊U log₂3⌋, no ambiguity class | PROVED | A | No |
| Low-word walk exactness with validity tracking | PROVED | A | No |
| Node-for-node identity with 316 (K = 20, 23, 25) and a Python tree (K ≤ 17) | COMPUTER-ASSISTED | D (finite window) | No |
| E_(2³²) exhausted to weight 27: 295,713,770,295 nodes, Emax(27) = 100 | COMPUTER-ASSISTED | D | No |
| All-ℕ drop theorem: S₂(y₀) ≤ 27 ⇒ drop within 101 returns (y₀ ≥ 10) | COMPUTER-ASSISTED | D | No |
| Throughput 4.45×; walk length 1.20; weight-K share 0.699 | MEASURED | C | No |
| Growth → 3.5524 and K/Emax → 0.1838 | HEURISTIC (limits); MEASURED (3.3265, 0.270 at K = 27) | C | No |
| Weight 28 | not run (about 100 min) | — | — |

### Updated standing benchmarks

| benchmark | before | after 328 | status |
|---|---|---|---|
| B₃,₂ all-ℕ sparse-seed drop | S₂ ≤ 25 ⇒ drop within 95 returns (316) | **S₂ ≤ 27 ⇒ drop within 101 returns** (S₂ ≤ 26 ⇒ 96) | COMPUTER-ASSISTED |
| Excursion cone E_(2³²) | to weight 25, 2.67·10¹⁰ nodes | **to weight 27, 2.96·10¹¹ nodes** | COMPUTER-ASSISTED |
| Cone engine throughput | 37 M nodes/s | **165 M nodes/s** | MEASURED |
| Growth per weight level | 3.320 (K = 25) | 3.3265 (K = 27), saddle 3.5524 | MEASURED / HEURISTIC |
| Rung 3a, #406 floors, relay partition function | unchanged (see MASTER_BRIEF_278_327) | — | — |
| Wall break | No | **No** | — |

---

## What this says

The tree really is mostly tails. Seventy percent of it is weight-K nodes, and each of those is just one integer walking its own orbit until it falls out of the cone. Once you see that, you stop paying for those nodes as tree nodes: you run them on 64 bits and move on. That bought two more weight levels in 30 minutes.

But the walks are short, about 1.2 steps. That is the B₃,₂ drift showing through: a real orbit loses slack faster than it gains. The growth ratio, 3.33 and still creeping up, says each further level costs at least 3.3× more. So this is one more honest finite floor, now at weight 27, and the structure of the tree says it will stay finite: the empty cell is still empty.
