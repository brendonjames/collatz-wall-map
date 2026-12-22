# Build 599: τ₉₀ is past halfway with no survivor, and the weight-25 tree is now more than half dug

**Short version.**

- **Stage A, τ₉₀.** I resumed 591's (m, K) = (90, 55) search from its cone checkpoint with 591's certifier, unchanged. In 45 minutes on 2 threads it finished **60,190 more depth-18 cones, so 147,778 of 262,137 are done (56.37%)**, with **no weight-55 word surviving 90 levels** in any of them. That's not a verdict: the other 114,359 cones could still hold one. So τ₉₀ ≥ 55 stands (591's floor), and whether τ₉₀ = 55 stays **OPEN**. The checkpoint is extended in place, so the next resume skips all 147,778.
- **Stage B, the K = 25 half-tube.** I resumed 587's walk of the weight-25 tree on its 2,645-root run list with 587's engine, unchanged. In 30 minutes on 4 threads it finished **637 roots: 83,430,962,975 more weight-25 integers**, best one H = 269. So **285,021,485,371 of the 557,408,600,212 weight-25 integers (51.1333%) are now walked, and their exact maximum is still the incumbent 279** (COMPUTER-ASSISTED). H_max(25) stays OPEN on the other half; the 2,008 roots left are listed in `raw/R2_runlist_next.txt`.

No 6/7 claim. Verifier: `raw/verify.txt` (0 FAIL).

Folder: `tau90halftube599/`. Read-only deps: `tau95final591/` (certifier `freecap591.c`, driver `run_tau591.py`, cone checkpoints), `halftubeK25_587/` (engine `k25rest587.c`, run list `R1_runlist_next.txt`, its coverage), `reposync411/`, `harness294/`. The checkpoint `cones_m90_K55.txt` was copied into `raw/cones/` and extended there; 591's copy is untouched. The engines are byte-identical copies (`freecap599.c`, `k25rest599.c`, `run_tau599.py`), compiled and run only in `/tmp/b599_w` and `/tmp/b599_verify` (both deleted). Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

## A. The τ rung at m = 90 (591's engine)

Quick picture of what's being searched. The B₃,₂ relay tree has one node per depth-d image z. At depth d the coin is c = (3 − z) mod 4, the two children use the octal digit t = c or t = c + 4, each costs popcount(t), and the next image is step(z + t·9^d), where step(y) = (9y + 5)/8 if y ≡ 3 mod 8 and (9y + 9)/8 otherwise. τ_m is the least total cost of a path that survives m levels. "(90, 55) want SAT" asks: is there a path of cost ≤ 55 that survives 90 levels?

The certifier cuts the tree at depth 18 into 262,137 cones and searches each with exact lookahead tables (the cheapest way through the next k ≤ 5 levels, exact) plus a chained tail bound. A cone is written to the checkpoint only when its search finished without interruption, so every checkpoint line is a small certificate: "no path of cost ≤ 55 survives 90 levels through this cone".

| run | cones finished | of 262,137 | wall | verdict |
|---|---|---|---|---|
| 591 (two sittings) | 87,588 | 33.41% | | open |
| **this build** | **+60,190 → 147,778** | **56.37%** | 2,700 s on 2 threads | open |

The nodes in the finished cones add up to 432,897,466,562. The first 44,000 cones of this run went fast (about 77 a second); then it hit a dense stretch and slowed to about 7 a second, which is where the wall caught it.

The verifier also re-runs the certifier from a fresh compile on 591's (89, 55) checkpoint. It resumes right at the cone where 591 found its witness, and in 12 seconds prints the same weight-55 word of length 89. That shows the compiled engine and the resume logic are the ones that made the record.

## B. The K = 25 half-tube (587's engine)

The half-tube tree hangs every odd integer of binary weight w + 1 under one of weight w. The child r + 2^a is legal while a stays below the parent's survival time, and the walk is exact five-limb integer arithmetic. The 4,255 weight-8 integers are the roots. 536 and 587 had finished 1,610 of them; 587 wrote the other 2,645 into a run list.

| | roots | weight-25 integers | best H |
|---|---|---|---|
| 536 + 587 | 1,610 | 201,590,522,396 | 279 |
| this build | 637 | 83,430,962,975 | 269 |
| **together** | **2,247 of 4,255** | **285,021,485,371 of 557,408,600,212 = 51.1333%** | **279** |

Every finished root has its own TASK line. The lines add up exactly to the run's weight-25 row, the finished roots plus the unreached ones are exactly the run list, and `raw/K25_roots_done.jsonl` keeps one line per finished root. The verifier re-digs the two cheapest finished roots with at least 10⁶ leaves from a fresh compile and gets their TASK lines back exactly.

The best root of this slice tops out at 269. That fits the picture from 587 (its slice topped out at 264): the incumbent 279 came from an early root, and the later roots are thinner. It's still a guess that nothing beats 279 in the other 48.9%. (HEURISTIC)

## Honest tag table

| claim | status |
|---|---|
| 147,778 of 262,137 cones of (90, 55) contain no weight-55 survivor of length 90 | COMPUTER-ASSISTED (per-cone certificates) |
| τ₉₀ ≥ 55 | COMPUTER-ASSISTED (591, unchanged) |
| τ₉₀ = 55 or τ₉₀ > 55 | OPEN (114,359 cones left) |
| 637 more weight-25 roots walked, best 269 | COMPUTER-ASSISTED |
| 285,021,485,371 weight-25 integers (51.1333%) top out at exactly 279 | COMPUTER-ASSISTED |
| H_max(25) | OPEN (2,008 roots left) |
| the later roots are thinner, so 279 likely stands | HEURISTIC |
| 6/7 | not claimed |
