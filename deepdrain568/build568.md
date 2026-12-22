# Build 568: the drain tree pushed to depth 38

**Short version: the whole pre-seam digit tree of B₃,₂ is now walked to depth 38. That is 2^39 − 1 nodes, every one of them, cut into 64 independent prefix chunks that each wrote their own checkpoint. B32P went to depth 37 the same way. Every number below is an exact integer count. The cross-checks all land. Depth d holds exactly 2^d nodes. Every row up to d = 36 equals the 553 exhaustive counts. R_max(37) = 17 and R_max(38) = 19 match the octalwedge554 table. N_eff(16) equals the bootstrap556 trajectory value. Then the payoff. On B₃,₂ both two-scalar conditions of 557/558 hold at every depth 16..38: (H1′) C_2 at tilt ρ² stays at or below 1/75, and (H2′) Ω_2 stays under its allowance by a factor of about a thousand. The mod-32 profile also stays inside the δ₂* radius at both tilts, ρ = 4/7 and ρ = 11/19, at all 23 depths. The total-variation distance falls to 0.005 at d = 38, against 0.0754 allowed. And B32P fails (H1′) at every one of its 22 depths, as a trap machine should.**

No 6/7 claim. These are finite-depth facts. They feed the two-scalar programme but don't close it. Verifier: **all PASS, 0 FAIL** (`raw/verify.txt`).

Folder: `deepdrain568/`. Read-only deps: `drainbridge553/` (tree553.c and counts_*.txt.gz), `octalwedge554/` (the R_max table), `bootstrap556/` (traj.json, C*), `agebound558/` (the conditions), `injectionbound514/` (the δ* certificate method), `reposync411/`, `harness294/`. Nothing outside this folder was written. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, C was compiled and run only inside `/tmp/b568_w`, and nothing was committed.

| file | what it does |
|---|---|
| `scripts/tree568.c` | The 553 tree walker pushed to DMAX 38. It splits the walk into 64 depth-6 prefix chunks (mode `run` writes one checkpoint binary per chunk and stops starting chunks at a deadline; mode `merge` adds them up). Adds the mod-32 histogram. |
| `scripts/chunksum568.py` | Turns each chunk checkpoint into a small text summary in `raw/chunks/`. |
| `scripts/p568.py` | Exact analysis: sanity, Z_d, R_max, the δ₂* certificate, (H1′), (H2′). Writes `raw/A.txt`, `raw/A.json`. |
| `scripts/verify568.py` | Fresh-code verifier, writes `raw/verify.txt`. |
| `raw/tree_B32_D38.txt.gz` | Merged exact tables for B₃,₂ to depth 38: counts `C d r S n`, paid counts `I d r S n`, mod-32 histogram `H d u S n`, smallest image per (d, r), largest image per d. |
| `raw/tree_B32P_D37.txt.gz` | The same for B32P to depth 37. |
| `raw/chunks/` | 128 per-chunk checkpoint summaries (64 per machine). |

---

## A1. How the tree got to 38 without melting (COMPUTER-ASSISTED)

The tree is the same one as in 553. A node carries an image z, starting from 0. The coin is c = (3 − z) mod 4. The two children take digit t = c or t = c + 4, pay popcount(t), and move to step(z + t·9^d). A node is *paid* when its last digit is not 0. Its free run r(z) counts how many steps in a row z stays at 3 mod 4.

Three things had to change to get from 36 to 38:

1. **Images outgrow 128 bits.** 9^38 is just under 2^121, so images fit in a u128, but the free-run walk multiplies by 9/8 per step and can overflow. Each step eats 3 low bits of information. So wrapped u128 arithmetic stays exact for the mod-4 test for the first 40 steps (128 − 3·40 = 8 bits of slack). Any node that survives 40 steps is redone with an exact 3-limb routine. On B₃,₂ that never fired (slow = 0). On B32P it fired 37 times.
2. **Cost sums can reach 3·38 = 114**, so the cost axis grew to 120 slots.
3. **Chunking.** The 64 depth-6 prefixes are independent subtrees. Each chunk is one thread and 2^33 nodes on B₃,₂. It ran in 120–160 s, and the whole tree finished in about 35 minutes on 4 cores. Every chunk wrote a checkpoint binary the moment it finished. A crash would have cost one chunk, not the run.

## A2. The cross-checks (COMPUTER-ASSISTED)

- Depth d holds exactly 2^d nodes for every d = 0..38 (B₃,₂) and 0..37 (B32P), in both the count table and the histogram.
- Every (d, r, S) row with d ≤ 36 equals the 553 exhaustive counts, for both machines, with no differences.
- The verifier re-walks both trees to depth 15 in plain Python big integers. It gets the same counts, paid counts, histogram and smallest images as the C tables.
- The smallest stored image of every deep class (d ≥ D − 1, r ≥ 8) has exactly that free run when walked in exact arithmetic.
- **R_max on B₃,₂** (the largest free run of any paid node): 19 at d = 36, **17 at d = 37, 19 at d = 38**. That is exactly what octalwedge554 tabulated. The dip at 37 is real: no paid node at depth 37 reaches a run of 18.
- N_eff(16) at ρ = 4/7 from this tree equals the bootstrap556 trajectory value as an exact Fraction.

## A3. Z_d and where the cheap paths live (COMPUTER-ASSISTED)

| machine | d | cheapest S | Z_d(16/49) | R_max |
|---|---|---|---|---|
| B₃,₂ | 36 | 26 | 6.25e−11 | 19 |
| B₃,₂ | 37 | 26 | 3.68e−11 | 17 |
| B₃,₂ | 38 | 27 | 2.15e−11 | 19 |
| B32P | 35 | 3 | 5.65e−2 | 17 |
| B32P | 36 | 3 | 5.63e−2 | 17 |
| B32P | 37 | 3 | 6.00e−2 | 18 |

This is the picture in one table. On B₃,₂ the cheapest path creeps up in cost (26, 26, 27), and the partition function drains geometrically: each of the last two levels multiplies Z by about 0.59. On B32P the cheapest path is stuck at cost 3 forever. That's the ghost corridor: a path that pays almost nothing and never leaves. Z doesn't drain at all. Same tree shape, same digits, one sign flipped in the step, and the drain plug is gone.

## A4. The mod-32 profile and the δ₂* radius (COMPUTER-ASSISTED, exact Fractions)

The certificate is the 514 recipe with k = 2 cells. Sort the 32 residues of z mod 32 into 8 bins by their two-step weight. Measure how far the tree's actual weighted mass per bin sits from uniform (total variation, the worse of the ρ and ρ² tilts). If that distance is inside the radius where the cell inequality survives, the profile is certified.

On B₃,₂ the certificate holds at **23/23 depths at ρ = 4/7 and 23/23 at ρ = 11/19**. The distance by depth at ρ = 4/7:

16: 0.046, 20: 0.044, 24: 0.044, 28: 0.011, 32: 0.020, 35: 0.008, 36: 0.007, 37: 0.007, **38: 0.005**

The allowed radius is 0.0754 at ρ = 4/7 and 0.0825 at ρ = 11/19. So by d = 38 we sit at about one fifteenth of the allowance. The profile gets flatter with depth, not just "stays small". It is noisy, with bumps at 19–20 and 24–25, but the envelope falls.

On B32P the distance sits at 0.53–0.67 at every depth. That is nowhere near the radius, and the certificate fails at 0/22 depths. That is the right answer for a trap.

## A5. The two scalar conditions (COMPUTER-ASSISTED, exact Fractions)

**(H1′)** C_2 of the ρ²-tilted law on z mod 4 must be at most 1/75 ≈ 0.01333. B₃,₂ values:

| d | 16 | 20 | 21 | 24 | 28 | 32 | 36 | 37 | 38 |
|---|---|---|---|---|---|---|---|---|---|
| C_2 | 0.00483 | 0.00027 | 0.00946 | 0.00706 | 0.00043 | 0.00103 | 0.00013 | 0.00024 | 0.00016 |

The condition holds at **23/23** depths. The worst depth is d = 21 at 0.00946, about 71% of the ceiling. Since d = 26 nothing has come above 0.0018.

**(H2′)** Ω_2(d) = C_2·N_eff − 3 must stay under C*·N_eff(16)·(6/5)^(d−16) − 3. It holds at **23/23**. At the bottom Ω_2 is actually negative (−2.81, −1.76, −2.33 at d = 36, 37, 38) against allowances of 3,793, 4,552 and 5,463. N_eff itself is about 2.3·10^8 at d = 38 and still climbing by about 1.6× per level.

**B32P control:** (H1′) fails at all 22 depths, with C_2 between 0.65 and 1.30, that is 50 to 100 times the ceiling. (H2′) happens to hold at 16/22 depths, because B32P's N_eff is tiny, so (H2′) alone is not a discriminator. It is (H1′) that rejects the trap.

## Where it broke

Nothing broke inside the computation. The limit is conceptual. 38 is a finite depth, and both conditions are needed at *every* depth. The trend is good (flatter profile, a C_2 envelope falling, N_eff growing geometrically), but a trend is not a proof. The bumps at d = 21 and 24–25 show that C_2 is not monotone, so "it was small at 38" says nothing about 39 on its own.

## Honest tag table

| claim | status |
|---|---|
| exact tables of the B₃,₂ tree to d = 38 and the B32P tree to d = 37 | COMPUTER-ASSISTED (exact integer counts, 2^d sanity, 553 overlap, Python re-walk to 15) |
| R_max(37) = 17, R_max(38) = 19 on B₃,₂ | COMPUTER-ASSISTED (matches octalwedge554) |
| δ₂* profile certificate at ρ = 4/7 and 11/19, d = 16..38, B₃,₂ | COMPUTER-ASSISTED (exact Fractions) |
| (H1′) and (H2′) at d = 16..38 on B₃,₂ | COMPUTER-ASSISTED (exact Fractions) |
| B32P fails (H1′) and the profile certificate at every d = 16..37 | COMPUTER-ASSISTED (control rejected) |
| Z_d drains about ×0.59 per level on B₃,₂ | MEASURED |
| (H1′), (H2′) for all d | OPEN |
| 6/7 | not claimed |

## Next weld

The cheapest lever is the C_2 envelope at tilt ρ². If the bumps (d = 21, 24, 25) can be tied to a specific short free-run structure in the histogram, a per-residue bound might replace the depth-by-depth check. The mod-32 histograms in `raw/tree_*.txt.gz` are the raw material for that.
