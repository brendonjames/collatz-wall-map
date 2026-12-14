# Build 319: The Ping-Pong Weight Tree on B₃,₂

**Folder:** `pingpongtree319/`
- `scripts/`: `macrotree319.c`, `macrotreeB5.c`, `verifydeep319.py`, `controls319.py`, `brute319.py`, `topshell319.py`, `coin319.py`, `coinB5_319.py`, `model319.py`, `analyze319.py`
- `raw/`: `P0.txt`, `P0_sweep.txt`, `P0_topshell_K24.txt`, `tree_K2…K49.txt`, `B5_K2…K26.txt`, `E1_tables.txt`, `E2_B5_tables.txt`, `controls.txt`, `model319.txt`, `coin_K26.txt`, `coinB5_K15.txt`

I synced from disk first: `clockchain310/build310.md` (the ping-pong law and the 7, 1, 7, 1 handoff alternation), `tubeweld293/build293.md` and its `raw/tree_K*.txt` (the K = 44 tree), `walshcoin305/build305.md`, and `twobit318/build318.md`.

---

## Headline

1. **The tree now goes to K = 49. That is 112 billion nodes, every one visited exactly.** A binary weight of ≤ 49 buys at most **78** consecutive long steps. s_min(m) is now exact out to m = 78 (Build 293 reached 70), and **s_min(79) ≥ 50**.
   - New s_min values: s_min(71) = 45, s_min(72) = 45, s_min(73…75) = 46, s_min(76…78) = 48.
   - M(K) for K = 45, 46, 47, 48, 49 is 72, 75, 75, 78, 78.
2. **The new engine reproduces Build 293 node for node at every K from 2 to 44.** It matches the node count, M, the whole s_min line and the whole per-depth count line. K = 44 now takes 56 s instead of 7.8 min, an 8.3× wall-clock speedup on 4 cores.
3. **The handoff-weight equivalence is PROVED.** w_hand(h) → ∞ exactly when no positive integer runs an infinite B₃,₂ relay. It is a third gauge on the same empty cell, next to s_min and M(K).
4. **The surprise is that the weight meter doesn't feel handoff starvation at all.** In the tree, the cheaper child keeps the parent's letter 50.13% of the time and switches 49.87% of the time (exact over T≤26, 542,590 nodes). So a handoff costs no extra weight compared with a straight step.
   - The cheapest words hand off about once every two steps: the records have 35–40 handoffs in 70–78 steps.
   - The 1/7 starvation from Build 310 is a statement about how dense surviving seeds are. It is not a surcharge on weight.
5. **Handoffs get cheaper per unit the further out you go.** The brief's figure of 1.1 bits per handoff came from one record (44/38 = 1.16). The true minimum is w_hand(54) = 49, which is 0.907 bits per handoff, and the trend is still falling.
   - The coin model predicts a limit of **0.8154 bits per handoff**. The step price on the same model is 0.5219 bits per step.

---

## P0. Premise checks (`raw/P0.txt`)

### P0.1 The engine and its exactness (COMPUTER-ASSISTED)

`macrotree319.c` is Build 293's `smintree293.c` with four additions.

- **Low-bit pre-filter.** The two children of a node cost S₂((3 − z) & 7) for L and S₂((7 − z) & 7) for L′. Both costs come from `limbs[0] & 7` alone. A child that would go over K is dropped before any multi-limb multiply.
- **The w = K fast-forward.** At a node whose weight is already K, the only child that can exist is b = 0. It exists exactly when z ≡ 3 or 7 mod 8, and then it is the plain integer step z ↦ (9z + 5)/8 or (9z + 9)/8, with no 9ᵐ term at all. The engine walks that chain in a tight loop and still counts every step as a node.
- **Limb trimming.** At depth m, z is less than 2·8·9ᵐ, so only the low ⌈3.17m + 4⌉ bits are live. The engine only touches those limbs.
- **OpenMP sharding.** The engine collects the frontier at depth 14 (or 16), deals it out dynamically over 4 threads, and merges per-thread statistics. A fourth set of counters tracks handoffs.

**Regression (`raw/P0_sweep.txt`).** For every K = 2, 3, …, 44, the first line (nodes, M), the full `smin` line and the full per-depth `count` line are identical to Build 293's `tree_K*.txt`. That is 43 out of 43.
- At K = 44 that means 7,838,675,264 nodes and M = 70, to the last node.
- The only difference is the reported deepest word at K = 44. Two depth-70 nodes of weight 44 exist (count[70] = 2), and the two engines break the tie differently. Both are re-run below.

**Independent cross-checks:**
- `brute319.py` enumerates every integer of weight ≤ K and runs it. It agrees with the C engine on K = 5 for both B₃,₂ (9 nodes, M = 3) and B₅ (74 nodes, M = 14).
- `controls319.py` is a generic big-integer tree in pure Python. It agrees with the C engine on B₃,₂ at K = 18 (7,611 nodes, M = 23, the whole w_hand line) and on B₅ at K = 10 (5,424 nodes, M = 29, the whole w_hand line).

**Speed (MEASURED).**

| K | nodes | wall | note |
|---|---|---|---|
| 44 | 7.84 × 10⁹ | 56.5 s (user 224 s) | Build 293: 7.8 min single-threaded |
| 45 | 1.33 × 10¹⁰ | 132 s | shared the cores with the B₅ run |
| 46 | 2.27 × 10¹⁰ | 263 s | |
| 47 | 3.87 × 10¹⁰ | 295 s | |
| 48 | 6.58 × 10¹⁰ | 505 s | |
| 49 | 1.12 × 10¹¹ | 904 s | |

The speedup is 8.3× wall and 2.1× per core. The brief hoped for 10–30×.
- The extra per-core gain is modest because Build 293 already checked the low-bit cost before multiplying. So the pruning was mostly already there.
- The fast-forward saves the 9ᵐb multiply and the recursion overhead on the top shell, but every node still has to be counted one at a time.

**Top-shell anatomy (`raw/P0_topshell_K24.txt`, exact at K = 24).** Your structural claims all check out.
- 41.35% of all nodes sit at w = K. That is 1 − 1/1.7024, matching the measured growth ratio of 1.70240 per K.
- 74.90% of the top-shell nodes are dead on arrival (z ≢ 3 mod 4). The other 25.10% each have exactly one child.
- At w = K − 1, nodes have 0, 1 or 2 children in shares 24.8%, 50.2% and 25.0%.

### P0.2 The handoff-weight equivalence (PROVED)

**Setup.**
- A word W over {L, L′} of length m has a unique least residue r_W < 8ᵐ that runs W. Its octal digits are the tree's digits b₀ … b_(m−1).
- handoffs(W) is the number of letter switches between consecutive letters.
- w_hand(h) is the least S₂(r_W) over words W with handoffs(W) ≥ h. It is non-decreasing in h by definition.

**Claim.** w_hand(h) → ∞ ⟺ no positive integer runs an infinite B₃,₂ relay.

**(⇐) Suppose some positive y₀ runs forever.**
1. **A positive integer can't ride one letter forever.** An L step is y + 5 ↦ 9(y + 5)/8, so riding L for n steps needs 8ⁿ | y + 5. That is impossible for large n once y + 5 > 0. In the same way, L′ is y + 9 ↦ 9(y + 9)/8 and needs 8ⁿ | y + 9.
2. So after any point in the orbit, a handoff still comes later, and y₀'s word has infinitely many handoffs.
3. Pick any h and let W be the prefix of y₀'s word that contains h handoffs, with length m. Then r_W = y₀ mod 8ᵐ.
4. Reducing mod 8ᵐ just chops off high bits, so S₂(r_W) ≤ S₂(y₀).
5. That gives w_hand(h) ≤ S₂(y₀) for every h, so w_hand stays bounded.

**(⇒) Suppose w_hand(h) ≤ K for all h.**
1. Every h has a node of T≤K with at least h handoffs. That node is at depth at least h + 1, so T≤K is infinite.
2. Each node has at most 2 children. An infinite tree where each node has at most 2 children has an infinite branch: always step into a child whose subtree is still infinite. One of the two always is.
3. Along that branch the digits b₀, b₁, … have total binary weight ≤ K, so only finitely many of them are nonzero.
4. So X = Σ b_j 8ʲ is an honest finite integer, and it runs every prefix of the branch. That means it runs forever.
5. X > 0, because the first step needs X ≡ 3 or 7 mod 8.
6. So a positive infinite relay exists. ∎

**What it means.** w_hand, s_min and M(K) are three meters on the same empty cell. They are not three separate facts.
- w_hand is the "ghost-proof" one you were after. The ghosts −5 and −9 run L^∞ and L′^∞ with 0 handoffs, so they never touch w_hand at all.
- Their residues mod 8ᵐ also weigh 3m − 1, so they blow up s_min too (`raw/controls.txt`).

---

## E1. Pushing the frontier (`raw/E1_tables.txt`, COMPUTER-ASSISTED)

### E1.1 Per-K summary

| K | nodes | M(K) | Hmax(K) | deepest word: weight, handoffs | longest zero-digit desert |
|---|---|---|---|---|---|
| 40 | 933,170,896 | 62 | 43 | 40, 28 | 14 |
| 41 | 1,588,692,116 | 66 | 44 | 41, 36 | 14 |
| 42 | 2,704,611,523 | 67 | 45 | 42, 36 | 15 |
| 43 | 4,604,363,839 | 69 | 46 | 43, 40 | 15 |
| 44 | 7,838,675,264 | 70 | 47 | 44, 38 or 40 (tie) | 16 |
| **45** | 13,344,724,466 | **72** | 49 | 45, 40 | 16 |
| **46** | 22,718,260,069 | **75** | 49 | 46, 36 | 19 |
| **47** | 38,675,829,242 | **75** | 52 | 46, 36 | 19 |
| **48** | 65,842,313,092 | **78** | 53 | 48, 35 | 19 |
| **49** | 112,091,088,655 | **78** | 54 | 48, 35 (same word as K = 48) | 19 |

- The growth ratio is 1.70240 ± 0.0001 at every K from 37 to 49, so Build 293's measured 1.7024 holds steady.
- None of the trees hit the depth cap (240).

### E1.2 s_min(m), exact for m ≤ 78, and s_min(79) ≥ 50

```
m :  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26
s :  2  4  4  6  6  8  8  9 10 10 11 11 12 13 14 14 15 16 16 17 17 18 18 19 20 20
m : 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52
s : 21 22 22 22 23 23 24 25 26 26 26 27 27 27 29 30 30 31 31 32 32 32 32 33 33 34
m : 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78
s : 35 35 36 36 37 39 39 39 39 40 41 41 41 41 42 43 43 44 45 45 46 46 46 48 48 48
```

- **Weight ≤ 49 ⇒ at most 78 consecutive long steps, at any size.** K = 49 added nothing deeper: no word of weight 49 reaches step 79, so s_min(79) ≥ 50.
- s_min(m)/m is 0.6154 at m = 78 and still falling. The local slope from m = 50 to 78 is 0.536 bits per step, closing in on the model's 0.5219 (HEURISTIC).
- M(K)/K wobbles because M moves in jumps: 1.625 at K = 48 and 1.592 at K = 49, against Build 293's 1.59 at K = 44. The model's long-run value is 1.916, so the climb toward it is slow.

### E1.3 w_hand(h), exact for h ≤ 54

```
h :  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27
w :  4  4  7  8  9 10 10 11 13 14 15 16 17 17 18 19 20 21 22 22 23 23 24 25 25 25 26
h : 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54
w : 27 27 28 30 31 32 33 34 34 35 36 37 37 38 39 40 41 42 43 44 45 45 47 47 47 48 49
```

- Hmax(K) for K = 45, 46, 47, 48, 49 is 49, 49, 52, 53, 54. Roughly 1.1 handoffs per bit of weight, and it is slowly climbing.
- w_hand(h)/h is 1.80 at h = 5, 1.10 at h = 20, 0.93 at h = 40, 0.906 at h = 53 and **0.907 at h = 54**. It is still falling toward the model's 0.8154.
- **On "each handoff costs > 1.1 bits":** that is true for the K = 44 record word (44/38 = 1.16), but that word was chosen for length, not for handoffs. The handoff-cheapest words are bouncier: they get to 53 handoffs on 48 bits. Your instinct that handoffs have a weight price is right. The price is just under a bit each, not over.

### E1.4 Anatomy of the new records (`verifydeep319.py`, re-run in plain Python big ints)

Every record seed was rebuilt from its digit string as X = Σ b_j 8ʲ and run through the real map. Every one runs exactly its claimed number of steps, has its claimed weight and handoff count, and leaves the relay right where the tree says.

**K = 45, m = 72, weight 45, 40 handoffs, 41 runs.** This is **Build 293's 70-step record grown by one bit.** Its first 38 runs are identical to that record's (lengths 1, 1, 1, 1, 2, 1, 5, 1, 4, …). Then it adds one more L-bounce and a closing 3-run. So the K = 44 champion wasn't a dead end: it had a 72-step descendant one bit heavier.

**K = 46 and 47, m = 75, weight 46, 36 handoffs, 37 runs.** This is a new family. Its signature is **a 12-step single-letter run in the middle** (v = 38, a 192-bit cofactor dip) sitting inside an otherwise ordinary bounce pattern.
- The two cap levels have the same record: K = 47 can't do better than K = 46.
- It runs 1–4 steps on either side, with 20 one-step bounces.

**K = 48, m = 78, weight 48, 35 handoffs, 36 runs.** This is the K = 46 record extended. The first 34 runs are identical, and the closing stretch becomes a 4-run and then a 3-run.

```
X = 111209884854704220039493423012636946298849383006247334200693383927547   (227 bits, weight 48)
letters  LLlLLLlLLllLlLLLLllllLlLLLLLLLLLLLLlLlLLlLLLlLlllLllllLlLllLllLllLLLlllLLLLlll
runs     2 1 3 1 2 2 1 1 4 4 1 1 12 1 1 1 2 1 3 1 1 3 1 4 1 1 1 2 1 2 1 2 3 3 4 3
v        8 5 11 5 8 8 5 5 14 14 5 5 38 5 5 5 8 5 11 5 5 11 5 14 5 5 5 8 5 8 5 8 11 11 14 9
u mod 8  7 1 7 1 7 1 7 1 7 1 7 1 7 1 7 1 7 1 7 1 7 1 7 1 7 1 7 1 7 1 7 1 7 1 7 1
```

**Ping-pong coordinates.** At the start of each run, g = y + 5 (for L) or y + 9 (for L′), v = v₂(g) and u = g/2^v.
- On all five records (K = 44 ×2, 45, 46/47, 48), every run has length exactly ⌊v/3⌋.
- Every run that hands off has v ≡ 2 mod 3.
- **Every run whose successor also hands off has u ≡ 7 mod 8 after L and u ≡ 1 mod 8 after L′.** That is Build 310's 7, 1, 7, 1 alternation, at every internal handoff of every record.

**One sharpening of Build 310's phrasing (PROVED).** The u condition is about the *next* run being able to hand off, not about a handoff happening at all.
- After an L run of length m, y′ + 9 = 4(9ᵐu + 1). So v′ ≥ 3 whatever odd u is.
- v′ ≥ 5 (which is what the next run needs in order to end in yet another handoff) holds exactly when 9ᵐu ≡ −1 mod 8, which means u ≡ 7.
- The K = 46 record shows this: its second-to-last run has u ≡ 3 mod 8, and the next run is the terminal one-step run with v = 3.

The cofactor u stays at 215–232 bits through the whole K = 48 record. The 12-run dips it to 192 bits, because a long run trades 8^m of 2-adic budget for 9^m of size. Then the bounces climb back by 9/8 each.

---

## E2. B₅ against B₃,₂ (`raw/E2_B5_tables.txt`, COMPUTER-ASSISTED)

`macrotreeB5.c` is the same engine rewired:
- base-4 digits;
- y ≡ 3 mod 4 ↦ (5y + 1)/4 (L, ghost −1);
- y ≡ 1 mod 4 ↦ (5y + 3)/4 (L′, ghost −3).

It was checked against brute force (K = 5) and the Python tree (K = 10). It ran to **K = 26: 7.22 × 10⁹ nodes, M = 98**. That is past the brief's K = 24.

| | B₃,₂ (K = 49) | B₅ (K = 26) |
|---|---|---|
| growth per K | 1.70240 | 2.41421 (= 1 + √2) |
| deepest relay | 78 steps | 98 steps |
| s_min(m)/m at the far end | 0.615 (m = 78) | 0.265 (m = 98) |
| model step price | 0.5219 | 0.2201 |
| w_hand(h)/h at the far end | 0.907 (h = 54) | 0.456 (h = 57) |
| model handoff price | 0.8154 | 0.3720 |
| cheap child switches letter | 49.87% (T≤26) | 50.01% (T≤15, `raw/coinB5_K15.txt`) |

**B₅ s_min, exact to m = 98:** 1, 2, 2, 3, then **4 for m = 5…12**, 5, 5, 6, 7, … 24 at m = 88–89, 25 at m = 90–93, 26 at m = 94–98.
- The plateau at 4 is real and cheap: 325 = 101000101₂ runs 12 B₅ relay steps, `lLllllLLllLl`.
- That's B₅'s growth beating its bit consumption (log₂5 = 2.32 > 2 bits per step), which is the same reason it has positive cycles.

**B₅ w_hand(h):** 2, 2, 4, 4, 4, 4, 5, 7, … 25 at h = 52–56, 26 at h = 57.

**Reading the comparison.**
- Both systems obey the same coin model, and both drift toward its prices at the same sluggish rate. The measured-to-model gap at the far end is +18% (B₃,₂) and +20% (B₅) on steps, and +11% (B₃,₂) and +23% (B₅) on handoffs.
- So the weight meter **can't separate** the two. B₅ is simply cheaper per step and per handoff, by about 2.3× and 2.2×.
- **This is the lethal control working as intended.** B₅ has positive cycles that run through halving steps (Build 295). Its relays are just as finite as B₃,₂'s. The tree method and the equivalence apply to B₅ word for word. Nothing here can tell 3x+1-type from 5x+1-type behaviour, so nothing here should be read as progress on convergence.
- Build 310's survival per handoff (1/7 against 1/3) shows up nowhere in the weight prices. The weight prices are set by the cost of each digit (S₂ of a 3-bit or 2-bit digit), and the letter is a free coin.

---

## Controls (`raw/controls.txt`)

| Control | Result |
|---|---|
| **B₅ (1/3 survival)** | E2 above: same theorem, same shape of prices, smaller constants. It can't be told apart. |
| **3x+1 single path** (odd y ↦ (3y+1)/2, one letter) | The tree is a single spine. The seed 2ᵐ − 1 has weight m, so s_min(m) = m, and Hmax = 0 forever. The equivalence reads w_hand(h) = ∞ for h ≥ 1. That's correct, because one letter can't run forever (ghost −1). It is a degenerate but consistent case. |
| **Ghosts −5, −9** | Their residues run m steps with 0 handoffs and weigh 3m − 1 (209 at m = 70). They are invisible to w_hand, and s_min prices them out. This is exactly why the theorem needs "positive". |
| **B₅,₃ long relay** (y ≡ 13 mod 16 ↦ (125y + 39)/16, y ≡ 5 mod 16 ↦ (125y + 47)/16) | To K = 24: 11,731 nodes, M = 23, Hmax = 14. s_min(m)/m ≈ 1.04 and w_hand(14) = 23. Weight is far more expensive here: each step pins a whole 4-bit digit, and that costs about a bit of weight per step. That matches its subcritical relay (1/109). It still climbs, by mixed steps, which no relay meter sees. The deepest seed was re-run on the real map: 23 steps. |
| **Halving wire** | It has no odd letters, so the tree is just the root: M = 0, Hmax = 0. The statement is vacuous. That is fine, because there is nothing to run. |

---

## Verdict

1. **The handoff-weight equivalence (PROVED).** w_hand(h) → ∞ ⟺ no infinite positive B₃,₂ relay. Together with Build 293's s_min equivalence, that is three gauges on one cell.
2. **Exact tables (COMPUTER-ASSISTED):**
   - s_min(m) for m ≤ 78, and s_min(79) ≥ 50;
   - w_hand(h) for h ≤ 54;
   - M(K) and Hmax(K) for K ≤ 49;
   - the B₅ analogue to K = 26.
3. **Record anatomy.** Build 293's champion has a 72-step heir at weight 45. A new family with a 12-step single-letter core holds m = 75 and 78. Every record obeys the ping-pong law, with the 7, 1, 7, 1 condition correctly read as a condition on the next run.
4. **The new structural fact:** at the level of weight, handoffs are a fair coin. The cheapest relays bounce about every other step, and the per-handoff price is about 0.82–0.91 bits, not 1.1+.

### Audit 269 placement

| Result | Status | Bucket | Closure axis | Empty cell? |
|---|---|---|---|---|
| w_hand(h) → ∞ ⟺ no infinite positive relay | PROVED (reformulation) | — | aperiodic | **It *is* the empty cell, re-metered** |
| Engine exactness: matches Build 293 for every K ≤ 44 | COMPUTER-ASSISTED | A (tooling) | — | No |
| Weight ≤ 49 ⇒ ≤ 78 long steps; s_min exact to m = 78; s_min(79) ≥ 50 | COMPUTER-ASSISTED | D | finite description | No |
| w_hand exact to h = 54; Hmax(K) for K ≤ 49 | COMPUTER-ASSISTED | D | finite description | No |
| Record anatomy and the 7, 1, 7, 1 law on all records; the next-run sharpening | COMPUTER-ASSISTED / PROVED | A | — | No |
| Top-shell shares 41.3% / 74.9% dead; growth 1.70240 to K = 49 | MEASURED | C | — | No |
| Cheap-child letter is a fair coin (49.87%) | MEASURED | C | — | No |
| Prices 0.5219 bits/step and 0.8154 bits/handoff (B₅: 0.2201, 0.3720) | HEURISTIC | — | — | No |
| B₅ tree to K = 26: same theorem, same shape | COMPUTER-ASSISTED | control | — | No |
| Any growing floor on w_hand | OPEN (equivalent to the empty cell) | — | aperiodic | **Yes** |

### Standing benchmarks after Build 319

| Benchmark | Before | After Build 319 |
|---|---|---|
| Exhaustive weight tree | K = 44, 7.84 × 10⁹ nodes, 7.8 min | **K = 49, 1.12 × 10¹¹ nodes**, 15 min for the top level |
| s_min exact | m ≤ 70 (s_min(70) = 44) | **m ≤ 78 (s_min(78) = 48); s_min(79) ≥ 50** |
| Weight ⇒ step bound | ≤ 44 ⇒ ≤ 70 | **≤ 49 ⇒ ≤ 78** |
| w_hand | — | **exact to h = 54 (w_hand(54) = 49)** |
| B₅ weight tree | spot values (odd y < 2²¹) | **K = 26, M = 98, exact** |

**Where it could go next.** Each extra K costs 1.70× more time. K = 50 would be about 26 minutes on this box, and K = 52 about 75 minutes. The engine is now bound by counting nodes, not by arithmetic.
