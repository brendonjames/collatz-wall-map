# Build 358: Multi-binge stitching inside and outside the stay-above cone

**Headline.** Your two constraints are real, but they act very differently, and one of them points the opposite way from what we expected.

1. **Outside the cone, stitching is free and unbounded.** With no stay-above rule, the number of long steps reachable at a fixed weight grows without limit as you allow more binges. The {7, 9} basin hands out about one binge for every two bits of seed length at **weight 4**, forever. PROVED (the drain) + COMPUTER-ASSISTED (M_B tables).
2. **Build 332's +5-bit coupon was bought by falling.** Every one of its two-binge witnesses drops below X at step 2 and never climbs back. The K = 20 witness ends at y/X = 0.72, with its cone slack at −6.1 bits after the gap. Also, Y does **not** sit at 1 for 8 steps. It sits there for exactly 2 short steps, then two halvings pay one bit each to push it to 41 and 61, and then it drains 46 → 23 into binge 2. PROVED (exact trace).
3. **Inside the cone, stitching still helps, and more than a single binge does.** The cone doesn't ban gaps. It budgets them: each H has to be paid for by about 6 long steps, and each S by about 2.4. Within that budget, gaps buy fresh cheap residues. So:
   - **L_cone(25) = 72 long steps, against M₁(25) = 34 for one pure binge** (×2.12);
   - **B_cone(25) = 20 binges**;
   - all exhaustive over Build 328's 26.7-billion-node tree, with every record witness re-run on the real map. COMPUTER-ASSISTED.
4. **But it changes the slope, not the kind of object.** The coin-model saddle for long steps inside the cone is **l/K = 4.2553 (K/l = 0.2350)**, against 1.9162 (c_step = 0.521857) for one binge. That is a factor of 2.22, and the measured ratio is 2.04–2.12 and creeping up. It is still **linear in K**: no runaway, because the cone at weight K is a finite tree. The same saddle reproduces Build 316's depth constant 0.18383 to five digits, which is a strong check that it is the right model. HEURISTIC (limit), MEASURED (agreement).
5. **B₅ shows why the cone isn't enough on its own.** Its positive cycles leak only **−0.034 bits per lap** in the pure cone. So any banked slack lets a word shadow a cycle for dozens of laps: weight 4 already reaches **59 long steps in 19 binges**. In the floor-10 cone the same cycles gain +0.107 bits per lap, and the tree is infinite from weight 3 (the cycle at 37).

Folder: `multibinge358/` (`scripts/`, `raw/`).

---

## The machines

| machine | H | short | long | slack per letter in the pure cone (bits) |
|---|---|---|---|---|
| B₃,₂ | y/2 | S (3y+1)/4 on 1 mod 4 | L (9y+5)/8 on 3 mod 8; L′ (9y+9)/8 on 7 mod 8 | H −1, S −0.4150, L/L′ +0.1699 |
| B₅ | y/2 | — | L (5y+1)/4 on 3 mod 4; L′ (5y+3)/4 on 1 mod 4 | H −1, L/L′ +0.3219 |

**The pure cone.** A word is in the pure cone when every prefix has P^U ≥ 2^(bits consumed), where P = 3 or 5 and U counts the factors of P picked up so far. Two facts make it the right object:
- Every letter's constant is ≥ 0, so y_t = (P^U·X + C)/2^Kb ≥ X whenever P^U ≥ 2^Kb. **Pure cone ⇒ stay-above, for every seed.**
- At floor 2³² the converse holds too (Build 316, up to 75,234 bits). So "stays above y₀ ≥ 2³²" and "pure cone" are the same thing there.

**A binge** is a maximal run of L/L′ letters.
- L_cone(K) is the most long steps on any cone word of weight ≤ K.
- B_cone(K) is the most binges.
- M₁(K) is the pure single binge from the root, which is Build 319's M(K).

---

## P0. Anatomy of Build 332's two-binge witnesses (`raw/P0_1_anatomy.txt`, `scripts/p0_358.py`)

Each step is printed with its letter, the block b_t, Δw_t, the least-residue image Y_t, the multiplier A_t, the pure-cone slack and y_t/X. The script asserts y_t = Y_t + A_t·(X >> k_t) exactly at every step.

**The K = 20 witness, X = 5704739972269972393690463733251 (weight 19, binges [1, 33]):**

| t | letter | b | Δw | Y_t | A_t | slack | y_t/X |
|---|---|---|---|---|---|---|---|
| 1 | L | 3 | 2 | 4 | 9 | +0.170 | 1.125 |
| 2 | H | 0 | 0 | 2 | 9 | −0.830 | **0.5625** |
| 3 | H | 0 | 0 | 1 | 9 | −1.830 | 0.281 |
| 4 | S | 0 | 0 | **1** | 27 | −2.245 | 0.211 |
| 5 | S | 0 | 0 | **1** | 81 | −2.660 | 0.158 |
| 6 | H | 1 | **1** | 41 | 81 | −3.660 | 0.079 |
| 7 | H | 1 | **1** | 61 | 81 | −4.660 | 0.040 |
| 8 | S | 0 | 0 | 46 | 243 | −5.075 | 0.030 |
| 9 | H | 0 | 0 | 23 | 243 | −6.075 | 0.0148 |
| 10–42 | binge of 33 | | | | | climbs to −0.47 | 0.017 → 0.72 |

**(a) What Y does in the gap.** The "8 free S-steps at Y = 1" story was wrong. Y sits at 1 for **two** S letters (A goes 9 → 27 → 81: two factors of 3, not eight). Then two H letters read a 1-bit each (Δw = 1 + 1) and push Y to 41, then 61. One more S and an H drain it to 23 ≡ 7 mod 8, which is where binge 2 starts.

So the coupon isn't eight choices of 3^j. It is a short, partly paid side trip (2 bits on binge 1 plus 2 bits in the gap) that **re-aims** the image onto a residue where a 33-step binge is cheap. The K = 14 and K = 18 witnesses use the identical gap word H H S S H H S H. The K = 16 witness uses [4, 25] with gap S H H.

**(b) Did it fall below X?** Yes. **y_t < X from step 2 on** in the K = 14, 18 and 20 witnesses, and none of them ever gets back above X. The K = 16 witness dips below at step 6 and climbs back above at step 18. Its slack bottoms out at −1.735 bits, so it isn't a cone path either.

**Every 332 coupon was bought by leaving the cone.** PROVED (exact trace).

---

## E1.1 Outside the cone: M_B(K) grows without limit (`raw/E1_MB_*.txt`, `scripts/multibinge358.c`)

`multibinge358.c` is Build 332's two-binge engine with the binge cap made a parameter. With the cap at 2 it reproduces 332's M₂ table line for line. Gap cap G = 8, no stay-above rule.

**B₃,₂:**

| K | M₁ | M₂ | M₃ | M₄ | M₅ | M₆ | M₇ | M₈ |
|---|---|---|---|---|---|---|---|---|
| 3 | 1 | 4 | 5 | 9 | 10 | 11 | 11 | 11 |
| 4 | 3 | 5 | 7 | 10 | 13 | 14 | 15 | 18 |
| 6 | 5 | 9 | 11 | 16 | 18 | 20 | 24 | 25 |
| 8 | 7 | 13 | 17 | 20 | 22 | 25 | 30 | 31 |
| 10 | 10 | 18 | 20 | 25 | | | | |
| 12 | 13 | 22 | 25 | 29 | | | | |
| 14 | 16 | 24 | 28 | | | | | |

**B₅** (M_B for B = 1..4): K = 1: 1, 2, 3, 4 (the cycle {1, 2} pays one long step per binge at weight 1); K = 4: 12, 14, 19, 21; K = 10: 29, 41, 45, 48.

**The clean dichotomy, unconstrained side (PROVED + MEASURED, `raw/CTRL.txt` C1).** Take X = 7 + 2^N (weight 4). Its orbit drains down onto {7, 9} (lap L′ S) or onto 1 (lap S), and it falls below X at step 2 in every case:

| N | ends on | steps | binges | long steps | binges per bit |
|---|---|---|---|---|---|
| 40 | 7 | 77 | 16 | 20 | 0.40 |
| 80 | 7 | 172 | 45 | 54 | 0.56 |
| 160 | 1 | 334 | 86 | 97 | 0.54 |
| 320 | 7 | 677 | 161 | 201 | 0.50 |
| 640 | 7 | 1303 | 312 | 380 | 0.49 |

So at weight 4 the binge count is unbounded: **M_∞(4) = ∞.** The brief guessed about N/5 binges. The real figure is about N/2, because the drain's binges are mostly single L′ steps separated by single short steps.

**The coin model agrees (HEURISTIC).** With no cone, the long-step saddle runs off to the edge of any search box. It reached 14, 66 and 316 long steps per unit of weight as the box grew from 12 to 400 (`raw/E1_saddle.txt` and the reruns). Without stay-above there is no finite slope.

---

## E1.2 Inside the cone: the exhaustive decomposition (`raw/cone_K25.txt`, `scripts/cone_binges358.c`)

`cone_binges358.c` is Build 328's `fastcone328.c`, node for node, with three counters threaded through the depth-first search, the big-integer fast-forward and the low-word fast-forward: long steps, binge count, and "is the last letter long". At K = 25 it ran 26,746,599,660 nodes in 299 s on 3 threads.
- **Node counts match Build 328 exactly** (26,746,599,660 at K = 25, 68,299,026 at K = 20; Emax = 94 and 69).
- maxP reproduces **Build 319's M(K)** at every K.
- An independent Python tree with no shared code agrees on per-weight nodes, M₁, L_cone and B_cone for K ≤ 13 (0 mismatches, `raw/CTRL_engine_match.txt`).

| K | M₁ (one binge) | **L_cone** | **B_cone** | Emax | L_cone/M₁ | L_cone/Emax | M₂^cone | unconstrained M₂ (332) |
|---|---|---|---|---|---|---|---|---|
| 8 | 7 | 9 | 3 | 11 | 1.29 | 0.82 | 9 | 13 |
| 10 | 10 | 19 | 5 | 23 | 1.90 | 0.83 | 12 | 18 |
| 12 | 13 | 23 | 6 | 29 | 1.77 | 0.79 | 15 | 22 |
| 14 | 16 | 31 | 9 | 40 | 1.94 | 0.78 | 18 | 24 |
| 15 | 17 | 36 | 9 | 45 | 2.12 | 0.80 | 21 | 25 |
| 16 | 19 | 37 | 11 | 49 | 1.95 | 0.76 | 24 | 29 |
| 18 | 23 | 46 | 13 | 58 | 2.00 | 0.79 | 27 | 31 |
| 20 | 26 | **53** | **14** | 69 | 2.04 | 0.77 | 31 | 34 |
| 22 | 30 | 57 | 16 | 73 | 1.90 | 0.78 | 34 | |
| 24 | 33 | 68 | 19 | 87 | 2.06 | 0.78 | 38 | |
| **25** | **34** | **72** | **20** | **94** | **2.12** | 0.77 | 41 | |

Here M₂^cone is the best cone word with at most two binges. The full M_B^cone row for every K is in the cumulative summary of `raw/cone_K25.txt`. At K = 25 it reads 34, 41, 44, 51, 55, 57, …, 72.

**How to read it.**
- **The two-binge coupon survives inside the cone, at a discount.** M₂^cone(K) sits at M₁(K + 1) to M₁(K + 4) (for example M₂^cone(20) = 31, between M₁(22) and M₁(23)), where the unconstrained version gave M₁(K + 5). So stay-above shrinks 332's coupon. It doesn't kill it.
- **But inside the cone you can keep stitching.** Each extra binge adds a few long steps (from 34 to 72 at K = 25 as B goes from 1 to 20). The cone doesn't stop multi-binging. It **rations** it: L_cone/Emax sits at 0.77 for every K, which is exactly the share of long letters you need to pay for the gaps.
- **Your slack arithmetic is the rationing rule, and it's tight.** One H needs 1/0.1699 = 5.9 long steps of slack, and one S needs 2.44. The saddle optimum below has its slack at exactly 0.0000: the deepest long-step words ride the cone's edge.

**Record witnesses verified on the real map** (`raw/CTRL_verify_B32.txt`). For each record word at K = 10, 15, 20, 25 (both the L_cone and the B_cone record), I rebuilt r_W from the word and ran the true B₃,₂ map on X = r_W and on X′ = r_W + 2^max(Kb, 40), which is ≥ 2³² and has weight + 1. In every case:
- the letters equal the word;
- every prefix satisfies 3^U ≥ 2^Kb;
- **y_t ≥ X at every step**, checked directly on the integers.

All 8 are OK. Every r_W is already ≥ 2⁵⁰, so the witnesses are genuine members of the 2³² cone. The K = 25 long-step record has depth 94, **72 long steps in 20 binges**, a 236-bit seed of weight 25.

### The cone saddle (`raw/E1_saddle.txt`, `scripts/saddle358.py`, HEURISTIC)

**The coin model, built from scratch.** Every letter reads a uniformly random block of its width, independently. The expected number of words with h H's, s S's and l long letters (two kinds) at weight ≤ K is

  multinomial(h + s + l; h, s, l) · 2^l · P(Bin(h + 2s + 3l, ½) ≤ K).

Per unit of K, take log₂ of this and require it to be ≥ 0 (words exist), together with the cone condition 0.1699·l − h − 0.415·s ≥ 0. Then push l or the depth n = h + s + l as far as possible:

| quantity | pure single binge | **inside the cone** | measured at K = 25 |
|---|---|---|---|
| long steps per weight l/K | 1.9162 (K/l = **0.521857** = c_step, reproduced) | **4.2553 (K/l = 0.23500)** | 2.88 (finite-K lag, like Emax) |
| depth per weight n/K | — | **5.4399 (K/n = 0.18383)** | Build 316's saddle was 0.183828: **reproduced** |
| long share of the deepest words | 1 | 0.775 | 0.766–0.80 (L_cone/Emax) |
| L_cone / M₁ | 1 | **2.22** | 1.90–2.12, rising |
| optimum (h, s, l) per weight | (0, 0, 1.92) | (0.42, 0.72, 4.26), slack = 0.0000 | |

Two independent anchors match: c_step from 332 and the depth saddle from 316. That makes me trust the new number: **inside the cone, long steps grow like 4.26·K, not 1.92·K.** That is a steeper line, but it is still a line. The cone at weight K is a finite tree (PROVED in 316), so L_cone(K) and B_cone(K) are finite for every K. Their ratio to K is what the saddle pins.

---

## E2. B₅: the same tracker, floor cone and pure cone

**The engine.** `cone_binges358_b5.c` is the same tracker with B₅'s letters (5^U ≥ 2^Kb tested with an exact floor(U·log₂5) table, 16 limbs). It matches the independent Python tree for K ≤ 9 (0 mismatches). M₁ reproduces 332's B₅ M₁ (15, 25, 29 at K = 6, 8, 10).

**The pure cone** (`raw/E2_B5_cone_K11.txt`, `raw/E2_B5_cone_K13.txt`):

| K | M₁ (one binge) | **L_cone** | **B_cone** | Emax | L_cone/M₁ | nodes ≤ K |
|---|---|---|---|---|---|---|
| 3 | 4 | 4 | 1 | 5 | 1.0 | 10 |
| 4 | 12 | **59** | **19** | 77 | 4.9 | 164 |
| 6 | 15 | 77 | 25 | 101 | 5.1 | 8,919 |
| 8 | 25 | 121 | 33 | 159 | 4.8 | 714,435 |
| 10 | 29 | 152 | 42 | 200 | 5.2 | 68,650,888 |
| 11 | 34 | 174 | 49 | 230 | 5.1 | 700,703,175 |
| 12 | 37 | 211 | 55 | 278 | 5.7 | 7,293,606,341 |
| **13** | **42** | **229** | **62** | **302** | **5.5** | **77,105,265,259** |

The K = 13 run took 990 s on 3 threads with 0 depth-capped nodes. Brief asked for K ≤ 16. The tree grows ×10.6 per weight level, so K = 16 would be about 10¹⁴ nodes (months on 3 cores), and I stopped at 13.

Coin-model saddle for B₅'s pure cone: **l/K = 28.39 (K/l = 0.0352)** against 4.544 for one binge (c_step = 0.220056, reproduced), **a ratio of 6.25**. Measured: 4.8 to 5.7 and climbing. The depth saddle is n/K = 37.5. Measured: Emax/K = 23 at K = 13, the same finite-K lag as on B₃,₂.

Record witnesses at K = 4, 8, 13 (both kinds) re-run on the real B₅ map, with X′ = r_W + 2^max(Kb, 40) ≥ 2³²: 6/6 OK (`raw/CTRL_verify_B5.txt`). The K = 13 long-step record has depth 302, **229 long steps in 55 binges**, on a 483-bit seed of weight 13.

**The floor-10 cone** (`raw/CTRL.txt` C5, exact rational products of the worst-case ratios 51/40, 53/40 and 1/2): at weight 3 the tree already hits the depth cap of 120 (word lLLH repeated: the 37-cycle), and at weights 4 and 5 there are 20 and 307 capped nodes (the 31- and 61-cycles appear too). **L_cone = B_cone = ∞ from weight 3 on.** That's the brief's lethal control, and it fires two weight levels earlier than expected, because 37 = 100101₂ has weight 3.

**Why B₅'s pure cone is so much deeper than B₃,₂'s.** It comes down to how fast a cycle leaks inside the pure cone:

| cycle | lap | pure-cone lap slack | floor-10 lap slack |
|---|---|---|---|
| B₅ 31 | L L L′ H | **−0.0342** | +0.107 |
| B₅ 37 | L′ L L H | **−0.0342** | +0.107 |
| B₅ 61 | L′ L′ L′ H | **−0.0342** | +0.218 |
| 5x+1: 13, 17 | 3 odd steps, 7 halvings | −0.0342 | |
| B₃,₂ {7, 9} | L′ S | **−0.2451** | |
| B₃,₂ {1} | S | **−0.4150** | |

A positive cycle can never be a pure-cone path: its constants carry the missing 0.034 bits each lap (PROVED: true lap ratio = 1 and C > 0). But on B₅ the leak is so small that a word which banks 1.6 bits with five long steps (LllLL) can then **shadow a cycle lap after lap**, up to about 1.6/0.034 ≈ 47 laps before the slack itself runs out. The weight-4 record does exactly that: `LllLL` followed by 18 laps of `HlLL` (the 37-cycle read from a different start), 59 long steps in 19 binges, until the seed's residue peels off the cycle.

B₃,₂'s cycles leak 7 to 12 times faster, so shadowing them pays almost nothing, and its long-step records look irregular instead of periodic. Your slack-budget picture is right, and B₅ shows its weak spot: **the budget only bites if every cycle leaks hard.** B₅'s slow leak is what lets it have positive cycles in the first place.

---

## Controls (`raw/CTRL*.txt`)

| control | result |
|---|---|
| Node-for-node identity with Build 328 (K = 20, 25) and 319's M(K) | identical |
| Independent Python tree vs the C tracker: B₃,₂ K ≤ 13, B₅ K ≤ 9 | 0 mismatches in nodes, M₁, L_cone, B_cone |
| Record witnesses on the real B₅ map, K = 4, 8, 13 | 6/6 OK |
| Unconstrained engine at B = 2 vs Build 332's M₂ table | identical, line by line |
| Record witnesses on the real map, K = 10, 15, 20, 25 (B₃,₂) | 8/8 OK: true letters, pure cone, y_t ≥ X, also for X′ ≥ 2³² |
| **{7, 9} basin drain**, X = 7 + 2^N | about N/2 binges at weight 4, below X from step 2; unbounded unconstrained |
| **B₅ cycles 31, 37, 61** | infinite floor-10 cone paths from weight 3; never pure-cone paths (lap −0.034) |
| **5x+1 cycles 13, 17** | true lap ratio 1, pure-cone lap −0.034: same anatomy as B₅'s cycles |
| **Negative ghosts −5, −9** | L and L′ fixed points, residue weight ≈ bits (29 of 30, 239 of 240): infinite weight, never in a capped tree |
| **Build 292's slow seed 16151** (weight 10) | one binge of 5 long steps, then leaves the pure cone and drops below itself at step 6 |
| `blindspot_harness.py --selftest` | **SELFTEST PASSED** |

---

## Status ledger and Audit 269 placement

| Finding | Tag | Bucket |
|---|---|---|
| 332's two-binge witnesses fall below X at step 2 (K = 14, 18, 20) or dip by 1.7 bits (K = 16); the gap holds Y at 1 for only 2 S letters | PROVED (exact trace) | A |
| Unconstrained M_B(K) grows with B at every K; the {7, 9}/{1} drain gives about N/2 binges at weight 4 | PROVED (drain) + COMPUTER-ASSISTED | A / D |
| Inside the 2³² cone: L_cone, B_cone, M_B^cone for K ≤ 25, exhaustive (26.7·10⁹ nodes) | COMPUTER-ASSISTED | D |
| L_cone(25) = 72 vs M₁(25) = 34; B_cone(25) = 20; record witnesses real-map verified | COMPUTER-ASSISTED | D |
| M₂^cone(K) ≈ M₁(K + 1…4), against M₁(K + 5) unconstrained: stay-above shrinks 332's coupon | MEASURED | C |
| Cone long-step saddle 4.2553 per weight (K/l = 0.2350), ×2.22 over one binge; depth saddle reproduces 316's 0.18383 | HEURISTIC (coin model) + MEASURED agreement | B |
| Cone words carry a fixed 0.77 long share; the optimum rides the cone edge (slack 0) | MEASURED + HEURISTIC | C |
| B₅ pure cone to K = 13 (77·10⁹ nodes): L_cone(13) = 229, B_cone(13) = 62, ×5.5 over one binge; cycle shadowing gives 59 long steps at weight 4 | COMPUTER-ASSISTED + PROVED (lap slack) | D / A |
| B₅ cone long-step saddle 28.39 per weight, ×6.25 over one binge | HEURISTIC | B |
| B₅ floor-10 cone infinite from weight 3 (cycle 37) | COMPUTER-ASSISTED | control |
| Whether L_cone(K)/K really tends to 4.2553 | OPEN | — |
| **Empty cell** | — | **Still empty.** Multi-binging inside the cone is linear in K; nothing here builds an infinite cone path |

## Standing benchmarks after Build 358

- B₃,₂ pure cone to K = 25, now decomposed: **L_cone(25) = 72, B_cone(25) = 20**, against M₁(25) = 34 and Emax(25) = 94.
- Every y₀ ≥ 10 of weight ≤ 27 drops within 101 returns (328, unchanged). Inside that window at most 72 long steps and 20 binges can happen at weight ≤ 25.
- New saddle constant: **c_long^cone = K/l = 0.2350** (B₃,₂), next to c_step = 0.521857 and the depth saddle 0.18383. B₅: 0.0352.
- B₅ pure cone exhausted to K = 13: 77,105,265,259 nodes, Emax(13) = 302, L_cone(13) = 229, B_cone(13) = 62 (**new**).

## Where this leaves the runaway question

Your "energy" picture holds up, with one twist. Every gap letter really does burn slack, and the cone really does make you pre-pay with long steps: about 6 for an H and about 2.4 for an S. What I didn't expect is that this rationing still **rewards** stitching. Inside the cone, the best words aren't single binges. They are long chains of medium binges glued with short steps, and they carry twice as many long steps per bit as any pure binge. The reason is the same as in 332: a gap re-aims the orbit onto a cheap residue. In the cone you just have to pay for each re-aim up front.

What stops it compounding is that the payment is **proportional**. Each binge has to earn its own gaps, so the long steps add up linearly in the weight, at 4.26 per bit at most. No loop can spend slack it hasn't banked.

The only way to beat a linear budget is a loop that costs nothing: a cycle with zero leak. B₃,₂'s only loops leak 0.245 and 0.415 bits per lap. B₅'s leak 0.034, and B₅ has positive cycles. So the next sharp question is the one this build points at: **how small can the per-lap leak of any closed letter loop be on B₃,₂?** A positive cycle needs exactly zero.
