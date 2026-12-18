# Build 536: a sound pruning bound that really cuts (and the one string attached), the weight-25 incumbent 279, and the champions' root closed at weight 25

**Folder:** `halfk25stem_536/`. **Read-only deps:** `halfk24close_505/` (the exact engine `k24close505.c`, compiled into a temp dir, and H_max(24) = 275), `halfk24prune_493/` (the gain data and the root lists), `halfk23full_464/`, `halfk24_438/` (`look438.py`, the lookahead beam, run read-only), `halfsteer388/` (imported read-only by the beam), `reposync411/`, `harness294/`.

## Scripts

| script | what it does |
|---|---|
| `scripts/p0_536.py` | P0: exact integer-only half-tube tree to weight K, with two passes. Pass 1 takes the census and the post-top records P\*(w). Pass 2 scores two pruning bounds on every (node, s) pair and runs a mock record hunt |
| `scripts/e1_536.py` | E1: re-walks the beam's witnesses for weights 24, 25 and 26 in exact Fractions, and checks every prefix is a legal tree member |
| `scripts/verify536.py` | 15 checks, three lethal |

The beam is `halfk24_438/scripts/look438.py`, run unchanged with W = 32,768, pre-select 4W, to K = 26 (31 s). The engine is `halfk24close_505/scripts/k24close505.c`, compiled unchanged in `/tmp`.

## P0: a sound bound with bite (`raw/P0_bounds_K16.txt`)

**The bound, from scratch.** Take a node r with weight w and death step T(r). A child is r + 2^a with a ≤ T(r) − 1. Its death step is (its top bit) + 1 + (its post-top life). So

T(child) ≤ T(r) + P(child) ≤ T(r) + P\*(w+1),

where P\*(j) is the longest post-top life over the whole weight-j tree. Chain that down s levels:

**H(r, s) ≤ T(r) + P\*(w+1) + P\*(w+2) + … + P\*(w+s).**

That is PROVED: every step is an inequality about real tree members, and nothing is fitted. It uses the node's exact free path once, through T(r), and after that only per-weight records.

**The test (COMPUTER-ASSISTED, exact integer tree to K = 16).**
- The tree has 28,319,533 weight-16 integers.
- The Python tree matches the C engine on every row w = 1..16: ints, nodes and H.
- Every (node, s) pair was scored against the true deepest descendant.

| bound | (node, s) pairs | false prunes | mock record hunt at weight 16 (skip a subtree if its bound ≤ H_max(16) = 172) |
|---|---|---|---|
| **chain** T(r) + Σ P\*(j) | 15,937,680 | **0** | walks **2.35%** of the leaves |
| fitted (493 style: max gain seen in the weight-13 tree) | 15,937,668 | **286** | walks 0%, and is wrong: it hides a deeper leaf 208 times |

So the bound is sound, and at K = 16 it would let a record hunt skip **97.6%** of the leaves. The K = 12 run gives 1.3% walked, so it bites harder as K grows. That's the "yes, and" on 493's next-door idea: carrying the exact free-path death T(r) and adding only per-weight post-top records gives a bound that never lies and still cuts deep.

**The string attached (the honest edge).** The last term in the chain is P\*(K), the longest post-top life at the target weight itself. You only know it once the weight-K tree is finished.
- The fitted version, P\*(K) ≈ the largest seen so far, is unsound. P\*(w) runs 3, 6, 13, 21, 17, 28, 26, 25, **39**, 37, 38, 43, 48, **58**, 58, **73** for w = 1..16, so it jumps up without warning (25 → 39 at w = 9, 58 → 73 at w = 16).
- So the chain bound turns weight 25 into a two-sided problem. Bound the post-top life of a weight-25 integer, and the bound closes the hunt in about 3% of the work.

Post-top life is the run of the map k → (3k + e)/2 (e = k mod 2) on the top-bit state before a fatal 1 lands. An a-priori ceiling on that run, in terms of the size of k, is the missing lemma. It is OPEN, and it looks like it has the same flavour as everything else in this shop.

## E1: the weight-25 incumbent (`raw/E1_beam_W32768_K26.txt`, `raw/E1_witness_exact.txt`)

**L_inc(25) = 279**, at

`0 2 4 5 24 37 61 70 75 90 93 106 115 121 126 159 164 179 201 211 213 216 218 222 273`

That is the proved weight-24 champion with one bit added at 273.
- It was re-walked in exact Fractions to T = 279.
- Every prefix outlives its next bit, so it is a genuine member of the tree.
- The same beam reproduces the proved H_max(24) = 275 witness.
- It also gives L_inc(26) = 285, at `… 222 268 270`.

W = 32,768 found nothing better than 438's W = 16,384 at K = 25 and 26. The incumbent is stable under doubling the width (MEASURED).

## E2: the stem slice at weight 25 (`raw/E2_K25_stem.txt`, `raw/E2_K25_champroot.txt`, `raw/E2_stem_runlist.txt`)

**The stem.**
- All 672 weight-8 roots that start `0 2 4 5`: 671 from 493's lists, plus the champions' own root `0 2 4 5 24 37 61 70`.
- At K = 18 they hold 14.2% of the weight-18 integers.

**The capped run.**
- `k24close505 25 8 700 runlist`, with OMP_NUM_THREADS = 4. The engine checks its deadline only before starting a task, so the run ended at 716 s.
- **422 of the 672 stem roots** finished.
- Their TASK lines sum exactly to the weight-25 row: 50,190,734,470 integers.
- No depth abort. The 300-step five-limb state was never in danger, because the deepest walk was 252.
- The best of those 422 roots is **252** (`0 2 4 5 19 23 51 65 …`). The next best are 252, 244, 242 and 241.

**The champions' root, run on its own.** The engine's task order inside a run-only list isn't the list order: the sort it uses isn't stable. So the champions' root was not among the 422. It was run alone afterwards, uncapped, which took 23 s.
- Its whole weight-25 subtree is **470,511,601 integers**, with maximum **exactly 279**, at the beam witness.
- So within that root, 279 is the exact top: every one of its 470 million weight-25 descendants was walked (COMPUTER-ASSISTED).

**What this certifies.**
- **H_max(25) ≥ 279** (the witness; PROVED by exact walk).
- **The exact maximum over 9.09% of the weight-25 tree** (422 stem roots plus the champions' root, 50.66 billion of 557.4 billion integers) is **279**, with nothing in that slice beating the incumbent.
- The other 90.9% is OPEN.
  - At this build's rate, the remaining 250 stem roots take about 7 more minutes on 4 cores.
  - The full tree is about 2.6 hours, as 505 priced.

**Reading it (HEURISTIC).** At weight 24 the record was one lucky family: 40 of the 42 integers at T ≥ 250 came from the stem. At weight 25 the record is that same family plus one bit, and the stem's other 422 roots can't get within 27 steps of it. The record is a single lineage extending itself, not a population catching up.

## Verification

`python3 -I -B scripts/verify536.py` gives **15/15 PASS** (`raw/verify.txt`). It checks:
- the P0 file, and the Python tree against a fresh C engine run at K = 16, row by row;
- a fresh chain-bound rerun at K = 11;
- the exact witness walks, the stem-run accounting, and the champions' root at 279;
- the 252 slice maximum and the covered share.

Lethal controls:
- the fitted bound's 286 false prunes;
- the witness's top bit moved from 273 to 272 changes its T;
- the slice accounting: the TASK lines must add up to the weight-25 row exactly.

It also runs the harness selftest, the name scan and a .pyc check.

## Claim ledger

| claim | tag |
|---|---|
| H(r, s) ≤ T(r) + Σ_{j=w+1}^{w+s} P\*(j) | PROVED |
| 0 false prunes over 15.9M (node, s) pairs at K = 16; a record hunt walks 2.35% of leaves | COMPUTER-ASSISTED |
| fitted gain bounds are unsound (286 false prunes at K = 16) | COMPUTER-ASSISTED |
| using the chain bound at the frontier needs an a-priori cap on post-top life | OPEN |
| L_inc(25) = 279 (exact witness), L_inc(26) = 285 | PROVED (exact walk) |
| the champions' root at K = 25: max exactly 279 over 470,511,601 integers | COMPUTER-ASSISTED |
| 422 more stem roots at K = 25: max 252 | COMPUTER-ASSISTED |
| H_max(25) = 279 | OPEN (9.09% of the tree exhausted, all consistent) |
| the record is one lineage extending itself | HEURISTIC |
