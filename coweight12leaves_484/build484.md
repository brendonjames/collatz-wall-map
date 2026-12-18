# Build 484: Profile first, and the profile says no. Sharing side tables can't speed up the co-weight 12 leaves, because the tables cost 4.5 seconds out of a quarter of an hour. The 16-minute sweep finished zero leaves, and I'm pricing the job instead of claiming any

Folder: `coweight12leaves_484/` (`scripts/`, `raw/`, this file). The co-weight 12 leaf tree is the last piece of the global bound wt₃(2ⁿ) ≤ D − 13. 453 closed the tail (first zero j ≥ 23, 432/432 residues). The leaves are the nodes (j, [j]) for j = 1..22 and everything that branches below them.

**Read-only deps used:** `shadowray399/` (`one_co399`, `scoeng399`, the co-weight 11 tree log for regression), `axes324/` (`eng324`, imported through 399), `coweight12full_453/` (tail status), `reposync411/`, `harness294/`. `floors368/` was listed and not needed. 399's driver writes into its own `raw/` through its logger. I never call that logger: `leaves484.py` calls `node()` directly and writes only here.

| file | what it does |
|---|---|
| `scripts/leaves484.py` | SWEEP: top leaves on long-lived workers, so each worker's side-table cache is shared by all its leaves (399's TREE driver restarted a process per node). REG: one node, for regression. |
| `scripts/profile484.py` | Splits one leaf's cost into side tables vs. the per-class base search. |
| `scripts/price484.py` | Counts the n-classes every top leaf has to scan, at co-weight 11 and 12. |
| `scripts/verify484.py` | `raw/verify.txt` (5/5). |

---

## P0: regression (COMPUTER-ASSISTED)

I re-ran 399's co-weight 11 leaf (4, [4]) on the same engine through the new driver. It came out **dead, base 2,062, every row killed by 6481**, identical to 399's archived line. It took 1,186 s here, against 399's 702 s, because it was sharing the machine with the sweep. I skipped the second regression leaf, (1, [1]) at co-weight 11 (24 minutes in 399). I also skipped the planted c ≠ 1 leaf controls: each one is a full leaf run at co-weight 12, and the profile below shows that's 25+ minutes apiece.

## The profile kills the "shared side tables" idea (MEASURED)

One co-weight 12 top leaf, (22, [22]), single process:

| piece | size | time |
|---|---|---|
| n-classes to scan | 64 (the same for **every** leaf j = 1..22, and at co-weight 11 too) | — |
| side table A: 6-multisets of 48 exponents | 22,957,480 | 4.2 s |
| side table B: 5-multisets | 2,598,960 | 0.3 s |
| base search, per class (48 top residues × 2.6 M binary searches into 23 M) | — | **11.3 s** |
| base search, whole leaf | — | **≈ 724 s** |

So the side tables are **under 1%** of a leaf. 399's driver did throw them away after every node, but that was never what made it slow. The wall is the base search: 64 classes × 48 × 2.6·10⁶ lookups. It does a fresh lookup per class because each n-class shifts the target by a different non-additive amount (the 2ⁿ term reduced mod every base prime).

For calibration, co-weight 11 on the same machine runs 7.6 s per class (489 s of search per leaf). 399's co-weight 11 leaves took 1,000–1,200 s in total. Scaling by 11.3/7.6 = 1.49 puts a **co-weight 12 top leaf at about 25–30 single-core minutes**.

## E1: the 16-minute sweep (CAP, no claim)

Three long-lived workers ran the leaves j = 22, 21, …, 4 (about 2.9 GB each), alongside the regression job. **At the 960 s deadline, 0 leaves had finished.** That fits the profile: one leaf is longer than the whole window. Nothing is certified and nothing is claimed. The log is `raw/E1_sweep_s12.log`/`.json`.

So the question "does 6481 still kill every mid-leaf j = 4..22 in one shot at s = 12?" is **unanswered**. At co-weight 11, 6481 alone killed every one of j = 4..14, and j = 15..21 had no base rows at all.

## The price (MEASURED rates, extrapolated)

| job | estimate |
|---|---|
| one top leaf at co-weight 12 | 25–30 core-minutes |
| top leaves j = 4..22 (19 leaves) | **≈ 8–10 core-hours**, about 2.5 h wall on 4 cores (memory 2.9 GB per worker, so 4 workers fit) |
| subtrees under (1, [1]), (2, [2]), (3, [3]) | at co-weight 11 those three subtrees were most of 399's 4.8 h tree (61 nodes). Scaled by 1.5 per node, plus more nodes from the extra zero: **roughly 10–15 core-hours** |

## What would actually make it faster

The search is "for 64 targets t and 48 shifts d, find a + b ≡ t − 3^d (mod M_b)" with A = 23 M and B = 2.6 M. That's 8·10⁹ lookups however you arrange the two sides. Here are three things that *would* change the bill:

1. **A C hash join** in place of numpy's binary search. That's 2–3× on the lookups, with no change to the logic.
2. **Drop classes early with a cheap lens.** Only 64 classes, but if one small prime with a 3-clock dividing 48 can reject whole (class, d) pairs before the big search, the 64 × 48 grid shrinks.
3. **A 3-way split.** A (4 tokens) + B (4) + C (3) with a two-level join, trading memory for a smaller inner table.

None of these were built here.

## Status ledger

| claim | tag |
|---|---|
| New driver reproduces 399's co-weight 11 leaf (4, [4]) exactly | COMPUTER-ASSISTED |
| Side tables < 1% of a co-weight 12 leaf; base search ≈ 724 s per leaf | MEASURED |
| Every top leaf scans 64 classes (co-weight 11 and 12) | COMPUTER-ASSISTED |
| Co-weight 12 top leaves j = 4..22 closed | **OPEN** (0 of 19 finished inside the 16-minute cap) |
| Global wt₃(2ⁿ) ≤ D − 13 | OPEN (waits on the leaf tree; about 20–25 core-hours) |
