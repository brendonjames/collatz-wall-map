# Build 493: the birth law is a one-line closure, local pruning can't be made sound, and 40.9% of weight 24 tops out at 275

**Folder:** `halfk24prune_493/`. **Read-only deps:** `halfk23full_464/` (engine `k23fast464.c`, the birth census), `halfk24_438/` (the lookahead beam and its weight-24 witness), `sparsehalf387/`, `halfsteer388/`, `reposync411/`, `harness294/`.

## Scripts

| script | what it does |
|---|---|
| `scripts/p0birth493.py` | P0: the closure lemma checked exactly on 600 chain points; 464's 860M-birth census checked against the chain; an independent exact tree to weight 11 that predicts every newborn's room before it is born |
| `scripts/post493.py` | E1: exact tree to weight K. It records post-top life, one-bit and s-bit gains, and tests a fitted remaining-bit bound for false prunes |
| `scripts/k24slice493.c` | E2: 464's `k23fast464.c` copied unchanged and run at K = 24, with the champions' stem task first and a 1000 s deadline |
| `scripts/verify493.py` | 14 checks, including lethal controls |

## Headlines

1. **The on-chain birth law is PROVED, and the proof is three lines.**
   - The chain {g_j} is closed under both letters.
   - Every walk starts at g₀ = 1/2.
   - A paid child is its parent's walk with one letter flipped at a chain state.

   So every newborn is on the chain, and the rule even says which room. An independent exact tree to weight 11 predicts all 174,774 paid children's rooms before computing them, with 0 mismatches. 464's 860,234,646 births to weight 19 are all on the chain.
2. **E1: no remaining-bit bound that only looks at (bits left, cell state) can be sound, and the fitted ones fail (COMPUTER-ASSISTED).**
   - From any cell state, letter 0 is always legal, so the state alone allows unbounded life.
   - What actually caps life is the exact k, and the life one more bit can buy keeps growing: the maximum post-top life is 3, 6, 13, 21, …, 43, 48 at weights 1…13.
   - A bound fitted on the weight-10 tree makes **51 false prunes** on the weight-13 tree.

   So the queue's fallback applies: run the exact engine on a priority slice.
3. **E2: the incumbent is 275, and nothing in 40.9% of weight 24 beats it (COMPUTER-ASSISTED).**
   - The beam witness `0 2 4 5 24 37 61 70 75 90 93 106 115 121 126 159 164 179 201 211 213 216 218 222` walks to exactly T = 275. It shares its first 20 bits with the 258 record and then swerves.
   - The exact engine finished 1,818 of 4,255 weight-8 root tasks in 1004 s of wall time, with the champions' stem first. That covers **76,015,797,634 of the 185,802,869,624 weight-24 integers (40.91%)**.
   - The covered maximum is **275, reached by exactly one integer: the beam witness itself.** The next best is 267.
   - So H_max(24) ≥ 275 is certain, and the stem subtree that holds both records is exhausted.

## P0. Why every birth sits on the greedy chain (PROVED)

**The cell.** The bottom is pinned at 0 and the top is x.
- Letter 0 sends x to min(3x, 1)/2.
- Letter 1 is legal only when 3x > 1, and sends x to (3x − 1)/2. Otherwise the walk dies.

The letter at step t is the parity of k_t, and k_(t+1) = (3k_t + letter)/2.

**The chain.** g₀ = 1/2. Write a_j = [3g_j > 1] and g_(j+1) = (3g_j − a_j)/2. That gives 1/2, 1/4, 3/8, 1/16, 3/32, 9/64, 27/128, 81/256, 243/512, 217/1024, …, and the digits a_j are the greedy word of 3/2 (464; see also 492).

**Closure lemma.** From g_j:

| | a_j = 1 (3g_j > 1) | a_j = 0 (3g_j ≤ 1) |
|---|---|---|
| letter 0 | min(3g_j, 1)/2 = 1/2 = **g₀** | 3g_j/2 = **g_(j+1)** |
| letter 1 | (3g_j − 1)/2 = **g_(j+1)** | **death** |

Each entry is one line of algebra from the definitions. `p0birth493.py` checks the table exactly for every j < 600.

**The birth law.**
- Induction on weight: every state that any integer's walk visits is a chain point.
  - **Base:** the walk of 1 starts at g₀, and the closure lemma keeps it on the chain.
  - **Step:** a paid child r + 2^m has the same walk as its parent r up to step m (adding 2^m does not touch any parity before step m). At step m its k is the parent's k_m + 3^m, which has the opposite parity. So the child applies the other letter to the parent's chain state g_j. By the lemma that lands on the chain or kills the child, and every later step stays on the chain. ∎
- **Which room.** If the child's letter is 0, it is born at g₀ when a_j = 1, and at g_(j+1) when a_j = 0. The second case happens exactly when step m was the parent's fatal step. If the child's letter is 1, it is born at g_(j+1) when a_j = 1, and dead when a_j = 0.
- **Lethal control.** The naive reading "a flipped 0 always resets to 1/2" is wrong at the parent's fatal step: from g₁ = 1/4, letter 0 gives 3/8 = g₂. The first version of the prediction script used the naive rule and got 4,811 mismatches at weight 9. With the fatal-step case it gets 0.

**Checks (`raw/P0_birthlaw.txt`).**
- Closure is exact for j ≤ 598. The g_j are all distinct, with denominator exactly 2^(j+1), which is 492's odd-numerator lemma in another coat.
- 464's census: 453 (weight, state) rows and 860,234,646 births at weights 2..19, **0 off-chain**, deepest room 47.
- An independent exact tree to weight 11 predicts the room of all 174,774 paid children, with 0 mismatches. Its room-by-room birth counts equal 464's census at every weight 2..11.

This promotes 464's "on-chain law" from COMPUTER-ASSISTED to PROVED, and promotes its mechanism from HEURISTIC to PROVED. One consequence: 464's renewal identity f_n = 1 + Σ a_i f_(n−1−i) is now a theorem for every n, not just n ≤ 60. Every state is a chain point, and from g₀ the first chain step where letter 1 kills is exactly where the count splits.

## E1. Could a pruning bound close weight 24? (`raw/E1_gain_K11.txt`, `raw/E1_gain_K13.txt`)

**The obstruction (PROVED).** Any bound U(s, x) that depends only on the number of bits left and the cell state must be infinite, because letter 0 is legal from every state and a run of zeros lives forever. The finite life of a real integer comes from its exact k, whose parities eventually produce a fatal 1. A sound bound has to look at k, and the only exact way to do that is to walk the integer, which is the enumeration itself.

**How big the gains get (COMPUTER-ASSISTED, exact tree to weight 13, 1.08M integers).**

| weight w | 1 | 3 | 5 | 7 | 9 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|
| H_max(w) | 4 | 22 | 47 | 74 | 96 | 117 | 127 | 134 |
| max post-top life | 3 | 13 | 17 | 26 | 39 | 38 | 43 | 48 |
| max one-bit gain | 6 | 21 | 26 | 25 | 37 | 42 | 43 | |

Over all nodes of that tree, the best gain from s more bits is 43, 56, 62, 69, 78, 89, 106, 109, 119, 126, 128, 130 for s = 1..12.

**The fitted bound fails.** Take U(s) = the largest s-bit gain seen in the weight-10 tree and apply it to every (node, s) of the weight-13 tree: **51 false prunes**. At weight 11 against weight 8 it is 58. The gains keep climbing with weight. For weight 24 itself, the 275 witness has a post-top life of 52, compared with 5 for the 258 record.

**Verdict.** A sound pruning bound is OPEN, and the route through local bounds is closed. Any sound bound has to carry the exact k of the node, which means doing the walk. The queue's own fallback applies.

## E2. The weight-24 slice (`raw/E2_K24_slice.txt`)

**Incumbent.** 438's lookahead beam (W = 16384, already on disk) has weight 24 at T = 275. `verify493.py` re-walks the witness in exact rationals: T = 275, and every prefix reaches past its next bit, so it is a legal tree member. The 258 record re-walks to 258. A wider W = 65536 beam was not rerun: at W = 16384 the beam took 267 s, and the exact slice below is the stronger use of the time.

**The slice.**
- The engine is 464's exact engine: 5-limb exact state, interval fast paths with exact fallbacks (2,311 leaf-level and 25,587 two-level, all resolved exactly).
- It ran at K = 24, split at weight 8, with the stem task `0 2 4 5 24 37 61 70` (shared by both records) first and a 1000 s start deadline.

| | covered | full tree (464) | share |
|---|---|---|---|
| weight-8 tasks | 1,818 | 4,255 | 42.7% |
| weight-23 integers | 25,338,693,129 | 61,934,488,325 | 40.9% |
| weight-24 integers | 76,015,797,634 | 185,802,869,624 | **40.91%** |
| weight-23 max | 258 (the record) | 258 | |
| weight-24 max | **275**, one integer (the beam witness) | ≥ 275 | |

The top of the weight-24 histogram in the covered part: 256 (3 integers), 257 (1), 259 (1), 260 (4), 262 (1), 267 (1), **275 (1)**. The record stands 8 steps clear of everything else covered.

**Reading it (HEURISTIC).** The 275 witness leaves the 258 record's path at bit 21: it takes 213, 216, 218, 222 where the record takes 215, 221, 252. It wins on post-top life (52 against 5), not on a high last bit. If H_max(24) is bigger than 275, the integer that does it sits in the other 59% of the tree. The covered histogram makes that look unlikely: a single outlier, with the runner-up at 267.

## Verification

`python3 -I -B scripts/verify493.py` gives **14/14 PASS** (`raw/verify.txt`). The checks:
- a byte-for-byte rerun of P0;
- closure;
- the 464 census;
- 0 room mismatches;
- room counts equal the census;
- the exact walks of both witnesses and the prefix legality of the 275 witness;
- the false-prune count;
- post-life growth;
- the slice's completion record, its maximum, and an exact re-walk of the slice's champion.

Lethal controls:
- dropping the cap pushes 1/2 off the chain;
- the naive room rule fails at a fatal step.

The harness selftest is in `raw/harness.txt` and the name scan in `raw/namescan.txt`.

## Claim ledger

| claim | tag |
|---|---|
| closure lemma; every state of every walk is a chain point; every newborn is on the chain, in the room the rule names | PROVED |
| 0 off-chain among 860,234,646 births (w ≤ 19); 0 room mismatches among 174,774 paid children (w ≤ 11) | COMPUTER-ASSISTED |
| 464's renewal identity holds for every n | PROVED (consequence of closure) |
| no bound in (bits left, cell state) alone can be sound | PROVED |
| fitted remaining-bit bounds make false prunes (51 at weight 13) | COMPUTER-ASSISTED |
| a sound pruning bound U(r, k) cheaper than walking | OPEN |
| H_max(24) ≥ 275 (exact witness) | COMPUTER-ASSISTED |
| over 40.91% of weight-24 integers (the champions' stem first), the max is 275, unique; runner-up 267 | COMPUTER-ASSISTED |
| H_max(24) = 275 over all N | OPEN (59% of the tree not run; about 25 more minutes on 4 cores) |

## Next doors

1. **Finish weight 24.** The run prints the SKIPPED tasks, and the remaining 2,437 tasks need about 25 minutes of wall time on 4 cores. Feed the file back as the priority list and it resumes exactly where it stopped.
2. **Prune on the exact k.** The closure lemma suggests one sound idea. Before descending into a node, walk its free path to its death T. Every descendant agrees with that path up to its first added bit, so descendants only gain through post-top life after a bit placed below T. Bounding that by the weight-(w+1) post-life record, carried up from the finished weight-23 data, is a sound recursive bound. Testing whether it cuts enough is the next build.
