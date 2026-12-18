# Build 449: Key 4.5. A second, independent certifier, written from scratch, confirms the input carry tax τ_m\* exactly for every m = 1..78, with all 78 witnesses re-run as positive integers. And along those witnesses the longest stretch of free (zero-cost) steps before the seam is never more than 8

Folder: `carrydebt449/` (`scripts/`, `raw/`, this file). The tree is the B₃,₂ relay tree of Builds 400/410/415: a depth-d node has image z (root 0), phase h = 9^d, coin c = (3 − z) mod 4, children t = c and c + 4 (t is the octal input digit), cost popcount(t), next image step(z + t·h). τ_m\* = s_min(m) is the least total cost S₂(y₀) of a positive input that survives m steps.

**Read-only deps used:** `frontslice370/raw/` (its s_min list, used only as incumbents to test against), `skewring410/raw/E2_relaytree_m30.txt` (m ≤ 30 regression), `key2audit400/` (definitions), `reposync411/`, `harness294/`. Nothing outside `carrydebt449/` was written.

| file | what it does |
|---|---|
| `scripts/bbtax449.c` | The certifier. Depth-first search with OpenMP over a depth-14 frontier, cheapest child first, 256-bit exact images, and my own lookahead tables. For each m it runs two searches: **UNSAT** at budget s − 1 (the whole tree is exhausted, nothing is found) and **SAT** at budget s (a witness is found and printed). |
| `scripts/e2_449.py` | P0 regression and E2 carry-debt anatomy. Writes `raw/E2.txt` and `raw/E2.json`. |
| `scripts/verify449.py` | `raw/verify.txt`. |

**Raw:** `E1_bb_m1_63.txt`, `E1_bb_m64plus.txt` (m = 64..78 certified; the m = 79 search was stopped by the 10-minute cap), `incumbents_frontslice370.txt`, `E2.txt/.json`, `verify.txt`, `harness.txt`, `namescan.txt`.

---

## The short version

1. **Monotone pruning is rigorous (PROVED).** Appending a digit adds its popcount, which is ≥ 0. So the running cost can only go up along a branch, and a prefix already at or over budget can be thrown away. That's the whole search principle.

2. **The lookahead, built from scratch (PROVED + checked).** The cheapest cost of the next k levels depends only on z mod 2^(3k−1) and on the depth d mod 2^(3k−4). The digits read 3 more low bits each level, and the phase 9^d repeats with period 2^(3k−4) at that precision. So a table of exact k-level minima, k ≤ 5, built by backward dynamic programming (32 MB at k = 5, 0.1 s to build), is an admissible bound. 400 random (z, d, k) checks against a brute-force recursion agree.

3. **Certified τ_m\* for m = 1..78, independently (COMPUTER-ASSISTED).**
   - It agrees with frontslice370 at **78/78** and with relaytree410 at **30/30**.
   - Every witness is re-run as a positive integer through m relay steps, and its binary weight equals s_min(m) (78/78).
   - Timing (UNSAT + SAT): m = 63 takes 3.5 s, m = 70 takes 13 s, m = 76–78 take 77–111 s each, mostly the UNSAT side at K = 47.
   - The m = 79 run (UNSAT at K = 49) didn't finish inside the cap, so this build's own horizon is **m = 78**. frontslice370's archive still holds alone for m = 79..86.

   | m | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 78 |
   |---|---|---|---|---|---|---|---|---|---|---|
   | τ_m\* | 26 | 27 | 31 | 33 | 36 | 39 | 41 | 44 | 46 | 48 |

4. **The UNSAT plateau has a meaning.** The UNSAT search at budget K uses the *same* number of nodes for every m with the same s_min. For example, 80,800,536 nodes for m = 58..61 at K = 38. That's because at budget K the entire tree dies before reaching depth m: every branch is over budget by then. So the UNSAT runs also certify 417's nilpotency radius from the other side: M(38) < 58, M(44) < 71, M(47) < 79 (consistent with 417's exact table).

5. **Carry debt along the extremal branches (MEASURED).** On the certified witnesses for m = 35..78:
   - The longest run of zero digits (zero-cost steps) before the seam is **at most 8**. Histogram of the per-witness maximum: 3 (×3), 5 (×7), 6 (×11), **7 (×22)**, 8 (×1).
   - About half of all digits are zero (50.8%), so the cheap branches spend most steps for free. But they're forced to pay within 8 steps every time.
   - The post-seam tail (trailing zero digits) averages 2.75 steps. That's 418's quarter-coin overrun again.

   Why ≤ 8 isn't a coincidence: a zero-digit run of length k at depth d means the image there coasts k free steps. 447's ladder says that needs an image of size ≥ m_k ≈ 2^(2k). Along a low-weight branch the image mod 2^(3(m−d)) is close to "random", so long free runs cost exponentially rare residues. The longest one, 8, sits at m = 72.

---

## E1 details

The certifier is deliberately different from frontslice370's design: different lookahead indexing (mine is indexed by depth mod 2^(3k−4) at fixed k ≤ 5 instead of 370's depth-indexed tables), different frontier depth, different arithmetic width, and no shared code. It agrees everywhere it reaches, so the archived s_min values for m ≤ 78 now have two independent proofs.

A note on my own mistake along the way: the first run used 3 limbs (192 bits), which is exact only up to m = 63, because each step needs 3 more valid low bits. I caught it when m = 71 overflowed an array, switched to 4 limbs (exact to m = 84), re-ran m = 1..63 (identical results) and then m = 64..78. The 3-limb output for m > 63 was deleted and nothing from it is used.

## Verifier (`raw/verify.txt`)

It checks: the 78/78 certification, the 30/30 regression, the 78 witnesses, the lookahead semantics (400 random brute-force checks), the raw logs, the zero-run bar, a lethal control, the harness and the name scan. The lethal control is a brute-force tree on B32P: there τ₁₂\* = 3, because the ghost 7 rides free on input 7 followed by zeros, while B₃,₂ climbs to τ₁₂\* = 11.

## Status ledger

| Statement | Tag |
|---|---|
| τ_m(branch) is non-decreasing down every branch; over-budget prefixes can be pruned | PROVED |
| k-level lookahead depends only on (z mod 2^(3k−1), d mod 2^(3k−4)) | PROVED + 400 checks |
| τ_m\* = s_min(m) for m = 1..78, independent of frontslice370 | COMPUTER-ASSISTED |
| m = 79..86 | frontslice370 only (this build's cap hit at m = 79) |
| Longest pre-seam zero-digit run on the extremal witnesses, m = 35..78, is ≤ 8 | MEASURED |
| Zero-cost runs on cheap branches are bounded by a constant for all m | OPEN (would follow from a proof of 447's 2-bits-per-step law) |

## What I'd weld next

1. **Deeper lookahead.** A k = 6 table (2^31 entries) doesn't fit, but a table on the 2 bits that decide the coin plus a coarser phase class might. That's where the UNSAT side spends its time.
2. **Prove the ≤ 8.** A zero run of length k needs a free class of F_k at that depth. Combining 447's bounded-switch floor with the residue's weight would give a hard cap on free stretches along any branch of weight s.
