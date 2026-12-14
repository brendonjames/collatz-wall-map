# Build 313: Run count R = 3 is closed. Every counterexample 2ⁿ ∈ 𝒞₃ with n > 8 has at least 4 runs of 1-trits

Folder: `runthree313/`. Scripts in `scripts/`, outputs in `raw/`.

Synced from disk before starting:
- `carrydeficit302/build302.md` and `raw/E1.txt`: the run identity, the 30 open R = 3 leaves, and the (193, 257) ping-pong;
- `closure297/` and `cosetsieve311/`: the coset lens and Build 311's cyclotomic prime catalog `raw/P0_catalog.json`, used as is;
- `carrymix312/build312.md`.

Build 311 deferred its R work on purpose, so there was no R progress to carry over.

## The short version

1. **R = 3 is CLOSED (COMPUTER-ASSISTED + one PROVED ray kill).** No 2ⁿ ∈ 𝒞₃ with n > 8 has exactly 3 runs of 1-trits. With R ≤ 2 already closed in Build 302, **runs₁(2ⁿ) ≥ 4 for every counterexample**.
   - The whole proof tree is **31 nodes deep to trit 10, plus one 432-residue fold**. It took 197 seconds.
   - Build 302 spent 33 minutes on one shard and still left 30 leaves open.
2. **Your diagnosis of the two leaf families was exactly right.**
   - `111001 0^g` is the one-pair n = 8 ghost. The (193, 257) ping-pong kills the whole subtree under `1110010` at once, for every n > 8.
   - `111 0^14` really does split from n = 8 at the 3⁵ trit: n ≡ 332 (mod 486), not 8. With only primes whose 2-clock carries at most 3⁴, it survives as a perfect ghost: 1,724 survivors of the form (x, x, 5, 6), which is a zero pair plus the n = 8 relation's 3⁵ and 3⁶. **The moment a prime with 3⁵ in its 2-clock joins, it dies.** With 530713 (3⁶) it dies at the first stage.
3. **All 30 of Build 302's open leaves are settled:**
   - 20 die to the coset lens at the first stage, L = 72;
   - 9 sit in the PROVED ping-pong subtree;
   - 1 (`1^17`) is covered by the all-ones fold.
4. **The all-ones ray b₁ = j (P0.2) folds onto j mod 432 and is dead on all 432 residues.** For j ≥ 19, the lens sees j only through 3ʲ mod G, because n + 1 = 3^(j−1)·(odd) makes n's class mod 2·3^(v₃) independent of j.
5. **Checks:**
   - an independent verifier written from scratch agrees;
   - the tree closes again with the fold pushed to depth 14;
   - the R = 2 tree keeps n = 8 alive all the way down to where it becomes a small number;
   - the planted R = 3 controls stay alive at every level, usually as the only survivor.
6. **Base-5 control (E2):** R = 1, 2 and 3 are all closed for 2^(n+2) + 1 = Σ ±5^(e).
7. **R = 4 is still OPEN.** The probe killed 28 nodes through depth 7, then stalled at depth 8 past the 20-minute budget.

**Standing benchmarks after 313** (counterexamples 2ⁿ ∈ 𝒞₃, n > 8):

| Axis | Before | After 313 |
|---|---|---|
| run count R | ≥ 3 (302) | **≥ 4** |
| weight | ≥ 16 (311) | unchanged |
| co-weight | ≤ D − 8 (311) | unchanged |
| A_Q | ≥ 13 (290) | unchanged |

---

## The equation and what the lens sees

With R runs of 1-trits, and the first run starting at trit 0:

  **2ⁿ⁺¹ + 1 = 3^(e₁) − 3^(e₂) + 3^(e₃) − 3^(e₄) + 3^(e₅)**, with 1 ≤ e₁ < e₂ < e₃ < e₄ < e₅, for R = 3.

The eᵢ are the run boundaries: a run of 1s from a to b contributes (3^b − 3^a)/2.

**The tree.** A node is the bottom trits 0..k of 2ⁿ.
- It fixes every boundary ≤ k, with its sign.
- It pins n mod 2·3^k exactly, because 2ⁿ mod 3^(k+1) is known and 2 generates the units mod 3^(k+1).
- It leaves f free boundaries above k.

**The coset lens on one node.** Take a prime G whose 3-clock d divides L.
- The free exponents matter only mod d, so I enumerate them as residues mod L. That is a sound relaxation: any real solution has residues.
- n is known mod 2·3^k, so 2ⁿ⁺¹ is known up to the subgroup ⟨2^M⟩ with M = gcd(2·3^k, ord_G(2)).
- The node survives the prime only if the signed sum lands in that coset.

**The 2-adic lens.** Since n + 1 ≥ J, the sum must vanish mod 2^J, and 3 has period 2^(J−2) there.

**Three stages.** L = 72 with J = 5, full enumeration of the residue tuples. Then lift to 144 (J = 6), then to 432. All 41 primes of Build 311's catalog below 2⁵⁹ are used. Each prime's 3-clock and 2-clock are re-checked on load.

**Why the deep primes matter.** Each prime cuts the candidates by about (coset size)/G. For G = 282429005041 that factor is 10^−6.9, and for the d = 108 prime it is 10^−9.5, but only once n is pinned deeply enough mod 3. Together the primes cut by about 30 decades. A node with 4 free boundaries has only 72⁴ ≈ 10^7.4 tuples. So **generic tuples always die; only genuine ghosts can survive.** A ghost is a residue pattern that copies a true smaller relation (n = 0, 2 or 8) plus zero pairs. The 2-adic lens kills ghosts anchored at n₀ ≤ J − 2. That leaves n = 8, which dies in one of two ways:
- the node's 3-adic n-class splits from 8 at some trit δ, and a prime with 3^δ in its 2-clock sees the split; or
- the node is the exact n = 8 string `1110010…`, and the ping-pong kills it.

## P0. Premise checks

**P0.1 The ping-pong ray (`raw/E1_verify_KF10.txt`), PROVED.** The node `1110010` fixes (e₁, e₂, e₃) = (3, 5, 6) and leaves one pair free. That is exactly 2⁹(2^a − 1) = 3^y(3^c − 1). The chase:
- v₂(3^c − 1) = 9 forces v₂(c) = 7 exactly;
- 193 has 3-clock 16, so 193 divides 2^a − 1, and 96 divides a;
- 257 has 2-clock 16, so 257 divides 3^c − 1, and 256 divides c. That contradicts v₂(c) = 7.

The verifier re-derives all four orders and the v₂ law for every c ≤ 2000. A brute-force search over a, c ≤ 400 finds nothing. The engine agrees from the other side: with the prune switched off, this node is the only one whose survivors are a zero-pair ghost, (x, x) at every stage.

**P0.1 The leaf `111 0^14` (`raw/P0_mechanism_111_0_14.txt`).** 2ⁿ ≡ 13 mod 3¹⁷, so n ≡ 43664030 mod 2·3¹⁶. That is ≡ 8 (mod 162) but ≡ 332 (mod 486). The arithmetic in the brief is correct.

| primes allowed (3-depth of 2-clock) | stage survivors 72 / 144 / 432 | verdict |
|---|---|---|
| ≤ 3⁴ (35 primes) | 332 / 572 / 1724, all of shape (x, x, 5, 6) | ghost survives |
| ≤ 3⁵ (38 primes: adds 19441, 19927, 3958044610033) | 332 / 572 / **0** | dead at 432 |
| ≤ 3⁶ (adds 530713) | **0** at 72 | dead at the first stage |

That's the 3-adic split, caught by exactly the prime depth that sees it.

**P0.1 All 30 leaves (`raw/P0_leaves302.txt`):** 20 dead at stage 72, 9 in the ping-pong subtree, 1 all-ones (fold).

**P0.2 The all-ones ray.** A node 1^j 0 means v₃(2ⁿ⁺¹ + 1) = j, so n + 1 = 3^(j−1)·u with u odd. For every prime with v₃(2-clock) < j, n + 1 ≡ 3^(v₃) mod M whatever j is. The rest of the test depends on j only through 3^j mod G and mod 2^J, so it depends only on j mod 432. One run per residue covers every j past the fold depth. **All 432 residues die**, at fold depth 10 and again at 14. The brief's n ≡ 26 (mod 54) for j ≥ 5 is correct; it's the first rung of the same law.

## E1. The closure

The `scripts/runthree313.py` tree uses breadth-first search with four core workers. Rules for each node:
- more than 5 boundaries: impossible;
- exactly 5 boundaries ≤ k: 2ⁿ < 3^(k+1), so n is small and is ruled out by the census (no 2ⁿ ∈ 𝒞₃ with 8 < n ≤ 10¹¹, Build 306);
- prefix `1110010`: PROVED dead;
- all-ones: expand, and fold at the fold depth;
- everything else: run the lens.

At the fold depth, every live node's descendants are exactly the nodes B c^(p−k−1) (1−c) for p > k, and they are folded mod 432.

| Run | nodes | dead by the lens | ping-pong | all-ones expanded | fold residues alive | time |
|---|---|---|---|---|---|---|
| fold at depth 10 (`raw/E1_probe10.*`) | 31 | 14 | 1 | 11 | **0 / 432** | 197 s |
| fold at depth 14 (`raw/E1_R3_KF14.*`) | 39 | 18 | 1 | 15 | **0 / 432** | 198 s |
| independent verifier, depth 10 (`raw/E1_verify_KF10.txt`) | 100+ | 59 | 1 | 11 | **0 / 432** | 12 s plus the tree |
| cold re-run (stages 144 → 432, primes reversed, pow-path membership) | tree identical node for node through depth 10 | — | — | — | fold not finished: cut by an environment restart | — |

**The independent verifier (`scripts/verify_r3.py`)** shares nothing with the engine except the catalog file:
- it re-derives the n-class by brute-force discrete log, not by lifting;
- it tests each node by a meet-in-the-middle join on one coset prime;
- it then checks every candidate on every other prime with plain modular powers, lifting 72 → 144 → 432 in plain Python loops;
- it doesn't use the engine's shortcuts, and it tests nothing above depth 6, where the lens is too blunt.

It reaches the same verdict: every branch dead.

**Controls:**

| Control | Expected | Result |
|---|---|---|
| R = 2 tree (`raw/E1_R2_control.*`) | n = 8 must survive | the path 1110 → 11100 → 111001 stays alive until it becomes a small number (n = 8); everything else dies |
| R = 1 tree (`raw/E1_R1_base3.*`) | only n = 0, 2 | every branch is small-n or dead in the fold |
| planted 4087·2¹² (R = 3) | alive on its path | alive at levels 4–15, with 1–2 survivors (`raw/P0_planted.txt`) |
| planted 23549·2¹³ (R = 3) | alive on its path | alive at levels 4–17, a single survivor from level 6 on |
| planted 2423·2¹³ (R = 4) | alive | alive at levels 6–7, where the meet-in-the-middle path gives 12 survivors; stopped for time |
| ping-pong node without the prune | zero-pair ghost | survivors (x, x) at every stage |
| base 4 | infinite R = 1 family | not ported. The base-3 trit-0 pin and the 2-adic lens have no base-4 analogue, as Build 302 explained. I'm leaving this as a stated limit, not a run |

**Theorem R3 (COMPUTER-ASSISTED, with the n = 8 ray PROVED).** For n > 8, 2ⁿ ∈ 𝒞₃ forces at least 4 runs of 1-trits.

## E2. R = 4 and the base-5 control

**Base 5 (`scripts/r5engine.py`, `raw/E2_b5_R*.txt`).** {0,1} digits in base 5 with R runs give 2^(n+2) + 1 = Σ ±5^(e). Check at n = 0: 5 = 5¹. The port works the same way:
- n is pinned mod 4·5^k;
- the stages are 60 → 120 → 240;
- it uses 21 primes G < 2·10⁶ with 5-clock dividing 240, all found by trial division.

R = 1, 2 and 3 all close, with folds dead on all 240 residues. Base 5 needs no ping-pong: its only anchor, n = 0, dies to the 2-adic lens. That is the contrast worth seeing. Base 3 needs the hand argument only because its anchor 2⁸ is 2-adically deep (2⁹ | 513 − 1).

**R = 4 probe (`raw/E2_R4_probe.txt`).** Seven boundaries means up to 6 free. I added a meet-in-the-middle first stage for 5 free (tested on the planted R = 4 control). Nodes with 6 or more free boundaries are expanded without testing. Through depth 7: 28 nodes dead, 11 alive. Depth 8 had not finished after more than 20 minutes, so I stopped it. **OPEN.** I expect two things to be left over:
- the two-pair n = 8 ghost `1110010 …` with two free pairs, where a single ping-pong isn't enough;
- the families with at most one boundary inside the window, which need a fold in two parameters.

## Audit 269 placement

| Finding | Tag | Bucket |
|---|---|---|
| Coset lens on run nodes: generic tuples die, only anchored ghosts survive; 3-adic split depth δ is seen exactly by primes with 3^δ in their 2-clock | PROVED (mechanism) + COMPUTER-ASSISTED (demonstration) | A |
| One-pair n = 8 ray dead (193, 257) | PROVED | A |
| All-ones ray fold onto j mod 432 | PROVED (fold) + COMPUTER-ASSISTED (432 runs) | D |
| **R = 3 closed: runs₁(2ⁿ) ≥ 4 for n > 8** | COMPUTER-ASSISTED | D |
| Base-5 {0,1}: R ≤ 3 closed | COMPUTER-ASSISTED | D (control) |
| R = 4 | OPEN (probe) | — |
| Empty cell | still empty: unbounded R, like unbounded weight, is the aperiodic statement | — |

## Files

- `scripts/r3engine.py`: the lens engine (stages, cosets, the meet-in-the-middle path)
- `scripts/runthree313.py`: the tree and fold driver (`R KF KMAX TAG [c] [cold] [b5]`)
- `scripts/verify_r3.py`: the independent verifier
- `scripts/r5engine.py`: the base-5 port
- `scripts/leaves302.py`, `scripts/demo.py`, `scripts/plant.py`: P0 checks and controls
- `raw/`: every run listed above
