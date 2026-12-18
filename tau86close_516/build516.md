# Build 516: Lock 5b and 5a. The m = 83..86 gap is closed. Every τ_m* for m = 1..86 now has its own certificate, so the last caveat in the Key 6.1 spec is gone. The transposition table you asked for made zero cuts, and that zero turns out to be a fact about the search tree, not a bug. With survival conditioning, the longest pre-seam zero run over all near-optimal survivors is 10, 10 and 12 (at slack 0, 1 and 2, depths 35..70)

Folder: `tau86close_516/` (`scripts/`, `raw/`, this file).

**Read-only deps used:** `freecap8_478/` (the certifier source, its m ≤ 82 certificates, its δ = 0 all-survivor table and unconditioned caps), `frontslice370/` (the incumbents, through 478's copy `raw/incumbents_frontslice370.txt`), `reposync411/` (name scan), `harness294/` (selftest). Nothing outside `tau86close_516/` was written. C binaries were compiled into `/tmp`, and Python ran as `python3 -I -B`.

| file | what it does |
|---|---|
| `scripts/freecap516.c` | The certifier. It's 478's `freecap478.c` with only the opening comment line re-worded. All four certificates in this build came from this binary. |
| `scripts/freecap516_tt.c` | The same certifier plus the mid-depth transposition table (512 MiB, keyed on depth d and image z mod 2^(3k−1), k = m − d). It's for measurement only, so no certificate depends on it. |
| `scripts/run_e2_516.py` | The E2 driver. It runs the all-survivor walker at K = τ_m* + δ for m = 35..70 and δ = 0, 1, 2. |
| `scripts/verify516.py` | Writes `raw/verify.txt`: **19/19 PASS**. |
| `raw/E1_cert_m83_85.txt`, `raw/E1_cert_m86.txt` | The certifier logs (UNSAT(83,51), SAT(85,52), UNSAT(86,52), SAT(86,53)), with the witnesses' full digit words. |
| `raw/E1_tt_measure.txt` | Transposition-table on/off runs. |
| `raw/E2_allsat_m35_70.txt` | All 108 survival-conditioned runs, each with its extremal word. |

---

## The machine, in one paragraph

This is the B₃,₂ relay tree from 449/478. A node at depth d carries an image z (the root is 0). Its coin c = (3 − z) mod 4 forces the next octal input digit to be t = c or t = c + 4, because only those keep z + t·9^d ≡ 3 mod 4, which is the free-step condition. The digit costs popcount(t), and the next image is step(z + t·9^d), where step(y) = (9y + 5)/8 if y ≡ 3 mod 8 and (9y + 9)/8 otherwise. τ_m* is the cheapest way to survive m steps. The certifier is a depth-first search with an admissible lookahead: an exact table of the cheapest k ≤ 5-step continuation, indexed by (z mod 2^(3k−1), d mod 2^(3k−4)). It prunes every node whose spent cost plus that lower bound already exceeds the budget K. If it says UNSAT(m, K), no path survives m steps for ≤ K. If it says SAT, it prints the path.

## 1. P0 and E1: the gap is closed (COMPUTER-ASSISTED, exact)

Your read of the monotonicity was exactly right. Take any depth-(m+1) survivor and chop off its last digit: what's left is a depth-m survivor that costs no more. So τ_m* never decreases in m, and four runs close all four depths:

| run | result | nodes | wall (4 threads) |
|---|---|---|---|
| UNSAT(83, 51) | no path: **τ_83 ≥ 52** | 80,634,506,542 | 679 s |
| SAT(85, 52) | path of weight 52 found: **τ_85 ≤ 52** | 71,273,885,661 | 492 s |
| UNSAT(86, 52) | no path: **τ_86 ≥ 53** | 137,407,617,228 | 1,082 s |
| SAT(86, 53) | path of weight 53 found: **τ_86 ≤ 53** | 8,404,668,353 | 55 s |

Chain them: 52 ≤ τ_83 ≤ τ_84 ≤ τ_85 ≤ 52, so **τ_83 = τ_84 = τ_85 = 52, and τ_86 = 53**. That's exactly frontslice370's 52, 52, 52, 53. With 478's certificates for m ≤ 82, **every τ_m* for m = 1..86 is now certified by its own exhaustive search, and it matches the incumbents on every row.** Key 6.1 carried the caveat "independently certified to m = 82 only", and that caveat can now be removed.

What `verify516.py` re-checks live, in exact big integers:
- Both SAT witnesses really are valid paths. Every digit obeys the coin rule, and the weights are 52 and 53.
- The 83- and 84-digit prefixes of the m = 85 witness are valid paths of weight ≤ 52. That's the monotonicity step done on the actual word, not just argued.
- A brute force over all 2^m paths for m = 1..16 reproduces the incumbents (2, 4, 4, 6, 6, 8, 8, 9, 10, 10, 11, 11, 12, 13, 14, 14).

One honest note on the cap: UNSAT(86, 52) took 18 minutes. That's over the 14-minute cap the queue set, but I let it run because it was the only certificate the gap was waiting on. m = 87, 88 weren't attempted inside this build (see the bottom).

## 2. The transposition table: zero cuts, and why (MEASURED + mechanism HEURISTIC)

I built the mid-depth table exactly as pitched (`freecap516_tt.c`). It's an open-addressed 2^26-slot table. The key is (d, z mod 2^(3k−1)), since that residue is all the rest of the search can see, and each slot stores the cheapest cost that reached it. A later visitor that arrives no cheaper is cut. That rule is sound for both UNSAT and SAT. It's lock-free, compare-and-swap per slot.

**It never fired.** UNSAT(67, 41) explores exactly 398,654,730 nodes with the table off, with it on for k = 6..21, and with it on for k = 2..40, and the table logs `tt_cuts 0` in every run (`raw/E1_tt_measure.txt`). I had first measured the same thing on 514's scratch copy of the engine while it ran, and the 516 copy reproduces it to the node.

Here's the mechanism as I read it. It's tagged HEURISTIC because it's an explanation, not a count.
- **Near the leaves (k ≤ 5)** the lookahead is *exact*. Any node there that survives pruning has a real completion inside budget. So on an UNSAT run no node with k ≤ 5 is ever expanded, and there's nothing to collide.
- **Mid-depth (k ≥ 6)** the key space is 2^(3k−1) residues. That's 2^17 at k = 6 and 2^62 at k = 21. The live frontier at that depth is a thin set of near-optimal paths, a few million at most. The residues are 3 bits per step of the input digits pushed through a 9/8 map, so two different live paths essentially never land on the same residue.
- Put loosely, the pruning is already so tight that every surviving node is "the only one of its kind". A hash table can only cut duplicates, and the search doesn't make any.

That closes off one engineering lever for good: further speed has to come from a sharper lower bound (a bigger exact k), not from memoising.

## 3. E2: pre-seam zero runs with survival conditioning (COMPUTER-ASSISTED, exact)

478's cap mode walked *every* node of total cost ≤ W, whether or not that node could ever reach a deep survivor. Here the question is sharper. Take every input word of cost ≤ τ_m* + δ that **actually survives all m steps**. How long can a run of zero digits get before a nonzero digit ends it (a pre-seam run)? The all-survivor walker uses the same exact k ≤ 5 lookahead. That lookahead prunes only nodes that provably can't reach depth m inside the budget, so the enumeration is complete.

All 108 runs (m = 35..70, δ = 0, 1, 2) took 279 s in total. The δ = 0 rows reproduce 478's table on every m = 35..64, matching both the solution count and the maximum.

| slack δ | max pre-seam run over all survivors, m = 35..70 | where it's reached |
|---|---|---|
| 0 | **10** | m = 58, 59 (the run starts at depth 43) |
| 1 | **10** | m = 54..60 |
| 2 | **12** | m = 68, 69, 70 (the run starts at depth 32) |

A few things come out of the table (all in `raw/E2_allsat_m35_70.txt`):

- **Survival conditioning bites.** At budget 46, 478's unconditioned cap had a pre-seam run of **16**. Among words that actually survive to depth 70 at that same budget (δ = 2), the longest is **12**. So 4 zero digits of "free coasting" only exist on paths that die before depth 70.
- **The cap doesn't grow with depth.** Going from m = 35 to 70, the worst run moves 7 → 10 → 12 while the depth doubles. It jumps when a new champion family takes over (the run starting at depth 27, then 43, then 32), and it doesn't climb steadily.
- **The champion families are few and reused.** At δ = 0 almost every row's extremal word is the same prefix, `3 3 3 0 4 6 0 0 2 0 2 …`, carrying a 7-zero run from depth 27. The longer runs at depth 43 come from the `7 2 0 7 1 0 3 …` family. The δ = 2 record of 12 belongs to the 3-3-3 family again, with the run moved up to depth 32.
- **How many survivors there are near the optimum.** At δ = 2 it's 14 to 928 words per depth. The near-optimal set is tiny, which is why this exhaustive count is cheap.

Read loosely: once you demand that a path keeps surviving, it can't afford a long stretch of zero digits (free inputs) in the middle. A zero run lets the image drift, and the drift has to be paid back later with expensive digits, so the cheap survivors just don't do it.

## 4. Lethal controls

- Flip one bit of one digit of the m = 86 witness, and the coin rule breaks at that depth. The witness check is genuinely sensitive.
- **B32P**, the ghost relay (9y + 5)/8 and (9y − 7)/8. The B32 witness isn't a valid B32P path. Worse, brute-force τ_m on B32P is **2, 3, 3, 3, …** and stalls at 3 for every m = 2..12, because the ghost's fixed point lets a path coast for free forever. A certifier that couldn't tell these apart would be useless, and this one does: the B32 numbers climb 2, 4, 4, 6, … while the ghost's freeze.
- The log at (86, 52) records `found no`, so a doctored SAT claim there would fail the verifier.

## 5. Claims

| claim | tag |
|---|---|
| τ_m* is non-decreasing in m (a prefix of a survivor is a survivor and costs no more) | PROVED |
| τ_83 = τ_84 = τ_85 = 52 and τ_86 = 53, by UNSAT(83,51), SAT(85,52), UNSAT(86,52), SAT(86,53) | COMPUTER-ASSISTED |
| every τ_m*, m = 1..86, independently certified (478 for m ≤ 82, this build for 83..86) | COMPUTER-ASSISTED |
| transposition table on (d, z mod 2^(3k−1)) makes 0 cuts; the node count on UNSAT(67,41) is unchanged | MEASURED |
| why: an exact horizon leaves no live k ≤ 5 nodes on UNSAT, and mid-depth live paths never share a residue | HEURISTIC |
| survival-conditioned max pre-seam zero run over m = 35..70: 10 / 10 / 12 for δ = 0 / 1 / 2 | COMPUTER-ASSISTED |
| survival conditioning cuts the budget-46 cap from 16 to 12 | COMPUTER-ASSISTED |
| B32P: τ_m stalls at 3, and the B32 witness is invalid there | COMPUTER-ASSISTED |

## 6. What's next

- **m = 87, 88.** τ_87 ≥ τ_86 = 53 is already free from monotonicity, so m = 87 needs only one SAT(87, 53) witness if 53 is the truth. If it isn't, it needs UNSAT(87, 53), which is about 20+ minutes on this engine. m = 88 is the same story one rung up. Either way it fits a dedicated session easily.
- **A sharper lookahead is the real lever.** The k = 6 coarse table from 478 helps a little. A full exact k = 7 table would be 2^20 × 2^17 bytes, far too big, but a phase-folded version (min over the phase) at 2^20 × 2^10 would fit in 1 GiB.
- **The pre-seam cap as a lemma.** The data say a near-optimal survivor's pre-seam run stays ≤ 12 through m = 70. The natural sentence to try proving is "a zero run of length ℓ costs at least c·ℓ − C extra weight before depth m". E2's extremal words are the test bed for it.
